import json
from px import L, star, twinkle, sheet

W, H = 80, 104
POSES = ['idle1', 'idle2', 'wind', 'punch', 'hurt', 'dizzy', 'swind', 'throw', 'walk1', 'walk2', 'walk3']

def red_tell(l, x, y):
    for d in range(-3, 4):
        l.set(x+d, y, '16'); l.set(x, y+d, '16')
    for dx, dy in ((-1, -1), (1, 1), (1, -1), (-1, 1)): l.set(x+dx, y+dy, '30')

def snowball(l, x, y, r):
    s = L(W, H); s.ell(x, y, r, r, '21'); s.ell(x-.6, y-.6, r-1, r-1, '31', clip=True)
    s.ell(x-r*.2, y-r*.2, r*.78, r*.78, '30', clip=True); s.outline(); l.over(s)

def mitten(l, x, y, r, c, cuff, side, big=False):
    m = L(W, H); m.ell(x, y, r, r*.9, c)
    m.ell(x-side*r*.85, y-r*.15, r*.38, r*.42, c)
    m.ell(x-r*.35, y-r*.4, r*.28, r*.2, '30', clip=True)
    if not big: m.rect(x-r*.6, y+r*.5, r*1.2+1, 2, cuff, clip=True)
    m.outline(); l.over(m)

def ball(l, cx, cy, rx, ry, lumpy=False):
    b = L(W, H)
    b.ell(cx, cy, rx, ry, '21')
    if lumpy:
        for dx, dy, r in ((-.8, -.5, .3), (.85, -.2, .28), (-.6, .7, .3), (.7, .65, .25), (0, -.95, .22)):
            b.ell(cx+dx*rx, cy+dy*ry, rx*r, ry*r, '21')
    b.ell(cx-.7, cy-.7, rx-1, ry-1, '31', clip=True)
    b.ell(cx-rx*.18, cy-ry*.2, rx*.8, ry*.78, '30', clip=True)
    b.outline(); l.over(b); return b

# ---------- faces ----------
def coal_eyes(l, hx, hy, mode, gap=3):
    k = '0F'
    if mode in ('normal', 'angry', 'grit'):
        h = 1 if mode == 'grit' else 2
        l.rect(hx-gap-2, hy-3, 2, h, k); l.rect(hx+gap, hy-3, 2, h, k)
        if mode != 'normal':
            l.line(hx-gap-4, hy-7, hx-1, hy-5, k); l.line(hx+gap+3, hy-7, hx, hy-5, k)
    elif mode == 'hurt':
        for sx, d in ((-gap-1, 1), (gap+1, -1)):
            l.set(hx+sx-d, hy-5, k); l.set(hx+sx, hy-4, k); l.set(hx+sx+d, hy-3, k); l.set(hx+sx, hy-2, k); l.set(hx+sx-d, hy-1, k)
    elif mode == 'dizzy':
        for sx in (-gap-1, gap+1):
            for d in (-1, 0, 1): l.set(hx+sx+d, hy-3+d, k); l.set(hx+sx+d, hy-3-d, k)

def coal_mouth(l, hx, hy, mode, frown=False):
    k = '0F'
    if mode == 'hurt':
        l.ell(hx, hy+6, 2.5, 2.5, k); return
    if mode == 'grit':
        l.rect(hx-4, hy+5, 9, 2, k); return
    if mode == 'dizzy':
        l.path([(hx-4, hy+6), (hx-2, hy+5), (hx, hy+6), (hx+2, hy+5), (hx+4, hy+6)], k); return
    pts = [(-4, 5), (-2, 6), (0, 6), (2, 6), (4, 5)]
    if frown or mode == 'angry': pts = [(-4, 7), (-2, 6), (0, 6), (2, 6), (4, 7)]
    for x, y in pts: l.rect(hx+x, hy+y, 1+(x == 0), 1, k)

def nose(l, hx, hy, kind):
    n = L(W, H)
    if kind == 'carrot': n.poly([(hx, hy-1), (hx+11, hy+2), (hx, hy+3)], '27')
    if kind == 'short': n.poly([(hx, hy-1), (hx+7, hy+1), (hx, hy+3)], '27')
    if kind == 'icicle': n.poly([(hx-3, hy-1), (hx+3, hy-1), (hx, hy+8)], '31'); n.set(hx-1, hy, '30')
    n.outline(); l.over(n)

