"""Helpers for the tests that drive a real browser (Tests/Browser).

The tests in the other directories ask the site for a page and read the
HTML that comes back. They never run the page's JavaScript or apply its
styles, so they cannot tell whether a button works when it is pressed,
whether a page fits a phone, or whether a script fails. The tests in
Tests/Browser can: they start the site on a spare port, open a real
browser (with no window) and click, type and look, as a visitor would.

The browser is driven by "Selenium". These tests need Selenium and
Google Chrome to be installed; where either is missing they are reported
as skipped. Tests/readme.md says how to install and run them.

Import it with ``import browser`` and base a test on ``browser.BrowserTest``.
"""
import os
import shlex
import unittest

from django.conf import settings
from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.core.cache import cache
from django.test import tag

try:
    from selenium import webdriver
    from selenium.common.exceptions import (
        StaleElementReferenceException, TimeoutException, WebDriverException,
    )
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    SELENIUM_INSTALLED = True
except ImportError:
    SELENIUM_INSTALLED = False

import support

# How long, in seconds, to wait for something to appear before giving up.
PATIENCE = 10

# A phone held upright: the width REQ-048 names, and a common height.
PHONE_WIDTH = 360
PHONE_HEIGHT = 740


def _start_browser():
    """Start the browser named by the BROWSER setting (chrome, firefox or
    edge; chrome unless you say otherwise), with no window."""
    name = os.environ.get("BROWSER", "chrome").lower()
    # Extra options for the browser, written as on a command line.
    extra = shlex.split(os.environ.get("BROWSER_OPTIONS", ""))
    if name == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("-headless")
        for option in extra:
            options.add_argument(option)
        return webdriver.Firefox(options=options)
    if name == "edge":
        options = webdriver.EdgeOptions()
    else:
        options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    # The next two are needed on a server with no screen, such as a team VM.
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    for option in extra:
        options.add_argument(option)
    # Keep what pages write to the browser's console, so tests can read it.
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    if name == "edge":
        return webdriver.Edge(options=options)
    return webdriver.Chrome(options=options)


@tag("browser")
class BrowserTest(StaticLiveServerTestCase):
    """Base class for every browser test.

    Before the tests of a class run, Django starts the site on a spare
    port with an empty database, and we start one browser for the class.
    ``self.browser`` is that browser; ``self.open("/help/")`` loads a page.
    """

    @classmethod
    def setUpClass(cls):
        if not SELENIUM_INSTALLED:
            raise unittest.SkipTest("Selenium is not installed: see Tests/readme.md")
        super().setUpClass()
        try:
            cls.browser = _start_browser()
        except WebDriverException as problem:
            super().tearDownClass()
            raise unittest.SkipTest("The browser did not start (%s): see Tests/readme.md" % problem.msg)

    @classmethod
    def tearDownClass(cls):
        cls.browser.quit()
        super().tearDownClass()

    def setUp(self):
        super().setUp()
        cache.clear()
        # Each test starts signed out, at desktop size.
        self.browser.delete_all_cookies()
        self.use_desktop_screen()

    # -- getting about --

    def open(self, address):
        """Load a page of the site, given its address without the host,
        for example "/help/" or reverse("boiler:help")."""
        self.browser.get(self.live_server_url + str(address))

    def find(self, css):
        """The first element that matches a CSS selector. Fails if there is none."""
        return self.browser.find_element(By.CSS_SELECTOR, css)

    def find_all(self, css):
        """Every element that matches a CSS selector (perhaps none)."""
        return self.browser.find_elements(By.CSS_SELECTOR, css)

    def wait_until(self, condition, what):
        """Wait until condition() is true, and fail with a message if it
        does not become true in time. ``what`` finishes the sentence
        "Gave up waiting for ..."."""
        # While a script is redrawing part of a page, an element a test was
        # looking at can vanish for a moment; that is a reason to look
        # again, not to fail.
        patient = WebDriverWait(self.browser, PATIENCE, ignored_exceptions=[StaleElementReferenceException])
        try:
            patient.until(lambda browser: condition())
        except TimeoutException:
            self.fail("Gave up waiting for " + what)

    def script(self, javascript, *arguments):
        """Run a line of JavaScript in the page and return its result."""
        return self.browser.execute_script(javascript, *arguments)

    def height_of(self, element):
        """The height of an element on the screen, in pixels (0 when it is
        folded away)."""
        return self.script("return arguments[0].getBoundingClientRect().height;", element)

    def page_address(self):
        """The address of the page the browser is on, without the host."""
        return self.browser.current_url.replace(self.live_server_url, "", 1)

    # -- signing in --

    def sign_in(self, member):
        """Sign the browser in as a member without using the sign-in page.

        We sign Django's test client in (support.sign_in), then hand its
        session cookie to the browser. A test that is about signing in
        uses the sign-in page instead.
        """
        support.sign_in(self.client, member)
        # A browser accepts a cookie only for the site it is showing.
        self.open("/a-page-that-does-not-exist/")
        self.browser.add_cookie({
            "name": settings.SESSION_COOKIE_NAME,
            "value": self.client.cookies[settings.SESSION_COOKIE_NAME].value,
            "path": "/",
        })
        # That page does not exist, which the browser notes as an error;
        # reading the console empties it, so the note is not blamed on a test.
        if self.browser.name != "firefox":
            self.browser.get_log("browser")

    # -- screens --

    def use_desktop_screen(self):
        """Give the browser an ordinary computer screen."""
        if self.browser.name == "firefox":
            self.browser.set_window_size(1280, 900)
            return
        self.browser.execute_cdp_cmd("Emulation.clearDeviceMetricsOverride", {})
        self.browser.set_window_size(1280, 900)

    def use_phone_screen(self):
        """Make the browser behave like a phone 360 pixels wide. Load the
        page after calling this, not before."""
        if self.browser.name == "firefox":
            self.skipTest("Phone screens are emulated only in Chrome and Edge")
        self.browser.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
            "width": PHONE_WIDTH, "height": PHONE_HEIGHT, "deviceScaleFactor": 2, "mobile": True,
        })

    def sideways_overflow(self):
        """How many pixels wider the page is than the screen (0 when it fits)."""
        # screen.width is the width of the (pretend) phone. A page with no
        # "viewport" line is laid out about 980 pixels wide and shrunk to
        # fit, so its scrollWidth is far larger than the screen.
        return self.script(
            "return Math.max(0, document.documentElement.scrollWidth - window.screen.width);"
        )

    # -- faults --

    def script_errors(self):
        """The errors the page's own scripts have written to the browser's
        console since the last call. Failures to load something from
        another site (Google, for instance) are left out: they depend on
        the network, not on our code."""
        if self.browser.name == "firefox":
            self.skipTest("The console can be read only in Chrome and Edge")
        errors = []
        for entry in self.browser.get_log("browser"):
            ours = self.live_server_url in entry["message"]
            if entry["level"] == "SEVERE" and ours and "favicon" not in entry["message"]:
                errors.append(entry["message"])
        return errors

