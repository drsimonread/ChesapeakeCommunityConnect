"""Sign-in rests on Django's users, as it does in CDSpecCollab.

These tests check the joins between this site's own records (a member, an
account request) and the Django user that holds the password and the
signed-in session, and the two jobs given to django-allauth: confirming an
email address and keeping the link to a Google account.
"""
from urllib.parse import urlsplit

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import identify_hasher
from django.core import mail
from django.test import TestCase
from django.urls import reverse

from .models import AccountCreation, Member, google_identity_of, link_google, member_for_google_id
from .services import approve_signup, delete_member, user_for

User = get_user_model()

SIGN_UP = {
    "email": "grace@example.com",
    "username": "grace",
    "displayname": "Grace Hopper",
    "password": "a long password",
    "confirmpassword": "a long password",
}


def accepted_account(username="ada", password="correct horse battery"):
    """An account request that is confirmed and accepted, with its member."""
    account = AccountCreation(
        email=username + "@example.com", username=username, displayname=username.title(),
        status="pending", email_verified=True,
    )
    account.set_password(password)
    account.save()
    approve_signup(account)
    return account


class PasswordLivesOnTheDjangoUser(TestCase):

    def test_setting_a_password_makes_a_django_user(self):
        """The first password makes a user with the account's username and address."""
        account = accepted_account()

        user = User.objects.get(username="ada")

        self.assertEqual(account.user, user)
        self.assertEqual(user.email, "ada@example.com")
        self.assertTrue(user.check_password("correct horse battery"))

    def test_password_is_hashed_with_bcrypt(self):
        """The site's passwords are still hashed with bcrypt, now by Django's user."""
        account = accepted_account()

        self.assertEqual(identify_hasher(account.user.password).algorithm, "bcrypt_sha256")

    def test_approval_links_the_member_to_the_same_user(self):
        """The member made on approval signs in as the account's user."""
        account = accepted_account()

        self.assertEqual(account.member.user, account.user)


class SigningInUsesDjango(TestCase):

    def sign_in(self, password="correct horse battery"):
        return self.client.post(reverse("users:signin_form"), {"username": "ada", "password": password})

    def test_right_password_signs_the_django_user_in(self):
        """After signing in, Django itself knows who the visitor is."""
        account = accepted_account()

        self.sign_in()

        self.assertEqual(int(self.client.session["_auth_user_id"]), account.user.pk)
        self.assertEqual(self.client.session["user"], account.member.pk)

    def test_wrong_password_signs_nobody_in(self):
        accepted_account()

        self.sign_in("a wrong password")

        self.assertNotIn("_auth_user_id", self.client.session)

    def test_signing_out_signs_the_django_user_out(self):
        accepted_account()
        self.sign_in()

        self.client.post(reverse("users:signout"))

        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertNotIn("user", self.client.session)

    def test_a_change_of_rank_reaches_the_session_on_the_next_request(self):
        """A member banned while signed in is treated as banned at once."""
        account = accepted_account()
        self.sign_in()
        Member.objects.filter(pk=account.member.pk).update(ranking=-1)

        self.client.get(reverse("users:default"))

        self.assertEqual(self.client.session["rank"], -1)

    def test_a_deleted_member_is_signed_out_everywhere(self):
        """Deleting a member deletes their user, so every device is signed out."""
        account = accepted_account()
        self.sign_in()

        delete_member(account.member)
        self.client.get(reverse("users:default"))

        self.assertFalse(User.objects.filter(username="ada").exists())
        self.assertNotIn("_auth_user_id", self.client.session)


class EmailIsConfirmedByAllauth(TestCase):

    def test_sign_up_records_an_unconfirmed_address(self):
        self.client.post(reverse("users:signup"), SIGN_UP)

        address = EmailAddress.objects.get(email="grace@example.com")

        self.assertFalse(address.verified)
        self.assertEqual(address.user, AccountCreation.objects.get(username="grace").user)

    def test_opening_the_link_confirms_the_address_and_the_request(self):
        self.client.post(reverse("users:signup"), SIGN_UP)
        link = [line for line in mail.outbox[0].body.splitlines() if line.startswith("http")][0]

        self.client.get(urlsplit(link).path)

        self.assertTrue(EmailAddress.objects.get(email="grace@example.com").verified)
        self.assertTrue(AccountCreation.objects.get(username="grace").email_verified)

    def test_a_wrong_link_confirms_nothing(self):
        self.client.post(reverse("users:signup"), SIGN_UP)

        response = self.client.get("/account/verify-email/not-a-real-key/")

        self.assertContains(response, "invalid or has expired")
        self.assertFalse(AccountCreation.objects.get(username="grace").email_verified)

    def test_a_confirmed_request_still_waits_for_approval(self):
        """Confirming the address does not let anybody sign in: an administrator must accept first."""
        self.client.post(reverse("users:signup"), SIGN_UP)
        link = [line for line in mail.outbox[0].body.splitlines() if line.startswith("http")][0]
        self.client.get(urlsplit(link).path)

        self.client.post(reverse("users:signin_form"), {"username": "grace", "password": "a long password"})

        self.assertNotIn("_auth_user_id", self.client.session)


class GoogleLinkIsAnAllauthSocialAccount(TestCase):

    def test_linking_google_makes_a_social_account_on_the_members_user(self):
        account = accepted_account()

        link_google(account.member, "google-number-1")

        link = SocialAccount.objects.get(provider="google", uid="google-number-1")
        self.assertEqual(link.user, account.user)
        self.assertEqual(member_for_google_id("google-number-1"), account.member)
        self.assertEqual(google_identity_of(account.member), link)

    def test_a_member_with_no_user_is_given_one_with_no_usable_password(self):
        """A member who only ever signs in with Google has a user nobody can sign in to by password."""
        member = Member.objects.create(name="Linus", email="linus@example.com")

        user = user_for(member)

        self.assertFalse(user.has_usable_password())
        self.assertEqual(Member.objects.get(pk=member.pk).user, user)

    def test_a_member_is_never_given_a_second_user(self):
        account = accepted_account()
        Member.objects.filter(pk=account.member.pk).update(user=None)

        user = user_for(Member.objects.get(pk=account.member.pk))

        self.assertEqual(user, account.user)
        self.assertEqual(User.objects.count(), 1)


class SignInTakesAUsernameOrAnEmailAddress(TestCase):
    """Both sites' sign-in boxes take either, so a member need remember only one."""

    def test_email_address_and_right_password_sign_in(self):
        account = accepted_account()

        self.client.post(reverse("users:signin_form"), {
            "username": "ada@example.com", "password": "correct horse battery",
        })

        self.assertEqual(int(self.client.session["_auth_user_id"]), account.user.pk)

    def test_email_address_and_wrong_password_do_not(self):
        accepted_account()

        self.client.post(reverse("users:signin_form"), {
            "username": "ada@example.com", "password": "a wrong password",
        })

        self.assertNotIn("_auth_user_id", self.client.session)


class TheUserModelIsTheSharedOne(TestCase):
    """users.User is Django's user plus a name, the same model CDSpecCollab has."""

    def test_user_model_is_users_user_with_a_name(self):
        self.assertEqual(User._meta.label, "users.User")
        self.assertEqual(User._meta.get_field("name").max_length, 255)
