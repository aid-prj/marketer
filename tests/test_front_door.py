"""Check front-door wiring and the real copy handler with a substitute clipboard.

Run with python3 -m unittest discover -s tests. Node is optional for the
clipboard test. These checks do not measure the quality of a chat response.
"""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = "https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/"


class FirstRun(HTMLParser):
    def __init__(self):
        super().__init__()
        self.part = None
        self.text = ""
        self.program = ""
        self.feed((ROOT / "first-run.html").read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        if tag == "textarea" and props.get("id") == "first-run-text":
            self.part = "text"
        if tag == "script" and props.get("type") != "application/json":
            self.part = "program"

    def handle_endtag(self, tag):
        if tag in ("textarea", "script"):
            self.part = None

    def handle_data(self, data):
        if self.part:
            setattr(self, self.part, getattr(self, self.part) + data)


class FrontDoorTest(unittest.TestCase):
    def test_run_evidence_link_reaches_copied_prompt_and_both_editions(self):
        prompt = FirstRun().text
        self.assertIn("https://raw.githubusercontent.com/aid-prj/marketer/main/SKILL.md", prompt)
        for name in ("SKILL.md", "SKILL.en.md"):
            page = (ROOT / name).read_text(encoding="utf-8")
            router_path = "/docs/Marketer_Problem_Spectrum_Chain_Router_v6.md"
            match = re.search(re.escape(LIBRARY) + r"([^\s)]+)" + re.escape(router_path), page)
            self.assertIsNotNone(match)
            evidence = LIBRARY + match.group(1) + "/docs/run-evidence.md"
            self.assertIn(evidence, prompt)
            self.assertIn(evidence, page[:match.start()])

    def test_language_routes_have_distinct_destinations(self):
        links = (ROOT / "SKILL_LINKS.md").read_text(encoding="utf-8")
        variants = re.findall(r"^- (SK-W\d+)-(JE|EN):[^\n]+\n +"
                              + re.escape(LIBRARY) + r"[^\n]+/skills/([^/]+)/SKILL.md", links, re.M)
        self.assertTrue(variants)
        # Look up the approved Japanese-source routes explicitly. Legacy JE
        # codes remain searchable even where the new name has a different suffix.
        japanese_source = {
            "SK-W05": "article-outline-ja-to-en",
            "SK-W08": "x-single-posts-ja-to-en",
            "SK-W11": "substack-post-ja-to-en",
            "SK-W13": "line-editing-ja-to-en",
            "SK-W14": "fact-checking-ja-to-en",
            "SK-W15": "note-and-x-seo-writing-ja",
            "SK-W19": "framework-explainer-ja-to-en",
        }
        by_job = {}
        for job, language, folder in variants:
            if language == "JE":
                self.assertEqual(folder, japanese_source[job], (job, folder))
            else:
                self.assertTrue(folder.endswith("-" + language.lower()), (job, folder))
            by_job.setdefault(job, {})[language] = folder
        self.assertEqual(set(by_job), set(japanese_source))
        for job, folders in by_job.items():
            self.assertEqual(set(folders), {"JE", "EN"}, job)
            self.assertNotEqual(folders["JE"], folders["EN"], job)

    def test_front_door_aliases_and_current_routes(self):
        for filename, name in (("SKILL.md", "aid-marketer"), ("SKILL.en.md", "aid-marketer-en")):
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn("\nname: " + name + "\n", page)
            self.assertIn(LIBRARY + "main/skills/marketing-problem-triage/SKILL.md", page)
            self.assertNotRegex(page, r"skills/(?:<ID>|〈ID〉|FW-[A-Z0-9-]+)/SKILL\.md")
        for filename in ("SKILL.md", "SKILL.en.md", "SKILL_LINKS.md", "README.md"):
            page = (ROOT / filename).read_text(encoding="utf-8")
            for term in ("FW-JO-027", "marketing-problem-triage", "skills-index.json",
                         "LEGACY_ID_MAP.csv", "redirect_to", "aid-marketer-en"):
                self.assertIn(term, page, (filename, term))
        links = (ROOT / "SKILL_LINKS.md").read_text(encoding="utf-8")
        for code, skill in (("FW-JO-001", "perception-flow-model"),
                            ("FW-BR-001", "brand-holotype-model"),
                            ("FW-EXP-008", "brand-lift-study-design"),
                            ("FW-DIA-010", "marketing-reality-check")):
            self.assertRegex(links, rf"(?m)^- {code}:[^\n]+\n +"
                             + re.escape(LIBRARY + "main/skills/" + skill + "/SKILL.md") + "$")
        helper = (ROOT / "references/marketing-reality-check.md").read_text(encoding="utf-8")
        self.assertIn("\nname: marketing-proposal-reality-check\n", helper)
        self.assertIn(LIBRARY + "main/skills/marketing-reality-check/SKILL.md", helper)

    def test_opening_and_sheet_delivery_survive_copy(self):
        english = (ROOT / "SKILL.en.md").read_text(encoding="utf-8")
        japanese = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for page, question, required in (
            (english, "What problem do you want to solve?",
             ("already answered", "urgent", "Do not ask for identity", "Never infer capabilities",
              "about 16", "about 3 taglines", "about 3 visual directions", "explicit authority")),
            (japanese, "解決したい困りごとは何ですか",
             ("すでに答えた", "緊急時", "機能を推測しません", "約16案", "約3案", "明示の許可")),
            (FirstRun().text, "解決したい困りごとは何ですか",
             ("回答済み", "緊急時", "機能を推測しません", "約16案", "約3案", "明示の許可")),
        ):
            with self.subTest(question=question, length=len(page)):
                instructions = re.split(r"^(?:版|Version):", page, flags=re.M)[0]
                self.assertEqual(instructions.count(question), 1)
                for term in (*required, "PNG", "HTML", "A4",
                             "python3 scripts/render_chat_sheet.py sheet.json sheet.png"):
                    self.assertIn(term, page)
                for obsolete in ("five or six frameworks", "五つか六つ", "ask for the town",
                                 "Between skills you stop", "スキルの合間では必ず止まって",
                                 "japanese-x-channel", "x-hook-and-post-scorer-ja",
                                 "note-article-to-x-posts-ja", "x-post-openings-and-scoring-ja"):
                    self.assertNotIn(obsolete, page)

    def test_checks_are_available_even_before_long_reference_sections(self):
        for name, terms in (
            ("SKILL.md", ("ボタン", "提供物", "追加の質問", "実例写真", "未表示理由")),
            ("SKILL.en.md", ("button", "materials", "extra question", "Reference photos", "missing picture")),
            ("first-run.html", ("ボタン", "提供物", "追加の質問", "実例写真", "未表示理由")),
        ):
            source = FirstRun().text if name.endswith(".html") else (ROOT / name).read_text(encoding="utf-8")
            for term in terms:
                with self.subTest(source=name, term=term):
                    self.assertIn(term, source.split("\n## ", 1)[0][:2200])

    def test_product_evidence_and_outgoing_message_check_in_all_entry_points(self):
        for name in ("SKILL.md", "SKILL.en.md", "first-run.html"):
            page = FirstRun().text if name.endswith(".html") else (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertIn(LIBRARY + "main/scripts/chat_reply.py", page)
                for term in ("python3 scripts/chat_reply.py record.json", "--images", "--reply reply.md"):
                    self.assertIn(term, page)
                for term in (("acceptance and destination", "13A") if name == "SKILL.en.md"
                             else ("受付の事実と窓口", "13A")):
                    self.assertIn(term, page)
                opening = page.split("\n## ", 1)[0]
                for term in (("supplied", "going forward", "outside code", "pending approval")
                             if name == "SKILL.en.md" else
                             ("本人が明言した事実", "その時点から", "コードで囲みません", "承認待ち")):
                    self.assertIn(term.lower(), opening.lower())

    def test_layout_handoff_keeps_scope_in_both_editions_and_copy(self):
        for page, rule in ((FirstRun().text, "注釈を隠しても"),
                           ((ROOT / "SKILL.md").read_text(encoding="utf-8"), "注釈を隠しても"),
                           ((ROOT / "SKILL.en.md").read_text(encoding="utf-8"), "all caveats hidden")):
            self.assertIn(rule, page.split("\n## ", 1)[0])

    def test_render_on_answer_and_keep_partial_delivery_separate(self):
        for page, cue, scope in (
            (FirstRun().text, "コード実行機能", "操作する位置"),
            ((ROOT / "SKILL.md").read_text(encoding="utf-8"), "コード実行機能", "操作する位置"),
            ((ROOT / "SKILL.en.md").read_text(encoding="utf-8"), "invoke the code tool", "precise location"),
        ):
            opening = page.split("\n## ", 1)[0]
            self.assertIn("Offline PNG renderer", opening)
            for term in (cue, scope):
                self.assertIn(term, opening)
            for term in ("--claims-only", "--available", "--images", "--reply"):
                self.assertIn(term, page)

    def test_copyable_starts_include_direct_access_to_sheet_steps(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        starts = readme.split("## How to use it", 1)[1].split("```")[1:4:2]
        self.assertEqual(len(starts), 2)
        for prompt in (*starts, FirstRun().text):
            for path in ("docs/run-evidence.md", "docs/Marketer_Problem_Spectrum_Chain_Router_v6.md",
                         "skills/ficc-strategy-quadrant/SKILL.md", "skills/brand-holotype-model/SKILL.md",
                         "skills/perception-flow-model/SKILL.md"):
                self.assertIn(LIBRARY + "main/" + path, prompt)
        for prompt in starts:
            self.assertIn("Offline PNG renderer", prompt)
        self.assertIn("Count the heading", starts[0])
        self.assertIn("見出しも含めて一つ", starts[1])
        self.assertIn("見出しも含めて一つ", FirstRun().text)
        self.assertIn("inline picture", starts[0])
        self.assertIn("記入済みの画像", starts[1])
        for page in (FirstRun().text, (ROOT / "SKILL.md").read_text(encoding="utf-8"),
                     (ROOT / "SKILL.en.md").read_text(encoding="utf-8")):
            self.assertIn("IPython.display.Image", page)

    def test_recovery_is_in_each_prompt(self):
        starts = (ROOT / "README.md").read_text(encoding="utf-8").split(
            "## How to use it", 1)[1].split("```")[1:4:2]
        pages = [(ROOT / name).read_text(encoding="utf-8") for name in ("SKILL.md", "SKILL.en.md")]
        for prompt in (*starts, *pages, FirstRun().text):
            self.assertIn("Recover a missing picture", prompt)
            self.assertIn("IPython.display.Image", prompt)
            self.assertTrue("利用者に結果が見える" in prompt or "visible to the user" in prompt)

    def test_strategy_and_picture_steps_reach_the_actual_starts(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        starts = readme.split("## How to use it", 1)[1].split("```")[1:4:2]
        for prompt in (*starts, FirstRun().text):
            self.assertLess(prompt.index("strategic-syntax-model/"), prompt.index("ficc-strategy-quadrant/"))
            self.assertLess(prompt.index("brand-holotype-model/"), prompt.index("perception-flow-model/"))
            self.assertIn("--draft draft.md", prompt)
            self.assertIn("display_sheet(path)", prompt)
            self.assertIn("embed=True", prompt)
            self.assertTrue("回答済みです" in prompt or "counts as answered" in prompt)
        for name, order in (("SKILL.md", "市場 → 対象 → ベネフィット → ブランド定義 → 認識の流れ"),
                            ("SKILL.en.md", "market → target → benefit → Brand Holotype Model → Perception Flow Model")):
            page = (ROOT / name).read_text(encoding="utf-8")
            for term in ("音部大輔", "Ver.4.0", "perception-flow-model-three-stage-verification/", order):
                self.assertIn(term, page)
            self.assertNotIn("infer a working problem", page)
            self.assertNotIn("最初の問いには、受け取った内容から自分で答えます", page)

    def test_render_instructions_match_across_editions(self):
        for name in ("SKILL.md", "SKILL.en.md"):
            page = (ROOT / name).read_text(encoding="utf-8")
            for skill in ("brand-holotype-model", "perception-flow-model"):
                self.assertIn("python3 skills/" + skill + "/template/render_sheet.py", page)
            self.assertIn(LIBRARY + "main/scripts/render_chat_sheet.py", page)
            for key in ("title", "fields", "source", "reason", "rejected", "impact"):
                self.assertIn(f"`{key}`", page)
            self.assertRegex(page, r"!\[[^\]]+\]\(sandbox:/mnt/data/sheet\.png\)")

    @unittest.skipUnless(shutil.which("node"), "Node is needed to exercise the copy handler")
    def test_copy_result_matches_actual_write(self):
        page = FirstRun()
        script = """
const assert = require('node:assert/strict');
const vm = require('node:vm');
const {program, text} = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
async function run(mode) {
  const result = {};
  let selected = false;
  let written = null;
  const area = {value: text, select() { selected = true; }};
  const document = {
    getElementById(id) {
      if (id === 'first-run-text') return area;
      if (id === 'copy-result') return result;
      if (id === 'page-theme') return {textContent: 'null'};
      throw Error(id);
    },
    execCommand(action) {
      assert.equal(action, 'copy');
      if (mode === 'legacy-ok') written = area.value;
      return mode === 'legacy-ok';
    }
  };
  const navigator = mode.startsWith('legacy') ? {} : {clipboard: {
    writeText(value) {
      if (mode === 'denied') return Promise.reject(Error('denied'));
      if (mode === 'throws') throw Error('unavailable');
      written = value;
      return Promise.resolve();
    }
  }};
  const env = {document, navigator};
  vm.runInNewContext(program, env);
  env.copyText();
  await new Promise(resolve => setImmediate(resolve));
  assert(selected);
  assert(text.length > 0);
  if (mode === 'ok' || mode === 'legacy-ok') {
    assert.equal(written, text);
    assert.match(result.textContent, /コピーしました/);
  } else {
    assert.equal(written, null);
    assert.match(result.textContent, /手動/);
  }
}
Promise.all(['ok','denied','throws','legacy-ok','legacy-failed'].map(run))
  .catch(error => { console.error(error); process.exitCode = 1; });
"""
        subprocess.run(["node", "-e", script], check=True, input=json.dumps(
            {"text": page.text, "program": page.program}), text=True, timeout=10)


if __name__ == "__main__":
    unittest.main()
