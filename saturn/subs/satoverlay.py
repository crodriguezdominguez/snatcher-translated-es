"""Read-only subtitle overlay for every Saturn voice cue.

Only the reserved compacted-font tail and appended draw commands are written.
Native dialogue cells, portrait objects, mouth animation and input flags are
never borrowed. Caption preparation runs before VBlank; only command appending runs after
the original sprite-list builder. Borrowed command bytes are restored before reuse.
"""
import json,struct
from pathlib import Path
from sh2s import Asm

DRAW_POOL=0x060B5660
NATIVE_DRAW=0x060B3838
ATLAS=0x25C13500
ATLAS_BYTES=320*42//2
CLUT=ATLAS+ATLAS_BYTES
assert ATLAS+ATLAS_BYTES<=CLUT and CLUT+32<=0x25C15000
ALIASES={'Teller':'Adivina','Napoleon':'Napoleón','Ivan':'Iván'}


def caption_rows(c, intro=False):
    from satsubs import wide_cells
    name=c.get('label',c.get('speaker','')) or ''
    name=ALIASES.get(name,name)
    text=(name+': ' if name else '')+' '.join((c.get('en')or'').split())
    rows=[];line='';cols=20 if intro else 19
    for w in text.split():
        trial=(line+' '+w).strip()
        if wide_cells(trial)<=cols:line=trial
        else:
            if line:rows.append(line)
            line=w
            assert wide_cells(w)<=cols,(c['id'],w)
    if line:rows.append(line)
    assert 0<len(rows)<=3,(c['id'],rows)
    return rows


def stub_asm(lenvar):
    from satsubs import STR_BASE,WINDOW_END,FOOT_MAGIC,MAGIC,RENDER
    return f'''
entry:
    mov.l r8,@-r15
    mov.l r9,@-r15
    mov.l r10,@-r15
    mov.l r11,@-r15
    mov.l r12,@-r15
    mov.l r13,@-r15
    mov.l r14,@-r15
    sts.l pr,@-r15
    mov.l =0x{RENDER:08X},r0
    jsr @r0
    nop
    mov.l =0x{lenvar:08X},r1
    mov.l @r1,r1
    mov #16,r0
    cmp/hs r0,r1
    bf none
    mov r1,r0
    tst #3,r0
    bf none
    mov.l =0x{STR_BASE:08X},r2
    add r1,r2
    add #-12,r2
    mov.l =0x{FOOT_MAGIC:08X},r3
    mov.l @r2,r0
    cmp/eq r3,r0
    bt foot
    add #4,r2
    mov.l @r2,r0
    cmp/eq r3,r0
    bf none
foot:
    mov.l @(4,r2),r0
    cmp/hs r1,r0
    bt none
    mov.l =0x{STR_BASE:08X},r3
    add r0,r3
    mov.l @r3,r0
    mov.l =0x{MAGIC:08X},r1
    cmp/eq r1,r0
    bf none
    mov.l =blobptr,r1
    mov.l r3,@r1
    add #32,r3
    jsr @r3
    nop
    bra done
    nop
none:
    mov.l =blobptr,r1
    mov #0,r0
    mov.l r0,@r1
done:
    lds.l @r15+,pr
    mov.l @r15+,r14
    mov.l @r15+,r13
    mov.l @r15+,r12
    mov.l @r15+,r11
    mov.l @r15+,r10
    mov.l @r15+,r9
    rts
    mov.l @r15+,r8
.align 4
blobptr: .long 0
.pool
'''


