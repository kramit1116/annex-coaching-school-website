"""Regression coverage for the external design review findings."""

import re
import unittest

from tests.sitehtml import load


class DesignReviewFixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load("site/index.html")
        with open("site/css/styles.css", encoding="utf-8") as stylesheet:
            cls.css = stylesheet.read()

    def test_hero_lead_uses_the_specified_lesson_promise(self):
        lead = self.root.by_id("home").find("p", class_="hero__lead")
        self.assertEqual(
            lead.text(),
            "Coaching and schooling for students of Bartara and Gaya, directed by "
            "Chandan Moser. Watch our lessons free on YouTube.",
        )

    def test_tablet_header_and_hero_have_deliberate_composition(self):
        tablet = re.search(
            r"@media\s*\(min-width:\s*600px\)\s*\{(.*?)(?=@media|\Z)",
            self.css,
            re.S,
        )
        self.assertIsNotNone(tablet)
        rules = tablet.group(1)
        self.assertRegex(rules, r"\.site-header__inner\s*\{[^}]*flex-direction:\s*row")
        self.assertRegex(rules, r"\.site-nav\s*\{[^}]*width:\s*auto")
        self.assertRegex(rules, r"\.site-nav\s+ul\s*\{[^}]*flex-wrap:\s*nowrap")
        self.assertRegex(rules, r"\.hero\s+\.wrap\s*\{[^}]*max-width:\s*\d+rem")

    def test_about_and_school_use_two_columns_on_tablet(self):
        tablet = re.search(
            r"@media\s*\(min-width:\s*600px\)\s*\{(.*?)(?=@media|\Z)",
            self.css,
            re.S,
        )
        self.assertIsNotNone(tablet)
        self.assertRegex(
            tablet.group(1),
            r"\.section-grid\s*\{[^}]*grid-template-columns:\s*5fr\s+7fr",
        )

    def test_director_figure_and_text_use_two_columns_on_tablet(self):
        tablet = re.search(
            r"@media\s*\(min-width:\s*600px\)\s*\{(.*?)(?=@media|\Z)",
            self.css,
            re.S,
        )
        self.assertIsNotNone(tablet)
        self.assertRegex(
            tablet.group(1),
            r"\.director\s*\{[^}]*grid-template-columns:\s*5fr\s+7fr",
        )

    def test_desktop_director_text_starts_at_photo_top(self):
        desktop = re.search(
            r"@media\s*\(min-width:\s*960px\)\s*\{(.*)\}\s*$",
            self.css,
            re.S,
        )
        self.assertIsNotNone(desktop)
        self.assertRegex(desktop.group(1), r"\.director\s*\{[^}]*align-items:\s*start")


if __name__ == "__main__":
    unittest.main()
