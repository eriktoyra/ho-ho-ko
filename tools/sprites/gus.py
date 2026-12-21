import sys, json
from px import L, part, star, twinkle, sheet

POSES = ['idle1', 'idle2', 'wind', 'punch', 'hurt', 'dizzy']

def shaded_ell(l, cx, cy, rx, ry, sh, base, hi):
    l.ell(cx, cy, rx, ry, sh)
    l.ell(cx-max(1, rx*.18), cy-max(1, ry*.18), rx*.86, ry*.86, base, clip=True)
    l.ell(cx-rx*.45, cy-ry*.45, rx*.28, ry*.22, hi, clip=True)

def glove(l, x, y, r, c, cuff='30', big=False):
    g = L(l.w, l.h)
    g.ell(x, y, r, r*.92, c)
    g.ell(x-r*.38, y-r*.4, r*.3, r*.22, '30', clip=True)
    if not big: g.rect(x-r*.55, y+r*.55, r*1.1+1, 2, cuff, clip=True)
    g.outline(); l.over(g)

def face(l, hx, hy, mode, style, ink='0F', icing='30'):
    hx, hy = int(hx), int(hy)
    ex = 5 if style != 'B' else 4
    if mode in ('normal', 'angry'):
        h = 3 if style != 'C' else 2
        for sx in (-ex-1, ex-1):
            if style == 'C':
                l.rect(hx+sx-1, hy-3, 4, 3, icing); l.rect(hx+sx+(1 if mode == 'normal' else 0), hy-2, 2, 2, ink)
            else:
                l.rect(hx+sx, hy-3, 2, h, ink)
        if style != 'C': l.set(hx-ex-1, hy-3, icing); l.set(hx+ex-1, hy-3, icing)
        if mode == 'angry':
            l.line(hx-ex-3, hy-7, hx-2, hy-5, ink); l.line(hx+ex+2, hy-7, hx+1, hy-5, ink)
    elif mode == 'grit':
        l.rect(hx-ex-2, hy-3, 4, 1, ink); l.rect(hx+ex-2, hy-3, 4, 1, ink)
        l.line(hx-ex-3, hy-6, hx-2, hy-4, ink); l.line(hx+ex+2, hy-6, hx+1, hy-4, ink)
    elif mode == 'hurt':
        for sx, d in ((-ex, 1), (ex, -1)):
            l.set(hx+sx-d, hy-5, ink); l.set(hx+sx, hy-4, ink); l.set(hx+sx+d, hy-3, ink); l.set(hx+sx, hy-2, ink); l.set(hx+sx-d, hy-1, ink)
    elif mode == 'dizzy':
        for sx in (-ex, ex):
            for d in (-1, 0, 1):
                l.set(hx+sx+d, hy-3+d, ink); l.set(hx+sx+d, hy-3-d, ink)
    # mouths
    if mode == 'normal':
        if style == 'A':
            for i, x in enumerate(range(hx-5, hx+6)): l.set(x, hy+4 + (1 if abs(x-hx) < 4 else 0), icing)
        elif style == 'B':
            l.path([(hx-3, hy+5), (hx-1, hy+4), (hx+1, hy+5), (hx+3, hy+4)], ink)
        else:
            l.rect(hx-6, hy+3, 13, 3, icing)
            for x in range(hx-5, hx+7, 3): l.rect(x, hy+3, 1, 3, ink)
    elif mode == 'angry':
        l.rect(hx-4, hy+4, 9, 1, icing if style != 'B' else ink)
    elif mode == 'grit':
        l.rect(hx-5, hy+3, 11, 3, ink); l.rect(hx-4, hy+3, 9, 1, '30')
    elif mode == 'hurt':
        l.ell(hx, hy+5, 3, 3, ink); l.set(hx, hy+6, '16' if style != 'B' else '26')
    elif mode == 'dizzy':
        l.path([(hx-4, hy+5), (hx-2, hy+4), (hx, hy+5), (hx+2, hy+4), (hx+4, hy+5)], ink)
        l.rect(hx+1, hy+6, 2, 2, '16' if style != 'B' else '26')

