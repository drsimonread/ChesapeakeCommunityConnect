"""REQ-010: Search forums

A visitor can search the forums by words in them.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A search box on the map page finds forums whose title or description contains the words
   typed.
2. The results can be sorted by date created and by date last changed.
3. [Open question for the client: sorting by date was a "should" (not a priority) on Sept. 23,
   2024.]
"""
from django.urls import reverse

import support


class Req010SearchForums(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.by_title = support.make_forum("Osprey nest watch", content="Volunteers count chicks.")
        self.by_description = support.make_forum("Spring survey", content="We look for osprey along the river.")
        self.other = support.make_forum("Community orchard", content="Apples and pears.")

    def test_ac1_search_box_is_on_the_map_page(self):
        """AC 1: the map page has a search box."""
        response = self.client.get(reverse("mapViewer:default"))

        self.assertPageHas(response, 'name="q"')

    def test_ac1_search_finds_words_in_the_title_or_description(self):
        """AC 1: a word is found in a title and in a description, whatever its capitals."""
        response = self.client.get(reverse("mapViewer:default"), {"q": "OSPREY"})

        self.assertEqual(response.context["matching_ids"], {self.by_title.pk, self.by_description.pk})

    def test_ac1_search_does_not_find_forums_waiting_for_approval(self):
        """AC 1, with REQ-002: a pending forum is never a search result."""
        support.make_forum("Osprey rescue", visibility=support.PENDING)

        response = self.client.get(reverse("mapViewer:default"), {"q": "osprey"})

        self.assertEqual(response.context["matching_ids"], {self.by_title.pk, self.by_description.pk})

    @support.not_yet_built
    def test_ac2_results_can_be_sorted_by_date(self):
        """AC 2: the search results page offers sorting by date."""
        response = self.client.get(reverse("mapViewer:post_list"), {"q": "osprey"})

        self.assertPageMatches(response, r"(?i)sort")
        self.assertPageMatches(response, r"(?i)date")

    @support.open_question('sorting by date was a "should" (not a priority) on Sept. 23, 2024')
    def test_ac3_priority_of_sorting(self):
        """AC 3: waits for the client."""
