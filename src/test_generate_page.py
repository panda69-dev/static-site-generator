import unittest
from generate_page import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_simple_title(self):
        self.assertEqual(
            extract_title("# Hello"),
            "Hello"
        )

    def test_multiple_words(self):
        self.assertEqual(
            extract_title("# Tolkien Fan Club"),
            "Tolkien Fan Club"
        )

    def test_whitespace(self):
        self.assertEqual(
            extract_title("#   Hello World   "),
            "Hello World"
        )

    def test_multiline_markdown(self):
        markdown = "# My Website\n\nThis is a paragraph."
        self.assertEqual(
            extract_title(markdown),
            "My Website"
        )

    def test_heading_not_first_line(self):
        markdown = "Some text\n\n# My Title"
        self.assertEqual(
            extract_title(markdown),
            "My Title"
        )

    def test_ignore_h2(self):
        markdown = "## Subtitle\n\n# Main Title"
        self.assertEqual(
            extract_title(markdown),
            "Main Title"
        )

    def test_no_title(self):
        with self.assertRaises(ValueError):
            extract_title("This has no heading")

    def test_only_h2(self):
        with self.assertRaises(ValueError):
            extract_title("## Subtitle")

    def test_empty_markdown(self):
        with self.assertRaises(ValueError):
            extract_title("")


if __name__ == "__main__":
    unittest.main()