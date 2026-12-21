import json
from px import L, star, twinkle, sheet

W, H = 80, 120
POSES = ['idle1', 'idle2', 'wind', 'jabL', 'jabR', 'hook', 'block', 'hurt', 'dizzy', 'march1', 'march2', 'march3']

def glove(l, x, y, r, c, cuff='30', big=False):
    g = L(W, H); g.ell(x, y, r, r*.92, c)
    hl = '30' if c != '30' else '10'
    g.ell(x-r*.38, y-r*.4, r*.3, r*.22, hl if c != '30' else '36', clip=True)
    if not big: g.rect(x-r*.55, y+r*.55, r*1.1+1, 2, cuff if cuff != c else '28', clip=True)
    g.outline(); l.over(g)

SPEC = {
 'A': dict(name='Royal Guard', coat='16', trim='28', belt='30', pants='12', stripe='28', skin='36', cheek='26', hair='30',
           glove='30', tw=28, arm=3, hat='shako', jawc='36', wood=None, patch=False, sash=False),
 'B': dict(name='Iron Jaw', coat='07', trim='10', belt='0F', pants='17', stripe='27', skin='27', cheek='17', hair='30',
           glove='16', tw=34, arm=4, hat='dented', jawc='27', wood=('0F', '16'), patch=True, sash=False),
 'C': dict(name='Toy General', coat='12', trim='28', belt='30', pants='30', stripe='28', skin='36', cheek='26', hair='30',
           glove='30', tw=28, arm=3, hat='bearskin', jawc='36', wood=None, patch=False, sash=True),
}

POSE = {
 'idle1': dict(),
 'idle2': dict(b=(0, 1), jaw=2, g=(0, 1)),
 'wind':  dict(b=(2, 0), gr=(62, 40), f='angry', tw=(-5, -2)),
 'jabL':  dict(b=(-2, 1), bigL=((34, 78), 10), f='grit'),
 'jabR':  dict(b=(2, 1), bigR=((46, 78), 10), f='grit'),
 'hook':  dict(b=(4, 0), gr=(68, 60), hookr=9, f='grit', arc=1),
 'block': dict(b=(0, 2), gl=(36, 40), gr=(44, 40), gr_r=7.5, f='angry', clank=1),
 'hurt':  dict(b=(-1, 0), h=(-4, -2), hat=(-3, -1), gl=(15, 46), gr=(65, 46), f='hurt', jaw=4, chips=1),
 'dizzy': dict(b=(1, 2), h=(2, 2), hat=(1, 5), gl=(26, 76), gr=(54, 76), f='dizzy', jaw=3, stars=1),
 'march1': dict(b=(0, -1), lift=(9, 0), gl=(30, 62), gr=(50, 48)),
 'march2': dict(b=(0, 1), gl=(31, 56), gr=(49, 56)),
 'march3': dict(b=(0, -1), lift=(0, 9), gl=(30, 48), gr=(50, 62)),
}

def hat(l, S, x, y):
    k = '0F'; h = L(W, H)
    if S['hat'] == 'shako':
        h.rect(x-10, y-22, 20, 22, k); h.rect(x-11, y-2, 22, 3, k)
        h.rect(x-10, y-22, 20, 2, S['trim'], clip=True); h.rect(x-10, y-6, 20, 2, S['trim'], clip=True)
        h.ell(x, y-13, 3.2, 3.6, S['trim']); h.ell(x, y-13, 1.4, 1.6, '16')
        h.ell(x, y-25, 2.8, 4, '16')
        h.outline(); h.rect(x-8, y-19, 1, 11, '30')
    elif S['hat'] == 'dented':
        h.poly([(x-10, y), (x+10, y), (x+11, y-21), (x-8, y-23)], k); h.rect(x-11, y-2, 22, 3, k)
        h.line(x-8, y-23, x-4, y-19, '0F'); h.rect(x-10, y-7, 21, 2, '10', clip=True)
        h.ell(x+1, y-14, 3, 3.4, '10'); h.line(x-1, y-16, x+2, y-12, '0F')
        h.outline(); h.rect(x-7, y-18, 1, 9, '30'); h.line(x+4, y-20, x+7, y-15, '30')
    else:
        h.ell(x, y-14, 13, 16, k)
        for dx, dy in ((-11, -20), (-6, -28), (1, -30), (8, -27), (12, -19)): h.ell(x+dx, y+dy, 3.5, 3.5, k)
        for yy in range(int(y-2), H):
            for xx in range(W): h.a[yy][xx] = None
        h.rect(x-11, y-3, 22, 2, S['trim']); h.ell(x+9, y-14, 2.5, 4, '16')
        h.outline()
        for dx, dy in ((-9, -22), (-5, -26), (-10, -12), (-7, -17)): h.set(x+dx, y+dy, '30')
    l.over(h)

