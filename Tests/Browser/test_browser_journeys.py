"""Journeys: several pages in a row, using the site's own buttons.

The tests in the other directories send a form's fields straight to the
site. These press the buttons a person would press, so they also fail when
a button is missing, hidden or leads to the wrong place.

Covers REQ-012 (create a forum), REQ-017 (comments), REQ-018 (reports),
REQ-021 and REQ-022 (approval) and REQ-027 (signing in), with REQ-048, AC 2
(the keyboard).
"""
from unittest.mock import patch

from django.test import override_settings
from django.urls import reverse
from selenium.webdriver.common.keys import Keys

from account.models import AccountCreation
from Janitor.models import PostReport
from mapViewer.models import MapPost, PostComment

import browser
import support


class BrowserJourneys(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        self.moderator = support.make_member("Mo Derator", rank=support.MODERATOR)

    def press_continue(self, next_step):
        """Press the wizard's Continue button and wait for a step to appear."""
        self.find("#cf-wizard-next").click()
        step = self.find('.cf-wizard__slide[data-cf-step="%d"]' % next_step)
        self.wait_until(step.is_displayed, "step %d of the form" % next_step)

    # The site would ask Google Maps where the address is. We stand in for
    # Google (as the tests in Tests/Contributing do), so no test uses the
    # network, and we give the site a made-up key so that it asks at all.
    @override_settings(GOOGLE_API_KEY="a-key-for-tests")
    def test_req012_to_req022_forum_goes_from_the_form_to_the_map_page(self):
        """REQ-012, REQ-021, REQ-022: a contributor fills in the five steps of the form; a
        moderator presses Approve; the forum is then listed on the map page."""
        self.sign_in(self.member)
        self.open(reverse("account:create_forum"))

        # Step 1: title and name.
        self.find("[name=title]").send_keys("Oyster reef restoration")
        self.find("[name=firstName]").clear()
        self.find("[name=firstName]").send_keys("Ada")
        self.find("[name=lastName]").clear()
        self.find("[name=lastName]").send_keys("Lovelace")
        self.press_continue(2)
        # Step 2: where it is.
        self.find("[name=location]").send_keys("1 Dock Street, Annapolis, MD")
        consent = self.find("[name=google_maps_consent]")
        if not consent.is_selected():
            self.script("arguments[0].click();", consent)
        self.press_continue(3)
        # Step 3: the description.
        self.find("[name=content]").send_keys("Volunteers rebuild oyster reefs every Saturday.")
        self.press_continue(4)
        # Step 4: who is posting, and who may read it.
        self.script("arguments[0].click();", self.find("[name=associated][value=yes]"))
        self.script("arguments[0].click();", self.find("[name=private_public][value=public]"))
        self.press_continue(5)
        # Step 5: review and submit.
        with patch("account.forms.googlemaps.Client") as google_maps:
            google_maps.return_value.geocode.return_value = [
                {"geometry": {"location": support.ANNAPOLIS}}
            ]
            submit = self.find("#id_submit")
            self.wait_until(submit.is_displayed, "the Submit button")
            submit.click()
            self.wait_until(lambda: MapPost.objects.count() == 1, "the forum to be saved")

        forum = MapPost.objects.get()
        self.assertEqual(forum.title, "Oyster reef restoration")
        self.assertEqual(forum.visibility, support.PENDING)

        # The moderator approves it with the button on the list of requests.
        self.browser.delete_all_cookies()
        self.sign_in(self.moderator)
        self.open(reverse("Janitor:pending_posts"))
        self.find('button[name=action][value=approve]').click()
        self.wait_until(
            lambda: MapPost.objects.get().visibility == support.APPROVED, "the forum to be approved"
        )

        # Any visitor now finds it on the map page.
        self.browser.delete_all_cookies()
        self.open(reverse("mapViewer:default"))
        self.assertIn("Oyster reef restoration", self.find("body").get_attribute("textContent"))

    def test_req012_ac2_wizard_does_not_move_on_without_a_title(self):
        """REQ-012, AC 2: with no title typed, Continue stays on the first step."""
        self.sign_in(self.member)
        self.open(reverse("account:create_forum"))

        self.find("#cf-wizard-next").click()

        self.assertTrue(self.find('.cf-wizard__slide[data-cf-step="1"]').is_displayed())
        self.assertFalse(self.find('.cf-wizard__slide[data-cf-step="2"]').is_displayed())

    def test_req018_report_control_opens_the_form_and_the_report_is_saved(self):
        """REQ-018, AC 1 and 2: the Report control unfolds a form; a reason and its button save the report."""
        forum = support.make_forum("Reef restoration", author=self.member)
        self.open(forum.get_absolute_url)
        reason = self.find(".report-panel [name=reason]")
        self.assertFalse(reason.is_displayed())

        self.find("#report-button").click()
        self.wait_until(reason.is_displayed, "the report form to unfold")
        reason.send_keys("This is an advertisement.")
        self.find(".report-panel form [type=submit]").click()

        self.wait_until(lambda: PostReport.objects.count() == 1, "the report to be saved")
        self.assertEqual(PostReport.objects.get().reason, "This is an advertisement.")

    def test_req017_comment_and_reply_through_the_page(self):
        """REQ-017, AC 1 and 2: a contributor comments with the page's form, then replies to the comment."""
        forum = support.make_forum("Reef restoration", author=self.member)
        self.sign_in(self.member)
        self.open(forum.get_absolute_url)

        # The comment form is folded away until "Comment" is chosen.
        self.find("#comment-button").click()
        self.find(".comment-composer [name=content]").send_keys("Where do we meet?")
        self.find(".comment-composer form [type=submit]").click()
        self.wait_until(lambda: PostComment.objects.count() == 1, "the comment to be saved")

        # So is the reply form under each comment.
        self.find(".comment__reply summary").click()
        self.find(".comment__reply [name=content]").send_keys("At the dock.")
        self.find(".comment__reply form [type=submit]").click()
        self.wait_until(lambda: PostComment.objects.count() == 2, "the reply to be saved")

        first = PostComment.objects.get(content="Where do we meet?")
        self.assertEqual(PostComment.objects.get(content="At the dock.").parent, first)

    def test_req027_sign_in_with_the_keyboard_alone(self):
        """REQ-027, AC 2, with REQ-048, AC 2: type the username, Tab, type the password, Enter."""
        account = AccountCreation(
            username="ada", email=self.member.email, displayname=self.member.name,
            status="accepted", email_verified=True, member=self.member,
        )
        account.set_password("correct horse battery")
        account.save()
        self.open(reverse("account:signin_form"))

        username = self.find("[name=username]")
        username.send_keys("ada")
        username.send_keys(Keys.TAB)
        password = self.browser.switch_to.active_element
        self.assertEqual(password.get_attribute("name"), "password")
        password.send_keys("correct horse battery")
        password.send_keys(Keys.ENTER)

        self.wait_until(
            lambda: reverse("account:signin_form") not in self.browser.current_url, "the sign-in page to be left"
        )
        menu = self.find("nav").text
        self.assertNotIn("Sign In", menu)
