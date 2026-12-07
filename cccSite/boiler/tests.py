

from html.parser import HTMLParser
from urllib.parse import urlsplit

# Create your tests here.
from django.test import TestCase, override_settings
from django.contrib.staticfiles import finders
from boiler.models import Message, MessageForm  
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.urls import reverse

from account.models import Member
from mapViewer.models import MapPost, PostComment
from Janitor.models import CommentReport, PostReport, UserReport


class ExternalResourceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.external_urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link":
            url = attrs.get("href", "")
        elif tag in {"script", "img", "iframe", "source", "video", "audio", "track"}:
            url = attrs.get("src", "")
        else:
            return
        parsed = urlsplit(url)
        if parsed.scheme in {"http", "https"} or parsed.netloc:
            self.external_urls.append(url)


class MessageModelTests(TestCase):

    def test_create_message(self):
        # Test creating a Message instance
        message = Message.objects.create(
            sender="Test Name",
            email="test@test.com",
            subject="Test Subject",
            message="This is a test message.",
            acknowledged=False
        )

        self.assertEqual(message.sender, "Test Name")
        self.assertEqual(message.email, "test@test.com")
        self.assertEqual(message.subject, "Test Subject")
        self.assertEqual(message.message, "This is a test message.")
        self.assertFalse(message.acknowledged)
        self.assertTrue(message.created <= timezone.now())

    def test_string_representation(self):
        # Test the __str__ method
        message = Message.objects.create(
            sender="Jane Smith",
            email="jane@example.com",
            subject="Feedback",
            message="Some feedback content."
        )
        self.assertEqual(str(message), "Jane Smith | jane@example.com | Feedback")

    def test_email_field_validation(self):
        # Test invalid email format
        message = Message(
            sender="User",
            email="Invalid Email",  # Invalid email format
            subject="Test",
            message="Invalid email test."
        )
        with self.assertRaises(ValidationError):
            message.full_clean()  # This will raise a ValidationError due to invalid email
            

class MessageFormTests(TestCase):

    def test_form_valid_data(self):
        # Test form with valid data
        form_data = {
            'sender': 'Alice Brown',
            'email': 'alice@example.com',
            'subject': 'General Inquiry',
            'message': 'This is a message.'
        }
        form = MessageForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_form_invalid_email(self):
        # Test form with invalid email
        form_data = {
            'sender': 'Bob Green',
            'email': 'invalid email',  # Invalid email format
            'subject': 'Question',
            'message': 'Hello, I have a question.'
        }
        form = MessageForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_form_placeholder_text(self):
        # Test that widgets have the correct placeholder text
        form = MessageForm()
        self.assertEqual(form.fields['sender'].widget.attrs['placeholder'], 'Name')
        self.assertEqual(form.fields['email'].widget.attrs['placeholder'], 'Email address')
        self.assertEqual(form.fields['subject'].widget.attrs['placeholder'], 'Subject')
        self.assertEqual(form.fields['message'].widget.attrs['placeholder'], 'Message')


class PrivacyNoticeTests(TestCase):

    def test_notice_pages_are_available_and_link_to_each_other(self):
        privacy_response = self.client.get(reverse("boiler:privacy_notice"))
        cookie_response = self.client.get(reverse("boiler:cookie_notice"))

        self.assertEqual(privacy_response.status_code, 200)
        self.assertContains(privacy_response, "Version 0.2")
        self.assertContains(privacy_response, "Not yet approved")
        self.assertContains(privacy_response, reverse("boiler:cookie_notice"))
        self.assertEqual(cookie_response.status_code, 200)
        self.assertContains(cookie_response, "Version 0.2")
        self.assertContains(cookie_response, "csrftoken")
        self.assertContains(cookie_response, "sessionid")
        self.assertContains(cookie_response, "g_csrf_token")
        self.assertContains(cookie_response, reverse("boiler:privacy_notice"))

    @override_settings(GOOGLE_API_KEY="test-google-key")
    def test_third_party_resources_are_absent_until_a_user_choice(self):
        signin_response = self.client.get(reverse("account:signin"))
        map_response = self.client.get(reverse("mapViewer:default"))
        posts_response = self.client.get(reverse("mapViewer:post_list"))
        self.assertContains(signin_response, "data-google-identity-choice")
        self.assertContains(map_response, "data-google-maps-choice")
        self.assertContains(map_response, "Upload descriptions")
        self.assertContains(map_response, "Show the map (loads Google Maps)")
        self.assertContains(map_response, "Enable Google Maps address suggestions")
        self.assertContains(
            map_response,
            'data-requires-google-maps-consent="id_google_maps_consent"',
            html=False,
        )

        member = Member.objects.create(
            name="Resource Test Member",
            email="resources@example.com",
            ranking=1,
        )
        session = self.client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session.save()
        manage_response = self.client.get(reverse("account:manage"))
        create_forum_response = self.client.get(reverse("account:create_forum"))
        self.assertContains(create_forum_response, "google_maps_consent")
        self.assertContains(create_forum_response, "Enable Google Maps address suggestions")

        for response in (
            signin_response,
            map_response,
            posts_response,
            manage_response,
            create_forum_response,
        ):
            parser = ExternalResourceParser()
            parser.feed(response.content.decode())
            self.assertEqual(parser.external_urls, [])

    def test_notice_stylesheet_is_discoverable_by_staticfiles(self):
        self.assertIsNotNone(finders.find("base/privacy-notices.css"))

    def test_personal_data_forms_link_to_notices(self):
        urls = (
            reverse("account:signup"),
            reverse("account:signin"),
            reverse("account:signin_form"),
            reverse("account:forgot_password"),
            reverse("boiler:help"),
            reverse("mapViewer:post_list"),
            reverse("mapViewer:default") + "?guest_post=open",
        )

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertGreaterEqual(
                    response.content.decode().count(reverse("boiler:privacy_notice")),
                    2,
                )
                self.assertGreaterEqual(
                    response.content.decode().count(reverse("boiler:cookie_notice")),
                    2,
                )

    def test_signed_in_contributor_and_moderator_forms_link_to_notices(self):
        member = Member.objects.create(
            name="Privacy Test Member",
            email="privacy@example.com",
            ranking=99,
        )
        post = MapPost.objects.create(
            title="Privacy test post",
            content="Post content",
            author=member,
            description="Post description",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )
        PostComment.objects.create(
            post=post,
            author=member,
            content="A comment",
        )
        comment = PostComment.objects.get(post=post)
        MapPost.objects.create(
            title="Pending privacy test post",
            content="Pending post content",
            author=member,
            description="Pending post description",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=0,
        )
        PostReport.objects.create(post=post, reason="Post report reason")
        CommentReport.objects.create(comment=comment, reason="Comment report reason")
        UserReport.objects.create(account=member, reason="Member report reason")
        session = self.client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session.save()

        urls = (
            reverse("account:manage"),
            reverse("account:create_forum"),
            reverse("account:account_list"),
            reverse("mapViewer:post_detail", args=[post.pk]),
            reverse("Janitor:pending_posts"),
            reverse("Janitor:manage_user", args=[member.pk]),
            reverse("Janitor:reportList"),
            reverse("Janitor:tagList"),
        )

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertGreaterEqual(
                    response.content.decode().count(reverse("boiler:privacy_notice")),
                    2,
                )
                self.assertGreaterEqual(
                    response.content.decode().count(reverse("boiler:cookie_notice")),
                    2,
                )


