"""Move sign-in onto Django's users, as CDSpecCollab has it.

Three steps, in this order:

1. add the links from a member and from an account request to a Django user;
2. carry every existing account across: each password account gets a Django
   user holding its password (already hashed, so nobody has to choose a new
   one), its confirmed address is recorded with django-allauth, and each
   Google link becomes a django-allauth social account;
3. remove what the old arrangement kept for itself: the password column and
   the table of Google links.
"""
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


def unique_username(User, wanted):
    """A username nobody has yet, starting from the one wanted."""
    username = (wanted or "member").strip().lower()[:140] or "member"
    candidate = username
    suffix = 1
    while User.objects.filter(username=candidate).exists():
        suffix += 1
        candidate = "%s-%d" % (username, suffix)
    return candidate


def carry_accounts_across(apps, schema_editor):
    User = apps.get_model(*settings.AUTH_USER_MODEL.split("."))
    Member = apps.get_model("account", "Member")
    AccountCreation = apps.get_model("account", "AccountCreation")
    GLogIn = apps.get_model("account", "GLogIn")
    EmailAddress = apps.get_model("allauth_account", "EmailAddress")
    SocialAccount = apps.get_model("socialaccount", "SocialAccount")

    for account in AccountCreation.objects.filter(user=None):
        user = User.objects.create(
            username=unique_username(User, account.username),
            email=account.email,
            password=account.password,  # the hash, exactly as it was stored
        )
        account.user = user
        account.save(update_fields=["user"])
        EmailAddress.objects.create(
            user=user, email=account.email, primary=True, verified=account.email_verified,
        )
        if account.member_id is not None:
            Member.objects.filter(pk=account.member_id, user=None).update(user=user)

    for link in GLogIn.objects.all():
        member = link.referTo
        if member.user_id is None:
            # a member who has only ever signed in with Google: a user with no usable password
            user = User.objects.create(
                username=unique_username(User, member.email.split("@")[0]),
                email=member.email,
                password="!",
            )
            EmailAddress.objects.create(user=user, email=member.email, primary=True, verified=True)
            member.user = user
            member.save(update_fields=["user"])
        SocialAccount.objects.get_or_create(
            provider="google", uid=link.googleID, defaults={"user_id": member.user_id},
        )


class Migration(migrations.Migration):

    dependencies = [
        ("account", "0058_alter_member_name"),
        ("allauth_account", "0001_initial"),
        ("socialaccount", "0006_alter_socialaccount_extra_data"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name="accountcreation",
            name="user",
            field=models.OneToOneField(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name="signup_request",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AddField(
            model_name="member",
            name="user",
            field=models.OneToOneField(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="member",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        # there is no way back: the old password column is gone once this has run
        migrations.RunPython(carry_accounts_across, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="accountcreation",
            name="password",
        ),
        migrations.DeleteModel(
            name="gLogIn",
        ),
    ]
