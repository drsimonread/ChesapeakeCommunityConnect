"""REQ-034: Browse contributors by letter

A visitor can jump to the contributors whose names begin with a chosen letter.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The whole alphabet is shown across the top of the contributors page.
2. Choosing a letter shows the contributors whose names begin with it.
3. The letters are not styled as links (no underline, no blue), and a letter turns a lighter
   colour while the pointer is over it.
"""
from string import ascii_uppercase

from django.urls import reverse

import support


class Req034BrowseContributorsByLetter(support.RequirementTest):

    def setUp(self):
        super().setUp()
        support.make_member("Grace Hopper")
        support.make_member("Gordon Moore")
        support.make_member("Hedy Lamarr")
        support.sign_in(self.client, support.make_member("Ada Lovelace"))
        self.url = reverse("account:account_list")

    def test_ac1_whole_alphabet_is_shown(self):
        """AC 1: the page has a link for each of the 26 letters."""
        response = self.client.get(self.url)

        for letter in ascii_uppercase:
            with self.subTest(letter=letter):
                self.assertPageHas(response, "letter=%s" % letter)

    def test_ac2_choosing_a_letter_shows_names_that_begin_with_it(self):
        """AC 2: choosing G leaves the contributors whose names begin with G."""
        response = self.client.get(self.url, {"letter": "G"})
        names = [member.name for member in response.context["users"]]

        self.assertEqual(names, ["Gordon Moore", "Grace Hopper"])

    @support.in_browser("test_browser_layout")
    def test_ac3_letters_are_not_styled_as_links(self):
        """AC 3: checked in a real browser."""
