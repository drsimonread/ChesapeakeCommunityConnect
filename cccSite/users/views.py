from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from google.oauth2 import id_token
from google.auth.transport import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.http import Http404, HttpResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import *
from .forms import CreateAccountForm, SearchAccountForm, CreateForumForm
from django.db.models import Count
from django.db.models import Q
from django.core.mail import send_mail
from django.core import signing
from django.conf import settings
from django.utils.http import (
    url_has_allowed_host_and_scheme,
    urlsafe_base64_encode,
    urlsafe_base64_decode,
)
from django.utils.encoding import force_bytes, force_str
from django.core.paginator import Paginator
import logging
import json
from cccSite import spam_protection
import smtplib
import time
from django.db import IntegrityError, transaction
from django.http import JsonResponse
from django.contrib.auth import login, logout
from django.contrib.auth.hashers import make_password
from PIL import Image
from .models import Member, AccountCreation, google_identity_of, link_google, member_for_google_id
from .services import approve_signup, delete_member, user_for
from Janitor.models import UserReport

logger = logging.getLogger(__name__)

# YOUR SPECIFIC CLIENT ID
GOOGLE_CLIENT_ID = getattr(settings, "GOOGLE_CLIENT_ID", "")

# signs a member in (issue #115). Django signs the member's user in, exactly as CDSpecCollab does; login()
# also gives the visitor a new session id, so an id someone else planted or saw before sign-in (session
# fixation) is useless afterwards. The three notes are what this site's older code reads (see middleware.py)
def start_member_session(request, member):
    login(request, user_for(member), backend="django.contrib.auth.backends.ModelBackend")
    request.session["rank"] = member.ranking
    request.session["user"] = member.pk
    request.session["name"] = member.name


def google_signin(request):
    if request.method != "POST":
        return JsonResponse({"success": False}, status=405)

    token = request.POST.get("credential", "")
    try:
        claims = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            GOOGLE_CLIENT_ID,
        )
    except ValueError:
        return JsonResponse(
            {"success": False, "message": "Google sign-in could not be verified."},
            status=400,
        )

    google_id = claims.get("sub")
    email_claim = claims.get("email")
    email = email_claim.strip().lower() if isinstance(email_claim, str) else ""
    if not google_id or not email or claims.get("email_verified") is not True:
        return JsonResponse(
            {"success": False, "message": "Google must confirm this email address."},
            status=400,
        )

    session_member_id = request.session.get("user") if request.session.get("rank", 0) > 0 else None
    session_member = Member.objects.filter(pk=session_member_id).first()
    linked_member = member_for_google_id(google_id)

    if session_member_id and session_member is None:
        return JsonResponse(
            {"success": False, "message": "Sign in again before linking Google."},
            status=401,
        )

    if linked_member is not None:
        if session_member and linked_member.pk != session_member.pk:
            return JsonResponse(
                {"success": False, "message": "This Google account is linked to another member."},
                status=409,
            )
        member = linked_member
    elif session_member is not None:
        authenticated_at = request.session.get("password_authenticated_at")
        try:
            recent_password_signin = 0 <= time.time() - float(authenticated_at) <= 300
        except (TypeError, ValueError):
            recent_password_signin = False

        if (
            not recent_password_signin
            or session_member.email.casefold() != email.casefold()
            or not AccountCreation.objects.filter(
                member=session_member,
                status="accepted",
                email_verified=True,
            ).exists()
        ):
            return JsonResponse(
                {
                    "success": False,
                    "message": "Sign in with your password before linking this Google account.",
                },
                status=403,
            )

        try:
            with transaction.atomic():
                link_google(session_member, google_id)
        except IntegrityError:
            linked_member = member_for_google_id(google_id)
            if linked_member is None or linked_member.pk != session_member.pk:
                return JsonResponse(
                    {"success": False, "message": "This Google account is already linked."},
                    status=409,
                )
        member = session_member
    else:
        if Member.objects.filter(email__iexact=email).exists():
            return JsonResponse(
                {
                    "success": False,
                    "message": "Sign in with your password before linking Google to an existing account.",
                },
                status=409,
            )

        name = " ".join(
            part for part in (claims.get("given_name", ""), claims.get("family_name", ""))
            if part
        ).strip()
        try:
            with transaction.atomic():
                member = Member.objects.create(
                    name=name or email,
                    email=email,
                    ranking=1,
                )
                link_google(member, google_id)
        except IntegrityError:
            linked_member = member_for_google_id(google_id)
            if linked_member is None:
                return JsonResponse(
                    {
                        "success": False,
                        "message": "An account with this email already exists. Sign in with your password.",
                    },
                    status=409,
                )
            member = linked_member

    start_member_session(request, member)
    if session_member is None:
        request.session.pop("password_authenticated_at", None)
    return JsonResponse({"success": True})
