"""AC-8: no unverified facts, and the real people and places are named."""

import re
import unittest

from tests.sitehtml import load

INDEX = "site/index.html"


def compact_digits(text: str) -> str:
    """Remove spaces and hyphens that sit between digits, as in 98765 43210."""
    return re.sub(r"(?<=\d)[\s-]+(?=\d)", "", text)


class HonestyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)
        cls.text = cls.root.find("body").text()

    def test_no_phone_number_like_digit_runs(self):
        self.assertIsNone(
            re.search(r"\d{7,}", compact_digits(self.text)),
            "visible text contains a phone-number-like digit run",
        )

    def test_no_percentages_rupees_or_rupee_amounts(self):
        self.assertNotIn("%", self.text)
        self.assertNotIn("₹", self.text)
        self.assertIsNone(
            re.search(r"\bRs\.?\s*\d", self.text, flags=re.IGNORECASE),
            "visible text contains a rupee amount",
        )

    def test_no_four_digit_years(self):
        self.assertIsNone(
            re.search(r"\b(?:19|20)\d{2}\b", self.text),
            "visible text contains a four-digit year",
        )

    def test_no_lorem_ipsum(self):
        lowered = self.text.lower()
        self.assertNotIn("lorem", lowered)
        self.assertNotIn("ipsum", lowered)

    def test_no_tel_or_mailto_links(self):
        for link in self.root.find_all("a"):
            href = link.attrs.get("href", "").strip().lower()
            with self.subTest(href=href):
                self.assertFalse(href.startswith("tel:"))
                self.assertFalse(href.startswith("mailto:"))

    def test_names_the_people_and_places_from_the_brief(self):
        for expected in ("Bartara", "Gaya", "Maher", "Chandan Moser"):
            with self.subTest(expected=expected):
                self.assertIn(expected, self.text)

    def test_copy_makes_no_unverified_youtube_pricing_or_outcome_claims(self):
        description = next(
            node.attrs.get("content", "")
            for node in self.root.find_all("meta")
            if node.attrs.get("name", "").lower() == "description"
        )
        copy = f"{description} {self.text}".lower()
        self.assertNotIn("watch our lessons free on youtube", copy)
        self.assertNotIn("lessons free", copy)
        self.assertNotIn("before an exam", copy)
        self.assertNotIn("prepare for exams", copy)

    def test_alt_texts_follow_the_same_rules(self):
        alts = [
            node.attrs["alt"]
            for node in self.root.find_all()
            if "alt" in node.attrs
        ]
        self.assertTrue(alts, "no alt attributes found to check")
        for alt in alts:
            with self.subTest(alt=alt):
                self.assertNotIn("%", alt)
                self.assertNotIn("₹", alt)
                self.assertIsNone(re.search(r"\b(?:19|20)\d{2}\b", alt))
                self.assertIsNone(
                    re.search(r"\d{7,}", compact_digits(alt)),
                    "alt text contains a phone-number-like digit run",
                )


if __name__ == "__main__":
    unittest.main()
