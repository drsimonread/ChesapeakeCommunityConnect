"""REQ-007: Filter pins by tag

A visitor can choose tags to show only the pins of forums with those tags.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A filter panel lists the tags, to the left of the map on a wide screen.
2. Choosing or clearing a tag changes the pins straight away, with no "Submit" button.
3. A forum can have several tags, and appears when any chosen tag matches.
4. One control clears every filter.
"""
import re

from django.urls import reverse

import support


def filter_form(response):
    """The HTML of the filter form on the map page."""
    form = re.search(r'<form[^>]*class="map-search-form".*?</form>', support.page_text(response), re.S)
    return form.group(0) if form else ""


class Req007FilterPinsByTag(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.oysters = support.make_tag("Oysters")
        self.trees = support.make_tag("Tree planting")
        self.reef = support.make_forum("Reef restoration", tags=[self.oysters])
        self.orchard = support.make_forum("Community orchard", tags=[self.trees])
        self.untagged = support.make_forum("Litter pick")

    def matching(self, **query):
        """The forums the map page marks as matching these filters."""
        response = self.client.get(reverse("mapViewer:default"), query)
        return response.context["matching_ids"]

    def test_ac1_filter_panel_lists_the_tags(self):
        """AC 1: every tag is offered in the filter panel."""
        form = filter_form(self.client.get(reverse("mapViewer:default")))

        self.assertIn("Oysters", form)
        self.assertIn("Tree planting", form)

    def test_ac2_choosing_a_tag_changes_the_pins(self):
        """AC 2: with one tag chosen, only forums with that tag match."""
        self.assertEqual(self.matching(t=[self.oysters.pk]), {self.reef.pk})

    @support.not_yet_built
    def test_ac2_filter_has_no_submit_button(self):
        """AC 2: the pins change straight away, so the form needs no submit button."""
        form = filter_form(self.client.get(reverse("mapViewer:default")))

        self.assertNotIn('type="submit"', form)

    # The site keeps only forums that have every chosen tag; the requirement
    # asks for forums that have any of them.
    @support.not_yet_built
    def test_ac3_forum_appears_when_any_chosen_tag_matches(self):
        """AC 3: with two tags chosen, a forum with either tag matches."""
        chosen = self.matching(t=[self.oysters.pk, self.trees.pk])

        self.assertEqual(chosen, {self.reef.pk, self.orchard.pk})

    def test_ac3_a_forum_can_have_several_tags(self):
        """AC 3: a forum with two tags is found by each of them."""
        both = support.make_forum("Shoreline day", tags=[self.oysters, self.trees])

        self.assertIn(both.pk, self.matching(t=[self.oysters.pk]))
        self.assertIn(both.pk, self.matching(t=[self.trees.pk]))

    def test_ac4_one_control_clears_every_filter(self):
        """AC 4: the panel has a control that leads back to the unfiltered map."""
        response = self.client.get(reverse("mapViewer:default"), {"t": [self.oysters.pk]})

        self.assertPageMatches(response, r'(?is)<a[^>]*id="clear-filters"[^>]*>.*?clear')
