from django.test import TestCase
from django.urls import reverse

from account.models import Member
from mapViewer.models import MapPost, PostComment, PostComment
from .models import CommentReport, CommentReport, PostReport, UserReport


def sign_in(client, member):
    session = client.session
    session["user"] = member.pk
    session["rank"] = member.ranking
    session.save()


class ModerationDashboardTests(TestCase):
    def setUp(self):
        self.moderator = Member.objects.create(
            name="Moderator", email="moderator@example.com", ranking=98
        )
        self.admin = Member.objects.create(
            name="Admin", email="admin@example.com", ranking=99
        )

    def test_dashboard_shows_review_counts_and_role_appropriate_tools(self):
        post = MapPost.objects.create(title="Pending", geoCode={})
        comment = PostComment.objects.create(
            post=post, author=self.moderator, content="Comment under review"
        )
        PostReport.objects.create(post=post, reason="Post report")
        CommentReport.objects.create(comment=comment, reason="Comment report")
        UserReport.objects.create(account=self.moderator, reason="User report")
        dashboard = reverse("Janitor:default")

        sign_in(self.client, self.moderator)
        response = self.client.get(dashboard)
        self.assertContains(response, "1 post awaiting review")
        self.assertContains(response, "3 open reports")
        self.assertNotContains(response, reverse("Janitor:memberList"))

        reports = self.client.get(reverse("Janitor:reportList"))
        self.assertContains(reports, f'{post.get_absolute_url}#comment-{comment.pk}')
        self.assertContains(reports, "Comment report")

        sign_in(self.client, self.admin)
        self.assertContains(self.client.get(dashboard), reverse("Janitor:memberList"))

    def test_trusted_members_and_guests_cannot_access_moderation_routes(self):
        trusted = Member.objects.create(
            name="Trusted", email="trusted@example.com", ranking=2
        )
        routes = ("default", "pending_posts", "reportList", "tagList", "messageList")
        destination = reverse("mapViewer:default")
        for member in (None, trusted):
            if member is not None:
                sign_in(self.client, member)
            for route in routes:
                with self.subTest(member=member, route=route):
                    url = reverse(f"Janitor:{route}")
                    self.assertRedirects(self.client.get(url), destination, fetch_redirect_response=False)
                    self.assertRedirects(self.client.post(url), destination, fetch_redirect_response=False)

    def test_moderators_cannot_manage_users_even_with_a_stale_admin_session(self):
        sign_in(self.client, self.admin)
        self.admin.ranking = 98
        self.admin.save()
        destination = reverse("mapViewer:default")
        response = self.client.get(reverse("Janitor:memberList"))
        self.assertRedirects(response, destination, fetch_redirect_response=False)
        response = self.client.post(self.moderator.get_admin_url, {
            "name": "Changed",
            "email": self.moderator.email,
            "ranking": 99,
        })
        self.assertRedirects(response, destination, fetch_redirect_response=False)
        self.moderator.refresh_from_db()
        self.assertEqual(self.moderator.ranking, 98)


class MemberManagementTests(TestCase):
    def setUp(self):
        self.member = Member.objects.create(name="Community member", email="member@example.com")
        admin = Member.objects.create(name="Admin", email="admin@example.com", ranking=99)
        sign_in(self.client, admin)

    def test_member_list_counts_visible_posts_and_reports(self):
        visible = MapPost.objects.create(
            author=self.member, title="Published post", geoCode={}, visibility=1
        )
        MapPost.objects.create(
            author=self.member, title="Pending post", geoCode={}, visibility=0
        )
        PostReport.objects.create(post=visible, reason="Placeholder post report")
        UserReport.objects.create(account=self.member, reason="Placeholder member report")

        response = self.client.get(reverse("Janitor:memberList"))

        self.assertContains(response, "Visible Posts: 1")
        self.assertContains(response, "Reports: 2")

    def test_member_manager_updates_existing_member(self):
        response = self.client.post(reverse("Janitor:manage_user", args=[self.member.pk]), {
            "name": "Updated member",
            "email": self.member.email,
            "ranking": 2,
            "about": "Updated biography",
        })

        self.assertEqual(response.status_code, 200)
        self.member.refresh_from_db()
        self.assertEqual(self.member.name, "Updated member")
        self.assertEqual(self.member.ranking, 2)
        self.assertEqual(Member.objects.count(), 2)


