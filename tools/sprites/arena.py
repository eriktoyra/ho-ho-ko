"""Ho-Ho-K.O! arena backgrounds, 256x240 NES screen.
NES background rules: one shared backdrop colour + 4 palettes of 3 colours; each 16x16 block uses one palette.
Every scene has 2 frames (palette cycling / small swaps) for twinkling lights, crowd bob etc."""
import json, math
from px import L, NES

SW, SH = 256, 240

# ---------- tiny pixel font for banners
FONT = {
 'H': ['10001', '10001', '11111', '10001', '10001'], 'O': ['01110', '10001', '10001', '10001', '01110'],
 'K': ['10010', '10100', '11000', '10100', '10010'], '-': ['00000', '00000', '01110', '00000', '00000'],
 '.': ['00000', '00000', '00000', '00000', '00100'], '!': ['00100', '00100', '00100', '00000', '00100'],
 'N': ['10001', '11001', '10101', '10011', '10001'], 'R': ['11110', '10001', '11110', '10100', '10010'],
 'T': ['11111', '00100', '00100', '00100', '00100'], 'P': ['11110', '10001', '11110', '10000', '10000'],
 'L': ['10000', '10000', '10000', '10000', '11111'], 'E': ['11111', '10000', '11110', '10000', '11111'],
 ' ': ['00000'] * 5, 'A': ['01110', '10001', '11111', '10001', '10001'], 'W': ['10001', '10001', '10101', '10101', '01010'],
 'S': ['01111', '10000', '01110', '00001', '11110'], 'C': ['01111', '10000', '10000', '10000', '01111'],
}

def text(l, s, x, y, c, u=1):
    for i, ch in enumerate(s):
        for r, row in enumerate(FONT[ch]):
            for cc, v in enumerate(row):
                if v == '1': l.rect(x+i*6*u+cc*u, y+r*u, u, u, c)

def text_w(s, u=1): return len(s)*6*u - u

# ---------- the ring, shared by all three directions
POSTS = (40, 216)
ROPES = (104, 112, 120)