def draw_stub_asm(blobptr, backup0=0, backup1=0):
    from satsubs import MAGIC,SCENE_VAR
    return f'''
entry:
    mov.l r8,@-r15
    mov.l r9,@-r15
    mov.l r10,@-r15
    mov.l r11,@-r15
    mov.l r12,@-r15
    mov.l r13,@-r15
    mov.l r14,@-r15
    sts.l pr,@-r15
    ; Restore command bytes before the native builder reuses its buffer.
    mov.l =0x060F24C2,r1
    mov.b @r1,r0
    xor #1,r0
    and #1,r0
    mov.l =0x{backup0:08X},r8
    tst r0,r0
    bt slot_ready
    mov.l =0x{backup1:08X},r8
slot_ready:
    mov.l @r8,r1
    tst r1,r1
    bt restored
    mov r8,r2
    add #4,r2
    mov #32,r3
restore_loop:
    mov.l @r2+,r0
    mov.l r0,@r1
    add #4,r1
    dt r3
    bf restore_loop
    mov #0,r0
    mov.l r0,@r8
restored:
    mov.l =0x{NATIVE_DRAW:08X},r0
    jsr @r0
    nop
    mov.l =0x{blobptr:08X},r1
    mov.l @r1,r9
    tst r9,r9
    bt done
    mov.l @r9,r0
    mov.l =0x{MAGIC:08X},r1
    cmp/eq r1,r0
    bf done
    mov.w @(4,r9),r0
    mov.l =0x{SCENE_VAR:08X},r1
    mov.w @r1,r1
    cmp/eq r1,r0
    bf done
    mov.l @(28,r9),r0
    jsr @r0
    mov r8,r7
done:
    lds.l @r15+,pr
    mov.l @r15+,r14
    mov.l @r15+,r13
    mov.l @r15+,r12
    mov.l @r15+,r11
    mov.l @r15+,r10
    mov.l @r15+,r9
    rts
    mov.l @r15+,r8
.pool
'''


