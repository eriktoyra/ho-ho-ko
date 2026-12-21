"""Close-up face portraits of the six opponents for the VS (pre-fight) screen.
88x80 like Mrs. Claus's portrait (no margin, cropped by the portrait box). Drawn like NES cut-scene portraits
(background tiles), so up to three 3-colour palettes plus black. Two frames each: 'still' and 'talk'."""
import math
from px import L, sheet

W, H = 88, 80
k = '0F'
ORDER = ['gus', 'sam', 'billy', 'crackjaw', 'bjorn', 'krampus']
FRAMES = ['still', 'talk']


def ring(l, cx, cy, rx, ry, c, w=1.0):
    for a in range(0, 360, 2):
        r = math.radians(a)
        for t in (0, w*.5):
            l.set(cx+math.cos(r)*(rx-t), cy+math.sin(r)*(ry-t), c)


def glove(out, x, y, r, c, hi='30', cuff='30'):
    g = L(W, H); g.ell(x, y, r, r*.9, c); g.ell(x-r*.35, y-r*.4, r*.32, r*.22, hi, clip=True)
    g.rect(x-r*.6, y+r*.5, r*1.2, 3, cuff, clip=True); g.outline(); out.over(g)


# ---------------------------------------------------------------- Gingerbread Gus
def gus(talk):
    out = L(W, H)
    b = L(W, H); b.ell(44, 100, 40, 34, '17'); b.outline(); out.over(b)                 # cookie shoulders
    for x in (32, 56): out.ell(x, 74, 2.6, 2.2, '0F'); out.ell(x, 74, 1.8, 1.4, '16' if x < 44 else '1A')
    hd = L(W, H)
    hd.ell(44, 36, 33, 32, '07'); hd.ell(42, 34, 30, 29, '17', clip=True); hd.ell(36, 26, 14, 10, '27', clip=True)
    hd.outline()
    for (x, y) in ((24, 44), (60, 22), (66, 46), (30, 18), (52, 56), (20, 30), (68, 34)): hd.set(x, y, '07'); hd.set(x+1, y, '07')   # baked specks
    for i, x in enumerate(range(20, 69)): hd.set(x, 12 + (i % 4 < 2) + (abs(x-44) > 18), '30')                                    # icing zigzag
    for s in (-1, 1):                                                                                                               # icing brows, cocky tilt
        for i in range(9): hd.set(44+s*(7+i), 25 - (i//3 if s > 0 else -i//4) - 1, '30'); hd.set(44+s*(7+i), 26 - (i//3 if s > 0 else -i//4) - 1, '30')
    for s in (-1, 1):                                                                                                               # gumdrop eyes
        ex = 44+s*11
        hd.ell(ex, 33, 5, 5.4, '30'); hd.ell(ex+1, 34, 3, 3.6, k); hd.set(ex, 32, '30'); hd.set(ex+1, 32, '30')
    for s in (-1, 1): hd.ell(44+s*20, 44, 4.5, 3, '16'); hd.set(44+s*20-1, 43, '27')                                               # candy cheeks
    if talk:
        hd.ell(44, 51, 10, 6.5, k); hd.rect(36, 47, 16, 2, '30'); hd.ell(44, 54, 5, 2.4, '16')
    else:
        for i, x in enumerate(range(32, 57)): hd.set(x, 50 + (2 if 36 < x < 52 else 1 if 34 < x < 54 else 0) - (1 if x > 52 else 0), '30')
        hd.set(57, 48, '30'); hd.set(58, 47, '30')
    out.over(hd)
    glove(out, 12, 72, 11, '16'); glove(out, 77, 70, 11, '16')
    return out


# ---------------------------------------------------------------- Snowball Sam
def sam(talk):
    out = L(W, H)
    b = L(W, H); b.ell(44, 104, 40, 34, '30'); b.ell(50, 108, 34, 30, '21', clip=True); b.outline(); out.over(b)
    sc = L(W, H); sc.ell(44, 70, 28, 7, '16'); sc.rect(52, 70, 10, 12, '16'); sc.outline()
    for x in range(20, 70, 6): sc.rect(x, 66, 3, 9, '1A', clip=True)
    sc.rect(52, 76, 10, 2, '1A', clip=True); out.over(sc)
    hd = L(W, H)
    hd.ell(44, 42, 28, 26, '21'); hd.ell(42, 40, 26, 24, '31', clip=True); hd.ell(40, 38, 22, 20, '30', clip=True)
    hd.outline()
    for (x, y) in ((22, 48), (64, 38), (58, 58), (28, 30)): hd.set(x, y, '21')
    out.over(hd)
    ht = L(W, H)                                                                                                                    # top hat tilted low over one eye
    ht.poly([(8, 26), (80, 16), (82, 22), (10, 32)], k)
    ht.poly([(20, 24), (66, 18), (62, -8), (22, -4)], k)
    ht.poly([(20, 24), (66, 18), (65, 12), (20, 18)], '16', clip=True)
    ht.outline('21'); ht.line(26, 14, 26, -2, '10', 0); ht.rect(12, 28, 8, 1, '10')
    out.over(ht)
    f = L(W, H)
    f.ell(32, 38, 4, 3, k); f.set(33, 37, '16'); f.set(34, 38, '16')                                                               # coal eyes, red glint
    f.ell(55, 36, 5, 4, k); f.set(56, 35, '16'); f.set(57, 36, '16')
    f.line(24, 31, 37, 34, k, 0); f.line(48, 31, 62, 29, k, 0); f.line(24, 32, 36, 35, k, 0)                                     # sinister brows
    f.poly([(42, 44), (66, 52), (64, 55), (44, 49)], '27'); f.line(44, 48, 64, 54, '17', 0, clip=True)                             # crooked carrot
    f.set(52, 47, '17'); f.set(58, 50, '17')
    f.outline()
    if talk:
        f.ell(40, 59, 8, 4, k); f.rect(34, 57, 4, 1, '30')
    else:
        for (x, y) in ((28, 56), (31, 58), (35, 59), (39, 60), (43, 60), (47, 59), (51, 57), (54, 55)): f.rect(x, y, 2, 2, k)    # crooked coal smirk
    out.over(f)
    for (x, y) in ((10, 66), (78, 64)):
        m = L(W, H); m.ell(x, y, 10, 9, '16'); m.ell(x-(8 if x < 44 else -8), y-1, 4, 4, '16'); m.rect(x-6, y+5, 12, 3, '30', clip=True); m.outline(); out.over(m)
    return out


# ---------------------------------------------------------------- Billy Yule
def billy(talk):
    out = L(W, H)
    b = L(W, H); b.ell(44, 102, 36, 30, '28'); b.outline()
    for x in range(14, 76, 4): b.line(x, 74, x+1, 80, '18', 0, clip=True)
    out.over(b)
    hn = L(W, H)                                                     # big curled horns: a spiral on each side
    for sd in (-1, 1):
        cx, cy = 44+sd*25, 14
        pts = []
        for i in range(40):
            a = math.radians(200 - i*11)                                # starts low by the head, curls up, out and round
            r = 15 - i*.28
            pts.append((cx + sd*math.cos(a)*r, cy - math.sin(a)*r))
        for i, (x, y) in enumerate(pts): hn.ell(x, y, 4.2 - i*.06, 4.2 - i*.06, '38')
    hn.outline()
    for sd in (-1, 1):
        cx, cy = 44+sd*25, 14
        for i in range(2, 36, 3):
            a = math.radians(200 - i*11); r = 15 - i*.28
            hn.set(cx + sd*math.cos(a)*r, cy - math.sin(a)*r, '18')
    out.over(hn)
    hd = L(W, H)
    for s in (-1, 1): hd.poly([(44+s*14, 26), (44+s*38, 22), (44+s*36, 30), (44+s*14, 34)], '28')                                # long ears
    hd.ell(44, 38, 17, 24, '28'); hd.ell(44, 58, 13, 10, '38')
    hd.poly([(38, 66), (50, 66), (44, 80)], '38')                                                                                   # goatee
    hd.outline()
    for x in range(30, 59, 3): hd.line(x, 16, x+(1 if x > 44 else -1), 30, '18', 0, clip=True)                                    # straw weave
    for s in (-1, 1): hd.line(44+s*16, 25, 44+s*34, 25, '18', 0, clip=True)
    for s in (-1, 1):                                                                                                               # slot-pupil goat eyes
        ex = 44+s*9
        e = L(W, H); e.ell(ex, 36, 5.5, 4.2, '30'); e.outline(); hd.over(e)
        hd.rect(ex-3, 36, 7, 2, k); hd.set(ex-1, 35, '30')
        hd.line(ex+6*s, 29, ex-4*s, 32, k, 0); hd.line(ex+6*s, 30, ex-4*s, 33, k, 0)
    hd.set(40, 56, '18'); hd.set(48, 56, '18'); hd.set(40, 57, '18'); hd.set(48, 57, '18')                                         # nostrils
    if talk: hd.ell(44, 63, 6, 4, k); hd.rect(41, 60, 6, 1, '30')
    else: hd.line(37, 62, 44, 64, k, 0); hd.line(44, 64, 51, 61, k, 0)
    hd.rect(30, 70, 28, 3, '16', clip=False)                                                                                        # red ribbon at the neck
    out.over(hd)
    rb = L(W, H); rb.poly([(52, 70), (62, 76), (58, 80), (50, 73)], '16'); rb.outline(); out.over(rb)
    for s in (-1, 1): r = L(W, H); r.rect(44+s*14-3, 16, 6, 3, '16'); r.outline(); out.over(r)                                      # ribbons on the horns
    return out


# ---------------------------------------------------------------- Captain Crackjaw
def crackjaw(talk):
    out = L(W, H)
    b = L(W, H); b.rect(4, 70, 80, 14, '16'); b.outline(); out.over(b)
    for s in (-1, 1):
        e = L(W, H); e.ell(44+s*32, 72, 14, 6, '28'); e.outline()
        for d in (-8, -3, 2, 7): e.rect(44+s*32+d, 77, 1, 4, '28')
        out.over(e)
    hd = L(W, H)
    hd.rect(22, 20, 44, 32, '36'); hd.rect(20, 50+(6 if talk else 0), 48, 20, '36')                                              # square head, big jaw
    if talk: hd.rect(22, 50, 44, 6, k)
    hd.outline()
    jy = 50+(6 if talk else 0)
    hd.rect(24, jy, 40, 5, '30'); [hd.rect(x, jy, 1, 5, k) for x in range(27, 63, 4)]                                              # teeth grid
    hd.line(20, jy+12, 68, jy+12, '27', 0, clip=True)
    for s in (-1, 1): hd.rect(44+s*25-(4 if s > 0 else 4), 24, 8, 28, '30')                                                       # white side hair
    must = L(W, H); must.poly([(26, 49), (40, 43), (44, 46), (48, 43), (62, 49), (56, 51), (44, 49), (32, 51)], '30'); must.outline(); hd.over(must)
    hd.rect(42, 32, 4, 9, '26'); hd.rect(41, 39, 6, 3, '26')                                                                       # long nose
    for s in (-1, 1): hd.ell(44+s*15, 42, 3.4, 2.6, '26')
    for s in (-1, 1):                                                                                                               # glaring eyes and brows
        ex = 44+s*10
        hd.rect(ex-3, 30, 6, 4, '30'); hd.rect(ex-1+(s), 30, 2, 4, k)
        hd.line(ex+5*s, 25, ex-5*s, 29, k, 0); hd.line(ex+5*s, 26, ex-5*s, 30, k, 0)
    out.over(hd)
    sh = L(W, H)                                                                                                                    # shako, cropped by the frame
    sh.rect(20, -4, 48, 26, k); sh.rect(18, 18, 52, 4, k)
    sh.rect(20, 12, 48, 3, '28', clip=True); sh.ell(44, 4, 7, 7, '28'); sh.ell(44, 4, 3.4, 3.4, '16')
    sh.outline(); sh.rect(24, -2, 2, 13, '30')
    out.over(sh)
    pl = L(W, H); pl.ell(62, 0, 4, 8, '16'); pl.outline(); out.over(pl)
    return out


# ---------------------------------------------------------------- Big Bjorn
def bjorn(talk):
    out = L(W, H)
    b = L(W, H); b.ell(44, 100, 46, 34, '30'); b.ell(50, 104, 40, 30, '10', clip=True); b.ell(42, 100, 38, 28, '30', clip=True); b.outline(); out.over(b)
    hd = L(W, H)
    for s in (-1, 1): hd.ell(44+s*24, 12, 9, 9, '30')
    hd.ell(44, 38, 32, 28, '30'); hd.ell(54, 46, 18, 16, '10', clip=True); hd.ell(42, 36, 29, 25, '30', clip=True)
    hd.ell(44, 52, 15, 11, '30')
    hd.outline()
    for s in (-1, 1): hd.ell(44+s*24, 12, 4.5, 4.5, '00')
    hd.line(44, 6, 44, 14, '10', 0); hd.line(30, 10, 32, 16, '10', 0); hd.line(58, 10, 56, 16, '10', 0)                           # fur tufts
    hd.line(52, 22, 58, 34, '00', 0); hd.line(53, 22, 59, 34, '10', 0)                                                             # old scar
    for s in (-1, 1):                                                                                                               # small mean eyes, heavy brows
        ex = 44+s*12
        hd.rect(ex-3, 34, 6, 2, k); hd.set(ex+(1 if s < 0 else -2), 34, '16')
        hd.line(ex+6*s, 27, ex-4*s, 32, k, 0); hd.line(ex+6*s, 28, ex-4*s, 33, k, 0)
    hd.ell(44, 45, 7, 5, k); hd.ell(42, 43, 2.4, 1.4, '10')                                                                         # big black nose
    if talk:
        hd.ell(44, 57, 10, 6, k); hd.ell(44, 60, 5, 2, '16')
        for x in (36, 50): hd.rect(x, 51, 2, 4, '30')
        for x in (37, 49): hd.rect(x, 61, 2, 3, '30')
    else:
        hd.line(34, 56, 54, 56, k, 0); hd.line(34, 56, 32, 53, k, 0); hd.line(54, 56, 56, 53, k, 0)                                 # snarl
        for x in (37, 50): hd.rect(x, 54, 2, 3, '30')
    out.over(hd)
    glove(out, 12, 66, 14, '21', '30', '30'); glove(out, 76, 66, 14, '21', '30', '30')
    bl = L(W, H); bl.rect(26, 74, 36, 6, '28'); bl.ell(44, 77, 7, 5, '28'); bl.outline(); bl.ell(44, 77, 4, 2.6, '16'); out.over(bl)
    return out


# ---------------------------------------------------------------- Krampus
def krampus(talk):
    out = L(W, H)
    hn = L(W, H)                                                                                                                    # long curved horns
    for s in (-1, 1):
        for i in range(36):
            t = i/35; x = 44+s*(14 + 30*t); y = 24 - 30*math.sin(t*2.4) + 8*t
            hn.ell(x, y, 5.2-4*t, 5.2-4*t, '27')
    for s in (-1, 1):
        for i in range(2, 30, 4):
            t = i/35; x = 44+s*(14 + 30*t); y = 24 - 30*math.sin(t*2.4) + 8*t
            hn.line(x-2, y-1, x+2, y+1, '17', 0)
    hn.outline(); out.over(hn)
    b = L(W, H)
    for i in range(16):
        a = math.pi*(1+i/15); b.poly([(44+math.cos(a)*40, 96+math.sin(a)*30), (44+math.cos(a+.2)*40, 96+math.sin(a+.2)*30), (44+math.cos(a+.1)*46, 96+math.sin(a+.1)*36)], '08')
    b.ell(44, 98, 42, 32, '08'); b.outline()
    for i in range(9): x = 14+i*7; y = 72+i*.8; b.set(x, y, '10'); b.set(x+1, y, '10'); b.set(x, y+1, '0F')                          # chain over the shoulder
    out.over(b)
    hd = L(W, H)
    for s in (-1, 1): hd.poly([(44+s*14, 26), (44+s*38, 22), (44+s*36, 30), (44+s*14, 34)], '08')
    hd.ell(44, 38, 22, 24, '08')
    for i in range(12):
        a = math.pi*(1.05+i/12*.9); hd.poly([(44+math.cos(a)*20, 38+math.sin(a)*22), (44+math.cos(a+.15)*20, 38+math.sin(a+.15)*22), (44+math.cos(a+.08)*27, 38+math.sin(a+.08)*28)], '08')
    hd.ell(44, 46, 14, 13, '27')
    hd.poly([(30, 54), (34, 72), (38, 66), (44, 78), (50, 66), (54, 72), (58, 54)], '08')                                         # shaggy beard
    hd.outline()
    for s in (-1, 1): hd.line(44+s*16, 25, 44+s*34, 26, '18', 0, clip=True)
    for x in range(26, 64, 5): hd.line(x, 20, x+1, 26, '18', 0, clip=True)
    for s in (-1, 1):                                                                                                               # glowing red eyes
        ex = 44+s*9
        hd.poly([(ex-5, 37), (ex+5, 37-s), (ex+5, 41), (ex-5, 41)], '16'); hd.rect(ex-1, 38, 2, 2, '28')
        hd.line(ex+7*s, 32, ex-5*s, 36, k, 0); hd.line(ex+7*s, 33, ex-5*s, 37, k, 0)
    hd.set(41, 48, k); hd.set(47, 48, k)
    hd.ell(44, 55, 12 if talk else 10, 5 if talk else 3, k)
    for x in (35, 51): hd.poly([(x, 53), (x+3, 53), (x+1.5, 60)], '30')                                                            # fangs
    out.over(hd)
    tg = L(W, H); ln = 22 if talk else 16
    for i in range(ln):
        t = i/ln; tg.ell(44+math.sin(t*3)*4*(1 if talk else .6), 56+i, 3.2, 2.4, '16')
    tg.outline(); tg.line(44, 57, 44+math.sin(2)*2, 56+ln-3, '06', 0, clip=True); out.over(tg)
    return out


DRAW = {'gus': gus, 'sam': sam, 'billy': billy, 'crackjaw': crackjaw, 'bjorn': bjorn, 'krampus': krampus}


def frame(who, f):
    return DRAW[who](f == 'talk')


if __name__ == '__main__':
    L.MX, L.MY = 0, 0
    fr = [frame(w, f) for w in ORDER for f in FRAMES]
    sheet(fr, 4).save('portraits.png')
    print(len(fr), fr[0].w, fr[0].h)
