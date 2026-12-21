"""Knockdown and get-up frames for Snowball Sam (style A, Top Hat), drawn from the same parts as sam.py.
Pattern A "Timber": knock (hat flies off) -> fall -> down1/down2 (flat on his back, bottom ball nearest).
Pattern B "Crumple": buckle (head sinks) -> topple (head tumbles off) -> fdown1/fdown2 (fallen apart in a heap).
Shared get-up: getup1 (rebuilds himself, putting his head back on) -> getup2 (wobbly, hat crooked) -> idle.
80x104 logical frame like sam.py (build with L.MX, L.MY = 8, 8)."""
from px import L, star, sheet
from sam import ball, face_A, hat_A, mitten, decor_A, W, H

POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['buckle', 'topple', 'fdown1', 'fdown2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def twig(out, sx, sy, gx, gy, side, mit=True):
    a = L(W, H); a.line(sx, sy, gx, gy, '0F', 1); mx, my = sx+(gx-sx)*.5, sy+(gy-sy)*.5
    a.line(mx, my, mx+side*2, my-4, '0F', 0); a.outline(); out.over(a)
    if mit: mitten(out, gx, gy, 6.2, '16', '30', side)


def snowman(out, balls, face, hands, hat=None, stars=None, hat_free=None, shoulders=1, decor=True):
    """balls: [(cx,cy,rx,ry)] bottom..head; hands: ((gx,gy),(gx,gy)) from the ball index `shoulders`"""
    for i, (cx, cy, rx, ry) in enumerate(balls):
        ball(out, cx, cy, rx, ry)
        if i == 1 and decor:                                           # scarf on the middle ball
            decor_A(out, 1, int(cx), int(cy-ry+12))                    # his striped scarf and coal buttons
    hx, hy, hrx, hry = balls[-1]
    if face: face_A(out, int(hx), int(hy), face)
    if hat is not None: hat_A(out, int(hx), int(hy), hat)
    if hat_free: hat_A(out, int(hat_free[0]), int(hat_free[1]), (0, 0))
    if hands:
        cx, cy, rx, ry = balls[shoulders]
        for side, (gx, gy) in ((-1, hands[0]), (1, hands[1])):
            twig(out, cx+side*(rx-2), cy-2, gx, gy, side)
    if stars:
        for i, (x, y) in enumerate(stars): star(out, x, y, '30' if i == 1 else '28')


def frame(pose):
    out = L(W, H)
    if pose == 'knock':
        snowman(out, [(39, 86, 19, 17), (37, 60, 13, 12), (30, 37, 10, 10)], 'hurt', ((12, 32), (66, 28)), hat=(16, -8))
        for (a, b, c, d) in ((46, 24, 52, 20), (52, 32, 58, 30), (16, 18, 11, 14)): out.line(a, b, c, d, '30')
    elif pose == 'fall':
        snowman(out, [(40, 89, 19, 14), (42, 70, 13, 10), (44, 54, 10, 8.5)], 'hurt', ((12, 52), (70, 48)), hat_free=(60, 38))
        for x in (16, 36, 58): out.line(x, 30, x+2, 26, '30')
    elif pose in ('down1', 'down2'):
        t = 1 if pose == 'down2' else 0
        snowman(out, [(40, 93, 19, 10), (40, 83, 13, 7), (40, 74, 10, 6.5)], 'dizzy' if not t else 'hurt', ((9, 92), (71, 90-t)),
                hat_free=(66, 108), stars=[(26, 60), (40, 56), (54, 60)] if not t else [(30, 58), (44, 55), (56, 62)])
    elif pose == 'buckle':
        snowman(out, [(40, 89, 19, 14), (40, 70, 13, 10), (41, 53, 10, 10)], 'dizzy', ((24, 84), (57, 85)), hat=(4, 5))
    elif pose == 'topple':
        snowman(out, [(39, 89, 19, 14), (35, 71, 13, 10.5)], None, ((16, 82), (58, 64)), decor=True)
        h = L(W, H); ball(h, 60, 56, 10, 10); out.over(h); face_A(out, 60, 56, 'hurt')
        hat_A(out, 66, 26, (0, 0))
        for (a, b, c, d) in ((70, 46, 75, 44), (72, 54, 77, 54)): out.line(a, b, c, d, '30')
    elif pose in ('fdown1', 'fdown2'):
        t = 1 if pose == 'fdown2' else 0
        b = L(W, H)
        ball(b, 42, 89, 19, 14); ball(b, 63, 95, 11, 8)                # bottom ball, middle ball rolled away
        out.over(b)
        twig(out, 54, 94, 75, 86-t, 1); twig(out, 70, 94, 76, 100, 1, mit=False)
        hd = L(W, H); ball(hd, 20, 93, 10, 9); out.over(hd); face_A(out, 20, 93, 'dizzy')
        hat_A(out, 48, 82, (0, 0))                                     # hat landed on top of the heap
        for i, (x, y) in enumerate([(10, 76), (20, 72), (30, 76)] if not t else [(12, 74), (24, 71), (32, 78)]):
            star(out, x, y, '30' if i == 1 else '28')
    elif pose == 'getup1':
        snowman(out, [(40, 86, 19, 17), (40, 61, 13, 12)], None, ((31, 34), (49, 34)))
        h = L(W, H); ball(h, 40, 28, 10, 10); out.over(h); face_A(out, 40, 28, 'dizzy')
        mitten(out, 31, 34, 6.2, '16', '30', -1); mitten(out, 49, 34, 6.2, '16', '30', 1)
        hat_A(out, 66, 108, (0, 0))
    elif pose == 'getup2':
        snowman(out, [(40, 86, 19, 17), (41, 61, 13, 12), (43, 40, 10, 10)], 'dizzy', ((24, 72), (58, 74)), hat=(5, 4),
                stars=[(34, 8), (52, 6)])
    return out


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    import sam
    fr = [sam.frame('A', 'idle1'), sam.frame('A', 'hurt')] + [frame(p) for p in POSES]
    sheet(fr, 4).save('sam_kd_seq.png')
    bad = [p for p, f in zip(['idle1', 'hurt'] + POSES, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
