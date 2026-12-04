"""AC-6: skip link, labelled navigation, images, headings, links and focus."""

import re
import unittest

from tests.sitehtml import css_text, has_class, load

INDEX = "site/index.html"


def css_rules(css):
    """Yield (selectors, declarations) for plain style rules."""
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selectors = match.group(1).strip()
        if selectors.startswith("@"):
            continue
        yield selectors, match.group(2)


class AccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)
        cls.css = css_text()

    def test_skip_link_is_first_in_body_and_targets_main(self):
        body = self.root.find("body")
        self.assertIsNotNone(body)
        first = body.element_children()[0]
        self.assertEqual(first.tag, "a")
        self.assertTrue(has_class(first, "skip-link"))
        self.assertEqual(first.attrs.get("href"), "#main")
        self.assertTrue(first.text().strip())

        main = self.root.by_id("main")
        self.assertIsNotNone(main)
        self.assertEqual(main.tag, "main")

    def test_navigation_has_an_accessible_label(self):
        nav = self.root.find("nav")
        self.assertIsNotNone(nav)
        self.assertTrue(nav.attrs.get("aria-label", "").strip())

    def test_every_image_has_alt_and_integer_dimensions(self):
        images = self.root.find_all("img")
        self.assertTrue(images, "no images found")
        for image in images:
            with self.subTest(src=image.attrs.get("src")):
                self.assertIn("alt", image.attrs)
                self.assertTrue(
                    image.attrs.get("alt", "").strip(),
                    "every image on this page is meaningful",
                )
                for attribute in ("width", "height"):
                    self.assertRegex(
                        image.attrs.get(attribute, ""),
                        r"^\d+$",
                        f"{attribute} must be an integer",
                    )

    def test_heading_levels_start_at_h1_and_never_skip(self):
        headings = [
            node
            for node in self.root.find_all()
            if re.fullmatch(r"h[1-6]", node.tag)
        ]
        self.assertTrue(headings, "no headings found")
        levels = [int(heading.tag[1]) for heading in headings]
        self.assertEqual(levels[0], 1, "the first heading must be an h1")
        for previous, current in zip(levels, levels[1:]):
            self.assertLessEqual(
                current,
                previous + 1,
                f"heading level jumps from h{previous} to h{current}",
            )

    def test_every_link_has_accessible_text(self):
        for link in self.root.find_all("a"):
            with self.subTest(href=link.attrs.get("href")):
                self.assertTrue(
                    link.text().strip() or link.attrs.get("aria-label", "").strip(),
                    "link has no accessible text",
                )

    def test_devanagari_text_is_marked_as_hindi(self):
        body = self.root.find("body")
        found = False
        for node in body.walk():
            if node.tag != "#text":
                continue
            if not re.search(r"[\u0900-\u097F]", node.text_content):
                continue
            found = True
            current = node.parent
            while current is not None and current.attrs.get("lang") != "hi":
                current = current.parent
            self.assertIsNotNone(
                current,
                f"Devanagari text is not marked lang=hi: {node.text_content!r}",
            )
        self.assertTrue(found, "no Devanagari text found to check")

    def test_focus_visible_rule_declares_a_visible_outline(self):
        for selectors, declarations in css_rules(self.css):
            if ":focus-visible" not in selectors:
                continue
            if re.search(
                r"outline\s*:\s*(?!none\b)[^;}]+", declarations
            ):
                return
        self.fail("no :focus-visible rule declares a visible outline")

    def test_skip_link_has_a_focus_rule(self):
        selectors = [selectors for selectors, _ in css_rules(self.css)]
        self.assertTrue(
            any(
                re.search(r"\.skip-link:(?:focus|focus-visible)", rule)
                for rule in selectors
            ),
            "no .skip-link:focus or .skip-link:focus-visible rule found",
        )


if __name__ == "__main__":
    unittest.main()
