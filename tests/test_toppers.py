"""AC-4: the toppers list follows the director and holds four honest placeholders."""

import re
import unittest
from pathlib import Path

from tests.sitehtml import css_text, has_class, load

INDEX = "site/index.html"
PLACEHOLDER = "assets/img/topper-placeholder.svg"
TOPPER_COUNT = 4


class ToppersTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)
        cls.main = cls.root.by_id("main")
        cls.section = cls.root.by_id("toppers")

    def test_section_exists(self):
        self.assertIsNotNone(self.section)

    def test_toppers_is_the_next_sibling_of_director(self):
        siblings = self.main.element_children()
        director = self.root.by_id("director")
        self.assertIn(director, siblings)
        self.assertIn(self.section, siblings)
        self.assertEqual(siblings[siblings.index(director) + 1], self.section)

    def test_heading_names_toppers(self):
        heading = self.section.find("h2")
        self.assertIsNotNone(heading)
        self.assertIn("Toppers", heading.text())

    def test_exactly_one_topper_list_with_four_topper_items(self):
        lists = self.section.find_all("ul", class_="toppers")
        self.assertEqual(len(lists), 1)
        items = lists[0].find_all("li")
        self.assertEqual(len(items), TOPPER_COUNT)
        for item in items:
            self.assertTrue(has_class(item, "topper"))

    def test_each_card_has_a_labelled_placeholder_image(self):
        topper_list = self.section.find("ul", class_="toppers")
        items = topper_list.find_all("li")
        self.assertEqual(len(items), TOPPER_COUNT)
        for number, item in enumerate(items, start=1):
            with self.subTest(card=number):
                images = item.find_all("img")
                self.assertEqual(len(images), 1)
                image = images[0]
                self.assertEqual(image.attrs.get("src"), PLACEHOLDER)
                self.assertEqual(image.attrs.get("data-placeholder"), "true")
                for attribute in ("width", "height"):
                    value = image.attrs.get(attribute, "")
                    self.assertRegex(
                        value, r"^\d+$", f"{attribute} must be an integer"
                    )
                self.assertEqual(
                    (int(image.attrs["width"]), int(image.attrs["height"])),
                    (400, 400),
                )
                self.assertIn("placeholder", image.attrs.get("alt", "").lower())
                self.assertTrue((Path("site") / PLACEHOLDER).is_file())

    def test_topper_images_are_lazy_loaded(self):
        topper_list = self.section.find("ul", class_="toppers")
        for number, item in enumerate(topper_list.find_all("li"), start=1):
            with self.subTest(card=number):
                image = item.find("img")
                self.assertIsNotNone(image)
                self.assertEqual(image.attrs.get("loading"), "lazy")

    def test_placeholder_art_shows_before_the_lazy_image_loads(self):
        # A lazy image far below a phone viewport is not fetched yet, which
        # left four blank tiles. CSS backgrounds do not wait for scrolling.
        rule = re.search(
            r'\.topper img\[data-placeholder="true"\]\s*\{([^}]*)\}', css_text()
        )
        self.assertIsNotNone(rule, "no placeholder background rule for toppers")
        url = re.search(r'background-image\s*:\s*url\("([^"]+)"\)', rule.group(1))
        self.assertIsNotNone(url, "the rule sets no background image")
        target = (Path("site/css") / url.group(1)).resolve()
        self.assertEqual(target, (Path("site") / PLACEHOLDER).resolve())
        self.assertTrue(target.is_file())
        self.assertRegex(rule.group(1), r"background-size\s*:\s*cover")

    def test_each_card_states_the_missing_name_and_result(self):
        topper_list = self.section.find("ul", class_="toppers")
        for number, item in enumerate(topper_list.find_all("li"), start=1):
            with self.subTest(card=number):
                text = item.text()
                self.assertIn("Name to be added", text)
                self.assertIn("Class and result to be added", text)

    def test_consent_note_names_parent_or_guardian_permission(self):
        paragraphs = [paragraph.text() for paragraph in self.section.find_all("p")]
        self.assertTrue(
            any(
                "permission" in text and "parent or guardian" in text
                for text in paragraphs
            ),
            "no consent note naming a parent or guardian was found",
        )


if __name__ == "__main__":
    unittest.main()