def face_A(l, hx, hy, mode):
    k = '0F'
    for x in range(hx-8, hx+9):
        if l.get(x, hy-6) is not None: l.set(x, hy-6, '21', clip=True); l.set(x, hy-5, '21', clip=True)
    if mode in ('normal', 'angry', 'grit'):
        for sx in (-6, 2):
            l.rect(hx+sx, hy-3, 4, 2, k); l.set(hx+sx+(2 if sx < 0 else 1), hy-3, '16')
        l.line(hx-8, hy-6, hx-2, hy-4, k); l.line(hx+8, hy-6, hx+2, hy-4, k)
        l.line(hx-8, hy-7, hx-3, hy-5, k); l.line(hx+8, hy-7, hx+3, hy-5, k)
    else:
        coal_eyes(l, hx, hy, mode)
    if mode in ('normal', 'angry'):
        for x, y in ((-6, 7), (-4, 7), (-2, 6), (0, 6), (2, 5), (4, 5), (5, 4)): l.set(hx+x, hy+y, k)
        if mode == 'angry': l.rect(hx-3, hy+7, 6, 1, k)
    else:
        coal_mouth(l, hx, hy+1, mode)
    n = L(W, H); n.poly([(hx, hy-1), (hx+10, hy+5), (hx+1, hy+3)], '27'); n.outline(); l.over(n)

def face_B(l, hx, hy, mode):
    coal_eyes(l, hx, hy, 'angry' if mode == 'normal' else mode, 4)
    coal_mouth(l, hx, hy+3, mode, frown=True); nose(l, hx, hy, 'icicle')

def face_C(l, hx, hy, mode):
    if mode in ('normal', 'angry', 'grit'):
        g = L(W, H); g.rect(hx-10, hy-5, 20, 3, '12')
        for sx in (-4, 4): g.ell(hx+sx, hy-3, 4, 3.4, '12')
        g.outline()
        for sx in (-4, 4):
            g.ell(hx+sx, hy-3, 2.6, 2.2, '28'); g.set(hx+sx-1, hy-4, '30')
            g.rect(hx+sx+(0 if mode == 'normal' else -1), hy-3, 1, 2 if mode != 'grit' else 1, '0F')
        l.over(g)
    else:
        coal_eyes(l, hx, hy, mode)
    coal_mouth(l, hx, hy+1, mode); nose(l, hx, hy+1, 'short')

# ---------- headwear ----------
def hat_A(l, hx, hy, off):
    x, y = hx+off[0], hy+off[1]; h = L(W, H)
    y += 2
    h.poly([(x-13, y-10), (x+13, y-13), (x+13, y-10), (x-13, y-7)], '0F')
    h.poly([(x-8, y-11), (x+9, y-13), (x+12, y-31), (x-5, y-30)], '0F')
    h.poly([(x-8, y-15), (x+9, y-17), (x+9, y-13), (x-8, y-11)], '16', clip=True)
    h.outline('21'); h.line(x-5, y-17, x-3, y-28, '30'); h.rect(x-12, y-9, 3, 1, '30')
    l.over(h)

def bucket_B(l, hx, hy, off):
    x, y = hx+off[0], hy+off[1]; b = L(W, H)
    b.poly([(x-12, y-7), (x+13, y-7), (x+10, y-25), (x-9, y-25)], '10')
    b.rect(x-12, y-10, 25, 3, '00', clip=True); b.rect(x-11, y-21, 23, 2, '00', clip=True)
    b.rect(x-6, y-24, 2, 13, '30', clip=True)
    b.outline(); b.path([(x-9, y-22), (x-13, y-15), (x-12, y-9)], '00'); l.over(b)

def beanie_C(l, hx, hy, off):
    x, y = hx+off[0], hy+off[1]; b = L(W, H)
    b.ell(x, y-5, 11, 9, '12')
    for yy in range(int(y-4), H):
        for xx in range(W): b.a[yy][xx] = None
    b.rect(x-11, y-7, 23, 3, '28', clip=True); b.rect(x-4, y-13, 2, 6, '28', clip=True)
    b.outline(); b.ell(x, y-15, 3.6, 3.6, '27'); b.set(x-1, y-16, '30')
    l.over(b)

# ---------- feet ----------
def boots_A(l, lg, bx):
    pass

def boots_B(l, lg, bx):
    for i, (cx, s) in enumerate(((28, -1), (52, 1))):
        dx, lift = lg[i]; l.rect(cx+dx-5, 92-lift, 10, 8, '00'); l.ell(cx+dx+s*2, 100-lift, 8, 3.6, '00')
        l.rect(cx+dx-5, 92-lift, 10, 2, '10', clip=True)

