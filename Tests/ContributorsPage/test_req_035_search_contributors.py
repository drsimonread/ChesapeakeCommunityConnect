"""REQ-035: Search contributors

A visitor can search the contributors by name.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A search box at the top of the contributors page finds contributors whose names contain the
   text typed.
2. The results show each contributor's name and mission statement.
"""
from django.urls import reverse

import support


class Req035SearchContributors(support.RequirementTest):

    def setUp(self):
        super().setUp()
        support.make_member("Grace Hopper", about="We teach coding at the library.")
        support.make_member("Hedy Lamarr", about="Radio for everyone.")
        support.sign_in(self.client, support.make_member("Ada Lovelace"))
        self.url = reverse("account:account_list")

    def test_ac1_page_has_a_search_box(self):
        """AC 1: the contributors page has a search box."""
        response = self.client.get(self.url)

        self.assertPageHas(response, 'name="q"')

    def test_ac1_search_finds_names_containing_the_text(self):
        """AC 1: text from the middle of a name finds it, whatever its capitals."""
        response = self.client.get(self.url, {"q": "HOPP"})
        names = [member.name for member in response.context["users"]]

        self.assertEqual(names, ["Grace Hopper"])

    def test_ac2_results_show_name_and_mission_statement(self):
        """AC 2: each result shows the name and the mission statement."""
        response = self.client.get(self.url, {"q": "hopp"})

        self.assertPageHas(response, "Grace Hopper")
        self.assertPageHas(response, "We teach coding at the library.")
        self.assertPageLacks(response, "Radio for everyone.")
