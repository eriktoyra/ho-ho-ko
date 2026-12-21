"""Knockdown and get-up frames for Captain Crackjaw (style A, Royal Guard), drawn from the same parts as crack.py.
Pattern A "Timber": knock (jaw flies open, shako knocked off) -> fall (stiff as a plank) -> down1/down2 (flat, boot soles towards us).
Pattern B "Crumple": bow (folds at the waist like a wound-down toy) -> sit (sits down hard, legs straight out) -> slump1/slump2.
Shared get-up: getup1 (one knee) -> getup2 (stiff wobble, shako crooked) -> idle.
80x120 logical frame like crack.py (build with L.MX, L.MY = 8, 8)."""
from px import L, star, sheet
from crack import head, hat, glove, SPEC, W, H

S = SPEC['A']
k = '0F'
POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['bow', 'sit', 'slump1', 'slump2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def soldier(out, cx, cy, ch, legs, hd, gl, gr, tw=28, hat_at=None, hat_free=None, stars=None, soles=(), jaw=0, chips=False):
    """legs: [(pants_pts, boot_pts)]; soles: [(x, y)] boot soles facing us; hd: (hx, hy, mode)"""
    lg = L(W, H)
    for pants, boot in legs:
        lg.path(pants, S['pants'], 4.2)
        if boot: lg.path(boot, k, 4.6)
    for (x, y) in soles: lg.ell(x, y, 6, 4.5, k)
    lg.outline()
    for pants, boot in legs: lg.line(pants[0][0]+2, pants[0][1], pants[-1][0]+2, pants[-1][1], S['stripe'], 0, clip=True)
    for (x, y) in soles: lg.ell(x, y, 3.6, 2.6, '10'); lg.rect(x-3, y-1, 7, 1, k)
    out.over(lg)
    co = L(W, H)                                                      # red coat, white crossbelts, gold buckle
    co.rect(cx-tw/2, cy, tw, ch, S['coat'])
    co.poly([(cx-tw/2, cy+ch-2), (cx+tw/2, cy+ch-2), (cx+tw/2+3, cy+ch+6), (cx-tw/2-3, cy+ch+6)], S['coat'])
    co.rect(cx-tw/2, cy+ch-2, tw, 3, S['belt'], clip=True); co.rect(cx-2, cy+ch-2, 4, 3, S['trim'], clip=True)
    co.line(cx-tw/2+1, cy+1, cx+tw/2-1, cy+ch-3, S['belt'], 1.4, clip=True)
    co.line(cx+tw/2-1, cy+1, cx-tw/2+1, cy+ch-3, S['belt'], 1.4, clip=True)
    co.ell(cx, cy+ch/2, 2.4, 2.4, S['trim'], clip=True)
    co.outline()
    for s in (-1, 1):
        ep = L(W, H); ep.ell(cx+s*tw/2, cy+2, 6, 3, S['trim']); ep.outline()
        for d in (-4, -1, 2): ep.rect(cx+s*tw/2+d, cy+5, 1, 3, S['trim'])
        co.over(ep)
    out.over(co)
    hx, hy, mode = hd
    head(out, S, int(hx), int(hy), mode, jaw)
    if hat_at is not None: hat(out, S, int(hx+hat_at[0]), int(hy+hat_at[1]))
    if hat_free: hat(out, S, int(hat_free[0]), int(hat_free[1]))
    for i, (gx, gy) in enumerate((gl, gr)):
        s = -1 if i == 0 else 1
        shx, shy = cx+s*(tw/2-2), cy+5
        ar = L(W, H); ar.line(shx, shy, gx, gy, S['coat'], S['arm']); ar.outline()
        ar.ell(shx+(gx-shx)*.78, shy+(gy-shy)*.78, S['arm']+.5, S['arm']+.5, '30', clip=True)
        out.over(ar); glove(out, gx, gy, 6.6, S['glove'], S['trim'])
    if chips:
        for (x, y, c) in chips: out.rect(x, y, 2, 2, c); out.set(x+2, y, k)
    if stars:
        for i, (x, y) in enumerate(stars): star(out, x, y, '30' if i == 1 else '28')


def straight_legs(bx=0, lean=0):
    return [([(35+bx, 84), (35+bx+lean, 100)], [(35+bx+lean, 102), (34+bx+lean, 116)]),
            ([(45+bx, 84), (45+bx+lean, 100)], [(45+bx+lean, 102), (46+bx+lean, 116)])]


def frame(pose):
    out = L(W, H)
    if pose == 'knock':
        soldier(out, 38, 48, 32, [([(34, 84), (32, 100)], [(32, 102), (30, 116)]), ([(44, 84), (47, 98)], [(47, 100), (50, 113)])],
                (33, 24, 'hurt'), (8, 50), (68, 38), jaw=6, hat_free=(13, 32),
                chips=[(52, 18, '36'), (58, 24, '30'), (55, 30, '16'), (62, 16, '36')])
    elif pose == 'fall':
        soldier(out, 40, 62, 24, [([(35, 92), (33, 100)], None), ([(45, 92), (47, 100)], None)], (40, 40, 'hurt'), (8, 64), (72, 60),
                soles=[(32, 106), (48, 106)], jaw=4, hat_free=(64, 30))
        for x in (14, 36, 58): out.line(x, 10, x+2, 6, '30')
    elif pose in ('down1', 'down2'):
        t = 1 if pose == 'down2' else 0
        soldier(out, 40, 88, 12, [([(35, 102), (34, 106)], None), ([(45, 102), (46, 106)], None)], (40, 70, 'dizzy' if not t else 'hurt'),
                (10, 98-t), (70, 96), soles=[(33, 112), (47, 112-t)], jaw=5, hat_free=(67, 118),
                stars=[(26, 54), (40, 50), (54, 54)] if not t else [(30, 52), (44, 49), (56, 56)])
    elif pose == 'bow':
        soldier(out, 40, 66, 18, straight_legs(), (40, 46, 'dizzy'), (30, 98), (50, 98), jaw=3, hat_at=(1, 9))
    elif pose == 'sit':
        soldier(out, 40, 74, 22, [([(35, 98), (33, 104)], None), ([(45, 98), (47, 104)], None)], (40, 50, 'dizzy'), (12, 106), (68, 106),
                soles=[(31, 110), (49, 110)], jaw=2, hat_at=(3, 2), stars=[(26, 18), (40, 14), (54, 18)])
    elif pose in ('slump1', 'slump2'):
        t = 1 if pose == 'slump2' else 0
        soldier(out, 40, 82, 14, [([(35, 100), (33, 104)], None), ([(45, 100), (47, 104)], None)], (40, 78-t, 'dizzy'), (26, 104), (54, 104-t),
                soles=[(31, 110), (49, 110)], jaw=4+t, hat_free=(13, 118),
                stars=[(26, 66), (40, 62), (54, 66)] if not t else [(30, 64), (44, 61), (56, 68)])
    elif pose == 'getup1':
        soldier(out, 40, 58, 32, [([(35, 90), (31, 104)], [(30, 106), (20, 112)]), ([(45, 90), (54, 96)], [(54, 98), (55, 114)])],
                (40, 34, 'dizzy'), (16, 108), (57, 92), jaw=2, hat_at=(2, 3))
    elif pose == 'getup2':
        soldier(out, 41, 49, 32, straight_legs(1), (43, 26, 'dizzy'), (30, 78), (53, 80), jaw=3, hat_at=(4, 4), stars=[(30, -2), (56, -2)])
    return out


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    import crack
    fr = [crack.frame('A', 'idle1'), crack.frame('A', 'hurt')] + [frame(p) for p in POSES]
    sheet(fr, 4).save('crack_kd_seq.png')
    bad = [p for p, f in zip(['idle1', 'hurt'] + POSES, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
