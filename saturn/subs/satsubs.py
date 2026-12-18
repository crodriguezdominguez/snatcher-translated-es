"""Compile independent subtitles for Saturn voice-only dialogue and cinematics.

The shared overlay in satoverlay.py is used for every enabled subtitle cue.
Preparation runs before VBlank; a second hook appends a transparent caption
after the native VDP1 command builder, preserving its reused command bytes.
Native dialogue cells, portrait positions, mouths, menus and box animation
are left to the original game. No face-loading hook is installed.

Each bank retains the SUBS header and 32-byte timing records; +16 is the
selected cue. Header +12 points to a private 320x42 4-bpp bitmap; +24 is
layout 3; +28 is the append routine. A cue contains compact character indices (+16), line-centering offsets (+20),
height (+24) and bottom y (+28). Header +20 points to pre-outlined glyph tiles.
These replace the old face/list fields; glyph copies have bounded CPU cost.
The bitmap uses the reserved tail of the compacted font allocation, strictly
before native CLUTs at 0x25C15000 and UI graphics, and has a black outline.

The footer and satlong marker still reside at the bank region's end.
Scripts and audio byte windows are preserved. Diagnostic portrait helpers
below remain available for examining older builds; the overlay does not
call them.

    python saturn/subs/satsubs.py --all
"""
import os, sys, json, struct
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
WORK = os.path.join(ROOT, "work")
sys.path[:0] = [os.path.join(ROOT, d) for d in ('lib', 'lib/asr', 'ps1/tools', 'ps1/subs', 'ps1/harness', 'pce/tools', 'saturn/tools', 'saturn/harness', 'saturn/subs')]

import satdata, satfont
from sh2s import Asm
from satapply import SatPairFont
from gen_subs import SAT_TABLE

OUT = os.path.join(ROOT, "patched", "saturn")
DATA_OUT = os.path.join(OUT, "DATA.BIN")
MAIN_OUT = os.path.join(OUT, "MAIN_L.BIN")
BUILD = os.path.join(WORK, "saturn", "build")
MAIN_BASE = 0x060B0000
SECTOR = 2048

STR_BASE = 0x002E8000             # the string region's load address; the bank window ends at the
WINDOW_END = 0x002F8000           # bytecode (0x2F8000): region + blob must stay under 64 KB
MAGIC = 0x53554253                # 'SUBS' - the blob's first word
FOOT_MAGIC = 0x53554246           # 'SUBF' - the footer {magic, blob offset} before the region's tail
LENVAR_DEFAULT = None             # satlong's `lenvar` (the region length the loader stub records): read from its stub at build time
STUB_ROOM = 256                   # the stub is allocated in the exec hole through satexec's ledger
                                  # (after satnames and satlong): its address is decided at build time
LAYOUT_JSON = os.path.join(WORK, "saturn", "build", "subs_layout.json")   # per scene: the blob's address; the blobptr word
HOOK_POOL = 0x060B563C            # the frame wait's pool word = the renderer
RENDER = 0x060B4970
CTX = 0x060F24B0
CELLS = CTX + 0x3FA
RECS = 0x060E5358
BOX_LIST = 0x060E5350
BAND_LIST = 0x060E5778
OBJ0_LIST = 0x060F2CF8            # object 0 + 24
OBJ0_PRIO = 0x060F2CE1            # object 0 + 1: its draw priority (0..31; the VDP1 list builder 0x060B3838
                                  #   draws the buckets from 0 up, a bucket's first object last - object 0 at 31 tops all)
