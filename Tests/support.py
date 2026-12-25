"""Helpers shared by every requirement test.

Each test file under Tests/ checks one requirement from
Documentation/Requirements/srs.md. The helpers here do the dull parts
(making members, signing them in, making forums), so that a test reads as
the acceptance criterion it checks.

Import it with ``import support`` and call, for example,
``support.make_member("Ada")``.
"""
import functools
import os
import re
import unittest

from django.core.cache import cache
from django.test import TestCase
from django.utils.html import escape

from account.models import Member
from mapViewer.models import MapPost, MapTag

# Member rankings, as account.models.Member stores them.
BANNED = -1
MEMBER = 1
TRUSTED_MEMBER = 2
MODERATOR = 98
ADMINISTRATOR = 99

# Forum visibility, as mapViewer.models.MapPost stores it.
DENIED = -1
PENDING = 0
APPROVED = 1

# A place inside the Chesapeake region (Annapolis), used when a test does not
# care where a forum is.
ANNAPOLIS = {"lat": 38.9784, "lng": -76.4922}


class RequirementTest(TestCase):
    """Base class for every requirement test.

    Django gives each test an empty database. The site also counts form
    submissions in its cache (to slow down spam), and that count would carry
    over from one test to the next, so we empty the cache before each test.
    """

    def setUp(self):
        super().setUp()
        cache.clear()

    # Django's own assertContains prints the whole page when it fails. These
    # three say what was looked for, in one line. A page writes some
    # characters in a coded form (an apostrophe becomes &#x27;), so the first
    # two look for the text both as you wrote it and in that form.

    def assertPageHas(self, response, text):
        """Fail unless the page contains this text."""
        page = page_text(response)
        if text not in page and escape(text) not in page:
            self.fail("The page at %s does not contain %r" % (response.request["PATH_INFO"], text))

    def assertPageLacks(self, response, text):
        """Fail if the page contains this text."""
        page = page_text(response)
        if text in page or escape(text) in page:
            self.fail("The page at %s contains %r, and should not" % (response.request["PATH_INFO"], text))

    def assertPageMatches(self, response, pattern):
        """Fail unless the page matches this regular expression."""
        if not re.search(pattern, page_text(response)):
            self.fail("Nothing on the page at %s matches %r" % (response.request["PATH_INFO"], pattern))


def make_member(name, rank=MEMBER, email=None, about=""):
    """Make a member and return it. The email address is built from the name
    unless you give one."""
    if email is None:
        email = name.lower().replace(" ", ".") + "@example.com"
    return Member.objects.create(name=name, email=email, ranking=rank, about=about)


def sign_in(client, member):
    """Sign the test client in as this member, the way the site's own
    sign-in does: by putting the member in the session."""
    session = client.session
    session["user"] = member.pk
    session["rank"] = member.ranking
    session["name"] = member.name
    session.save()


def make_tag(name):
    """Make a tag (the site calls it a MapTag) and return it."""
    return MapTag.objects.create(name=name)


def make_forum(title, author=None, visibility=APPROVED, place=None, tags=(), **fields):
    """Make a forum (the site calls it a MapPost) and return it.

    ``place`` is a dictionary with "lat" and "lng"; it defaults to Annapolis.
    Any other MapPost field can be given by name, for example
    ``project_type="organization"``.
    """
    if place is None:
        place = ANNAPOLIS
    fields.setdefault("content", "Full text of " + title)
    fields.setdefault("description", "About " + title)
    forum = MapPost.objects.create(
        title=title, author=author, visibility=visibility, geoCode=dict(place), **fields
    )
    forum.tags.set(tags)
    return forum


def forum_form(**changes):
    """The fields a contributor fills in to create a forum, with sensible
    values. Pass a field by name to change it, or pass None to leave it out."""
    data = {
        "title": "Oyster reef restoration",
        "firstName": "Ada",
        "lastName": "Lovelace",
        "location": "1 Dock Street, Annapolis, MD",
        "google_maps_consent": "on",
        "content": "Volunteers rebuild oyster reefs every Saturday.",
        "associated": "yes",
        "private_public": "public",
        "geoResult": '{"lat": 38.9784, "lng": -76.4922}',
    }
    data.update(changes)
    return {name: value for name, value in data.items() if value is not None}


def nothing_to_test_yet(test_case, what):
    """Fail a test for a feature that has no page or form at all yet.

    A test needs something to call. Where the site has nothing for a
    criterion, the test says so and fails, and carries the "not yet built"
    mark. Whoever builds the feature replaces this call with a real test
    before writing the code.
    """
    test_case.fail("Nothing to test yet: " + what)


def page_text(response):
    """The page a response holds, as text."""
    return response.content.decode()


# ---------------------------------------------------------------------------
# Marks for tests that cannot simply pass or fail yet
# ---------------------------------------------------------------------------

def not_yet_built(test):
    """Mark a test for an acceptance criterion the site does not meet yet.

    The test still runs. While it fails it is reported as an "expected
    failure" and the run stays green. On the day somebody builds the
    feature, the test passes, the run reports an "unexpected success" and
    fails: that is the signal to delete this mark.

    To see why a marked test fails, run with SHOW_NOT_YET_BUILT=1, which
    switches the mark off.
    """
    if os.environ.get("SHOW_NOT_YET_BUILT"):
        return test
    return unittest.expectedFailure(test)


def manual(check):
    """Mark an acceptance criterion that a person has to check by hand.

    ``check`` is the number of the check in Tests/manual-checks.md, for
    example "M-001-2". The test is reported as skipped, with that number.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Manual check %s: see Tests/manual-checks.md" % check)
        return skipped
    return mark


def in_browser(test_file):
    """Mark an acceptance criterion that is checked in a real browser.

    ``test_file`` is the name of the file in Tests/Browser that checks it,
    for example "test_browser_layout". The test here is reported as
    skipped, with that name, so that the requirement's own file still
    lists every criterion. Tests/readme.md says how to run the browser
    tests.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Checked in a browser: see Tests/Browser/%s.py" % test_file)
        return skipped
    return mark


def open_question(question):
    """Mark an acceptance criterion that waits for the client's answer.

    Nobody can write a test for a question, so the test is reported as
    skipped until the specification says what is wanted.
    """
    def mark(test):
        @functools.wraps(test)
        def skipped(self, *args, **kwargs):
            self.skipTest("Open question for the client: " + question)
        return skipped
    return mark
