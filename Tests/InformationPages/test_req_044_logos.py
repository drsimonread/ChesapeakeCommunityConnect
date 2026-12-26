"""REQ-044: Logos

Every page shows the site's logo and the St. Mary's College of Maryland logo.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The site's logo is at the top left of the home, help and About pages.
2. The College's logo is at the bottom right of every page.
3. [Open question for the client: which logo is the top-left one (the Spring 2025 checklist asks
   whether it is the College's)? The College's logo may be used only from its official files.]
4. No page uses the College seal, which the College's brand guide rules out.
"""
from django.urls import reverse

import support


class Req044Logos(support.RequirementTest):

    @support.manual("M-044-1")
    def test_ac1_sites_logo_is_at_the_top_left(self):
        """AC 1: a person checks the home, help and About pages."""

    def test_ac2_every_page_has_the_colleges_logo_in_its_footer(self):
        """AC 2: the footer of every page has the College's logo, with a description."""
        pages = [
            reverse("mapViewer:default"),
            reverse("boiler:about"),
            reverse("boiler:help"),
            reverse("account:account_list"),
            reverse("account:signin"),
        ]

        for page in pages:
            with self.subTest(page=page):
                response = self.client.get(page)
                self.assertPageMatches(response, r'(?is)<footer.*<img[^>]*alt="[^"]+"[^>]*>.*</footer>')

    @support.in_browser("test_browser_layout")
    def test_ac2_colleges_logo_is_at_the_bottom_right(self):
        """AC 2: checked in a real browser."""

    @support.open_question("which logo is the top-left one? The College's logo may be used only from its official files")
    def test_ac3_which_logo(self):
        """AC 3: waits for the client."""