class PendingPostReviewTests(TestCase):
    def setUp(self):
        self.post = MapPost.objects.create(
            title="Guest submission",
            content="A pending guest post",
            description="A pending guest post",
            geoCode={"geometry": {"location": {"lat": 38.98, "lng": -76.49}}},
            guest_email="guest@example.com",
            visibility=0,
        )
        self.pending_url = reverse("Janitor:pending_posts")

    def sign_in_as_moderator(self):
        moderator = Member.objects.create(
            name="Moderator", email="moderator@example.com", ranking=98
        )
        sign_in(self.client, moderator)

    def test_guest_email_is_only_shown_to_moderators(self):
        response = self.client.get(self.pending_url)
        self.assertRedirects(
            response,
            reverse("mapViewer:default"),
            fetch_redirect_response=False,
        )

        self.sign_in_as_moderator()
        response = self.client.get(self.pending_url)
        self.assertContains(response, "guest@example.com")
        self.assertContains(response, "Posts awaiting review")

    def test_moderator_can_approve_guest_post(self):
        self.sign_in_as_moderator()

        response = self.client.post(self.pending_url, {
            "pk": self.post.pk,
            "action": "approve",
        })

        self.assertRedirects(
            response,
            self.pending_url + "?updated=approve",
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.visibility, 1)

    def test_moderator_can_reject_guest_post(self):
        self.sign_in_as_moderator()

        response = self.client.post(self.pending_url, {
            "pk": self.post.pk,
            "action": "reject",
        })

        self.assertRedirects(
            response,
            self.pending_url + "?updated=reject",
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.visibility, -1)


class CommentModerationTests(TestCase):
    def setUp(self):
        self.author = Member.objects.create(
            name="Comment author",
            email="comment-author@example.com",
        )
        self.post = MapPost.objects.create(
            title="Moderated discussion",
            content="Post content",
            description="Post description",
            geoCode={},
            visibility=1,
        )
        self.comment = PostComment.objects.create(
            post=self.post,
            author=self.author,
            content="Comment needing moderation",
        )
        self.report = CommentReport.objects.create(
            comment=self.comment,
            reason="Please review this comment",
        )
        self.url = reverse("Janitor:comment_list")

    def sign_in_as(self, member):
        session = self.client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session.save()

    def test_moderators_and_admins_can_review_and_delete_comments(self):
        for rank, name in ((98, "Moderator"), (99, "Administrator")):
            with self.subTest(rank=rank):
                comment = PostComment.objects.create(
                    post=self.post,
                    author=self.author,
                    content=f"Comment for rank {rank}",
                )
                CommentReport.objects.create(
                    comment=comment,
                    reason=f"Report for rank {rank}",
                )
                staff_member = Member.objects.create(
                    name=name,
                    email=f"{name.lower()}@example.com",
                    ranking=rank,
                )
                self.sign_in_as(staff_member)

                response = self.client.get(self.url)
                self.assertContains(response, comment.content)
                self.assertContains(response, f"Report for rank {rank}")

                response = self.client.post(
                    self.url,
                    {"action": "delete_comment", "comment": comment.pk},
                )

                self.assertRedirects(response, self.url + "?deleted=1")
                self.assertFalse(PostComment.objects.filter(pk=comment.pk).exists())
                self.assertFalse(
                    CommentReport.objects.filter(comment=comment).exists()
                )

    def test_non_moderator_cannot_access_or_delete_comments(self):
        self.sign_in_as(self.author)

        response = self.client.get(self.url)
        self.assertRedirects(
            response,
            reverse("mapViewer:default"),
            fetch_redirect_response=False,
        )

        response = self.client.post(
            self.url,
            {"action": "delete_comment", "comment": self.comment.pk},
        )
        self.assertRedirects(
            response,
            reverse("mapViewer:default"),
            fetch_redirect_response=False,
        )
        self.assertTrue(PostComment.objects.filter(pk=self.comment.pk).exists())
