import json
from px import L, star, twinkle, sheet

W, H = 112, 128
POSES = ['idle1', 'idle2', 'wind', 'punch', 'hugwind', 'hug', 'poundwind', 'pound', 'hurt', 'dizzy', 'walk1', 'walk2', 'walk3']
FUR = ('00', '10', '30')

def red_tell(l, x, y):
    for d in range(-4, 5): l.set(x+d, y, '16'); l.set(x, y+d, '16')
    for dx, dy in ((-1, -1), (1, 1), (1, -1), (-1, 1)): l.set(x+dx, y+dy, '30')

def glove(l, x, y, r, c, cuff, big=False):
    g = L(W, H); g.ell(x, y, r, r*.92, c)
    g.ell(x-r*.38, y-r*.4, r*.3, r*.22, '30' if c != '30' else '10', clip=True)
    if not big: g.rect(x-r*.55, y+r*.55, r*1.1+1, 2, cuff, clip=True)
    g.outline(); l.over(g)

SPEC = {
 'A': dict(name='Ice Champion', glove='21', cuff='30', trunks='16', band='28', top=None, ice=False, scar=False, mean=True, hd=11, leg=9, stance=12),
 'B': dict(name='Frost Brute', glove='12', cuff='31', trunks='12', band='31', top=None, ice=True, scar=True),
 'C': dict(name='Sweater Bear', glove='1A', cuff='30', trunks='1A', band='30', top='16', ice=False, scar=False),
}

POSE = {
 'idle1': dict(),
 'idle2': dict(b=(0, 1), h=(0, 1), g=(0, 1)),
 'wind':  dict(b=(4, 0), gr=(100, 26), f='angry', tw=(-7, -3)),
 'punch': dict(b=(0, 3), h=(-1, 3), gl=(40, 62), big=((56, 88), 16), f='roar'),
 'hugwind': dict(b=(0, -1), gl=(9, 46), gr=(103, 46), f='roar', red=(0, -24)),
 'hug':   dict(b=(0, 4), h=(0, 3), gl=(47, 78), gr=(65, 78), gr_r=11, f='roar', squeeze=1),
 'poundwind': dict(b=(0, -3), h=(0, 0), gl=(48, 9), gr=(64, 9), f='angry', red=(26, -8), up=1),
 'pound': dict(b=(0, 10), h=(0, 6), gl=(32, 116), gr=(80, 116), f='roar', shock=1, lg=((-4, 0), (4, 0))),
 'hurt':  dict(b=(-2, 0), h=(-6, -2), gl=(12, 54), gr=(100, 54), f='hurt'),
 'dizzy': dict(b=(2, 2), h=(3, 3), gl=(36, 96), gr=(76, 96), f='dizzy', stars=1),
 'walk1': dict(b=(-3, 0), h=(0, 2), lg=((-2, 6), (0, 0)), g=(-3, 0)),
 'walk2': dict(b=(0, 2), h=(0, -2), g=(0, 2)),
 'walk3': dict(b=(3, 0), h=(0, 2), lg=((0, 0), (2, 6)), g=(3, 0)),
}

