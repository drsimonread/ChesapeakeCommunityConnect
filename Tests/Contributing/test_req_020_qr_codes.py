"""REQ-020: Reach the site from a QR code

A person can reach the site, and the page for contributing, by scanning a QR code.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. A QR code for the home page and one for the contributor sign-up page are available to print.
2. Each opens the right page on a phone.
"""
import support


class Req020QrCodes(support.RequirementTest):

    @support.manual("M-020-1")
    def test_ac1_qr_codes_are_available_to_print(self):
        """AC 1: a person checks that both codes exist and print cleanly."""

    @support.manual("M-020-2")
    def test_ac2_each_code_opens_the_right_page_on_a_phone(self):
        """AC 2: a person scans each code with a phone."""
