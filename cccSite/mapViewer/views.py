from django.core import serializers
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.http import Http404, HttpResponse, HttpResponseForbidden
from django.http import JsonResponse
from django.conf import settings
from django.db.models import Q
from account.models import Member
from .models import *
from .forms import *
from math import asin, cos, isfinite, radians, sin, sqrt
from datetime import datetime
from Janitor.forms import CommentRepForm, PostRepForm
from cccSite import spam_protection
import googlemaps
from googlemaps.exceptions import ApiError, Timeout, TransportError
import logging


logger = logging.getLogger(__name__)


def _coordinates_from_geocode(geo_code):
    if isinstance(geo_code, list):
        geo_code = geo_code[0] if geo_code else None
    if not isinstance(geo_code, dict):
        return None

    geometry = geo_code.get("geometry")
    location = (
        geometry.get("location")
        if isinstance(geometry, dict)
        else None
    )
    if not isinstance(location, dict):
        location = geo_code.get("location")
    if not isinstance(location, dict):
        location = geo_code

    try:
        latitude = float(location["lat"])
        longitude = float(location["lng"])
    except (KeyError, TypeError, ValueError, OverflowError):
        return None

    if (
        not isfinite(latitude)
        or not isfinite(longitude)
        or not -90 <= latitude <= 90
        or not -180 <= longitude <= 180
    ):
        return None

    return latitude, longitude


def _distance_in_miles(first, second):
    latitude1, longitude1 = map(radians, first)
    latitude2, longitude2 = map(radians, second)
    latitude_delta = latitude2 - latitude1
    longitude_delta = longitude2 - longitude1

    haversine = (
        sin(latitude_delta / 2) ** 2
        + cos(latitude1) * cos(latitude2)
        * sin(longitude_delta / 2) ** 2
    )

    return 3958.7613 * 2 * asin(sqrt(min(1, haversine)))


def _nearby_posts(post):
    post_coordinates = _coordinates_from_geocode(post.geoCode)
    if post_coordinates is None:
        return []

    nearby_posts = []
    candidates = (
        MapPost.objects.filter(visibility=1)
        .exclude(pk=post.pk)
        .select_related("author")
    )

    for candidate in candidates:
        candidate_coordinates = _coordinates_from_geocode(
            candidate.geoCode
        )
        if candidate_coordinates is None:
            continue

        distance = _distance_in_miles(
            post_coordinates,
            candidate_coordinates,
        )

        if distance <= 20:
            candidate.distance_miles = distance
            nearby_posts.append(candidate)

    return sorted(
        nearby_posts,
        key=lambda candidate: candidate.distance_miles,
    )


# Checks whether the signed-in user owns a post.
def _is_post_author(request, post):
    user_id = request.session.get("user")
    return user_id is not None and post.author_id == user_id


