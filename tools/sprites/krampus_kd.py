"""Knockdown and get-up frames for Krampus (style A, Alpine), drawn from the same parts as krampus.py.
Pattern A "Timber": knock (birch flies off, tongue flaps) -> fall -> down1/down2 (flat on his back, hooves towards us, tongue lolling).
Pattern B "Crumple": buckle -> kneel -> fdown1/fdown2 (pitches forward, horns stuck in the canvas, tail twitching).
Shared get-up: getup1 (one knee) -> getup2 (wobbly, tongue out) -> idle.
Each frame also has a phase-2 (rage) recolour. 112x136 logical frame (build with L.MX, L.MY = 8, 8)."""
import math
from px import L, star, sheet
from krampus import taper, shag, glove, horns, recolor, SPEC, W, H

S = SPEC['A']
k = '0F'
BASE, HI = S['base'], S['hi']
TW = S['tw']
POSES_A = ['knock', 'fall', 'down1', 'down2']
POSES_B = ['buckle', 'kneel', 'fdown1', 'fdown2']
POSES_UP = ['getup1', 'getup2']
POSES = POSES_A + POSES_B + POSES_UP


def head(out, hx, hy, mode, tg=(0, 0), rage=False, horns_on=True):
    if horns_on: horns(out, S, hx, hy, rage)
    hd = L(W, H)
    for s in (-1, 1): hd.poly([(hx+s*8, hy-4), (hx+s*21, hy-6), (hx+s*20, hy-2), (hx+s*8, hy+1)], BASE)
    shag(hd, hx, hy, 11, 13, BASE, n=10, ln=2.5, arc=(math.pi*1.05, math.pi*1.95))
    hd.ell(hx, hy+6, 8.5, 7.5, S['face'], clip=True)
    hd.poly([(hx-7, hy+10), (hx-4, hy+22), (hx-1, hy+18), (hx, hy+26), (hx+1, hy+18), (hx+4, hy+22), (hx+7, hy+10)], BASE)
    hd.outline()
    for s in (-1, 1): hd.line(hx+s*10, hy-4, hx+s*18, hy-5, HI, 0)
    if mode == 'hurt':
        for sx, d in ((-5, 1), (5, -1)):
            hd.set(hx+sx-d, hy-5, k); hd.set(hx+sx, hy-4, k); hd.set(hx+sx+d, hy-3, k); hd.set(hx+sx, hy-2, k); hd.set(hx+sx-d, hy-1, k)
    else:
        for sx in (-5, 5):
            for d in (-1, 0, 1): hd.set(hx+sx+d, hy-3+d, k); hd.set(hx+sx+d, hy-3-d, k)
    hd.set(hx-2, hy+4, k); hd.set(hx+2, hy+4, k)
    hd.ell(hx, hy+10, 5, 3, k)
    for sx in (-4, 3): hd.rect(hx+sx, hy+9, 1, 3, S['fang'])
    tgx, tgl = tg; ln = 10+tgl
    tl = L(W, H); tp = [(hx, hy+10), (hx+tgx*.4, hy+10+ln*.5), (hx+tgx, hy+10+ln)]
    taper(tl, tp, 2.2, 2.6, S['tongue']); tl.outline(); tl.path([(p[0], p[1]+1) for p in tp[:-1]], '06'); hd.over(tl)
    out.over(hd)


def back_of_head(out, hx, hy, rage=False):
    """face down: we see the back of his shaggy head, horns driven down into the canvas"""
    hb = L(W, H); horns(hb, S, hx, hy, rage)
    fl = L(W, H)
    for y in range(hb.h):
        for x in range(hb.w):
            c = hb.a[y][x]
            if c is None: continue
            ny = 2*(hy+hb.oy) - y + 4
            if 0 <= ny < fl.h: fl.a[ny][x] = c
    out.over(fl)
    hd = L(W, H)
    for s_ in (-1, 1): hd.poly([(hx+s_*8, hy+2), (hx+s_*20, hy+5), (hx+s_*19, hy+8), (hx+s_*8, hy+7)], BASE)
    shag(hd, hx, hy, 12, 11, BASE, n=12, ln=2.5)
    hd.outline()
    for i in range(-2, 3): hd.line(hx+i*4, hy-6, hx+i*4+1, hy-1, HI, 0, clip=True)
    out.over(hd)


