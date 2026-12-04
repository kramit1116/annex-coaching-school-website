"""AC-2: the three social links, their order, and the Instagram marker."""

import re
import unittest
from pathlib import Path

from tests.sitehtml import has_class, load

INDEX = "site/index.html"
YOUTUBE_1 = "https://youtube.com/@annexcoachingonline-hx6xm"
YOUTUBE_2 = "https://youtube.com/@eduannex"
FACEBOOK = "https://www.facebook.com/chandan.moser.2025"
EXPECTED_URLS = {YOUTUBE_1, YOUTUBE_2, FACEBOOK}
REQUIRED_TEXT = {
    YOUTUBE_1: "@annexcoachingonline-hx6xm",
    YOUTUBE_2: "@eduannex",
    FACEBOOK: "Chandan Moser",
}
SOCIAL_ORDER = [YOUTUBE_1, YOUTUBE_2, FACEBOOK]


class LinksTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)

    def external_links(self):
        return [
            link
            for link in self.root.find_all("a")
            if link.attrs.get("href", "").startswith("http")
        ]

    def test_external_urls_are_exactly_the_three_from_the_brief(self):
        hrefs = {link.attrs["href"] for link in self.external_links()}
        self.assertEqual(hrefs, EXPECTED_URLS)

    def test_every_external_link_opens_safely_in_a_new_tab(self):
        for link in self.external_links():
            href = link.attrs["href"]
            with self.subTest(href=href):
                self.assertEqual(link.attrs.get("target"), "_blank")
                rel = set(link.attrs.get("rel", "").lower().split())
                self.assertIn("noopener", rel)
                self.assertIn("noreferrer", rel)

    def test_every_external_link_has_the_required_link_text(self):
        for link in self.external_links():
            href = link.attrs["href"]
            with self.subTest(href=href):
                self.assertIn(REQUIRED_TEXT[href], link.text())

    def test_social_links_list_order_and_size(self):
        lists = self.root.find_all("ul", class_="social-links")
        self.assertEqual(len(lists), 1)
        social = lists[0]
        links = social.find_all("a")
        self.assertEqual([link.attrs.get("href") for link in links], SOCIAL_ORDER)
        for link in links:
            self.assertTrue(has_class(link.parent, "social-link-item"))

    def test_add_instagram_comment_inside_social_list(self):
        social = self.root.find("ul", class_="social-links")
        self.assertIsNotNone(social)
        comments = [
            node
            for node in social.walk()
            if node.tag == "#comment" and "ADD-INSTAGRAM" in node.text_content
        ]
        self.assertEqual(len(comments), 1)

    def test_no_instagram_short_links_or_share_parameters_anywhere_in_site(self):
        for path in sorted(Path("site").rglob("*")):
            if not path.is_file():
                continue
            raw = path.read_text(encoding="utf-8", errors="ignore")
            with self.subTest(path=str(path)):
                self.assertNotIn("instagram.com", raw.lower())
                self.assertNotIn("youtu.be", raw.lower())
                self.assertIsNone(
                    re.search(r"https?://\S*[?&]si=", raw, flags=re.IGNORECASE),
                    "a YouTube URL carries an si= share parameter",
                )

    def test_no_http_or_trailing_slash_variants(self):
        for link in self.external_links():
            href = link.attrs["href"]
            self.assertFalse(href.startswith("http://"))
            self.assertFalse(href.endswith("/"))


if __name__ == "__main__":
    unittest.main()
