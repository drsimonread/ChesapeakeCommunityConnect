"""REQ-013: Attach pictures, audio or video

A contributor can attach audio or visual files to a forum.

Acceptance criteria (from Documentation/Requirements/srs.md):

1. The form accepts image, audio and video files.
2. A file of another kind is refused with a message.
3. Attached media are shown or played on the forum's full page.
4. [Open question for the client: how many files, and how large? On Nov. 18, 2025 the idea was
   one photo or video for each upload, with size limits to be discussed.]
5. Each picture needs a description in words from the contributor, which the site gives as the
   picture's text alternative.
"""
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse

from mapViewer.models import MapPost

import support

# The smallest file that is a real PNG picture: one transparent pixel.
ONE_PIXEL_PNG = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
    b"\x00\x00\x00\rIDATx\x9cc\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xa7\x9b\x81\x81\x00\x00\x00\x00IEND\xaeB`\x82"
)


class Req013AttachMedia(support.RequirementTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace")
        support.sign_in(self.client, self.member)
        self.url = reverse("account:create_forum")

    def test_ac1_form_has_a_place_to_attach_a_file(self):
        """AC 1: the form lets the contributor choose a file."""
        response = self.client.get(self.url)

        self.assertPageHas(response, 'type="file"')

    def test_ac1_forum_with_a_picture_is_accepted(self):
        """AC 1: a forum submitted with a picture is saved."""
        picture = SimpleUploadedFile("reef.png", ONE_PIXEL_PNG, content_type="image/png")

        self.client.post(self.url, support.forum_form(file1=picture))

        self.assertEqual(MapPost.objects.count(), 1)

    @support.not_yet_built
    def test_ac2_file_of_another_kind_is_refused(self):
        """AC 2: a program file is refused, and no forum is saved."""
        program = SimpleUploadedFile("setup.exe", b"MZ not a picture", content_type="application/octet-stream")

        self.client.post(self.url, support.forum_form(file1=program))

        self.assertEqual(MapPost.objects.count(), 0)

    @support.not_yet_built
    def test_ac3_attached_picture_is_shown_on_the_forums_page(self):
        """AC 3: the forum's full page shows the picture that was attached."""
        picture = SimpleUploadedFile("reef.png", ONE_PIXEL_PNG, content_type="image/png")
        self.client.post(self.url, support.forum_form(file1=picture))
        forum = MapPost.objects.get()
        forum.visibility = support.APPROVED
        forum.save()

        response = self.client.get(forum.get_absolute_url)

        self.assertPageMatches(response, r"<img[^>]*reef")

    @support.open_question("how many files, and how large?")
    def test_ac4_number_and_size_of_files(self):
        """AC 4: waits for the client."""
