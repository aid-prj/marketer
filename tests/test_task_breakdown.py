"""Both editions of the front door carry the task breakdown rule and point to its method."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TaskBreakdown(unittest.TestCase):
    def test_both_editions_work_back_from_the_goal(self):
        for name, words in (
            ("SKILL.md", ("ゴールから逆算", "誰が決めるか", "理由を一行", "抜けを探します", "references/task-breakdown.md")),
            ("SKILL.en.md", ("Work back from the goal", "who decides it", "say why in one line", "Nothing is deleted", "Look for holes", "references/task-breakdown.md")),
        ):
            text = (ROOT / name).read_text(encoding="utf-8")
            for word in words:
                with self.subTest(name=name, word=word):
                    self.assertIn(word, text)

    def test_the_method_file_is_there(self):
        text = (ROOT / "references" / "task-breakdown.md").read_text(encoding="utf-8")
        for word in ("## The lines", "## What to set aside", "## Holes", "Nothing is deleted"):
            with self.subTest(word=word):
                self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
