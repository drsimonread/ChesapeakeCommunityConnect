"""REQ-014: Say how the contributor is connected to the work

A contributor marks each forum to say whether they are the people doing the work or are
reporting it on their behalf, with consent.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The form has a required choice between "I am part of this work" and "I am posting on its
   behalf".
2. Choosing the second requires confirming that the people concerned have agreed.
3. The forum's page shows which was chosen.
"""
from django.urls import reverse

from mapViewer.models import MapPost

import support


class Req014ConnectionToTheWork(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        support.sign_in(self.client, self.member)
        self.url = reverse("account:create_forum")

    def test_ac1_the_choice_is_required(self):
        """AC 1: a forum submitted without the choice is not saved."""
        response = self.client.post(self.url, support.forum_form(associated=None))

        self.assertIn("associated", response.context["form"].errors)
        self.assertEqual(MapPost.objects.count(), 0)

    # The form asks "Is this forum associated with an organization?", which
    # is a different question from the one the requirement asks.
    @support.not_yet_built
    def test_ac1_the_choice_is_between_taking_part_and_posting_on_behalf(self):
        """AC 1: the form offers "I am part of this work" and "on its behalf"."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"(?i)part of this work")
        self.assertPageMatches(response, r"(?i)on (its|their) behalf")

    @support.not_yet_built
    def test_ac2_posting_on_behalf_asks_for_confirmation_of_agreement(self):
        """AC 2: the form asks the contributor to confirm that the people concerned agreed."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"(?i)have agreed|has agreed|agreed to")

    @support.not_yet_built
    def test_ac3_forums_page_shows_which_was_chosen(self):
        """AC 3: the forum's page says how its contributor is connected to the work."""
        forum = support.make_forum("Reef restoration", author=self.member)

        response = self.client.get(forum.get_absolute_url)

        self.assertPageMatches(response, r"(?i)part of this work|on (its|their) behalf")
