"""REQ-024: Moderators

An administrator can make a contributor a moderator, who can approve and deny forums and give
access to private forums.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. An administrator can give and take away the moderator role.
2. A moderator can do what REQ-021 to REQ-023 and REQ-015 allow, and cannot manage accounts or
   roles.
"""
from django.urls import reverse

import support


def member_form(member, **changes):
    """The fields of the "Edit user" form, filled in from a member."""
    data = {"name": member.name, "ranking": member.ranking, "email": member.email, "about": member.about}
    data.update(changes)
    return data


class Req024Moderators(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.administrator = support.make_member("Ann Admin", rank=support.ADMINISTRATOR)
        self.moderator = support.make_member("Mo Derator", rank=support.MODERATOR)
        self.member = support.make_member("Grace Hopper")

    def test_ac1_administrator_can_give_the_moderator_role(self):
        """AC 1: an administrator makes a member a moderator."""
        support.sign_in(self.client, self.administrator)

        self.client.post(
            reverse("Janitor:manage_user", args=[self.member.pk]),
            member_form(self.member, ranking=support.MODERATOR),
        )

        self.member.refresh_from_db()
        self.assertEqual(self.member.ranking, support.MODERATOR)

    def test_ac1_administrator_can_take_the_moderator_role_away(self):
        """AC 1: an administrator makes a moderator an ordinary member again."""
        support.sign_in(self.client, self.administrator)

        self.client.post(
            reverse("Janitor:manage_user", args=[self.moderator.pk]),
            member_form(self.moderator, ranking=support.MEMBER),
        )

        self.moderator.refresh_from_db()
        self.assertEqual(self.moderator.ranking, support.MEMBER)

    def test_ac2_moderator_can_open_the_list_of_pending_forums(self):
        """AC 2: a moderator can do what REQ-021 to REQ-023 allow."""
        support.sign_in(self.client, self.moderator)

        response = self.client.get(reverse("Janitor:pending_posts"))

        self.assertEqual(response.status_code, 200)

    def test_ac2_moderator_cannot_change_a_members_role(self):
        """AC 2: a moderator's attempt to promote a member changes nothing."""
        support.sign_in(self.client, self.moderator)

        self.client.post(
            reverse("Janitor:manage_user", args=[self.member.pk]),
            member_form(self.member, ranking=support.ADMINISTRATOR),
        )

        self.member.refresh_from_db()
        self.assertEqual(self.member.ranking, support.MEMBER)

    def test_ac2_moderator_cannot_open_the_list_of_members(self):
        """AC 2: managing accounts is for administrators only."""
        support.sign_in(self.client, self.moderator)

        response = self.client.get(reverse("Janitor:memberList"))

        self.assertNotEqual(response.status_code, 200)
