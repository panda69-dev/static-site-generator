import unittest

from block_markdown import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ]
        )

    def test_single_block(self):
        self.assertEqual(
            markdown_to_blocks("Hello world"),
            ["Hello world"]
        )

    def test_empty_markdown(self):
        self.assertEqual(
            markdown_to_blocks(""),
            []
        )

    def test_whitespace_only(self):
        self.assertEqual(
            markdown_to_blocks("   \n\n   \n\n"),
            []
        )

    def test_excessive_newlines(self):
        self.assertEqual(
            markdown_to_blocks("First\n\n\n\nSecond"),
            ["First", "Second"]
        )

    def test_strip_whitespace(self):
        self.assertEqual(
            markdown_to_blocks("  First  \n\n  Second  "),
            ["First", "Second"]
        )

    def test_preserve_single_newlines(self):
        self.assertEqual(
            markdown_to_blocks("First line\nSecond line"),
            ["First line\nSecond line"]
        )

    def test_heading_and_paragraph(self):
        self.assertEqual(
            markdown_to_blocks("# Heading\n\nParagraph"),
            ["# Heading", "Paragraph"]
        )

    def test_preserve_inline_markdown(self):
        self.assertEqual(
            markdown_to_blocks("**Bold** and _italic_"),
            ["**Bold** and _italic_"]
        )


if __name__ == "__main__":
    unittest.main()