"""REQ-043: Menu on every page

A visitor can reach the main pages from a menu on every page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The menu has Home, About, Contributors and Help/Tutorial.
2. It is on every page, in the same place.
"""
import re

from django.urls import reverse

import support


def menu_of(response):
    """The HTML of the menu at the top of a page (the first <nav>)."""
    menu = re.search(r"<nav.*?</nav>", support.page_text(response), re.S)
    return menu.group(0) if menu else ""


class Req043MenuOnEveryPage(support.RequirementTest):

    def setUp(self):
        super().setUp()
        # Where the four menu entries lead.
        self.destinations = {
            "Home": reverse("mapViewer:default"),
            "About": reverse("boiler:about"),
            "Contributors": reverse("account:account_list"),
            "Help/Tutorial": reverse("boiler:help"),
        }
        forum = support.make_forum("Reef restoration")
        self.pages = list(self.destinations.values()) + [
            forum.get_absolute_url,
            reverse("account:signin"),
            reverse("account:signup"),
            reverse("boiler:privacy_notice"),
        ]

    def test_ac1_menu_leads_to_the_four_pages(self):
        """AC 1: the menu on the home page leads to Home, About, Contributors and Help."""
        menu = menu_of(self.client.get(reverse("mapViewer:default")))

        for entry, address in self.destinations.items():
            with self.subTest(entry=entry):
                self.assertIn('href="%s"' % address, menu)

    # The menu's entries are "Map", "About Us", "Help/FAQs" and "Contributors".
    @support.not_yet_built
    def test_ac1_menu_entries_have_the_agreed_names(self):
        """AC 1: the entries are called Home, About, Contributors and Help/Tutorial."""
        menu = menu_of(self.client.get(reverse("mapViewer:default")))

        for entry in self.destinations:
            with self.subTest(entry=entry):
                self.assertRegex(menu, r">\s*%s\s*<" % re.escape(entry))

    def test_ac2_menu_is_on_every_page(self):
        """AC 2: every page has the same four menu entries."""
        for page in self.pages:
            menu = menu_of(self.client.get(page))
            for entry, address in self.destinations.items():
                with self.subTest(page=page, entry=entry):
                    self.assertIn('href="%s"' % address, menu)

    @support.in_browser("test_browser_layout")
    def test_ac2_menu_is_in_the_same_place_on_every_page(self):
        """AC 2: checked in a real browser."""
