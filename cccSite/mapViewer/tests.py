from pathlib import Path
from runpy import run_path

from unittest.mock import patch

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.test import Client, SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from account.models import Member
from Janitor.models import CommentReport
from .models import MapPost, MapTag, Notification, PostComment


@override_settings(DEBUG=False)
class ProductionFileServingTests(SimpleTestCase):
    def test_homepage_assets_are_served_with_debug_disabled(self):
        assets = {
            "base/basestyle.css": "text/css",
            "base/site-surface.css": "text/css",
            "base/third-party-choice.css": "text/css",
            "base/third-party-choice.js": "text/javascript",
            "base/vendor/boxicons/css/boxicons.min.css": "text/css",
            "mapViewer/mappagestyle.css": "text/css",
            "mapViewer/vendor/bulma.min.css": "text/css",
            "mapViewer/map-script.js": "text/javascript",
            "base/assets/smcm-seal.png": "image/png",
        }
        for path, content_type in assets.items():
            with self.subTest(path=path):
                response = self.client.get(f"/static/{path}")
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response["Content-Type"].split(";")[0], content_type)
                self.assertEqual(
                    b"".join(response.streaming_content), Path(finders.find(path)).read_bytes()
                )

    def test_uploaded_media_is_served_with_debug_disabled(self):
        response = self.client.get("/media/default/blankprof.png")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "image/png")
        self.assertEqual(
            b"".join(response.streaming_content),
            (Path(settings.MEDIA_ROOT) / "default" / "blankprof.png").read_bytes(),
        )


class MapPostCreationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.author = Member.objects.create(
            name="Post Author", email="author@example.com", ranking=1
        )
        session = self.client.session
        session["user"] = self.author.pk
        session["rank"] = self.author.ranking
        session.save()

    def test_map_post_submission_saves_geo_result(self):
        response = self.client.post(
            reverse("mapViewer:default"),
            {
                "title": "Community location",
                "description": "A useful community location",
                "location": "123 Main Street",
                "google_maps_consent": "on",
                "content": "A useful community location",
                "geoResult": (
                    '{"geometry": {"location": {"lat": 38.98, "lng": -76.49}}}'
                ),
            },
        )

        self.assertEqual(response.status_code, 200)
        post = MapPost.objects.get(title="Community location")
        self.assertEqual(
            post.geoCode,
            {"geometry": {"location": {"lat": 38.98, "lng": -76.49}}},
        )

    @override_settings(GOOGLE_API_KEY="test-google-key")
    @patch("mapViewer.forms.googlemaps.Client")
    def test_map_post_does_not_geocode_without_address_choice(self, client_factory):
        response = self.client.post(
            reverse("mapViewer:default"),
            {
                "title": "No-choice location",
                "description": "A location without an address-sharing choice",
                "location": "123 Main Street",
                "content": "A location without an address-sharing choice",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(MapPost.objects.filter(title="No-choice location").exists())
        client_factory.assert_not_called()


class MapPostTagsTests(TestCase):
    def test_map_api_returns_visible_geocoded_posts_and_tags(self):
        geocode = {"geometry": {"location": {"lat": 38.98, "lng": -76.49}}}
        tag = MapTag.objects.create(name="Wetlands")
        visible = MapPost.objects.create(
            title="Visible post", geoCode=geocode, visibility=1
        )
        visible.tags.add(tag)
        MapPost.objects.create(title="Pending post", geoCode=geocode, visibility=0)
        MapPost.objects.create(title="Post without coordinates", geoCode={}, visibility=1)

        response = self.client.get(reverse("mapViewer:get_posts_and_tags"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {
            "posts": [{
                "id": visible.pk,
                "title": visible.title,
                "description": visible.description,
                "geoCode": geocode,
                "tags": [tag.name],
            }],
            "tags": [tag.name],
        })

    def test_shipped_map_tags_can_be_seeded_twice(self):
        script = Path(__file__).resolve().parents[1] / "update_maptags.py"
        names = run_path(str(script))["new_tags"]
        run_path(str(script))

        self.assertCountEqual(MapTag.objects.values_list("name", flat=True), names)


class PostCommentTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.author = Member.objects.create(
            name="Post Author", email="author@example.com", ranking=1
        )
        self.commenter = Member.objects.create(
            name="Commenter", email="commenter@example.com", ranking=1
        )
        self.post = MapPost.objects.create(
            title="Community discussion",
            content="A discussion post",
            author=self.author,
            description="A discussion post",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )
        self.other_post = MapPost.objects.create(
            title="Another discussion",
            content="Another discussion post",
            author=self.author,
            description="Another discussion post",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

    def sign_in_as_commenter(self):
        session = self.client.session
        session["user"] = self.commenter.pk
        session["rank"] = self.commenter.ranking
        session.save()

    def sign_in_as(self, member):
        session = self.client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session.save()

    def test_post_detail_shows_comment_section_to_signed_out_visitor(self):
        response = self.client.get(
            reverse("mapViewer:post_detail", args=[self.post.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Comments (0)")
        self.assertContains(response, "Sign in")

    def test_post_detail_lists_nearby_posts_closest_first(self):
        nearer_post = MapPost.objects.create(
            title="Nearer post",
            content="Nearby",
            author=self.author,
            description="Nearby",
            geoCode={"lat": 39.05, "lng": -76.49},
            visibility=1,
        )
        farther_post = MapPost.objects.create(
            title="Farther post",
            content="Nearby",
            description="Nearby",
            geoCode={
                "geometry": {
                    "location": {"lat": 39.15, "lng": -76.49},
                },
            },
            visibility=1,
        )
        MapPost.objects.create(
            title="Outside radius",
            content="Too far away",
            description="Too far away",
            geoCode={"lat": 39.30, "lng": -76.49},
            visibility=1,
        )
        MapPost.objects.create(
            title="Pending nearby post",
            content="Not visible",
            description="Not visible",
            geoCode={"lat": 39.00, "lng": -76.49},
            visibility=0,
        )
        MapPost.objects.create(
            title="Post without coordinates",
            content="No location",
            description="No location",
            geoCode={},
            visibility=1,
        )

        response = self.client.get(
            reverse("mapViewer:post_detail", args=[self.post.pk])
        )

        self.assertEqual(response.status_code, 200)
        nearby_posts = response.context["nearby_posts"]
        self.assertEqual(
            [post.title for post in nearby_posts],
            ["Another discussion", nearer_post.title, farther_post.title],
        )
        self.assertLess(
            nearby_posts[1].distance_miles,
            nearby_posts[2].distance_miles,
        )
        self.assertContains(response, "Nearby posts")
        self.assertContains(
            response,
            reverse("mapViewer:post_detail", args=[nearer_post.pk]),
        )
        self.assertContains(response, "By Post Author")
        self.assertContains(response, "By Guest contributor")

    def test_signed_in_user_can_create_nested_comments(self):
        self.sign_in_as_commenter()
        post_url = reverse("mapViewer:post_detail", args=[self.post.pk])

        response = self.client.post(post_url, {
            "action": "comment",
            "content": "This is a top-level comment.",
        })
        self.assertRedirects(response, post_url + "#comments")
        comment = PostComment.objects.get()
        self.assertIsNone(comment.parent)

        response = self.client.post(post_url, {
            "action": "comment",
            "content": "This is a reply.",
            "parent": comment.pk,
        })
        self.assertRedirects(response, post_url + "#comments")
        reply = PostComment.objects.get(content="This is a reply.")
        self.assertEqual(reply.parent, comment)

        response = self.client.get(post_url)
        self.assertContains(response, "Comments (2)")
        self.assertContains(response, "This is a reply.")

    def test_comments_and_replies_notify_their_respective_authors(self):
        self.sign_in_as_commenter()
        post_url = reverse("mapViewer:post_detail", args=[self.post.pk])
        self.client.post(post_url, {
            "action": "comment",
            "content": "A comment on the post.",
        })

        post_notification = Notification.objects.get()
        self.assertEqual(post_notification.recipient, self.author)
        self.assertEqual(post_notification.notification_type, Notification.POST_COMMENT)

        comment = PostComment.objects.get()
        self.sign_in_as(self.author)
        response = self.client.get(reverse("mapViewer:notifications"))
        self.assertContains(response, "commented on your post")
        self.assertEqual(response.context["unread_notification_count"], 1)

        self.client.post(post_url, {
            "action": "comment",
            "content": "A reply to the comment.",
            "parent": comment.pk,
        })

        reply_notification = Notification.objects.get(
            notification_type=Notification.COMMENT_REPLY
        )
        self.assertEqual(reply_notification.recipient, self.commenter)
        self.assertEqual(reply_notification.actor, self.author)
        self.assertEqual(reply_notification.comment.content, "A reply to the comment.")

        self.sign_in_as_commenter()
        response = self.client.get(reverse("mapViewer:notifications"))
        self.assertContains(response, "replied to your comment")
        self.assertEqual(response.context["unread_notification_count"], 1)

        self.client.post(
            reverse("mapViewer:notifications"),
            {"notification": reply_notification.pk},
        )
        reply_notification.refresh_from_db()
        self.assertTrue(reply_notification.is_read)

    def test_users_receive_notifications_for_their_own_comments_and_replies(self):
        self.sign_in_as(self.author)
        post_url = reverse("mapViewer:post_detail", args=[self.post.pk])
        self.client.post(post_url, {
            "action": "comment",
            "content": "A comment on my own post.",
        })
        comment = PostComment.objects.get()
        post_notification = Notification.objects.get()
        self.assertEqual(post_notification.recipient, self.author)
        self.assertEqual(post_notification.actor, self.author)
        self.assertEqual(post_notification.notification_type, Notification.POST_COMMENT)

        self.client.post(post_url, {
            "action": "comment",
            "content": "A reply to my own comment.",
            "parent": comment.pk,
        })
        reply_notification = Notification.objects.get(
            notification_type=Notification.COMMENT_REPLY
        )
        self.assertEqual(reply_notification.recipient, self.author)
        self.assertEqual(reply_notification.actor, self.author)

        response = self.client.get(reverse("mapViewer:notifications"))
        self.assertContains(response, "You")
        self.assertEqual(response.context["unread_notification_count"], 2)

    def test_comment_author_can_edit_comment(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="Original comment",
        )
        self.sign_in_as(self.commenter)

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {
                "action": "edit_comment",
                "comment": comment.pk,
                "content": "Edited comment",
            },
        )

        self.assertRedirects(
            response,
            reverse("mapViewer:post_detail", args=[self.post.pk])
            + f"#comment-{comment.pk}",
        )
        comment.refresh_from_db()
        self.assertEqual(comment.content, "Edited comment")

    def test_comment_author_sees_edit_and_delete_controls(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="My comment",
        )
        self.sign_in_as(self.commenter)

        response = self.client.get(
            reverse("mapViewer:post_detail", args=[self.post.pk])
        )

        self.assertContains(response, "Save changes")
        self.assertContains(response, 'value="delete_comment"')

    def test_moderator_sees_delete_but_not_edit_control(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="A member comment",
        )
        moderator = Member.objects.create(
            name="Moderator",
            email="moderator@example.com",
            ranking=98,
        )
        self.sign_in_as(moderator)

        response = self.client.get(
            reverse("mapViewer:post_detail", args=[self.post.pk])
        )

        self.assertContains(response, 'value="delete_comment"')
        self.assertNotContains(response, "Save changes")

    def test_comment_author_can_delete_comment(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="Comment to delete",
        )
        reply = PostComment.objects.create(
            post=self.post,
            author=self.author,
            parent=comment,
            content="Reply to preserve",
        )
        self.sign_in_as(self.commenter)

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {"action": "delete_comment", "comment": comment.pk},
        )

        self.assertRedirects(
            response,
            reverse("mapViewer:post_detail", args=[self.post.pk]) + "#comments",
        )
        self.assertFalse(PostComment.objects.filter(pk=comment.pk).exists())
        reply.refresh_from_db()
        self.assertIsNone(reply.parent)

    def test_another_member_cannot_edit_or_delete_comment(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.author,
            content="Author's comment",
        )
        self.sign_in_as(self.commenter)
        post_url = reverse("mapViewer:post_detail", args=[self.post.pk])

        edit_response = self.client.post(
            post_url,
            {
                "action": "edit_comment",
                "comment": comment.pk,
                "content": "Unauthorized edit",
            },
        )
        delete_response = self.client.post(
            post_url,
            {"action": "delete_comment", "comment": comment.pk},
        )

        self.assertEqual(edit_response.status_code, 403)
        self.assertEqual(delete_response.status_code, 403)
        comment.refresh_from_db()
        self.assertEqual(comment.content, "Author's comment")

    def test_moderators_and_admins_can_delete_comments(self):
        for rank, name in ((98, "Moderator"), (99, "Administrator")):
            with self.subTest(rank=rank):
                comment = PostComment.objects.create(
                    post=self.post,
                    author=self.commenter,
                    content=f"Comment for rank {rank}",
                )
                staff_member = Member.objects.create(
                    name=name,
                    email=f"{name.lower()}@example.com",
                    ranking=rank,
                )
                self.sign_in_as(staff_member)

                response = self.client.post(
                    reverse("mapViewer:post_detail", args=[self.post.pk]),
                    {"action": "delete_comment", "comment": comment.pk},
                )

                self.assertRedirects(
                    response,
                    reverse("mapViewer:post_detail", args=[self.post.pk])
                    + "#comments",
                )
                self.assertFalse(PostComment.objects.filter(pk=comment.pk).exists())

    def test_only_comment_author_can_edit_even_when_moderator(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="Comment from another member",
        )
        moderator = Member.objects.create(
            name="Moderator",
            email="moderator@example.com",
            ranking=98,
        )
        self.sign_in_as(moderator)

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {
                "action": "edit_comment",
                "comment": comment.pk,
                "content": "Moderator edit",
            },
        )

        self.assertEqual(response.status_code, 403)
        comment.refresh_from_db()
        self.assertEqual(comment.content, "Comment from another member")

    def test_reply_parent_must_belong_to_current_post(self):
        self.sign_in_as_commenter()
        other_comment = PostComment.objects.create(
            post=self.other_post,
            author=self.commenter,
            content="Unrelated comment",
        )

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {
                "action": "comment",
                "content": "Invalid reply",
                "parent": other_comment.pk,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(PostComment.objects.filter(content="Invalid reply").exists())

    def test_comment_author_link_opens_commenter_profile(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="A comment with a profile link",
        )

        response = self.client.get(
            reverse("mapViewer:post_detail", args=[self.post.pk])
        )

        self.assertContains(
            response,
            f'href="{reverse("account:account_view", args=[self.commenter.pk])}"',
        )
        profile_response = self.client.get(
            reverse("account:account_view", args=[comment.author.pk])
        )
        self.assertEqual(profile_response.status_code, 200)
        self.assertContains(profile_response, self.commenter.name)

    def test_comments_are_disabled_for_pending_and_denied_posts(self):
        self.post.author = self.commenter
        self.post.save(update_fields=["author"])
        self.sign_in_as_commenter()

        for visibility in (0, -1):
            with self.subTest(visibility=visibility):
                self.post.visibility = visibility
                self.post.save(update_fields=("visibility",))
                post_url = reverse("mapViewer:post_detail", args=[self.post.pk])

                response = self.client.get(post_url)
                self.assertEqual(response.status_code, 200)
                self.assertNotContains(response, 'id="comment-button"')
                self.assertNotContains(response, "Reply")

                response = self.client.post(post_url, {
                    "action": "comment",
                    "content": "This comment must not be created.",
                })
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "Comments are disabled for this post.")
                self.assertFalse(
                    PostComment.objects.filter(
                        content="This comment must not be created."
                    ).exists()
                )

    def test_comments_can_be_disabled_on_a_visible_post(self):
        self.post.comments_enabled = False
        self.post.save(update_fields=("comments_enabled",))
        self.sign_in_as_commenter()
        post_url = reverse("mapViewer:post_detail", args=[self.post.pk])

        response = self.client.get(post_url)

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'id="comment-button"')
        self.assertContains(response, "Comments are disabled for this post.")

        response = self.client.post(post_url, {
            "action": "comment",
            "content": "This comment must not be created.",
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            PostComment.objects.filter(
                content="This comment must not be created."
            ).exists()
        )

    def test_user_can_report_a_comment(self):
        comment = PostComment.objects.create(
            post=self.post,
            author=self.commenter,
            content="A comment to report",
        )

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {
                "action": "report_comment",
                "comment": comment.pk,
                "reason": "This comment is inappropriate.",
            },
        )

        self.assertEqual(response.status_code, 200)
        report = CommentReport.objects.get()
        self.assertEqual(report.comment, comment)
        self.assertContains(response, "Your report has been received.")

    def test_comment_report_must_belong_to_current_post(self):
        other_comment = PostComment.objects.create(
            post=self.other_post,
            author=self.commenter,
            content="Unrelated comment",
        )

        response = self.client.post(
            reverse("mapViewer:post_detail", args=[self.post.pk]),
            {
                "action": "report_comment",
                "comment": other_comment.pk,
                "reason": "Invalid report.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(CommentReport.objects.exists())


class CommentAdminTests(TestCase):
    def setUp(self):
        admin_user = get_user_model().objects.create_superuser(
            username="comment-admin",
            email="comment-admin@example.com",
            password="test-password",
        )
        self.client.force_login(admin_user)
        member = Member.objects.create(
            name="Comment author",
            email="comment-author@example.com",
        )
        post = MapPost.objects.create(
            title="Admin discussion",
            content="Post content",
            author=member,
            description="Post description",
            geoCode={},
            visibility=1,
        )
        self.comment = PostComment.objects.create(
            post=post,
            author=member,
            content="Comment for admin review",
        )
        self.report = CommentReport.objects.create(
            comment=self.comment,
            reason="Reported comment reason",
        )

    def test_admin_can_review_and_delete_comments_and_reports(self):
        reports_url = reverse("admin:Janitor_commentreport_changelist")
        comments_url = reverse(
            "admin:mapViewer_postcomment_change",
            args=[self.comment.pk],
        )

        self.assertContains(self.client.get(reports_url), "Reported comment reason")
        self.assertContains(self.client.get(comments_url), "Reported comment reason")

        report_delete_url = reverse(
            "admin:Janitor_commentreport_delete",
            args=[self.report.pk],
        )
        report_response = self.client.post(report_delete_url, {"post": "yes"})
        self.assertEqual(report_response.status_code, 302)
        self.assertFalse(CommentReport.objects.filter(pk=self.report.pk).exists())

        comment_delete_url = reverse(
            "admin:mapViewer_postcomment_delete",
            args=[self.comment.pk],
        )
        comment_response = self.client.post(comment_delete_url, {"post": "yes"})
        self.assertEqual(comment_response.status_code, 302)
        self.assertFalse(PostComment.objects.filter(pk=self.comment.pk).exists())


class GuestPostTests(TestCase):
    def setUp(self):
        self.post_url = reverse("mapViewer:default")
        self.post_data = {
            "action": "guest_post",
            "email": "guest@example.com",
            "title": "Community garden",
            "description": "A neighborhood garden",
            "address": "123 Main Street",
            "city": "Anytown",
            "state": "MD",
            "zipcode": "20601",
            "google_maps_consent": "on",
        }

    def test_map_page_offers_login_and_guest_paths(self):
        response = self.client.get(self.post_url)

        self.assertContains(response, "Continue as guest")
        self.assertContains(
            response,
            reverse("account:signin") + "?next=/account/create-forum/",
        )
        self.assertContains(response, 'id="post-form" hidden')

    def test_guest_choice_opens_form_and_email_note_is_above_input(self):
        response = self.client.get(self.post_url, {"guest_post": "open"})
        page = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["guest_post_open"])
        self.assertNotContains(response, 'id="post-form" hidden')
        self.assertContains(response, 'name="guest_post" value="open"')
        self.assertContains(response, f'action="{self.post_url}#post-form"')
        self.assertLess(
            page.index("We will use this to contact you about your post."),
            page.index('id="email"'),
        )

    @override_settings(GOOGLE_API_KEY="test-google-key")
    @patch("mapViewer.views.googlemaps.Client")
    def test_guest_submission_is_saved_pending_and_email_is_private(self, client_factory):
        client_factory.return_value.geocode.return_value = [{
            "geometry": {
                "location": {
                    "lat": 38.98,
                    "lng": -76.49,
                },
            },
        }]

        response = self.client.post(self.post_url, self.post_data)

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response["Location"],
            self.post_url + "?guest_post=submitted#post-form",
        )
        post = MapPost.objects.get(title="Community garden")
        self.assertIsNone(post.author)
        self.assertEqual(post.guest_email, "guest@example.com")
        self.assertEqual(post.visibility, 0)
        client_factory.return_value.geocode.assert_called_once_with(
            "123 Main Street, Anytown, MD, 20601"
        )

        post.visibility = 1
        post.save(update_fields=["visibility"])
        map_response = self.client.get(self.post_url)
        detail_response = self.client.get(
            reverse("mapViewer:post_detail", args=[post.pk])
        )
        self.assertContains(map_response, "Community garden")
        self.assertNotContains(map_response, "guest@example.com")
        self.assertContains(detail_response, "Guest contributor")
        self.assertNotContains(detail_response, "guest@example.com")

    def test_invalid_guest_email_keeps_form_open_without_creating_a_post(self):
        self.post_data["email"] = "not-an-email"

        response = self.client.post(self.post_url, self.post_data)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["guest_post_open"])
        self.assertContains(response, "Enter a valid email address.")
        self.assertFalse(MapPost.objects.exists())

    @override_settings(GOOGLE_API_KEY="test-google-key")
    @patch("mapViewer.views.googlemaps.Client")
    def test_guest_submission_requires_a_geocodable_address(self, client_factory):
        client_factory.return_value.geocode.return_value = []

        response = self.client.post(self.post_url, self.post_data)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["guest_post_open"])
        self.assertContains(response, "We couldn&#x27;t find that address.")
        self.assertFalse(MapPost.objects.exists())

    @override_settings(GOOGLE_API_KEY="test-google-key")
    @patch("mapViewer.views.googlemaps.Client")
    def test_guest_submission_does_not_geocode_without_address_choice(self, client_factory):
        post_data = self.post_data.copy()
        post_data.pop("google_maps_consent")

        response = self.client.post(self.post_url, post_data)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["guest_post_open"])
        self.assertFalse(MapPost.objects.exists())
        client_factory.assert_not_called()


