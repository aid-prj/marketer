"""Both editions say a changed decision is carried to everything made from it."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ChangedDecision(unittest.TestCase):
    def test_both_editions_redo_all_and_show_nothing_old(self):
        for name, words in (
            ("SKILL.md", ("前に決めたことが変わったら", "全部直します", "段ごとやり直す", "古い物は見せない", "decision-register.md")),
            ("SKILL.en.md", ("When an earlier decision changes", "all are redone", "Redo whole steps", "Show nothing old", "decision-register.md")),
        ):
            text = (ROOT / name).read_text(encoding="utf-8")
            for word in words:
                with self.subTest(name=name, word=word):
                    self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
