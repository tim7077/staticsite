import unittest
from textnode import (
    TextNode,
    TextType,
    split_nodes_delimiter,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
    markdown_to_blocks
)


class TestTextNode(unittest.TestCase):

    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_difference(self):
        node = TextNode("Hello", TextType.TEXT)
        node2 = TextNode("Goodbye", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_eq_different_text_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("Hello", TextType.LINK, "https://example.com")
        node2 = TextNode("Hello", TextType.LINK, "https://other.com")
        self.assertNotEqual(node, node2)

    def test_no_delimiter(self):
        node = TextNode("just text", TextType.TEXT)
        result = split_nodes_delimiter([node], "`", TextType.CODE)
        expected = [TextNode("just text", TextType.TEXT)]
        self.assertEqual(result, expected)

    def test_missing_closing_delimiter(self):
        node = TextNode("This is `broken", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_bold_split(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        result = split_nodes_delimiter([node], "**", TextType.BOLD)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ]

        self.assertEqual(result, expected)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")], matches
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev)"
        )
        self.assertEqual(
            [("to boot dev", "https://www.boot.dev")], matches
        )

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_image([node])

        self.assertEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_link(self):
        node = TextNode(
            "This is text with an [link](https://i.imgur.com/zjjcJKZ.png) and another [second link](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )

        new_nodes = split_nodes_link([node])

        self.assertEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )
        
    def test_text_to_textnodes_plain(self):
        text = "just text"
        result = text_to_textnodes(text)

        self.assertEqual(
            [TextNode("just text", TextType.TEXT)],
            result
        )

    def test_text_to_textnodes_bold(self):
        text = "This is **bold** text"
        result = text_to_textnodes(text)

        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" text", TextType.TEXT),
            ],
            result
        )

    def test_text_to_textnodes_italic(self):
        text = "This is _italic_ text"
        result = text_to_textnodes(text)

        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" text", TextType.TEXT),
            ],
            result
        )

    def test_text_to_textnodes_code(self):
        text = "This is `code` text"
        result = text_to_textnodes(text)

        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" text", TextType.TEXT),
            ],
            result
        )

    def test_text_to_textnodes_link(self):
        text = "Click [here](https://example.com)"
        result = text_to_textnodes(text)

        self.assertEqual(
            [
                TextNode("Click ", TextType.TEXT),
                TextNode("here", TextType.LINK, "https://example.com"),
            ],
            result
        )

    def test_text_to_textnodes_image(self):
        text = "Look ![alt](https://img.com/a.png)"
        result = text_to_textnodes(text)

        self.assertEqual(
            [
                TextNode("Look ", TextType.TEXT),
                TextNode("alt", TextType.IMAGE, "https://img.com/a.png"),
            ],
            result
        )

def test_markdown_to_blocks_basic(self):
    md = "# Heading\n\nParagraph\n\n- item"
    result = markdown_to_blocks(md)

    self.assertEqual(
        ["# Heading", "Paragraph", "- item"],
        result
    )


def test_markdown_to_blocks_extra_newlines(self):
    md = "\n\n# Heading\n\n\nParagraph\n\n"
    result = markdown_to_blocks(md)

    self.assertEqual(
        ["# Heading", "Paragraph"],
        result
    )


def test_markdown_to_blocks_single_block(self):
    md = "Just text"
    result = markdown_to_blocks(md)

    self.assertEqual(
        ["Just text"],
        result
    )

if __name__ == "__main__":
    unittest.main()