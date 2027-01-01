"""Both editions of the front door carry the step list rule."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class StepList(unittest.TestCase):
    def test_both_editions_say_list_reread_and_nothing_early(self):
        for name, words in (
            ("SKILL.md", ("段の一覧", "読み直", "次の段を始めません", "check_step_record.py --chain")),
            ("SKILL.en.md", ("list of steps", "Reread the list", "Nothing starts early", "check_step_record.py --chain")),
        ):
            text = (ROOT / name).read_text(encoding="utf-8")
            for word in words:
                with self.subTest(name=name, word=word):
                    self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