# issue #78: the map filter works on the page without reloading, so the page sends every visible post
# (with its text and topics), and the topics list has a search box
class MapFilterTests(TestCase):
    def setUp(self):
        self.oysters = MapTag.objects.create(name="Oysters")
        self.history = MapTag.objects.create(name="History")
        self.reef = MapPost.objects.create(title="Reef restoration", content="Rebuilding the oyster reef",
                                           description="reef", geoCode={"lat": 38.1, "lng": -76.4}, visibility=1)
        self.reef.tags.set([self.oysters])
        self.walk = MapPost.objects.create(title="History walk", content="Colonial sites",
                                           description="walk", geoCode={"lat": 38.2, "lng": -76.4}, visibility=1)
        self.walk.tags.set([self.history])
        MapPost.objects.create(title="Pending post", content="oyster", description="p",
                               geoCode={"lat": 38.3, "lng": -76.4}, visibility=0)

    def map_data(self, response):
        import json
        return {item["fields"]["title"]: item["fields"] for item in json.loads(response.context["widgets"])}

    def test_page_sends_every_visible_post_with_text_and_topics(self):
        response = self.client.get(reverse("mapViewer:default") + "?q=oyster")
        data = self.map_data(response)
        self.assertEqual(set(data), {"Reef restoration", "History walk"})  # filtered on the page, not the server
        self.assertEqual(data["Reef restoration"]["content"], "Rebuilding the oyster reef")
        self.assertEqual(data["Reef restoration"]["tags"], [self.oysters.pk])

    def test_url_filter_still_hides_non_matching_uploads(self):
        response = self.client.get(reverse("mapViewer:default") + f"?q=oyster&t={self.oysters.pk}")
        self.assertContains(response, f'data-post-id="{self.reef.pk}">', html=False)
        self.assertContains(response, f'data-post-id="{self.walk.pk}" hidden>', html=False)
        self.assertNotContains(response, "Pending post")
        self.assertContains(response, '<p id="uploads-empty" hidden>', html=False)

    def test_no_matches_shows_message(self):
        response = self.client.get(reverse("mapViewer:default") + "?q=nothing-matches")
        self.assertContains(response, '<p id="uploads-empty">', html=False)

    def test_topics_can_be_searched(self):
        response = self.client.get(reverse("mapViewer:default"))
        self.assertContains(response, 'id="topic-search"')
        self.assertContains(response, 'id="filter-count"')

    def test_clear_filters_hidden_until_a_filter_is_set(self):
        self.assertContains(self.client.get(reverse("mapViewer:default")), 'id="clear-filters"')
        self.assertRegex(self.client.get(reverse("mapViewer:default")).content.decode(), r'id="clear-filters"[^>]*hidden')
        filtered = self.client.get(reverse("mapViewer:default") + "?q=reef").content.decode()
        self.assertNotRegex(filtered, r'id="clear-filters"[^>]*hidden')

