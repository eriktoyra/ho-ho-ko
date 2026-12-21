import json
from px import L, star, twinkle, sheet

W, H = 80, 112
POSES = ['idle1', 'idle2', 'wind', 'punch', 'hurt', 'dizzy', 'bwind', 'butt', 'dodgeL', 'dodgeR', 'step1', 'step2', 'step3']

def flip(l):
    o = L(l.w, l.h); o.w, o.h, o.ox, o.oy = l.w, l.h, l.ox, l.oy; o.a = [row[::-1] for row in l.a]; return o

def red_tell(l, x, y):
    for d in range(-3, 4): l.set(x+d, y, '16'); l.set(x, y+d, '16')
    for dx, dy in ((-1, -1), (1, 1), (1, -1), (-1, 1)): l.set(x+dx, y+dy, '30')

def glove(l, x, y, r, c, cuff='30', big=False):
    g = L(W, H); g.ell(x, y, r, r*.92, c)
    g.ell(x-r*.38, y-r*.4, r*.3, r*.22, '30', clip=True)
    if not big: g.rect(x-r*.55, y+r*.55, r*1.1+1, 2, cuff, clip=True)
    g.outline(); l.over(g)

def straw(l, cx, cy, rx, ry, dark, step=3, weave=False):
    if weave:
        for k in range(-30, 30, 5):
            l.line(cx+k-ry, cy-ry, cx+k+ry, cy+ry, dark, 0, clip=True)
            l.line(cx+k+ry, cy-ry, cx+k-ry, cy+ry, dark, 0, clip=True)
    else:
        for x in range(int(cx-rx), int(cx+rx)+1, step):
            l.line(x, cy-ry, x+(1 if x > cx else -1), cy+ry, dark, 0, clip=True)

SPEC = {
 'A': dict(name='Classic Julbock', gl='16', shorts=('16', '30'), hoof='07', torso=(9, 12), hip_y=74, horns='curl', tufts=False, weave=False,
           ribbon=['16'], extra=None),
 'B': dict(name='Hay-Maker', gl='12', shorts=('12', '16'), hoof='0F', torso=(10, 12), hip_y=74, horns='swept', tufts=True, weave=False,
           ribbon=[], extra='band'),
 'C': dict(name='Ribbon Dancer', gl='1A', shorts=('16', '1A'), hoof='0F', torso=(7, 12), hip_y=71, horns='spire', tufts=False, weave=True,
           ribbon=['16', '1A'], extra='bell'),
}
BODY = ('18', '28', '38')   # dark straw, straw, light straw

POSE = {
 'idle1': dict(),
 'idle2': dict(b=(0, -2), lg=((0, 1), (0, 1)), g=(0, -2)),
 'wind':  dict(b=(3, 0), gr=(60, 32), f='angry', tw=(-5, -4)),
 'punch': dict(b=(0, 3), h=(-1, 1), gl=(33, 50), big=((40, 72), 11), f='grit'),
 'hurt':  dict(b=(-2, 0), h=(-5, -2), gl=(16, 40), gr=(64, 40), f='hurt'),
 'dizzy': dict(b=(2, 2), h=(2, 2), gl=(26, 70), gr=(54, 70), f='dizzy', stars=1, lg=((-2, 0), (3, 0))),
 'bwind': dict(b=(0, 5), h=(0, 9), gl=(21, 62), gr=(59, 62), f='angry', red=(14, -14), lg=((-3, 0), (3, 0))),
 'butt':  dict(b=(0, 9), h=(0, 15), gl=(19, 68), gr=(61, 68), f='grit', lines=1, lg=((-5, 0), (5, 0))),
 'dodgeL': dict(b=(-12, 3), h=(-4, 1), g=(-14, 3), lg=((-6, 0), (2, 0)), blur=1),
 'step1': dict(b=(0, -2), lg=((0, 9), (0, 0)), g=(0, -2)),
 'step2': dict(b=(0, -4), lg=((-1, 3), (1, 3)), g=(0, -4)),
 'step3': dict(b=(0, -2), lg=((0, 0), (0, 9)), g=(0, -2)),
}

def horns(l, st, hx, hy, low=False):
    hl = L(W, H); kind = SPEC[st]['horns']
    for s in (-1, 1):
        if kind == 'curl':
            pts = [(0, -9), (-4, -16), (-11, -19), (-18, -16), (-20, -9), (-16, -4), (-11, -6)]
            r = 2.6
        elif kind == 'swept':
            pts = [(-1, -9), (-4, -15), (-8, -19), (-13, -20)]
            r = 2.2
        else:
            pts = [(-2, -9), (-5, -17), (-8, -25), (-11, -32)]
            r = 2.0
        if low: pts = [(x*1.15, y*.55) for x, y in pts]
        hl.path([(hx-s*x, hy+y) for x, y in pts], '38', r)
    hl.outline()
    for s in (-1, 1):
        for k in range(1, 6):
            if kind == 'curl': x, y = hx-s*(-3-k*3), hy-14-k*.6
            elif kind == 'swept': x, y = hx-s*(-2-k*2), hy-12-k*1.5
            else: x, y = hx-s*(-3-k*1.5), hy-12-k*4
            if low: x, y = hx+(x-hx)*1.15, hy+(y-hy)*.55
            hl.set(x, y, '18', clip=True); hl.set(x+1, y, '18', clip=True)
    l.over(hl)

