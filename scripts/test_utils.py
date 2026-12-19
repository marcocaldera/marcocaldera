import tempfile
import unittest
from pathlib import Path

from utils import as_blockquote, replace_section, update_readme_section

README = "# Title\n\n<!-- quote:start -->\n> old\n<!-- quote:end -->\n\nFooter\n"


class ReplaceSectionTest(unittest.TestCase):
    def test_replaces_only_the_marked_content(self):
        result = replace_section(README, "quote", "> new")
        self.assertEqual(
            result, "# Title\n\n<!-- quote:start -->\n> new\n<!-- quote:end -->\n\nFooter\n"
        )

    def test_is_stable_when_applied_twice(self):
        once = replace_section(README, "quote", "> new")
        self.assertEqual(replace_section(once, "quote", "> new"), once)

    def test_keeps_backslashes_and_digits_in_content_literal(self):
        result = replace_section(README, "quote", r"> a \1 b \g<0>")
        self.assertIn(r"> a \1 b \g<0>", result)

    def test_raises_when_markers_are_missing(self):
        with self.assertRaises(ValueError):
            replace_section("# No markers", "quote", "> new")


class AsBlockquoteTest(unittest.TestCase):
    def test_prefixes_every_line(self):
        self.assertEqual(as_blockquote("one\ntwo"), "> one\n> two")

    def test_escapes_html_but_keeps_quotes(self):
        self.assertEqual(as_blockquote('a <b> & "c"'), '> a &lt;b&gt; &amp; "c"')


class UpdateReadmeSectionTest(unittest.TestCase):
    def test_rewrites_the_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "README.md"
            path.write_text(README, encoding="utf-8")
            update_readme_section("quote", "> new", path=path)
            self.assertIn("> new", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
