# issue #115 (SEC-16): a new session id at sign-in, an idle time-out, and ?next= only to this site
from datetime import timedelta
from unittest.mock import patch

from django.conf import settings
from django.contrib.sessions.models import Session
from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import AccountCreation, GLogIn, Member

EVIL = "https://evil.example"


class SessionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        self.member = Member.objects.create(name="Sam", email="sam@example.com")
        account = AccountCreation(member=self.member, email="sam@example.com", username="sam",
                                  displayname="Sam", status="accepted", email_verified=True)
        account.set_password("right-password-1")
        account.save()
        GLogIn.objects.create(googleID="google-sam", referTo=self.member)

    def session_key_before_sign_in(self):
        session = self.client.session
        session["visited"] = True  # an anonymous session, as an attacker could plant
        session.save()
        return session.session_key

    def sign_in(self, **data):
        return self.client.post(reverse("account:signin_form"),
                                {"username": "sam", "password": "right-password-1", **data})

    def google_sign_in(self, state=""):
        self.client.cookies["g_csrf_token"] = "tok"
        claims = {"sub": "google-sam", "email": "sam@example.com", "email_verified": True, "name": "Sam"}
        with patch("account.views.id_token.verify_oauth2_token", return_value=claims):
            return self.client.post(reverse("account:authG"),
                                    {"credential": "c", "g_csrf_token": "tok", "state": state})

    # ---- session id changes at sign-in
    def test_session_id_changes_at_password_sign_in(self):
        before = self.session_key_before_sign_in()
        self.assertEqual(self.sign_in().status_code, 302)
        after = self.client.session.session_key
        self.assertNotEqual(before, after)
        self.assertFalse(Session.objects.filter(session_key=before).exists())
        self.assertEqual(self.client.session["user"], self.member.pk)
        self.assertTrue(self.client.session["visited"])  # data before sign-in is kept

    def test_session_id_changes_at_google_sign_in(self):
        before = self.session_key_before_sign_in()
        self.assertEqual(self.google_sign_in().status_code, 302)
        self.assertNotEqual(before, self.client.session.session_key)
        self.assertEqual(self.client.session["user"], self.member.pk)

    def test_a_planted_session_id_is_useless_after_sign_in(self):
        planted = self.session_key_before_sign_in()
        self.sign_in()
        attacker = self.client_class()
        attacker.cookies[settings.SESSION_COOKIE_NAME] = planted
        response = attacker.get(reverse("account:manage"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account:signin"), response.url)

    # ---- ?next= is followed only when it stays on this site
    def test_evil_next_is_ignored_at_password_sign_in(self):
        for bad in [EVIL, "//evil.example", "https:evil.example", "javascript:alert(1)"]:
            self.client.post(reverse("account:signout"))
            response = self.sign_in(next=bad)
            self.assertRedirects(response, reverse("account:default"), fetch_redirect_response=False,
                                 msg_prefix=bad)

    def test_evil_next_is_ignored_when_already_signed_in(self):
        self.sign_in()
        for url in [reverse("account:signin"), reverse("account:signin_form")]:
            response = self.client.get(url, {"next": EVIL})
            self.assertRedirects(response, reverse("account:default"), fetch_redirect_response=False)

    def test_evil_next_is_ignored_at_google_sign_in(self):
        response = self.google_sign_in(state=EVIL)
        self.assertRedirects(response, reverse("account:default"), fetch_redirect_response=False)

    def test_next_on_this_site_is_followed(self):
        response = self.sign_in(next=reverse("account:manage"))
        self.assertRedirects(response, reverse("account:manage"), fetch_redirect_response=False)

    # ---- idle time-out
    def test_sessions_expire_after_two_idle_hours(self):
        self.assertEqual(settings.SESSION_COOKIE_AGE, 2 * 60 * 60)
        self.assertTrue(settings.SESSION_SAVE_EVERY_REQUEST)
        self.sign_in()
        cookie = self.client.cookies[settings.SESSION_COOKIE_NAME]
        self.assertEqual(int(cookie["max-age"]), 2 * 60 * 60)

    def test_using_the_site_restarts_the_clock(self):
        self.sign_in()
        key = self.client.session.session_key
        Session.objects.filter(session_key=key).update(expire_date=timezone.now() + timedelta(minutes=5))
        self.client.get(reverse("account:manage"))
        expires = Session.objects.get(session_key=self.client.session.session_key).expire_date
        self.assertGreater(expires, timezone.now() + timedelta(hours=1, minutes=55))

    def test_idle_session_is_signed_out(self):
        self.sign_in()
        Session.objects.filter(session_key=self.client.session.session_key).update(
            expire_date=timezone.now() - timedelta(seconds=1))
        response = self.client.get(reverse("account:manage"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account:signin"), response.url)
