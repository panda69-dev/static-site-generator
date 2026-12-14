import unittest

from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links


class TestSplitNodesDelimiter(unittest.TestCase):

    def test_split_code(self):
        node = TextNode(
            "This is `code` text", TextType.TEXT
        )

        self.assertEqual(
            split_nodes_delimiter(
                [node], "`", TextType.CODE
            ),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_split_bold(self):
        node = TextNode(
            "This is **bold** text", TextType.TEXT
        )

        self.assertEqual(
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            ),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_split_italic(self):
        node = TextNode(
            "This is _italic_ text", TextType.TEXT
        )

        self.assertEqual(
            split_nodes_delimiter(
                [node], "_", TextType.ITALIC
            ),
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ]
        )

    def test_multiple_bold(self):
        node = TextNode(
            "**one** and **two**", TextType.TEXT
        )

        self.assertEqual(
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            ),
            [
                TextNode("one", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("two", TextType.BOLD),
            ]
        )

    def test_no_delimiter(self):
        node = TextNode("Normal text", TextType.TEXT)

        self.assertEqual(
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            ),
            [node]
        )

    def test_invalid_markdown(self):
        node = TextNode(
            "This is **invalid", TextType.TEXT
        )

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            )

    def test_preserve_existing_node(self):
        node = TextNode("Existing bold", TextType.BOLD)

        self.assertEqual(
            split_nodes_delimiter(
                [node], "`", TextType.CODE
            ),
            [node]
        )

    def test_empty_list(self):
        self.assertEqual(
            split_nodes_delimiter(
                [], "**", TextType.BOLD
            ),
            []
        )

    def test_entire_string_bold(self):
        node = TextNode("**Hello**", TextType.TEXT)

        self.assertEqual(
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            ),
            [TextNode("Hello", TextType.BOLD)]
        )

    def test_successive_passes(self):
        node = TextNode(
            "**Bold** and `code`", TextType.TEXT
        )

        nodes = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        nodes = split_nodes_delimiter(
            nodes, "`", TextType.CODE
        )

        self.assertEqual(
            nodes,
            [
                TextNode("Bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("code", TextType.CODE),
            ]
        )

class TestExtractMarkdownImages(unittest.TestCase):

    def test_extract_markdown_images(self):
        text = "This is an ![image](image.png)"

        self.assertEqual(
            extract_markdown_images(text),
            [("image", "image.png")]
        )

if __name__ == "__main__":
    unittest.main()