def frame(st, pose):
    S = SPEC[st]; P = POSE[pose]; k = '0F'; dk, md, lt = FUR
    bx, by = P.get('b', (0, 0)); hdx, hdy = P.get('h', (0, 0)); g = P.get('g', (0, 0))
    out = L(W, H)
    # legs
    lg = L(W, H); lw = P.get('lg', ((0, 0), (0, 0)))
    for i, s in enumerate((-1, 1)):
        dx, lift = lw[i]; fx = 56+s*S.get('stance', 10)+dx; hw = S.get('leg', 7)
        lg.rect(fx-hw, 100+by*.5, hw*2, 22-lift-by*.5, md); lg.rect(fx-hw+1, 100+by*.5, hw*2-3, 21-lift-by*.5, lt)
        lg.ell(fx+s*1, 123-lift, hw+3, 4.5, lt)
    lg.outline()
    for i, s in enumerate((-1, 1)):
        dx, lift = lw[i]; fx = 56+s*S.get('stance', 10)+dx
        for c in (-5, -1, 3): lg.rect(fx+s*1+c, 122-lift, 1, 2, dk)
    out.over(lg)
    # trunks
    tr = L(W, H); ty = 90+by
    tr.poly([(36+bx*.5, ty), (76+bx*.5, ty), (79+bx*.5, ty+16), (58+bx*.5, ty+16), (56+bx*.5, ty+12), (54+bx*.5, ty+16), (33+bx*.5, ty+16)], S['trunks'])
    tr.rect(35+bx*.5, ty, 43, 4, S['band'], clip=True)
    if st == 'A': tr.ell(56+bx*.5, ty+3, 6, 4, '28'); tr.ell(56+bx*.5, ty+3, 3.5, 2.2, '16')
    if st == 'B': tr.line(38+bx*.5, ty+6, 38+bx*.5, ty+15, '31', 0, clip=True); tr.line(74+bx*.5, ty+6, 74+bx*.5, ty+15, '31', 0, clip=True)
    tr.outline(); out.over(tr)
    # torso wedge
    cx, cy = 56+bx, 44+by
    to = L(W, H)
    body = S['top'] or md
    to.poly([(cx-40, cy+2), (cx+40, cy+2), (cx+28, cy+40), (cx-28, cy+40)], body); to.ell(cx, cy+38, 29, 12, body)
    if S.get('mean'): to.ell(cx, cy+2, 24, 10, body)
    to.ell(cx-34, cy+8, 14, 12, body); to.ell(cx+34, cy+8, 14, 12, body)
    if S['top']:
        to.rect(cx-30, cy+44, 60, 6, '30', clip=True)
        for row, yy in enumerate((cy+12, cy+26)):
            for xx in range(int(cx-30), int(cx+31), 10):
                x2 = xx+(5 if row else 0)
                for ddx, ddy in ((0, 0), (-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, 1), (1, -1), (-1, 1)): to.set(x2+ddx, yy+ddy, '30', clip=True)
        for xx in range(int(cx-38), int(cx+39), 4): to.rect(xx, cy+3, 2, 3, '30', clip=True)
    else:
        to.poly([(cx-36, cy+4), (cx+30, cy+4), (cx+20, cy+40), (cx-24, cy+40)], lt, clip=True); to.ell(cx-3, cy+37, 24, 10, lt, clip=True)
        to.ell(cx-30, cy+6, 11, 9, lt, clip=True)
        if S.get('mean'):
            to.ell(cx-3, cy, 20, 8, lt, clip=True)
            to.line(cx-20, cy+16, cx-4, cy+20, md, 0, clip=True); to.line(cx+20, cy+16, cx+4, cy+20, md, 0, clip=True)
        for xx in (-8, 0, 8): to.line(cx+xx, cy+30, cx+xx+1, cy+36, md, 0, clip=True)
    to.outline()
    if S['ice']:
        for sx in (-1, 1):
            ic = L(W, H)
            for j, (dx, h) in enumerate(((-6, 10), (-1, 14), (4, 9))):
                bx0 = cx+sx*(36+dx*.6)
                ic.poly([(bx0-3, cy-2), (bx0+3, cy-2), (bx0+sx*2, cy-2-h)], '31')
                ic.line(bx0, cy-3, bx0+sx*1, cy-h+1, '21', 0, clip=True)
            ic.outline(); to.over(ic)
    out.over(to)
    # head
    hx, hy = int(56+bx+hdx), int(30+by+hdy+S.get('hd', 0))
    hd = L(W, H)
    for s in (-1, 1): hd.ell(hx+s*12, hy-11, 5.5, 5.5, lt)
    hd.ell(hx, hy, 15, 13, lt); hd.ell(hx+5, hy+4, 9, 8, md, clip=True); hd.ell(hx-1, hy-1, 13, 11, lt, clip=True)
    hd.ell(hx, hy+6, 8, 6, lt)
    if S['top']: hd.rect(hx-15, hy+11, 31, 3, '16', clip=False)
    hd.outline()
    for s in (-1, 1): hd.ell(hx+s*12, hy-11, 2.6, 2.6, md)
    hd.ell(hx, hy+3, 3.4, 2.4, k); hd.set(hx-1, hy+2, '30')
    mode = P.get('f', 'normal')
    if S.get('mean') and mode == 'normal': mode = 'mean'
    if mode == 'mean':
        for sx in (-7, 5): hd.rect(hx+sx, hy-3, 3, 1, k); hd.set(hx+sx+(2 if sx < 0 else 0), hy-3, '16')
        hd.rect(hx-11, hy-7, 8, 2, md); hd.rect(hx+3, hy-7, 8, 2, md)
        hd.line(hx-11, hy-8, hx-3, hy-5, k); hd.line(hx+10, hy-8, hx+2, hy-5, k)
        hd.line(hx-10, hy-7, hx-3, hy-4, k); hd.line(hx+9, hy-7, hx+2, hy-4, k)
        hd.line(hx-5, hy+9, hx+5, hy+9, k); hd.line(hx-5, hy+9, hx-6, hy+7, k); hd.line(hx+5, hy+9, hx+6, hy+7, k)
        hd.rect(hx-4, hy+8, 1, 2, '30'); hd.rect(hx+3, hy+8, 1, 2, '30')
    elif mode in ('normal', 'angry', 'roar'):
        for sx in (-7, 5): hd.rect(hx+sx, hy-4, 3, 2 if mode != 'normal' else 3, k)
        if mode != 'normal' or st == 'B':
            hd.line(hx-10, hy-8, hx-3, hy-5, k); hd.line(hx+9, hy-8, hx+2, hy-5, k)
    elif mode == 'hurt':
        for sx, d in ((-6, 1), (6, -1)):
            hd.set(hx+sx-d, hy-6, k); hd.set(hx+sx, hy-5, k); hd.set(hx+sx+d, hy-4, k); hd.set(hx+sx, hy-3, k); hd.set(hx+sx-d, hy-2, k)
    elif mode == 'dizzy':
        for sx in (-6, 6):
            for d in (-1, 0, 1): hd.set(hx+sx+d, hy-4+d, k); hd.set(hx+sx+d, hy-4-d, k)
    if mode == 'mean':
        pass
    elif mode == 'roar':
        hd.ell(hx, hy+9, 5, 3.4, k); hd.rect(hx-2, hy+11, 4, 1, '16' if st != 'B' else '10')
        for sx in (-3, 2): hd.rect(hx+sx, hy+7, 1, 2, '30')
    elif mode in ('hurt', 'dizzy'):
        hd.ell(hx, hy+9, 3, 2.4, k)
    else:
        hd.line(hx-4, hy+8, hx, hy+9, k); hd.line(hx+4, hy+8, hx, hy+9, k)
        if st in ('A', 'C') and mode == 'normal': hd.line(hx+4, hy+8, hx+6, hy+7, k)
        if st == 'B': hd.rect(hx-3, hy+9, 1, 2, '30'); hd.rect(hx+2, hy+9, 1, 2, '30')
    if S['scar'] and mode not in ('hurt', 'dizzy'):
        hd.line(hx+3, hy-10, hx+8, hy, dk)
    out.over(hd)
    # arms + gloves
    gy0 = 64 if S.get('mean') else 58
    gl = P.get('gl', (41+g[0], gy0+g[1])); gr = P.get('gr', (71+g[0], gy0+g[1]))
    if pose == 'wind': gl = (41+bx, gy0)
    STANCE = {'idle1': ((38, 55), (74, 58)), 'idle2': ((38, 56), (74, 59)), 'walk1': ((35, 58), (72, 53)),
              'walk2': ((38, 59), (74, 61)), 'walk3': ((40, 53), (77, 58)), 'wind': ((38+bx, 55), None), 'punch': ((38, 58), None)}
    bent = S.get('mean') and pose in STANCE
    if bent:
        sl, sr = STANCE[pose]; gl = sl
        if sr: gr = sr
    big = P.get('big')
    for i, gp in enumerate((gl, gr)):
        if i == 1 and big: continue
        s = -1 if i == 0 else 1
        shx, shy = cx+s*32, cy+10
        ar = L(W, H)
        if bent and not (pose == 'wind' and i == 1):
            ex, ey = cx+s*31+(2 if pose == 'walk1' else -2 if pose == 'walk3' else 0), cy+36
            ar.line(shx, shy, ex, ey, lt, 7.5); ar.line(ex, ey, gp[0], gp[1]+4, lt, 6.5)
            ar.line(shx+s*4, shy+4, ex+s*3, ey-2, md, 1.6, clip=True); ar.line(ex+s*2, ey-3, gp[0]+s*5, gp[1]+6, md, 1.6, clip=True)
        else:
            ar.line(shx, shy, gp[0], gp[1], S['top'] or lt, 6.5)
            ar.line(shx+2, shy+3, gp[0]+2, gp[1]+2, S['top'] or md, 2, clip=True) if not S['top'] else None
        ar.outline()
        mx, my = shx+(gp[0]-shx)*.8, shy+(gp[1]-shy)*.8
        if S['top']: ar.ell(mx, my, 7, 7, '30', clip=True)
        out.over(ar)
        r = P.get('gr_r', 10) if P.get('gr_r') else 10
        glove(out, gp[0], gp[1], r, S['glove'], S['cuff'])
    if big:
        (x, y), r = big; ar = L(W, H); ar.line(cx+32, cy+10, x+5, y-6, S['top'] or lt, 8); ar.outline(); out.over(ar)
        glove(out, x, y, r, S['glove'], S['cuff'], big=True)
        for a, b, c, d in ((x-r-8, y-3, x-r-3, y-3), (x+r+3, y-5, x+r+8, y-5), (x-r-7, y+5, x-r-3, y+5)): out.line(a, b, c, d, '30')
    if P.get('squeeze'):
        for a, b, c, d in ((20, 70, 28, 74), (92, 70, 84, 74), (22, 82, 30, 82), (90, 82, 82, 82)): out.line(a, b, c, d, '30')
    if P.get('shock'):
        for s in (-1, 1):
            for j in range(3):
                x0 = 56+s*(30+j*9); out.line(x0, 126-j*2, x0+s*6, 120-j*3, '30')
        out.line(4, 127, 20, 127, '30'); out.line(92, 127, 108, 127, '30')
    if P.get('tw'): twinkle(out, hx+P['tw'][0], hy+P['tw'][1])
    if P.get('red'): red_tell(out, hx+P['red'][0], hy+P['red'][1])
    if P.get('stars'): star(out, hx-16, hy-22); star(out, hx+16, hy-24); star(out, hx, hy-28, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'bjorn_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