SPEC = {
 'A': dict(name='Cookie Cutter', body=('07', '17', '27'), glove='16', shorts='1A', band='30',
           head=(32, 24, 13, 13), torso=(32, 51, 12, 13), sh=((22, 44), (42, 44)), arm=3.5, gr=6.2,
           pose={'idle1': dict(h=(0, 0), t=(0, 0), gl=(24, 40), gr=(40, 40)),
                 'idle2': dict(h=(0, 1), t=(0, 1), gl=(24, 41), gr=(40, 41)),
                 'wind':  dict(h=(3, 0), t=(2, 0), gl=(26, 40), gr=(50, 29), f='angry', tw=(21, 19)),
                 'punch': dict(h=(-1, 5), t=(0, 2), gl=(23, 43), gr=(32, 64), big=11, f='grit'),
                 'hurt':  dict(h=(-5, -1), t=(-1, 0), gl=(11, 35), gr=(53, 35), f='hurt'),
                 'dizzy': dict(h=(2, 3), t=(0, 1), gl=(19, 63), gr=(45, 63), f='dizzy', stars=1),
                 'walk1': dict(h=(0, 1), t=(0, 1), gl=(24, 41), gr=(40, 41), lg=((-4, 8), (2, 0))),
                 'walk2': dict(h=(0, -1), t=(0, -1), gl=(24, 39), gr=(40, 39), lg=((4, 0), (-4, 0))),
                 'walk3': dict(h=(0, 1), t=(0, 1), gl=(24, 41), gr=(40, 41), lg=((-2, 0), (4, 8)))}),
 'B': dict(name='Half-Baked', body=('17', '27', '37'), glove='12', shorts='12', band='30',
           head=(32, 18, 9, 11), torso=(32, 44, 9, 12), sh=((25, 38), (39, 38)), arm=1.6, gr=7,
           pose={'idle1': dict(h=(0, 0), t=(0, 0), gl=(25, 36), gr=(39, 36)),
                 'idle2': dict(h=(0, 1), t=(0, 1), gl=(25, 37), gr=(39, 37)),
                 'wind':  dict(h=(3, 0), t=(2, 0), gl=(26, 36), gr=(51, 23), f='angry', tw=(23, 13)),
                 'punch': dict(h=(-1, 4), t=(0, 2), gl=(25, 38), gr=(32, 56), big=11, f='grit'),
                 'hurt':  dict(h=(-5, -1), t=(-1, 0), gl=(9, 31), gr=(55, 31), f='hurt'),
                 'dizzy': dict(h=(2, 3), t=(0, 1), gl=(20, 60), gr=(44, 60), f='dizzy', stars=1)}),
 'C': dict(name='Gumdrop Tank', body=('08', '07', '17'), glove='1A', shorts='16', band='30',
           head=(32, 31, 16, 11), torso=(32, 53, 18, 12), sh=((16, 47), (48, 47)), arm=4, gr=7.5,
           pose={'idle1': dict(h=(0, 0), t=(0, 0), gl=(22, 45), gr=(42, 45)),
                 'idle2': dict(h=(0, 1), t=(0, 1), gl=(22, 46), gr=(42, 46)),
                 'wind':  dict(h=(3, 0), t=(2, 0), gl=(22, 45), gr=(53, 33), f='angry', tw=(20, 26)),
                 'punch': dict(h=(-1, 4), t=(0, 2), gl=(21, 47), gr=(32, 68), big=12, f='grit'),
                 'hurt':  dict(h=(-5, -1), t=(-1, 0), gl=(8, 43), gr=(56, 43), f='hurt'),
                 'dizzy': dict(h=(2, 2), t=(0, 1), gl=(14, 67), gr=(50, 67), f='dizzy', stars=1)}),
}

def legs(st, l, dy, lg=((0, 0), (0, 0))):
    sh, base, hi = SPEC[st]['body']
    if st == 'A':
        for i, s in enumerate((-1, 1)):
            dx, lift = lg[i]
            hx, hy = 32+s*5, 60+dy
            fx, fy = 32+s*11+dx, 88-lift
            kx, ky = (hx+fx)/2+s*(4 if lift else 0), (hy+fy)/2
            l.path([(hx, hy), (kx, ky), (fx, fy)], base, 4.5)
            l.ell(fx+s, fy+2.5, 6.5, 3.8, base)
            l.path([(hx-s*2+s*2, hy+4), (kx-s*1, ky), (fx-s*1, fy)], sh, 1.2, clip=True)
    elif st == 'B':
        for s in (-1, 1):
            l.path([(32+s*4, 68+dy), (32+s*1.5, 81), (32+s*6, 91)], base, 1.6)
    else:
        for s in (-1, 1):
            l.rect(32+s*8-5, 68+dy, 10, 21-dy, base)
            l.rect(32+s*8+2, 68+dy, 3, 21-dy, sh, clip=True)
            l.ell(32+s*9, 90, 8, 4, base)

def leg_decor(st, l, dy, lg=((0, 0), (0, 0))):
    if st == 'A':
        for j, s in enumerate((-1, 1)):
            cx = int(32+s*11+lg[j][0]); cy = 83-lg[j][1]
            for i, x in enumerate(range(cx-4, cx+5)): l.set(x, cy + (i % 2), '30', clip=True)
    if st == 'B':
        for s in (-1, 1): l.ell(32+s*7, 91.5, 5, 2.6, '30')
    if st == 'C':
        for s in (-1, 1):
            cx = 32+s*8
            for i, x in enumerate(range(cx-5, cx+5)): l.set(x, 84 + (i % 2), '30', clip=True)

def shorts(st, l, dy):
    S = SPEC[st]
    if st == 'A':
        l.poly([(20, 56+dy), (44, 56+dy), (46, 67+dy), (18, 67+dy)], S['shorts'])
        l.rect(18, 56+dy, 28, 2, '30', clip=True)
    elif st == 'B':
        l.poly([(23, 53+dy), (41, 53+dy), (45, 71+dy), (19, 71+dy)], S['shorts'])
        l.rect(18, 53+dy, 28, 2, '30', clip=True)
        l.line(41, 55+dy, 44, 71+dy, '30', 0, clip=True); l.line(23, 55+dy, 20, 71+dy, '30', 0, clip=True)
    else:
        l.rect(14, 60+dy, 36, 10, S['shorts'])
        for k in range(-12, 40, 6):
            l.line(14+k, 70+dy, 14+k+9, 60+dy, '30', 1, clip=True)
        l.rect(14, 60+dy, 36, 2, '0F', clip=True)