def payload_asm(BLOB,font_base):
    from satsubs import SCENE_VAR,BOX_WAIT,MENU_LIVE,BAND_STATE,OBJ0_LIST,BOX_LIST,BOX_Y,VOICE_SEC,VOICE_KEY,VOICE_DEC,REEL_NO,REEL_PLAYING,REEL_POS,REEL_PARK
    # r9 is the blob; r6 selected cue, r13 native command-list end.
    return f'''
entry:
    sts.l pr,@-r15
    mov.l =0x{BLOB:08X},r9
    mov #0,r6
    mov.l =0x{SCENE_VAR:08X},r1
    mov.w @r1,r1
    extu.w r1,r1
    mov.w @(4,r9),r0
    cmp/eq r1,r0
    bt gate_wait
    bra selected
    nop
gate_wait:
    mov.l =0x{BOX_WAIT:08X},r1
    mov.b @r1,r0
    tst r0,r0
    bt gate_band
    bra selected
    nop
gate_band:
    mov.l =0x{BAND_STATE:08X},r1
    mov.w @r1,r0
    cmp/eq #2,r0
    bt voice
    ; Menu flags can outlive a closed box (e.g. the return to HQ).
    ; Only an actual, visible native text box suppresses the overlay.
gate_box:
    mov.l =0x060F2CE0,r1
    mov.b @r1,r0
    cmp/eq #1,r0
    bf voice
    mov.l =0x{OBJ0_LIST:08X},r1
    mov.l @r1,r1
    mov.l =0x{BOX_LIST:08X},r2
    cmp/eq r2,r1
    bf voice
    mov.l =0x{BOX_Y:08X},r1
    mov.w @r1,r0
    mov.l =128,r1
    cmp/ge r1,r0
    bt voice
    bra selected
    nop
voice:
    mov.l =0x{VOICE_SEC:08X},r1
    mov.w @r1,r10
    extu.w r10,r10
    mov.l =0x{VOICE_KEY:08X},r1
    mov.l @r1,r11
    mov.l =0xFFFFFF00,r2
    and r2,r11
    mov.l =0x{VOICE_DEC:08X},r1
    mov.l @r1,r12
    mov.l =mlast,r1
    mov.l @r1,r2
    mov.l r12,@r1
    mov.l @(4,r1),r3
    mov.l r11,@(4,r1)
    cmp/eq r11,r3
    bf mono_changed
    mov.l @(8,r1),r3
    cmp/eq r10,r3
    bf mono_changed
    cmp/eq r12,r2
    bf mono_changed
    mov.l @(12,r1),r3
    add #1,r3
    mov.l r3,@(12,r1)
    mov #30,r0
    cmp/ge r0,r3
    bf mono_ready
    bra mono_ready
    mov #0,r12
mono_changed:
    mov.l r10,@(8,r1)
    mov #0,r0
    mov.l r0,@(12,r1)
mono_ready:
    mov.l =0x{REEL_NO:08X},r1
    mov.w @r1,r8
    extu.w r8,r8
    mov.l =0x{REEL_PLAYING:08X},r1
    mov.l @r1,r0
    cmp/eq #1,r0
    bt reel_ok
    mov #-1,r8
reel_ok:
    mov.l =0x{REEL_POS:08X},r1
    mov.l @r1,r5
    mov.l =rlast,r1
    mov.l @r1,r2
    mov.l r5,@r1
    mov.l =rsame,r1
    mov.l @r1,r3
    cmp/eq r2,r5
    bt reel_same
    mov #0,r3
    bra reel_count
    mov.l r3,@r1
reel_same:
    add #1,r3
    mov.l r3,@r1
    ; Streaming advances in bursts; observed normal gaps reach 18 frames.
    ; Eight frames falsely hid cards mid-sentence.
    mov #{max(REEL_PARK,30)},r0
    cmp/ge r0,r3
    bf reel_count
    mov #-1,r8
reel_count:
    mov.l @(8,r9),r13
    mov.w @(6,r9),r0
    extu.w r0,r14
cue_loop:
    tst r14,r14
    bt voice_none
    mov.w @r13,r1
    extu.w r1,r1
    mov.l =0xFFFF,r2
    cmp/eq r2,r1
    bt reel_cue
    tst r12,r12
    bt next_cue
    cmp/eq r10,r1
    bf next_cue
    mov.l @(4,r13),r1
    cmp/eq r11,r1
    bf next_cue
    bra cue_range
    mov r12,r3
reel_cue:
    mov.l @(4,r13),r1
    cmp/eq r8,r1
    bf next_cue
    mov r5,r3
cue_range:
    mov.l @(8,r13),r1
    cmp/hs r1,r3
    bf next_cue
    mov.l @(12,r13),r1
    cmp/hi r3,r1
    bf next_cue
    bra selected
    mov r13,r6
next_cue:
    add #32,r13
    bra cue_loop
    add #-1,r14
voice_none:
    ; Reading time affects only this overlay, never the game's frame wait.
    mov.l =hold_left,r1
    mov.l @r1,r0
    tst r0,r0
    bt selected
    mov.l @(16,r9),r6
selected:
    mov.l =hold_left,r1
    tst r6,r6
    bt clear_hold
    mov.l @(16,r9),r0
    cmp/eq r6,r0
    bt tick_hold
    mov.w @(2,r6),r0
    extu.w r0,r0
    bra save_hold
    nop
tick_hold:
    mov.l @r1,r0
    tst r0,r0
    bt save_hold
    bra save_hold
    add #-1,r0
clear_hold:
    mov #0,r0
save_hold:
    mov.l r0,@r1
    mov.l r6,@(16,r9)
    tst r6,r6
    bf have_cue
    bra exit
    nop
have_cue:
    ; Prepare the next command buffer before the game's VBlank wait.
    mov.l =0x060F24C2,r1
    mov.b @r1,r0
    xor #1,r0
    and #1,r0
    mov.l =active_bank,r1
    mov.l r0,@r1
    mov.l =bitmap_cue,r1
    mov.l @r1,r0
    cmp/eq r6,r0
    bt bitmap_ready
    bsr raster
    nop
bitmap_ready:
exit:
    lds.l @r15+,pr
    rts
    nop
.pool
draw_entry:
    sts.l pr,@-r15
    mov.l @(16,r9),r6
    tst r6,r6
    bt draw_exit
    ; Find the native END command, respecting each 8 KB command-buffer limit.
    mov.l =0x060F24C2,r1
    mov.b @r1,r0
    and #1,r0
    mov.l =active_bank,r1
    mov.l r0,@r1
    shll8 r0
    shll2 r0
    shll2 r0
    shll r0
    mov.l =0x25C00020,r13
    add r0,r13
    mov.l =0x25C01F60,r14
    add r0,r14
find_end:
    cmp/hi r14,r13
    bf scan_cmd
    bra draw_exit
    nop
scan_cmd:
    mov.w @r13,r0
    mov.l =0x8000,r1
    tst r1,r0
    bf end_found
    bra find_end
    add #32,r13
end_found:
    ; The original builder intentionally leaves some command fields untouched.
    ; Preserve all bytes we borrow, including its END command.
    mov.l r13,@r7
    mov r7,r1
    add #4,r1
    mov r13,r2
    mov #32,r3
backup_loop:
    mov.l @r2+,r0
    mov.l r0,@r1
    add #4,r1
    dt r3
    bf backup_loop
    bsr upload
    nop
    bsr append
    nop
draw_exit:
    lds.l @r15+,pr
    rts
    nop
.pool
raster:
    mov.l r6,@-r15
    mov.l r13,@-r15
    mov.l r14,@-r15
    mov.l =bitmap_pad,r1
    mov.l =1760,r2
    mov #0,r0
clear_bitmap:
    mov.l r0,@r1
    add #4,r1
    dt r2
    bf clear_bitmap
    mov.l @(16,r6),r4
    mov.l @(20,r6),r11
    mov.l =bitmap,r8
    mov.w @r11+,r0
    extu.w r0,r0
    mov r8,r6
    add r0,r6
glyph:
    mov.b @r4+,r0
    extu.b r0,r0
    tst r0,r0
    bf glyph_code
    bra raster_done
    nop
glyph_code:
    cmp/eq #10,r0
    bf glyph_lookup
    mov.l =2240,r1
    add r1,r8
    mov.w @r11+,r0
    extu.w r0,r0
    mov r8,r6
    bra glyph
    add r0,r6
glyph_lookup:
    ; Tiles already contain their outline: only aligned 32-bit copies here.
    mov r0,r1
    shll2 r0
    mov r1,r2
    shll r2
    add r2,r0
    add r1,r0
    shll2 r0
    shll r0
    mov.l =font_tiles,r12
    add r0,r12
    mov r6,r13
    mov #14,r14
glyph_row:
    mov.l @r12+,r0
    mov.l r0,@r13
    mov.l =160,r0
    add r0,r13
    dt r14
    bf glyph_row
    bra glyph
    add #4,r6
raster_done:
    mov.l @r15+,r14
    mov.l @r15+,r13
    mov.l @r15+,r6
    mov.l =bitmap_cue,r1
    mov.l r6,@r1
    rts
    nop
.pool

upload:
    ; Copy only at a cue change, after the native VBlank wait. There is one
    ; atlas: the following VRAM bytes hold native font CLUTs and UI graphics.
    mov.l =uploaded,r1
    mov.l @r1,r2
    cmp/eq r6,r2
    bt upload_done
    mov.l r6,@r1
    mov.l =0x{ATLAS:08X},r2
    mov.l =bitmap,r1
    mov.l =1680,r3
upload_loop:
    mov.l @r1+,r0
    mov.l r0,@r2
    add #4,r2
    dt r3
    bf upload_loop
upload_done:
    mov.l =palette,r1
    mov.l =0x{CLUT:08X},r2
    mov #8,r3
palette_loop:
    mov.l @r1+,r0
    mov.l r0,@r2
    add #4,r2
    dt r3
    bf palette_loop
    rts
    nop
.pool
append:
    ; Four commands: reset local origin and clip; transparent subtitle; END.
    mov r13,r1
    mov.l =commands,r2
    mov #32,r3
command_copy:
    mov.l @r2+,r0
    mov.l r0,@r1
    add #4,r1
    dt r3
    bf command_copy
    ; Set the normal sprite's atlas, height, and y position.
    mov r13,r1
    add #64,r1
    mov r1,r2
    add #8,r2
    mov.l =0x{(ATLAS-0x25C00000)//8:04X},r3
    mov.w r3,@r2
    mov r1,r2
    add #10,r2
    mov.l @(24,r6),r3
    mov.l =0x2800,r0
    or r3,r0
    mov.w r0,@r2
    mov r1,r2
    add #14,r2
    mov.l @(28,r6),r0
    sub r3,r0
    mov.w r0,@r2
    rts
    nop
.pool
.align 4
hold_left: .long 0
mlast: .long 0,0,0,0
rlast: .long 0
rsame: .long 0
active_bank: .long 0
bitmap_cue: .long 0
uploaded: .long 0,0
palette:
    .word 0,0x8000,7,7,0,0,0,0,0,0,0,0,0,0,0,0
commands:
    .word 0x000A,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
    .word 0x0008,0,0,0,0,0,0,0,0,0,319,223,0,0,0,0
    .word 0x0000,0,0x0888,0x{(CLUT-0x25C00000)//8:04X},0,0x282A,0,102,0,0,0,0,0,0,0,0
    .word 0x8000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
'''


