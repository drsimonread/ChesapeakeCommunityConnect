"""REQ-036: Contributor profile

A contributor has a profile that says who they are, what they can offer, what they need and what
they would like to learn.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Creating an account prompts for a description covering skills, needs and questions.
2. The profile shows the description and the contributor's forums.
3. The profile shows a contact email address to visitors.
4. [Open question for the client: showing email addresses to the public needs each contributor's
   agreement.]
5. A contributor's email address is shown only when the contributor has agreed to it, and the
   choice starts as "not shown". (Assumed from the site as built; to be confirmed with the
   client.)
"""
from django.urls import reverse

import support


class Req036ContributorProfile(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.grace = support.make_member("Grace Hopper", about="Skills: teaching. Needs: laptops.")

    @support.not_yet_built
    def test_ac1_creating_an_account_prompts_for_a_description(self):
        """AC 1: sign-up asks for a description covering skills, needs and questions."""
        response = self.client.get(reverse("account:signup"))

        self.assertPageMatches(response, r"(?i)skills")
        self.assertPageMatches(response, r"(?i)needs")

    def test_ac2_profile_shows_the_description(self):
        """AC 2: the profile shows the contributor's description."""
        response = self.client.get(self.grace.get_absolute_url)

        self.assertPageHas(response, "Skills: teaching. Needs: laptops.")

    def test_ac2_profile_shows_the_contributors_approved_forums(self):
        """AC 2: the profile lists the contributor's approved forums, and not pending ones."""
        support.make_forum("Coding club", author=self.grace)
        support.make_forum("Unapproved idea", author=self.grace, visibility=support.PENDING)

        response = self.client.get(self.grace.get_absolute_url)

        self.assertPageHas(response, "Coding club")
        self.assertPageLacks(response, "Unapproved idea")

    def test_ac3_profile_shows_a_contact_email_address(self):
        """AC 3: a visitor sees the contributor's contact email address."""
        response = self.client.get(self.grace.get_absolute_url)

        self.assertPageHas(response, "grace.hopper@example.com")

    @support.open_question("showing email addresses to the public needs each contributor's agreement")
    def test_ac4_agreement_to_show_the_email_address(self):
        """AC 4: waits for the client."""
