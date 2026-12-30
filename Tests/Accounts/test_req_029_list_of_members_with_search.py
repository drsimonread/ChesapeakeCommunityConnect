"""REQ-029: One list of members, with search

An administrator can see every member in one list, with their membership type, and search it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The administration pages have a section labelled "Current Users", listing every account with
   its type (including banned).
2. A search box finds members by username or email address.
"""
from django.urls import reverse

import support


class Req029ListOfMembersWithSearch(support.RequirementTest):

    def setUp(self):
        super().setUp()
        support.make_member("Grace Hopper")
        support.make_member("Barred Member", rank=support.BANNED)
        support.sign_in(self.client, support.make_member("Ann Admin", rank=support.ADMINISTRATOR))
        self.url = reverse("Janitor:memberList")

    @support.not_yet_built
    def test_ac1_section_is_labelled_current_users(self):
        """AC 1: the section is labelled "Current Users"."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Current Users")

    def test_ac1_lists_every_account_with_its_type(self):
        """AC 1: every member is listed with a type, banned members included."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Grace Hopper")
        self.assertPageHas(response, "Barred Member")
        self.assertPageHas(response, "banned")

    @support.not_yet_built
    def test_ac2_search_box_finds_members_by_email_address(self):
        """AC 2: searching for part of an email address leaves only that member."""
        response = self.client.get(self.url, {"q": "grace.hopper@"})

        self.assertPageHas(response, "Grace Hopper")
        self.assertPageLacks(response, "Barred Member")
