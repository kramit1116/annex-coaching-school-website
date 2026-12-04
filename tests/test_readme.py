"""AC-10: the README explains deployment, photo replacement and the consent rule."""

import unittest
from pathlib import Path

README = Path("README.md")
DIRECTOR_PLACEHOLDER = "site/assets/img/director-placeholder.svg"
TOPPER_PLACEHOLDER = "site/assets/img/topper-placeholder.svg"
TEST_COMMAND = "python3 -m unittest discover -s tests -t . -v"
PREVIEW_COMMAND = "python3 -m http.server -d site 8000"
CHECK_COMMAND = "python3 scripts/check_site.py site"


class ReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = README.read_text(encoding="utf-8") if README.is_file() else ""
        cls.lower = cls.text.lower()

    def test_readme_exists(self):
        self.assertTrue(README.is_file(), "README.md is missing")

    def test_documents_vercel_deploy_from_the_site_directory(self):
        self.assertIn("vercel deploy --prod", self.text)
        self.assertIn("cd site", self.text)
        self.assertIn("Vercel", self.text)

    def test_documents_git_based_deploy_with_site_as_root_directory(self):
        self.assertIn("root directory", self.lower)
        self.assertIn("site", self.lower)

    def test_names_each_placeholder_photo_path(self):
        for path in (DIRECTOR_PLACEHOLDER, TOPPER_PLACEHOLDER):
            with self.subTest(path=path):
                self.assertIn(path, self.text)
                self.assertTrue(Path(path).is_file())

    def test_explains_the_recommended_real_photo_paths(self):
        self.assertIn("site/assets/img/director.jpg", self.text)
        for number in range(1, 5):
            with self.subTest(topper=number):
                self.assertIn(
                    f"site/assets/img/toppers/topper-{number}.jpg", self.text
                )

    def test_explains_the_image_attributes_to_replace(self):
        self.assertIn("src=", self.text)
        self.assertIn("alt=", self.text)
        self.assertIn('data-placeholder="true"', self.text)

    def test_states_the_consent_requirement(self):
        self.assertTrue(
            "consent" in self.lower or "permission" in self.lower,
            "README does not mention consent or permission",
        )
        self.assertIn("parent or guardian", self.lower)

    def test_says_where_the_instagram_link_goes(self):
        self.assertIn("ADD-INSTAGRAM", self.text)
        self.assertIn("ul.social-links", self.text)

    def test_lists_the_local_preview_and_check_commands(self):
        self.assertIn(PREVIEW_COMMAND, self.text)
        self.assertIn(TEST_COMMAND, self.text)
        self.assertIn(CHECK_COMMAND, self.text)


if __name__ == "__main__":
    unittest.main()
