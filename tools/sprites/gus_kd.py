"""Knockdown and get-up frames for Gingerbread Gus (style A), drawn from the same parts as gus.py.
Pattern A "Timber": knock -> fall -> down1/down2 (flat on his back, feet towards us).
Pattern B "Crumple": buckle -> kneel -> fdown1/fdown2 (face down towards us).
Shared get-up: getup1 (one knee) -> getup2 (wobbly stand) -> idle.
64x96 logical frame like gus.py (build with L.MX, L.MY = 8, 8); feet/floor on the bottom rows."""
from px import L, star, sheet
from gus import shaded_ell, glove, face, head_decor, torso_decor, SPEC

ST = 'A'
S = SPEC[ST]
SH, BASE, HI = S['body']
GLOVE = S['glove']
POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['buckle', 'kneel', 'fdown1', 'fdown2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def icing_zig(l, x0, x1, y):
    for i, x in enumerate(range(int(x0), int(x1)+1)): l.set(x, y + (i % 2), '30', clip=True)


def leg(l, pts, foot, s, sole=False, fr=(6.5, 3.8)):
    """a stubby gingerbread leg along pts, ending in a rounded foot at `foot`"""
    l.path(pts, BASE, 4.5)
    l.ell(foot[0], foot[1], fr[0], fr[1], BASE)


def leg_icing(l, foot, sole=False, fr=(6.5, 3.8)):
    fx, fy = foot
    if sole: l.ell(fx, fy, fr[0]-2.5, fr[1]-1.5, SH, clip=True); icing_zig(l, fx-3, fx+3, fy)
    else: icing_zig(l, fx-4, fx+4, fy-5)


def body(out, tx, ty, rx, ry, hx, hy, hrx, hry, fmode, gl, gr, sh_l, sh_r, legs_fn, stars=None, decor=True, face_on=True, back=False):
    lg = L(); feet = legs_fn(lg); lg.outline()
    for f in feet: leg_icing(lg, *f)
    out.over(lg)
    sr = L()                                                           # shorts
    sr.ell(tx, ty+ry*.75, rx+1, ry*.45, S['shorts']); sr.rect(tx-rx, ty+ry*.4, rx*2, 2, '30', clip=True); sr.outline(); out.over(sr)
    to = L(); shaded_ell(to, tx, ty, rx, ry, SH, BASE, HI); to.outline()
    if decor and not back: torso_decor(ST, to, int(tx), int(ty))
    out.over(to)
    hd = L(); shaded_ell(hd, hx, hy, hrx, hry, SH, BASE, HI); hd.outline()
    if not back:
        icing_zig(hd, hx-hrx*.6, hx+hrx*.6, hy-hry*.75)
        if face_on: face(hd, hx, hy, fmode, ST)
    else:
        icing_zig(hd, hx-hrx*.6, hx+hrx*.6, hy+hry*.3)                 # icing seen on the back of his head
    out.over(hd)
    for (sx, sy), (gx, gy) in ((sh_l, gl), (sh_r, gr)):
        ar = L(); ar.line(sx, sy, gx, gy, BASE, S['arm']); ar.outline()
        mx, my = sx+(gx-sx)*.62, sy+(gy-sy)*.62
        for d in (-2, -1, 0, 1, 2): ar.set(int(mx)+d, int(my)+(d % 2), '30', clip=True)
        out.over(ar); glove(out, gx, gy, S['gr'], GLOVE)
    if stars:
        for i, (x, y) in enumerate(stars): star(out, x, y, '30' if i == 1 else '28')


def frame(pose):
    out = L()
    if pose == 'knock':        # snapped back by the hit: head thrown back, arms flung up, one heel up
        def lg(l):
            leg(l, [(28, 62), (25, 75), (21, 88)], (20, 90), -1)
            leg(l, [(36, 62), (40, 74), (45, 85)], (46, 87), 1)
            return [((20, 90),), ((46, 87),)]
        body(out, 31, 51, 12, 13, 25, 25, 13, 13, 'hurt', (8, 20), (54, 16), (21, 44), (41, 44), lg)
        for (a, b, c, d) in ((40, 8, 44, 4), (46, 12, 51, 10), (14, 8, 10, 4)): out.line(a, b, c, d, '30')
    elif pose == 'fall':       # falling backwards: shorter, feet kicking up towards us, arms up
        def lg(l):
            leg(l, [(27, 66), (22, 74), (18, 80)], (17, 82), -1, fr=(7, 4.4))
            leg(l, [(37, 66), (42, 72), (46, 76)], (47, 78), 1, fr=(7, 4.4))
            return [((17, 82), True, (7, 4.4)), ((47, 78), True, (7, 4.4))]
        body(out, 32, 58, 12, 10, 31, 41, 13, 10, 'hurt', (6, 34), (58, 30), (22, 52), (42, 52), lg)
        for x in (10, 30, 52): out.line(x, 22, x+2, 18, '30')
    elif pose in ('down1', 'down2'):   # flat on his back, soles towards us, arms splayed on the canvas
        tw = 1 if pose == 'down2' else 0
        def lg(l):
            leg(l, [(27, 80), (23, 84)], (22, 87), -1, fr=(6, 4.2))
            leg(l, [(37, 80), (41, 84)], (42, 87-tw), 1, fr=(6, 4.2))
            return [((22, 87), True, (6, 4.2)), ((42, 87-tw), True, (6, 4.2))]
        st = [(20, 52), (32, 49), (44, 52)] if not tw else [(24, 50), (38, 48), (46, 54)]
        body(out, 32, 75, 14, 6.5, 32, 64, 13, 7.5, 'hurt', (8, 78-tw), (56, 78), (20, 73), (44, 73), lg, stars=st)
    elif pose == 'buckle':     # knees give way, arms go limp, head drops forward
        def lg(l):
            leg(l, [(28, 68), (30, 78), (22, 89)], (21, 90), -1)
            leg(l, [(36, 68), (34, 78), (42, 89)], (43, 90), 1)
            return [((21, 90),), ((43, 90),)]
        body(out, 32, 58, 12, 12, 33, 35, 13, 13, 'dizzy', (19, 70), (45, 72), (22, 51), (42, 51), lg)
    elif pose == 'kneel':      # down on both knees, gloves on the canvas
        def lg(l):
            l.ell(25, 87, 6, 4, BASE); l.ell(39, 87, 6, 4, BASE)
            return []
        body(out, 32, 70, 12, 11, 33, 48, 13, 12, 'dizzy', (16, 86), (48, 86), (22, 64), (42, 64), lg, stars=[(20, 30), (33, 27), (46, 31)])
    elif pose in ('fdown1', 'fdown2'):  # face down towards us: top of the head nearest, feet up behind
        tw = 1 if pose == 'fdown2' else 0
        def lg(l):
            l.ell(24, 62-tw, 4.5, 3.5, BASE); l.ell(40, 62, 4.5, 3.5, BASE)
            return []
        body(out, 32, 72, 12, 6.5, 32, 82, 14, 9, 'hurt', (8, 86), (56, 86-tw), (21, 74), (43, 74), lg, back=True,
             stars=[(18, 64), (32, 60), (46, 64)] if not tw else [(22, 62), (36, 58), (48, 66)])
    elif pose == 'getup1':     # up on one knee, pushing off the canvas with one glove
        def lg(l):
            l.path([(28, 72), (22, 84), (10, 88)], BASE, 4.5); l.ell(9, 89, 5, 3, BASE)        # kneeling leg
            leg(l, [(37, 72), (45, 76), (45, 88)], (46, 90), 1)                               # foot planted
            return [((46, 90),)]
        body(out, 32, 62, 12, 12, 31, 38, 13, 13, 'dizzy', (16, 84), (47, 72), (22, 55), (42, 55), lg)
    elif pose == 'getup2':     # standing again, knees bent, wobbly
        def lg(l):
            leg(l, [(28, 66), (24, 78), (21, 89)], (20, 90), -1)
            leg(l, [(36, 66), (41, 78), (43, 89)], (44, 90), 1)
            return [((20, 90),), ((44, 90),)]
        body(out, 33, 55, 12, 13, 35, 29, 13, 13, 'dizzy', (19, 60), (47, 61), (23, 48), (43, 48), lg, stars=[(26, 10), (40, 8)])
    return out


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    fr = [frame(p) for p in POSES]
    sheet(fr, 4).save('gus_kd.png')
    bad = [p for p, f in zip(POSES, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
