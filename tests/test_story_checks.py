"""Both editions call the same eleven story checks."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def slugs(name, heading=None):
    text = (ROOT / name).read_text(encoding="utf-8")
    if heading:
        text = text.split(heading)[1].split("\n## ")[0]
    return re.findall(r"/main/skills/([a-z0-9-]+)/SKILL\.md", text)


class StoryChecks(unittest.TestCase):
    def test_editions_and_link_list_agree(self):
        ja = slugs("SKILL.md", "\n### 物語まわりの点検（自動で当てる）\n")
        en = slugs("SKILL.en.md", "\n### Story checks (applied without being asked)\n")
        self.assertEqual(len(ja), 11)
        self.assertEqual(ja, en)
        links = slugs("SKILL_LINKS.md")
        for slug in ja:
            self.assertEqual(links.count(slug), 1, slug)


if __name__ == "__main__":
    unittest.main()
