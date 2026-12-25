"""REQ-004: Description of the chosen pin

A visitor who chooses a pin sees a short description of its forum beside or below the map.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Choosing a pin shows the forum's title, who contributed it, its description and its tags.
2. The description appears below the map, or beside it on a wide screen, without a new page
   loading.
3. Any picture the forum has is shown small with it.
"""
import json

from django.urls import reverse

import support


class Req004DescriptionOfChosenPin(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.tag = support.make_tag("Water quality")
        self.forum = support.make_forum(
            "Stream monitoring", author=self.author, tags=[self.tag],
            description="Monthly testing of St. Mary's River",
        )
        response = self.client.get(reverse("mapViewer:default"))
        pins = {pin["pk"]: pin["fields"] for pin in json.loads(response.context["widgets"])}
        self.pin = pins[self.forum.pk]

    def test_ac1_pin_carries_title_description_and_tags(self):
        """AC 1: the map has the forum's title, description and tags to show."""
        self.assertEqual(self.pin["title"], "Stream monitoring")
        self.assertEqual(self.pin["description"], "Monthly testing of St. Mary's River")
        self.assertEqual(self.pin["tags"], [self.tag.pk])

    @support.not_yet_built
    def test_ac1_pin_carries_who_contributed_it(self):
        """AC 1: the map also has the contributor of the forum to show."""
        self.assertIn("author", self.pin)

    @support.manual("M-004-2")
    def test_ac2_description_appears_without_a_new_page(self):
        """AC 2: where the description appears is checked by a person."""

    @support.manual("M-004-3")
    def test_ac3_picture_is_shown_small(self):
        """AC 3: the picture is checked by a person."""
