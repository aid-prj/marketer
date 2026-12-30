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
        by_job = {}
        for job, language, folder in variants:
            self.assertTrue(folder.endswith("-" + language.lower()), (job, folder))
            by_job.setdefault(job, {})[language] = folder
        for job, folders in by_job.items():
            self.assertEqual(set(folders), {"JE", "EN"}, job)
            self.assertNotEqual(folders["JE"], folders["EN"], job)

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
