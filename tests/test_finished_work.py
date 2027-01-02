"""Both editions show only checked work and list every placed number in a memo."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class FinishedWork(unittest.TestCase):
    def test_both_editions_carry_the_rules(self):
        for name, words in (
            ("SKILL.md", ("出せる形になってから見せる", "通ってから見せます", "知っていそうな人")),
            ("SKILL.en.md", ("Show only finished work", "shown only once it passes", "who is likely to know it")),
        ):
            text = (ROOT / name).read_text(encoding="utf-8")
            for word in words:
                with self.subTest(name=name, word=word):
                    self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
