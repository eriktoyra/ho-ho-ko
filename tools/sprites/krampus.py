import json, math
from px import L, star, twinkle, sheet

W, H = 112, 136
POSES = ['idle1', 'idle2', 'idle3', 'idle4', 'step1', 'step2', 'step3', 'sw1', 'sw2', 'sw3',
         'jabL', 'jabR', 'tp1', 'tp2', 'tp3', 'hurt', 'dizzy', 'taunt']

SPEC = {
 'A': dict(name='Alpine Krampus', dark='08', base='08', hi='18', face='27', horn='27', ridge='18', eye='16',
           glove='16', fang='30', chain='10', tongue='16', twig=('18', '27'), horns='curve', tw=21, basket=False,
           rage={'08': '06', '18': '16', '27': '26', '16': '28'}),
 'B': dict(name='Shadow Krampus', dark='0C', base='0C', hi='1C', face='0C', horn='2D', ridge='1C', eye='28',
           glove='16', fang='30', chain='30', tongue='16', twig=('2D', '1C'), horns='spire', tw=18, basket=False,
           rage={'0C': '05', '1C': '15', '2D': '16', '28': '30'}),
 'C': dict(name='The Collector', dark='08', base='00', hi='10', face='10', horn='10', ridge='00', eye='28',
           glove='16', fang='10', chain='10', tongue='16', twig=('08', '10'), horns='ibex', tw=22, basket=True,
           rage={'00': '06', '10': '26', '08': '07', '28': '30'}),
}

#            b        h       br  tongue tail chain  gl         gr         extra
POSE = {
 'idle1': dict(b=(0, 0), h=(0, 0), br=0, tg=(0, 0), tail=0, ch=0, gl=(30, 100), gr=(82, 100)),
 'idle2': dict(b=(0, 0), h=(0, -1), br=-1, tg=(1, 1), tail=1, ch=1, gl=(30, 99), gr=(82, 99)),
 'idle3': dict(b=(0, 0), h=(1, -2), br=-2, tg=(2, 2), tail=2, ch=2, gl=(30, 98), gr=(82, 98)),
 'idle4': dict(b=(0, 0), h=(0, -1), br=-1, tg=(1, 1), tail=1, ch=1, gl=(30, 99), gr=(82, 99)),
 'step1': dict(b=(-3, 1), h=(-1, 3), br=0, tg=(-2, 0), tail=3, ch=-2, gl=(32, 106), gr=(78, 90), lg=((-3, 7), (2, 0))),
 'step2': dict(b=(0, 3), h=(0, 0), br=0, tg=(0, 2), tail=1, ch=0, gl=(32, 100), gr=(80, 100), lg=((0, 0), (0, 0))),
 'step3': dict(b=(3, 1), h=(1, 3), br=0, tg=(2, 0), tail=-1, ch=2, gl=(34, 90), gr=(80, 106), lg=((-2, 0), (3, 7))),
 'sw1':   dict(b=(-4, 3), h=(-2, 2), br=0, tg=(-2, 1), tail=4, ch=-2, gl=(40, 86), gr=(84, 26), f='grin', birch=((84, 26), (100, 2)), red=(94, 4)),
 'sw2':   dict(b=(0, 2), h=(0, 1), br=0, tg=(1, 0), tail=2, ch=1, gl=(36, 96), gr=(70, 58), f='grin', smear=1, birch=((70, 58), (40, 74))),
 'sw3':   dict(b=(4, 5), h=(3, 6), br=0, tg=(3, 3), tail=-1, ch=3, gl=(30, 100), gr=(46, 102), f='roar', birch=((46, 102), (10, 126)), lines=1),
 'jabL':  dict(b=(-2, 2), h=(-1, 2), br=0, tg=(-1, 1), tail=2, ch=-1, bigL=((48, 98), 13), gr=(82, 100), f='roar'),
 'jabR':  dict(b=(2, 2), h=(1, 2), br=0, tg=(1, 1), tail=0, ch=1, gl=(30, 100), bigR=((64, 98), 13), f='roar'),
 'tp1':   dict(b=(0, 5), h=(0, 4), br=0, tg=(0, 1), tail=1, ch=0, gl=(32, 108), gr=(80, 108), smoke=1, f='grin'),
 'tp2':   dict(cloud=1),
 'tp3':   dict(b=(0, 4), h=(0, 3), br=0, tg=(2, 3), tail=3, ch=2, gl=(18, 88), gr=(94, 88), smoke=2, f='grin'),
 'hurt':  dict(b=(-2, 0), h=(-7, -3), br=0, tg=(-8, 4), tail=-2, ch=-3, gl=(14, 84), gr=(98, 84), f='hurt'),
 'dizzy': dict(b=(2, 3), h=(3, 4), br=0, tg=(1, 8), tail=1, ch=2, gl=(36, 112), gr=(78, 112), f='dizzy', stars=1),
 'taunt': dict(b=(0, 0), h=(2, -1), br=-1, tg=(4, 10), tail=4, ch=1, gl=(38, 92), gr=(90, 52), f='grin', wag=1),
}