def head(l, st, hx, hy, mode, low=False):
    S = SPEC[st]; dk, md, lt = BODY
    hd = L(W, H)
    for s in (-1, 1): hd.poly([(hx+s*5, hy-3), (hx+s*14, hy-2), (hx+s*13, hy+1), (hx+s*5, hy+2)], md)
    hd.ell(hx, hy, 7, 10, md); hd.ell(hx, hy+7, 5.5, 4.5, lt)
    straw(hd, hx, hy-7, 6, 3, dk, 3)
    if S['horns'] == 'swept' or S['tufts']:
        for k in (-4, -1, 2, 5): hd.poly([(hx+k-1, hy-9), (hx+k+1, hy-9), (hx+k+(1 if k > 0 else -1), hy-14)], md)
    hd.poly([(hx-2, hy+11), (hx+2, hy+11), (hx, hy+(19 if st == 'B' else 16))], lt)
    hd.outline()
    k = '0F'
    if mode in ('normal', 'angry', 'grit'):
        for sx in (-4, 4):
            hd.rect(hx+sx-2, hy-2, 4, 3, '30'); hd.rect(hx+sx-1, hy-1, 2, 1, k); hd.rect(hx+sx-2, hy-3, 4, 1, k)
        if mode != 'normal' or st == 'B':
            if st == 'B' and mode == 'normal':
                hd.line(hx-7, hy-5, hx-2, hy-4, k); hd.line(hx+7, hy-6, hx+2, hy-5, k)
            else:
                hd.line(hx-7, hy-6, hx-2, hy-3, k); hd.line(hx+7, hy-6, hx+2, hy-3, k)
        if mode == 'grit': hd.rect(hx-6, hy-2, 3, 1, md); hd.rect(hx+3, hy-2, 3, 1, md)
    elif mode == 'hurt':
        for sx, d in ((-4, 1), (4, -1)):
            hd.set(hx+sx-d, hy-3, k); hd.set(hx+sx, hy-2, k); hd.set(hx+sx+d, hy-1, k); hd.set(hx+sx, hy, k); hd.set(hx+sx-d, hy+1, k)
    elif mode == 'dizzy':
        for sx in (-4, 4):
            for d in (-1, 0, 1): hd.set(hx+sx+d, hy-1+d, k); hd.set(hx+sx+d, hy-1-d, k)
    hd.set(hx-2, hy+7, dk); hd.set(hx+2, hy+7, dk)
    if mode == 'hurt': hd.ell(hx, hy+10, 2, 1.6, k)
    elif mode == 'grit': hd.rect(hx-3, hy+10, 7, 1, k); hd.rect(hx-2, hy+9, 5, 1, '30')
    elif st == 'B' and mode == 'normal': hd.line(hx-2, hy+10, hx+3, hy+9, k)
    else: hd.rect(hx-2, hy+10, 5, 1, dk)
    if S['extra'] == 'band':
        hd.rect(hx-7, hy-8, 15, 2, '16', clip=True)
        b2 = L(W, H); b2.path([(hx+7, hy-7), (hx+12, hy-5), (hx+15, hy-1)], '16', 0.8); b2.path([(hx+7, hy-6), (hx+11, hy-2), (hx+12, hy+3)], '16', 0.8); b2.outline(); hd.over(b2)
    horns(l, st, hx, hy, low)
    l.over(hd)

def legs(l, st, bx, by, lg):
    dk, md, lt = BODY; S = SPEC[st]; hy0 = S['hip_y']
    lgl = L(W, H)
    for i, s in enumerate((-1, 1)):
        dx, lift = lg[i]
        hx, hy = 40+s*4+bx*.4, hy0+by*.6
        fx, fy = 40+s*5+dx, 108-lift
        kx, ky = hx+s*2+(s*lift*.3), (hy+fy)/2-lift*.5
        hkx, hky = (kx+fx)/2-s*1, (ky+fy)/2+2
        lgl.ell(hx, hy+3, 4, 6, md)
        lgl.path([(hx, hy+3), (kx, ky), (hkx, hky), (fx, fy)], md, 1.8)
        lgl.ell(fx, fy+1.5, 3, 2.2, S['hoof'])
    lgl.outline()
    for i, s in enumerate((-1, 1)):
        dx, lift = lg[i]; fx, fy = 40+s*5+dx, 108-lift
        if S['ribbon']: lgl.rect(fx-2, fy-5, 5, 2, S['ribbon'][i % len(S['ribbon'])], clip=True)
    l.over(lgl)

