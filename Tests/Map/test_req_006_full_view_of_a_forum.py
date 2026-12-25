"""REQ-006: Full view of a forum, with its resources

A visitor can open a forum's full page from the map, and return to the map from it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The description of a chosen pin has a link to the forum's full page.
2. The full page shows everything about the forum: its description, media, tags, links to
   resources, posts and comments.
3. The full page has a button that returns to the map.
4. The map itself can be made to fill the screen.
"""
from django.urls import reverse

from mapViewer.models import PostComment

import support


class Req006FullViewOfAForum(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.tag = support.make_tag("Oysters")
        self.forum = support.make_forum(
            "Reef restoration", author=self.author, tags=[self.tag],
            content="We rebuild reefs with recycled shell. See https://example.org/reefs",
        )

    @support.not_yet_built
    def test_ac1_map_page_links_to_the_full_page(self):
        """AC 1: the forum's description on the map page links to its full page."""
        response = self.client.get(reverse("mapViewer:default"))

        self.assertPageHas(response, 'href="%s"' % self.forum.get_absolute_url)

    def test_ac2_full_page_shows_description_tags_and_comments(self):
        """AC 2: the full page shows the description, the tags and the comments."""
        PostComment.objects.create(post=self.forum, author=self.author, content="Count me in.")

        response = self.client.get(self.forum.get_absolute_url)

        self.assertEqual(response.status_code, 200)
        self.assertPageHas(response, "We rebuild reefs with recycled shell.")
        self.assertPageHas(response, "Oysters")
        self.assertPageHas(response, "Count me in.")

    @support.manual("M-006-2")
    def test_ac2_full_page_shows_media_and_resource_links(self):
        """AC 2: media and links to resources are checked by a person."""

    @support.manual("M-006-3")
    def test_ac3_full_page_has_a_button_back_to_the_map(self):
        """AC 3: checked by a person (the menu's Home link does not count)."""

    @support.manual("M-006-4")
    def test_ac4_map_can_fill_the_screen(self):
        """AC 4: checked by a person."""
