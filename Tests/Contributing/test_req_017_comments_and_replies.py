"""REQ-017: Comments and replies

A contributor can comment on a post and reply to another comment.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A comment requires a body.
2. A reply shows which comment it answers.
3. Comments can be listed by date.
4. [Open question for the client: on Sept. 18 and Oct. 16, 2023 comments were "not necessary"
   and a worry without enough oversight; later documents include them. Confirm that comments are
   wanted, and who moderates them.]
"""
from django.urls import reverse

from mapViewer.models import PostComment

import support


class Req017CommentsAndReplies(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.member)
        self.url = self.forum.get_absolute_url

    def test_ac1_comment_with_a_body_is_saved(self):
        """AC 1: a signed-in contributor's comment is saved on the forum."""
        support.sign_in(self.client, self.member)

        self.client.post(self.url, {"action": "comment", "content": "Count me in."})

        comment = PostComment.objects.get()
        self.assertEqual(comment.content, "Count me in.")
        self.assertEqual(comment.author, self.member)
        self.assertEqual(comment.post, self.forum)

    def test_ac1_comment_without_a_body_is_refused(self):
        """AC 1: an empty comment is not saved."""
        support.sign_in(self.client, self.member)

        self.client.post(self.url, {"action": "comment", "content": ""})

        self.assertEqual(PostComment.objects.count(), 0)

    def test_ac1_visitor_who_is_not_signed_in_cannot_comment(self):
        """AC 1, with REQ-027: commenting needs a signed-in contributor."""
        response = self.client.post(self.url, {"action": "comment", "content": "Anonymous words"})

        self.assertEqual(PostComment.objects.count(), 0)
        self.assertIn(reverse("account:signin"), response["Location"])

    def test_ac2_reply_records_the_comment_it_answers(self):
        """AC 2: a reply is linked to the comment it answers."""
        support.sign_in(self.client, self.member)
        first = PostComment.objects.create(post=self.forum, author=self.member, content="Where do we meet?")

        self.client.post(self.url, {"action": "comment", "content": "At the dock.", "parent": first.pk})

        reply = PostComment.objects.get(content="At the dock.")
        self.assertEqual(reply.parent, first)

    def test_ac2_reply_is_shown_after_the_comment_it_answers(self):
        """AC 2: on the page, the reply follows its comment."""
        first = PostComment.objects.create(post=self.forum, author=self.member, content="Where do we meet?")
        PostComment.objects.create(post=self.forum, author=self.member, content="At the dock.", parent=first)

        page = support.page_text(self.client.get(self.url))

        self.assertLess(page.index("Where do we meet?"), page.index("At the dock."))

    def test_ac3_comments_are_listed_by_date(self):
        """AC 3: the earlier comment comes first on the page."""
        PostComment.objects.create(post=self.forum, author=self.member, content="Earlier comment")
        PostComment.objects.create(post=self.forum, author=self.member, content="Later comment")

        page = support.page_text(self.client.get(self.url))

        self.assertLess(page.index("Earlier comment"), page.index("Later comment"))

    @support.open_question("are comments wanted at all, and who moderates them?")
    def test_ac4_whether_comments_are_wanted(self):
        """AC 4: waits for the client."""
