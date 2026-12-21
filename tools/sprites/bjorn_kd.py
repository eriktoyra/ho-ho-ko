"""Knockdown and get-up frames for Big Bjorn (style A, Ice Champion), drawn from the same parts as bjorn.py.
Pattern A "Timber": knock -> fall -> down1/down2 (flat on his back, belly up, paw pads towards us).
Pattern B "Crumple": wobble (knees buckle) -> sit (plonks down like a teddy bear) -> slump1/slump2 (head lolls side to side).
Shared get-up: getup1 (one knee) -> getup2 (heavy wobble) -> idle.
112x128 logical frame like bjorn.py (build with L.MX, L.MY = 8, 8)."""
from px import L, star, sheet
from bjorn import glove, SPEC, FUR, W, H

S = SPEC['A']
k = '0F'
DK, MD, LT = FUR
POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['wobble', 'sit', 'slump1', 'slump2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def torso(out, cx, cy, h=1.0):
    to = L(W, H); b = cy+2+38*h
    to.poly([(cx-40, cy+2), (cx+40, cy+2), (cx+28, b), (cx-28, b)], MD); to.ell(cx, cy+38*h, 29, 12*h, MD)
    to.ell(cx, cy+2, 24, 10*h, MD); to.ell(cx-34, cy+8*h, 14, 12*h, MD); to.ell(cx+34, cy+8*h, 14, 12*h, MD)
    to.poly([(cx-36, cy+4), (cx+30, cy+4), (cx+20, b), (cx-24, b)], LT, clip=True); to.ell(cx-3, cy+37*h, 24, 10*h, LT, clip=True)
    to.ell(cx-30, cy+6*h, 11, 9*h, LT, clip=True); to.ell(cx-3, cy, 20, 8*h, LT, clip=True)
    to.line(cx-20, cy+16*h, cx-4, cy+20*h, MD, 0, clip=True); to.line(cx+20, cy+16*h, cx+4, cy+20*h, MD, 0, clip=True)
    for xx in (-8, 0, 8): to.line(cx+xx, cy+30*h, cx+xx+1, cy+36*h, MD, 0, clip=True)
    to.outline(); out.over(to)


def trunks(out, x, y, h=1.0):
    tr = L(W, H)
    tr.poly([(x-20, y), (x+20, y), (x+23, y+16*h), (x+2, y+16*h), (x, y+12*h), (x-2, y+16*h), (x-23, y+16*h)], S['trunks'])
    tr.rect(x-21, y, 43, 4, S['band'], clip=True); tr.ell(x, y+3, 6, 4, '28'); tr.ell(x, y+3, 3.5, 2.2, '16')
    tr.outline(); out.over(tr)


def legs(out, items):
    """items: ('leg', pts, foot) or ('sole', x, y)"""
    lg = L(W, H)
    for it in items:
        if it[0] == 'leg':
            _, pts, (fx, fy) = it
            lg.path(pts, LT, 8); lg.ell(fx, fy, 11, 4.5, LT)
        else:
            _, x, y = it; lg.ell(x, y, 11, 8, LT)
    lg.outline()
    for it in items:
        if it[0] == 'sole':
            _, x, y = it
            lg.ell(x, y+2, 5, 3.4, DK)
            for dx in (-6, 0, 6): lg.ell(x+dx, y-4, 1.8, 1.6, DK)
        else:
            _, pts, (fx, fy) = it
            for c in (-5, -1, 3): lg.rect(fx+c, fy-1, 1, 2, DK)
    out.over(lg)


def bear_head(out, hx, hy, mode, tongue=False):
    hd = L(W, H)
    for s in (-1, 1): hd.ell(hx+s*12, hy-11, 5.5, 5.5, LT)
    hd.ell(hx, hy, 15, 13, LT); hd.ell(hx+5, hy+4, 9, 8, MD, clip=True); hd.ell(hx-1, hy-1, 13, 11, LT, clip=True)
    hd.ell(hx, hy+6, 8, 6, LT)
    hd.outline()
    for s in (-1, 1): hd.ell(hx+s*12, hy-11, 2.6, 2.6, MD)
    hd.ell(hx, hy+3, 3.4, 2.4, k); hd.set(hx-1, hy+2, '30')
    if mode == 'hurt':
        for sx, d in ((-6, 1), (6, -1)):
            hd.set(hx+sx-d, hy-6, k); hd.set(hx+sx, hy-5, k); hd.set(hx+sx+d, hy-4, k); hd.set(hx+sx, hy-3, k); hd.set(hx+sx-d, hy-2, k)
        hd.ell(hx, hy+9, 4, 3, k); hd.rect(hx-1, hy+11, 3, 1, '16')
    else:
        for sx in (-6, 6):
            for d in (-1, 0, 1): hd.set(hx+sx+d, hy-4+d, k); hd.set(hx+sx+d, hy-4-d, k)
        hd.ell(hx, hy+9, 3, 2.4, k)
    out.over(hd)
    if tongue:
        t = L(W, H); t.ell(hx+2, hy+13, 2.6, 3.4, '16'); t.outline(); out.over(t)


def arms(out, cx, cy, gl, gr, h=1.0):
    for i, gp in enumerate((gl, gr)):
        s = -1 if i == 0 else 1
        shx, shy = cx+s*32, cy+10*h
        ar = L(W, H); ar.line(shx, shy, gp[0], gp[1], LT, 6.5); ar.line(shx+2, shy+3, gp[0]+2, gp[1]+2, MD, 2, clip=True); ar.outline()
        out.over(ar); glove(out, gp[0], gp[1], 10, S['glove'], S['cuff'])


def stars(out, pts):
    for i, (x, y) in enumerate(pts): star(out, x, y, '30' if i == 1 else '28')


def frame(pose):
    out = L(W, H)
    if pose == 'knock':
        legs(out, [('leg', [(46, 100), (44, 112), (42, 120)], (42, 123)), ('leg', [(66, 100), (70, 110), (74, 118)], (75, 121))])
        trunks(out, 55, 90); torso(out, 54, 44); bear_head(out, 46, 33, 'hurt')
        arms(out, 54, 44, (14, 30), (100, 22))
        for (a, b, c, d) in ((60, 10, 66, 6), (68, 18, 74, 16), (24, 12, 20, 8)): out.line(a, b, c, d, '30')
    elif pose == 'fall':
        legs(out, [('leg', [(46, 102), (42, 108)], (40, 110)), ('leg', [(66, 102), (70, 106)], (72, 107)), ('sole', 38, 112), ('sole', 74, 108)])
        trunks(out, 56, 94, .8); torso(out, 56, 62, .75); bear_head(out, 58, 52, 'hurt')
        arms(out, 56, 62, (10, 66), (104, 60), .75)
        for x in (24, 54, 84): out.line(x, 22, x+2, 18, '30')
    elif pose in ('down1', 'down2'):
        t = 1 if pose == 'down2' else 0
        legs(out, [('sole', 38, 118), ('sole', 74, 118-t)])
        trunks(out, 56, 104, .5); torso(out, 56, 86-t, .42); bear_head(out, 56, 78-t, 'dizzy' if not t else 'hurt')
        arms(out, 56, 86-t, (12, 108), (100, 106+t), .42)
        stars(out, [(40, 58), (56, 54), (72, 58)] if not t else [(44, 56), (60, 53), (74, 60)])
    elif pose == 'wobble':
        legs(out, [('leg', [(46, 102), (52, 112), (44, 120)], (42, 123)), ('leg', [(66, 102), (60, 112), (68, 120)], (70, 123))])
        trunks(out, 56, 94); torso(out, 56, 50, .95); bear_head(out, 57, 46, 'dizzy')
        arms(out, 56, 50, (40, 104), (72, 104), .95)
    elif pose == 'sit':
        legs(out, [('sole', 36, 116), ('sole', 76, 116)])
        trunks(out, 56, 102, .7); torso(out, 56, 66, .85); bear_head(out, 56, 58, 'dizzy')
        arms(out, 56, 66, (16, 112), (96, 112), .85)
        stars(out, [(40, 34), (56, 30), (72, 34)])
    elif pose in ('slump1', 'slump2'):
        s = 1 if pose == 'slump1' else -1
        legs(out, [('sole', 36, 116), ('sole', 76, 116)])
        trunks(out, 56, 102, .7); torso(out, 56, 68, .8); bear_head(out, 56+s*12, 64, 'dizzy', tongue=True)
        arms(out, 56, 68, (18, 112), (94, 112), .8)
        stars(out, [(56+s*12-16, 42), (56+s*12, 38), (56+s*12+16, 42)])
    elif pose == 'getup1':
        legs(out, [('leg', [(46, 100), (40, 116), (26, 122)], (24, 123)), ('leg', [(68, 100), (80, 108), (80, 120)], (81, 123))])
        trunks(out, 56, 92); torso(out, 56, 56, .92); bear_head(out, 55, 50, 'dizzy')
        arms(out, 56, 56, (20, 116), (84, 100), .92)
    elif pose == 'getup2':
        legs(out, [('leg', [(48, 100), (46, 112), (44, 120)], (43, 123)), ('leg', [(68, 100), (70, 112), (70, 120)], (71, 123))])
        trunks(out, 58, 90); torso(out, 58, 46); bear_head(out, 61, 43, 'dizzy')
        arms(out, 58, 46, (40, 92), (78, 94))
        stars(out, [(50, 14), (72, 12)])
    return out


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    import bjorn
    fr = [bjorn.frame('A', 'idle1'), bjorn.frame('A', 'hurt')] + [frame(p) for p in POSES]
    sheet(fr, 4).save('bjorn_kd_seq.png')
    bad = [p for p, f in zip(['idle1', 'hurt'] + POSES, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
