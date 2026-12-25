"""REQ-045: Export forum data

An administrator can export the forums' details as a file.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The export has one row for each forum, with its title, latitude and longitude, identifier,
   tags (separated by commas in one column), date posted, author's name and author's email
   address.
2. The export can be limited to forums with a chosen tag.
"""
import support


class Req045ExportForumData(support.RequirementTest):
    """The site's code has an export function that answers "Not implemented
    yet", and no page leads to it."""

    @support.not_yet_built
    def test_ac1_export_has_one_row_for_each_forum(self):
        """AC 1: one row per forum, with title, latitude, longitude, identifier, tags, date, author and email."""
        support.nothing_to_test_yet(self, "the site has no export")

    @support.not_yet_built
    def test_ac2_export_can_be_limited_to_one_tag(self):
        """AC 2: the export can be limited to forums with a chosen tag."""
        support.nothing_to_test_yet(self, "the site has no export")
