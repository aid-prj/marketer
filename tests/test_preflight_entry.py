"""All public ways into the review must carry the same obligations."""
import unittest
from test_front_door import FirstRun, LIBRARY, ROOT


class PreflightEntry(unittest.TestCase):
    def test_both_languages_and_actual_copy_inputs(self):
        en, ja = (ROOT / 'README.md').read_text(encoding='utf-8').split(
            '## How to use it', 1)[1].split('```')[1:4:2]
        for language, sources, terms in (
            ('ja', ('SKILL.md', ja, FirstRun().text),
             ('採点前', '約3案', '30点', '再採点', '未確認', '本人しか', '空欄', '送信はしません')),
            ('en', ('SKILL.en.md', en),
             ('before scoring', 'about three', 'out of 30', 'rescore', 'unknowns',
              'exclusive to the owner', 'empty columns', 'Never publish or send')),
        ):
            for source in sources:
                page = ((ROOT / source).read_text(encoding='utf-8').split('\n## ', 1)[0]
                        if source.endswith('.md') else source)
                with self.subTest(language=language, start=page[:24]):
                    for term in (*terms, '--chat', '--mobile', LIBRARY + 'main/docs/preflight-rebuild.md'):
                        self.assertIn(term, page)

    def test_review_only_entry_is_self_contained(self):
        review = (ROOT / "README.md").read_text(encoding="utf-8").split(
            "## 公開・送信前の原稿を点検するとき", 1)[1].split("```")[1]
        for item in ("marketer/main/SKILL.md", "docs/run-evidence.md", "docs/preflight-rebuild.md",
                     "IPython.display", "未確認", "全案不合格", "再採点", "数量・単位・形式",
                     "27点", "公開・送信・外部変更は禁止", "生のURL"):
            self.assertIn(item, review)

    def test_available_png_and_its_actual_markdown_path_travel_together(self):
        md = (ROOT / "README.md").read_text(encoding="utf-8")
        short = md.split("## 公開・送信前の原稿を点検するとき", 1)[1].split("```")[1]
        en, ja = md.split("## How to use it", 1)[1].split("```")[1:4:2]
        pages = [FirstRun().text, ja, en, short]
        pages += [(ROOT / name).read_text(encoding="utf-8") for name in ("SKILL.md", "SKILL.en.md")]
        for page in pages:
            self.assertIn("/mnt/data", page)
            self.assertIn('display(Image(data=path.read_bytes(), format="png", embed=True))', page)
            self.assertIn('print(f"![{label}](sandbox:{path.as_posix()})")', page)

    def test_decision_precedes_automatic_drafting_on_all_surfaces(self):
        md = (ROOT / 'README.md').read_text(encoding='utf-8')
        prompts = md.split('## How to use it', 1)[1].split('```')[1:6:2]
        for text in prompts + [FirstRun().text] + [
            (ROOT / name).read_text(encoding="utf-8") for name in ('SKILL.md', 'SKILL.en.md')
        ]:
            start = text[:1700]
            self.assertIn(LIBRARY + "main/docs/creative-decisions.md", start)
            if '実例' in start:
                for term in ('一枚の比較ボード', '実物画像', '成果不明', '選択を待って', '無人実行', '約3案', '未完了'):
                    self.assertIn(term, start)
            else:
                for term in ('one board', 'pictures', 'ask once', 'unattended', 'Untraceable'):
                    self.assertIn(term, start)
