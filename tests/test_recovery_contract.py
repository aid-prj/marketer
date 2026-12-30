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

    def test_render_first_prompts_keep_the_selection_boundary(self):
        section = (ROOT / "README.md").read_text(encoding="utf-8").split(
            "## チャットで画像の作成から始める点検用の入口", 1)[1]
        ja, en = section.split('```')[1:4:2]
        for prompt, terms in [(ja, ("実物", "選択後", "無人実行", "再採点", "公開・送信は禁止")),
                              (en, ("originals", "After selection", "unattended", "rescore", "publishing or sending"))]:
            self.assertLess(prompt.index("Python"), prompt.index(terms[0]))
            for token in (*terms, "27", "IPython.display", 'print("!" + "["', "docs/preflight-rebuild.md"):
                self.assertIn(token, prompt)

    def test_direct_attachment_recipe_is_executable_and_preserves_pixels(self):
        import base64
        import re
        from pathlib import Path
        from tempfile import TemporaryDirectory
        try:
            from PIL import Image
            from IPython.utils.capture import capture_output
            from IPython.core.interactiveshell import InteractiveShell
        except ImportError:
            self.skipTest("Direct attachment requires Pillow and IPython")
        pages = [(ROOT / n).read_text(encoding='utf-8') for n in
                 ('README.md', 'SKILL.md', 'SKILL.en.md')] + [FirstRun().text]
        recipe = r'from pathlib import Path\nfrom uuid import uuid4\nfrom PIL import Image as PILImage, ImageOps\n.*?\nprint\("!".*?\n'
        blocks = [re.findall(recipe, page, re.S) for page in pages]
        self.assertEqual([5, 1, 1, 1], list(map(len, blocks)))
        code = blocks[0][0]
        self.assertEqual({code}, {item for group in blocks for item in group})
        InteractiveShell.instance()
        with TemporaryDirectory() as directory:
            src = Path(directory) / "source.png"
            picture = Image.new("RGBA", (30, 20), "white")
            picture.putpixel((0, 0), (0, 0, 0, 255))
            picture.save(src)
            state = dict(source=src, label="L", Image=Image)
            run = code.replace('"/mnt/data"', repr(directory))
            files = set()
            for _ in range(2):
                with capture_output() as trial:
                    exec(run, state)
                self.assertIs(state["Image"], Image)
                path = state["path"]
                files.add(path)
                self.assertEqual(trial.stdout.strip(), f"![L](sandbox:{path.as_posix()})")
                self.assertEqual(len(trial.outputs), 1)
                self.assertEqual(base64.b64decode(trial.outputs[0].data["image/png"]), path.read_bytes())
                with Image.open(path) as result:
                    self.assertEqual(result.size, (158, 148))
                    self.assertEqual(result.crop((64, 64, 94, 84)).tobytes(), picture.tobytes())
            self.assertEqual(len(files), 2)
            Image.new("RGBA", (30, 20), "white").save(src)
            with self.assertRaises(AssertionError):
                exec(run, state)

    def test_every_fallback_filters_ineligible_recommendations(self):
        import re
        pages = [(ROOT / n).read_text(encoding="utf-8") for n in
                 ("README.md", "SKILL.md", "SKILL.en.md")] + [FirstRun().text]
        methods = [re.findall(r'def can_recommend.*?\n(?:    .*\n)+', s) for s in pages]
        self.assertEqual([5, 1, 1, 1], list(map(len, methods)))
        code, = {m for page in methods for m in page}
        scope = {}
        exec(code, scope)
        eligible = scope["can_recommend"]
        good = [5, 5, 5, 4, 4, 4]
        for axes, votes, verified in [
                ([[5, 5, 5, 5, 5, 3]], ["yyyy"], True),
                ([good, [4] * 6], ["yyyy"], True),
                ([good], ["yyyn"], True),
                ([good], ["yyyy", "yymm"], True),
                ([good], ["yyyy"], False),
                ([], ["yyyy"], True),
                ([good], [], True)]:
            self.assertFalse(eligible(axes, votes, verified))
        self.assertTrue(eligible([good, good], ["yyym", "yyyy"], True))
