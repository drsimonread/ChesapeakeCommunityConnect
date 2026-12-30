"""REQ-030: Edit a member's details

An administrator can change a member's details.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Each member in the list has an "Edit" button.
2. The administrator can change the name, email address and other profile details, and the
   membership type.
"""
from django.urls import reverse

import support


class Req030EditAMembersDetails(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Grace Hopper")
        support.sign_in(self.client, support.make_member("Ann Admin", rank=support.ADMINISTRATOR))
        self.url = reverse("Janitor:manage_user", args=[self.member.pk])

    def test_ac1_each_member_in_the_list_can_be_edited(self):
        """AC 1: the list of members links to each member's edit page."""
        response = self.client.get(reverse("Janitor:memberList"))

        self.assertPageHas(response, 'href="%s"' % self.url)

    @support.not_yet_built
    def test_ac1_button_is_labelled_edit(self):
        """AC 1: the button is labelled "Edit"."""
        response = self.client.get(reverse("Janitor:memberList"))

        self.assertPageMatches(response, r'href="%s"[^>]*>\s*Edit' % self.url)

    def test_ac2_administrator_can_change_the_details(self):
        """AC 2: the name, the email address, the profile text and the type can all be changed."""
        self.client.post(self.url, {
            "name": "Grace B. Hopper",
            "email": "grace@navy.example.com",
            "about": "Wrote the first compiler.",
            "ranking": support.TRUSTED_MEMBER,
        })

        self.member.refresh_from_db()
        self.assertEqual(self.member.name, "Grace B. Hopper")
        self.assertEqual(self.member.email, "grace@navy.example.com")
        self.assertEqual(self.member.about, "Wrote the first compiler.")
        self.assertEqual(self.member.ranking, support.TRUSTED_MEMBER)
