import unittest

from block_markdown import markdown_to_blocks, BlockType, block_to_block_type, markdown_to_html_node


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

class TestBlockToBlockType(unittest.TestCase):

    def test_paragraph(self):
        self.assertEqual(
            block_to_block_type("This is a paragraph."),
            BlockType.PARAGRAPH
        )

    def test_heading(self):
        self.assertEqual(
            block_to_block_type("# Heading"),
            BlockType.HEADING
        )

    def test_all_heading_levels(self):
        for level in range(1, 7):
            with self.subTest(level=level):
                self.assertEqual(
                    block_to_block_type("#" * level + " Heading"),
                    BlockType.HEADING
                )

    def test_invalid_heading_level(self):
        self.assertEqual(
            block_to_block_type("####### Heading"),
            BlockType.PARAGRAPH
        )

    def test_heading_missing_space(self):
        self.assertEqual(
            block_to_block_type("#Heading"),
            BlockType.PARAGRAPH
        )

    def test_code(self):
        block = "```\nprint('Hello')\n```"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.CODE
        )

    def test_unclosed_code(self):
        block = "```\nprint('Hello')"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_quote(self):
        block = "> First line\n> Second line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.QUOTE
        )

    def test_quote_without_space(self):
        self.assertEqual(
            block_to_block_type(">Hello\n>World"),
            BlockType.QUOTE
        )

    def test_invalid_quote(self):
        block = "> First line\nSecond line"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_unordered_list(self):
        block = "- Sword\n- Shield\n- Armor"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.UNORDERED_LIST
        )

    def test_invalid_unordered_list(self):
        block = "- Sword\nShield"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list(self):
        block = "1. Sword\n2. Shield\n3. Armor"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.ORDERED_LIST
        )

    def test_ordered_list_wrong_start(self):
        block = "2. Sword\n3. Shield"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_wrong_sequence(self):
        block = "1. Sword\n3. Shield"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_ordered_list_missing_space(self):
        block = "1.Sword\n2.Shield"

        self.assertEqual(
            block_to_block_type(block),
            BlockType.PARAGRAPH
        )

    def test_empty_block(self):
        self.assertEqual(
            block_to_block_type(""),
            BlockType.PARAGRAPH
        )

class TestMarkdownToHTMLNode(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>"
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n</code></pre></div>"
        )

    def test_heading(self):
        node = markdown_to_html_node("# Hello world")

        self.assertEqual(
            node.to_html(),
            "<div><h1>Hello world</h1></div>"
        )

    def test_all_heading_levels(self):
        for level in range(1, 7):
            with self.subTest(level=level):
                md = "#" * level + " Heading"

                self.assertEqual(
                    markdown_to_html_node(md).to_html(),
                    f"<div><h{level}>Heading</h{level}></div>"
                )

    def test_heading_with_bold(self):
        node = markdown_to_html_node("# Hello **world**")

        self.assertEqual(
            node.to_html(),
            "<div><h1>Hello <b>world</b></h1></div>"
        )

    def test_quote(self):
        md = "> First line\n> Second line"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><blockquote>First line Second line</blockquote></div>"
        )

    def test_quote_with_italic(self):
        md = "> This is _important_"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><blockquote>This is <i>important</i></blockquote></div>"
        )

    def test_unordered_list(self):
        md = "- Sword\n- Shield\n- Armor"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li>Sword</li><li>Shield</li>"
            "<li>Armor</li></ul></div>"
        )

    def test_ordered_list(self):
        md = "1. Sword\n2. Shield\n3. Armor"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ol><li>Sword</li><li>Shield</li>"
            "<li>Armor</li></ol></div>"
        )

    def test_list_with_inline_markdown(self):
        md = "- **Sword**\n- _Shield_"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li><b>Sword</b></li>"
            "<li><i>Shield</i></li></ul></div>"
        )

    def test_link(self):
        md = "Visit [Boot.dev](https://boot.dev)"

        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><p>Visit <a href="https://boot.dev">'
            'Boot.dev</a></p></div>'
        )

    def test_empty_document(self):
        self.assertEqual(
            markdown_to_html_node("").to_html(),
            "<div></div>"
        )

    def test_full_document(self):
        md = """
# Inventory

This is my **equipment**.

- Sword
- Shield

> Stay prepared.

1. Equip sword
2. Equip shield
"""
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div>"
            "<h1>Inventory</h1>"
            "<p>This is my <b>equipment</b>.</p>"
            "<ul><li>Sword</li><li>Shield</li></ul>"
            "<blockquote>Stay prepared.</blockquote>"
            "<ol><li>Equip sword</li><li>Equip shield</li></ol>"
            "</div>"
        )

if __name__ == "__main__":
    unittest.main()