"""REQ-011: Instructions above the map

The map page shows short instructions for using the map, above it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The instructions sit above the map and span the width of the page.
2. They say how to move the map, choose a pin and filter.
"""
from django.urls import reverse

import support


class Req011InstructionsAboveTheMap(support.RequirementTest):

    def setUp(self):
        super().setUp()
        page = support.page_text(self.client.get(reverse("mapViewer:default")))
        # Everything that comes before the map itself.
        self.above_the_map = page.split('id="map"')[0].lower()

    @support.manual("M-011-1")
    def test_ac1_instructions_span_the_page_above_the_map(self):
        """AC 1: the layout is checked by a person."""

    @support.not_yet_built
    def test_ac2_instructions_say_how_to_move_the_map(self):
        """AC 2: the text above the map says how to move it."""
        self.assertRegex(self.above_the_map, r"drag|zoom|move the map")

    @support.not_yet_built
    def test_ac2_instructions_say_how_to_choose_a_pin(self):
        """AC 2: the text above the map says how to choose a pin."""
        self.assertRegex(self.above_the_map, r"\bpin\b|marker")

    @support.not_yet_built
    def test_ac2_instructions_say_how_to_filter(self):
        """AC 2: the text above the map says how to filter."""
        self.assertIn("filter", self.above_the_map)
