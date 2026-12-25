"""REQ-003: Pin colour shows the project type

Each pin's colour shows its forum's project type.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Each project type has its own pin colour, and a legend beside the map names them.
2. The type is also given in words when a pin is chosen, so that colour is never the only cue.
3. No pin or site image uses negative imagery such as hazard signs (REQ-046).
4. [Open question for the client: a pin can now have several tags (Nov. 18, 2025); which one
   decides the colour?]
"""
import json

from django.urls import reverse

import support


class Req003PinColourShowsProjectType(support.RequirementTest):

    @support.not_yet_built
    def test_ac1_a_legend_names_the_project_types(self):
        """AC 1: the map page has a legend naming each project type."""
        response = self.client.get(reverse("mapViewer:default"))

        self.assertPageMatches(response, r"(?i)legend")

    @support.manual("M-003-1")
    def test_ac1_each_project_type_has_its_own_pin_colour(self):
        """AC 1: colours are drawn in the browser, so a person checks them."""

    def test_ac2_project_type_is_given_to_the_map_in_words(self):
        """AC 2: the map is told each forum's type, so it can say it in words."""
        forum = support.make_forum("Typed forum", project_type="organization")

        response = self.client.get(reverse("mapViewer:default"))
        pins = {pin["pk"]: pin["fields"] for pin in json.loads(response.context["widgets"])}

        self.assertEqual(pins[forum.pk]["project_type"], "organization")

    @support.manual("M-003-2")
    def test_ac2_type_is_shown_in_words_when_a_pin_is_chosen(self):
        """AC 2: what the visitor sees after choosing a pin is checked by a person."""

    @support.manual("M-046-1")
    def test_ac3_no_negative_imagery_on_pins(self):
        """AC 3: imagery is judged by a person (see REQ-046)."""

    @support.open_question("a pin can have several tags; which one decides the colour?")
    def test_ac4_which_tag_decides_the_colour(self):
        """AC 4: waits for the client."""
