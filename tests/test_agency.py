import unittest
from test_front_door import FirstRun, ROOT, LIBRARY


class AgencyEntry(unittest.TestCase):
    def test_all_paste_routes_choose_work_not_sources(self):
        md = (ROOT / "README.md").read_text()
        prompts = md.split("## How to use it", 1)[1].split("## What you get back", 1)[0].split("```")[1::2]
        self.assertEqual(len(prompts), 6)
        for text in prompts + [FirstRun().text, (ROOT/"SKILL.md").read_text(), (ROOT/"SKILL.en.md").read_text()]:
            with self.subTest(surface=text[:24]):
                self.assertIn(LIBRARY+"main/docs/ad-production.md", text)
                self.assertIn(LIBRARY+"main/docs/creative-decisions.md", text)
                self.assertTrue("完成案の選択" in text or "finished alternatives" in text or "実例の選択は聞きません" in text)
                self.assertTrue("未承認" in text or "unapproved" in text)

    def test_models_on_every_paste_route(self):
        prompts = (ROOT / "README.md").read_text().split("## How to use it", 1)[1]
        routes = prompts.split("## What you get back", 1)[0].split("```")[1::2]
        for page in routes + [FirstRun().text, (ROOT / "SKILL.md").read_text(), (ROOT / "SKILL.en.md").read_text()]:
            self.assertIn("Midjourney V9", page)
            self.assertIn("Muse Video", page)
            self.assertTrue("接続をまとめて" in page or "missing connections" in page)

    def test_direct_private_generation_including_the_short_entry(self):
        prompts = (ROOT / "README.md").read_text().split("## How to use it", 1)[1]
        routes = prompts.split("## What you get back", 1)[0].split("```")[1::2]
        self.assertEqual(len(routes), 6)
        for page in routes + [FirstRun().text, (ROOT / "SKILL.md").read_text(), (ROOT / "SKILL.en.md").read_text()]:
            self.assertIn(LIBRARY + "main/docs/ad-models.md", page)
            self.assertTrue(("仲介サービス" in page and "非公開" in page) or
                            ("intermediaries" in page and "private handling" in page))

    def test_short_entry_uses_inspected_attachment_names_from_first_reply(self):
        prompt = (ROOT / "README.md").read_text().split("## 広告ファイルの制作と公開前の点検", 1)[1].split("```")[1]
        for part in ("初回から", "uuid4().hex", "Path(path).read_bytes()", "embed=True", "Markdown画像行", "別名"):
            self.assertIn(part, prompt)

    def test_short_entry_recovers_when_the_reference_cannot_be_loaded(self):
        prompt = (ROOT / "README.md").read_text().split("## 広告ファイルの制作と公開前の点検", 1)[1].split("```")[1]
        for part in ("取得できなければ", "直接描画", "専用の紙面検査は未完了", "原文だけで終えません"):
            self.assertIn(part, prompt)