def viewMap(request):
    posts = MapPost.objects.filter(visibility=1)
    madePostSuccess = False
    guest_post_form = GuestPostForm()
    guest_post_open = request.GET.get("guest_post") == "open"
    guest_post_submitted = request.GET.get("guest_post") == "submitted"

    if request.method == "POST" and request.POST.get("action") == "guest_post":
        guest_post_open = True
        guest_post_form = GuestPostForm(request.POST)

        if guest_post_form.is_valid():
            if not settings.GOOGLE_API_KEY:
                logger.error(
                    "Google Maps API key is not configured for guest post geocoding."
                )
                guest_post_form.add_error(
                    "address",
                    "Guest submissions are temporarily unavailable because address lookup is not configured.",
                )
            else:
                cleaned_data = guest_post_form.cleaned_data
                address_parts = (
                    cleaned_data["address"],
                    cleaned_data["city"],
                    cleaned_data["state"],
                    cleaned_data["zipcode"],
                )
                full_address = ", ".join(
                    part for part in address_parts if part
                )

                try:
                    geocode_results = googlemaps.Client(
                        key=settings.GOOGLE_API_KEY
                    ).geocode(full_address)
                except (ApiError, Timeout, TransportError):
                    logger.exception(
                        "Could not geocode guest map post address."
                    )
                    guest_post_form.add_error(
                        "address",
                        "We couldn't verify the address right now. Please try again.",
                    )
                else:
                    if not geocode_results:
                        guest_post_form.add_error(
                            "address",
                            "We couldn't find that address. Please check it and try again.",
                        )
                    else:
                        MapPost.objects.create(
                            title=cleaned_data["title"],
                            content=cleaned_data["description"],
                            author=None,
                            guest_email=cleaned_data["email"],
                            project_type=cleaned_data["project_type"],
                            project_status=cleaned_data["project_status"],
                            description=cleaned_data["description"],
                            geoCode=geocode_results[0],
                            visibility=0,
                        )

                        return redirect(
                            f"{reverse('mapViewer:default')}?guest_post=submitted#post-form"
                        )

    elif request.method == "POST":
        postingForm = MakePostForm(request.POST)
        madePostSuccess = postingForm.is_valid()

        if madePostSuccess:
            userInz = Member.objects.get(
                pk=request.session["user"]
            )

            vis = 0
            if request.session["rank"] > 1:
                vis = 1

            geo_result = postingForm.cleaned_data["geoResult"]
            if isinstance(geo_result, list):
                geo_result = geo_result[0]

            postInz = MapPost.objects.create(
                title=postingForm.cleaned_data["title"],
                project_type=postingForm.cleaned_data["project_type"],
                project_status=postingForm.cleaned_data["project_status"],
                content=postingForm.cleaned_data["content"],
                author=userInz,
                description=postingForm.cleaned_data["description"],
                geoCode=geo_result,
                visibility=vis,
            )

            if postingForm.cleaned_data["tags"]:
                postInz.tags.set(
                    postingForm.cleaned_data["tags"]
                )

    else:
        postingForm = MakePostForm()

    all_posts = posts
    contQuery = request.GET.get("q")
    tagQuery = request.GET.getlist("t")
    searchForm = SearchPostsForm(request.GET)

    if searchForm.is_valid():
        project_type = searchForm.cleaned_data["project_type"]
        project_status = searchForm.cleaned_data["project_status"]

        if project_type:
            posts = posts.filter(project_type=project_type)

        if project_status:
            posts = posts.filter(project_status=project_status)
    if contQuery:
        posts = posts.filter(
            Q(title__icontains=contQuery)
            | Q(content__icontains=contQuery)
        )

    if tagQuery:
        for tag in tagQuery:
            posts = posts.filter(tags__pk=tag)

    matching_ids = set(posts.values_list("pk", flat=True))

    widgets = serializers.serialize(
        "json",
        all_posts,
            fields=("title", "description", "content", "geoCode", "tags", "project_type", "project_status"),
    )

    return render(
        request,
        "mapViewer/mapPage.html",
        {
            "widgets": widgets,
            "searchForm": searchForm,
            "posts": posts,
            "all_posts": all_posts,
            "matching_ids": matching_ids,
            "GOOGLE_API_KEY": settings.GOOGLE_API_KEY,
            "guest_post_form": guest_post_form,
            "guest_post_open": guest_post_open,
            "guest_post_submitted": guest_post_submitted,
        },
    )


def post_list(request):
    contQuery = request.GET.get("q")
    tagQuery = request.GET.getlist("t")
    form = SearchPostsForm(request.GET)
    posts = MapPost.objects.filter(visibility=1)

    if contQuery:
        posts = posts.filter(
            Q(title__icontains=contQuery)
            | Q(content__icontains=contQuery)
        )

    if tagQuery:
        for tag in tagQuery:
            posts = posts.filter(tags__pk=tag)

    posts = posts.order_by("id")

    return render(
        request,
        "mapViewer/listPosts.html",
        {
            "postList": posts,
            "form": form,
            "GOOGLE_API_KEY": settings.GOOGLE_API_KEY,
        },
    )


# Allows the author to edit their own post.
def edit_post(request, want):
    post = get_object_or_404(MapPost, pk=want)

    if not request.session.get("user"):
        return redirect(
            f"{reverse('account:signin')}?next={request.path}"
        )

    if not _is_post_author(request, post):
        return HttpResponse(status=403)

    if request.method == "POST":
        form = EditPostForm(request.POST)

        if form.is_valid():
            post.title = form.cleaned_data["title"]
            post.project_type = form.cleaned_data["project_type"]
            post.project_status = form.cleaned_data["project_status"]
            post.description = form.cleaned_data["description"]
            post.content = form.cleaned_data["content"]

            post.save()
            post.tags.set(form.cleaned_data["tags"])

            return redirect(
                reverse("mapViewer:post_detail", args=[post.pk])
            )

        else:
            form = EditPostForm(
                initial={
                    "title": post.title,
                    "description": post.description,
                    "content": post.content,
                    "tags": post.tags.all(),
                    "project_type": post.project_type,
                    "project_status": post.project_status,
                }
            ) 

    return render(
        request,
        "mapViewer/editPost.html",
        {
            "post": post,
            "form": form,
        },
    )


