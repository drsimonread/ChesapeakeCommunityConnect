import os

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction

from .models import AccountCreation, Member


def approve_signup(account, *, from_status="pending"):
    try:
        with transaction.atomic():
            current = AccountCreation.objects.select_for_update().filter(
                pk=account.pk, status=from_status, email_verified=True,
            ).first()
            if current is None:
                return False

            if current.member_id is None:
                if Member.objects.filter(email__iexact=current.email).exists():
                    return False
                current.member = Member.objects.create(
                    name=current.displayname,
                    email=current.email,
                    ranking=1,
                    user=current.user,
                )
            current.status = "accepted"
            current.save(update_fields=("member", "status"))
    except IntegrityError:
        return False

    account.member = current.member
    account.status = current.status
    return True


def user_for(member):
    """The Django user this member signs in as, made now if the member has none.

    A member has none only if it was made before sign-in moved to Django's
    users, or directly in a test. The new user has no usable password."""
    if member.user_id is None:
        # a member whose password account already has a user signs in as that user
        account = AccountCreation.objects.filter(member=member).exclude(user=None).first()
        if account is not None:
            member.user = account.user
            member.save(update_fields=["user"])
            return member.user
        User = get_user_model()
        base = (member.email or "member").split("@")[0].lower()[:120] or "member"
        username = base
        suffix = 1
        while User.objects.filter(username=username).exists():
            suffix += 1
            username = "%s-%d" % (base, suffix)
        user = User(username=username, email=member.email)
        user.set_unusable_password()
        user.save()
        member.user = user
        member.save(update_fields=["user"])
    return member.user


# ---- deleting a member and their personal data (issue #150, GDPR-08) ----
# used by the "Delete my account" page, the Django admin and the delete_member command, so every
# deletion follows the same rules:
#   deleted: the member, their sign-in records (password account and Google link), their profile photo,
#            their sessions on every device, and reports about them
#   kept:    their map posts and comments, unlinked and shown as by "Former member", so replies and
#            discussions by other people survive

DEFAULT_PROFILE_PICTURE = "default/blankprof.png"


def _delete_sessions_of(member_pk):
    # the site keeps who is signed in inside Django's session table, so sign them out everywhere
    from django.contrib.sessions.models import Session

    for session in Session.objects.all().iterator():
        if session.get_decoded().get("user") == member_pk:
            session.delete()


def _delete_profile_photo(storage, name):
    if not name or name == DEFAULT_PROFILE_PICTURE:
        return
    storage.delete(name)
    # remove the member's now-empty media/users/<pk>/ folder too
    folder = os.path.dirname(name)
    if folder:
        try:
            os.rmdir(storage.path(folder))
        except (OSError, NotImplementedError):
            pass


def delete_member(member):
    from Janitor.models import UserReport
    from mapViewer.models import MapPost, PostComment

    member_pk = member.pk
    photo_storage, photo_name = member.pic.storage, member.pic.name

    with transaction.atomic():
        MapPost.objects.filter(author=member).update(author=None, author_deleted=True)
        PostComment.objects.filter(author=member).update(author=None)
        # the member's Django users: deleting one also deletes its password, its Google link and its
        # confirmed email address, which all hang from it
        user_ids = set(
            AccountCreation.objects.filter(member=member).exclude(user=None).values_list("user_id", flat=True)
        ) | set(
            AccountCreation.objects.filter(email__iexact=member.email).exclude(user=None).values_list("user_id", flat=True)
        )
        # ask the database, not the member we were handed, which may have been read before it had a user
        current_user_id = Member.objects.filter(pk=member.pk).values_list("user_id", flat=True).first()
        if current_user_id is not None:
            user_ids.add(current_user_id)
        AccountCreation.objects.filter(member=member).delete()
        AccountCreation.objects.filter(email__iexact=member.email).delete()
        get_user_model().objects.filter(pk__in=user_ids, is_staff=False).delete()
        UserReport.objects.filter(account=member).delete()
        _scrub_admin_history(member)
        member.delete()
        transaction.on_commit(lambda: _delete_profile_photo(photo_storage, photo_name))

    _delete_sessions_of(member_pk)


def _scrub_admin_history(member):
    # the Django admin's history log stores each changed object's name; replace it with the member number
    from django.contrib.admin.models import LogEntry
    from django.contrib.contenttypes.models import ContentType

    LogEntry.objects.filter(
        content_type=ContentType.objects.get_for_model(member), object_id=str(member.pk),
    ).update(object_repr=f"Member #{member.pk}")