def frame(st, pose):
    if pose == 'dodgeR': return flip(frame(st, 'dodgeL'))
    S = SPEC[st]; P = POSE[pose]; dk, md, lt = BODY
    bx, by = P.get('b', (0, 0)); hdx, hdy = P.get('h', (0, 0)); g = P.get('g', (0, 0))
    gl = P.get('gl', (34+g[0], 47+g[1]+(0 if 'b' not in P else 0)))
    gr = P.get('gr', (46+g[0], 47+g[1]))
    if pose in ('wind',): gl = (34+bx, 47)
    out = L(W, H)
    legs(out, st, bx, by, P.get('lg', ((0, 0), (0, 0))))
    # shorts
    hy0 = S['hip_y']; sh = L(W, H); sx = 40+bx*.5; sy = hy0-6+by*.6
    sh.poly([(sx-9, sy), (sx+9, sy), (sx+11, sy+10), (sx+1, sy+10), (sx, sy+6), (sx-1, sy+10), (sx-11, sy+10)], S['shorts'][0])
    sh.rect(sx-10, sy, 21, 2, S['shorts'][1], clip=True); sh.outline(); out.over(sh)
    # torso
    rx, ry = S['torso']; tx, ty = 40+bx, hy0-16+by
    to = L(W, H); to.ell(tx, ty, rx, ry, md)
    if S['tufts']:
        for s in (-1, 1):
            for k in range(3): to.poly([(tx+s*rx-s, ty-8+k*6), (tx+s*rx-s, ty-4+k*6), (tx+s*(rx+4), ty-7+k*6)], md)
    straw(to, tx, ty, rx, ry, dk, 3, S['weave'])
    for i, c in enumerate(S['ribbon']): to.rect(tx-rx, ty-9+i*3, rx*2+1, 2, c, clip=True)
    to.outline()
    if S['extra'] == 'bell':
        to.ell(tx, ty-6, 2.4, 2.4, '0F'); to.ell(tx, ty-6, 1.6, 1.6, '30'); to.set(tx, ty-4, '0F')
    out.over(to)
    # neck + head
    hx, hy = 40+bx+hdx, hy0-44+by+hdy
    nk = L(W, H); nk.line(tx, ty-ry+2, hx, hy+8, md, 3); straw(nk, hx, (ty-ry+hy)/2+4, 3, 6, dk, 3)
    if S['ribbon']: nk.rect(hx-4, hy+12, 9, 2, S['ribbon'][0], clip=True)
    nk.outline(); out.over(nk)
    head(out, st, int(hx), int(hy), P.get('f', 'normal'), low=pose in ('bwind', 'butt'))
    # arms + gloves
    big = P.get('big')
    for i, (key, gp) in enumerate((('gl', gl), ('gr', gr))):
        if key == 'gr' and big: continue
        s = -1 if i == 0 else 1
        shx, shy = tx+s*(rx-1), ty-ry+4
        ar = L(W, H); ar.line(shx, shy, gp[0], gp[1], md, 1.6)
        ar.outline()
        mx, my = shx+(gp[0]-shx)*.75, shy+(gp[1]-shy)*.75
        if st == 'B': ar.line(mx-1, my, gp[0], gp[1], '30', 1.2, clip=True)
        elif S['ribbon']: ar.ell(mx, my, 2, 2, S['ribbon'][-1], clip=True)
        out.over(ar)
        glove(out, gp[0], gp[1], 6.4, S['gl'])
    if big:
        (x, y), r = big; ar = L(W, H); ar.line(tx+rx, ty-ry+4, x+3, y-4, md, 2.4); ar.outline(); out.over(ar)
        glove(out, x, y, r, S['gl'], big=True)
        for a, b, c, d in ((x-r-7, y-2, x-r-3, y-2), (x+r+3, y-4, x+r+7, y-4), (x-r-6, y+4, x-r-3, y+4)): out.line(a, b, c, d, '30')
    if P.get('lines'):
        for a, b, c, d in ((14, 30, 22, 34), (66, 30, 58, 34), (10, 46, 18, 46), (70, 46, 62, 46)): out.line(a, b, c, d, '30')
    if P.get('blur'):
        for y in range(int(hy)-6, int(ty)+10, 5): out.line(tx+rx+8, y, tx+rx+18, y, '30')
    if P.get('tw'): twinkle(out, int(hx)+P['tw'][0], int(hy)+P['tw'][1])
    if P.get('red'): red_tell(out, int(hx)+P['red'][0], int(hy)+P['red'][1])
    if P.get('stars'): star(out, int(hx)-13, int(hy)-24); star(out, int(hx)+13, int(hy)-26); star(out, int(hx), int(hy)-31, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'billy_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
