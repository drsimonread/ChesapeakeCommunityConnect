"""REQ-038: About page

A visitor can read an About page giving the site's mission, its story, who is involved and whom
it serves.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The page shows the mission statement the client supplied.
2. It tells the story behind the site and how it will contribute to the community.
3. It names St. Mary's College of Maryland as the site's creators, on behalf of Parisa Rinaldi's
   vision.
4. It describes the site's values and whom it serves.
5. It has two sections: one for the research team, and one for the capstone classes with a group
   photograph.
"""
from django.urls import reverse

import support


class Req038AboutPage(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.response = self.client.get(reverse("boiler:about"))

    def test_page_opens_for_any_visitor(self):
        """The About page opens without signing in."""
        self.assertEqual(self.response.status_code, 200)

    @support.manual("M-038-1")
    def test_ac1_mission_statement_is_the_clients(self):
        """AC 1: a person compares the mission statement with the client's."""

    @support.manual("M-038-2")
    def test_ac2_story_behind_the_site(self):
        """AC 2: a person reads the page for the story and the site's contribution."""

    def test_ac3_names_the_college(self):
        """AC 3: the page names St. Mary's College of Maryland."""
        self.assertPageHas(self.response, "St. Mary's College of Maryland")

    @support.not_yet_built
    def test_ac3_names_the_person_whose_vision_it_is(self):
        """AC 3: the page says the site was made on behalf of Parisa Rinaldi's vision."""
        self.assertPageHas(self.response, "Parisa Rinaldi")

    @support.manual("M-038-4")
    def test_ac4_values_and_whom_the_site_serves(self):
        """AC 4: a person reads the page for the values and the audience."""

    def test_ac5_has_a_section_for_the_research_team(self):
        """AC 5: one section is about the research team."""
        self.assertPageMatches(self.response, r"(?i)<h\d[^>]*>[^<]*research team")

    def test_ac5_has_a_section_for_the_capstone_classes_with_a_photograph(self):
        """AC 5: one section is about the capstone classes, and has a photograph with a description."""
        self.assertPageMatches(self.response, r"(?i)<h\d[^>]*>[^<]*capstone")
        self.assertPageMatches(self.response, r'(?i)<img[^>]*alt="[^"]*capstone')
