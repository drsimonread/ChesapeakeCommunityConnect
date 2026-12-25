"""REQ-033: List of contributors

A visitor can see a list of the registered contributors, each with a name and mission statement.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The contributors page lists every accepted contributor with their name and mission statement.
2. Individuals and organisations can be told apart.
3. Choosing a contributor opens their profile (REQ-036).
"""
from django.urls import reverse

import support


class Req033ListOfContributors(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.grace = support.make_member("Grace Hopper", about="We teach coding at the library.")
        self.url = reverse("account:account_list")

    # A visitor who has not signed in is told to sign in before the list is shown.
    @support.not_yet_built
    def test_ac1_visitor_sees_each_contributors_name_and_mission(self):
        """AC 1: the page lists contributors, with name and mission statement, to any visitor."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Grace Hopper")
        self.assertPageHas(response, "We teach coding at the library.")
        self.assertPageLacks(response, "You need to sign in to view the contributors page")

    def test_ac1_signed_in_contributor_sees_each_name_and_mission(self):
        """AC 1: a signed-in contributor sees the names and mission statements."""
        support.sign_in(self.client, support.make_member("Ada Lovelace"))

        response = self.client.get(self.url)

        self.assertPageHas(response, "Grace Hopper")
        self.assertPageHas(response, "We teach coding at the library.")

    @support.not_yet_built
    def test_ac2_individuals_and_organisations_can_be_told_apart(self):
        """AC 2: the list says which contributors are individuals and which are organisations."""
        support.nothing_to_test_yet(self, "a member has no record of being an individual or an organisation")

    def test_ac3_choosing_a_contributor_opens_their_profile(self):
        """AC 3: each contributor in the list links to a profile page that opens."""
        support.sign_in(self.client, support.make_member("Ada Lovelace"))

        response = self.client.get(self.url)
        profile = self.client.get(self.grace.get_absolute_url)

        self.assertPageHas(response, 'href="%s"' % self.grace.get_absolute_url)
        self.assertEqual(profile.status_code, 200)