def skates_C(l, lg, bx):
    for i, (cx, s) in enumerate(((33, -1), (47, 1))):
        dx, lift = lg[i]; l.ell(cx+dx, 96.5-lift, 5, 4, '12'); l.rect(cx+dx-3, 93-lift, 2, 3, '28', clip=True)
        l.rect(cx+dx-6, 101-lift, 13, 1, '30'); l.set(cx+dx-3, 100-lift, '30'); l.set(cx+dx+3, 100-lift, '30')

# ---------- body decor ----------
def decor_A(l, which, cx, cy):
    if which == 1:
        for dy in (-3, 3, 8): l.rect(cx-1, cy+dy, 2, 2, '0F')
        s = L(W, H); s.rect(cx-10, cy-13, 21, 4, '16'); s.rect(cx+4, cy-11, 5, 11, '16')
        for x in range(cx-8, cx+10, 4): s.rect(x, cy-13, 2, 4, '1A', clip=True)
        s.rect(cx+4, cy-5, 5, 2, '1A', clip=True); s.outline(); l.over(s)

def decor_B(l, which, cx, cy):
    if which == 0:
        for dy in (-12, -4): l.ell(cx, cy+dy, 1.6, 1.6, '0F')

def decor_C(l, which, cx, cy):
    if which == 1:
        s = L(W, H); s.rect(cx-9, cy-10, 19, 4, '12'); s.rect(cx-9, cy-8, 19, 1, '28', clip=True); s.outline(); l.over(s)
        for dy in (-1, 5): l.rect(cx-1, cy+dy, 2, 2, '0F')

def mk_poses(guard, head, walk):
    (lx, ly), (rx, ry) = guard; hx, hy = head
    P = {
      'idle1': dict(gl=(lx, ly), gr=(rx, ry)),
      'idle2': dict(sq=1, gl=(lx, ly+1), gr=(rx, ry+1)),
      'wind':  dict(b=(2, 0), gl=(lx, ly), gr=(rx+15, ry-12), f='angry', tw=(hx-6, hy-4)),
      'punch': dict(b=(0, 2), h=(-1, 1), gl=(lx-1, ly+2), big=((40, ly+22), 11), f='grit'),
      'hurt':  dict(b=(-1, 0), h=(-4, -1), gl=(lx-17, ly-8), gr=(rx+17, ry-8), f='hurt', hat=(-9, -9)),
      'dizzy': dict(b=(1, 1), h=(2, 2), gl=(lx-7, ly+22), gr=(rx+7, ry+22), f='dizzy', stars=1, hat=(1, 5)),
      'swind': dict(b=(-2, 0), gl=(lx, ly), gr=(rx+13, hy-11), hold=((rx+15, hy-17), 5), red=(rx+22, hy-24), f='angry'),
      'throw': dict(b=(0, 1), gl=(lx-1, ly+2), gr=(rx-3, ry+9), sball=((40, ly+26), 12), f='grit'),
    }
    for k, v in walk.items():
        d = dict(gl=(lx+v.get('g', (0, 0))[0], ly+v.get('g', (0, 0))[1]), gr=(rx+v.get('g', (0, 0))[0], ry+v.get('g', (0, 0))[1])); d.update(v); P[k] = d
    return P

SPEC = {
 'A': dict(name='Top Hat', balls=[(40, 86, 19, 17), (40, 60, 13, 12), (40, 39, 10, 10)], sh=((29, 58), (51, 58)),
           arm='twig', mit='16', cuff='30', face=face_A, head=hat_A, feet=boots_A, decor=decor_A, lean_mode='hop',
           pose=mk_poses(((31, 56), (49, 56)), (40, 39), {
               'walk1': dict(sq=4, g=(-2, 5), hat=(0, 2)),
               'walk2': dict(b=(0, -6), sq=-1, g=(0, -7), shadow=13),
               'walk3': dict(b=(0, -10), g=(2, -8), hat=(1, -6), shadow=11)})),
 'B': dict(name='Bucket-Head Bruiser', balls=[(40, 79, 24, 21), (40, 45, 14, 13)], sh=((22, 66), (58, 66)),
           arm='snow', mit='16', cuff='30', face=face_B, head=bucket_B, feet=boots_B, decor=decor_B, lean_mode='sway',
           pose=mk_poses(((28, 58), (52, 58)), (40, 45), {
               'walk1': dict(b=(-2, 0), lg=((-1, 6), (0, 0)), g=(-2, 0)),
               'walk2': dict(sq=1, g=(0, 1)),
               'walk3': dict(b=(2, 0), lg=((0, 0), (1, 6)), g=(2, 0))})),
 'C': dict(name='Avalanche Kid', balls=[(40, 82, 15, 16), (40, 58, 12, 11), (40, 38, 10, 10)], sh=((30, 56), (50, 56)), lumpy=True,
           arm='twig', mit='12', cuff='28', face=face_C, head=beanie_C, feet=skates_C, decor=decor_C, lean_mode='skate',
           pose=mk_poses(((32, 54), (48, 54)), (40, 38), {
               'walk1': dict(lean=-3, b=(-3, 0), lg=((-9, 0), (3, 4)), g=(-10, 0)),
               'walk2': dict(sq=2, lg=((2, 0), (-2, 0)), g=(0, 2)),
               'walk3': dict(lean=3, b=(3, 0), lg=((-3, 4), (9, 0)), g=(10, 0))})),
}