BAND_FLAG = 0x060F2A08
BOX_Y = 0x060F2CEC
BOX_WAIT = CTX + 0xB74
MENU_LIVE = 0x060F28A7
SCENE_VAR = CTX + 0x54A
VOICE_SEC, VOICE_KEY, VOICE_DEC = 0x060EA2C2, 0x060EA2C4, 0x060EA2BC
VOICE_TABLE, VOICE_TABLE_N = 0x060EB5A8, 1040   # the exec's voice table (satcat.py): 12 B per line
REEL_NO, REEL_PLAYING, REEL_POS = 0x060EFE6A, 0x060EFE64, 0x060EFF0C   # the SDAIF stream player (gen_subs.py)
REEL_TAG = 0xFFFF                 # a cue's sector field: a reel cue, its key = the stream number
ROWBREAK = 0x818F
COLOUR_CODE = 0x8100              # 0x8101..0x8107 in a text: the colour of the cells that follow
BLANK = 0x889E
COL0, COLS, ROWS = 6, 14, 3
ROW0 = 1                          # band text in cell rows 1-3: the PS1's block sits one row below the band's top, centred on the portrait (rows 0-2 left the face's bottom quarter bare, 2026-09-15)
assert ROW0 + ROWS <= 4
BAND_CELL0 = CELLS + 80 * ROW0 + 4 * COL0
PLAIN_COLS, PLAIN_ROWS = 18, 4    # the plain box: the writer's row limit is the whole grid
NREC = ROWS * COLS                # cell records in our band list
BP_OFF = 8 + 12 * NREC + 6 * 12   # the 80-cell band list (plain-in-band) follows the 42-cell one in the blob
NREC_PLAIN = 80
CUE_SIZE = 32
VDP1_VRAM = 0x25C00000            # cache-through; a column's slot = CMDSRCA base (obj+28) * 8 from here
SIG_OFF = 0x800                   # facechunks.SIG_OFF: the 16 signature bytes into a portrait slot
BAND_STATE = CTX + 0x558          # 2 while the band is up (0x060B4AE0 zeroes it at the close)
BOX_X = 0x060F2CE8
FRAME_PICK = 0x060B6F20           # (layer 10, picture 20 = the box frame, 21 = the band): builds the job on its stack
FRAME_JOB = 0x060B6924            # its body on a job {u16 layer, u16 picture, u16 1, u16 0} - the payload's is in the blob
PIECES = RECS + 12 * 80           # the 8 box pieces after the 80 cell records in the box list
VOICE_ID = CTX + 0x560            # the live voice id (0x700 + line), what the room script's op 0x59 keys on
OBJ_BASE0 = CTX + 0x830 + 76       # face column c: base cel 1+3c, eyes 2+3c, mouth 3+3c (76 B objects)
OBJ_MOUTH0 = CTX + 0x830 + 76 * 3  # the mouth cel carries the column's voice-id list at +60..+76
FACE_X, FACE_AWAY = 24, 400        # the band's clean window is at x=24; the others go off screen
HIDE_DX = 512                      # extras: a column hidden under its own replacement sprite sits at x + HIDE_DX for the frame
EX_LAST = 0x28                     # extras: the last object it tracks (op 0x05 sprites = handle + 12; the band ones seen: 15..32)
FACE_COL_PITCH = 96                # a column's native x = FACE_X + 96 * col (op 0x21, 0x060B6CF4..6D00)
FACE_SLOT0 = 0x25C60000            # VDP1 face slots 4-7 (0x060E4C24[4..7]: 0x25C60000/65000/6A000/70000, 0x5000 each)
FL_MISSES = 30                     # frames face_left finds no column for the voice id before it restores the native layout
QHOLD_MAX = 15                     # frames a band card waits for its speaker's column to carry the voice id (the PS1's QHOLD)
LINGER = 60                        # (#50) frames the open plain box waits for the next line
MIN_HOLD, MAX_HOLD = 60, 180       # frames a card stays up from the frame it went up, its line over or not (a following cue replaces it):
READ_CPS = 20                      #   its reading time at READ_CPS characters a second, within MIN_HOLD..MAX_HOLD (hold_frames)
REEL_PARK = 8                      # frames the reel's file position stays put before the reel counts as over (the PS1's PARK_FRAMES)
FACE_POOL = 0x060B6D60             # op 0x21's pool word for the call right after its x write (0x060B6D14):
FACE_TARGET = 0x060DBBF8           #   retargeted to FACE_STUB_ASM, which parks a cued line's column at FACE_AWAY
FACE_SLOTS = [0x25C19000, 0x25C30000, 0x25C40000, 0x25C50000, 0x25C60000,
              0x25C65000, 0x25C6A000, 0x25C70000, 0x25C80000]      # exec table 0x060E4C24: VDP1 sprite slots
FACE_BUFS = [0x202C8000 + 0x4000 * i for i in range(9)]            # exec table 0x060E4C00: structure buffers
SLOT_TAB, BUF_TAB = 0x060E4C24, 0x060E4C00
SCENES = {f"B{i:02X}0": (21 + i, i) for i in range(39)}   # name -> (chunk, ctx+0x54A value)
# The opening (subs_INTRO.json, gen_intro.py) has no bank of its own: B000 (chunk 21, scene 0) is
# in RAM from the title to B010's load, the frame wait (and so the renderer hook) runs every frame
# and object 0 sits parked on the box list - the plain box's gate. Its blob rides in B000's region.
SCENES["INTRO"] = (21, 0)

