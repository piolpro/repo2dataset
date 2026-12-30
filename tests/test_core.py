import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from repo2dataset.core import content_hash, make_examples, summarize, truncate

class RepoDatasetTests(unittest.TestCase):
    def test_make_examples(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "main.py").write_text("print('hello')\n" * 10, encoding="utf-8")
            examples = make_examples(tmp)
            self.assertEqual(len(examples), 1)
            self.assertEqual(examples[0]["source_path"], "main.py")
            self.assertTrue(examples[0]["content_sha256"])

    def test_hash_and_truncate(self):
        self.assertEqual(len(content_hash("x")), 64)
        self.assertTrue(truncate("x" * 20, 5).endswith("...[truncated]"))

    def test_summary(self):
        self.assertEqual(summarize([{"task_type":"explain-code","output":""}])["empty_outputs"], 1)

    def test_external_file_symlink_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp, "input")
            root.mkdir()
            outside = Path(tmp, "outside.md")
            outside.write_text("contact alice@example.com " * 8, encoding="utf-8")
            try:
                (root / "link.md").symlink_to(outside)
            except OSError:
                self.skipTest("symlinks unavailable")
            self.assertEqual(make_examples(root), [])

if __name__ == "__main__":
    unittest.main()
