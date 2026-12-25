"""The help page: questions that open and close, and the contact form.

Covers REQ-039 (frequently asked questions) and REQ-042 (the contact
form). These replace manual check M-039-1.
"""
from django.urls import reverse
from selenium.webdriver.common.keys import Keys

from boiler.models import Message

import browser

# A folded answer keeps a border a pixel or so high; an open one is much
# taller than this.
FOLDED = 5


class BrowserHelpPage(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.open(reverse("boiler:help"))

    def test_req039_ac1_every_answer_starts_closed(self):
        """REQ-039, AC 1: before a question is chosen, its answer takes no room on the page."""
        answers = self.find_all(".faq-card .panel")

        self.assertGreaterEqual(len(answers), 3)
        for answer in answers:
            self.assertLess(self.height_of(answer), FOLDED)

    def test_req039_ac1_choosing_a_question_opens_and_closes_its_answer(self):
        """REQ-039, AC 1: each question opens its answer when chosen, and closes it when chosen again."""
        cards = self.find_all(".faq-card")

        for card in cards:
            question = card.find_element("css selector", "button.accordion")
            answer = card.find_element("css selector", ".panel")
            with self.subTest(question=question.text.splitlines()[0]):
                question.click()
                self.wait_until(lambda: self.height_of(answer) > FOLDED, "the answer to open")

                question.click()
                self.wait_until(lambda: self.height_of(answer) < FOLDED, "the answer to close")

    def test_req039_ac1_a_question_can_be_chosen_with_the_keyboard(self):
        """REQ-039, AC 1, with REQ-048, AC 2: Enter opens the answer of the question that has the focus."""
        question = self.find(".faq-card button.accordion")
        answer = self.find(".faq-card .panel")

        question.send_keys(Keys.ENTER)

        self.wait_until(lambda: self.height_of(answer) > FOLDED, "the answer to open")

    def test_req042_contact_form_opens_from_its_button_and_sends(self):
        """REQ-042, AC 1 to 4: Contact Us opens the form; filling it in and sending it gives a page of thanks."""
        form = self.find("#contact-modal")
        self.assertFalse(form.is_displayed())

        self.find("#show-contact-form-button").click()
        self.wait_until(form.is_displayed, "the contact form to appear")
        self.find("#contact-modal [name=sender]").send_keys("Katherine Johnson")
        self.find("#contact-modal [name=email]").send_keys("katherine@example.com")
        self.find("#contact-modal [name=subject]").send_keys("A question")
        self.find("#contact-modal [name=message]").send_keys("How do I add my organisation?")
        self.find("#contact-modal button[type=submit]").click()

        self.wait_until(lambda: Message.objects.count() == 1, "the message to be saved")
        self.wait_until(lambda: "thank" in self.find("body").text.lower(), "the page of thanks")
        self.assertEqual(Message.objects.get().message, "How do I add my organisation?")

    def test_req042_contact_form_closes_with_the_escape_key(self):
        """REQ-042, with REQ-048, AC 2: the Escape key closes the form."""
        form = self.find("#contact-modal")
        self.find("#show-contact-form-button").click()
        self.wait_until(form.is_displayed, "the contact form to appear")

        self.find("#contact-modal [name=sender]").send_keys(Keys.ESCAPE)

        self.wait_until(lambda: not form.is_displayed(), "the contact form to close")
