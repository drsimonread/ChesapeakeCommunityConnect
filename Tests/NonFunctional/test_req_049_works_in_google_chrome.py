"""REQ-049: Works in Google Chrome

The site works in the current version of Google Chrome.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Every page works in the current version of Chrome on a computer and on a phone.
2. [Open question for the client: should Safari, Firefox and Edge be supported? iPhones use
   Safari by default.]
"""
import support


class Req049WorksInGoogleChrome(support.RequirementTest):

    @support.manual("M-049-1")
    def test_ac1_every_page_works_in_chrome(self):
        """AC 1: a person tries every page in Chrome, on a computer and on a phone."""

    @support.open_question("should Safari, Firefox and Edge be supported?")
    def test_ac2_other_browsers(self):
        """AC 2: waits for the client."""