def torso_decor(st, l, tx, ty):
    if st == 'A':
        for (x, y, c) in ((tx, ty-5, '16'), (tx, ty+1, '1A')):
            l.ell(x, y, 2.2, 1.8, '0F'); l.ell(x, y, 1.6, 1.2, c); l.set(x-1, y-1, '30')
    if st == 'B':
        l.path([(tx+3, ty-6), (tx+1, ty-3), (tx+4, ty-1), (tx+2, ty+3)], '17')
    if st == 'C':
        for (x, y, c) in ((tx-5, ty-2, '16'), (tx+5, ty-2, '1A')):
            l.ell(x, y, 2.8, 2.2, '0F'); l.ell(x, y, 2, 1.5, c); l.set(int(x)-1, int(y)-1, '30')

def head_shape(st, l, hx, hy):
    S = SPEC[st]; sh, base, hi = S['body']; _, _, rx, ry = S['head']
    shaded_ell(l, hx, hy, rx, ry, sh, base, hi)
    if st == 'B':
        l.erase_ell(hx+8, hy-9, 5, 5)

def head_decor(st, l, hx, hy):
    hx, hy = int(hx), int(hy)
    if st == 'A':
        for i, x in enumerate(range(hx-8, hx+9)): l.set(x, hy-10 + (i % 2), '30', clip=True)
    if st == 'B':
        l.rect(hx-7, hy-7, 6, 2, '30', clip=True); l.rect(hx-5, hy-9, 2, 6, '30', clip=True)
        l.set(hx+4, hy-3, '17'); l.set(hx+6, hy-2, '17')
        l.line(hx-8, hy-11, hx-5, hy-9, '0F'); l.line(hx+1, hy-11, hx+3, hy-9, '0F')
    if st == 'C':
        for i, x in enumerate(range(hx-11, hx+12)): l.rect(x, hy-7 + (i % 2), 1, 2, '30', clip=True)

def arm_decor(st, l, sx, sy, gx, gy):
    if st in ('A', 'C'):
        mx, my = sx+(gx-sx)*.62, sy+(gy-sy)*.62
        for d in (-2, -1, 0, 1, 2): l.set(int(mx)+d, int(my)+(d % 2), '30', clip=True)

def frame(st, pose):
    S = SPEC[st]; P = S['pose'][pose]; sh, base, hi = S['body']
    hx, hy = S['head'][0]+P['h'][0], S['head'][1]+P['h'][1]
    tx, ty = S['torso'][0]+P['t'][0], S['torso'][1]+P['t'][1]
    dy = P['t'][1]
    out = L()
    lw = P.get('lg', ((0, 0), (0, 0)))
    lg = L(); legs(st, lg, dy, lw); lg.outline(); leg_decor(st, lg, dy, lw); out.over(lg)
    sr = L(); shorts(st, sr, dy); sr.outline(); out.over(sr)
    to = L(); shaded_ell(to, tx, ty, S['torso'][2], S['torso'][3], sh, base, hi)
    if st == 'B': to.rect(tx-2, ty-16, 4, 6, base)
    to.outline(); torso_decor(st, to, tx, ty); out.over(to)
    hd = L(); head_shape(st, hd, hx, hy); hd.outline(); head_decor(st, hd, hx, hy); face(hd, hx, hy, P.get('f', 'normal'), st); out.over(hd)
    big = P.get('big')
    for i, key in enumerate(('gl', 'gr')):
        gx, gy = P[key]; sx, sy = S['sh'][i][0]+P['t'][0], S['sh'][i][1]+P['t'][1]
        if key == 'gr' and big: continue
        ar = L(); ar.line(sx, sy, gx, gy, base, S['arm']); ar.outline(); arm_decor(st, ar, sx, sy, gx, gy); out.over(ar)
        glove(out, gx, gy, S['gr'], S['glove'])
    if big:
        gx, gy = P['gr']; sx, sy = S['sh'][1][0], S['sh'][1][1]
        ar = L(); ar.line(sx, sy+2, gx+4, gy-4, base, S['arm']+1); ar.outline(); out.over(ar)
        glove(out, gx, gy, big, S['glove'], big=True)
        for (a, b, c, d) in ((gx-big-6, gy-2, gx-big-2, gy-2), (gx+big+2, gy-4, gx+big+6, gy-4), (gx-big-5, gy+4, gx-big-2, gy+4)):
            out.line(a, b, c, d, '30')
    if P.get('tw'): twinkle(out, *P['tw'])
    if P.get('stars'):
        star(out, hx-12, hy-16); star(out, hx+12, hy-18); star(out, hx, hy-22, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES + (['walk1', 'walk2', 'walk3'] if st == 'A' else [])]
        sheet(fr, 4).save(f'gus_{st}.png')
        info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