def torso(out, tx, ty, ry=21):
    to = L(W, H)
    shag(to, tx, ty, TW, ry, BASE, n=18, ln=3.5)
    for s in (-1, 1): shag(to, tx+s*(TW-1), ty-ry*.76, 12, 10*ry/21, BASE, n=8, ln=3, arc=(math.pi*(1.0 if s < 0 else 1.5), math.pi*(1.6 if s < 0 else 2.1)))
    to.ell(tx, ty-4*ry/21, TW*.55, 12*ry/21, HI, clip=True); to.ell(tx+2, ty-2*ry/21, TW*.42, 9*ry/21, BASE, clip=True)
    to.outline()
    to.rect(tx-TW+3, ty+12*ry/21, TW*2-6, 3, k)                     # belt
    for i in range(9):                                               # chain across the chest
        x = tx-18+i*4.2; y = ty-13*ry/21+i*3*ry/21
        to.set(x, y, S['chain']); to.set(x+1, y, S['chain']); to.set(x, y+1, k)
    for s in (-1, 1):                                                # bells
        bx, by = tx+s*9, ty+17*ry/21
        to.poly([(bx-3, by), (bx+3, by), (bx+4, by+6), (bx-4, by+6)], S['chain']); to.line(bx-4, by+6, bx+4, by+6, k, 0)
    out.over(to)


def legs(out, items):
    lg = L(W, H)
    for it in items:
        if it[0] == 'leg':
            _, (hx_, hy_), (kx, ky), (fx, fy) = it
            taper(lg, [(hx_, hy_), (kx, ky)], 8, 5.5, BASE); shag(lg, (hx_+kx)/2, (hy_+ky)/2, 7, 9, BASE, n=8, ln=2.5)
            taper(lg, [(kx, ky), (fx, fy)], 4.2, 2.8, BASE); lg.ell(fx, fy+1.5, 4.5, 2.6, k)
        elif it[0] == 'knee':
            _, x, y = it; shag(lg, x, y, 8, 6, BASE, n=8, ln=2)
        else:                                                         # hoof sole towards us
            _, x, y = it; taper(lg, [(x, y-10), (x, y-2)], 6, 4, BASE); lg.ell(x, y, 5.5, 4, k)
    lg.outline()
    for it in items:
        if it[0] == 'sole': _, x, y = it; lg.line(x, y-3, x, y+3, '00', 0)
    out.over(lg)


def arms(out, tx, ty, gl, gr, ry=21):
    for i, gp in enumerate((gl, gr)):
        s = -1 if i == 0 else 1
        shx, shy = tx+s*(TW-2), ty-14*ry/21
        el = (tx+s*(TW+4), ty+6) if gp[1] > ty else (tx+s*(TW+8), ty-10)
        ar = L(W, H)
        taper(ar, [(shx, shy), el], 6, 4.6, BASE); shag(ar, (shx+el[0])/2, (shy+el[1])/2, 5, 7, BASE, n=6, ln=2)
        taper(ar, [el, gp], 4.4, 3.6, BASE); ar.outline(); out.over(ar)
        glove(out, gp[0], gp[1], 7.6, S['glove'])


def birch(out, x0, y0, x1, y1):
    bz = L(W, H); ang = math.atan2(y1-y0, x1-x0); ln = math.dist((x0, y0), (x1, y1))
    for kk in range(-2, 3):
        a = ang+kk*.13; bz.line(x0, y0, x0+math.cos(a)*ln, y0+math.sin(a)*ln, S['twig'][0], .6)
    bz.outline()
    for kk in range(-2, 3):
        a = ang+kk*.13; bz.set(x0+math.cos(a)*ln, y0+math.sin(a)*ln, S['twig'][1])
    bz.rect(x0+math.cos(ang)*8-2, y0+math.sin(ang)*8-1, 5, 3, '16'); out.over(bz)


def tail(out, x, y, up=0):
    tl = L(W, H); pts = [(x, y), (x+10, y-4-up), (x+16, y-14-up*2), (x+14, y-24-up*2)]
    taper(tl, pts, 2.0, 1.2, BASE); shag(tl, pts[-1][0], pts[-1][1]-2, 3, 4, HI, n=6, ln=2); tl.outline(); out.over(tl)


def stars(out, pts):
    for i, (x, y) in enumerate(pts): star(out, x, y, '30' if i == 1 else '28')


