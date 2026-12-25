"""REQ-046: Positive imagery and wording

The site's own images and wording are positive: about solutions and community, not conflict.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. Pins and site images use no negative imagery, such as skeletons or hazard signs.
2. The site's own text speaks of solutions, community and innovation.
3. [Open question for the client: "fostering a sense of community" is marked "ideas pending" in
   the SRS.]
"""
import support


class Req046PositiveImageryAndWording(support.RequirementTest):

    @support.manual("M-046-1")
    def test_ac1_no_negative_imagery(self):
        """AC 1: a person looks at the pins and the site's images."""

    @support.manual("M-046-2")
    def test_ac2_text_speaks_of_solutions_community_and_innovation(self):
        """AC 2: a person reads the site's own text."""

    @support.open_question('"fostering a sense of community" is marked "ideas pending" in the SRS')
    def test_ac3_fostering_a_sense_of_community(self):
        """AC 3: waits for the client."""
