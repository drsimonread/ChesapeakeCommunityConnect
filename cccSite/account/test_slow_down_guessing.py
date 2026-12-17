# issue #116 (SEC-17): slowing down password guessing, plus rate limits and a honeypot on the
# sign-up, contact, comment and report forms
from unittest.mock import patch

from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse
from django.utils.html import escape

from boiler.models import Message
from cccSite import spam_protection
from Janitor.models import CommentReport, PostReport, UserReport
from mapViewer.models import MapPost, PostComment

from .models import AccountCreation, Member

GEO = {"lat": 38.19, "lng": -76.43}


class SlowDownGuessingTests(TestCase):
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        self.member = Member.objects.create(name="Sam", email="sam@example.com")
        account = AccountCreation(member=self.member, email="sam@example.com", username="sam",
                                  displayname="Sam", status="accepted", email_verified=True)
        account.set_password("right-password-1")
        account.save()

    def sign_in(self, password, username="sam", **extra):
        return self.client.post(reverse("account:signin_form"), {"username": username, "password": password}, **extra)

    def test_sixth_wrong_password_within_a_minute_is_refused(self):
        for _ in range(5):
            response = self.sign_in("wrong")
            self.assertContains(response, "The username or password is incorrect.")
        response = self.sign_in("wrong")
        self.assertEqual(response.status_code, 429)
        self.assertContains(response, "Too many sign-in attempts", status_code=429)

    def test_even_the_right_password_waits_until_the_minute_is_over(self):
        for _ in range(5):
            self.sign_in("wrong")
        self.assertEqual(self.sign_in("right-password-1").status_code, 429)
        self.assertNotIn("user", self.client.session)

        later = __import__("time").time() + 61
        with patch("cccSite.spam_protection.time.time", return_value=later):
            response = self.sign_in("right-password-1")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session["user"], self.member.pk)

    def test_sliding_window_not_calendar_minute(self):
        start = 1_000_000.0
        with patch("cccSite.spam_protection.time.time", return_value=start + 50):
            for _ in range(5):
                self.sign_in("wrong")
        # 20 seconds later is a new calendar minute, but still within 60 seconds of the failures
        with patch("cccSite.spam_protection.time.time", return_value=start + 70):
            self.assertEqual(self.sign_in("wrong").status_code, 429)

    def test_signing_in_resets_the_count(self):
        for _ in range(4):
            self.sign_in("wrong")
        self.assertEqual(self.sign_in("right-password-1").status_code, 302)
        self.client.post(reverse("account:signout"))
        for _ in range(4):
            self.sign_in("wrong")
        self.assertEqual(self.sign_in("right-password-1").status_code, 302)

    def test_username_case_does_not_get_around_the_limit(self):
        for name in ["sam", "SAM", "Sam", "sAm", "saM"]:
            self.sign_in("wrong", username=name)
        self.assertEqual(self.sign_in("wrong", username="SaM").status_code, 429)

    def test_one_address_trying_many_usernames_is_slowed_down(self):
        for i in range(20):
            self.sign_in("wrong", username=f"user{i}")
        self.assertEqual(self.sign_in("right-password-1").status_code, 429)
        # a different address is not affected
        self.assertEqual(self.sign_in("right-password-1", REMOTE_ADDR="10.0.0.9").status_code, 302)