class PostManagementTests(TestCase):
    def setUp(self):
        self.client = Client()

        self.author = Member.objects.create(
            name="Post Author",
            email="author@example.com",
            ranking=1,
        )

        self.other_user = Member.objects.create(
            name="Other User",
            email="other@example.com",
            ranking=1,
        )

        self.tag = MapTag.objects.create(name="Community")

        self.post = MapPost.objects.create(
            title="Original Post",
            content="Original content",
            description="Original description",
            author=self.author,
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

        self.post.tags.add(self.tag)

    def sign_in_as(self, member):
        session = self.client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session.save()

    def test_author_can_edit_own_post(self):
        self.sign_in_as(self.author)

        response = self.client.post(
            reverse("mapViewer:edit_post", args=[self.post.pk]),
            {
                "title": "Updated Post",
                "description": "Updated description",
                "content": "Updated content",
                "tags": [str(self.tag.pk)],
            },
        )

        self.assertEqual(response.status_code, 302)

        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated Post")
        self.assertEqual(self.post.description, "Updated description")
        self.assertEqual(self.post.content, "Updated content")
        self.assertIn(self.tag, self.post.tags.all())

    def test_author_can_delete_own_post(self):
        self.sign_in_as(self.author)

        comment = PostComment.objects.create(
            post=self.post,
            author=self.other_user,
            content="A comment on this post",
        )

        response = self.client.post(
            reverse("mapViewer:delete_post", args=[self.post.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(MapPost.objects.filter(pk=self.post.pk).exists())
        self.assertFalse(PostComment.objects.filter(pk=comment.pk).exists())

    def test_other_user_cannot_edit_post(self):
        self.sign_in_as(self.other_user)

        response = self.client.post(
            reverse("mapViewer:edit_post", args=[self.post.pk]),
            {
                "title": "Unauthorized edit",
                "description": "Unauthorized",
                "content": "Unauthorized",
                "tags": [],
            },
        )

        self.assertEqual(response.status_code, 403)

        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original Post")

    def test_other_user_cannot_delete_post(self):
        self.sign_in_as(self.other_user)

        response = self.client.post(
            reverse("mapViewer:delete_post", args=[self.post.pk])
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(MapPost.objects.filter(pk=self.post.pk).exists())

    def test_signed_out_user_cannot_edit_or_delete_post(self):
        edit_response = self.client.post(
            reverse("mapViewer:edit_post", args=[self.post.pk]),
            {
                "title": "Unauthorized edit",
                "description": "Unauthorized",
                "content": "Unauthorized",
                "tags": [],
            },
        )

        self.assertEqual(edit_response.status_code, 302)
        self.assertIn(reverse("account:signin"), edit_response.url)

        delete_response = self.client.post(
            reverse("mapViewer:delete_post", args=[self.post.pk])
        )

        self.assertEqual(delete_response.status_code, 302)
        self.assertIn(reverse("account:signin"), delete_response.url)
        self.assertTrue(MapPost.objects.filter(pk=self.post.pk).exists())

    def test_signed_in_user_cannot_edit_guest_post(self):
        self.sign_in_as(self.other_user)

        guest_post = MapPost.objects.create(
            title="Guest Post",
            content="Guest content",
            description="Guest description",
            author=None,
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

        response = self.client.post(
            reverse("mapViewer:edit_post", args=[guest_post.pk]),
            {
                "title": "Unauthorized edit",
                "description": "Unauthorized",
                "content": "Unauthorized",
                "tags": [],
            },
        )

        self.assertEqual(response.status_code, 403)

        guest_post.refresh_from_db()
        self.assertEqual(guest_post.title, "Guest Post")