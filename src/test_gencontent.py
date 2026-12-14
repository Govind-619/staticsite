import unittest
from gencontent import extract_title


class TestGenContent(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_strips_whitespace(self):
        self.assertEqual(extract_title("#   Tolkien Fan Club   "), "Tolkien Fan Club")

    def test_extract_title_multiline(self):
        md = """
Some intro text

## Subtitle

# Actual Title

Body paragraph
"""
        self.assertEqual(extract_title(md), "Actual Title")

    def test_extract_title_no_h1_raises(self):
        md = """
## Only an H2

### And an H3
"""
        with self.assertRaises(Exception):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
