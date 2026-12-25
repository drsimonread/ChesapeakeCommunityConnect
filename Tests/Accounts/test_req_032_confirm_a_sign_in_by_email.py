"""REQ-032: Confirm a sign-in by email

A contributor confirms each sign-in through a link sent to their email address.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: recorded on Nov. 18, 2025 as a future hope ("Google
   Authentication: send an email to the user, click a link to verify"). Is it wanted for every
   sign-in, and is Google sign-in part of it?]
"""
import support


class Req032ConfirmASignInByEmail(support.RequirementTest):

    @support.open_question("is a confirming email wanted for every sign-in, and is Google sign-in part of it?")
    def test_ac1_confirm_a_sign_in_by_email(self):
        """AC 1: waits for the client."""
