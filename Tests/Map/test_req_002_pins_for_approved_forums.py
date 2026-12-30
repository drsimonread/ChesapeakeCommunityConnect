"""REQ-002: Pins for approved forums

The map shows a pin at the location of every approved forum.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every approved forum with a location has a pin at that location.
2. A forum that is pending or denied has no pin.
3. Choosing a pin shows what is at that place (REQ-004, REQ-005).
"""
import json

from django.urls import reverse

import support


def pins_on_the_map(response):
    """The forums the map page hands to the map script, as {forum number: fields}."""
    pins = json.loads(response.context["widgets"])
    return {pin["pk"]: pin["fields"] for pin in pins}


class Req002PinsForApprovedForums(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.approved = support.make_forum("Approved forum", visibility=support.APPROVED)
        self.pending = support.make_forum("Pending forum", visibility=support.PENDING)
        self.denied = support.make_forum("Denied forum", visibility=support.DENIED)

    def test_ac1_approved_forum_has_a_pin_at_its_location(self):
        """AC 1: an approved forum is given to the map, with its location."""
        pins = pins_on_the_map(self.client.get(reverse("mapViewer:default")))

        self.assertIn(self.approved.pk, pins)
        self.assertEqual(pins[self.approved.pk]["geoCode"], support.ANNAPOLIS)

    def test_ac2_pending_and_denied_forums_have_no_pin(self):
        """AC 2: forums that are pending or denied are not given to the map."""
        pins = pins_on_the_map(self.client.get(reverse("mapViewer:default")))

        self.assertNotIn(self.pending.pk, pins)
        self.assertNotIn(self.denied.pk, pins)

    def test_ac2_pending_and_denied_forums_are_not_in_the_map_data_feed(self):
        """AC 2 again, for the address the map script can also read its data from."""
        feed = self.client.get(reverse("mapViewer:get_posts_and_tags")).json()
        titles = [post["title"] for post in feed["posts"]]

        self.assertEqual(titles, ["Approved forum"])

    @support.manual("M-002-3")
    def test_ac3_choosing_a_pin_shows_what_is_there(self):
        """AC 3: choosing a pin happens in the browser, so a person checks it."""
