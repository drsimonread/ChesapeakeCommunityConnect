"""REQ-016: Posts within a forum

A contributor with access to a forum can add posts to it.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A post requires a title and a body, and may have media.
2. Posts are listed on the forum's page, most recent first.
3. On a public forum any signed-in contributor can post; on a private forum only those with
   access.
"""
import support


class Req016PostsWithinAForum(support.RequirementTest):
    """The site has forums (which its code calls posts) and comments, but
    nothing in between: a contributor cannot add a post to a forum."""

    @support.not_yet_built
    def test_ac1_post_requires_a_title_and_a_body(self):
        """AC 1: a post without a title or a body is refused."""
        support.nothing_to_test_yet(self, "a forum has no form for adding a post")

    @support.not_yet_built
    def test_ac2_posts_are_listed_most_recent_first(self):
        """AC 2: the forum's page lists its posts, newest at the top."""
        support.nothing_to_test_yet(self, "a forum's page has no list of posts")

    @support.not_yet_built
    def test_ac3_who_may_post(self):
        """AC 3: any signed-in contributor on a public forum; only those with access on a private one."""
        support.nothing_to_test_yet(self, "a forum has no form for adding a post")
