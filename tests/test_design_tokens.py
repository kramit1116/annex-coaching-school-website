"""AC-9: palette, type scale and flat notice-board styling from DESIGN.md."""

import re
import unittest
from pathlib import Path

from tests.sitehtml import css_text

PALETTE = {
    "FBF7EE",
    "FFFDF8",
    "1C1B17",
    "5A5648",
    "D9D1BE",
    "1F4D3A",
    "E0A526",
    "A3271F",
}
FONT_SIZES = {
    "0.875rem",
    "1rem",
    "1.125rem",
    "1.375rem",
    "1.75rem",
    "2.25rem",
    "3rem",
}
FORBIDDEN = ("gradient", "box-shadow", "backdrop-filter", "text-shadow")

# CSS Color Module named colours, so a named colour in a colour property fails.
NAMED_COLOURS = set(
    """
    aliceblue antiquewhite aqua aquamarine azure beige bisque black
    blanchedalmond blue blueviolet brown burlywood cadetblue chartreuse
    chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan
    darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta
    darkolivegreen darkorange darkorchid darkred darksalmon darkseagreen
    darkslateblue darkslategray darkslategrey darkturquoise darkviolet
    deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite
    forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green
    greenyellow grey honeydew hotpink indianred indigo ivory khaki lavender
    lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan
    lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon
    lightseagreen lightskyblue lightslategray lightslategrey lightsteelblue
    lightyellow lime limegreen linen magenta maroon mediumaquamarine
    mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue
    mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream
    mistyrose moccasin navajowhite navy oldlace olive olivedrab orange
    orangered orchid palegoldenrod palegreen paleturquoise palevioletred
    papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red
    rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell
    sienna silver skyblue slateblue slategray slategrey snow springgreen
    steelblue tan teal thistle tomato turquoise violet wheat white whitesmoke
    yellow yellowgreen
    """.split()
)
ALLOWED_COLOUR_KEYWORDS = {"transparent", "currentcolor"}


def css_rules(css):
    """Yield (selectors, declarations) for plain style rules."""
    for match in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        selectors = match.group(1).strip()
        if selectors.startswith("@"):
            continue
        yield selectors, match.group(2)


def colour_declarations(css):
    """Yield (property, value) for declarations that carry a colour."""
    for _, declarations in css_rules(css):
        for declaration in declarations.split(";"):
            if ":" not in declaration:
                continue
            prop, value = declaration.split(":", 1)
            prop = prop.strip().lower()
            if (
                prop == "color"
                or prop.startswith("background")
                or prop.startswith("border")
                or prop.startswith("outline")
                or prop in {"fill", "stroke"}
            ):
                yield prop, value.strip()


class DesignTokenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.css = css_text()
        cls.lowered = cls.css.lower()

    def test_css_uses_only_six_digit_palette_hex_values(self):
        hex_values = re.findall(r"#[0-9a-fA-F]{3,8}\b", self.css)
        self.assertTrue(hex_values, "no hex colours found in the stylesheet")
        for value in hex_values:
            with self.subTest(value=value):
                self.assertEqual(len(value) - 1, 6, "colours must be six digits")
                self.assertIn(value[1:].upper(), PALETTE)

    def test_palette_tokens_match_the_documented_names_and_values(self):
        expected = {
            "--paper": "#FBF7EE",
            "--surface": "#FFFDF8",
            "--ink": "#1C1B17",
            "--muted": "#5A5648",
            "--line": "#D9D1BE",
            "--green": "#1F4D3A",
            "--marigold": "#E0A526",
            "--danger": "#A3271F",
        }
        actual = dict(re.findall(r"(--[a-z-]+)\s*:\s*(#[0-9A-Fa-f]{6})", self.css))
        for token, value in expected.items():
            with self.subTest(token=token):
                self.assertEqual(actual.get(token), value)

    def test_css_custom_property_references_are_defined(self):
        definitions = set(re.findall(r"(--[a-z0-9-]+)\s*:", self.css))
        references = set(re.findall(r"var\(\s*(--[a-z0-9-]+)", self.css))
        self.assertTrue(references, "no CSS custom property references found")
        self.assertEqual(references - definitions, set())

    def test_svg_assets_use_only_palette_hex_values(self):
        svgs = sorted(Path("site/assets").rglob("*.svg"))
        self.assertTrue(svgs, "no SVG assets found")
        for path in svgs:
            raw = path.read_text(encoding="utf-8")
            hex_values = re.findall(r"#[0-9a-fA-F]{3,8}\b", raw)
            with self.subTest(path=str(path)):
                self.assertTrue(hex_values, "SVG has no palette colours")
                for value in hex_values:
                    self.assertEqual(len(value) - 1, 6)
                    self.assertIn(value[1:].upper(), PALETTE)

    def test_no_rgb_hsl_or_named_colours_in_colour_properties(self):
        for prop, value in colour_declarations(self.css):
            lowered = value.lower()
            with self.subTest(property=prop, value=value):
                self.assertNotRegex(lowered, r"\brgba?\(")
                self.assertNotRegex(lowered, r"\bhsla?\(")
                without_vars = re.sub(r"var\([^)]*\)", "", lowered)
                for word in re.findall(r"[a-zA-Z]+", without_vars):
                    if word in ALLOWED_COLOUR_KEYWORDS:
                        continue
                    self.assertNotIn(word, NAMED_COLOURS)

    def test_font_sizes_use_only_the_design_scale(self):
        size_declarations = re.findall(
            r"font-size\s*:\s*([^;}]+)", self.css
        )
        self.assertTrue(size_declarations, "no font-size declarations found")
        for value in size_declarations:
            value = value.strip()
            with self.subTest(value=value):
                self.assertTrue(
                    value in FONT_SIZES
                    or re.fullmatch(r"var\(--fs-[a-z0-9-]+\)", value),
                    f"{value} is not on the font-size scale",
                )

        tokens = re.findall(r"(--fs-[a-z0-9-]+)\s*:\s*([^;}]+)", self.css)
        self.assertTrue(tokens, "no --fs-* tokens found")
        for name, value in tokens:
            with self.subTest(token=name):
                self.assertIn(value.strip(), FONT_SIZES)

    def test_svg_text_declares_a_font_size_from_the_design_scale(self):
        checked = 0
        for path in sorted(Path("site/assets").rglob("*.svg")):
            raw = path.read_text(encoding="utf-8")
            with self.subTest(path=str(path)):
                # A scale() transform would resize text past the type scale.
                self.assertNotIn("scale(", raw)
                for tag in re.findall(r"<text\b[^>]*>", raw):
                    checked += 1
                    size = re.search(r'\sfont-size="([^"]*)"', tag)
                    self.assertIsNotNone(size, "SVG text has no font-size")
                    self.assertIn(size.group(1), FONT_SIZES)
        self.assertTrue(checked, "no SVG text elements found")

    def test_css_text_colour_comes_from_a_token(self):
        values = [
            value
            for prop, value in colour_declarations(self.css)
            if prop == "color"
        ]
        self.assertTrue(values, "no color declarations found")
        for value in values:
            with self.subTest(value=value):
                self.assertTrue(
                    value.lower() == "currentcolor"
                    or re.fullmatch(r"var\(--[a-z0-9-]+\)", value),
                    f"{value} is not a palette token",
                )

    def test_at_most_two_resolved_font_family_stacks(self):
        custom = {
            name: " ".join(value.split())
            for name, value in re.findall(
                r"(--font-[a-z0-9-]+)\s*:\s*([^;}]+)", self.css
            )
        }
        families = set()
        for value in re.findall(r"font-family\s*:\s*([^;}]+)", self.css):
            value = " ".join(value.split())
            match = re.fullmatch(r"var\((--font-[a-z0-9-]+)\)", value)
            if match:
                value = custom.get(match.group(1), value)
            families.add(value)
        self.assertTrue(families, "no font-family declarations found")
        self.assertLessEqual(
            len(families),
            2,
            f"more than two font stacks: {sorted(families)}",
        )

    def test_forbidden_effects_do_not_appear(self):
        for word in FORBIDDEN:
            with self.subTest(word=word):
                self.assertNotIn(word, self.lowered)

    def test_border_radius_is_flat(self):
        radii = re.findall(r"border-radius\s*:\s*([^;}]+)", self.css)
        for value in radii:
            for token in re.split(r"[\s/]+", value.strip()):
                if not token:
                    continue
                with self.subTest(value=value, token=token):
                    if token == "0":
                        continue
                    match = re.fullmatch(r"(\d+(?:\.\d+)?)px", token)
                    self.assertIsNotNone(
                        match, f"border-radius {token} is not a flat px value"
                    )
                    self.assertLessEqual(float(match.group(1)), 4)


if __name__ == "__main__":
    unittest.main()
