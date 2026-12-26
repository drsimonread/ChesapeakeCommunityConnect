"""REQ-012: Create a forum

A signed-in contributor can submit a forum describing a piece of work at a place.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Only a signed-in contributor is offered the form, from their account pages.
2. The form requires a title, a location given as an address, and a description.
3. It accepts links to resources, and tags chosen from the site's list.
4. An address that cannot be found is refused with a message, and nothing is saved.
5. A submitted forum is pending (REQ-021) and is not shown on the site.
6. [Open question for the client: the SRS requires the first and last name of the person
   uploading; should that come from the account, or be asked for each time?]
7. A forum submitted by a trusted member is approved at once. (Assumed from the site as built;
   to be confirmed with the client.)
"""
from unittest.mock import patch

from django.test import override_settings
from django.urls import reverse

from mapViewer.models import MapPost

import support


class Req012CreateAForum(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        self.url = reverse("account:create_forum")

    def test_ac1_visitor_who_is_not_signed_in_is_sent_to_sign_in(self):
        """AC 1: the form is not offered to somebody who has not signed in."""
        response = self.client.get(self.url)

        self.assertRedirects(response, reverse("account:signin"), fetch_redirect_response=False)

    def test_ac1_nothing_is_saved_for_a_visitor_who_is_not_signed_in(self):
        """AC 1: posting the form without signing in saves nothing."""
        self.client.post(self.url, support.forum_form())

        self.assertEqual(MapPost.objects.count(), 0)

    def test_ac1_signed_in_contributor_is_offered_the_form(self):
        """AC 1: a signed-in contributor gets the form."""
        support.sign_in(self.client, self.member)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, 'name="title"')

    def test_ac1_form_is_reached_from_the_account_pages(self):
        """AC 1: the contributor's account page links to the form."""
        support.sign_in(self.client, self.member)

        response = self.client.get(reverse("account:default"))

        self.assertPageHas(response, 'href="%s"' % self.url)

    def test_ac2_title_location_and_description_are_required(self):
        """AC 2: leaving out the title, the address or the description saves nothing."""
        support.sign_in(self.client, self.member)

        for field in ("title", "location", "content"):
            with self.subTest(left_out=field):
                response = self.client.post(self.url, support.forum_form(**{field: None}))

                self.assertIn(field, response.context["form"].errors)
                self.assertEqual(MapPost.objects.count(), 0)

    def test_ac3_tags_from_the_sites_list_are_saved(self):
        """AC 3: tags chosen from the site's list are saved with the forum."""
        support.sign_in(self.client, self.member)
        oysters = support.make_tag("Oysters")
        trees = support.make_tag("Tree planting")

        self.client.post(self.url, support.forum_form(tags=[oysters.pk, trees.pk]))

        forum = MapPost.objects.get()
        self.assertEqual(set(forum.tags.all()), {oysters, trees})

    def test_ac3_a_tag_that_is_not_on_the_list_is_refused(self):
        """AC 3: only tags on the site's list are accepted."""
        support.sign_in(self.client, self.member)

        response = self.client.post(self.url, support.forum_form(tags=[9999]))

        self.assertIn("tags", response.context["form"].errors)
        self.assertEqual(MapPost.objects.count(), 0)

    @support.manual("M-012-3")
    def test_ac3_links_to_resources_are_accepted(self):
        """AC 3: links to resources are checked by a person."""

    @override_settings(GOOGLE_API_KEY="a-key-for-tests")
    def test_ac4_address_that_cannot_be_found_is_refused(self):
        """AC 4: an address Google cannot find gives a message and saves nothing."""
        support.sign_in(self.client, self.member)

        # We stand in for Google Maps, and make it find nothing.
        with patch("account.forms.googlemaps.Client") as google_maps:
            google_maps.return_value.geocode.return_value = []
            response = self.client.post(
                self.url, support.forum_form(location="Nowhere at all", geoResult=None)
            )

        self.assertIn("location", response.context["form"].errors)
        self.assertPageHas(response, "The address could not be located")
        self.assertEqual(MapPost.objects.count(), 0)

    def test_ac5_submitted_forum_is_pending(self):
        """AC 5: a forum a contributor submits waits for approval."""
        support.sign_in(self.client, self.member)

        self.client.post(self.url, support.forum_form())

        forum = MapPost.objects.get()
        self.assertEqual(forum.visibility, support.PENDING)
        self.assertEqual(forum.author, self.member)

    def test_ac5_submitted_forum_is_not_shown_on_the_map(self):
        """AC 5: a pending forum is not on the map page."""
        support.sign_in(self.client, self.member)
        self.client.post(self.url, support.forum_form(title="Hidden until approved"))

        response = self.client.get(reverse("mapViewer:default"))

        self.assertPageLacks(response, "Hidden until approved")

    @support.open_question("should the uploader's first and last name come from the account, or be asked for each time?")
    def test_ac6_name_of_the_person_uploading(self):
        """AC 6: waits for the client."""