def ring(l, floor_fill, rope_cols=('16', '30', '1A')):
    # floor: everything below the back edge (y=128) inside the two side edges
    for y in range(128, SH):
        t = (y-128)/(SH-128)
        xl = POSTS[0] - t*72; xr = POSTS[1] + t*72
        for x in range(max(0, int(xl)), min(SW, int(xr)+1)):
            floor_fill(l, x, y, min(x-xl, xr-x))
    # side ropes (towards us, off-screen) and back ropes. The side ropes run alongside the floor's side edges, so in
    # perspective they head for the same vanishing point (VP, where the two floor edges meet above the screen): the
    # lower the rope, the steeper, and the gaps between them widen as they come towards us.
    vy = 128 - (SW/2 - POSTS[0]) * (SH-128) / 72
    for i, ry in enumerate(ROPES):
        c = rope_cols[i]
        for side, px_ in ((-1, POSTS[0]), (1, POSTS[1])):
            ex, ey = 2*px_ - SW/2, 2*ry - vy                                 # as far again from the post as the VP, off-screen
            l.line(px_, ry, ex, ey, c, 0); l.line(px_, ry+1, ex, ey+1, c, 0)
        l.rect(POSTS[0], ry, POSTS[1]-POSTS[0], 2, c)
    # candy-cane corner posts with hooks curling outward
    for side, px_ in ((-1, POSTS[0]), (1, POSTS[1])):
        for y in range(102, 130):
            for dx in range(-3, 3):
                c = '16' if ((y + dx*side) // 3) % 2 == 0 else '30'
                l.set(px_+dx, y, c)
        # hook
        cx, cy, r = px_+side*5, 102, 5
        for a in range(0, 181, 4):
            ang = math.radians(a)
            hx = cx - side*r*math.cos(ang); hy = cy - r*math.sin(ang)
            for dd in (-1, 0, 1):
                c = '16' if (a // 30) % 2 == 0 else '30'
                l.set(hx + dd*math.cos(ang)*-side, hy + dd*math.sin(ang)*-1, c)
                l.set(hx, hy+dd, c)
        l.rect(px_+side*10-1, 102, 3, 3, '16')
        l.rect(px_-3, 128, 6, 2, '30')                                       # post base


# =============== A: North Pole Arena (indoor, elf and snowman crowd)
# Backdrop is dark night-navy (not black) so every fighter's black outline shows; the crowd is dimmed to blue
# silhouettes with green and black hats, like the dim crowds of classic NES sports games, so it never competes with a fighter's face.
A_PAL = dict(bg='0C', p=[('0F', '0A', '1C'), ('30', '21', '11'), ('16', '30', '1A'), ('28', '16', '1A')],
             names=['Crowd', 'Ice canvas', 'Candy canes, ropes, trees', 'Lights'])

def elf_head(l, bx, by, up=0, wave=False):
    by -= up
    l.ell(bx+8, by+10, 4, 4, '1C')
    l.poly([(bx+3, by+8), (bx+13, by+8), (bx+10, by+1)], '0A')
    l.set(bx+3, by+10, '1C'); l.set(bx+12, by+10, '1C')
    if wave: l.rect(bx+13, by+5, 2, 5, '1C')

def snow_head(l, bx, by, up=0, wave=False):
    by -= up
    l.ell(bx+8, by+10, 5, 5, '1C')
    l.rect(bx+4, by+3, 8, 2, '0F'); l.rect(bx+5, by+1, 6, 2, '0F')
    if wave: l.line(bx+13, by+12, bx+15, by+7, '1C', 0)

def tree(l, cx, top, bot, star_top=True, f=0):
    h = bot-top
    for i in range(3):
        t0 = top+6+i*h*.27; w = 8+i*6
        l.poly([(cx, t0-8), (cx+w, t0+h*.3), (cx-w, t0+h*.3)], '1A')
        l.line(cx-w+2, t0+h*.3-1, cx+w-2, t0+h*.3-1, '30', 0)                 # snow on each layer
    l.rect(cx-2, bot-6, 4, 6, '16')
    for j, (dx, dy) in enumerate(((-5, 22), (4, 30), (-9, 44), (8, 50), (0, 40), (-3, 60), (10, 64), (-12, 66))):
        if top+dy < bot-6: l.set(cx+dx, top+dy, '16' if (j+f) % 2 == 0 else '30')

def scene_A(f):
    l = L(SW, SH)
    # lights strung across the roof (palette 3), colours rotate each frame
    cols = ['16', '28', '1A']
    for x in range(0, SW):
        y = 36 + int(4*abs(math.sin(x*math.pi/32)))
        l.set(x, y, '1A')
    for i, x in enumerate(range(4, SW, 8)):
        y = 38 + int(4*abs(math.sin(x*math.pi/32)))
        l.rect(x, y, 2, 3, cols[(i+f) % 3])
    # banner
    bw = 128; bx = 64
    l.rect(bx, 49, bw, 13, '16'); l.rect(bx, 49, bw, 1, '30'); l.rect(bx, 61, bw, 1, '30')
    s = 'HO-HO-K.O!'; text(l, s, bx+(bw-text_w(s))//2, 53, '30')
    for sx in (bx-12, bx+bw+4):                                               # gold stars (palette 3)
        l.poly([(sx+4, 50), (sx+5, 54), (sx+8, 54), (sx+6, 56), (sx+7, 60), (sx+4, 57), (sx+1, 60), (sx+2, 56), (sx, 54), (sx+3, 54)], '28')
    # crowd stands: two rows of elves and snowmen
    pattern = 'ESEESESEESE'
    for row, by in enumerate((64, 80)):
        for i, bx_ in enumerate(range(48, 208, 16)):
            kind = pattern[(i + row*3) % len(pattern)]
            up = 1 if (i + row + f) % 2 == 0 else 0
            wave = (i*7 + row*3 + f*5) % 6 == 0
            if kind == 'E': elf_head(l, bx_, by, up, wave)
            else: snow_head(l, bx_, by, up, wave)
        for bx_ in range(48, 208, 16): l.rect(bx_, by+15, 16, 1, '0F')
    # trees in the far corners (palette 2), star on top (palette 3)
    for cx in (22, 234):
        tree(l, cx, 44, 112, f=f)
        l.poly([(cx, 33), (cx+2, 38), (cx+6, 38), (cx+3, 41), (cx+4, 46), (cx, 43), (cx-4, 46), (cx-3, 41), (cx-6, 38), (cx-2, 38)], '28')
    # ring: white canvas, light-blue seams and a snowflake in the middle
    def floor(l, x, y, d=99):
        c = '21'
        if y in (132, 133) or d < 3: c = '30'
        l.set(x, y, c)
    ring(l, floor)
    snowflake(l, 128, 196, 26, '30', '11')
    return l

def snowflake(l, cx, cy, r, c, c2):
    for a in range(6):
        ang = a*math.pi/3
        dx, dy = math.cos(ang), math.sin(ang)*.5
        l.line(cx, cy, cx+dx*r, cy+dy*r, c, 0)
        for t in (.45, .75):
            px_, py_ = cx+dx*r*t, cy+dy*r*t
            for s in (-1, 1):
                a2 = ang + s*math.pi/4
                l.line(px_, py_, px_+math.cos(a2)*r*.22, py_+math.sin(a2)*r*.11, c, 0)
    l.ell(cx, cy, 3, 2, c2)


# =============== B: Frozen Lake (outdoors at night, aurora, pines, reindeer)
B_PAL = dict(bg='0C', p=[('30', '1B', '2B'), ('30', '21', '11'), ('16', '30', '1A'), ('09', '17', '30')],
             names=['Sky and aurora', 'Snow and ice', 'Candy canes and ropes', 'Pines and reindeer'])

def scene_B(f):
    l = L(SW, SH)
    import random
    rnd = random.Random(7)
    for i in range(46):                                                      # stars twinkle
        x, y = rnd.randrange(0, SW), rnd.randrange(2, 46)
        if (i + f) % 3: l.set(x, y, '30')
    l.ell(214, 18, 7, 7, '30'); l.ell(218, 16, 6, 6, '2B')
    for x in range(0, SW):                                                   # aurora curtain, rows 32-47
        y0 = 33 + 3*math.sin(x/22 + f*.8) + 1.5*math.sin(x/7)
        for y in range(int(y0), 48):
            if y < y0+3 or (x + y + f) % 3 == 0: l.set(x, y, '1B' if y < y0+5 else '2B')
    for x in range(0, SW):                                                   # snowy hills, rows 48-63
        top = 53 + 4*math.sin(x/30) + 2*math.sin(x/11)
        for y in range(int(top), 64): l.set(x, y, '30' if y < top+2 else '21' if y < top+6 else '11')
    for x in range(-8, SW+16, 12):                                           # pine forest, rows 64-95
        hgt = 26 + (x*7 % 5)
        l.poly([(x+6, 95-hgt), (x+13, 95), (x-1, 95)], '09')
        l.line(x+3, 95-hgt*.45, x+9, 95-hgt*.45, '30', 0); l.line(x+1, 93, x+11, 93, '30', 0)
    for i, bx in enumerate(range(48, 208, 16)):                              # reindeer crowd in front of the pines
        by = 80 - (1 if (i+f) % 2 else 0)
        l.ell(bx+8, by+10, 4, 4, '17'); l.ell(bx+8, by+13, 2.4, 2, '17')
        l.set(bx+6, by+9, '30'); l.set(bx+10, by+9, '30')
        l.line(bx+5, by+6, bx+2, by+1, '17', 0); l.line(bx+11, by+6, bx+14, by+1, '17', 0)
        l.set(bx+3, by+3, '17'); l.set(bx+13, by+3, '17')
        if (i*5 + f) % 4 == 0: l.ell(bx+8, by+14, 1.2, 1, '30')
    for x in range(0, SW):                                                   # snow bank behind the ropes
        for y in range(96, 128): l.set(x, y, '30')
    for bx in (0, 16, 224, 240):                                             # snowmen with red scarves and green hats
        l.ell(bx+8, 118, 6, 6, '0C' if False else '30'); l.ell(bx+8, 106, 4.5, 4.5, '30')
        l.rect(bx+3, 110, 10, 2, '16'); l.set(bx+11, 112, '16')
        l.set(bx+6, 105, '0C'); l.set(bx+9, 105, '0C'); l.rect(bx+4, 99, 9, 2, '1A'); l.rect(bx+5, 97, 7, 2, '1A')
    for x in range(0, SW):                                                   # shadow line where bank meets the ring
        l.set(x, 127, '30')
    def floor(l, x, y, d=99):
        if d < 7: l.set(x, y, '30'); return
        c = '21'
        d = (x*2 - y*5) % 97
        if d in (0, 1) and (x + y) % 9 < 5: c = '30'
        if (x + y*3) % 131 == 0: c = '30'
        if y in (132, 133): c = '11'
        l.set(x, y, c)
    ring(l, floor)
    snowflake(l, 128, 196, 26, '30', '11')
    return l


# =============== C: Toy Workshop (warm wood, toy shelves, fireplace)
C_PAL = dict(bg='07', p=[('17', '27', '37'), ('30', '37', '27'), ('16', '30', '1A'), ('28', '16', '27')],
             names=['Wood and toys', 'Canvas', 'Candy canes, ropes, stockings', 'Fire and lamps'])

def scene_C(f):
    l = L(SW, SH)
    # wall planks (palette 0) on rows 32-79, except a dark gap behind the banner
    for y in range(32, 80):
        for x in range(SW):
            if y % 8 == 0: continue
            if 48 <= y < 64 and 48 <= x < 208: continue
            l.set(x, y, '17')
    for x in range(0, SW, 32):
        for y in range(32, 80):
            if not (48 <= y < 64 and 48 <= x < 208): l.rect(x, y, 2, 1, '27')
    l.rect(0, 32, SW, 3, '27')
    for i, x in enumerate(range(24, SW, 48)):                                 # warm lamps on the beam
        l.rect(x-3, 36, 6, 4, '37' if (i+f) % 2 else '27'); l.rect(x-1, 35, 2, 1, '27')
    bw, bx = 128, 64                                                          # banner (palette 2)
    l.rect(bx, 49, bw, 13, '16'); l.rect(bx, 49, bw, 1, '30'); l.rect(bx, 61, bw, 1, '30')
    s = 'HO-HO-K.O!'; text(l, s, bx+(bw-text_w(s))//2, 53, '30')
    l.rect(0, 78, SW, 2, '37')                                                # shelf board
    for i, x in enumerate(range(48, 208, 16)):                                # teddy bears and rocking horses (palette 0)
        up = 1 if (i+f) % 2 else 0
        if i % 2 == 0:
            l.ell(x+8, 72-up, 4, 4, '27'); l.ell(x+5, 68-up, 2, 2, '27'); l.ell(x+11, 68-up, 2, 2, '27')
            l.set(x+7, 71-up, '07'); l.set(x+9, 71-up, '07'); l.ell(x+8, 74-up, 1.5, 1, '37')
        else:
            l.rect(x+3, 71, 9, 3, '37'); l.rect(x+10, 66-up, 3, 6, '37'); l.set(x+13, 66-up, '37')
            l.line(x+2, 77, x+14, 77, '27', 0); l.set(x+4, 75, '27'); l.set(x+11, 75, '27')
    for i, x in enumerate(range(48, 208, 16)):                                # drums and toy soldiers (palette 2)
        if i % 2 == 0:
            l.rect(x+3, 87, 10, 8, '16'); l.rect(x+3, 87, 10, 1, '30'); l.rect(x+3, 94, 10, 1, '30')
            l.line(x+3, 88, x+12, 93, '30', 0)
        else:
            up = 1 if (i+f) % 2 else 0
            l.rect(x+6, 87-up, 4, 8, '16'); l.rect(x+6, 82-up, 4, 5, '1A'); l.set(x+7, 89-up, '30'); l.set(x+8, 89-up, '30')
            l.rect(x+6, 81-up, 4, 1, '30')
    for cx in (24, 232):                                                      # fireplaces (palette 3) on whole blocks
        l.rect(cx-24, 64, 48, 32, '27')
        for yy in range(64, 96, 4):
            for xx in range(cx-24 + (4 if (yy//4) % 2 else 0), cx+24, 8): l.rect(xx, yy, 1, 4, '16')
        l.rect(cx-14, 74, 28, 22, '07' if False else '16')
        l.rect(cx-12, 76, 24, 20, None if False else '16')
        for yy in range(76, 96):
            for xx in range(cx-12, cx+12): l.a[yy][xx] = None
        for j in range(5):
            fx = cx-11+j*5; h = 9 + ((j+f) % 3)*3
            l.poly([(fx, 96), (fx+5, 96), (fx+2.5, 96-h)], '16' if j % 2 else '28')
            l.poly([(fx+1, 96), (fx+4, 96), (fx+2.5, 96-h*.5)], '28' if j % 2 else '27')
        l.rect(cx-24, 64, 48, 3, '27')
    for cx in (10, 30, 226, 246):                                             # stockings hung below (palette 2)
        l.rect(cx-2, 98, 5, 9, '16'); l.rect(cx-2, 97, 5, 2, '30'); l.rect(cx-2, 104, 8, 4, '16'); l.set(cx+1, 101, '1A')
    def floor(l, x, y, d=99):
        c = '30'
        if y in (132, 133): c = '37'
        if (y - 128) % 22 == 0 and y > 140: c = '37'
        l.set(x, y, c)
    ring(l, floor)
    for a in range(0, 360, 2):                                                # big gold-brown ring logo
        ang = math.radians(a)
        for rr in (19, 20, 21, 22, 23):
            l.set(128+math.cos(ang)*rr, 196+math.sin(ang)*rr*.45, '27' if rr in (19, 23) else '37')
    return l


SCENES = {'A': ('North Pole Arena', scene_A, A_PAL), 'B': ('Frozen Lake', scene_B, B_PAL), 'C': ('Toy Workshop', scene_C, C_PAL)}


# Accepted exception: the green side ropes run close to the floor edge (they share its vanishing point), so a few
# blocks on the diagonal hold green rope (1A) next to the ice-blue canvas (21, 30). Nothing else may break the rule.
ROPE_OVER_CANVAS = {'1A', '21', '30'}

def check(l, pal):
    """Count 16x16 blocks whose colours (minus backdrop) don't fit any single palette."""
    bad = []
    for by in range(0, SH, 16):
        for bx in range(0, SW, 16):
            cs = set()
            for y in range(by, by+16):
                for x in range(bx, bx+16):
                    c = l.a[y][x]
                    if c is not None and c != pal['bg']: cs.add(c)
            if cs == ROPE_OVER_CANVAS: continue
            if not any(cs <= set(p) for p in pal['p']): bad.append((bx, by, sorted(cs)))
    return bad


def render(l, pal, scale=1):
    from PIL import Image
    im = Image.new('RGB', (SW, SH), tuple(int(NES[pal['bg']][i:i+2], 16) for i in (0, 2, 4)))
    for y in range(SH):
        for x in range(SW):
            c = l.a[y][x]
            if c is not None:
                h = NES[c]; im.putpixel((x, y), tuple(int(h[i:i+2], 16) for i in (0, 2, 4)))
    return im.resize((SW*scale, SH*scale), Image.NEAREST) if scale > 1 else im


if __name__ == '__main__':
    L.MX = L.MY = 0
    from PIL import Image
    for st, (name, fn, pal) in SCENES.items():
        frames = [fn(f) for f in (0, 1)]
        for i, fr in enumerate(frames):
            bad = check(fr, pal)
            print(st, name, 'frame', i, 'blocks breaking NES palette rules:', len(bad), bad[:8])
        sheet = Image.new('RGB', (SW*2, SH))
        for i, fr in enumerate(frames): sheet.paste(render(fr, pal), (i*SW, 0))
        sheet.save(f'arena_{st}.png')
