"""REQ-022: Approve a forum

A moderator or administrator can approve a pending forum, which publishes it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Approving a forum makes it visible on the site and gives it a pin.
2. The contributor is sent an email saying that it was approved.
"""
import json

from django.core import mail
from django.urls import reverse

import support


class Req022ApproveAForum(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.author, visibility=support.PENDING)
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

    def approve(self):
        return self.client.post(reverse("Janitor:pending_posts"), {"pk": self.forum.pk, "action": "approve"})

    def test_ac1_approving_makes_the_forum_visible(self):
        """AC 1: an approved forum is visible."""
        self.approve()

        self.forum.refresh_from_db()
        self.assertEqual(self.forum.visibility, support.APPROVED)

    def test_ac1_approved_forum_gets_a_pin(self):
        """AC 1: after approval the forum is given to the map."""
        self.approve()

        response = self.client.get(reverse("mapViewer:default"))
        pins = [pin["pk"] for pin in json.loads(response.context["widgets"])]

        self.assertIn(self.forum.pk, pins)

    def test_ac1_ordinary_member_cannot_approve(self):
        """AC 1, with REQ-024: an ordinary member's attempt changes nothing."""
        support.sign_in(self.client, self.author)

        self.approve()

        self.forum.refresh_from_db()
        self.assertEqual(self.forum.visibility, support.PENDING)

    @support.not_yet_built
    def test_ac2_contributor_is_sent_an_email(self):
        """AC 2: the contributor gets an email saying the forum was approved."""
        self.approve()

        # Django keeps the emails a test sends in mail.outbox instead of sending them.
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [self.author.email])
        self.assertIn("approved", mail.outbox[0].body.lower())
