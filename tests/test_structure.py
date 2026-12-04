"""AC-1: document shell, navigation, section order and headings."""

import re
import unittest
from pathlib import Path

from tests.sitehtml import has_class, load

INDEX = "site/index.html"
TITLE = "Annex Coaching Online & Annex School, Maher | Bartara, Gaya"
H1 = "Annex Coaching Online & Annex School, Maher"
YOUTUBE_1 = "https://youtube.com/@annexcoachingonline-hx6xm"
YOUTUBE_2 = "https://youtube.com/@eduannex"
SECTION_IDS = ["home", "about", "school", "director", "toppers", "channels"]
NAV_LINKS = [
    ("#about", "About"),
    ("#school", "School"),
    ("#director", "Director"),
    ("#toppers", "Toppers"),
    ("#channels", "Channels"),
]


class StructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = Path(INDEX).read_text(encoding="utf-8")
        cls.root = load(INDEX)

    def test_doctype_and_language(self):
        self.assertRegex(self.raw.lstrip(), r"(?i)^<!doctype html>")
        html = self.root.find("html")
        self.assertIsNotNone(html)
        self.assertEqual(html.attrs.get("lang"), "en")

    def test_required_meta_tags(self):
        metas = self.root.find_all("meta")
        charsets = [
            meta.attrs.get("charset", "").lower()
            for meta in metas
            if "charset" in meta.attrs
        ]
        self.assertIn("utf-8", charsets)

        viewport = [
            meta
            for meta in metas
            if meta.attrs.get("name", "").lower() == "viewport"
        ]
        self.assertEqual(len(viewport), 1)
        content = viewport[0].attrs.get("content", "")
        self.assertIn("width=device-width", content)
        self.assertIn("initial-scale=1", content)

        description = [
            meta
            for meta in metas
            if meta.attrs.get("name", "").lower() == "description"
        ]
        self.assertEqual(len(description), 1)
        self.assertTrue(description[0].attrs.get("content", "").strip())

    def test_exact_title(self):
        title = self.root.find("title")
        self.assertIsNotNone(title)
        self.assertEqual(title.text(), TITLE)

    def test_exactly_one_local_stylesheet(self):
        sheets = self.root.find_all("link", rel="stylesheet")
        self.assertEqual(len(sheets), 1)
        self.assertEqual(sheets[0].attrs.get("href"), "css/styles.css")

    def test_skip_link_is_first_in_body(self):
        body = self.root.find("body")
        self.assertIsNotNone(body)
        first = body.element_children()[0]
        self.assertEqual(first.tag, "a")
        self.assertTrue(has_class(first, "skip-link"))
        self.assertEqual(first.attrs.get("href"), "#main")
        self.assertEqual(first.text(), "Skip to content")

    def test_nav_label_and_links(self):
        nav = self.root.find("nav", **{"aria-label": "Sections"})
        self.assertIsNotNone(nav)
        links = nav.find_all("a")
        self.assertEqual(
            [(link.attrs.get("href"), link.text()) for link in links],
            NAV_LINKS,
        )

    def test_main_section_ids_and_order(self):
        main = self.root.by_id("main")
        self.assertIsNotNone(main)
        self.assertEqual(main.tag, "main")
        direct_sections = [
            child for child in main.element_children() if child.tag == "section"
        ]
        self.assertEqual(
            [section.attrs.get("id") for section in direct_sections],
            SECTION_IDS,
        )

    def test_single_h1_inside_home(self):
        h1s = self.root.find_all("h1")
        self.assertEqual(len(h1s), 1)
        home = self.root.by_id("home")
        self.assertIsNotNone(home)
        self.assertEqual(home.find("h1"), h1s[0])
        self.assertEqual(h1s[0].text(), H1)

    def test_every_non_home_section_has_an_h2(self):
        for section_id in SECTION_IDS[1:]:
            with self.subTest(section=section_id):
                section = self.root.by_id(section_id)
                self.assertIsNotNone(section)
                heading = section.find("h2")
                self.assertIsNotNone(heading)
                self.assertTrue(heading.text())

    def test_required_section_text(self):
        about = self.root.by_id("about")
        self.assertIn("Annex Coaching Online", about.text())

        school = self.root.by_id("school")
        self.assertIn("Annex School, Maher", school.text())
        self.assertIn("Bartara", school.text())
        self.assertIn("Gaya", school.text())

        toppers = self.root.by_id("toppers")
        self.assertIn("Toppers", toppers.find("h2").text())

    def test_home_text_and_youtube_links(self):
        home = self.root.by_id("home")
        text = home.text()
        for expected in ("Bartara", "Gaya", "Chandan Moser"):
            self.assertIn(expected, text)
        hrefs = {link.attrs.get("href") for link in home.find_all("a")}
        self.assertIn(YOUTUBE_1, hrefs)
        self.assertIn(YOUTUBE_2, hrefs)

    def test_footer_text(self):
        footer = self.root.find("footer")
        self.assertIsNotNone(footer)
        text = footer.text()
        for expected in ("Annex Coaching Online", "Annex School, Maher", "Bartara"):
            self.assertIn(expected, text)

    def test_ids_are_unique(self):
        ids = [
            node.attrs["id"]
            for node in self.root.find_all()
            if node.attrs.get("id")
        ]
        self.assertEqual(len(ids), len(set(ids)), "duplicate ids found")

    def test_sections_are_not_nested(self):
        main = self.root.by_id("main")
        for section in main.find_all("section"):
            self.assertIs(section.parent, main, "a section is nested in another section")


if __name__ == "__main__":
    unittest.main()
