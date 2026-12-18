"""The clue, localized input targets and route driver must agree."""
import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[3]
for d in ('lib','saturn/tools','saturn/harness','saturn/subs'):
    sys.path.insert(0,str(ROOT/d))
import satkeys,satjourney

class NapoleonPasswordTests(unittest.TestCase):
    def test_both_banks_accept_the_spanish_completions_within_the_keyboard(self):
        rows=list(satkeys.puzzle_records())
        for bank in ('SAT_027_B060','SAT_028_B070'):
            targets={satkeys.halfwidth(text):record for name,entry,record,text in rows if name==bank}
            for answer in ('TERMINADO','REINADO','REVOLUCION','TERMINO','REINO'):
                with self.subTest(bank=bank,answer=answer):
                    self.assertIn(answer,targets)
                    text=satkeys.effective(targets[answer])
                    self.assertEqual(text,satkeys.fullwidth(answer))
                    self.assertLessEqual(len(answer),satkeys.PUZZLE_MAXLEN_NEW)
                    self.assertEqual(satkeys.key_codes(satkeys.fw_bytes(text)),bytes(satkeys.code_of(ch)for ch in answer))

    def test_gaudi_highlights_the_words_needed_by_the_password_prompts(self):
        spec=json.loads((ROOT/'saturn/translation/SAT_025_B040.json').read_text())
        texts={r['off']:satkeys.effective(r)for r in spec['strings']}
        self.assertIn('La Revolución ha￥＠赤terminado＠緑',texts[24930])
        self.assertIn('＠赤reinado＠緑 de los Cien Días',texts[25064])
        for bank in ('SAT_027_B060.json','SAT_028_B070.json'):
            texts=[satkeys.effective(r)for r in json.loads((ROOT/'saturn/translation'/bank).read_text())['strings']]
            self.assertIn('＠赤La Revolución ha...＠白',texts)
            self.assertIn('＠赤El... de los Cien Días.＠白',texts)
            self.assertFalse(any('@REIGN@'in t or '＠赤OVER' in t or '＠赤REIGN.'in t for t in texts))

    def test_route_driver_uses_the_last_question_after_a_retry(self):
        revolution={'rows':['La Revolución ha...']}
        reign={'rows':['El... de los Cien Días.']}
        self.assertEqual(satjourney.napoleon_answer([reign,revolution]),'TERMINADO')
        self.assertEqual(satjourney.napoleon_answer([revolution,reign]),'REINADO')
        self.assertEqual(satjourney.napoleon_answer([{'rows':['The revolution is?']}]),'OVER')
        self.assertEqual(satjourney.napoleon_answer([{'rows':['The Hundred Days?']}]),'REIGN')
