"""Both editions keep types wide and styles narrow."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TypesAndStyles(unittest.TestCase):
    def test_both_editions_keep_types_wide_and_styles_narrow(self):
        for name, words in (
            ("SKILL.md", ("型は広く、スタイルは絞る", "当てはまらない物だけを", "一つか二つに絞ります", "型は本人に選ばせません")),
            ("SKILL.en.md", ("Types stay wide, styles stay narrow", "drop only one that does not apply",
                             "one or two", "Do not ask the person to choose between types")),
        ):
            text = (ROOT / name).read_text(encoding="utf-8")
            for word in words:
                with self.subTest(name=name, word=word):
                    self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