def taper(l, pts, r0, r1, c, clip=False):
    segs = list(zip(pts, pts[1:])); tot = sum(math.dist(a, b) for a, b in segs) or 1; acc = 0
    for a, b in segs:
        d = math.dist(a, b); n = max(1, int(d*2))
        for i in range(n+1):
            t = i/n; x = a[0]+(b[0]-a[0])*t; y = a[1]+(b[1]-a[1])*t
            r = r0+(r1-r0)*((acc+d*t)/tot); l.ell(x, y, max(r, .6), max(r, .6), c, clip)
        acc += d

def shag(l, cx, cy, rx, ry, c, n=14, ln=3.5, ph=0.0, arc=(0, 2*math.pi)):
    l.ell(cx, cy, rx, ry, c)
    for i in range(n):
        a = arc[0]+(arc[1]-arc[0])*(i+.5)/n+ph
        ex, ey = cx+math.cos(a)*rx*.92, cy+math.sin(a)*ry*.92
        px, py = -math.sin(a), math.cos(a)
        tx, ty = cx+math.cos(a+.08)*(rx+ln), cy+math.sin(a+.08)*(ry+ln)
        l.poly([(ex+px*2, ey+py*2), (ex-px*2, ey-py*2), (tx, ty)], c)

def glove(l, x, y, r, c, claws=True, big=False):
    g = L(W, H); g.ell(x, y, r, r*.92, c)
    g.ell(x-r*.38, y-r*.4, r*.3, r*.22, '30', clip=True)
    g.outline()
    if claws:
        for dx in (-r*.45, 0, r*.45):
            g.set(x+dx, y+r*.85, '30'); g.set(x+dx, y+r*.85+1, '30')
            if big: g.set(x+dx, y+r*.85+2, '30')
    l.over(g)

def horns(l, S, hx, hy, rage=False):
    hl = L(W, H)
    for s in (-1, 1):
        if S['horns'] == 'curve':
            pts = [(hx+s*5, hy-9), (hx+s*13, hy-20), (hx+s*17, hy-32), (hx+s*14, hy-42), (hx+s*9, hy-46)]
            taper(hl, pts, 4.2, 1.0, S['horn'])
        elif S['horns'] == 'spire':
            pts = [(hx+s*5, hy-9), (hx+s*12, hy-24), (hx+s*19, hy-38), (hx+s*26, hy-50)]
            taper(hl, pts, 3.6, .8, S['horn'])
        else:
            pts = [(hx+s*7, hy-9), (hx+s*18, hy-16), (hx+s*30, hy-18), (hx+s*40, hy-12), (hx+s*44, hy-4)]
            taper(hl, pts, 4.4, 1.2, S['horn'])
    hl.outline()
    for s in (-1, 1):
        for k in range(1, 7):
            if S['horns'] == 'curve': x, y = hx+s*(7+k*1.6), hy-12-k*4.6
            elif S['horns'] == 'spire': x, y = hx+s*(6+k*2.6), hy-12-k*5.4
            else: x, y = hx+s*(9+k*4.6), hy-13-min(k, 4)*1.2+max(0, k-4)*3
            hl.set(x, y, S['ridge'], clip=True); hl.set(x+s, y+1, S['ridge'], clip=True)
    l.over(hl)

