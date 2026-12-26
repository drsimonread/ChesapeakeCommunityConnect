"""REQ-031: Stop a member contributing

An administrator can ban a member, which keeps the account but stops it posting.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Each member in the list has a control to ban them, which asks for confirmation.
2. A banned member cannot create forums, posts or comments.
3. The banned account's username and email address cannot be used for a new account.
4. [Open question for the client: every SRS says the button is labelled "Delete" and removes the
   account from the database; the meeting of March 4, 2024 says to keep the account. Which is
   wanted, and what happens to the member's forums?]
5. A banned member cannot sign in, and a session that is open when the ban is made ends at the
   member's next request.
6. A banned member is not in the list of contributors, and their profile page is not found.
"""
from django.urls import reverse

from account.models import AccountCreation
from mapViewer.models import MapPost, PostComment

import support


class Req031StopAMemberContributing(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.banned = support.make_member("Barred Member", rank=support.BANNED)
        account = AccountCreation(
            username="barred", email=self.banned.email, displayname=self.banned.name,
            status="accepted", email_verified=True, member=self.banned,
        )
        account.set_password("correct horse battery")
        account.save()

    @support.manual("M-031-1")
    def test_ac1_ban_control_asks_for_confirmation(self):
        """AC 1: a person checks that banning asks "are you sure?"."""

    def test_ac1_administrator_can_ban_a_member(self):
        """AC 1: an administrator can set a member's type to banned."""
        member = support.make_member("Grace Hopper")
        support.sign_in(self.client, support.make_member("Ann Admin", rank=support.ADMINISTRATOR))

        self.client.post(reverse("Janitor:manage_user", args=[member.pk]), {
            "name": member.name, "email": member.email, "about": "", "ranking": support.BANNED,
        })

        member.refresh_from_db()
        self.assertEqual(member.ranking, support.BANNED)

    # A banned member can still sign in, and the site then treats them as an
    # ordinary member.
    @support.not_yet_built
    def test_ac2_banned_member_cannot_create_a_forum(self):
        """AC 2: a forum submitted by a banned member is not saved."""
        support.sign_in(self.client, self.banned)

        self.client.post(reverse("account:create_forum"), support.forum_form())

        self.assertEqual(MapPost.objects.count(), 0)

    @support.not_yet_built
    def test_ac2_banned_member_cannot_comment(self):
        """AC 2: a comment by a banned member is not saved."""
        forum = support.make_forum("Reef restoration")
        support.sign_in(self.client, self.banned)

        self.client.post(forum.get_absolute_url, {"action": "comment", "content": "Still here."})

        self.assertEqual(PostComment.objects.count(), 0)

    def test_ac3_banned_email_address_cannot_be_used_again(self):
        """AC 3: nobody can sign up with a banned member's email address."""
        self.client.post(reverse("account:signup"), {
            "email": self.banned.email, "username": "newname", "displayname": "New Name",
            "password": "another long password", "confirmpassword": "another long password",
        })

        self.assertFalse(AccountCreation.objects.filter(username="newname").exists())

    def test_ac3_banned_username_cannot_be_used_again(self):
        """AC 3: nobody can sign up with a banned member's username."""
        self.client.post(reverse("account:signup"), {
            "email": "fresh@example.com", "username": "barred", "displayname": "New Name",
            "password": "another long password", "confirmpassword": "another long password",
        })

        self.assertFalse(AccountCreation.objects.filter(email="fresh@example.com").exists())

    @support.open_question('is the account kept (March 4, 2024) or deleted (every SRS), and what happens to its forums?')
    def test_ac4_ban_or_delete(self):
        """AC 4: waits for the client."""