# Allows the author to delete their own post.
def delete_post(request, want):
    post = get_object_or_404(MapPost, pk=want)

    if not request.session.get("user"):
        return redirect(
            f"{reverse('account:signin')}?next={request.path}"
        )

    if not _is_post_author(request, post):
        return HttpResponse(status=403)

    if request.method == "POST":
        post.delete()
        return redirect(reverse("mapViewer:default"))

    return render(
        request,
        "mapViewer/deletePost.html",
        {"post": post},
    )


def post_detail(request, want):
    hasReported = False
    reported_comment_id = None
    comment_report_form = None
    comment_report_comment_id = None
    edit_comment_form = None
    edit_comment_id = None

    if MapPost.objects.filter(pk=want).exists():
        lookAt = MapPost.objects.get(pk=want)

        session_member_id = request.session.get("user")
        session_member = (
            Member.objects.filter(pk=session_member_id)
            .only("ranking")
            .first()
            if session_member_id
            else None
        )

        can_moderate_comments = (
            session_member is not None
            and session_member.ranking in (98, 99)
        )

        reporter = PostRepForm(initial={"post": lookAt})
        comment_form = PostCommentForm()

        # reports and comments are checked for bots and limited in how often they can be sent (issue #116)
        if request.method == "POST" and request.POST.get("action") == "report":
            reporter = PostRepForm(request.POST)
            spam_error = spam_protection.check_form(request, "report")
            if spam_error:
                reporter.add_error(None, spam_error)
            hasReported = not spam_error and reporter.is_valid()

            if hasReported:
                reporter.save()

        elif request.method == "POST" and request.POST.get("action") == "report_comment":
            comment_report_comment_id = request.POST.get("comment")
            comment_report_form = CommentRepForm(request.POST)

            reported_comment = PostComment.objects.filter(
                pk=comment_report_comment_id,
                post=lookAt,
            ).first()

            spam_error = spam_protection.check_form(request, "report")
            if spam_error:
                comment_report_form.add_error(None, spam_error)

            elif reported_comment is None:
                comment_report_form.add_error(
                    "comment",
                    "That comment is no longer available.",
                )

            elif comment_report_form.is_valid():
                comment_report_form.save()
                reported_comment_id = reported_comment.pk
                comment_report_form = None

        elif request.method == "POST" and request.POST.get("action") in {
            "edit_comment",
            "delete_comment",
        }:
            try:
                comment_id = int(request.POST.get("comment", ""))
            except (TypeError, ValueError):
                raise Http404("Comment not found.")

            edited_comment = get_object_or_404(
                PostComment,
                pk=comment_id,
                post=lookAt,
            )

            can_edit_comment = (
                edited_comment.author_id == session_member_id
            )

            if request.POST.get("action") == "edit_comment":
                if not can_edit_comment:
                    return HttpResponseForbidden()

                edit_comment_id = edited_comment.pk
                edit_comment_form = PostCommentForm(request.POST)

                if edit_comment_form.is_valid():
                    edited_comment.content = (
                        edit_comment_form.cleaned_data["content"]
                    )
                    edited_comment.save(update_fields=("content",))

                    return redirect(
                        f"{reverse('mapViewer:post_detail', args=[want])}"
                        f"#comment-{edited_comment.pk}"
                    )

            else:
                if not (
                    can_edit_comment or can_moderate_comments
                ):
                    return HttpResponseForbidden()

                edited_comment.replies.update(
                    parent=edited_comment.parent
                )
                edited_comment.delete()

                return redirect(
                    f"{reverse('mapViewer:post_detail', args=[want])}#comments"
                )

        elif request.method == "POST" and request.POST.get("action") == "comment":
            if not request.session.get("user"):
                return redirect(
                    f"{reverse('account:signin')}?next={request.path}"
                )

            comment_form = PostCommentForm(request.POST)
            spam_error = spam_protection.check_form(request, "comment")

            if spam_error:
                comment_form.add_error(None, spam_error)

            elif lookAt.visibility != 1 or not lookAt.comments_enabled:
                comment_form.add_error(
                    None,
                    "Comments are disabled for this post.",
                )

            elif comment_form.is_valid():
                parent_id = request.POST.get("parent")
                parent = None

                if parent_id:
                    parent = PostComment.objects.filter(
                        pk=parent_id,
                        post=lookAt,
                    ).first()

                    if parent is None:
                        comment_form.add_error(
                            None,
                            "That comment is no longer available.",
                        )

                if comment_form.is_valid():
                    created_comment = PostComment.objects.create(
                        post=lookAt,
                        author_id=request.session["user"],
                        parent=parent,
                        content=comment_form.cleaned_data["content"],
                    )

                    recipient = parent.author if parent else lookAt.author
                    notification_type = (
                        Notification.COMMENT_REPLY
                        if parent
                        else Notification.POST_COMMENT
                    )

                    if recipient:
                        Notification.objects.create(
                            recipient=recipient,
                            actor=created_comment.author,
                            post=lookAt,
                            comment=created_comment,
                            notification_type=notification_type,
                        )

                    return redirect(
                        f"{reverse('mapViewer:post_detail', args=[want])}#comments"
                    )

        is_author = _is_post_author(request, lookAt)

        if (
            lookAt.visibility > 0
            or request.session.get("rank", 0) > 1
            or is_author
        ):
            comments = list(
                PostComment.objects.filter(post=lookAt)
                .select_related("author")
            )

            comments_by_parent = {}

            for comment in comments:
                comments_by_parent.setdefault(
                    comment.parent_id,
                    [],
                ).append(comment)

            for comment in comments:
                comment.thread_replies = comments_by_parent.get(
                    comment.pk,
                    [],
                )
                comment.can_edit = (
                    comment.author_id == session_member_id
                )
                comment.can_delete = (
                    comment.can_edit or can_moderate_comments
                )

                if (
                    comment.can_edit
                    and str(comment.pk) == str(edit_comment_id)
                    and edit_comment_form
                ):
                    comment.edit_form = edit_comment_form

                elif comment.can_edit:
                    comment.edit_form = PostCommentForm(
                        initial={"content": comment.content}
                    )

                comment.reported = (
                    comment.pk == reported_comment_id
                )

                if (
                    str(comment.pk) == str(comment_report_comment_id)
                    and comment_report_form
                ):
                    comment.report_form = comment_report_form

                else:
                    comment.report_form = CommentRepForm(
                        initial={"comment": comment}
                    )

            return render(
                request,
                "mapViewer/viewPost.html",
                {
                    "post": lookAt,
                    "form": reporter,
                    "hasReported": hasReported,
                    "comment_form": comment_form,
                    "can_comment": (
                        lookAt.visibility == 1
                        and lookAt.comments_enabled
                    ),
                    "comments": comments_by_parent.get(None, []),
                    "comment_count": len(comments),
                    "nearby_posts": _nearby_posts(lookAt),
                    "can_manage_post": is_author,
                    "is_bookmarked": (
                        session_member_id is not None
                        and Bookmark.objects.filter(
                            member_id=session_member_id, post=lookAt
                        ).exists()
                    ),
                },
            )

    return redirect(reverse("mapViewer:default"))


def notifications(request):
    member_id = request.session.get("user")

    if not member_id:
        return redirect(
            f"{reverse('account:signin')}?next={request.path}"
        )

    if request.method == "POST":
        notification_id = request.POST.get("notification")
        notification = get_object_or_404(
            Notification,
            pk=notification_id,
            recipient_id=member_id,
        )
        notification.is_read = True
        notification.save(update_fields=("is_read",))

        return redirect("mapViewer:notifications")

    member_notifications = Notification.objects.filter(
        recipient_id=member_id
    ).select_related("actor", "post", "comment")

    return render(
        request,
        "mapViewer/notifications.html",
        {"notifications": member_notifications},
    )


def get_posts_and_tags(request):
    posts = MapPost.objects.filter(visibility=1)
    tags = MapTag.objects.all()

    post_data = []

    for post in posts:
        if post.geoCode:
            post_data.append(
                {
                    "id": post.id,
                    "title": post.title,
                    "description": post.description,
                    "geoCode": post.geoCode,
                    "tags": [tag.name for tag in post.tags.all()],
                }
            )

    tag_data = [tag.name for tag in tags]

    return JsonResponse(
        {
            "posts": post_data,
            "tags": tag_data,
        }
    )