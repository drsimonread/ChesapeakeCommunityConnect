"""REQ-025: Manage the list of tags

An administrator can add a tag to the site's list.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The administration pages have a button labelled "Add a Filter".
2. A new tag is offered at once in the forum form and in the map's filter panel.
3. [Open question for the client: may moderators add tags, and can tags be renamed or removed?]
"""
from django.urls import reverse

from mapViewer.models import MapTag

import support


class Req025ManageTheListOfTags(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.administrator = support.make_member("Ann Admin", rank=support.ADMINISTRATOR)
        support.sign_in(self.client, self.administrator)
        self.url = reverse("Janitor:tagList")

    @support.not_yet_built
    def test_ac1_button_is_labelled_add_a_filter(self):
        """AC 1: the button is labelled "Add a Filter"."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Add a Filter")

    def test_ac1_administrator_can_add_a_tag(self):
        """AC 1: adding a tag puts it on the site's list."""
        self.client.post(self.url, {"addTag": "", "name": "Kayaking"})

        self.assertTrue(MapTag.objects.filter(name="Kayaking").exists())

    def test_ac1_ordinary_member_cannot_add_a_tag(self):
        """AC 1: an ordinary member's attempt adds nothing."""
        support.sign_in(self.client, support.make_member("Grace Hopper"))

        self.client.post(self.url, {"addTag": "", "name": "Kayaking"})

        self.assertFalse(MapTag.objects.filter(name="Kayaking").exists())

    def test_ac2_new_tag_is_offered_in_the_forum_form(self):
        """AC 2: a new tag appears in the forum form at once."""
        self.client.post(self.url, {"addTag": "", "name": "Kayaking"})

        response = self.client.get(reverse("account:create_forum"))

        self.assertPageHas(response, "Kayaking")

    def test_ac2_new_tag_is_offered_in_the_maps_filter_panel(self):
        """AC 2: a new tag appears in the map's filter panel at once."""
        self.client.post(self.url, {"addTag": "", "name": "Kayaking"})

        response = self.client.get(reverse("mapViewer:default"))

        self.assertPageHas(response, "Kayaking")

    @support.open_question("may moderators add tags, and can tags be renamed or removed?")
    def test_ac3_who_manages_tags(self):
        """AC 3: waits for the client."""
