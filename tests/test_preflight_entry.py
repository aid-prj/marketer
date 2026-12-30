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