class FormSpamTests(TestCase):
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        self.member = Member.objects.create(name="Commenter", email="c@example.com")
        self.other = Member.objects.create(name="Other", email="o@example.com")
        self.post = MapPost.objects.create(title="A post", content="c", description="d", geoCode=GEO,
                                           author=self.other, visibility=1)
        self.their_comment = PostComment.objects.create(post=self.post, author=self.other, content="hello")
        session = self.client.session
        session["user"], session["rank"], session["name"] = self.member.pk, 1, "Commenter"
        session.save()

    def contact(self, **extra):
        data = {"sender": "Pat", "email": "pat@example.com", "subject": "Hi", "message": "Hello there", **extra}
        return self.client.post(reverse("boiler:help"), data)

    def comment(self, **extra):
        return self.client.post(self.post.get_absolute_url, {"action": "comment", "content": "nice", **extra})

    def test_forms_include_the_honeypot(self):
        for url in [reverse("account:signup"), reverse("boiler:help"), self.post.get_absolute_url,
                    self.other.get_absolute_url]:
            self.assertContains(self.client.get(url), 'name="website"', msg_prefix=url)

    def test_honeypot_blocks_bots(self):
        self.contact(website="http://spam.example")
        self.comment(website="http://spam.example")
        self.client.post(self.post.get_absolute_url, {"action": "report", "post": self.post.pk,
                                                      "reason": "spam", "website": "x"})
        self.client.post(self.post.get_absolute_url, {"action": "report_comment", "comment": self.their_comment.pk,
                                                      "reason": "spam", "website": "x"})
        self.client.post(reverse("account:report_user"), {"reported_user_id": self.other.pk,
                                                          "reason": "spam", "website": "x"})
        signup = self.client.post(reverse("account:signup"), {
            "email": "bot@example.com", "username": "bot", "displayname": "Bot",
            "password": "longpassword1", "confirmpassword": "longpassword1", "website": "x"})
        self.assertContains(signup, spam_protection.SPAM_MESSAGE, status_code=429)
        self.assertFalse(Message.objects.exists())
        self.assertEqual(PostComment.objects.count(), 1)
        self.assertFalse(PostReport.objects.exists())
        self.assertFalse(CommentReport.objects.exists())
        self.assertFalse(UserReport.objects.exists())
        self.assertFalse(AccountCreation.objects.filter(username="bot").exists())

    def test_people_still_get_through(self):
        self.assertContains(self.contact(), "", status_code=200)
        self.comment()
        self.assertEqual(Message.objects.count(), 1)
        self.assertEqual(PostComment.objects.count(), 2)

    def test_contact_form_is_rate_limited(self):
        for i in range(5):
            self.contact(subject=f"Message {i}")
        response = self.contact(subject="One too many")
        self.assertContains(response, escape(spam_protection.TOO_OFTEN_MESSAGE), status_code=429)
        self.assertEqual(Message.objects.count(), 5)

    def test_comments_are_rate_limited(self):
        for i in range(10):
            self.comment(content=f"comment {i}")
        response = self.comment(content="one too many")
        self.assertContains(response, escape(spam_protection.TOO_OFTEN_MESSAGE))
        self.assertEqual(PostComment.objects.filter(author=self.member).count(), 10)

    def test_reports_are_rate_limited(self):
        for i in range(10):
            self.client.post(reverse("account:report_user"), {"reported_user_id": self.other.pk, "reason": f"r{i}"})
        response = self.client.post(reverse("account:report_user"), {"reported_user_id": self.other.pk, "reason": "more"})
        self.assertEqual(response.status_code, 429)
        self.assertEqual(UserReport.objects.count(), 10)

    def test_signup_is_rate_limited(self):
        for i in range(5):
            self.client.post(reverse("account:signup"), {"email": f"x{i}@example.com", "username": f"x{i}",
                                                         "displayname": "X", "password": "a", "confirmpassword": "b"})
        response = self.client.post(reverse("account:signup"), {"email": "y@example.com"})
        self.assertContains(response, escape(spam_protection.TOO_OFTEN_MESSAGE), status_code=429)


class ClientIpTests(TestCase):
    def ip(self, proxies, **meta):
        from django.test import RequestFactory
        with self.settings(RATELIMIT_PROXY_COUNT=proxies):
            return spam_protection.client_ip(RequestFactory().get("/", **meta))

    def test_direct_and_behind_a_proxy(self):
        self.assertEqual(self.ip(0, REMOTE_ADDR="1.2.3.4", HTTP_X_FORWARDED_FOR="9.9.9.9"), "1.2.3.4")
        # with one proxy, the address that proxy saw is the last one; anything before it could be faked
        self.assertEqual(self.ip(1, REMOTE_ADDR="10.0.0.1", HTTP_X_FORWARDED_FOR="9.9.9.9, 5.6.7.8"), "5.6.7.8")
