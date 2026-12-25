"""REQ-047: Simple for a new user

A new user can filter the map, read a pin and submit a forum without instruction.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: "simplicity and ease of access" needs a checkable form.
   Suggested: a person new to the site can filter the map and open a forum within one minute,
   and a new contributor can submit a forum within five.]
"""
import support


class Req047SimpleForANewUser(support.RequirementTest):

    @support.open_question('"simplicity and ease of access" needs a form that can be checked, such as timed tasks')
    def test_ac1_simple_for_a_new_user(self):
        """AC 1: waits for the client."""
