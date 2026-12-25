"""Faults in the pages' own scripts.

Covers REQ-049, AC 1 (every page works in Google Chrome) as far as a
program can: a script that stops with an error is a page that does not
work. A person still does manual check M-049-1 for what only eyes can see.
"""
from django.urls import reverse

import browser
import support


class BrowserScriptErrors(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.member, tags=[support.make_tag("Oysters")])

    def assertNoScriptErrors(self, pages):
        for page in pages:
            with self.subTest(page=page):
                self.open(page)
                self.assertEqual(self.script_errors(), [])

    def test_req049_ac1_public_pages_have_no_script_errors(self):
        """REQ-049, AC 1: no public page's scripts write an error to the browser's console."""
        self.assertNoScriptErrors([
            reverse("mapViewer:default"),
            self.forum.get_absolute_url,
            reverse("boiler:about"),
            reverse("boiler:help"),
            reverse("account:account_list"),
            self.member.get_absolute_url,
            reverse("account:signin"),
            reverse("account:signin_form"),
            reverse("account:signup"),
        ])

    def test_req049_ac1_contributors_pages_have_no_script_errors(self):
        """REQ-049, AC 1: nor do the pages a signed-in contributor uses."""
        self.sign_in(self.member)

        self.assertNoScriptErrors([
            reverse("account:default"),
            reverse("account:create_forum"),
            reverse("account:account_list"),
            self.forum.get_absolute_url,
        ])

    def test_req049_ac1_moderation_pages_have_no_script_errors(self):
        """REQ-049, AC 1: nor do the pages an administrator uses."""
        support.make_forum("Waiting", author=self.member, visibility=support.PENDING)
        self.sign_in(support.make_member("Ann Admin", rank=support.ADMINISTRATOR))

        self.assertNoScriptErrors([
            reverse("Janitor:pending_posts"),
            reverse("Janitor:memberList"),
            reverse("Janitor:tagList"),
            reverse("Janitor:messageList"),
            reverse("Janitor:reportList"),
        ])