def frame(st, pose):
    S = SPEC[st]; P = S['pose'][pose]
    bx, by = P.get('b', (0, 0)); lean = P.get('lean', 0); sq = P.get('sq', 0); hdx, hdy = P.get('h', (0, 0))
    out = L(W, H)
    if P.get('shadow'): out.ell(40+bx, 102, P['shadow'], 1.6, '0F')
    ft = L(W, H); S['feet'](ft, P.get('lg', ((0, 0), (0, 0))), bx); ft.outline(); out.over(ft)
    n = len(S['balls']); pos = []
    for i, (cx, cy, rx, ry) in enumerate(S['balls']):
        ox, oy = bx+lean*i, by + (sq if i == 0 else sq*2)
        if i == n-1: ox += hdx; oy += hdy
        cx2, cy2, ry2 = cx+ox, cy+oy, ry-(sq if i == 0 else 0)
        ball(out, cx2, cy2, rx, ry2, S.get('lumpy'))
        pos.append((cx2, cy2))
        if i < n-1: S['decor'](out, i, int(cx2), int(cy2))
    hx, hy = pos[-1]
    S['face'](out, int(hx), int(hy), P.get('f', 'normal'))
    S['head'](out, int(hx), int(hy), P.get('hat', (0, 0)))
    if n == 2: S['decor'](out, 0, int(pos[0][0]), int(pos[0][1]))
    anchor = min(1, n-2) if n > 2 else 0
    ax, ay = bx+lean*anchor, by+(sq*2 if anchor else sq)
    for i, key in enumerate(('gl', 'gr')):
        if key == 'gr' and P.get('big'): continue
        gx, gy = P[key]; sx, sy = S['sh'][i][0]+ax, S['sh'][i][1]+ay; side = -1 if i == 0 else 1
        a = L(W, H)
        if S['arm'] == 'twig':
            a.line(sx, sy, gx, gy, '0F', 1); mx, my = sx+(gx-sx)*.5, sy+(gy-sy)*.5
            a.line(mx, my, mx+side*2, my-4, '0F', 0)
        else:
            a.line(sx, sy, gx, gy, '30', 4); a.line(sx+1, sy+2, gx+1, gy+2, '31', 1.5, clip=True)
        a.outline(); out.over(a)
        mitten(out, gx, gy, 7.5 if st == 'B' else 6.2, S['mit'], S['cuff'], side)
    if P.get('big'):
        (gx, gy), r = P['big']; mitten(out, gx, gy, r+(1 if st == 'B' else 0), S['mit'], S['cuff'], 1, big=True)
        for a_, b_, c_, d_ in ((gx-r-7, gy-2, gx-r-3, gy-2), (gx+r+3, gy-4, gx+r+7, gy-4), (gx-r-6, gy+4, gx-r-3, gy+4)): out.line(a_, b_, c_, d_, '30')
    if P.get('hold'): (x, y), r = P['hold']; snowball(out, x, y, r)
    if P.get('sball'):
        (x, y), r = P['sball']; snowball(out, x, y, r)
        for a_, b_, c_, d_ in ((x-r-8, y-3, x-r-3, y-3), (x+r+3, y-5, x+r+8, y-5), (x-r-7, y+4, x-r-3, y+4), (x+r+3, y+3, x+r+6, y+3)): out.line(a_, b_, c_, d_, '30')
    if P.get('tw'): twinkle(out, *P['tw'])
    if P.get('red'): red_tell(out, *P['red'])
    if P.get('stars'): star(out, int(hx)-13, int(hy)-20); star(out, int(hx)+13, int(hy)-22); star(out, int(hx), int(hy)-27, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'sam_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
