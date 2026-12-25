"""Layout: what a page looks like once the browser has applied its styles.

Covers REQ-034 (letters of the alphabet), REQ-043 (the menu), REQ-044 (the
College's logo) and REQ-048 (phones). These replace manual checks M-034-3,
M-043-2, M-044-2 and M-048-1.
"""
from django.urls import reverse
from selenium.webdriver.common.action_chains import ActionChains

import browser
import support


class BrowserLayout(browser.BrowserTest):

    def setUp(self):
        super().setUp()
        self.member = support.make_member("Ada Lovelace", about="We teach coding at the library.")
        forum = support.make_forum("Reef restoration", author=self.member, tags=[support.make_tag("Oysters")])
        # The pages a visitor can reach without signing in.
        self.public_pages = [
            reverse("mapViewer:default"),
            forum.get_absolute_url,
            reverse("boiler:about"),
            reverse("boiler:help"),
            reverse("account:account_list"),
            self.member.get_absolute_url,
            reverse("account:signin"),
            reverse("account:signin_form"),
            reverse("account:signup"),
        ]

    # No page has a "viewport" line in its head, so a phone lays each page
    # out about 980 pixels wide and shrinks it.
    @support.not_yet_built
    def test_req048_ac1_every_page_fits_a_phone_360_pixels_wide(self):
        """REQ-048, AC 1: on a screen 360 pixels wide, no page is wider than the screen."""
        self.use_phone_screen()

        for page in self.public_pages:
            with self.subTest(page=page):
                self.open(page)
                self.assertEqual(self.sideways_overflow(), 0, "pixels wider than the screen")

    def test_req043_ac2_menu_is_in_the_same_place_on_every_page(self):
        """REQ-043, AC 2: the menu has the same position, height and entries on every page."""
        menus = {}
        for page in self.public_pages:
            self.open(page)
            menus[page] = self.script(
                "var menu = document.querySelector('nav');"
                "var box = menu.getBoundingClientRect();"
                "var entries = Array.from(menu.querySelectorAll('a')).map(function (link) {"
                "    return link.textContent.trim(); });"
                "return [box.left, box.top, box.height, entries.join(', ')];"
            )

        home = menus[reverse("mapViewer:default")]
        for page, menu in menus.items():
            with self.subTest(page=page):
                self.assertEqual(menu, home)

    # The logo is in the middle of the footer.
    @support.not_yet_built
    def test_req044_ac2_colleges_logo_is_at_the_bottom_right(self):
        """REQ-044, AC 2: the College's logo sits in the right-hand half of the footer."""
        for page in self.public_pages:
            with self.subTest(page=page):
                self.open(page)
                middle_of_logo, width_of_page = self.script(
                    "var box = document.querySelector('footer img').getBoundingClientRect();"
                    "return [(box.left + box.right) / 2, window.innerWidth];"
                )
                self.assertGreater(middle_of_logo, width_of_page * 0.75)

    def test_req034_ac3_letters_are_not_styled_as_links(self):
        """REQ-034, AC 3: the letters are not underlined and not the blue of a link."""
        self.sign_in(self.member)
        self.open(reverse("account:account_list"))

        letter = self.find('a[href*="letter=B"]')

        colour, underline = self.script(
            "var style = getComputedStyle(arguments[0]); return [style.color, style.textDecorationLine];",
            letter,
        )

        self.assertEqual(underline, "none")
        # rgb(0, 0, 238) is the blue a browser gives a link nobody has styled.
        self.assertNotEqual(colour, "rgb(0, 0, 238)")

    def test_req034_ac3_letter_changes_under_the_pointer(self):
        """REQ-034, AC 3: a letter looks different while the pointer is over it."""
        self.sign_in(self.member)
        self.open(reverse("account:account_list"))
        letter = self.find('a[href*="letter=B"]')
        look = "var style = getComputedStyle(arguments[0]); return style.color + ' on ' + style.backgroundColor;"
        before = self.script(look, letter)

        ActionChains(self.browser).move_to_element(letter).perform()

        self.wait_until(lambda: self.script(look, letter) != before, "the letter to change under the pointer")
