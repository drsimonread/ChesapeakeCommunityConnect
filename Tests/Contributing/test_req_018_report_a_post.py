"""REQ-018: Report a post

A user can report a post, giving a reason.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every post has a "Report" control.
2. A report requires a reason.
3. The report appears in a list for moderators and administrators, with the post, the reason,
   who reported it and when.
4. [Open question for the client: must a user be signed in to report?]
5. Repeated reports from one visitor are limited, in the way contact messages are. (Assumed from
   the site as built; to be confirmed with the client.)
"""
from django.urls import reverse

from Janitor.models import PostReport

import support


class Req018ReportAPost(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.author = support.make_member("Ada Lovelace")
        self.forum = support.make_forum("Reef restoration", author=self.author)
        self.url = self.forum.get_absolute_url

    def test_ac1_forums_page_has_a_report_control(self):
        """AC 1: the forum's page has a "Report" control."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"(?i)<(button|input)[^>]*>?[^<]*report")

    def test_ac2_report_with_a_reason_is_saved(self):
        """AC 2: a report with a reason is recorded against the forum."""
        self.client.post(self.url, {"action": "report", "post": self.forum.pk, "reason": "This is an advertisement."})

        report = PostReport.objects.get()
        self.assertEqual(report.post, self.forum)
        self.assertEqual(report.reason, "This is an advertisement.")

    def test_ac2_report_without_a_reason_is_refused(self):
        """AC 2: a report with no reason is not recorded."""
        self.client.post(self.url, {"action": "report", "post": self.forum.pk, "reason": ""})

        self.assertEqual(PostReport.objects.count(), 0)

    def test_ac3_report_appears_in_the_moderators_list(self):
        """AC 3: a moderator's list of reports shows the forum and the reason."""
        PostReport.objects.create(post=self.forum, reason="This is an advertisement.")
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

        response = self.client.get(reverse("Janitor:reportList"))

        self.assertPageHas(response, "Reef restoration")
        self.assertPageHas(response, "This is an advertisement.")

    def test_ac3_list_of_reports_is_closed_to_ordinary_members(self):
        """AC 3: only moderators and administrators can read the reports."""
        PostReport.objects.create(post=self.forum, reason="This is an advertisement.")
        support.sign_in(self.client, support.make_member("Grace Hopper"))

        response = self.client.get(reverse("Janitor:reportList"))

        self.assertNotEqual(response.status_code, 200)

    # A report records the forum and the reason, but not who made it or when.
    @support.not_yet_built
    def test_ac3_list_shows_who_reported_and_when(self):
        """AC 3: the list also shows who made the report."""
        support.sign_in(self.client, support.make_member("Rita Reporter"))
        self.client.post(self.url, {"action": "report", "post": self.forum.pk, "reason": "Spam."})
        support.sign_in(self.client, support.make_member("Mo Derator", rank=support.MODERATOR))

        response = self.client.get(reverse("Janitor:reportList"))

        self.assertPageHas(response, "Rita Reporter")

    @support.open_question("must a user be signed in to report?")
    def test_ac4_whether_reporting_needs_a_sign_in(self):
        """AC 4: waits for the client."""