from mapViewer.models import MapPost, PostComment, Bookmark
from .forms import CreateForumForm, SearchAccountForm
from urllib.parse import urlencode
from string import ascii_uppercase


# where to go after signing in: ?next= is followed only if it stays on this site (issue #115), so a link
# like /account/signin-form/?next=https://evil.example can't send someone to a look-alike site
def safe_next_url(request, candidate):
    if candidate and url_has_allowed_host_and_scheme(
        candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return reverse("users:default")


def signin(request):
    next_url = safe_next_url(request, request.GET.get("next"))
    if request.session.get("rank", 0) != 0:
        return redirect(next_url)

    return render(request, "users/signin.html", {
        "next_url": next_url,
        "google_auth_url": request.build_absolute_uri(reverse("users:authG")),
        "google_client_id": GOOGLE_CLIENT_ID,
    })


SIGNIN_LIMIT_PERIOD = spam_protection.SIGNIN_FAILURES_PER_USERNAME[1]


def signin_form(request):
    next_url = safe_next_url(
        request,
        request.POST.get("next") or request.GET.get("next"),
    )
    if request.session.get("rank", 0) != 0:
        return redirect(next_url)

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        ip = spam_protection.client_ip(request)

        # slow down password guessing (issue #116): after 5 wrong passwords for a username within a minute,
        # or 20 from one address, further attempts are refused until the minute has passed
        if (spam_protection.too_many("signin-user", username, *spam_protection.SIGNIN_FAILURES_PER_USERNAME)
                or spam_protection.too_many("signin-ip", ip, *spam_protection.SIGNIN_FAILURES_PER_IP)):
            return render(request, "users/signin_form.html", {
                "error": "Too many sign-in attempts. Please wait a minute and try again.",
                "next_url": next_url,
            }, status=429)

        # the box takes a username or an email address, as CDSpecCollab's does
        account = AccountCreation.objects.filter(
            Q(username__iexact=username) | Q(email__iexact=username),
            status="accepted",
            email_verified=True,
        ).first()

        if account is None:
            # Spend comparable time checking credentials for unknown users.
            make_password(password)
        elif account.check_password(password):
            if account.member_id is None:
                approve_signup(account, from_status="accepted")
            member = account.member
            if member is None:
                return render(request, "users/signin_form.html", {
                    "error": "This account is not ready to sign in. Contact an administrator for help.",
                    "next_url": next_url,
                })
            start_member_session(request, member)
            request.session["password_authenticated_at"] = time.time()
            spam_protection.clear("signin-user", username)
            return redirect(next_url)

        spam_protection.record("signin-user", username, SIGNIN_LIMIT_PERIOD)
        spam_protection.record("signin-ip", ip, SIGNIN_LIMIT_PERIOD)
        return render(request, "users/signin_form.html", {
            "error": "The username or password is incorrect.",
            "next_url": next_url,
        })

    return render(request, "users/signin_form.html", {
        "next_url": next_url,
        "reset_done": request.GET.get("reset") == "done",
    })

def signup(request):
    if request.method == "POST":
        spam_error = spam_protection.check_form(request, "signup")
        if spam_error:
            return render(request, "users/signup.html", {"error": spam_error}, status=429)
        email = request.POST.get("email", "").strip().lower()
        username = request.POST.get("username", "").strip()
        displayname = request.POST.get("displayname", "").strip()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirmpassword", "")

        if not all((email, username, displayname, password, confirm)):
            error = "Fill in all account fields."
        elif password != confirm:
            error = "The passwords do not match."
        elif len(password) < 8:
            error = "Your password must be at least 8 characters long."
        elif len(password) > AccountCreation.MAX_PASSWORD_LENGTH:
            error = "Your password is too long."
        else:
            existing_email_account = AccountCreation.objects.filter(
                email__iexact=email
            ).first()
            if existing_email_account is not None:
                can_resend = (
                    existing_email_account.status in {"pending", "accepted"}
                    and not existing_email_account.email_verified
                    and existing_email_account.member_id is None
                    and existing_email_account.username.casefold() == username.casefold()
                    and existing_email_account.check_password(password)
                )
                if can_resend and _send_verification_email(request, existing_email_account):
                    return render(request, "users/signup.html", {
                        "message": "Check your email for a new confirmation link.",
                    })
                error = (
                    "We could not send a confirmation email. Please try again later."
                    if can_resend
                    else "An account with that email already exists."
                )
            elif AccountCreation.objects.filter(username__iexact=username).exists():
                error = "That username is already in use."
            elif Member.objects.filter(email__iexact=email).exists():
                error = "An account with that email already exists."
            else:
                account = AccountCreation(
                    email=email,
                    username=username,
                    displayname=displayname,
                    status="pending",
                )
                try:
                    # the Django user (which holds the password) and the request are made together or not at all
                    with transaction.atomic():
                        account.set_password(password)
                        account.save()
                except IntegrityError:
                    return render(request, "users/signup.html", {
                        "error": "That username or email is already in use.",
                    })
                if _send_verification_email(request, account):
                    return render(request, "users/signup.html", {
                        "message": "Check your email to confirm the address before your account request can be reviewed.",
                    })
                account.user.delete()  # takes the request with it
                error = "We could not send a confirmation email. Please try again later."

        return render(request, "users/signup.html", {"error": error})

    return render(request, "users/signup.html")


# confirming an email address is django-allauth's job, as it is in CDSpecCollab: allauth keeps the address,
# sends the link, and checks it when it is opened (signals.py then marks the request as confirmed)
def _send_verification_email(request, account):
    from allauth.account.models import EmailAddress

    address, _ = EmailAddress.objects.get_or_create(
        user=account.ensure_user(),
        email=account.email,
        defaults={"primary": True, "verified": False},
    )
    try:
        address.send_confirmation(request, signup=True)
    except (OSError, smtplib.SMTPException):
        logger.exception("Account email-verification message could not be sent")
        return False
    return True


# where allauth sends the visitor once their address is confirmed
def email_confirmed(request):
    return render(request, "users/signup.html", {
        "message": "Your email is confirmed. Your account request can now be reviewed by a moderator.",
    })


# if a user tries to sign out by URL, redirects to account. if there is a POST request to this url, flushes the session and sends them to confirmation
def signout(request):
    if request.method == "POST":
        logout(request)  # Django's own sign-out, which also empties the session
    return redirect(reverse("users:default"))

@csrf_exempt
def authG(request):
    if request.method != "POST":
        return redirect(reverse("users:account_list"))

    csrf_token = request.POST.get("g_csrf_token")
    csrf_cookie = request.COOKIES.get("g_csrf_token")
    if not csrf_token:
        return render(request, "users/signedout.html", {
            "auth_error": "Something went wrong, no csrf token",
            "google_client_id": GOOGLE_CLIENT_ID,
        })
    if not csrf_cookie:
        return render(request, "users/signedout.html", {
            "auth_error": "Something went wrong, no csrf cookie",
            "google_client_id": GOOGLE_CLIENT_ID,
        })
    if csrf_token != csrf_cookie:
        return render(request, "users/signedout.html", {
            "auth_error": "Something went wrong, csrf token mismatch",
            "google_client_id": GOOGLE_CLIENT_ID,
        })

    credential = request.POST.get("credential", "")
    if not credential:
        return render(request, "users/signedout.html", {
            "auth_error": "Something went wrong, missing Google credential",
            "google_client_id": GOOGLE_CLIENT_ID,
        })

    result = google_signin(request)
    if getattr(result, "status_code", 200) == 200:
        payload = json.loads(result.content)
        if payload.get("success"):
            return redirect(safe_next_url(request, request.POST.get("state")))
        auth_error = payload.get("message", "Google sign-in could not be verified.")
    else:
        auth_error = "Google sign-in could not be verified."
    return render(request, "users/signedout.html", {
        "auth_error": auth_error,
        "google_client_id": GOOGLE_CLIENT_ID,
    })

 
def _visible_forums_context(request, member):
    forum_query = request.GET.get("q", "").strip()
    location_query = request.GET.get("location", "").strip()
    sort = request.GET.get("sort", "newest")
    sort_fields = {
        "newest": ("-created", "title"),
        "oldest": ("created", "title"),
        "az": ("title", "-created"),
        "za": ("-title", "-created"),
    }
    if sort not in sort_fields:
        sort = "newest"

    visible_posts = MapPost.objects.filter(author=member, visibility=1)
    if forum_query:
        visible_posts = visible_posts.filter(
            Q(title__icontains=forum_query)
            | Q(description__icontains=forum_query)
            | Q(content__icontains=forum_query)
        )
    if location_query:
        visible_posts = visible_posts.filter(
            geoCode__formatted_address__icontains=location_query
        )
    visible_posts = visible_posts.order_by(*sort_fields[sort])
    return {
        "visible_posts": visible_posts,
        "forum_query": forum_query,
        "location_query": location_query,
        "sort_value": sort,
        "has_forum_filters": bool(
            forum_query or location_query or sort != "newest"
        ),
    }


# default account page. send to sign in if not signed in, otherwise displays user info
def default(request):
    if request.session.get('rank',0)==0:
        return redirect(reverse("users:signin"))
    else:
        userInz=Member.objects.get(pk=request.session['user']) #get user from session
        return render(request, 'users/myaccount.html', {
            'name': userInz.name,
            'email' : userInz.email,
            'image' : userInz.pic,
            'about' : userInz.about,
            **_visible_forums_context(request, userInz),
        })
    
def account_all(request):
    search = SearchAccountForm(request.GET)
    query = request.GET.get("q", "").strip()
    letter = request.GET.get("letter", "").strip().upper()
    if letter not in ascii_uppercase:
        letter = ""
    sort = request.GET.get("s", "0")
    page_number = request.GET.get("page", "1")

    members = Member.objects.annotate(
        num_forums=Count(
            "mappost",
            filter=Q(mappost__visibility=1),
        ),
    )
    if query:
        members = members.filter(name__icontains=query)
    if letter:
        members = members.filter(name__istartswith=letter)

    sort_fields = {
        "0": ("name",),
        "1": ("-name",),
        "2": ("-num_forums", "name"),
        "3": ("num_forums", "name"),
    }
    sort = sort if sort in sort_fields else "0"
    members = members.order_by(*sort_fields[sort])
    page_obj = Paginator(members, 20).get_page(page_number)

    def query_string(**updates):
        values = {"q": query, "letter": letter, "s": sort, "page": page_obj.number}
        values.update(updates)
        return "?" + urlencode({key: value for key, value in values.items() if value not in ("", None)}
                               )

    return render(request, "users/account_list.html", {
        "is_signed_in": request.session.get("rank", 0) > 0,
        "current_user_id": (
            request.session.get("user")
            if request.session.get("rank", 0) > 0
            else None
        ),
        "search": search,
        "search_query": query,
        "selected_letter": letter,
        "letter_links": [
            {"letter": alphabet_letter, "url": query_string(letter=alphabet_letter, page=1)}
            for alphabet_letter in ascii_uppercase
        ],
        "sort_value": sort,
        "page_obj": page_obj,
        "users": page_obj.object_list,
        "qs_clear_search": query_string(q="", page=1),
        "qs_reset": query_string(q="", letter="", s="0", page=1),
        "qs_sort_az": query_string(s="0", page=1),
        "qs_sort_za": query_string(s="1", page=1),
        "qs_sort_forums_hi": query_string(s="2", page=1),
        "qs_sort_forums_lo": query_string(s="3", page=1),
        "qs_prev": query_string(page=page_obj.previous_page_number() if page_obj.has_previous() else 1),
        "qs_next": query_string(page=page_obj.next_page_number() if page_obj.has_next() else page_obj.number),
    })
    
def account_view(request, want):
    if not want:
        return HttpResponse("Insert list view here")
    view_inz = get_object_or_404(Member, pk=want)
    return render(request, "users/profile.html", {
        "profile": view_inz,
        **_visible_forums_context(request, view_inz),
    })


@require_POST
def report_user(request):
    try:
        reported_user_id = int(request.POST.get("reported_user_id", ""))
    except (TypeError, ValueError):
        raise Http404("Reported member not found.")

    profile = get_object_or_404(Member, pk=reported_user_id)
    spam_error = spam_protection.check_form(request, "report")
    if spam_error:
        return HttpResponse(spam_error, status=429)
    reason = request.POST.get("reason", "").strip()
    if not reason:
        return HttpResponseBadRequest("A report reason is required.")

    UserReport.objects.create(account=profile, reason=reason)
    return redirect(profile.get_absolute_url)
    

# the username/password account that belongs to a signed-in member, or None if they only sign in with Google.
# members and their password accounts are linked by email, the same way signin_form links them
def password_account_for(member):
    return AccountCreation.objects.filter(
        member=member,
        status="accepted",
        email_verified=True,
    ).first()

# checks the change password form and returns an error message, or None if the new password can be saved
def password_change_error(account, current, new, confirm):
    if not (current and new and confirm):
        return "Fill in all three password fields."
    if not account.check_password(current):
        return "Your current password is incorrect."
    if new != confirm:
        return "The new passwords do not match."
    if new == current:
        return "Your new password must be different from your current password."
    if len(new) < 8:
        return "Your new password must be at least 8 characters long."
    max_length = AccountCreation.MAX_PASSWORD_LENGTH
    if len(new) > max_length:
        return f"Your new password must be at most {max_length} characters long."
    return None

# lets members edit their info
def manage(request):
    if request.session.get('rank',0)==0:
        return redirect('/account/signin/')
    if request.method == "POST":
        userInz=Member.objects.get(pk=request.session['user']) 
        if "change_password" in request.POST:
            account = password_account_for(userInz)
            if account is None:
                password_error = "This account does not use a password."
            else:
                password_error = password_change_error(
                    account,
                    request.POST.get("current_password", ""),
                    request.POST.get("new_password", ""),
                    request.POST.get("confirm_password", ""),
                )
                if password_error is None:
                    account.set_password(request.POST["new_password"])
                    return redirect(reverse("users:manage") + "?password=changed")
            form = ManageForm(instance=userInz)
            return render(request, "users/manage.html", {
                "form": form,
                "current_profile_image": userInz.pic,
                "has_password": account is not None,
                "password_error": password_error,
                "password_changed": False,
            })

        form = ManageForm(request.POST, request.FILES, instance=userInz)
        if form.is_valid():
            form.save()
            request.session['name']=userInz.name
            return redirect("/account/")
    else:
        userInz=Member.objects.get(pk=request.session['user'])
        form = ManageForm(instance=userInz)
    password_authenticated_at = request.session.get("password_authenticated_at")
    try:
        recent_password_signin = 0 <= time.time() - float(password_authenticated_at) <= 300
    except (TypeError, ValueError):
        recent_password_signin = False
    return render(request, "users/manage.html", {
        "form": form,
        "current_profile_image": userInz.pic,
        "has_password": password_account_for(userInz) is not None,
        "has_google_login": google_identity_of(userInz) is not None,
        "can_link_google": (
            password_account_for(userInz) is not None
            and recent_password_signin
            and google_identity_of(userInz) is None
        ),
        "google_client_id": GOOGLE_CLIENT_ID,
        "google_auth_url": request.build_absolute_uri(reverse("users:authG")),
        "google_link_return": request.build_absolute_uri(reverse("users:manage") + "?google=linked"),
        "google_linked": request.GET.get("google") == "linked",
        "password_changed": request.GET.get("password") == "changed",
    })


def download_data(request):
    member_id = request.session.get("user")
    if request.session.get("rank", 0) <= 0 or not member_id:
        return redirect(reverse("users:signin"))

    member = get_object_or_404(Member, pk=member_id)
    posts = list(
        MapPost.objects.filter(author=member)
        .prefetch_related("tags")
        .order_by("pk")
    )
    comments = PostComment.objects.filter(author=member).select_related("post").order_by("pk")
    photo_filename = None
    photo_bytes = None
    if member.pic and member.pic.name:
        photo_filename = f"profile_photo{Path(member.pic.name).suffix}"
        with member.pic.open("rb") as photo:
            photo_bytes = photo.read()

    export = BytesIO()
    with ZipFile(export, "w", compression=ZIP_DEFLATED) as archive:
        def write_json(filename, data):
            archive.writestr(
                filename,
                json.dumps(data, ensure_ascii=False, indent=2),
            )

        write_json("profile.json", {
            "id": member.pk,
            "name": member.name,
            "email": member.email,
            "about": member.about,
            "ranking": member.ranking,
            "created": member.created.isoformat(),
            "photo_file": photo_filename,
        })
        write_json("posts.json", [
            {
                "id": post.pk,
                "title": post.title,
                "content": post.content,
                "description": post.description,
                "geoCode": post.geoCode,
                "created": post.created.isoformat(),
                "visibility": post.visibility,
                "visibility_label": post.get_visibility_display(),
                "comments_enabled": post.comments_enabled,
                "tags": list(post.tags.order_by("name").values_list("name", flat=True)),
            }
            for post in posts
        ])
        write_json("comments.json", [
            {
                "id": comment.pk,
                "post_id": comment.post_id,
                "post_title": comment.post.title,
                "parent_id": comment.parent_id,
                "content": comment.content,
                "created": comment.created.isoformat(),
            }
            for comment in comments
        ])
        write_json("consent.json", {
            "record": None,
            "note": "The application does not currently store a consent record.",
        })
        if photo_bytes is not None:
            archive.writestr(photo_filename, photo_bytes)

    response = HttpResponse(export.getvalue(), content_type="application/zip")
    response["Content-Disposition"] = f'attachment; filename="ccc-data-export-{member.pk}.zip"'
    response["Cache-Control"] = "private, no-store"
    return response


# a lot of this code is from google btw. this view verifies google one touch log in credentials
#view for creating forums
def make_forum(request):
    if(request.session.get('rank',0) == 0): #if user is not signed in, require sign in
        return redirect(reverse("users:signin"))
    if request.method == "POST":
        content_form = CreateForumForm(request.POST, request.FILES)
        if content_form.is_valid():
            author = Member.objects.get(pk=request.session["user"])
            content = content_form.cleaned_data["content"]
            description = content[:35] + "..." if len(content) > 35 else content
            visibility = 1 if request.session["rank"] > 1 else 0
            geo_result = content_form.cleaned_data["geoResult"]
            geo_code = geo_result

            forum = MapPost.objects.create(
                title=content_form.cleaned_data["title"],
                project_type="organization" if content_form.cleaned_data["associated"] == "yes" else "individual",
                project_status=content_form.cleaned_data["project_status"],
                content=content,
                author=author,
                description=description,
                geoCode=geo_code,
                visibility=visibility,
                comments_enabled=not content_form.cleaned_data["disable_comments"],
            )
            if content_form.cleaned_data.get("tags"):
                forum.tags.set(content_form.cleaned_data["tags"])
            return redirect(reverse("users:my_forums") + "?success=1")
    else:
        content_form = CreateForumForm()
    return render(request, "users/create_forum.html", {
        "form": content_form,
        "GOOGLE_API_KEY": settings.GOOGLE_API_KEY,
    })

def create_forum(request):
    return make_forum(request)

@require_POST
def toggle_bookmark(request, post_id):
    post = get_object_or_404(MapPost, pk=post_id)
    next_url = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = post.get_absolute_url

    member = _signed_in_member(request)
    if member is None:
        return redirect(reverse("users:signin") + "?" + urlencode({"next": next_url}))

    existing = Bookmark.objects.filter(member=member, post=post)
    if existing.exists():
        existing.delete()
    elif post.visibility == 1:  # only approved forums can be newly bookmarked
        Bookmark.objects.get_or_create(member=member, post=post)
    return redirect(next_url)

def my_forums(request):
    if request.session.get("rank", 0) == 0:
        return redirect(reverse("users:signin"))

    member = Member.objects.get(pk=request.session["user"])
    posts = MapPost.objects.filter(author=member).order_by("-created")
    bookmarked = [
        b.post for b in
        Bookmark.objects.filter(member=member, post__visibility=1)
        .select_related("post")
        .order_by("-created")
    ]
    return render(request, "users/myForums.html", {
        "vis": posts.filter(visibility=1),
        "pend": posts.filter(visibility=0),
        "den": posts.filter(visibility=-1),
        "bookmarked": bookmarked,
        "forum_just_submitted": request.GET.get("success") == "1",
        "forum_just_updated": request.GET.get("updated") == "1",
    })

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        account = AccountCreation.objects.filter(
            email__iexact=email,
            status="accepted",
        ).first()
        if account is not None:
            uid = urlsafe_base64_encode(force_bytes(account.pk))
            token = signing.dumps(account.pk, salt="account.password_reset")
            reset_url = reverse(
                "users:reset_password",
                kwargs={"uidb64": uid, "token": token},
            )
            try:
                send_mail(
                    "Reset your Chesapeake Community Connect password",
                    f"Use this link to reset the password for \"{account.username}\":\n\n"
                    f"{request.build_absolute_uri(reset_url)}",
                    getattr(settings, "DEFAULT_FROM_EMAIL", "webmaster@localhost"),
                    [account.email],
                )
            except Exception:
                logger.exception("Password reset email delivery failed")
        return render(request, "users/forgot_password.html", {
            "sent": True,
            "email": email,
        })

    return render(request, "users/forgot_password.html")

def reset_password(request, uidb64, token):
    account = None
    invalid = False
    try:
        account_pk = force_str(urlsafe_base64_decode(uidb64))
        account = AccountCreation.objects.get(pk=account_pk)
        signed_pk = signing.loads(
            token,
            salt="account.password_reset",
            max_age=getattr(settings, "PASSWORD_RESET_TIMEOUT", 3600),
        )
        if str(signed_pk) != str(account.pk):
            invalid = True
    except Exception:
        invalid = True

    used_tokens = request.session.get("used_password_reset_tokens", [])
    if not invalid and token in used_tokens:
        invalid = True

    if invalid:
        return render(request, "users/reset_password.html", {"invalid": True})

    if request.method == "POST":
        new_password = request.POST.get("new_password", "")
        confirm_password = request.POST.get("confirm_password", "")
        if new_password != confirm_password:
            error = "The passwords do not match."
        elif len(new_password) < 8:
            error = "Your password must be at least 8 characters long."
        elif len(new_password) > AccountCreation.MAX_PASSWORD_LENGTH:
            error = "Your password is too long."
        else:
            account.set_password(new_password)
            used_tokens.append(token)
            request.session["used_password_reset_tokens"] = used_tokens
            return redirect(reverse("users:signin_form") + "?reset=done")

        return render(request, "users/reset_password.html", {
            "username": account.username,
            "error": error,
        })

    return render(request, "users/reset_password.html", {
        "username": account.username,
    })


# ---- delete my account (issue #150, GDPR-08) ----
# the member re-enters their password, or re-confirms with Google, reads what will happen, ticks a box and
# confirms. delete_member (services.py) does the deleting. their posts and comments stay as "Former member".

DELETE_GOOGLE_CONFIRM_SECONDS = 300  # a Google re-confirmation is good for five minutes

# messages for the ?google= codes the Google re-confirm step redirects back with
DELETE_GOOGLE_ERRORS = {
    "failed": "Google could not confirm it's you. Please try again.",
    "other": "That Google account isn't the one linked to your account.",
}


def _signed_in_member(request):
    if request.session.get("rank", 0) == 0:
        return None
    return Member.objects.filter(pk=request.session.get("user")).first()


def _confirmed_with_google_recently(request):
    try:
        return 0 <= time.time() - float(request.session.get("delete_google_confirmed_at")) <= DELETE_GOOGLE_CONFIRM_SECONDS
    except (TypeError, ValueError):
        return False


def delete_account(request):
    member = _signed_in_member(request)
    if member is None:
        return redirect(reverse("users:signin") + "?next=" + reverse("users:delete_account"))

    password_account = password_account_for(member)
    has_google = google_identity_of(member) is not None
    google_confirmed = has_google and _confirmed_with_google_recently(request)
    error = DELETE_GOOGLE_ERRORS.get(request.GET.get("google"))

    if request.method == "POST":
        error = None
        if request.POST.get("understand") != "yes":
            error = "Tick the box to confirm you understand that this can't be undone."
        elif google_confirmed:
            pass
        elif password_account is not None:
            if not password_account.check_password(request.POST.get("password", "")):
                error = "Your password is incorrect."
        else:
            error = "Confirm with Google before deleting your account."

        if error is None:
            delete_member(member)
            logout(request)
            return redirect("users:account_deleted")

    from mapViewer.models import MapPost, PostComment
    return render(request, "users/delete_account.html", {
        "member": member,
        "has_password": password_account is not None,
        "has_google": has_google,
        "google_confirmed": google_confirmed,
        "post_count": MapPost.objects.filter(author=member).count(),
        "comment_count": PostComment.objects.filter(author=member).count(),
        "google_client_id": GOOGLE_CLIENT_ID,
        "google_confirm_url": request.build_absolute_uri(reverse("users:delete_account_google")),
        "error": error,
    })


# Google posts its sign-in result here (like authG). if it is the Google account linked to the signed-in
# member, the delete page lets them delete for the next five minutes without a password
@csrf_exempt
def delete_account_google(request):
    delete_page = reverse("users:delete_account")
    member = _signed_in_member(request)
    if request.method != "POST" or member is None:
        return redirect(delete_page)

    csrf_token = request.POST.get("g_csrf_token")
    if not csrf_token or csrf_token != request.COOKIES.get("g_csrf_token"):
        return redirect(delete_page + "?google=failed")
    try:
        claims = id_token.verify_oauth2_token(request.POST.get("credential", ""), requests.Request(), GOOGLE_CLIENT_ID)
    except ValueError:
        return redirect(delete_page + "?google=failed")

    google_identity = google_identity_of(member)
    if google_identity is None or google_identity.uid != (claims.get("sub") or ""):
        return redirect(delete_page + "?google=other")

    request.session["delete_google_confirmed_at"] = time.time()
    return redirect(delete_page)


def account_deleted(request):
    return render(request, "users/account_deleted.html")
