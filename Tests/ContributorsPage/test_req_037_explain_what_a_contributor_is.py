"""REQ-037: Explain what a contributor is

The contributors page explains what a contributor is and why to become one.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The page shows the client's text under the headings "What is a contributor?" and "Why should
   my organization contribute?".
"""
from django.urls import reverse

import support


class Req037ExplainWhatAContributorIs(support.RequirementTest):

    @support.not_yet_built
    def test_ac1_page_has_the_clients_two_headings(self):
        """AC 1: the page has the headings the client gave."""
        response = self.client.get(reverse("account:account_list"))

        self.assertPageHas(response, "What is a contributor?")
        self.assertPageHas(response, "Why should my organization contribute?")

    @support.manual("M-037-1")
    def test_ac1_text_is_the_clients(self):
        """AC 1: a person compares the text with what the client supplied."""
