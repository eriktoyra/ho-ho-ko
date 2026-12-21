"""Knockdown and get-up frames for Billy Yule (style A, Classic Julbock), drawn from the same parts as billy.py.
Pattern A "Timber": knock -> fall -> down1/down2 (on his back, legs kicking in the air like a goat).
Pattern B "Crumple": wobble (newborn-foal legs) -> splits -> fdown1/fdown2 (flopped chin-first on the canvas).
Shared get-up: getup1 (one knee) -> getup2 (knock-kneed wobble) -> idle.
80x112 logical frame like billy.py (build with L.MX, L.MY = 8, 8)."""
from px import L, star, sheet
from billy import head, glove, straw, BODY, SPEC, W, H

ST = 'A'
S = SPEC[ST]
DK, MD, LT = BODY
POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['wobble', 'splits', 'fdown1', 'fdown2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def goat(out, tx, ty, hx, hy, mode, gl, gr, legs, rx=9, ry=12, stars=None, low=False, shorts_dy=10, legs_front=False, arms_back=False):
    lg = L(W, H)
    for pts, hoof in legs:
        lg.ell(pts[0][0], pts[0][1]+2, 4, 5, MD)
        lg.path(pts, MD, 1.8)
        lg.ell(hoof[0], hoof[1], 3, 2.2, S['hoof'])
    lg.outline()
    for i, (pts, hoof) in enumerate(legs):                            # red ribbons above the hooves
        x0, y0 = pts[-1]; x1, y1 = pts[-2]
        rx_, ry_ = x0+(x1-x0)*.25, y0+(y1-y0)*.25
        lg.rect(rx_-2, ry_-1, 5, 2, '16', clip=True)
    if not legs_front: out.over(lg)
    sh = L(W, H); sx, sy = tx, ty+shorts_dy                           # shorts
    sh.poly([(sx-9, sy), (sx+9, sy), (sx+11, sy+9), (sx+1, sy+9), (sx, sy+5), (sx-1, sy+9), (sx-11, sy+9)], S['shorts'][0])
    sh.rect(sx-10, sy, 21, 2, S['shorts'][1], clip=True); sh.outline(); out.over(sh)
    to = L(W, H); to.ell(tx, ty, rx, ry, MD); straw(to, tx, ty, rx, ry, DK, 3)
    to.rect(tx-rx, ty-ry*.75, rx*2+1, 2, '16', clip=True); to.outline(); out.over(to)
    nk = L(W, H); nk.line(tx, ty-ry+2, hx, hy+8, MD, 3); nk.rect(hx-4, hy+12, 9, 2, '16', clip=True); nk.outline(); out.over(nk)
    if legs_front: out.over(lg)
    if not arms_back: head(out, ST, int(hx), int(hy), mode, low=low)
    for i, gp in enumerate((gl, gr)):
        s = -1 if i == 0 else 1
        shx, shy = tx+s*(rx-1), ty-ry+4
        ar = L(W, H); ar.line(shx, shy, gp[0], gp[1], MD, 1.6); ar.outline()
        ar.ell(shx+(gp[0]-shx)*.75, shy+(gp[1]-shy)*.75, 2, 2, '16', clip=True)
        out.over(ar); glove(out, gp[0], gp[1], 6.4, S['gl'])
    if arms_back: head(out, ST, int(hx), int(hy), mode, low=low)
    if stars:
        for i, (x, y) in enumerate(stars): star(out, x, y, '30' if i == 1 else '28')


def frame(pose):
    out = L(W, H)
    if pose == 'knock':
        goat(out, 39, 58, 31, 27, 'hurt', (14, 26), (66, 22),
             [([(36, 74), (33, 90), (31, 100), (29, 107)], (29, 108)), ([(44, 74), (48, 88), (50, 98), (53, 104)], (53, 105))])
        for (a, b, c, d) in ((48, 10, 54, 6), (56, 18, 62, 16), (12, 12, 8, 8)): out.line(a, b, c, d, '30')
    elif pose == 'fall':
        goat(out, 40, 70, 45, 46, 'hurt', (12, 50), (68, 44),
             [([(36, 80), (30, 88), (26, 92), (21, 94)], (20, 94)), ([(44, 80), (51, 86), (56, 88), (61, 88)], (62, 88))], ry=10)
        for x in (16, 38, 60): out.line(x, 22, x+2, 18, '30')
    elif pose in ('down1', 'down2'):
        t = 2 if pose == 'down2' else 0
        goat(out, 40, 92, 40, 74, 'dizzy' if not t else 'hurt', (10, 100), (70, 100),
             [([(34, 94), (24, 88), (16, 80-t), (10, 72-t)], (9, 71-t)), ([(46, 94), (56, 88), (64, 80+t), (70, 72+t)], (71, 71+t))],
             rx=12, ry=7, shorts_dy=2, legs_front=True,
             stars=[(26, 46), (40, 42), (54, 46)] if not t else [(30, 44), (44, 41), (56, 48)])
    elif pose == 'wobble':
        goat(out, 40, 62, 42, 37, 'dizzy', (28, 80), (53, 81),
             [([(36, 78), (41, 90), (36, 100), (27, 107)], (27, 108)), ([(44, 78), (39, 90), (44, 100), (53, 107)], (53, 108))])
    elif pose == 'splits':
        goat(out, 40, 86, 40, 60, 'dizzy', (22, 102), (58, 102),
             [([(36, 98), (24, 103), (14, 106), (6, 107)], (5, 108)), ([(44, 98), (56, 103), (66, 106), (74, 107)], (75, 108))],
             ry=11, stars=[(26, 34), (40, 30), (54, 34)])
    elif pose in ('fdown1', 'fdown2'):
        t = 2 if pose == 'fdown2' else 0
        goat(out, 40, 82, 40, 92, 'dizzy' if not t else 'hurt', (14, 104), (66, 104-t),
             [([(36, 82), (34, 78), (33, 76), (32, 75-t)], (32, 74-t)), ([(44, 82), (46, 78), (47, 76), (48, 75)], (48, 74))],
             ry=8, shorts_dy=-2, low=True, arms_back=True,
             stars=[(26, 66), (40, 62), (54, 66)] if not t else [(30, 64), (44, 61), (56, 68)])
    elif pose == 'getup1':
        goat(out, 40, 70, 39, 44, 'dizzy', (20, 102), (54, 86),
             [([(36, 84), (34, 98), (30, 104), (24, 107)], (23, 108)), ([(44, 84), (52, 90), (52, 100), (53, 107)], (53, 108))])
    elif pose == 'getup2':
        goat(out, 41, 60, 43, 34, 'dizzy', (28, 70), (55, 72),
             [([(37, 76), (40, 90), (36, 100), (32, 107)], (32, 108)), ([(45, 76), (43, 90), (47, 100), (51, 107)], (51, 108))],
             stars=[(34, 6), (52, 4)])
    return out


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    import billy
    fr = [billy.frame('A', 'idle1'), billy.frame('A', 'hurt')] + [frame(p) for p in POSES]
    sheet(fr, 4).save('billy_kd_seq.png')
    bad = [p for p, f in zip(['idle1', 'hurt'] + POSES, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
