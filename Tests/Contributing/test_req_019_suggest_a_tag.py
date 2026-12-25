"""REQ-019: Suggest a tag, and add your own

A contributor can suggest a new tag for the site's list, and add tags of their own to a post.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The form invites suggestions: "If you think a tag is missing, let us know".
2. A suggestion reaches the moderators and administrators, who can add it to the list (REQ-025).
3. A post accepts free-text tags of the contributor's own, and posts can be searched by them.
4. [Open question for the client: own tags on posts were a "should" (not a priority) on Sept.
   23, 2024.]
"""
from django.urls import reverse

import support


class Req019SuggestATag(support.RequirementTest):

    @support.not_yet_built
    def test_ac1_form_invites_tag_suggestions(self):
        """AC 1: the forum form says "If you think a tag is missing, let us know"."""
        support.sign_in(self.client, support.make_member("Ada Lovelace"))

        response = self.client.get(reverse("account:create_forum"))

        self.assertPageMatches(response, r"(?i)tag is missing, let us know")

    @support.not_yet_built
    def test_ac2_suggestion_reaches_moderators_and_administrators(self):
        """AC 2: a suggested tag is put in front of the people who manage tags."""
        support.nothing_to_test_yet(self, "there is no way to suggest a tag")

    @support.not_yet_built
    def test_ac3_post_accepts_the_contributors_own_tags(self):
        """AC 3: free-text tags on posts, which can be searched."""
        support.nothing_to_test_yet(self, "posts inside a forum do not exist (REQ-016)")

    @support.open_question('own tags on posts were a "should" (not a priority) on Sept. 23, 2024')
    def test_ac4_priority_of_own_tags(self):
        """AC 4: waits for the client."""
