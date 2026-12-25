"""REQ-009: Map starts empty until the visitor chooses

The map opens with no pins, and the visitor chooses what to see.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. [Open question for the client: this was agreed on Oct. 16, 2023, but the site opens with
   every pin shown and later meetings do not mention it. Is it still wanted?]
"""
import support


class Req009MapStartsEmpty(support.RequirementTest):

    @support.open_question("agreed on Oct. 16, 2023, but the site opens with every pin shown; is it still wanted?")
    def test_ac1_map_starts_empty_until_the_visitor_chooses(self):
        """AC 1: waits for the client."""
