"""REQ-015: Public and private forums

A contributor marks each forum public or private; a private forum's posts and comments are seen
only by contributors given access.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every forum is marked public or private when it is created.
2. Any visitor can see that a private forum exists, with its title, description and pin, but not
   its posts or comments.
3. A signed-in contributor without access sees a "Request access" button, which notifies the
   forum's creator, the moderators and the administrators.
4. The creator, a moderator or an administrator can give and take away access.
5. Moderators and administrators can see every forum's posts and comments.
"""
from django.urls import reverse

from mapViewer.models import MapPost, PostComment

import support


class Req015PublicAndPrivateForums(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.creator = support.make_member("Ada Lovelace")
        self.url = reverse("account:create_forum")

    def make_private_forum(self):
        """Create a private forum through the form, approve it, and give it a comment."""
        support.sign_in(self.client, self.creator)
        self.client.post(self.url, support.forum_form(title="Members only", private_public="private"))
        forum = MapPost.objects.get()
        forum.visibility = support.APPROVED
        forum.save()
        PostComment.objects.create(post=forum, author=self.creator, content="For members' eyes.")
        self.client.logout()
        self.client.session.flush()
        return forum

    def test_ac1_public_or_private_must_be_chosen(self):
        """AC 1: a forum submitted without the choice is not saved."""
        support.sign_in(self.client, self.creator)

        response = self.client.post(self.url, support.forum_form(private_public=None))

        self.assertIn("private_public", response.context["form"].errors)
        self.assertEqual(MapPost.objects.count(), 0)

    def test_ac2_any_visitor_can_see_that_a_private_forum_exists(self):
        """AC 2: a visitor sees a private forum's title on its page."""
        forum = self.make_private_forum()

        response = self.client.get(forum.get_absolute_url)

        self.assertPageHas(response, "Members only")

    # The form asks the question, but the site does not keep the answer, so a
    # private forum behaves like a public one.
    @support.not_yet_built
    def test_ac2_visitor_cannot_see_a_private_forums_comments(self):
        """AC 2: a visitor does not see the comments of a private forum."""
        forum = self.make_private_forum()

        response = self.client.get(forum.get_absolute_url)

        self.assertPageLacks(response, "For members' eyes.")

    @support.not_yet_built
    def test_ac3_contributor_without_access_sees_request_access(self):
        """AC 3: a signed-in contributor without access is offered "Request access"."""
        forum = self.make_private_forum()
        support.sign_in(self.client, support.make_member("Grace Hopper"))

        response = self.client.get(forum.get_absolute_url)

        self.assertPageMatches(response, r"(?i)request access")

    @support.not_yet_built
    def test_ac4_access_can_be_given_and_taken_away(self):
        """AC 4: the creator, a moderator or an administrator manages access."""
        support.nothing_to_test_yet(self, "there is no way to give a contributor access to a private forum")

    def test_ac5_moderator_sees_a_private_forums_comments(self):
        """AC 5: a moderator sees the comments of every forum."""
        forum = self.make_private_forum()
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

        response = self.client.get(forum.get_absolute_url)

        self.assertPageHas(response, "For members' eyes.")
