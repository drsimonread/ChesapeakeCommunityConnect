import json
import re
from datetime import timedelta
from io import BytesIO
from unittest.mock import patch
from zipfile import ZipFile

from django.contrib.auth.hashers import identify_hasher, make_password
from django.core import mail
from django.test import TestCase, Client, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import AccountCreation, Member, GLogIn
from mapViewer.models import MapPost, PostComment

class AccountViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = Member.objects.create(name="Test User", email="test@example.com", ranking=1)
        self.glogin = GLogIn.objects.create(googleID="1234567890", referTo=self.user)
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
            'href="' + reverse("account:account_list") + '" style="background-color: #f3c10d; color: #00205c;"',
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
            'href="' + reverse("account:account_list") + '" style="background-color: #f3c10d; color: #00205c;"',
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
            'href="' + reverse("account:account_list") + '" style="background-color: #f3c10d; color: #00205c;"',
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
        verify_token.return_value = {
            "sub": "google-user-123",
            "email": "google@example.com",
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
        self.assertEqual(GLogIn.objects.get(googleID="google-user-123").referTo, member)
        session = self.client.session
        self.assertEqual(session["user"], member.pk)
        self.assertEqual(session["rank"], member.ranking)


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
            self.assertContains(response, "submitted for review")
            account = AccountCreation.objects.get(username=username)
            hasher = identify_hasher(account.password)
            self.assertEqual(hasher.algorithm, "bcrypt_sha256")
            self.assertTrue(account.check_password(password))
            self.assertFalse(account.check_password(password[:-1] + "x"))
            salts.append(hasher.decode(account.password)["salt"])

        self.assertNotEqual(*salts)


# issue #72: changing your password from the edit account page
class PasswordChangeTest(TestCase):
    def setUp(self):
        self.member = Member.objects.create(name="Pat", email="pat@example.com", ranking=1)
        self.account = AccountCreation.objects.create(
            email="pat@example.com", username="pat", displayname="Pat",
            password=make_password("oldpassword", hasher="bcrypt_sha256"), status="accepted",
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
        self.account = AccountCreation.objects.create(
            email="sam@example.com", username="sam", displayname="Sam",
            password=make_password("oldpassword", hasher="bcrypt_sha256"), status="accepted",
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