def glyph_tile(ch):
    """An 8x14 transparent glyph with a precomputed one-pixel black outline."""
    import satpair
    rows=satpair.letter(ch)
    pixels=[[0]*8 for _ in range(14)]
    for y,row in enumerate(rows):
        for x in range(7):
            if row & (0x40>>x):pixels[y][x+1]=2
    ink=[(y,x)for y in range(14)for x in range(8)if pixels[y][x]==2]
    for y,x in ink:
        for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            yy,xx=y+dy,x+dx
            if 0<=yy<14 and 0<=xx<8 and pixels[yy][xx]==0:pixels[yy][xx]=1
    return bytes(row[x]*16+row[x+1]for row in pixels for x in range(0,8,2))


def build_blob(spec,exe,BLOB):
    import satsubs as s
    cues=[c for c in spec['cues']if c.get('enabled',True)]
    all_rows=[caption_rows(c,spec['scene']=='INTRO')for c in cues]
    chars=sorted(set(''.join(''.join(rr)for rr in all_rows)))
    codes=[n for n in range(1,256)if n!=10]
    assert len(chars)<=len(codes),(spec['scene'],len(chars))
    cmap=dict(zip(chars,codes));alphabet=['\0']*(max(cmap.values(),default=0)+1)
    if len(alphabet)>10:alphabet[10]='\n'
    for ch,n in cmap.items():alphabet[n]=ch
    font=b''.join(glyph_tile(ch)if ch not in('\0','\n')else bytes(56)for ch in alphabet)
    font_base=0   # Retained argument for compatibility; the overlay owns its atlas.
    asm=Asm(BLOB+0x20);code=asm.assemble('equ font_tiles=0\nequ bitmap_pad=0\nequ bitmap=0\n'+payload_asm(BLOB,font_base))
    off=(0x20+len(code)+3)&~3;table=off;off+=32*len(cues)
    pool=bytearray();interned={}
    def intern(b):
        if b not in interned:
            interned[b]=off+len(pool);pool.extend(b);pool.extend(bytes(-len(pool)%4))
        return BLOB+interned[b]
    records=[];rows_report=[];intro=spec['scene']=='INTRO'
    for c,rows in zip(cues,all_rows):
        text=bytes(v for i,row in enumerate(rows)for v in ([10]if i else[])+[cmap[ch]for ch in row])+b'\0'
        offsets=[((320-len(r)*8)//4)&~3 for r in rows]
        assert all(0<=x<=80 for x in offsets)
        tr=intern(text);xr=intern(struct.pack('>3H',*(offsets+[0]*(3-len(offsets)))))
        if'reel'in c:sec,key=s.REEL_TAG,c['reel']
        else:sec,key=c['sector'],(c['offset']<<16)|(c['act']<<8)
        records.append((sec,s.hold_frames(c['en']),key,c['b0'],c['b1'],tr,xr,14*len(rows),222 if intro else 146))
        rows_report.append({'id':c['id'],'rows':rows,'height':14*len(rows),'bottom':222 if intro else 146})
    off+=len(pool);off=(off+3)&~3;font_at=off;off+=len(font)
    bitmap_pad=off;off+=7040
    assert BLOB+off<=s.WINDOW_END,(spec['scene'],hex(BLOB+off),hex(s.WINDOW_END))
    blob=bytearray(off)
    struct.pack_into('>IHHIIIIII',blob,0,s.MAGIC,s.SCENES[spec['scene']][1],len(cues),BLOB+table,BLOB+bitmap_pad+160,0,BLOB+font_at,3,asm.labels['draw_entry'])
    constants=f'equ font_tiles={BLOB+font_at}\nequ bitmap_pad={BLOB+bitmap_pad}\nequ bitmap={BLOB+bitmap_pad+160}\n'
    asm=Asm(BLOB+0x20);code2=asm.assemble(constants+payload_asm(BLOB,font_base));assert len(code2)==len(code)
    blob[0x20:0x20+len(code2)]=code2
    for i,rec in enumerate(records):struct.pack_into('>HHIIIIIII',blob,table+32*i,*rec)
    blob[table+32*len(cues):table+32*len(cues)+len(pool)]=pool
    blob[font_at:font_at+len(font)]=font
    rep=dict(scene=spec['scene'],chunk=s.SCENES[spec['scene']][0],code=len(code2),cues=len(cues),texts=len(pool),faces=0,interned=len(interned),total=len(blob),list_addr=BLOB+bitmap_pad+160,plain_addr=0,cues_addr=BLOB+table,overlay=True,rows=rows_report,bitmap=BLOB+bitmap_pad+160,font=BLOB+font_at,alphabet=''.join(alphabet))
    return bytes(blob),rep
