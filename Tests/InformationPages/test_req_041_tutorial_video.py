"""REQ-041: Tutorial video

A visitor can watch a short tutorial on the help page.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The help page shows a screen recording of the basic steps of adding something to the map,
   with the client's narration.
2. It has captions.
3. [Open question for the client: the SRS asks for a GIF animation of filters and pin
   descriptions; on Nov. 18, 2025 the client asked for a narrated screencast of uploading. Are
   both wanted?]
"""
from django.urls import reverse

import support


class Req041TutorialVideo(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.response = self.client.get(reverse("boiler:help"))

    def test_ac1_help_page_has_a_video(self):
        """AC 1: the help page has a video."""
        self.assertPageMatches(self.response, r"(?i)<video|<iframe")

    @support.manual("M-041-1")
    def test_ac1_video_shows_adding_to_the_map_with_the_clients_narration(self):
        """AC 1: a person watches the video."""

    @support.not_yet_built
    def test_ac2_video_has_captions(self):
        """AC 2: the video has a captions track."""
        self.assertPageMatches(self.response, r'(?i)<track[^>]*kind="(captions|subtitles)"')

    @support.open_question("a GIF of filters and pins, a narrated screencast of uploading, or both?")
    def test_ac3_which_tutorial(self):
        """AC 3: waits for the client."""
