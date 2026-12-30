"""The actual clipboard path must retain recovery and private scoring."""
import unittest

from test_front_door import FirstRun, ROOT


class RecoveryContract(unittest.TestCase):
    def test_first_reply_and_rebuild_are_reachable_in_all_prompts(self):
        prompts = (ROOT / 'README.md').read_text(encoding='utf-8').split(
            '## How to use it', 1)[1].split('```')[1:6:2]
        self.assertEqual(3, len(prompts))
        for text in prompts + [FirstRun().text] + [
                (ROOT / name).read_text(encoding='utf-8') for name in ('SKILL.md', 'SKILL.en.md')]:
            with self.subTest(page=text[:32]):
                jp = '実例' in text[:1700]
                for phrase in (('もう一度開き', '6軸・4票', '窓口の不明', '再表示') if jp else
                               ('Reopen each original', 'six axes, four votes', 'unknown destination', 'redisplay')):
                    self.assertIn(phrase, text)
                self.assertLess(text.index('present_board'), text.index('show_first_reply('))
                self.assertEqual(text.count('show_first_reply('), 1)

    def test_rendered_copy_fallback_survives_markdown_link_flattening(self):
        import re
        from pathlib import Path
        prompts = (ROOT / 'README.md').read_text(encoding='utf-8').split(
            '## How to use it', 1)[1].split('```')[1:6:2]
        for text in prompts + [FirstRun().text] + [
                (ROOT / name).read_text(encoding='utf-8') for name in ('SKILL.md', 'SKILL.en.md')]:
            flat = re.sub(r'!\[([^\]]+)\]\(sandbox:[^\n]+?\)\)', r'\1', text)
            expression = 'print("!" + "[" + label + "]" + "(sandbox:" + path.as_posix() + ")")'
            self.assertIn(expression, flat.splitlines())
            result = []
            exec(expression, {"print": result.append, "path": Path("/mnt/data/test.png"), "label": "L"})
            self.assertEqual(result, ["![L](sandbox:/mnt/data/test.png)"])
