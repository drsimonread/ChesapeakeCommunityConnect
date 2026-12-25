"""REQ-001: Map of the Chesapeake region on the home page

A visitor sees an interactive map of the Chesapeake region on the home page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The home page shows the map without the visitor signing in.
2. The map opens showing the Chesapeake Bay region.
3. The visitor can move the map and zoom in and out.
4. [Open question for the client: the exact area the map opens on, and whether forums outside it
   are accepted.]
"""
import re

from django.contrib.staticfiles import finders
from django.urls import reverse

import support

# The Chesapeake Bay region, as a generous box: from the mouth of the bay in
# Virginia to the Susquehanna in Pennsylvania.
SOUTH, NORTH = 36.5, 40.5
WEST, EAST = -78.5, -75.0


class Req001MapOnHomePage(support.RequirementTest):

    def test_ac1_home_page_shows_the_map_without_signing_in(self):
        """AC 1: a visitor who has not signed in gets the map on the home page."""
        response = self.client.get(reverse("mapViewer:default"))

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, 'id="map"')

    def test_ac2_map_opens_on_the_chesapeake_region(self):
        """AC 2: the centre the map opens on lies inside the Chesapeake region."""
        script = open(finders.find("mapViewer/map-script.js"), encoding="utf-8").read()
        centre = re.search(r"center:\s*\{\s*lat:\s*(-?[\d.]+),\s*lng:\s*(-?[\d.]+)", script)

        self.assertIsNotNone(centre, "the map script does not say where the map opens")
        latitude = float(centre.group(1))
        longitude = float(centre.group(2))
        self.assertTrue(SOUTH <= latitude <= NORTH, "latitude %s is outside the region" % latitude)
        self.assertTrue(WEST <= longitude <= EAST, "longitude %s is outside the region" % longitude)

    @support.manual("M-001-3")
    def test_ac3_visitor_can_move_and_zoom_the_map(self):
        """AC 3: moving and zooming happen in the browser, so a person checks them."""

    @support.open_question("the exact area the map opens on, and whether forums outside it are accepted")
    def test_ac4_area_of_the_map(self):
        """AC 4: waits for the client."""
