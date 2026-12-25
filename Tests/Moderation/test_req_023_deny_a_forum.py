"""REQ-023: Deny a forum, with a reason

A moderator or administrator can deny a pending forum, giving a reason.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Denying requires a reason.
2. A denied forum is not shown on the site.
3. The contributor is sent an email saying that it was denied, with the reason.
4. The contributor can submit a new forum.
5. [Open question for the client: appeals against a denial were mentioned on Sept. 23, 2024; how
   should one work?]
"""
import json

from django.core import mail
from django.urls import reverse

from mapViewer.models import MapPost

import support


class Req023DenyAForum(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.author, visibility=support.PENDING)
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

    def deny(self, **extra):
        data = {"pk": self.forum.pk, "action": "reject"}
        data.update(extra)
        return self.client.post(reverse("Janitor:pending_posts"), data)

    @support.not_yet_built
    def test_ac1_denying_without_a_reason_is_refused(self):
        """AC 1: with no reason given, the forum stays pending."""
        self.deny()

        self.forum.refresh_from_db()
        self.assertEqual(self.forum.visibility, support.PENDING)

    def test_ac2_denied_forum_is_not_shown(self):
        """AC 2: a denied forum is not given to the map."""
        self.deny(reason="This is an advertisement.")

        self.forum.refresh_from_db()
        response = self.client.get(reverse("mapViewer:default"))
        pins = [pin["pk"] for pin in json.loads(response.context["widgets"])]
        self.assertEqual(self.forum.visibility, support.DENIED)
        self.assertNotIn(self.forum.pk, pins)

    @support.not_yet_built
    def test_ac3_contributor_is_sent_an_email_with_the_reason(self):
        """AC 3: the contributor gets an email with the reason for the denial."""
        self.deny(reason="This is an advertisement.")

        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [self.author.email])
        self.assertIn("This is an advertisement.", mail.outbox[0].body)

    def test_ac4_contributor_can_submit_a_new_forum(self):
        """AC 4: after a denial the contributor can submit again."""
        self.deny(reason="This is an advertisement.")
        support.sign_in(self.client, self.author)

        self.client.post(reverse("account:create_forum"), support.forum_form(title="Second attempt"))

        self.assertTrue(MapPost.objects.filter(title="Second attempt", visibility=support.PENDING).exists())

    @support.open_question("how should an appeal against a denial work?")
    def test_ac5_appeals(self):
        """AC 5: waits for the client."""
