"""REQ-048: Works on phones and computers

The site works on phones as well as laptop and desktop computers.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page can be used at a width of 360 pixels without scrolling sideways.
2. Every function works by touch, and by keyboard and pointing device.
3. The site works on the versions the SRS names and later: Windows 10, macOS 14, Android 11 and
   iOS 16.
"""
from django.urls import reverse

import support


class Req048WorksOnPhonesAndComputers(support.RequirementTest):

    # Without this line in a page's head, a phone draws the page as if it
    # were a wide screen and shrinks it, so it cannot fit 360 pixels.
    @support.not_yet_built
    def test_ac1_every_page_tells_phones_to_use_their_own_width(self):
        """AC 1: every page has a "viewport" line, which a narrow layout needs."""
        pages = [
            reverse("mapViewer:default"),
            reverse("boiler:about"),
            reverse("boiler:help"),
            reverse("account:account_list"),
            reverse("account:signin"),
            reverse("account:signup"),
        ]

        for page in pages:
            with self.subTest(page=page):
                self.assertPageMatches(self.client.get(page), r'(?i)<meta[^>]*name="viewport"')

    @support.manual("M-048-1")
    def test_ac1_every_page_fits_a_width_of_360_pixels(self):
        """AC 1: a person checks each page at 360 pixels wide."""

    @support.manual("M-048-2")
    def test_ac2_every_function_works_by_touch_and_by_keyboard(self):
        """AC 2: a person uses the site by touch, and with the keyboard alone."""

    @support.manual("M-048-3")
    def test_ac3_works_on_the_named_systems(self):
        """AC 3: a person tries Windows, macOS, Android and iOS."""
