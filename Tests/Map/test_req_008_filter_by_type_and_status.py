"""REQ-008: Filter by who is doing the work and its status

A visitor can filter pins by whether the work is an individual's or an organisation's, and by
whether it is active, inactive or finished.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The filter panel offers the two project types (individual, organisation) and the three
   statuses (active, inactive, finished).
2. These filters combine with the tag filter (REQ-007).
"""
from django.urls import reverse

import support


class Req008FilterByTypeAndStatus(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.oysters = support.make_tag("Oysters")
        self.club = support.make_forum(
            "Oyster club", tags=[self.oysters], project_type="organization", project_status="active"
        )
        self.gardener = support.make_forum(
            "One oyster gardener", tags=[self.oysters], project_type="individual", project_status="finished"
        )
        self.society = support.make_forum(
            "Bird society", project_type="organization", project_status="inactive"
        )

    def matching(self, **query):
        """The forums the map page marks as matching these filters."""
        response = self.client.get(reverse("mapViewer:default"), query)
        return response.context["matching_ids"]

    def test_ac1_panel_offers_both_types_and_all_three_statuses(self):
        """AC 1: the filter panel offers two project types and three statuses."""
        response = self.client.get(reverse("mapViewer:default"))

        for label in ("Individual", "Organization", "Active", "Inactive", "Finished"):
            with self.subTest(label=label):
                self.assertPageHas(response, label)

    def test_ac1_filter_by_project_type(self):
        """AC 1: choosing "organisation" leaves only the organisations' forums."""
        self.assertEqual(self.matching(project_type="organization"), {self.club.pk, self.society.pk})

    def test_ac1_filter_by_status(self):
        """AC 1: choosing "finished" leaves only finished work."""
        self.assertEqual(self.matching(project_status="finished"), {self.gardener.pk})

    def test_ac2_type_and_status_combine_with_the_tag_filter(self):
        """AC 2: tag, type and status together narrow the map to one forum."""
        chosen = self.matching(t=[self.oysters.pk], project_type="organization", project_status="active")

        self.assertEqual(chosen, {self.club.pk})
