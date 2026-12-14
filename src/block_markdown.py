import re
from enum import Enum

from htmlnode import HTMLNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node
from inline_markdown import text_to_textnodes



class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")

    new_blocks = []

    for block in blocks:
        block = block.strip()

        if block == "":
            continue

        new_blocks.append(block)

    return new_blocks


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    if (
        len(lines) >= 2
        and lines[0] == "```"
        and lines[-1] == "```"
    ):
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if all(
        line.startswith(f"{i}. ")
        for i, line in enumerate(lines, start=1)
    ):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []

    for block in blocks:
        html_node = block_to_html_node(block)
        children.append(html_node)

    return ParentNode("div", children)


def block_to_html_node(block: str) -> HTMLNode:
    block_type = block_to_block_type(block)

    if block_type == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)

    if block_type == BlockType.HEADING:
        return heading_to_html_node(block)

    if block_type == BlockType.CODE:
        return code_to_html_node(block)

    if block_type == BlockType.QUOTE:
        return quote_to_html_node(block)

    if block_type == BlockType.UNORDERED_LIST:
        return unordered_list_to_html_node(block)

    if block_type == BlockType.ORDERED_LIST:
        return ordered_list_to_html_node(block)

    raise ValueError("Invalid block type")


def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    children = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        children.append(html_node)

    return children

def paragraph_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)

    return ParentNode("p", children)

def heading_to_html_node(block: str) -> HTMLNode:
    level = 0

    for char in block:
        if char == "#":
            level += 1
        else:
            break

    text = block[level + 1:]
    children = text_to_children(text)

    return ParentNode(f"h{level}", children)


def code_to_html_node(block: str) -> HTMLNode:
    text = block[4:-3]

    text_node = TextNode(text, TextType.CODE)
    code_node = text_node_to_html_node(text_node)

    return ParentNode("pre", [code_node])


def quote_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    quote_lines = []

    for line in lines:
        quote_lines.append(line[1:].strip())

    text = " ".join(quote_lines)
    children = text_to_children(text)

    return ParentNode("blockquote", children)


def unordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    children = []

    for line in lines:
        text = line[2:]
        item_children = text_to_children(text)

        children.append(
            ParentNode("li", item_children)
        )

    return ParentNode("ul", children)


def ordered_list_to_html_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    children = []

    for line in lines:
        text = line.split(". ", 1)[1]
        item_children = text_to_children(text)

        children.append(
            ParentNode("li", item_children)
        )

    return ParentNode("ol", children)