def frame(pose, rage=False):
    out = L(W, H)
    if pose == 'knock':
        tail(out, 66, 92)
        legs(out, [('leg', (42, 90), (36, 106), (38, 130)), ('leg', (62, 90), (72, 104), (76, 128))])
        torso(out, 52, 74); head(out, 44, 48, 'hurt', tg=(-12, 6), rage=rage)
        arms(out, 52, 74, (14, 46), (98, 34))
        birch(out, 86, 18, 106, 4)
        for (a, b, c, d) in ((60, 14, 66, 10), (24, 16, 20, 12), (30, 26, 25, 24)): out.line(a, b, c, d, '30')
    elif pose == 'fall':
        legs(out, [('sole', 40, 124), ('sole', 72, 120)])
        torso(out, 56, 96, 15); head(out, 58, 72, 'hurt', tg=(8, 4), rage=rage)
        arms(out, 56, 96, (12, 92), (100, 86), 15)
        for x in (26, 56, 86): out.line(x, 22, x+2, 18, '30')
    elif pose in ('down1', 'down2'):
        t = 1 if pose == 'down2' else 0
        birch(out, 84, 132, 108, 124)
        legs(out, [('sole', 42, 130), ('sole', 70, 130-t)])
        torso(out, 56, 112, 9); head(out, 56, 94-t, 'dizzy' if not t else 'hurt', tg=(8+t*2, 6), rage=rage)
        arms(out, 56, 112, (12, 122), (100, 122-t), 9)
        stars(out, [(40, 56), (56, 52), (72, 56)] if not t else [(44, 54), (60, 51), (74, 58)])
    elif pose == 'buckle':
        tail(out, 70, 98)
        legs(out, [('leg', (46, 100), (56, 116), (42, 130)), ('leg', (66, 100), (58, 116), (72, 130))])
        torso(out, 56, 84, 19); head(out, 58, 56, 'dizzy', tg=(2, 10), rage=rage)
        arms(out, 56, 84, (40, 118), (74, 118), 19)
    elif pose == 'kneel':
        tail(out, 70, 104, 2)
        legs(out, [('knee', 44, 128), ('knee', 68, 128)])
        torso(out, 56, 98, 18); head(out, 56, 70, 'dizzy', tg=(3, 12), rage=rage)
        arms(out, 56, 98, (28, 128), (84, 128), 18)
        stars(out, [(40, 32), (56, 28), (72, 32)])
    elif pose in ('fdown1', 'fdown2'):
        t = 3 if pose == 'fdown2' else 0
        tail(out, 62, 96, 6+t)
        legs(out, [('knee', 42, 104), ('knee', 70, 104)])
        torso(out, 56, 108, 11)
        back_of_head(out, 56, 102, rage)
        arms(out, 56, 108, (14, 126), (98, 126), 11)
        stars(out, [(40, 88), (56, 84), (72, 88)] if not t else [(44, 86), (60, 83), (74, 90)])
    elif pose == 'getup1':
        tail(out, 70, 96)
        legs(out, [('leg', (46, 96), (38, 124), (22, 132)), ('leg', (66, 96), (80, 108), (80, 130))])
        torso(out, 56, 82, 20); head(out, 55, 50, 'dizzy', tg=(2, 8), rage=rage)
        arms(out, 56, 82, (20, 126), (84, 106), 20)
    elif pose == 'getup2':
        tail(out, 72, 92)
        legs(out, [('leg', (48, 92), (42, 110), (44, 130)), ('leg', (68, 92), (74, 110), (70, 130))])
        torso(out, 58, 76); head(out, 61, 46, 'dizzy', tg=(5, 10), rage=rage)
        arms(out, 58, 76, (36, 106), (80, 108))
        stars(out, [(50, 6), (72, 4)])
    if rage: out = recolor(out, S)
    return out


if __name__ == '__main__':
    from PIL import Image
    L.MX, L.MY = 8, 8
    import krampus
    names = ['idle1', 'hurt'] + POSES
    fr = [krampus.frame('A', 'idle1'), krampus.frame('A', 'hurt')] + [frame(p) for p in POSES]
    rg = [krampus.frame('A', 'idle1', rage=True), krampus.frame('A', 'hurt', rage=True)] + [frame(p, rage=True) for p in POSES]
    a = sheet(fr, 4); b = sheet(rg, 4)
    im = Image.new('RGBA', (a.width, a.height*2), (0, 0, 0, 0)); im.paste(a, (0, 0)); im.paste(b, (0, a.height)); im.save('krampus_kd_seq.png')
    bad = [p for p, f in zip(names, fr) if any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))]
    print(len(fr), fr[0].w, fr[0].h, 'edge:', bad)
