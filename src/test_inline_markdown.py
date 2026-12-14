import unittest

from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link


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

class TestSplitImagesAndLinks(unittest.TestCase):

    def test_single_image(self):
        node = TextNode(
            "Look at ![Dog](dog.png)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Look at ", TextType.TEXT),
                TextNode("Dog", TextType.IMAGE, "dog.png"),
            ]
        )

    def test_multiple_images(self):
        node = TextNode(
            "![Dog](dog.png) and ![Cat](cat.png)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Dog", TextType.IMAGE, "dog.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Cat", TextType.IMAGE, "cat.png"),
            ]
        )

    def test_single_link(self):
        node = TextNode(
            "Visit [Google](google.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Visit ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ]
        )

    def test_multiple_links(self):
        node = TextNode(
            "[Google](google.com) and [GitHub](github.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" and ", TextType.TEXT),
                TextNode("GitHub", TextType.LINK, "github.com"),
            ]
        )

    def test_no_images(self):
        node = TextNode("Normal text", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [node]
        )

    def test_no_links(self):
        node = TextNode("Normal text", TextType.TEXT)

        self.assertEqual(
            split_nodes_link([node]),
            [node]
        )

    def test_image_only(self):
        node = TextNode("![Dog](dog.png)", TextType.TEXT)

        self.assertEqual(
            split_nodes_image([node]),
            [TextNode("Dog", TextType.IMAGE, "dog.png")]
        )

    def test_link_only(self):
        node = TextNode("[Google](google.com)", TextType.TEXT)

        self.assertEqual(
            split_nodes_link([node]),
            [TextNode("Google", TextType.LINK, "google.com")]
        )

    def test_trailing_text(self):
        node = TextNode(
            "[Google](google.com) is useful",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" is useful", TextType.TEXT),
            ]
        )

    def test_preserve_formatted_nodes(self):
        nodes = [
            TextNode("Bold text", TextType.BOLD),
            TextNode("Italic text", TextType.ITALIC),
            TextNode("Some code", TextType.CODE),
        ]

        self.assertEqual(split_nodes_image(nodes), nodes)
        self.assertEqual(split_nodes_link(nodes), nodes)

    def test_duplicate_links(self):
        node = TextNode(
            "[Google](google.com) [Google](google.com)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_link([node]),
            [
                TextNode("Google", TextType.LINK, "google.com"),
                TextNode(" ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ]
        )

    def test_adjacent_images(self):
        node = TextNode(
            "![Dog](dog.png)![Cat](cat.png)",
            TextType.TEXT
        )

        self.assertEqual(
            split_nodes_image([node]),
            [
                TextNode("Dog", TextType.IMAGE, "dog.png"),
                TextNode("Cat", TextType.IMAGE, "cat.png"),
            ]
        )

    def test_mixed_images_and_links(self):
        node = TextNode(
            "![Dog](dog.png) and [Google](google.com)",
            TextType.TEXT
        )

        nodes = split_nodes_image([node])
        nodes = split_nodes_link(nodes)

        self.assertEqual(
            nodes,
            [
                TextNode("Dog", TextType.IMAGE, "dog.png"),
                TextNode(" and ", TextType.TEXT),
                TextNode("Google", TextType.LINK, "google.com"),
            ]
        )

    def test_empty_list(self):
        self.assertEqual(split_nodes_image([]), [])
        self.assertEqual(split_nodes_link([]), [])

if __name__ == "__main__":
    unittest.main()