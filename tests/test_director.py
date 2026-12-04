"""AC-3: the director figure, its labelled placeholder photo and Facebook link."""

import unittest
from pathlib import Path
import re

from tests.sitehtml import load

INDEX = "site/index.html"
FACEBOOK = "https://www.facebook.com/chandan.moser.2025"
PLACEHOLDER = "assets/img/director-placeholder.svg"


class DirectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)
        cls.section = cls.root.by_id("director")

    def test_section_exists(self):
        self.assertIsNotNone(self.section)

    def test_heading_precedes_image_and_responsive_layout_is_compact(self):
        content = self.section.find("div", class_="wrap")
        children = content.element_children()
        self.assertEqual(children[0].attrs.get("class"), "director__text")
        self.assertEqual(children[1].tag, "figure")

        css = Path("site/css/styles.css").read_text(encoding="utf-8")
        mobile_figure = re.search(
            r"\.director__figure\s*\{([^}]*)\}", css
        )
        self.assertIsNotNone(mobile_figure)
        self.assertRegex(mobile_figure.group(1), r"max-width:\s*320px")

        tablet = re.search(r"@media\s*\(min-width:\s*600px\)\s*\{(.*?)(?=@media|\Z)", css, re.S)
        self.assertIsNotNone(tablet)
        self.assertRegex(tablet.group(1), r"\.director\s*\{[^}]*grid-template-columns:\s*5fr\s+7fr")
        base = css.split("@media (min-width: 600px)", 1)[0]
        self.assertRegex(base, r"\.site-header__inner\s*\{[^}]*flex-direction:\s*column")

        desktop = re.search(r"@media\s*\(min-width:\s*960px\)\s*\{(.*)\}\s*$", css, re.S)
        self.assertIsNotNone(desktop)
        self.assertRegex(desktop.group(1), r"\.director\s*\{[^}]*grid-template-columns:\s*5fr\s+7fr")
        self.assertRegex(desktop.group(1), r"\.director\s*\{[^}]*align-items:\s*start")

    def test_section_has_one_figure_with_the_placeholder_image(self):
        figures = self.section.find_all("figure")
        self.assertEqual(len(figures), 1)
        figure = figures[0]
        images = figure.find_all("img")
        self.assertEqual(len(images), 1)

        image = images[0]
        self.assertEqual(image.attrs.get("src"), PLACEHOLDER)
        self.assertEqual(image.attrs.get("data-placeholder"), "true")
        for attribute in ("width", "height"):
            value = image.attrs.get(attribute, "")
            self.assertRegex(value, r"^\d+$", f"{attribute} must be an integer")
        self.assertEqual(
            (int(image.attrs["width"]), int(image.attrs["height"])),
            (400, 500),
        )

    def test_alt_names_chandan_moser_and_the_placeholder(self):
        image = self.section.find("img")
        self.assertIsNotNone(image)
        alt = image.attrs.get("alt", "").lower()
        self.assertIn("chandan moser", alt)
        self.assertIn("placeholder", alt)

    def test_caption_marks_the_missing_photo(self):
        figure = self.section.find("figure")
        caption = figure.find("figcaption")
        self.assertIsNotNone(caption)
        self.assertIn("Photo to be added", caption.text())

    def test_section_text_names_the_director(self):
        text = self.section.text()
        self.assertIn("Chandan Moser", text)
        self.assertIn("Director", text)

    def test_section_links_to_facebook(self):
        hrefs = [link.attrs.get("href") for link in self.section.find_all("a")]
        self.assertIn(FACEBOOK, hrefs)

    def test_placeholder_file_exists_and_is_not_lazy_loaded(self):
        image = self.section.find("img")
        self.assertTrue((Path("site") / image.attrs["src"]).is_file())
        self.assertNotEqual(image.attrs.get("loading"), "lazy")


if __name__ == "__main__":
    unittest.main()
