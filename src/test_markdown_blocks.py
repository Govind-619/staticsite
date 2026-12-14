import unittest
from markdown_blocks import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excessive_newlines(self):
        md = """

# Heading with surrounding whitespace   



Paragraph after multiple blank lines


- First item
- Second item

"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading with surrounding whitespace",
                "Paragraph after multiple blank lines",
                "- First item\n- Second item",
            ],
        )

    def test_markdown_to_blocks_empty(self):
        self.assertEqual(markdown_to_blocks(""), [])
        self.assertEqual(markdown_to_blocks("\n\n   \n\n"), [])


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_types(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "###### heading 6"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
        block = "> quote\n> more quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        block = ">quote without space\n> another quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        block = "- list\n- items"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
        block = "1. list\n2. items\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_invalid_block_fallbacks_to_paragraph(self):
        self.assertEqual(block_to_block_type("####### too many hashes"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#NoSpaceHeading"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("```\nunclosed code"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("> quote\nnot a quote"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("- item 1\n-missing space"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("1. first\n3. skipped two"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("2. starts at two\n3. three"), BlockType.PARAGRAPH)


class TestMarkdownToHTML(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = "\n\x60\x60\x60\nThis is text that _should_ remain\nthe **same** even with inline stuff\n\x60\x60\x60\n"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Heading 1

### Heading **3**

###### Heading _6_
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading 1</h1><h3>Heading <b>3</b></h3><h6>Heading <i>6</i></h6></div>",
        )

    def test_blockquote(self):
        md = """
> This is a
> **blockquote** block

This is paragraph text
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a <b>blockquote</b> block</blockquote><p>This is paragraph text</p></div>",
        )

    def test_lists(self):
        md = """
- Item 1
- **Item 2**
- _Item 3_

1. First
2. `Second`
3. Third
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Item 1</li><li><b>Item 2</b></li><li><i>Item 3</i></li></ul><ol><li>First</li><li><code>Second</code></li><li>Third</li></ol></div>",
        )


if __name__ == "__main__":
    unittest.main()
