"""REQ-027: Sign in

A contributor can sign in with their username and password.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The contributors page has a button labelled "Contributor Login".
2. Correct details sign the contributor in; wrong details show a message that does not say which
   was wrong.
3. Reading the map and the public pages never asks a visitor to sign in.
"""
from django.urls import reverse

from account.models import AccountCreation

import support


def make_accepted_account(username, password, member):
    """Make the username and password a member signs in with."""
    account = AccountCreation(
        username=username, email=member.email, displayname=member.name,
        status="accepted", email_verified=True, member=member,
    )
    account.set_password(password)
    account.save()
    return account


class Req027SignIn(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        make_accepted_account("ada", "correct horse battery", self.member)
        self.url = reverse("account:signin_form")

    @support.not_yet_built
    def test_ac1_contributors_page_has_the_login_button(self):
        """AC 1: the contributors page has a button labelled "Contributor Login"."""
        response = self.client.get(reverse("account:account_list"))

        self.assertPageHas(response, "Contributor Login")

    def test_ac2_correct_details_sign_the_contributor_in(self):
        """AC 2: the right username and password start a session for the member."""
        self.client.post(self.url, {"username": "ada", "password": "correct horse battery"})

        self.assertEqual(self.client.session.get("user"), self.member.pk)

    def test_ac2_wrong_password_does_not_sign_in(self):
        """AC 2: a wrong password starts no session."""
        self.client.post(self.url, {"username": "ada", "password": "a wrong password"})

        self.assertNotIn("user", self.client.session)

    def test_ac2_message_does_not_say_which_detail_was_wrong(self):
        """AC 2: a wrong password and an unknown username get the same message."""
        wrong_password = self.client.post(self.url, {"username": "ada", "password": "a wrong password"})
        unknown_username = self.client.post(self.url, {"username": "nobody", "password": "a wrong password"})

        self.assertEqual(wrong_password.context["error"], unknown_username.context["error"])
        self.assertPageHas(wrong_password, wrong_password.context["error"])

    def test_ac3_public_pages_never_ask_for_a_sign_in(self):
        """AC 3: the map and the public pages open for a visitor who has not signed in."""
        forum = support.make_forum("Reef restoration", author=self.member)
        public_pages = [
            reverse("mapViewer:default"),
            reverse("boiler:about"),
            reverse("boiler:help"),
            reverse("account:account_list"),
            forum.get_absolute_url,
        ]

        for address in public_pages:
            with self.subTest(page=address):
                self.assertEqual(self.client.get(address).status_code, 200)
