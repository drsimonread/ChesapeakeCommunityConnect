"""REQ-050: Standalone program

"The program shall run standalone, not interacting with a network in any manner."

Acceptance criteria (from Documentation/Requirements/srs.md):

1. None.
"""
import unittest

import support


class Req050StandaloneProgram(support.RequirementTest):

    @unittest.skip("REQ-050 is withdrawn: a website cannot run without a network. See section 7 of the SRS.")
    def test_withdrawn(self):
        """A withdrawn requirement has no test. This file keeps its place in the list."""
