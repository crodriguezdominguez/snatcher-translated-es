"""Coverage and native-engine boundaries for the shared subtitle overlay."""
import glob
import json
from pathlib import Path
import struct
import sys
import unittest

ROOT=Path(__file__).resolve().parents[3]
for d in ('lib','saturn/tools','saturn/harness','saturn/subs'):
    sys.path.insert(0,str(ROOT/d))
import satpair
import satsubs
import satoverlay

class OverlayTests(unittest.TestCase):
    def test_every_enabled_caption_keeps_its_complete_text_and_speaker(self):
        count=0
        for path in (ROOT/'saturn/translation').glob('subs_*.json'):
            spec=json.loads(path.read_text())
            for cue in spec['cues']:
                if not cue.get('enabled',True):continue
                with self.subTest(file=path.name,cue=cue['id']):
                    rows=satoverlay.caption_rows(cue,spec['scene']=='INTRO')
                    name=cue.get('label',cue.get('speaker',''))or''
                    name=satoverlay.ALIASES.get(name,name)
                    expected=(name+': 'if name else'')+' '.join(cue['en'].split())
                    self.assertEqual(' '.join(rows),expected)
                    self.assertLessEqual(len(rows),3)
                    self.assertTrue(all(len(r)<=40 if spec['scene']=='INTRO'else len(r)<=38 for r in rows))
                    count+=1
        self.assertEqual(count,2064)

    def test_preoutlined_glyphs_preserve_accents_and_never_erase_ink(self):
        for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789áéíóúüñÁÉÍÓÚÜÑ¿¡:.,!? ':
            with self.subTest(char=ch):
                tile=satoverlay.glyph_tile(ch)
                self.assertEqual(len(tile),56)
                actual=[[n for byte in tile[4*y:4*y+4]for n in (byte>>4,byte&15)]for y in range(14)]
                source=satpair.letter(ch)
                for y in range(14):
                    for x in range(7):
                        self.assertEqual(actual[y][x+1]==2,bool(source[y]&(0x40>>x)))
                self.assertTrue(all(n in (0,1,2)for row in actual for n in row))
        self.assertFalse(any(satoverlay.glyph_tile(' ')))

    def test_every_compiled_bank_is_bounded_and_roundtrips_its_caption_characters(self):
        exe=(ROOT/'patched/saturn/MAIN_L.BIN').read_bytes()
        layout=json.loads((ROOT/'work/saturn/build/subs_layout.json').read_text())
        count=0
        for bank,entry in layout['scenes'].items():
            spec=json.loads((ROOT/'saturn/translation'/f"subs_{entry['cue_file']}.json").read_text())
            blob,report=satoverlay.build_blob(spec,exe,entry['blob'])
            self.assertLessEqual(entry['blob']+len(blob),satsubs.WINDOW_END)
            draw=struct.unpack_from('>I',blob,28)[0]
            self.assertGreater(draw,entry['blob']+32)
            self.assertLess(draw,entry['blob']+32+report['code'])
            cues=[c for c in spec['cues']if c.get('enabled',True)]
            for i,cue in enumerate(cues):
                with self.subTest(bank=bank,cue=cue['id']):
                    rec=struct.unpack_from('>HHIIIIIII',blob,report['cues_addr']-entry['blob']+32*i)
                    text_at=rec[5]-entry['blob'];end=blob.index(0,text_at)
                    rows=''.join(report['alphabet'][c]for c in blob[text_at:end]).split('\n')
                    self.assertEqual(rows,satoverlay.caption_rows(cue,spec['scene']=='INTRO'))
                    self.assertEqual(rec[3:5],(cue['b0'],cue['b1']))
                    self.assertEqual(rec[1],satsubs.hold_frames(cue['en']))
                    self.assertEqual(rec[7],14*len(rows))
                    count+=1
        self.assertEqual(count,2064)

    def test_overlay_preserves_native_calls_and_portrait_loading(self):
        exe=(ROOT/'patched/saturn/MAIN_L.BIN').read_bytes()
        word=lambda a:struct.unpack_from('>I',exe,a-satsubs.MAIN_BASE)[0]
        self.assertNotEqual(word(satsubs.HOOK_POOL),satsubs.RENDER)
        self.assertIn(f"0x{satsubs.RENDER:08X}",satoverlay.stub_asm(0))
        self.assertIn(f"0x{satoverlay.NATIVE_DRAW:08X}",satoverlay.draw_stub_asm(0))
        self.assertEqual(word(satsubs.FACE_POOL),satsubs.FACE_TARGET)
        self.assertNotEqual(word(satoverlay.DRAW_POOL),satoverlay.NATIVE_DRAW)

    def test_compacted_font_preserves_every_retained_native_glyph(self):
        import satfont,fontwatch
        original=satfont.load_font()
        original_table=satfont.table()
        _,font=fontwatch.expected_font(str(ROOT/'patched/saturn/Snatcher (Japan).cue'))
        table=satfont.table((ROOT/'patched/saturn/MAIN_L.BIN').read_bytes())
        pairs=json.loads((ROOT/'work/saturn/pair_table_sat.json').read_text())
        pair_codes={satfont.code_to_sjis(code) for slot,code in pairs.values()}
        count=0
        for code,old in original_table.items():
            if code in pair_codes or not table.get(code):continue
            with self.subTest(sjis=hex(code)):
                self.assertEqual(satfont.cell_rows(original,old),satfont.cell_rows(font,table[code]))
            count+=1
        self.assertGreaterEqual(count,380)
        self.assertFalse(any(satfont.cell_rows(font,0)))

    def test_atlas_does_not_overlap_font_or_native_window_graphics(self):
        import fontwatch
        base,font=fontwatch.expected_font(str(ROOT/'patched/saturn/Snatcher (Japan).cue'))
        self.assertGreaterEqual(satoverlay.ATLAS,0x25C00000+base+len(font))
        self.assertLessEqual(satoverlay.ATLAS+satoverlay.ATLAS_BYTES,satoverlay.CLUT)
        self.assertLessEqual(satoverlay.CLUT+32,0x25C15000)
