"""REQ-042: Contact form

A visitor can send a message to the administrators through a contact form.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The form has fields for a name, an email address and a message, and a "Send" button.
2. A sent message appears in a list for administrators.
3. The visitor is told that the message was sent.
4. The form is reached from a button on the help page.
"""
from django.urls import reverse

from boiler.models import Message

import support


def contact_form(**changes):
    """The contact form, filled in. Pass a field by name to change it."""
    data = {
        "sender": "Katherine Johnson",
        "email": "katherine@example.com",
        "subject": "A question",
        "message": "How do I add my organisation?",
    }
    data.update(changes)
    return data


class Req042ContactForm(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.url = reverse("boiler:help")

    def test_ac1_form_has_name_email_address_and_message(self):
        """AC 1: the form has fields for a name, an email address and a message."""
        response = self.client.get(self.url)

        for field in ("sender", "email", "message"):
            with self.subTest(field=field):
                self.assertPageHas(response, 'name="%s"' % field)

    def test_ac1_form_has_a_send_button(self):
        """AC 1: the form has a "Send" button."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"(?i)<(button|input)[^>]*>?\s*send|value=\"send")

    def test_ac2_sent_message_appears_in_the_administrators_list(self):
        """AC 2: an administrator can read a message a visitor sent."""
        self.client.post(self.url, contact_form())
        support.sign_in(self.client, support.make_member("Ann Admin", rank=support.ADMINISTRATOR))

        response = self.client.get(reverse("Janitor:messageList"))

        self.assertPageHas(response, "Katherine Johnson")
        self.assertPageHas(response, "How do I add my organisation?")

    def test_ac2_messages_are_closed_to_ordinary_members(self):
        """AC 2: messages hold names and email addresses, so ordinary members cannot read them."""
        self.client.post(self.url, contact_form())
        support.sign_in(self.client, support.make_member("Grace Hopper"))

        response = self.client.get(reverse("Janitor:messageList"))

        self.assertNotEqual(response.status_code, 200)

    def test_ac2_message_without_an_email_address_is_not_sent(self):
        """AC 2: a message with no email address to answer is not saved."""
        self.client.post(self.url, contact_form(email=""))

        self.assertEqual(Message.objects.count(), 0)

    def test_ac3_visitor_is_told_the_message_was_sent(self):
        """AC 3: after sending, the visitor gets a page of thanks."""
        response = self.client.post(self.url, contact_form())

        self.assertTemplateUsed(response, "boiler/thxcontact.html")
        self.assertEqual(Message.objects.count(), 1)

    def test_ac4_form_is_reached_from_a_button_on_the_help_page(self):
        """AC 4: the help page has a "Contact Us" button."""
        response = self.client.get(self.url)

        self.assertPageMatches(response, r"(?is)<button[^>]*>\s*Contact Us")
