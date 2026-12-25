"""REQ-026: Sign up as a contributor

A visitor can ask for a contributor account.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The contributors page has a button labelled "Contributor Sign Up", with a short explanation
   headed "Do you want to contribute?".
2. Sign-up asks for a username, a password, an email address and a display name.
3. The email address must be confirmed through a link sent to it.
4. The request then waits for an administrator (REQ-028).
"""
import re

from django.core import mail
from django.urls import reverse

from account.models import AccountCreation

import support


def sign_up_form(**changes):
    """The sign-up form, filled in. Pass a field by name to change it."""
    data = {
        "email": "ada@example.com",
        "username": "ada",
        "displayname": "Ada Lovelace",
        "password": "correct horse battery",
        "confirmpassword": "correct horse battery",
    }
    data.update(changes)
    return data


def link_in(email):
    """The first web address in an email, as a path the test client can open."""
    address = re.search(r"https?://[^/\s]+(/\S+)", email.body)
    return address.group(1)


class Req026SignUpAsAContributor(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.url = reverse("account:signup")

    @support.not_yet_built
    def test_ac1_contributors_page_has_the_sign_up_button_and_explanation(self):
        """AC 1: the contributors page has "Contributor Sign Up" under "Do you want to contribute?"."""
        response = self.client.get(reverse("account:account_list"))

        self.assertPageHas(response, "Contributor Sign Up")
        self.assertPageHas(response, "Do you want to contribute?")

    def test_ac2_sign_up_asks_for_the_four_details(self):
        """AC 2: the form has a username, a password, an email address and a display name."""
        response = self.client.get(self.url)

        for field in ("username", "password", "email", "displayname"):
            with self.subTest(field=field):
                self.assertPageHas(response, 'name="%s"' % field)

    def test_ac2_each_detail_is_required(self):
        """AC 2: leaving any one of them out makes no account request."""
        for field in ("username", "password", "email", "displayname"):
            with self.subTest(left_out=field):
                self.client.post(self.url, sign_up_form(**{field: ""}))

                self.assertEqual(AccountCreation.objects.count(), 0)

    def test_ac2_passwords_that_differ_make_no_request(self):
        """AC 2: the password is typed twice, and the two must agree."""
        self.client.post(self.url, sign_up_form(confirmpassword="something else entirely"))

        self.assertEqual(AccountCreation.objects.count(), 0)

    def test_ac3_a_link_is_sent_to_the_email_address(self):
        """AC 3: signing up sends one email, to the address given, with a link."""
        self.client.post(self.url, sign_up_form())

        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["ada@example.com"])
        self.assertIn("/account/verify-email/", mail.outbox[0].body)

    def test_ac3_address_is_unconfirmed_until_the_link_is_opened(self):
        """AC 3: the address counts as confirmed only after the link is opened."""
        self.client.post(self.url, sign_up_form())
        request = AccountCreation.objects.get()
        self.assertFalse(request.email_verified)

        self.client.get(link_in(mail.outbox[0]))

        request.refresh_from_db()
        self.assertTrue(request.email_verified)

    def test_ac4_request_waits_for_an_administrator(self):
        """AC 4: after confirming the address the request is still pending, and cannot sign in."""
        self.client.post(self.url, sign_up_form())
        self.client.get(link_in(mail.outbox[0]))

        request = AccountCreation.objects.get()
        self.assertEqual(request.status, "pending")

        self.client.post(
            reverse("account:signin_form"), {"username": "ada", "password": "correct horse battery"}
        )
        self.assertNotIn("user", self.client.session)