def stub_asm(lenvar):
    from satoverlay import stub_asm as overlay_stub
    return overlay_stub(lenvar)


def hold_frames(text):
    """The frames a card of `text` stays up at least (the payload's holdtab byte)."""
    return max(MIN_HOLD, min(MAX_HOLD, -(-len(text) * 60 // READ_CPS)))


def payload_asm(BLOB):
    from satoverlay import payload_asm as overlay_payload
    exe = open(MAIN_OUT, "rb").read()
    font_base = 0
    manifest = json.load(open(LAYOUT_JSON))
    entry = next(v for v in manifest["scenes"].values() if v["blob"] == BLOB)
    bitmap = entry["bitmap"]
    constants = f"equ bitmap={bitmap}\nequ bitmap_pad={bitmap-160}\nequ font_tiles={entry['font']}\n"
    return constants + overlay_payload(BLOB, font_base)


def shown_x(x):
    """A cel's or sprite's x as the layout meant it: `extras` hides a column under its own
    replacement sprite (and a stray band sprite under a card) for the frame at x + HIDE_DX -
    the harnesses read the RAM after the payload, so such a column still counts where it was."""
    x = x - 0x10000 if x >= 0x8000 else x
    return x - HIDE_DX if HIDE_DX <= x < 2 * HIDE_DX else x


def band_sprite_off(sx, sy, owner, cols):
    """A live object past the nine cels drawn where no face is (the harnesses' SPRITE-OFF-WINDOW):
    sx/sy its raw x/y, owner its `exown` byte (column + 1, 0 = none), cols the three base cels
    as (act, raw x, y). Hidden (x + HIDE_DX) or away (>= FACE_AWAY) is fine; an owned sprite must
    sit within 48 of its column's x; a sprite nobody owns must not stand on the band row (y 160)
    in the text area (x 90..399) - `extras` hides those under a band card."""
    sx = sx - 0x10000 if sx >= 0x8000 else sx
    if HIDE_DX <= sx < 2 * HIDE_DX or sx >= FACE_AWAY:
        return False
    if owner and owner <= 3:
        act, cx, cy = cols[owner - 1]
        return act == 1 and abs(sx - shown_x(cx)) >= 48
    return sy == 160 and 90 <= sx < FACE_AWAY


WIDE_COLS = 20                      # no portrait (plain-in-band, the plain box): the box's whole row


def wide_cells(row):
    """Cells a row takes, the pair font's way: ASCII runs in pairs (an odd run padded),
    anything else one cell (satglyphs.pairs_of)."""
    from satglyphs import is_pair_char

    n, run = 0, 0
    for ch in row + "\0":
        if ch != "\0" and is_pair_char(ch):
            run += 1
        else:
            n += (run + 1) // 2 + (ch != "\0")
            run = 0
    return n


def wide_rows(c):
    """The card re-wrapped at the box's full 20 cells, for the layouts with no portrait
    (Luiz, 2026-09-30: "we are always limiting the number of characters per line even
    when no portrait is being shown"); None when it comes out the same as the band
    rows or does not fit their row count. Greedy on the band rows' words, so a hand
    split inside `rows` still decides the text."""
    rows = c.get("rows") or []
    words = " ".join(rows).split()
    out, cur = [], ""
    for w in words:
        cand = (cur + " " + w) if cur else w
        if wide_cells(cand) <= WIDE_COLS:
            cur = cand
        else:
            if cur:
                out.append(cur)
            cur = w
            if wide_cells(cur) > WIDE_COLS:
                return None
    if cur:
        out.append(cur)
    if not out or out == rows or len(out) > len(rows):
        return None
    return out


def encode_text(pf, rows, name=None, colour=7, cols=COLS, nrows=ROWS):
    """Card rows -> the SJIS cell codes (u16 BE), 0x818F between rows, 0 at the end.
    With `name`: the nameplate first, in `colour` (a 0x810c code before it, 0x8107
    = white back after), then a row break and the rows."""
    out = bytearray()
    if name:
        out += struct.pack(">H", COLOUR_CODE | colour)
        codes = pf.encode(name)
        for i in range(0, len(codes), 2):
            out += struct.pack(">H", satfont.code_to_sjis((codes[i] << 8) | codes[i + 1]))
        out += struct.pack(">HH", COLOUR_CODE | 7, ROWBREAK)
    codes = pf.encode("￥".join(rows))
    for i in range(0, len(codes), 2):
        out += struct.pack(">H", satfont.code_to_sjis((codes[i] << 8) | codes[i + 1]))
    assert all(len(pf.encode(r)) // 2 <= cols for r in rows), (rows, cols)
    assert len(rows) + (1 if name else 0) <= nrows, (rows, name)
    return bytes(out) + b"\0\0"


def face_words(face):
    """A cue's `face` [slot, buffer index, palette byte] -> (structure buffer address,
    CMDSRCA base << 16 | palette). Both tables are exec constants (`check_face_tables`)."""
    if not face:
        return 0, 0
    slot, bufi, pal = face
    return FACE_BUFS[bufi], ((FACE_SLOTS[slot] - 0x25C00000) >> 3 << 16) | (pal & 0xFF)


def check_face_tables(exe):
    """The two tables the room script's op 0x21 reads are where FACE_SLOTS/FACE_BUFS say."""
    for addr, want in ((SLOT_TAB, FACE_SLOTS), (BUF_TAB, FACE_BUFS)):
        got = list(struct.unpack_from(">9I", exe, addr - MAIN_BASE))
        assert got == want, f"face table {addr:#x}: {[hex(g) for g in got]}"


def pairs_used():
    """Every letter pair the subtitle cards draw (satglyphs' ranking hook,
    2026-09-16): until then the cues were not in the slot ranking, and
    Randam's spelled name in B130 (`H-A-J-I-L-E`: the pairs `J-`, `L-`) fell
    back to fullwidth letters with a `?` for the hyphen (no fullwidth
    hyphen in the codec) - Luiz's MiSTer report."""
    import glob
    import satglyphs
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, "saturn", "translation", "subs_*.json"))):
        spec = json.load(open(path, encoding="utf-8"))
        for c in spec["cues"]:
            if not c.get("enabled", True):
                continue
            if c.get("label"):
                out += satglyphs.pairs_of(c["label"])
            for r in c.get("rows", []) + (wide_rows(c) or []):
                out += satglyphs.pairs_of(r)
    return out


def build_blob(spec, exe, BLOB):
    from satoverlay import build_blob as overlay_blob
    return overlay_blob(spec, exe, BLOB)


def lenvar_addr(led):
    """satlong's `lenvar` word: its stub program assembled at the ledger's satlong allocation."""
    import satlong, sh2asm
    mine = next(a for a in led["allocations"] if a["who"] == "satlong")
    helper = next(a for a in led["allocations"] if a["who"].startswith("satlong-buffer "))
    _helper_code, helper_labels = sh2asm.asm(satlong.buffer_program(), helper["start"])
    _code, labels = sh2asm.asm(satlong.stub_program(helper["start"], helper_labels["buffer"]), mine["start"])
    return labels["lenvar"]


def inject_blob(mem, scene, log=print):
    """The current build's blob into a resumed savestate's bank (the PS1's raminject): a
    bookmark keeps the blob it was made with, so a payload change would go untested on
    every resumed run. The blob goes to its (unchanged) offset behind the strings, then
    the footer and satlong's tail, and satlong's `lenvar` takes the new region length so
    the renderer stub finds it. Proven 2026-09-16 on a previous build's B010 bookmark
    (the 'SH-2 cache' wedge of the day before was the pool-literal bug). Returns the
    blob address, or None when the scene has no blob in the layout file."""
    lay = json.load(open(LAYOUT_JSON, encoding="utf-8"))
    ent = lay["scenes"].get(scene)
    if not ent:
        return None
    blob = open(os.path.join(BUILD, f"subs_{scene}.blob"), "rb").read()
    BLOB = ent["blob"]
    import satexec
    led = json.load(open(satexec.LEDGER, encoding="utf-8"))     # as written: satpack's table rewrite changes the exec's hash
    lenvar = lenvar_addr(led)
    L = mem.u32(lenvar)
    tail = mem.read(STR_BASE + L - 4, 4) if L >= 4 and mem.u16(STR_BASE + L - 4) == 0xFFFF else b""
    off = BLOB - STR_BASE
    body = blob + bytes(-len(blob) % 4) + struct.pack(">II", FOOT_MAGIC, off) + tail
    assert STR_BASE + off + len(body) <= WINDOW_END, "the new region runs past the bank window"
    mem.write(BLOB, body)
    mem.write(lenvar, struct.pack(">I", off + len(body)))
    log(f"blob for {scene} injected at {BLOB:#x} ({len(blob)} B): region {L} -> {off + len(body)} B, tail {'kept' if tail else 'none'}")
    return BLOB


def patch_exec(exe):
    """Call through native renderers and append a separate subtitle layer."""
    import satexec
    from satoverlay import DRAW_POOL, NATIVE_DRAW, draw_stub_asm
    exe=bytearray(exe);led=satexec.load_ledger(bytes(exe));lenvar=lenvar_addr(led)
    assert struct.unpack_from(">I",exe,HOOK_POOL-MAIN_BASE)[0]==RENDER
    assert struct.unpack_from(">I",exe,FACE_POOL-MAIN_BASE)[0]==FACE_TARGET
    assert struct.unpack_from(">I",exe,DRAW_POOL-MAIN_BASE)[0]==NATIVE_DRAW
    probe=Asm(satexec.HOLE_LO).assemble(stub_asm(lenvar))
    addr=satexec.alloc(led,exe,"satsubs_prepare",len(probe),align=4)
    asm=Asm(addr);stub=asm.assemble(stub_asm(lenvar));assert len(stub)==len(probe)
    exe[addr-MAIN_BASE:addr-MAIN_BASE+len(stub)]=stub
    struct.pack_into(">I",exe,HOOK_POOL-MAIN_BASE,addr)
    bp=asm.labels["blobptr"]
    import satoptmenu
    backups=[]
    for i in range(2):
        at=satoptmenu.alloc_spare(exe,132)
        exe[at-MAIN_BASE:at-MAIN_BASE+132]=bytes(4)+bytes([255])*128
        led['allocations'].append(dict(who=f'satsubs-backup-{i} (invalid-SJIS table entries)',start=at,end=at+132))
        backups.append(at)
    probe=Asm(satexec.HOLE_LO).assemble(draw_stub_asm(bp,*backups))
    draw=satexec.alloc(led,exe,"satsubs_overlay",len(probe),align=4)
    body=Asm(draw).assemble(draw_stub_asm(bp,*backups));assert len(body)==len(probe)
    exe[draw-MAIN_BASE:draw-MAIN_BASE+len(body)]=body
    struct.pack_into(">I",exe,DRAW_POOL-MAIN_BASE,draw)
    return bytes(exe),addr,stub,led,bp


def bank_parts(data, ents, chunk):
    """(bank bytes, code_len, strings without any earlier blob/footer, marker, trailer)."""
    base, size = ents[chunk]
    bank = bytes(data[base:base + size])
    code_len, str_len = struct.unpack_from(">HH", bank, 0)
    strings = bank[4 + code_len:4 + code_len + str_len]
    trailer = bank[4 + code_len + str_len:]
    marker = b""
    if len(strings) >= 4 and strings[-4:-2] == bytes([0xFF, 0xFF]):
        strings, marker = strings[:-4], strings[-4:]
    if len(strings) >= 8 and struct.unpack_from(">I", strings, len(strings) - 8)[0] == FOOT_MAGIC:
        off = struct.unpack_from(">I", strings, len(strings) - 4)[0]       # a blob from an earlier run: dropped
        strings = strings[:off].rstrip(b"\0")
    return bank, code_len, strings, marker, trailer


def blob_addr(data, ents, chunk):
    """Where this bank's blob will load: 4-aligned, right after its strings (and longs)."""
    _bank, _cl, strings, _m, _t = bank_parts(data, ents, chunk)
    return STR_BASE + ((len(strings) + 3) & ~3)


def grow_bank(data, ents, chunk, blob):
    """The bank chunk with the blob at the END of its string region, appended to
    DATA.BIN; returns (data, (sector, size), sizes).

    Region: strings (+ satlong's longs and group) | pad to 4 | blob | pad to 4 |
    footer {'SUBF', blob offset} | satlong's tail {0xFFFF, group offset} (its LOOKUP
    reads the region's LAST four bytes, so it stays last). The renderer stub finds
    the blob through the footer at L-12 (L-8 with no tail), L = the region length
    the loader stub records (satlong's `lenvar`)."""
    bank, code_len, strings, marker, trailer = bank_parts(data, ents, chunk)
    pos = (len(strings) + 3) & ~3
    assert STR_BASE + pos == blob_addr(data, ents, chunk)
    footer = struct.pack(">II", FOOT_MAGIC, pos)
    import satlong
    body = strings + bytes(pos - len(strings)) + blob + bytes(-len(blob) % 4)
    body += bytes(satlong.region_pad(code_len, len(body) + len(footer) + len(marker)))   # the marker block behind
    new_str = body + footer + marker                                                    # the u32 stays in one sector
    assert len(new_str) < WINDOW_END - STR_BASE, f"bank {chunk}: region + blob = {len(new_str)} bytes, past the 64 KB window"
    new = struct.pack(">HH", code_len, len(new_str)) + bank[4:4 + code_len] + new_str + trailer
    if len(new) % 2:
        new += bytes(1)
    data = bytearray(data)
    assert len(data) % SECTOR == 0
    sector = len(data) // SECTOR
    data += new + bytes(-len(new) % SECTOR)
    return bytes(data), (sector, len(new)), (code_len, len(strings), len(new_str), len(new), bool(marker))


def main(argv):
    scenes = [a for a in argv if not a.startswith("--")] or ["B010"]
    if "--all" in argv:
        import gen_subs
        scenes = gen_subs.SUBTITLED + ["INTRO"]          # the opening's cues ride in B000 (gen_intro.py)
    data = open(DATA_OUT, "rb").read()
    exe = open(MAIN_OUT, "rb").read()
    # 639 entries (satdata.read_table stops at the relocated chunk 0)
    ents = [(sec * SECTOR, words * 2) for sec, words in
            (struct.unpack_from(">HH", exe, satdata.TABLE_OFF + 4 * i) for i in range(639))]
    exe, stub_addr, stub, led, blobptr = patch_exec(exe)
    print(f"exec: stub {len(stub)} B at {stub_addr:#x} (exec hole, ledger), pre-VBlank preparation -> stub; append-only sprite hook installed")
    appended = 0
    layout = {"blobptr": blobptr, "renderer": "overlay", "scenes": {}}
    for sc in scenes:
        spec = json.load(open(os.path.join(ROOT, "saturn", "translation", f"subs_{sc}.json"), encoding="utf-8"))
        addr = blob_addr(data, ents, SCENES[sc][0])
        blob, rep = build_blob(spec, exe, addr)
        bank = "B%03X" % (SCENES[sc][1] * 0x10)            # the harness keys on the loaded bank: INTRO -> B000
        layout["scenes"][bank] = {"blob": addr, "size": len(blob), "cues": rep["cues"], "cue_file": sc, "overlay": True, "bitmap": rep["bitmap"], "font": rep["font"], "alphabet": rep["alphabet"]}
        chunk = rep["chunk"]
        data, (sector, size), (cl, sl, nsl, total, marker) = grow_bank(data, ents, chunk, blob)
        exe = bytearray(exe)
        struct.pack_into(">HH", exe, satdata.TABLE_OFF + 4 * chunk, sector, size // 2)
        exe = bytes(exe)
        nsec = (total + SECTOR - 1) // SECTOR
        appended += nsec
        print(f"{sc}: blob {rep['total']} B at {addr:#x} (code {rep['code']}, {rep['cues']} cues, {rep['faces']} with a face, {rep['texts']} B text in "
              f"{rep['interned']} strings, lists at {rep['list_addr']:#x}/{rep['plain_addr']:#x}); bank chunk {chunk}: strings {sl} -> {nsl} B"
              f"{' (satlong tail kept last)' if marker else ''}, file {total} B, appended at DATA.BIN sector {sector} ({nsec} sectors)")
        os.makedirs(BUILD, exist_ok=True)
        open(os.path.join(BUILD, f"subs_{bank}.blob"), "wb").write(blob)
    open(DATA_OUT, "wb").write(data)
    open(MAIN_OUT, "wb").write(exe)
    json.dump(layout, open(LAYOUT_JSON, "w", encoding="utf-8"), indent=1)
    import satexec
    satexec.save_ledger(led, exe)
    print(f"wrote {DATA_OUT} ({len(data)} B, {appended} sectors appended) and {MAIN_OUT}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1:])
