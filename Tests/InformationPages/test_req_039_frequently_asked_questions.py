"""REQ-039: Frequently asked questions

A visitor can read answers to frequently asked questions on the help page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The help page lists the questions; choosing one opens its answer.
2. The questions and answers are agreed with the client.
"""
import re

from django.urls import reverse

import support


class Req039FrequentlyAskedQuestions(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.response = self.client.get(reverse("boiler:help"))

    def test_ac1_help_page_lists_questions(self):
        """AC 1: the help page has a list of questions (at least three)."""
        questions = re.findall(r">\s*([A-Z][^<>]{8,}\?)\s*<", support.page_text(self.response))

        self.assertGreaterEqual(len(questions), 3, "found only: %s" % questions)

    @support.manual("M-039-1")
    def test_ac1_choosing_a_question_opens_its_answer(self):
        """AC 1: a person checks that each answer opens and closes."""

    @support.manual("M-039-2")
    def test_ac2_questions_and_answers_are_agreed_with_the_client(self):
        """AC 2: a person checks the list against what the client agreed."""
