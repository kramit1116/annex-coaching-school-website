"""Sanity tests for the small HTML tree helper used by the site tests."""

import unittest

from tests.sitehtml import has_class, parse

SAMPLE = """\
<!doctype html>
<html lang="en">
<head>
  <title>Sample &amp; test</title>
  <style>.hidden { display: none; }</style>
</head>
<body>
  <main id="main">
    <!-- a comment -->
    <p class="lead wide">Hello <strong>world</strong>.</p>
    <img src="photo.svg" alt="A photo">
    <br>
    <ul>
      <li>One</li>
      <li class="last">Two</li>
    </ul>
  </main>
  <script>ignoreMe();</script>
</body>
</html>
"""


class SiteHtmlTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = parse(SAMPLE)

    def test_doctype_is_captured(self):
        self.assertEqual(self.root.doctype.lower(), "doctype html")

    def test_tree_shape(self):
        html = self.root.find("html")
        self.assertIsNotNone(html)
        self.assertEqual(html.attrs["lang"], "en")
        body = html.find("body")
        self.assertIsNotNone(body)
        self.assertEqual(body.element_children()[0].tag, "main")

        main = self.root.by_id("main")
        self.assertIsNotNone(main)
        self.assertEqual(main.parent.tag, "body")
        self.assertEqual(
            [child.tag for child in main.element_children()],
            ["p", "img", "br", "ul"],
        )

    def test_void_elements_do_not_swallow_siblings(self):
        main = self.root.by_id("main")
        image = main.find("img")
        self.assertEqual(image.attrs["src"], "photo.svg")
        self.assertEqual(image.children, [])
        self.assertEqual(image.find("br"), None)
        self.assertEqual(main.find("p").find("strong").text(), "world")

    def test_comment_is_captured_and_excluded_from_text(self):
        main = self.root.by_id("main")
        comments = main.find_all("#comment")
        self.assertEqual(len(comments), 1)
        self.assertIn("a comment", comments[0].text_content)
        self.assertNotIn("a comment", main.text())

    def test_text_collapses_whitespace_and_skips_head_script_style(self):
        self.assertEqual(
            self.root.text(),
            "Hello world. One Two",
        )
        self.assertEqual(self.root.by_id("main").text(), "Hello world. One Two")
        self.assertEqual(
            self.root.find("title").text(),
            "Sample & test",
        )

    def test_find_and_by_id_and_classes(self):
        paragraph = self.root.find("p", class_="lead")
        self.assertIsNotNone(paragraph)
        self.assertTrue(has_class(paragraph, "wide"))
        self.assertFalse(has_class(paragraph, "narrow"))
        self.assertEqual(len(self.root.find_all("li")), 2)
        self.assertEqual(self.root.find_all("li", class_="last")[0].text(), "Two")

    def test_text_node_walk(self):
        tags = [node.tag for node in self.root.walk()]
        self.assertIn("#text", tags)
        self.assertIn("#comment", tags)


if __name__ == "__main__":
    unittest.main()
