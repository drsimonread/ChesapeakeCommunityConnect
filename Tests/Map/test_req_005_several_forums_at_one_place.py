"""REQ-005: Several forums at one place

A visitor who chooses a place with several forums sees the most recent first and can open the
rest.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Forums at the same location share one pin.
2. Choosing it shows the most recent forum, with a "View more" button.
3. "View more" lists every forum at that place, most recent first.
"""
import json

from django.urls import reverse

import support


class Req005SeveralForumsAtOnePlace(support.RequirementTest):

    def test_ac1_forums_at_one_place_reach_the_map_with_the_same_location(self):
        """AC 1: the map can only share a pin if both forums arrive with one location."""
        first = support.make_forum("First at the dock")
        second = support.make_forum("Second at the dock")

        response = self.client.get(reverse("mapViewer:default"))
        pins = {pin["pk"]: pin["fields"] for pin in json.loads(response.context["widgets"])}

        self.assertEqual(pins[first.pk]["geoCode"], pins[second.pk]["geoCode"])

    @support.manual("M-005-1")
    def test_ac1_forums_at_one_place_share_one_pin(self):
        """AC 1: the shared pin is drawn in the browser, so a person checks it."""

    @support.manual("M-005-2")
    def test_ac2_shared_pin_shows_the_most_recent_forum(self):
        """AC 2: checked by a person."""

    @support.manual("M-005-3")
    def test_ac3_view_more_lists_every_forum_most_recent_first(self):
        """AC 3: checked by a person."""
