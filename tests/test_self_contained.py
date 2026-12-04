"""AC-7: self-contained page, resolving references and the local checker."""

import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tests.sitehtml import load

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "site/index.html"
STYLES = ROOT / "site/css/styles.css"
CHECKER = ROOT / "scripts/check_site.py"


class SelfContainedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = load(INDEX)

    def run_checker(self, *args):
        return subprocess.run(
            [sys.executable, str(CHECKER), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )

    def test_no_script_iframe_object_or_embed_elements(self):
        for tag in ("script", "iframe", "object", "embed"):
            with self.subTest(tag=tag):
                self.assertEqual(self.root.find_all(tag), [])

    def test_no_inline_style_attributes(self):
        for node in self.root.find_all():
            with self.subTest(tag=node.tag, attrs=node.attrs):
                self.assertNotIn("style", node.attrs)

    def test_favicon_is_the_local_svg(self):
        icons = self.root.find_all("link", rel="icon")
        self.assertEqual(len(icons), 1)
        self.assertEqual(icons[0].attrs.get("href"), "assets/favicon.svg")
        self.assertEqual(icons[0].attrs.get("type"), "image/svg+xml")

    def test_stylesheet_and_images_use_local_relative_paths(self):
        for link in self.root.find_all("link"):
            href = link.attrs.get("href", "")
            with self.subTest(href=href):
                self.assertFalse(
                    re.match(r"^(?:https?:)?//", href),
                    f"external link reference: {href}",
                )
        for image in self.root.find_all("img"):
            src = image.attrs.get("src", "")
            with self.subTest(src=src):
                self.assertFalse(
                    re.match(r"^(?:https?:)?//|^data:", src),
                    f"external image reference: {src}",
                )

    def test_stylesheet_has_no_imports_or_remote_urls(self):
        css = STYLES.read_text(encoding="utf-8").lower()
        self.assertNotIn("@import", css)
        self.assertNotIn("url(http", css)

    def test_reference_checker_passes_on_the_real_site(self):
        result = self.run_checker("site")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertRegex(result.stdout.strip(), r"^OK: \d+ references checked$")

    def test_reference_checker_fails_on_a_broken_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp) / "index.html"
            fixture.write_text(
                "<!doctype html><html><body>"
                '<img src="missing.png" alt="Missing">'
                '<a href="#nope">Nowhere</a>'
                "</body></html>",
                encoding="utf-8",
            )
            result = self.run_checker(tmp)
            self.assertEqual(result.returncode, 1, result.stdout)
            self.assertIn("missing.png", result.stderr)
            self.assertIn("#nope", result.stderr)

    def test_reference_checker_exits_two_when_index_is_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_checker(tmp)
            self.assertEqual(result.returncode, 2, result.stdout)
            self.assertIn("index.html", result.stderr)

    def test_svg_assets_are_safe_standalone_xml(self):
        svgs = sorted((ROOT / "site/assets").rglob("*.svg"))
        self.assertTrue(svgs, "no SVG assets found")
        for path in svgs:
            raw = path.read_text(encoding="utf-8")
            with self.subTest(path=str(path)):
                ET.fromstring(raw)
                lowered = raw.lower()
                self.assertNotIn("<image", lowered)
                self.assertNotIn('href="http', lowered)
                self.assertNotIn("xlink:href", lowered)
                self.assertNotIn("<script", lowered)
                self.assertNotIn("data:image", lowered)

    def test_html_and_css_stay_under_the_size_limit(self):
        total = len(INDEX.read_bytes()) + len(STYLES.read_bytes())
        self.assertLess(total, 80_000, f"index.html + styles.css is {total} bytes")


if __name__ == "__main__":
    unittest.main()
