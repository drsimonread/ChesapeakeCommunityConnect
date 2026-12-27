import json
import re
from datetime import timedelta
from io import BytesIO
from unittest.mock import patch
from zipfile import ZipFile
from urllib.parse import urlsplit

from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import identify_hasher, make_password
from django.core import mail
from django.db import IntegrityError, transaction
from django.test import TestCase, Client, override_settings
from django.urls import reverse
from django.utils import timezone

from Janitor.models import UserReport
from allauth.socialaccount.models import SocialAccount

from .models import AccountCreation, Member, link_google, member_for_google_id
from .services import approve_signup
from mapViewer.models import MapPost, PostComment


class UserReportViewTests(TestCase):
    def setUp(self):
        self.profile = Member.objects.create(
            name="Reported Member",
            email="reported@example.com",
        )
        self.url = reverse("account:report_user")

    def test_user_report_is_saved_and_redirects_to_profile(self):
        response = self.client.post(
            self.url,
            {
                "reported_user_id": self.profile.pk,
                "reason": "Abusive profile content",
            },
        )

        self.assertRedirects(response, self.profile.get_absolute_url)
        report = UserReport.objects.get()
        self.assertEqual(report.account, self.profile)
        self.assertEqual(report.reason, "Abusive profile content")

    def test_user_report_rejects_empty_reason(self):
        response = self.client.post(
            self.url,
            {"reported_user_id": self.profile.pk, "reason": "   "},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(UserReport.objects.exists())

    def test_user_report_rejects_unknown_member(self):
        response = self.client.post(
            self.url,
            {"reported_user_id": 999999, "reason": "Invalid target"},
        )

        self.assertEqual(response.status_code, 404)
        self.assertFalse(UserReport.objects.exists())


class AccountViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Member.objects.create(name="Test User", email="test@example.com", ranking=1)
        self.glogin = link_google(self.user, "1234567890")
        self.session = self.client.session
        self.session['user'] = self.user.pk
        self.session['rank'] = self.user.ranking
        self.session.save()

    def test_default_view_redirects_if_not_signed_in(self):
        self.session.flush()
        response = self.client.get(reverse("account:default"))
        self.assertRedirects(response, reverse("account:signin"))

    def test_default_view_shows_account_info(self):
        response = self.client.get(reverse("account:default"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test User")
        self.assertContains(response, reverse("account:create_forum"))

    def test_default_view_searches_and_filters_visible_forums_by_location(self):
        matching_post = MapPost.objects.create(
            title="Community project",
            content="A river cleanup project",
            author=self.user,
            description="River cleanup",
            geoCode={
                "formatted_address": "Annapolis, Maryland",
                "geometry": {"location": {"lat": 38.98, "lng": -76.49}},
            },
            visibility=1,
        )
        MapPost.objects.create(
            title="River cleanup",
            content="A local project",
            author=self.user,
            description="A local project",
            geoCode={
                "formatted_address": "Denton, Maryland",
                "geometry": {"location": {"lat": 38.88, "lng": -75.83}},
            },
            visibility=1,
        )
        MapPost.objects.create(
            title="Pending river project",
            content="An unpublished project",
            author=self.user,
            description="River cleanup",
            geoCode={"formatted_address": "Annapolis, Maryland"},
            visibility=0,
        )

        response = self.client.get(
            reverse("account:default"),
            {"q": "river", "location": "Annapolis"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context["visible_posts"]),
            [matching_post],
        )
        self.assertContains(response, "Community project")
        self.assertNotContains(response, "Denton, Maryland")
        self.assertContains(response, "Filter by location")

    def test_default_view_sorts_visible_forums(self):
        older_post = MapPost.objects.create(
            title="Zulu forum",
            content="Forum",
            author=self.user,
            description="Forum",
            geoCode={},
            visibility=1,
        )
        newer_post = MapPost.objects.create(
            title="Alpha forum",
            content="Forum",
            author=self.user,
            description="Forum",
            geoCode={},
            visibility=1,
        )
        MapPost.objects.filter(pk=older_post.pk).update(
            created=timezone.now() - timedelta(days=2)
        )
        MapPost.objects.filter(pk=newer_post.pk).update(
            created=timezone.now() - timedelta(days=1)
        )

        for sort, expected_titles in (
            ("az", ["Alpha forum", "Zulu forum"]),
            ("za", ["Zulu forum", "Alpha forum"]),
            ("oldest", ["Zulu forum", "Alpha forum"]),
        ):
            with self.subTest(sort=sort):
                response = self.client.get(
                    reverse("account:default"),
                    {"sort": sort},
                )
                self.assertEqual(response.status_code, 200)
                self.assertEqual(
                    [post.title for post in response.context["visible_posts"]],
                    expected_titles,
                )

    def test_profile_view_filters_visible_forums(self):
        matching_post = MapPost.objects.create(
            title="Community project",
            content="A river cleanup project",
            author=self.user,
            description="River cleanup",
            geoCode={"formatted_address": "Annapolis, Maryland"},
            visibility=1,
        )
        MapPost.objects.create(
            title="River cleanup",
            content="A local project",
            author=self.user,
            description="A local project",
            geoCode={"formatted_address": "Denton, Maryland"},
            visibility=1,
        )
        profile_url = reverse("account:account_view", args=[self.user.pk])

        response = self.client.get(
            profile_url,
            {"q": "river", "location": "Annapolis", "sort": "az"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["visible_posts"]), [matching_post])
        self.assertContains(response, "Filter by location")
        self.assertContains(response, 'option value="az" selected')
        self.assertContains(response, "Community project")
        self.assertNotContains(response, "Denton, Maryland")

    def test_manage_view_shows_current_profile_image(self):
        response = self.client.get(reverse("account:manage"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Current profile image:")
        self.assertContains(response, self.user.pic.url)
        self.assertContains(response, "Download my data")

    def test_download_data_requires_sign_in(self):
        self.session.flush()

        response = self.client.get(reverse("account:download_data"))

        self.assertRedirects(response, reverse("account:signin"))

    def test_download_data_exports_profile_posts_comments_and_photo(self):
        other_member = Member.objects.create(
            name="Other User",
            email="other@example.com",
            ranking=1,
        )
        own_post = MapPost.objects.create(
            title="My forum",
            content="My forum content",
            author=self.user,
            description="My forum",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=0,
        )
        other_post = MapPost.objects.create(
            title="Other forum",
            content="Other forum content",
            author=other_member,
            description="Other forum",
            geoCode={},
            visibility=1,
        )
        PostComment.objects.create(
            post=other_post,
            author=self.user,
            content="My comment",
        )
        PostComment.objects.create(
            post=own_post,
            author=other_member,
            content="Another person's comment",
        )
        with self.user.pic.open("rb") as photo:
            expected_photo = photo.read()

        response = self.client.get(reverse("account:download_data"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/zip")
        self.assertIn("no-store", response["Cache-Control"])
        with ZipFile(BytesIO(response.content)) as archive:
            profile = json.loads(archive.read("profile.json"))
            posts = json.loads(archive.read("posts.json"))
            comments = json.loads(archive.read("comments.json"))
            consent = json.loads(archive.read("consent.json"))

            self.assertEqual(
                set(archive.namelist()),
                {
                    "profile.json",
                    "posts.json",
                    "comments.json",
                    "consent.json",
                    profile["photo_file"],
                },
            )
            self.assertEqual(profile["name"], self.user.name)
            self.assertEqual(len(posts), 1)
            self.assertEqual(posts[0]["title"], "My forum")
            self.assertEqual(posts[0]["visibility_label"], "pending")
            self.assertEqual([comment["content"] for comment in comments], ["My comment"])
            self.assertIsNone(consent["record"])
            self.assertEqual(archive.read(profile["photo_file"]), expected_photo)

    def test_signin_redirects_signed_in_user_to_account_page(self):
        response = self.client.get(reverse("account:signin"))
        self.assertRedirects(response, reverse("account:default"))

    def test_signed_out_contributor_page_has_only_menu_sign_in(self):
        self.session.flush()
        response = self.client.get(reverse("account:signin"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "nav-auth__link")
        self.assertNotContains(response, ">Account<")
        self.assertNotContains(response, 'id="Signin"')

    def test_contributors_link_is_directory_for_signed_in_users(self):
        response = self.client.get(reverse("account:account_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'href="' + reverse("account:account_list") + '" style="background-color: var(--color-focus); color: var(--color-brand);"',
        )
        self.assertContains(response, reverse("account:account_list"))
        self.assertContains(response, "Contributors")
        self.assertContains(response, reverse("account:default"))
        self.assertContains(response, "My Account")

    def test_contributors_link_is_directory_for_signed_out_users(self):
        self.session.flush()
        response = self.client.get(reverse("account:account_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'href="' + reverse("account:account_list") + '" style="background-color: var(--color-focus); color: var(--color-brand);"',
        )
        self.assertContains(response, reverse("account:account_list"))
        self.assertContains(response, "Contributors")
        self.assertNotContains(response, ">Account<")

    def test_signed_out_contributors_page_prompts_for_sign_in(self):
        self.session.flush()
        response = self.client.get(reverse("account:account_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sign in to view contributors")
        self.assertContains(response, "⚠️")
        self.assertContains(response, "You need to sign in to view the contributors page.")
        self.assertContains(response, "contributors-signin-link")
        self.assertContains(response, "What it means to be a Contributor")
        self.assertNotContains(response, "Search by username")

    def test_signed_in_pages_include_account_in_main_menu(self):
        response = self.client.get(reverse("account:default"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '>Account<')
        self.assertContains(response, 'class="nav-account-dropdown"')
        self.assertContains(response, 'class="nav-auth nav-account-menu"')
        for url_name in (
            "default",
            "create_forum",
            "my_forums",
        ):
            self.assertContains(response, reverse("account:" + url_name))
        self.assertContains(response, reverse("account:manage"))
        self.assertContains(response, "Sign Out")
        self.assertNotContains(
            response,
            'href="' + reverse("account:account_list") + '" style="background-color: var(--color-focus); color: var(--color-brand);"',
        )
        self.assertNotContains(response, 'position:fixed;width: 15%')

    def test_account_search_lists_visible_forum_authors(self):
        self.user.about = "Community organizer and local gardener."
        self.user.save()
        MapPost.objects.create(
            title="Visible forum",
            content="A visible forum",
            author=self.user,
            description="A visible forum",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

        response = self.client.get(reverse("account:account_list"), {"q": "Test"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test User")
        self.assertContains(response, "Community organizer and local gardener.")
        self.assertContains(response, "1 forum")
        self.assertContains(
            response,
            f'class="account-btn account-btn--primary account-btn--compact" href="{reverse("account:default")}">View more</a>',
        )

    def test_contributor_directory_includes_members_without_forums_and_paginates_them(self):
        Member.objects.create(
            name="New Contributor",
            email="new-contributor@example.com",
            ranking=1,
        )
        for index in range(20):
            Member.objects.create(
                name=f"Directory Member {index:02d}",
                email=f"directory-member-{index}@example.com",
                ranking=1,
            )

        first_page = self.client.get(reverse("account:account_list"))

        self.assertEqual(first_page.status_code, 200)
        self.assertEqual(first_page.context["page_obj"].paginator.count, 22)
        self.assertEqual(first_page.context["page_obj"].paginator.num_pages, 2)
        self.assertContains(first_page, 'aria-label="Contributor pages"')
        self.assertContains(first_page, "Next")

        second_page = self.client.get(reverse("account:account_list"), {"page": "2"})

        self.assertEqual(second_page.status_code, 200)
        new_contributor = next(
            member
            for member in second_page.context["users"]
            if member.name == "New Contributor"
        )
        self.assertEqual(new_contributor.num_forums, 0)
        self.assertContains(second_page, "0 forums")

    def test_contributor_alphabet_navigator_filters_by_first_letter(self):
        MapPost.objects.create(
            title="Visible forum",
            content="A visible forum",
            author=self.user,
            description="A visible forum",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

        response = self.client.get(reverse("account:account_list"), {"letter": "T"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Browse by letter")
        self.assertContains(response, 'aria-label="Browse contributors by first letter"')
        self.assertContains(response, "Test User")
        self.assertContains(response, 'aria-current="true"')

    def test_contributor_sort_option_orders_visible_users(self):
        alpha_user = Member.objects.create(name="Alpha User", email="alpha@example.com", ranking=1)
        MapPost.objects.create(
            title="Alpha forum",
            content="A visible forum",
            author=alpha_user,
            description="A visible forum",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )
        MapPost.objects.create(
            title="Test forum",
            content="A visible forum",
            author=self.user,
            description="A visible forum",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=1,
        )

        response = self.client.get(reverse("account:account_list"), {"s": "1"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="s"', count=1)
        self.assertContains(response, 'onchange="this.form.submit()"', html=False)
        self.assertContains(response, 'option value="1" selected', html=False)
        self.assertEqual(
            [member.name for member in response.context["users"]],
            ["Test User", "Alpha User"],
        )
        self.assertContains(
            response,
            f'class="account-btn account-btn--primary account-btn--compact" href="{alpha_user.get_absolute_url}">View more</a>',
        )

    def test_create_forum_page_uses_existing_template(self):
        response = self.client.get(reverse("account:create_forum"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create a forum")
        self.assertContains(response, 'data-cf-total-steps="5"')
        self.assertContains(response, "Step 2 of 5")
        self.assertContains(response, "Review your forum details")
        self.assertContains(response, "<legend>Is this forum associated with an organization?</legend>", html=False)
        self.assertContains(response, "<legend>Visibility</legend>", html=False)
        self.assertContains(response, 'aria-live="polite" aria-atomic="true"')
        self.assertContains(response, 'id="cf-location-keyboard-help"')

    def test_create_forum_submission_creates_pending_post(self):
        response = self.client.post(reverse("account:create_forum"), {
            "title": "Community forum",
            "firstName": "Test",
            "lastName": "User",
            "location": "123 Main Street",
            "google_maps_consent": "on",
            "content": "A community forum description",
            "associated": "yes",
            "private_public": "public",
            "geoResult": '{"lat": 38.98, "lng": -76.49}',
        })
        self.assertRedirects(response, reverse("account:my_forums") + "?success=1")
        post = MapPost.objects.get(
            author=self.user, title="Community forum", visibility=0,
        )
        self.assertEqual(post.geoCode, {"lat": 38.98, "lng": -76.49})

    def test_create_forum_location_errors_are_attached_to_the_location_field(self):
        with override_settings(GOOGLE_API_KEY="test-key"), patch(
            "account.forms.googlemaps.Client"
        ) as client:
            client.return_value.geocode.return_value = []
            response = self.client.post(reverse("account:create_forum"), {
                "title": "Community forum",
                "firstName": "Test",
                "lastName": "User",
                "location": "Unrecognized place",
                "google_maps_consent": "on",
                "content": "A forum description",
                "associated": "yes",
                "private_public": "public",
            })

        self.assertEqual(response.status_code, 200)
        self.assertIn("location", response.context["form"].errors)
        self.assertContains(response, "Step 2 of 5")
        error_position = response.content.index(
            b"The address could not be located. Please check the address and try again."
        )
        location_step_position = response.content.index(b'id="cf-section-location"')
        description_step_position = response.content.index(b'id="cf-section-description"')
        self.assertGreater(error_position, location_step_position)
        self.assertLess(error_position, description_step_position)

    @override_settings(GOOGLE_API_KEY="test-google-key")
    @patch("account.forms.googlemaps.Client")
    def test_create_forum_does_not_geocode_without_address_choice(self, client_factory):
        response = self.client.post(reverse("account:create_forum"), {
            "title": "No-choice forum",
            "firstName": "Test",
            "lastName": "User",
            "location": "123 Main Street",
            "content": "A forum without an address-sharing choice",
            "associated": "yes",
            "private_public": "public",
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(MapPost.objects.filter(title="No-choice forum").exists())
        client_factory.assert_not_called()

    @override_settings(GOOGLE_API_KEY="test-google-key")
    def test_create_forum_submission_geocodes_typed_address(self):
        with patch("account.forms.googlemaps.Client") as client:
            client.return_value.geocode.return_value = [{
                "geometry": {
                    "location": {"lat": 38.98, "lng": -76.49},
                },
            }]
            response = self.client.post(reverse("account:create_forum"), {
                "title": "Typed address forum",
                "firstName": "Test",
                "lastName": "User",
                "location": "123 Main Street",
                "google_maps_consent": "on",
                "content": "A forum with a typed address",
                "associated": "yes",
                "private_public": "public",
            })

        self.assertRedirects(response, reverse("account:my_forums") + "?success=1")
        post = MapPost.objects.get(title="Typed address forum")
        self.assertEqual(
            post.geoCode,
            {"geometry": {"location": {"lat": 38.98, "lng": -76.49}}},
        )

    def test_create_forum_submission_can_disable_comments(self):
        response = self.client.post(reverse("account:create_forum"), {
            "title": "No comments forum",
            "firstName": "Test",
            "lastName": "User",
            "location": "123 Main Street",
            "google_maps_consent": "on",
            "content": "A forum without comments",
            "associated": "yes",
            "private_public": "public",
            "disable_comments": "on",
            "geoResult": '{"lat": 38.98, "lng": -76.49}',
        })

        self.assertRedirects(response, reverse("account:my_forums") + "?success=1")
        post = MapPost.objects.get(title="No comments forum")
        self.assertFalse(post.comments_enabled)

    def test_my_forums_shows_member_posts(self):
        MapPost.objects.create(
            title="Pending forum",
            content="A forum awaiting review",
            author=self.user,
            description="A forum awaiting review",
            geoCode={"lat": 38.98, "lng": -76.49},
            visibility=0,
        )

        response = self.client.get(reverse("account:my_forums"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pending forum")
        self.assertContains(response, "Pending review")

    def test_my_forums_redirects_if_not_signed_in(self):
        self.session.flush()
        response = self.client.get(reverse("account:my_forums"))
        self.assertRedirects(response, reverse("account:signin"))

    def test_manage_view_redirects_if_not_signed_in(self):
        self.session.flush()
        response = self.client.get(reverse("account:manage"))
        self.assertRedirects(response, "/account/signin/")

    def test_manage_view_updates_user_info(self):
        response = self.client.post(reverse("account:manage"), {'name': "Updated User", 'email': "updated@example.com"})
        self.user.refresh_from_db()
        self.assertEqual(self.user.name, "Updated User")
        self.assertRedirects(response, "/account/")

    def test_authG_view_invalid_request(self):
        response = self.client.get(reverse("account:authG"))
        self.assertRedirects(response, reverse("account:account_list"))

    def test_authG_view_invalid_csrf(self):
        response = self.client.post(reverse("account:authG"), {'g_csrf_token': 'invalid'})
        self.assertContains(response, "Something went wrong, no csrf cookie", status_code=200)

    @patch("account.views.id_token.verify_oauth2_token")
    def test_google_signin_creates_member_and_starts_session(self, verify_token):
        self.client.session.flush()
        verify_token.return_value = {
            "sub": "google-user-123",
            "email": "google@example.com",
            "email_verified": True,
            "given_name": "Google",
            "family_name": "User",
        }
        self.client.cookies["g_csrf_token"] = "valid-token"

        response = self.client.post(
            reverse("account:authG"),
            {
                "g_csrf_token": "valid-token",
                "credential": "valid-google-credential",
            },
        )

        self.assertRedirects(response, reverse("account:default"), fetch_redirect_response=False)
        member = Member.objects.get(email="google@example.com")
        self.assertEqual(member.name, "Google User")
        self.assertEqual(member_for_google_id("google-user-123"), member)
        session = self.client.session
        self.assertEqual(session["user"], member.pk)
        self.assertEqual(session["rank"], member.ranking)


class GoogleIdentityLinkTests(TestCase):
    def setUp(self):
        self.member = Member.objects.create(
            name="Password Member",
            email="password-member@example.com",
            ranking=1,
        )
        self.account = AccountCreation.objects.create(
            member=self.member,
            email=self.member.email,
            username="password-member",
            displayname=self.member.name,
            password=make_password("member-password", hasher="bcrypt_sha256"),
            email_verified=True,
            status="accepted",
        )

    def post_google_token(self, claims):
        self.client.cookies["g_csrf_token"] = "valid-csrf"
        with patch("account.views.id_token.verify_oauth2_token", return_value=claims):
            return self.client.post(reverse("account:authG"), {
                "g_csrf_token": "valid-csrf",
                "credential": "google-token",
            })

    def test_existing_member_is_not_linked_by_google_email_alone(self):
        response = self.post_google_token({
            "sub": "unlinked-google",
            "email": self.member.email,
            "email_verified": True,
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(SocialAccount.objects.filter(provider="google", uid="unlinked-google").exists())
        self.assertFalse(self.client.session.get("user"))

    def test_password_signin_then_google_confirmation_links_identity(self):
        signin = self.client.post(reverse("account:signin_form"), {
            "username": self.account.username,
            "password": "member-password",
        })
        self.assertRedirects(
            signin,
            reverse("account:default"),
            fetch_redirect_response=False,
        )

        response = self.post_google_token({
            "sub": "password-confirmed-google",
            "email": self.member.email,
            "email_verified": True,
        })

        self.assertRedirects(
            response,
            reverse("account:default"),
            fetch_redirect_response=False,
        )
        self.assertEqual(
            member_for_google_id("password-confirmed-google"),
            self.member,
        )

    def test_google_signin_rejects_unverified_email_claim(self):
        response = self.post_google_token({
            "sub": "unverified-google",
            "email": "new-google@example.com",
            "email_verified": False,
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Member.objects.filter(email="new-google@example.com").exists())
        self.assertFalse(SocialAccount.objects.filter(provider="google", uid="unverified-google").exists())


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class SignupPasswordTest(TestCase):
    def test_signup_stores_bcrypt_hashes_with_unique_salts(self):
        password = "é" * 40
        salts = []
        for username in ("pat", "sam"):
            response = self.client.post(reverse("account:signup"), {
                "email": f"{username}@example.com",
                "username": username,
                "displayname": username,
                "password": password,
                "confirmpassword": password,
            })
            self.assertContains(response, "confirm the address")
            account = AccountCreation.objects.get(username=username)
            hasher = identify_hasher(account.password)
            self.assertEqual(hasher.algorithm, "bcrypt_sha256")
            self.assertTrue(account.check_password(password))
            self.assertFalse(account.email_verified)
            self.assertIsNone(account.member)
            self.assertFalse(account.check_password(password[:-1] + "x"))
            salts.append(hasher.decode(account.password)["salt"])

        self.assertNotEqual(*salts)

    def test_strangers_email_cannot_be_used_to_access_an_existing_member(self):
        stranger = Member.objects.create(
            name="Stranger",
            email="stranger@example.com",
            ranking=1,
        )
        link_google(stranger, "stranger-google-id")

        response = self.client.post(reverse("account:signup"), {
            "email": "stranger@example.com",
            "username": "attacker",
            "displayname": "Attacker",
            "password": "attacker-password",
            "confirmpassword": "attacker-password",
        })

        self.assertContains(response, "already exists")
        self.assertFalse(AccountCreation.objects.filter(username="attacker").exists())

        response = self.client.post(reverse("account:signin_form"), {
            "username": "attacker",
            "password": "attacker-password",
        })

        self.assertEqual(response.status_code, 200)
        self.assertFalse(self.client.session.get("user"))
        self.assertEqual(member_for_google_id("stranger-google-id"), stranger)

        legacy_claim = AccountCreation.objects.create(
            email=stranger.email,
            username="legacy-claim",
            displayname="Legacy Claim",
            password=make_password("attacker-password", hasher="bcrypt_sha256"),
            email_verified=True,
            status="pending",
        )
        self.assertFalse(approve_signup(legacy_claim))
        legacy_claim.status = "accepted"
        legacy_claim.save(update_fields=("status",))
        response = self.client.post(reverse("account:signin_form"), {
            "username": legacy_claim.username,
            "password": "attacker-password",
        })

        self.assertContains(response, "not ready to sign in")
        self.assertFalse(self.client.session.get("user"))
        self.assertIsNone(AccountCreation.objects.get(pk=legacy_claim.pk).member_id)

    def test_signup_requires_email_confirmation_and_approval_before_linked_signin(self):
        response = self.client.post(reverse("account:signup"), {
            "email": "verified@example.com",
            "username": "verified-user",
            "displayname": "Verified User",
            "password": "verified-password",
            "confirmpassword": "verified-password",
        })

        self.assertContains(response, "Check your email")
        account = AccountCreation.objects.get(username="verified-user")
        self.assertFalse(account.email_verified)
        self.assertIsNone(account.member)
        self.assertFalse(approve_signup(account))

        admin_client = Client()
        admin_client.force_login(get_user_model().objects.create_superuser(username="reviewer"))
        approval_url = reverse("admin:account_accountcreation_change", args=[account.pk])
        approval_data = {
            "email": account.email,
            "username": account.username,
            "displayname": account.displayname,
            "status": "accepted",
            "_save": "Save",
        }
        response = admin_client.post(approval_url, approval_data)
        self.assertContains(response, "The email address must be verified before approval.")
        account.refresh_from_db()
        self.assertEqual(account.status, "pending")
        self.assertIsNone(account.member_id)

        signin_response = self.client.post(reverse("account:signin_form"), {
            "username": account.username,
            "password": "verified-password",
        })
        self.assertEqual(signin_response.status_code, 200)
        self.assertFalse(self.client.session.get("user"))

        verification_url = mail.outbox[0].body.splitlines()[2]
        # django-allauth checks the link, then sends the visitor on to the "confirmed" page
        response = self.client.get(urlsplit(verification_url).path, follow=True)
        self.assertContains(response, "Your email is confirmed")
        account.refresh_from_db()
        self.assertTrue(account.email_verified)
        response = admin_client.post(approval_url, approval_data)
        self.assertRedirects(response, reverse("admin:account_accountcreation_changelist"))
        account.refresh_from_db()
        self.assertEqual(account.status, "accepted")
        self.assertIsNotNone(account.member_id)

        response = self.client.post(reverse("account:signin_form"), {
            "username": account.username,
            "password": "verified-password",
        })

        self.assertRedirects(
            response,
            reverse("account:default"),
            fetch_redirect_response=False,
        )
        self.assertEqual(self.client.session["user"], account.member_id)

    def test_signin_restores_member_for_previous_approval(self):
        account = AccountCreation.objects.create(
            email="previously-approved@example.com",
            username="previously-approved",
            displayname="Previously Approved",
            password=make_password("verified-password", hasher="bcrypt_sha256"),
            email_verified=True,
            status="accepted",
        )
        signin_url = reverse("account:signin_form")

        response = self.client.post(signin_url, {
            "username": account.username,
            "password": "incorrect-password",
        })
        self.assertContains(response, "The username or password is incorrect.")
        self.assertFalse(Member.objects.filter(email=account.email).exists())

        response = self.client.post(signin_url, {
            "username": account.username,
            "password": "verified-password",
        })
        self.assertRedirects(response, reverse("account:default"))
        account.refresh_from_db()
        self.assertEqual(account.member.email, account.email)
        self.assertEqual(self.client.session["user"], account.member_id)

    def test_database_enforces_case_insensitive_account_identity_uniqueness(self):
        Member.objects.create(name="Member", email="member@example.com")
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Member.objects.create(name="Duplicate", email="MEMBER@example.com")

        AccountCreation.objects.create(
            email="account@example.com",
            username="unique-user",
            displayname="Unique",
            password=make_password("password123", hasher="bcrypt_sha256"),
        )
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                AccountCreation.objects.create(
                    email="other@example.com",
                    username="UNIQUE-USER",
                    displayname="Duplicate",
                    password=make_password("password123", hasher="bcrypt_sha256"),
                )


# issue #72: changing your password from the edit account page
class PasswordChangeTest(TestCase):
    def setUp(self):
        self.member = Member.objects.create(name="Pat", email="pat@example.com", ranking=1)
        self.account = AccountCreation.objects.create(
            email="pat@example.com", username="pat", displayname="Pat",
            password=make_password("oldpassword", hasher="bcrypt_sha256"), status="accepted",
            member=self.member, email_verified=True,
        )
        session = self.client.session
        session["user"] = self.member.pk
        session["rank"] = self.member.ranking
        session.save()

    def change(self, current, new, confirm):
        return self.client.post(reverse("account:manage"), {
            "change_password": "Change password",
            "current_password": current,
            "new_password": new,
            "confirm_password": confirm,
        })

    def test_form_shows_for_password_accounts(self):
        response = self.client.get(reverse("account:manage"))
        self.assertContains(response, 'id="password-form"')

    def test_change_password(self):
        response = self.change("oldpassword", "newpassword1", "newpassword1")
        self.assertRedirects(response, reverse("account:manage") + "?password=changed")
        self.account.refresh_from_db()
        self.assertEqual(identify_hasher(self.account.password).algorithm, "bcrypt_sha256")
        self.assertTrue(self.account.check_password("newpassword1"))
        self.assertContains(self.client.get(response.url), "Your password has been changed.")

    def test_can_sign_in_with_new_password(self):
        self.change("oldpassword", "newpassword1", "newpassword1")
        self.client.session.flush()
        response = self.client.post(reverse("account:signin_form"), {"username": "pat", "password": "newpassword1"})
        self.assertRedirects(response, reverse("account:default"), fetch_redirect_response=False)

    def assert_rejected(self, response, message):
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, message)
        original_hash = self.account.password
        self.account.refresh_from_db()
        self.assertEqual(self.account.password, original_hash)

    def test_wrong_current_password(self):
        self.assert_rejected(self.change("wrong", "newpassword1", "newpassword1"), "Your current password is incorrect.")

    def test_new_passwords_do_not_match(self):
        self.assert_rejected(self.change("oldpassword", "newpassword1", "newpassword2"), "The new passwords do not match.")

    def test_new_password_too_short(self):
        self.assert_rejected(self.change("oldpassword", "short", "short"), "at least 8 characters")

    def test_new_password_same_as_old(self):
        self.assert_rejected(self.change("oldpassword", "oldpassword", "oldpassword"), "must be different")

    def test_profile_form_still_works(self):
        response = self.client.post(reverse("account:manage"), {"name": "Patricia", "email": "pat@example.com", "about": ""})
        self.assertRedirects(response, "/account/", fetch_redirect_response=False)
        self.member.refresh_from_db()
        self.assertEqual(self.member.name, "Patricia")

    def test_google_only_account_has_no_password_form(self):
        self.account.delete()
        response = self.client.get(reverse("account:manage"))
        self.assertNotContains(response, 'id="password-form"')
        self.assertContains(response, "You sign in with Google")

    def test_signed_out_user_is_sent_to_sign_in(self):
        self.client.session.flush()
        self.client.cookies.clear()
        response = self.client.post(reverse("account:manage"), {"change_password": "1"})
        self.assertRedirects(response, "/account/signin/", fetch_redirect_response=False)


class LoginNextRedirectTests(TestCase):
    def setUp(self):
        self.account = AccountCreation.objects.create(
            email="next@example.com",
            username="next-user",
            displayname="Next User",
            password=make_password("password123", hasher="bcrypt_sha256"),
            status="accepted",
            member=Member.objects.create(
                name="Next User",
                email="next@example.com",
                ranking=1,
            ),
            email_verified=True,
        )
        self.create_post_url = reverse("account:create_forum")

    def test_password_signin_redirects_to_requested_create_post_page(self):
        response = self.client.post(reverse("account:signin_form"), {
            "username": self.account.username,
            "password": "password123",
            "next": self.create_post_url,
        })

        self.assertRedirects(
            response,
            self.create_post_url,
            fetch_redirect_response=False,
        )

    def test_password_signin_rejects_external_next_url(self):
        response = self.client.post(reverse("account:signin_form"), {
            "username": self.account.username,
            "password": "password123",
            "next": "https://example.invalid/account/create-forum/",
        })

        self.assertRedirects(
            response,
            reverse("account:default"),
            fetch_redirect_response=False,
        )

    def test_google_signin_redirects_to_requested_create_post_page(self):
        self.client.cookies["g_csrf_token"] = "valid-csrf"
        with patch(
            "account.views.id_token.verify_oauth2_token",
            return_value={
                "sub": "google-next-user",
                "given_name": "Google User",
                "email": "google-next@example.com",
                "email_verified": True,
            },
        ):
            response = self.client.post(
                reverse("account:authG"),
                {
                    "g_csrf_token": "valid-csrf",
                    "credential": "test-token",
                    "state": self.create_post_url,
                },
            )

        self.assertRedirects(
            response,
            self.create_post_url,
            fetch_redirect_response=False,
        )

    def test_signin_page_passes_next_to_google_and_password_login(self):
        response = self.client.get(
            reverse("account:signin"),
            {"next": self.create_post_url},
        )

        self.assertContains(
            response,
            f'data-login_uri="http://testserver{reverse("account:authG")}"',
        )
        self.assertContains(response, f'data-state="{self.create_post_url}"')
        self.assertContains(response, "signin-form/?next=/account/create-forum/")


# issue #71: resetting a forgotten password with an emailed link
@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class PasswordResetTest(TestCase):
    def setUp(self):
        self.member = Member.objects.create(
            name="Sam",
            email="sam@example.com",
            ranking=1,
        )
        self.account = AccountCreation.objects.create(
            email="sam@example.com", username="sam", displayname="Sam",
            password=make_password("oldpassword", hasher="bcrypt_sha256"), status="accepted",
            member=self.member, email_verified=True,
        )

    def request_link(self, email="sam@example.com"):
        return self.client.post(reverse("account:forgot_password"), {"email": email})

    def emailed_link(self):
        self.request_link()
        self.assertEqual(len(mail.outbox), 1)
        return re.search(r"http://testserver(/account/reset-password/\S+/)", mail.outbox[0].body).group(1)

    def reset(self, link, new, confirm=None):
        return self.client.post(link, {"new_password": new, "confirm_password": new if confirm is None else confirm})

    def test_sign_in_page_links_to_forgot_password(self):
        self.assertContains(self.client.get(reverse("account:signin_form")), reverse("account:forgot_password"))

    def test_email_sent_to_the_account(self):
        response = self.request_link("SAM@example.com")
        self.assertContains(response, "we've sent it a link")
        self.assertEqual(mail.outbox[0].to, ["sam@example.com"])
        self.assertIn('"sam"', mail.outbox[0].body)

    def test_unknown_email_gets_same_message_and_no_email(self):
        response = self.request_link("nobody@example.com")
        self.assertContains(response, "we've sent it a link")
        self.assertEqual(len(mail.outbox), 0)

    def test_pending_account_gets_no_email(self):
        self.account.status = "pending"
        self.account.save()
        self.request_link()
        self.assertEqual(len(mail.outbox), 0)

    def test_reset_with_link_then_sign_in(self):
        link = self.emailed_link()
        self.assertContains(self.client.get(link), "Choose a new password for")
        response = self.reset(link, "brandnewpass")
        self.assertRedirects(response, reverse("account:signin_form") + "?reset=done")
        self.assertContains(self.client.get(response.url), "Your password has been reset.")
        self.account.refresh_from_db()
        self.assertEqual(identify_hasher(self.account.password).algorithm, "bcrypt_sha256")
        self.assertTrue(self.account.check_password("brandnewpass"))
        signin = self.client.post(reverse("account:signin_form"), {"username": "sam", "password": "brandnewpass"})
        self.assertRedirects(signin, reverse("account:default"), fetch_redirect_response=False)

    def test_link_only_works_once(self):
        link = self.emailed_link()
        self.reset(link, "brandnewpass")
        self.account.refresh_from_db()
        updated_hash = self.account.password
        self.assertContains(self.client.get(link), "invalid or has expired")
        self.reset(link, "anotherpass1")
        self.account.refresh_from_db()
        self.assertEqual(self.account.password, updated_hash)

    def test_link_expires(self):
        link = self.emailed_link()
        with override_settings(PASSWORD_RESET_TIMEOUT=-1):
            self.assertContains(self.client.get(link), "invalid or has expired")

    def test_tampered_link_rejected(self):
        link = self.emailed_link()
        self.assertContains(self.client.get(link[:-3] + "xx/"), "invalid or has expired")
        self.assertContains(self.client.get("/account/reset-password/notanid/abc-def/"), "invalid or has expired")

    def test_new_password_rules(self):
        link = self.emailed_link()
        original_hash = self.account.password
        self.assertContains(self.reset(link, "brandnewpass", "different123"), "do not match")
        self.assertContains(self.reset(link, "short"), "at least 8 characters")
        self.account.refresh_from_db()
        self.assertEqual(self.account.password, original_hash)

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend", EMAIL_HOST="invalid.invalid", EMAIL_PORT=1)
    def test_email_failure_still_shows_message(self):
        with self.assertLogs("account.views", level="ERROR"):
            response = self.request_link()
        self.assertContains(response, "we've sent it a link")


# issue #150 (GDPR-08): deleting an account leaves no trace of the member in the database or the file store,
# while their posts and comments stay as "Former member" and other people's replies survive
import io
import os
import shutil
import tempfile
import time as _time

from django.apps import apps
from django.contrib.sessions.models import Session
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.db import models as _models
from PIL import Image

from Janitor.models import UserReport, PostReport
from mapViewer.models import PostComment

GEO = {"lat": 38.19, "lng": -76.43}


def _png():
    data = io.BytesIO()
    Image.new("RGB", (4, 4), "navy").save(data, "PNG")
    return SimpleUploadedFile("me.png", data.getvalue(), content_type="image/png")


class AccountDeletionTest(TestCase):
    def setUp(self):
        self.media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.media, ignore_errors=True)
        media_override = override_settings(MEDIA_ROOT=self.media)
        media_override.enable()
        self.addCleanup(media_override.disable)

        self.email = "deleteme@example.com"
        self.name = "Unique Deletename"
        self.member = Member.objects.create(name=self.name, email=self.email, about="Deletename's about text")
        self.member.pic = _png()
        self.member.save()
        self.photo_path = self.member.pic.path
        account = AccountCreation(member=self.member, email=self.email, username="deletename",
                                  displayname=self.name, status="accepted", email_verified=True)
        account.set_password("correct-horse-1")
        account.save()
        link_google(self.member, "google-sub-deletename")

        self.other = Member.objects.create(name="Other Person", email="other@example.com")
        self.post = MapPost.objects.create(title="Their post", content="c", description="d", geoCode=GEO,
                                           author=self.member, visibility=1)
        self.comment = PostComment.objects.create(post=self.post, author=self.member, content="their comment")
        self.reply = PostComment.objects.create(post=self.post, author=self.other, parent=self.comment,
                                                content="a reply by someone else")
        UserReport.objects.create(account=self.member, reason="report about them")
        PostReport.objects.create(post=self.post, reason="report about the post")

        self.sign_in(self.client, self.member)
        self.other_device = Client()
        self.sign_in(self.other_device, self.member)

    def sign_in(self, client, member):
        session = client.session
        session["user"] = member.pk
        session["rank"] = member.ranking
        session["name"] = member.name
        session.save()

    def delete(self, client=None, **data):
        data = {"password": "correct-horse-1", "understand": "yes", **data}
        with self.captureOnCommitCallbacks(execute=True):
            return (client or self.client).post(reverse("account:delete_account"), data)

    def assert_no_trace(self, pk):
        # every text field of every row in every table: nothing mentions the member's email or name
        for model in apps.get_models():
            text_fields = [f.name for f in model._meta.get_fields()
                           if isinstance(f, (_models.CharField, _models.TextField, _models.EmailField))]
            for row in model.objects.all().values(*text_fields) if text_fields else []:
                for value in row.values():
                    self.assertNotIn(self.email, str(value).lower(), f"{model.__name__} still mentions the email")
                    self.assertNotIn("deletename", str(value).lower(), f"{model.__name__} still mentions the member")
        self.assertFalse(Member.objects.filter(pk=pk).exists())
        for session in Session.objects.all():
            self.assertNotEqual(session.get_decoded().get("user"), pk)
        # the file store: the photo and the member's folder are gone
        self.assertFalse(os.path.exists(self.photo_path))
        self.assertFalse(os.path.exists(os.path.join(self.media, "users", str(pk))))

    def assert_content_kept(self):
        self.post.refresh_from_db()
        self.comment.refresh_from_db()
        self.assertIsNone(self.post.author)
        self.assertTrue(self.post.author_deleted)
        self.assertEqual(self.post.author_label, "Former member")
        self.assertEqual(self.comment.author_label, "Former member")
        self.assertTrue(PostComment.objects.filter(pk=self.reply.pk, parent=self.comment, author=self.other).exists())
        self.assertTrue(PostReport.objects.filter(post=self.post).exists())

    def test_end_to_end_delete_with_password(self):
        pk = self.member.pk
        page = self.client.get(reverse("account:delete_account"))
        self.assertContains(page, "can't be undone")
        self.assertContains(page, "1 map post and 1 comment")

        response = self.delete()
        self.assertRedirects(response, reverse("account:account_deleted"))
        self.assert_no_trace(pk)
        self.assert_content_kept()
        # signed out here and on the other device
        self.assertRedirects(self.client.get(reverse("account:manage")), "/account/signin/", fetch_redirect_response=False)
        self.assertRedirects(self.other_device.get(reverse("account:manage")), "/account/signin/", fetch_redirect_response=False)

    def test_post_and_comment_pages_show_former_member(self):
        self.delete()
        page = self.other_device.get(reverse("mapViewer:post_detail", args=[self.post.pk]))
        self.assertContains(page, "Former member")
        self.assertContains(page, "a reply by someone else")
        self.assertNotContains(page, self.name)

    def test_wrong_password_deletes_nothing(self):
        response = self.delete(password="wrong")
        self.assertContains(response, "Your password is incorrect.")
        self.assertTrue(Member.objects.filter(pk=self.member.pk).exists())
        self.assertTrue(os.path.exists(self.photo_path))

    def test_must_tick_the_box(self):
        response = self.delete(understand="")
        self.assertContains(response, "Tick the box")
        self.assertTrue(Member.objects.filter(pk=self.member.pk).exists())

    def test_signed_out_user_is_sent_to_sign_in(self):
        anonymous = Client()
        response = anonymous.post(reverse("account:delete_account"), {"password": "x", "understand": "yes"})
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account:signin"), response.url)
        self.assertTrue(Member.objects.filter(pk=self.member.pk).exists())

    def google_confirm(self, sub="google-sub-deletename"):
        self.client.cookies["g_csrf_token"] = "tok"
        with patch("account.views.id_token.verify_oauth2_token", return_value={"sub": sub, "email": self.email}):
            return self.client.post(reverse("account:delete_account_google"), {"credential": "c", "g_csrf_token": "tok"})

    def test_google_only_member_deletes_after_reconfirming(self):
        AccountCreation.objects.filter(member=self.member).delete()
        pk = self.member.pk
        page = self.client.get(reverse("account:delete_account"))
        self.assertContains(page, "confirm it's you with Google")
        self.assertNotContains(page, 'name="password"')
        self.assertContains(self.delete(), "Confirm with Google before deleting")
        self.assertTrue(Member.objects.filter(pk=pk).exists())

        self.assertRedirects(self.google_confirm(), reverse("account:delete_account"), fetch_redirect_response=False)
        self.assertContains(self.client.get(reverse("account:delete_account")), "Confirmed with Google")
        self.assertRedirects(self.delete(password=""), reverse("account:account_deleted"))
        self.assert_no_trace(pk)

    def test_a_different_google_account_is_refused(self):
        response = self.google_confirm(sub="someone-else")
        self.assertIn("google=other", response.url)
        self.assertNotIn("delete_google_confirmed_at", self.client.session)

    def test_google_confirmation_expires(self):
        AccountCreation.objects.filter(member=self.member).delete()
        self.google_confirm()
        session = self.client.session
        session["delete_google_confirmed_at"] = _time.time() - 600
        session.save()
        self.assertContains(self.delete(password=""), "Confirm with Google before deleting")
        self.assertTrue(Member.objects.filter(pk=self.member.pk).exists())

    def test_admin_delete_follows_the_same_rules(self):
        pk = self.member.pk
        admin_client = Client()
        admin_client.force_login(get_user_model().objects.create_superuser(username="mod", password="x"))
        admin_client.post(reverse("admin:account_member_change", args=[pk]), {
            "name": self.name, "email": self.email, "ranking": 1, "about": "edited by a moderator",
        })
        from django.contrib.admin.models import LogEntry
        self.assertTrue(LogEntry.objects.filter(object_repr=self.name).exists())
        with self.captureOnCommitCallbacks(execute=True):
            response = admin_client.post(reverse("admin:account_member_changelist"), {
                "action": "delete_selected", "_selected_action": [pk], "post": "yes",
            })
        self.assertEqual(response.status_code, 302)
        self.assert_no_trace(pk)
        self.assert_content_kept()

    def test_moderator_command(self):
        pk = self.member.pk
        with self.captureOnCommitCallbacks(execute=True):
            call_command("delete_member", self.email.upper(), "--yes", stdout=io.StringIO())
        self.assert_no_trace(pk)
        self.assert_content_kept()

    def test_edit_account_links_to_delete(self):
        self.assertContains(self.client.get(reverse("account:manage")), reverse("account:delete_account"))