def smoke(l, puffs):
    s = L(W, H)
    for x, y, r in puffs: s.ell(x, y, r, r*.85, '10')
    for x, y, r in puffs: s.ell(x-r*.25, y-r*.25, r*.7, r*.6, '30', clip=True)
    s.outline(); l.over(s)

def frame(st, pose, rage=False):
    S = SPEC[st]; P = POSE[pose]; k = '0F'
    out = L(W, H)
    if P.get('cloud'):
        smoke(out, [(56, 96, 22), (36, 106, 14), (78, 106, 15), (46, 76, 16), (70, 78, 15), (56, 60, 14), (30, 120, 9), (84, 122, 10), (56, 120, 12)])
        e = S['eye'] if not rage else S['rage'].get(S['eye'], S['eye'])
        for sx in (-6, 3): out.rect(52+sx, 70, 4, 2, e); out.set(53+sx+(1 if sx < 0 else 1), 70, '30')
        hn = L(W, H); horns(hn, S, 56, 74)
        for y in range(52+hn.oy, hn.h):
            for x in range(hn.w): hn.a[y][x] = None
        out.over(hn); out.over(L(W, H))
        return recolor(out, S) if rage else out
    bx, by = P['b']; hdx, hdy = P['h']; br = P['br']; tgx, tgl = P['tg']
    tx, ty = 56+bx, 74+by+br; tw = S['tw']
    dk, base, hi = S['dark'], S['base'], S['hi']
    # tail (behind)
    tl = L(W, H); t = P['tail']
    tpts = [(tx+14, ty+16), (tx+26, ty+20), (tx+34, ty+12-t*2), (tx+36-t*2, ty+1+t)]
    taper(tl, tpts, 2.0, 1.2, base); shag(tl, tpts[-1][0], tpts[-1][1]-2, 3, 4, hi, n=6, ln=2)
    tl.outline(); out.over(tl)
    # basket or birch on back (behind)
    if S['basket']:
        bk = L(W, H); bk.rect(tx-24, ty-38, 48, 28, '08')
        for yy in range(int(ty-36), int(ty-10), 4): bk.rect(tx-24, yy, 48, 1, '10', clip=True)
        for xx in range(int(tx-22), int(tx+24), 6): bk.rect(xx, ty-38, 1, 28, '00', clip=True)
        bk.rect(tx-25, ty-39, 50, 3, '00')
        bk.outline()
        for (ox, oy, w_, h_, c) in ((-18, -50, 13, 12, '16'), (-2, -53, 15, 15, '1A'), (14, -47, 10, 9, '16')):
            p = L(W, H); p.rect(tx+ox, ty+oy, w_, h_, c); p.rect(tx+ox+w_//2-1, ty+oy, 2, h_, '28', clip=True); p.rect(tx+ox, ty+oy+h_//2-1, w_, 2, '28', clip=True); p.outline(); bk.over(p)
        out.over(bk)
    if 'birch' not in P:
        bz = L(W, H); ox = tx-14 if not S['basket'] else tx+18; oy = ty-8 if not S['basket'] else ty-36
        tip = (-12, -40) if not S['basket'] else (10, -26)
        for kk in range(-2, 3):
            bz.line(ox+kk, oy, ox+tip[0]+kk*2.4, oy+tip[1]+abs(kk), S['twig'][0], .6)
        bz.outline()
        for kk in range(-2, 3): bz.set(ox+tip[0]+kk*2.4, oy+tip[1]+abs(kk), S['twig'][1])
        bz.rect(ox+tip[0]*.35-3, oy+tip[1]*.35-1, 7, 3, '16')
        out.over(bz)
    # legs
    lw = P.get('lg', ((0, 0), (0, 0)))
    lg = L(W, H)
    for i, s in enumerate((-1, 1)):
        dx, lift = lw[i]
        hx_, hy_ = tx+s*10, ty+16
        kx, ky = 56+s*17+dx*.6, 106+by*.4-lift*.6
        xx, xy = 56+s*12+dx, 121-lift
        fx, fy = 56+s*13+dx, 131-lift
        taper(lg, [(hx_, hy_), (kx, ky)], 8, 5.5, base)
        shag(lg, (hx_+kx)/2, (hy_+ky)/2, 7, 9, base, n=8, ln=2.5, ph=s*.3)
        taper(lg, [(kx, ky), (xx, xy)], 4.2, 3, base)
        taper(lg, [(xx, xy), (fx, fy)], 2.8, 2.6, base)
        lg.ell(fx, fy+1.5, 4.5, 2.6, k)
        lg.line(hx_+s*3, hy_+4, kx+s*1, ky-2, hi, .8, clip=True)
    lg.outline()
    for i, s in enumerate((-1, 1)):
        dx, lift = lw[i]; fx, fy = 56+s*13+dx, 131-lift
        lg.rect(fx-3, fy+1, 2, 1, '30' if st != 'C' else '10')
    out.over(lg)
    # torso
    to = L(W, H)
    shag(to, tx, ty, tw, 21, base, n=18, ln=3.5)
    for s in (-1, 1): shag(to, tx+s*(tw-1), ty-16, 12, 10, base, n=8, ln=3, arc=(math.pi*(1.0 if s < 0 else 1.5), math.pi*(1.6 if s < 0 else 2.1)))
    to.ell(tx, ty-4, tw*.55, 12, hi, clip=True); to.ell(tx+2, ty-2, tw*.42, 9, base, clip=True)
    for kk in range(-3, 4): to.line(tx+kk*5, ty+6, tx+kk*5+1, ty+12, hi, 0, clip=True)
    to.outline()
    # chains + belt + bells
    to.rect(tx-tw+3, ty+12, tw*2-6, 3, k)
    cw = P['ch']
    for i in range(9):
        x = tx-18+i*4.2; y = ty-13+i*3
        g = to; g.set(x, y, S['chain']); g.set(x+1, y, S['chain']); g.set(x, y+1, k); g.set(x+2, y+1, S['chain'])
    for i in range(9):
        a = math.pi*(i/8); x = tx+math.cos(a)*-13+cw*math.sin(a)*.8; y = ty+15+math.sin(a)*(9+abs(cw))
        to.set(x, y, S['chain']); to.set(x+1, y, S['chain']); to.set(x, y+1, k)
    for s in (-1, 1):
        bc = '28' if S['basket'] else S['chain']
        bxx, byy = tx+s*9+cw*(1 if s > 0 else .5), ty+17
        to.poly([(bxx-3, byy), (bxx+3, byy), (bxx+4, byy+6), (bxx-4, byy+6)], bc); to.rect(bxx-1, byy+6, 2, 1, k)
        to.line(bxx-4, byy+6, bxx+4, byy+6, k, 0)
    out.over(to)
    # head
    hx, hy = int(tx+hdx), int(46+by+br+hdy)
    horns(out, S, hx, hy, rage)
    hd = L(W, H)
    for s in (-1, 1): hd.poly([(hx+s*8, hy-4), (hx+s*21, hy-6), (hx+s*20, hy-2), (hx+s*8, hy+1)], base)
    shag(hd, hx, hy, 11, 13, base, n=10, ln=2.5, arc=(math.pi*1.05, math.pi*1.95))
    hd.ell(hx, hy+6, 8.5, 7.5, S['face'], clip=True) if S['face'] != base else None
    hd.poly([(hx-7, hy+10), (hx-4, hy+22), (hx-1, hy+18), (hx, hy+26), (hx+1, hy+18), (hx+4, hy+22), (hx+7, hy+10)], base)
    hd.outline()
    for s in (-1, 1): hd.line(hx+s*10, hy-4, hx+s*18, hy-5, S['hi'], 0)
    mode = P.get('f', 'normal'); e = S['eye']
    if mode in ('normal', 'grin', 'roar'):
        for s in (-1, 1):
            ex = hx+(-7 if s < 0 else 3)
            hd.poly([(ex, hy-3), (ex+4, hy-3+(1 if s < 0 else -1)), (ex+4, hy-1), (ex, hy-1)], e)
            hd.set(ex+(3 if s < 0 else 1), hy-2, '30')
        hd.line(hx-9, hy-7, hx-2, hy-4, k); hd.line(hx+8, hy-7, hx+1, hy-4, k)
        hd.line(hx-9, hy-6, hx-3, hy-4, k); hd.line(hx+8, hy-6, hx+2, hy-4, k)
    elif mode == 'hurt':
        for sx, d in ((-5, 1), (5, -1)):
            hd.set(hx+sx-d, hy-5, k); hd.set(hx+sx, hy-4, k); hd.set(hx+sx+d, hy-3, k); hd.set(hx+sx, hy-2, k); hd.set(hx+sx-d, hy-1, k)
    elif mode == 'dizzy':
        for sx in (-5, 5):
            for d in (-1, 0, 1): hd.set(hx+sx+d, hy-3+d, k); hd.set(hx+sx+d, hy-3-d, k)
    hd.set(hx-2, hy+4, k); hd.set(hx+2, hy+4, k)
    mw = 7 if mode in ('grin', 'roar') else 5
    if mode == 'roar': hd.ell(hx, hy+10, 6, 3.5, k)
    else: hd.line(hx-mw, hy+8, hx+mw, hy+9 if mode != 'grin' else hy+8, k); hd.line(hx-mw, hy+8, hx-mw-1, hy+6, k); hd.line(hx+mw, hy+8, hx+mw+1, hy+6, k)
    for sx in (-4, 3): hd.rect(hx+sx, hy+9, 1, 3, S['fang'])
    # tongue
    if mode != 'normal' or tgl > 0 or True:
        tlay = L(W, H); ln = 9+tgl
        tp = [(hx, hy+10), (hx+tgx*.4, hy+10+ln*.5), (hx+tgx, hy+10+ln)]
        if P.get('wag'): tp = [(hx, hy+10), (hx+3, hy+15), (hx-2, hy+20), (hx+tgx, hy+10+ln)]
        taper(tlay, tp, 2.2, 2.6, S['tongue']); tlay.outline()
        tlay.path([(p[0], p[1]+1) for p in tp[:-1]], '06' if S['tongue'] == '16' else k)
        hd.over(tlay)
    out.over(hd)
    # birch in hand
    if 'birch' in P:
        (gx, gy), (ex2, ey2) = P['birch']; bz = L(W, H)
        ang = math.atan2(ey2-gy, ex2-gx); ln = math.dist((gx, gy), (ex2, ey2))
        for kk in range(-2, 3):
            a = ang+kk*.13
            bz.line(gx, gy, gx+math.cos(a)*ln, gy+math.sin(a)*ln, S['twig'][0], .6)
        bz.outline()
        for kk in range(-2, 3):
            a = ang+kk*.13; bz.set(gx+math.cos(a)*ln, gy+math.sin(a)*ln, S['twig'][1])
        bz.rect(gx+math.cos(ang)*8-2, gy+math.sin(ang)*8-1, 5, 3, '16')
        out.over(bz)
    if P.get('smear'):
        sm = L(W, H)
        for i in range(14):
            a = -1.1+i*.16; x = 66+math.cos(a)*34; y = 52+math.sin(a)*40
            sm.ell(x, y, 2.2-i*.06, 2.2-i*.06, '30')
        for i in range(10):
            a = -1.0+i*.16; x = 66+math.cos(a)*28; y = 52+math.sin(a)*34
            sm.set(x, y, S['twig'][1]); sm.set(x+1, y, S['twig'][1])
        out.over(sm)
    # arms + gloves
    for i, key in enumerate(('gl', 'gr')):
        s = -1 if i == 0 else 1
        big = P.get('bigL' if i == 0 else 'bigR')
        shx, shy = tx+s*(tw-2), ty-14
        gp = big[0] if big else P[key]
        el = (tx+s*(tw+4), ty+6) if gp[1] > ty else (tx+s*(tw+8), ty-10)
        if big: el = (tx+s*(tw-2), ty+8)
        ar = L(W, H)
        taper(ar, [(shx, shy), el], 6, 4.6, base); shag(ar, (shx+el[0])/2, (shy+el[1])/2, 5, 7, base, n=6, ln=2, ph=s*.4)
        taper(ar, [el, gp], 4.4, 3.6, base)
        ar.line(shx+s*2, shy+3, el[0]+s, el[1]-2, hi, .6, clip=True)
        ar.outline(); out.over(ar)
        glove(out, gp[0], gp[1], big[1] if big else 7.6, S['glove'], big=bool(big))
        if big:
            x, y = gp; r = big[1]
            for a, b, c, d in ((x-r-7, y-2, x-r-3, y-2), (x+r+3, y-4, x+r+7, y-4), (x-r-6, y+4, x-r-3, y+4)): out.line(a, b, c, d, '30')
    if P.get('lines'):
        for a, b, c, d in ((6, 108, 14, 104), (4, 118, 12, 118), (22, 130, 28, 124)): out.line(a, b, c, d, '30')
    if P.get('smoke') == 1:
        smoke(out, [(36, 124, 9), (56, 128, 10), (76, 124, 9), (24, 116, 6), (88, 116, 6), (46, 114, 6), (66, 114, 6)])
    if P.get('smoke') == 2:
        smoke(out, [(10, 70, 6), (102, 72, 6), (14, 120, 7), (98, 122, 7), (30, 132, 5), (82, 132, 5), (6, 96, 4), (106, 98, 4)])
    if P.get('red'):
        x, y = P['red']
        for d in range(-4, 5): out.set(x+d, y, '16'); out.set(x, y+d, '16')
        for dx, dy in ((-1, -1), (1, 1), (1, -1), (-1, 1)): out.set(x+dx, y+dy, '30')
    if P.get('stars'): star(out, hx-16, hy-30); star(out, hx+16, hy-32); star(out, hx, hy-38, '30')
    if rage:
        out = recolor(out, S)
        for (x, y) in ((hx-14, hy-40), (hx+14, hy-42), (hx-6, hy-48), (hx+8, hy-50), (hx-20, hy-30), (hx+20, hy-32)):
            if 0 <= y < H:
                out.set(x, y, '28'); out.set(x, y-1, '16'); out.set(x+1, y-2, '16')
    return out

def recolor(l, S):
    m = S['rage']
    for y in range(l.h):
        for x in range(l.w):
            c = l.a[y][x]
            if c in m: l.a[y][x] = m[c]
    return l

if __name__ == '__main__':
    from PIL import Image
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]; rg = [frame(st, p, rage=True) for p in POSES]
        a = sheet(fr, 4); b = sheet(rg, 4)
        im = Image.new('RGBA', (a.width, a.height*2), (0, 0, 0, 0)); im.paste(a, (0, 0)); im.paste(b, (0, a.height))
        im.save(f'krampus_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
