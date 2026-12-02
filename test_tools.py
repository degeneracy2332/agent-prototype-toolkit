import unittest

from tools import batched, chunk_text, estimate_tokens, slugify


class ToolsTest(unittest.TestCase):
    def test_chunk_text_covers_input(self):
        text = "a" * 3000
        chunks = chunk_text(text, size=1200, overlap=120)
        self.assertEqual("".join(chunks[:1])[:1200], text[:1200])
        self.assertGreater(len(chunks), 1)

    def test_chunk_text_rejects_bad_overlap(self):
        with self.assertRaises(ValueError):
            chunk_text("abc", size=10, overlap=10)

    def test_slugify(self):
        self.assertEqual(slugify("Hello, Agent World!"), "hello-agent-world")

    def test_estimate_tokens(self):
        self.assertGreaterEqual(estimate_tokens("hello"), 1)

    def test_batched(self):
        self.assertEqual(list(batched(range(5), 2)), [[0, 1], [2, 3], [4]])


if __name__ == "__main__":
    unittest.main()