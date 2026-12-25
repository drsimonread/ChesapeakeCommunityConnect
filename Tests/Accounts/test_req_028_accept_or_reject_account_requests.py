"""REQ-028: Accept or reject account requests

An administrator can accept or reject each request for a contributor account.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The administration pages have a section labelled "User Requests", listing requests oldest
   first.
2. Each request has "Accept" and "Reject".
3. An accepted account can sign in and contribute; a rejected one cannot.
4. [Open question for the client: on March 4, 2024 the client wanted verification to be
   something administrators send out, not a public application. Does public sign-up (REQ-026)
   stay?]
"""
from django.contrib.auth import get_user_model
from django.urls import reverse

from account.models import AccountCreation

import support


class Req028AcceptOrRejectAccountRequests(support.RequirementTest):
    """Account requests are handled in Django's own administration site, at
    /DJadmin/, by a person with a Django superuser account."""

    def setUp(self):
        super().setUp()
        self.request = AccountCreation(
            username="ada", email="ada@example.com", displayname="Ada Lovelace",
            status="pending", email_verified=True,
        )
        self.request.set_password("correct horse battery")
        self.request.save()
        superuser = get_user_model().objects.create_superuser("site-admin", "admin@example.com", "a long password")
        self.client.force_login(superuser)
        self.list_url = reverse("admin:account_accountcreation_changelist")

    def choose(self, action):
        """Tick the request in the list and apply one of the list's actions."""
        return self.client.post(self.list_url, {"action": action, "_selected_action": [self.request.pk]})

    def try_to_sign_in(self):
        self.client.logout()
        self.client.post(
            reverse("account:signin_form"), {"username": "ada", "password": "correct horse battery"}
        )
        return "user" in self.client.session

    @support.not_yet_built
    def test_ac1_section_is_labelled_user_requests(self):
        """AC 1: the section is labelled "User Requests"."""
        response = self.client.get(self.list_url)

        self.assertPageHas(response, "User Requests")

    def test_ac1_requests_are_listed(self):
        """AC 1: the pending request is in the list."""
        response = self.client.get(self.list_url)

        self.assertPageHas(response, "ada@example.com")

    def test_ac2_each_request_can_be_accepted_or_rejected(self):
        """AC 2: the list offers "Accept" and "Reject"."""
        response = self.client.get(self.list_url)

        self.assertPageMatches(response, r"(?i)accept")
        self.assertPageMatches(response, r"(?i)reject")

    def test_ac3_accepted_account_can_sign_in(self):
        """AC 3: after "Accept" the contributor can sign in."""
        self.choose("accept_requests")

        self.assertTrue(self.try_to_sign_in())

    def test_ac3_rejected_account_cannot_sign_in(self):
        """AC 3: after "Reject" the contributor cannot sign in."""
        self.choose("reject_requests")

        self.assertFalse(self.try_to_sign_in())

    @support.open_question("does public sign-up stay, or do administrators send out invitations?")
    def test_ac4_whether_public_sign_up_stays(self):
        """AC 4: waits for the client."""
