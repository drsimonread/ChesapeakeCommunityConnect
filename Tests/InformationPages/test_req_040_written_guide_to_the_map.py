"""REQ-040: Written guide to the map

A visitor can read the steps for using the map on the help page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The help page gives numbered steps for moving the map, filtering and opening a forum.
"""
import re

from django.urls import reverse

import support


class Req040WrittenGuideToTheMap(support.RequirementTest):

    @support.not_yet_built
    def test_ac1_help_page_gives_numbered_steps(self):
        """AC 1: the help page has a numbered list of at least three steps."""
        page = support.page_text(self.client.get(reverse("boiler:help")))
        numbered_lists = re.findall(r"<ol.*?</ol>", page, re.S)
        longest = max([one_list.count("<li") for one_list in numbered_lists], default=0)

        self.assertGreaterEqual(longest, 3, "the help page has no numbered list of three or more steps")

    def test_ac1_help_page_covers_moving_filtering_and_opening(self):
        """AC 1: the help page talks about zooming, filtering and choosing a pin."""
        response = self.client.get(reverse("boiler:help"))

        self.assertPageMatches(response, r"(?i)zoom")
        self.assertPageMatches(response, r"(?i)filter")
        self.assertPageMatches(response, r"(?i)\bpin\b")
