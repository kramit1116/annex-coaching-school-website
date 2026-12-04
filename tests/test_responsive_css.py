"""AC-5: mobile-first stylesheet, fluid images and no sideways scroll."""

import re
import unittest

from tests.sitehtml import css_text, load

INDEX = "site/index.html"
ALLOWED_MIN_WIDTHS = {"600px", "960px"}


def css_rules(css):
    """Yield (selectors, declarations) for plain style rules."""
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selectors = match.group(1).strip()
        if selectors.startswith("@"):
            continue
        yield selectors, match.group(2)


class ResponsiveCssTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = css_text()
        cls.root = load(INDEX)

    def test_images_are_fluid(self):
        for selectors, declarations in css_rules(self.css):
            names = [part.strip() for part in selectors.split(",")]
            if "img" in names:
                self.assertRegex(
                    declarations,
                    r"max-width\s*:\s*100%\s*;",
                    "the img rule must declare max-width: 100%",
                )
                return
        self.fail("no img rule declares max-width: 100%")

    def test_body_wraps_long_words(self):
        for selectors, declarations in css_rules(self.css):
            names = [part.strip() for part in selectors.split(",")]
            if "body" in names:
                self.assertRegex(
                    declarations,
                    r"overflow-wrap\s*:\s*(break-word|anywhere)\s*;",
                    "body must declare overflow-wrap: break-word or anywhere",
                )
                return
        self.fail("no body rule declares overflow-wrap")

    def test_media_queries_are_mobile_first_at_600_and_960(self):
        preludes = [
            match.group(1).strip()
            for match in re.finditer(r"@media\s*([^{]+)\{", self.css)
        ]
        self.assertTrue(preludes, "no media queries found")

        used_min_widths = set()
        for prelude in preludes:
            lowered = prelude.lower()
            with self.subTest(prelude=prelude):
                self.assertNotIn("max-width", lowered)
                widths = re.findall(
                    r"min-width\s*:\s*([0-9.]+(?:px|em|rem))", lowered
                )
                for width in widths:
                    self.assertIn(width, ALLOWED_MIN_WIDTHS)
                    used_min_widths.add(width)
        self.assertEqual(used_min_widths, ALLOWED_MIN_WIDTHS)

    def test_no_fixed_width_above_360px_or_wide_viewport_units(self):
        # Remove the media preludes, then inspect every width declaration,
        # including those inside the media blocks.
        without_preludes = re.sub(r"@media[^{]+\{", "", self.css)
        declarations = re.findall(
            r"(?:^|[;{\s])((?:min-)?width)\s*:\s*([^;}]+)", without_preludes
        )
        self.assertTrue(declarations, "no width declarations found")

        for prop, value in declarations:
            with self.subTest(property=prop, value=value):
                for number in re.findall(r"(\d+(?:\.\d+)?)px", value):
                    self.assertLessEqual(
                        float(number),
                        360,
                        f"{prop} uses a fixed px value above 360px",
                    )
                for number in re.findall(r"(\d+(?:\.\d+)?)vw", value):
                    self.assertLessEqual(
                        float(number),
                        100,
                        f"{prop} uses more than 100vw",
                    )

    def test_channel_blocks_fill_their_grid_row(self):
        # One long handle wraps to two lines; the other blocks must match it.
        for selectors, declarations in css_rules(self.css):
            if selectors == ".social-links a":
                self.assertRegex(declarations, r"(?<![-\w])height\s*:\s*100%")
                return
        self.fail("no .social-links a rule found")

    def test_viewport_meta_is_present(self):
        metas = self.root.find_all("meta", name="viewport")
        self.assertEqual(len(metas), 1)
        content = metas[0].attrs.get("content", "")
        self.assertIn("width=device-width", content)
        self.assertIn("initial-scale=1", content)


if __name__ == "__main__":
    unittest.main()