def head(l, S, hx, hy, mode, jaw):
    k = '0F'; hd = L(W, H); w = 20 if S['tw'] < 34 else 22
    hd.rect(hx-w//2+1, hy, w-2, 15, S['skin'])
    hd.rect(hx-w//2, hy+14+jaw, w, 9, S['jawc'])
    if jaw: hd.rect(hx-w//2+2, hy+14, w-4, jaw, k)
    hd.outline()
    hd.rect(hx-w//2+2, hy+14+jaw, w-4, 2, '30'); [hd.rect(x, hy+14+jaw, 1, 2, k) for x in range(hx-w//2+4, hx+w//2-2, 3)]
    if S['wood']:
        hd.rect(hx-w//2-1, hy+15+jaw, 3, 3, '10'); hd.rect(hx+w//2-2, hy+15+jaw, 3, 3, '10')
        hd.line(hx+3, hy+2, hx+6, hy+9, S['wood'][0])
    for s in (-1, 1):
        hd.rect(hx+s*(w//2+1)-(2 if s > 0 else 2), hy+2, 4, 14 + (6 if S['hat'] == 'bearskin' else 0) * 0, S['hair'])
    must = L(W, H)
    if S['sash']:
        must.poly([(hx-10, hy+13), (hx-2, hy+10), (hx, hy+12), (hx+2, hy+10), (hx+10, hy+13), (hx+11, hy+9), (hx+3, hy+12), (hx-3, hy+12), (hx-11, hy+9)], S['hair'])
    else:
        must.poly([(hx-6, hy+13), (hx-1, hy+10), (hx, hy+11), (hx+1, hy+10), (hx+6, hy+13), (hx, hy+13)], S['hair'])
    must.outline(); hd.over(must)
    hd.rect(hx-1, hy+5, 2, 5, S['cheek'])
    hd.rect(hx-8, hy+9, 2, 2, S['cheek']); hd.rect(hx+6, hy+9, 2, 2, S['cheek'])
    ey = hy+5
    if mode in ('normal', 'angry', 'grit'):
        for sx in (-5, 3):
            h_ = 1 if mode == 'grit' else 3
            hd.rect(hx+sx, ey, 2, h_, k)
            if mode != 'grit': hd.set(hx+sx, ey, '30')
        hd.line(hx-8, ey-3, hx-2, ey-1, k); hd.line(hx+7, ey-3, hx+1, ey-1, k)
        hd.line(hx-8, ey-2, hx-3, ey-1, k); hd.line(hx+7, ey-2, hx+2, ey-1, k)
    elif mode == 'hurt':
        for sx, d in ((-4, 1), (4, -1)):
            hd.set(hx+sx-d, ey-1, k); hd.set(hx+sx, ey, k); hd.set(hx+sx+d, ey+1, k); hd.set(hx+sx, ey+2, k); hd.set(hx+sx-d, ey+3, k)
    elif mode == 'dizzy':
        for sx in (-4, 4):
            for d in (-1, 0, 1): hd.set(hx+sx+d, ey+1+d, k); hd.set(hx+sx+d, ey+1-d, k)
    if S['patch'] and mode in ('normal', 'angry', 'grit'):
        hd.rect(hx-7, ey-1, 5, 5, k); hd.line(hx-9, ey-3, hx+9, ey-4, k)
    l.over(hd)

def frame(st, pose):
    S = SPEC[st]; P = POSE[pose]; k = '0F'
    bx, by = P.get('b', (0, 0)); hdx, hdy = P.get('h', (0, 0)); g = P.get('g', (0, 0)); tw = S['tw']
    out = L(W, H)
    # legs + boots
    lift = P.get('lift', (0, 0))
    lg = L(W, H)
    for i, s in enumerate((-1, 1)):
        lx = 40+s*5+bx*.3-4; top = 84+by; lf = lift[i]
        bt = 103-lf
        lg.rect(lx, top, 9, bt-top, S['pants']); lg.rect(lx+(7 if s > 0 else 1), top, 1, bt-top, S['stripe'], clip=True)
        lg.rect(lx-1, bt, 11, 16-(lf//3), k)
        if lf: lg.ell(lx+4.5, bt+15-lf//3, 5.5, 2.2, S['stripe'])
    lg.outline('0F')
    for i, s in enumerate((-1, 1)):
        lx = 40+s*5+bx*.3-4; bt = 103-lift[i]; lg.rect(lx+1, bt+2, 1, 8, '30')
    out.over(lg)
    # coat
    cx, cy = 40+bx, 48+by
    co = L(W, H)
    co.rect(cx-tw/2, cy, tw, 32, S['coat'])
    co.poly([(cx-tw/2, cy+30), (cx+tw/2, cy+30), (cx+tw/2+3, cy+40), (cx-tw/2-3, cy+40)], S['coat'])
    co.rect(cx-tw/2, cy+30, tw, 3, S['belt'] if not S['sash'] else '0F', clip=True)
    co.rect(cx-2, cy+30, 4, 3, S['trim'], clip=True)
    if S['sash']:
        co.line(cx-tw/2, cy+2, cx+tw/2, cy+28, '16', 2.2, clip=True)
        for i, c in enumerate(('28', '16', '28')): co.rect(cx-tw/2+4+i*4, cy+8, 3, 5, c, clip=True)
        for dy in (6, 14, 22): co.rect(cx+tw/2-6, cy+dy, 2, 2, '28', clip=True)
    else:
        co.line(cx-tw/2+1, cy+1, cx+tw/2-1, cy+29, S['belt'], 1.4, clip=True)
        co.line(cx+tw/2-1, cy+1, cx-tw/2+1, cy+29, S['belt'], 1.4, clip=True)
        co.ell(cx, cy+15, 2.4, 2.4, S['trim'], clip=True)
    if S['patch']:
        for (px, py, w, h) in ((-tw/2, 4, 6, 5), (tw/2-8, 18, 8, 6), (-tw/2+3, 22, 5, 4)): co.rect(cx+px, cy+py, w, h, S['wood'][1], clip=True)
        co.line(cx+5, cy+3, cx+9, cy+12, S['wood'][0], 0, clip=True)
    co.outline()
    for s in (-1, 1):
        ep = L(W, H); ep.ell(cx+s*tw/2, cy+2, 6, 3, S['trim']); ep.outline()
        for d in (-4, -1, 2): ep.rect(cx+s*tw/2+d, cy+5, 1, 3, S['trim'])
        co.over(ep)
    out.over(co)
    # head + hat
    hx, hy = int(40+bx+hdx), int(26+by+hdy)
    head(out, S, hx, hy, P.get('f', 'normal'), P.get('jaw', 0))
    ho = P.get('hat', (0, 0)); hat(out, S, hx+ho[0], hy+ho[1])
    # arms + gloves
    gl = P.get('gl', (33+g[0]+bx, 50+g[1]+by)); gr = P.get('gr', (47+g[0]+bx, 50+g[1]+by))
    for i, key in enumerate(('gl', 'gr')):
        s = -1 if i == 0 else 1
        big = P.get('bigL' if i == 0 else 'bigR')
        shx, shy = cx+s*(tw/2-2), cy+5
        if big:
            (x, y), r = big
            ar = L(W, H); ar.line(shx, shy, x, y-5, S['coat'], S['arm']+1); ar.outline(); out.over(ar)
            glove(out, x, y, r, S['glove'], big=True)
            for a, b, c, d in ((x-r-6, y-2, x-r-2, y-2), (x+r+2, y-4, x+r+6, y-4), (x-r-5, y+4, x-r-2, y+4)): out.line(a, b, c, d, '30')
            continue
        gx, gy = gl if i == 0 else gr
        ar = L(W, H); ar.line(shx, shy, gx, gy, S['coat'], S['arm']); ar.outline()
        mx, my = shx+(gx-shx)*.78, shy+(gy-shy)*.78; ar.ell(mx, my, S['arm']+.5, S['arm']+.5, '30', clip=True)
        out.over(ar)
        r = P.get('gr_r', 6.6) if i == 1 or P.get('gr_r') else 6.6
        if key == 'gr' and P.get('hookr'): r = P['hookr']
        if P.get('gr_r'): r = P['gr_r']
        glove(out, gx, gy, r, S['glove'], S['trim'])
    if P.get('arc'):
        for a in range(5): out.set(54+a*3, 44+a*a, '30'); out.set(55+a*3, 44+a*a, '30')
    if P.get('clank'):
        for a, b, c, d in ((26, 30, 30, 34), (54, 30, 50, 34), (24, 40, 29, 40), (56, 40, 51, 40), (27, 49, 31, 46), (53, 49, 49, 46)): out.line(a, b, c, d, '30')
    if P.get('chips'):
        for (x, y, c) in ((60, 24, S['skin']), (64, 30, '30'), (58, 34, S['coat']), (66, 20, S['skin']), (62, 38, '30')):
            out.rect(x, y, 2, 2, c); out.set(x+2, y, '0F')
    if P.get('tw'): twinkle(out, hx+P['tw'][0], hy+5+P['tw'][1])
    if P.get('stars'): star(out, hx-13, hy-26); star(out, hx+13, hy-24); star(out, hx, hy-30, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'crack_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
