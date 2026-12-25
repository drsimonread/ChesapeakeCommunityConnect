"""REQ-021: List of forums waiting for approval

A moderator or administrator can see the forums waiting for approval.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The administration pages have a section labelled "Upload Requests".
2. It lists every pending forum, oldest first, with its title, contributor and date.
3. Each can be opened to read in full before deciding.
"""
from django.urls import reverse

import support


class Req021ForumsWaitingForApproval(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.older = support.make_forum(
            "Older request", author=self.author, visibility=support.PENDING,
            content="Full text of the older request.",
        )
        self.newer = support.make_forum("Newer request", author=self.author, visibility=support.PENDING)
        self.approved = support.make_forum("Already approved", author=self.author)
        self.url = reverse("Janitor:pending_posts")
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

    @support.not_yet_built
    def test_ac1_section_is_labelled_upload_requests(self):
        """AC 1: the section is labelled "Upload Requests"."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Upload Requests")

    def test_ac2_lists_every_pending_forum_and_no_other(self):
        """AC 2: pending forums are listed; approved ones are not."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Older request")
        self.assertPageHas(response, "Newer request")
        self.assertPageLacks(response, "Already approved")

    def test_ac2_oldest_request_comes_first(self):
        """AC 2: the list is in the order the forums were submitted."""
        page = support.page_text(self.client.get(self.url))

        self.assertLess(page.index("Older request"), page.index("Newer request"))

    def test_ac2_each_request_shows_its_contributor(self):
        """AC 2: each request names its contributor."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Ada Lovelace")

    def test_ac3_request_can_be_read_in_full(self):
        """AC 3: the moderator can read the whole forum before deciding."""
        response = self.client.get(self.url)

        self.assertPageHas(response, "Full text of the older request.")

    def test_list_is_closed_to_ordinary_members(self):
        """With REQ-024: an ordinary member is turned away from the list."""
        support.sign_in(self.client, self.author)

        response = self.client.get(self.url)

        self.assertRedirects(response, reverse("mapViewer:default"), fetch_redirect_response=False)
