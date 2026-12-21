"""Santa's Little Helper, the elf referee. Front view, 48x80 logical frame (feet on the bottom row).
Build with L.MX, L.MY = 8, 8 for the safety margin (real frame 64x88)."""
import json
from px import L, sheet

W, H = 48, 80
k = '0F'
CX = 24

POSES = ['idle1', 'idle2', 'walk1', 'walk2', 'walk3', 'fight', 'countup', 'countdown', 'point', 'ko1', 'ko2', 'raise']

SPEC = {
 # A: a proper boxing referee who happens to be an elf
 'A': dict(name='Striped Ref', shirt='stripes', sleeve='30', legs='00', shoe='1A', curl='16', hat='1A', band='16', tip='28',
           skin='36', tie=True, whistle=True, collar=None, belt=None, old=False, stock=None),
 # B: a workshop elf in tunic and candy-cane stockings, with a ref's bow tie and whistle
 'B': dict(name='Workshop Whistle', shirt='tunic', sleeve='1A', legs='stripe', shoe='16', curl='16', hat='16', band='30', tip='30',
           skin='36', tie=True, whistle=True, collar='30', belt='16', old=False, stock=('16', '30')),
 # C: the old head elf, spectacles and moustache, waistcoat and stopwatch
 'C': dict(name='Head Elf', shirt='vest', sleeve='30', legs='1A', shoe='0F', curl='28', hat='1A', band='30', tip='30',
           skin='36', tie=True, whistle=False, collar=None, belt=None, old=True, stock=None),
}

# hands: hl/hr = (x, y) of each hand, b = body bob, lg = legs, mouth, fl/fr = pointing finger direction
POSE = {
 'idle1': dict(hl=(13, 55), hr=(35, 55)),
 'idle2': dict(b=1, hl=(13, 56), hr=(35, 56)),
 'walk1': dict(hl=(15, 52), hr=(34, 57), lg='l'),
 'walk2': dict(b=-1, hl=(13, 55), hr=(35, 55)),
 'walk3': dict(hl=(14, 57), hr=(33, 52), lg='r'),
 'fight': dict(hl=(4, 40), hr=(44, 40), mouth='whistle', lg='wide'),
 'countup': dict(hl=(14, 54), hr=(35, 12), mouth='open', fr='up'),
 'countdown': dict(b=1, hl=(14, 54), hr=(42, 52), mouth='open', fr='down', lg='lunge'),
 'point': dict(hl=(14, 54), hr=(46, 36), mouth='open', fr='side', lg='wide'),
 'ko1': dict(hl=(29, 9), hr=(19, 9), mouth='open', cross=True),
 'ko2': dict(hl=(6, 12), hr=(42, 12), mouth='open', lg='wide'),
 'raise': dict(hl=(14, 54), hr=(37, 4), mouth='smile', fr='up', lg='toes'),
}


def frame(st, pose):
    S = SPEC[st]; P = POSE[pose]
    b = P.get('b', 0); out = L(W, H)
    hip = 56+b; sh = 37+b; hx, hy = CX, 25+b
    # ---- legs and curly shoes
    lg = L(W, H); mode = P.get('lg')
    def leg(x0, x1, foot_y, side):
        lc = S['legs'] if S['legs'] != 'stripe' else S['stock'][1]
        lg.line(x0, hip, x1, foot_y-3, lc, 1.9)
        if S['legs'] == 'stripe':
            for y in range(int(hip)+1, int(foot_y-2), 3):
                for dx in (-2, -1, 0, 1, 2):
                    t = (y-hip)/max(1, foot_y-3-hip); xx = x0+(x1-x0)*t
                    lg.set(xx+dx, y, S['stock'][0], clip=True); lg.set(xx+dx, y+1, S['stock'][0], clip=True)
        lg.ell(x1+side*2, foot_y-1.5, 4.5, 2.3, S['shoe'])
        lg.line(x1+side*5, foot_y-2, x1+side*7, foot_y-5, S['shoe'], .8)        # curled toe
        lg.set(x1+side*7, foot_y-6, S['curl']); lg.set(x1+side*8, foot_y-6, S['curl'])
    if mode == 'l':   leg(21, 19, 76, -1); leg(27, 29, 79, 1)
    elif mode == 'r': leg(21, 19, 79, -1); leg(27, 29, 76, 1)
    elif mode == 'wide': leg(21, 15, 79, -1); leg(27, 33, 79, 1)
    elif mode == 'lunge': leg(21, 16, 79, -1); leg(27, 31, 79, 1)
    elif mode == 'toes': leg(21, 20, 78, -1); leg(27, 28, 78, 1)
    else: leg(21, 19, 79, -1); leg(27, 29, 79, 1)
    lg.outline(); out.over(lg)
    # ---- arms (behind the torso where they start), drawn first so the shirt covers the shoulder joint
    arms = L(W, H)
    def arm(side, hand):
        x0, y0 = CX+side*8, sh+3
        x1, y1 = hand
        if P.get('cross'):
            ex, ey = CX+side*10, sh-6
        else:
            mx, my = (x0+x1)/2, (y0+y1)/2
            ex, ey = mx+side*3, my+2 if y1 > y0 else my
        arms.line(x0, y0, ex, ey, S['sleeve'], 1.9); arms.line(ex, ey, x1, y1, S['sleeve'], 1.7)
        if S['shirt'] == 'stripes':
            arms.set(ex, ey, k)
    arm(-1, P['hl']); arm(1, P['hr'])
    arms.outline(); out.over(arms)
    # ---- torso
    to = L(W, H)
    if S['shirt'] == 'tunic':
        to.poly([(CX-8, sh), (CX+8, sh), (CX+10, hip+3), (CX-10, hip+3)], '1A')
        for i, x in enumerate(range(CX-10, CX+10, 4)):                     # zig-zag hem
            to.poly([(x, hip+2), (x+4, hip+2), (x+2, hip+5)], '1A')
        to.rect(CX-9, hip-4, 18, 3, S['belt']); to.rect(CX-2, hip-5, 4, 5, '28'); to.rect(CX-1, hip-4, 2, 3, S['belt'])
        to.line(CX+6, sh+3, CX+8, hip-6, '0A' if False else '1A', 0)
    elif S['shirt'] == 'vest':
        to.poly([(CX-8, sh), (CX+8, sh), (CX+9, hip+1), (CX-9, hip+1)], '30')
        to.poly([(CX-8, sh), (CX-2, sh), (CX-1, hip+1), (CX-9, hip+1)], '16')
        to.poly([(CX+2, sh), (CX+8, sh), (CX+9, hip+1), (CX+1, hip+1)], '16')
        for y in (sh+7, sh+11, sh+15): to.set(CX-3, y, '28'); to.set(CX+2, y, '28')
        to.path([(CX-6, sh+10), (CX-3, sh+12), (CX+3, sh+12)], '28', 0)        # stopwatch chain
        to.rect(CX-9, hip, 18, 4, S['legs'])
    else:
        to.poly([(CX-8, sh), (CX+8, sh), (CX+9, hip+1), (CX-9, hip+1)], '30')
        for x in range(CX-8, CX+9, 3): to.line(x, sh, x, hip+1, k, 0, clip=True)   # referee stripes
        to.rect(CX-9, hip, 18, 4, S['legs'])
    to.outline(); out.over(to)
    for side in (-1, 1):                                                     # shirt sleeves cap the shoulder
        c = L(W, H); c.ell(CX+side*8, sh+3, 3.2, 3, S['sleeve'] if S['shirt'] != 'vest' else '30')
        if S['shirt'] == 'stripes': c.line(CX+side*8, sh, CX+side*8, sh+6, k, 0, clip=True)
        c.outline(); out.over(c)
    if S['collar']:
        out.rect(CX-6, sh-1, 12, 3, S['collar'])
    # ---- head: big pointed ears, face, hat
    hd = L(W, H)
    for side in (-1, 1):
        hd.poly([(hx+side*5, hy-1), (hx+side*14, hy-6), (hx+side*6, hy+4)], S['skin'])
    hd.ell(hx, hy+1, 7, 7.5, S['skin'])
    if S['old']:
        hd.ell(hx, hy+8, 6, 3.5, '30')                                       # little white beard
    hd.outline()
    for side in (-1, 1):
        hd.line(hx+side*7, hy, hx+side*11, hy-3, '26' if False else '16', 0, clip=True)   # inner ear
    ex = 3
    if S['old']:
        for side in (-1, 1):                                                 # round spectacles
            for (dx, dy) in ((-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (1, -1), (-1, 1), (1, 1)):
                hd.set(hx+side*ex+dx-(1 if side < 0 else 0), hy+dy, k)
        hd.set(hx-1, hy, k); hd.set(hx, hy, k)
        for side in (-1, 1): hd.rect(hx+side*ex-(1 if side < 0 else 0)-1, hy-3, 3, 1, '30')   # white brows
    for side in (-1, 1):
        hd.set(hx+side*ex-(1 if side < 0 else 0), hy, k)                    # eyes
        hd.set(hx+side*ex-(1 if side < 0 else 0), hy+1, k)
        hd.set(hx+side*5-(1 if side < 0 else 0), hy+3, '16')                # rosy cheeks
    hd.set(hx-1, hy+3, '16') if not S['old'] else None
    m = P.get('mouth', 'smile')
    if S['old']:
        hd.poly([(hx, hy+4), (hx-5, hy+5), (hx-4, hy+7), (hx, hy+6)], '30'); hd.poly([(hx, hy+4), (hx+5, hy+5), (hx+4, hy+7), (hx, hy+6)], '30')
        if m == 'open': hd.rect(hx-1, hy+7, 2, 2, k)
    elif m == 'open':
        hd.rect(hx-2, hy+5, 4, 3, k); hd.rect(hx-1, hy+7, 2, 1, '16')
    elif m == 'whistle':
        hd.rect(hx-1, hy+5, 2, 2, k)
    else:
        hd.rect(hx-2, hy+6, 4, 1, k); hd.set(hx-3, hy+5, k); hd.set(hx+2, hy+5, k)
    out.over(hd)
    if S['whistle']:
        w = L(W, H)
        if m == 'whistle':
            w.rect(hx-1, hy+6, 6, 3, '28' if st == 'A' else '30'); w.set(hx+3, hy+6, k)
        else:
            w.path([(hx-4, hy+8), (hx-1, sh+6), (hx+4, hy+8)], k, 0)
            w.rect(hx-1, sh+6, 3, 2, '28' if st == 'A' else '30')
        out.over(w)
    if S['tie']:
        out.poly([(CX-4, sh), (CX, sh+2), (CX-4, sh+4)], k); out.poly([(CX+4, sh), (CX, sh+2), (CX+4, sh+4)], k)
        out.set(CX, sh+2, '16' if st == 'C' else k)
    # hat: cone flopping to the side, band, bell or pompom at the tip
    ht = L(W, H); flop = -1 if pose in ('walk3', 'countdown', 'ko2') else 1
    f = flop
    ht.poly([(hx-f*8, hy-4), (hx-f*4, hy-13), (hx+f*4, hy-18), (hx+f*12, hy-19), (hx+f*14, hy-17),
             (hx+f*7, hy-14), (hx+f*8, hy-4)], S['hat'])
    sh_c = None if st == 'A' else {'1A': '0A', '16': '06'}.get(S['hat'])
    if sh_c: ht.poly([(hx+f*3, hy-4), (hx+f*5, hy-13), (hx+f*12, hy-18), (hx+f*14, hy-17), (hx+f*7, hy-14), (hx+f*8, hy-4)], sh_c, clip=True)
    ht.rect(hx-8, hy-6, 16, 3, S['band'])
    ht.outline()
    for x in range(hx-7, hx+8, 3): ht.set(x, hy-5, '28' if S['band'] == '16' else '16' if st == 'B' else '1A' if False else S['band'])
    t = L(W, H); t.ell(hx+flop*15, hy-18, 2.6, 2.6, S['tip']); t.outline()
    if S['tip'] == '28': t.set(hx+flop*15, hy-17, k)                        # bell slot
    ht.over(t); out.over(ht)
    # ---- hands on top (white gloves for C, skin for the rest)
    for side, hand, fd in ((-1, P['hl'], P.get('fl')), (1, P['hr'], P.get('fr'))):
        hnd = L(W, H); x, y = hand; hc = '30' if S['old'] else S['skin']
        hnd.ell(x, y, 2.6, 2.6, hc)
        if fd == 'up': hnd.rect(x, y-5, 1.6, 4, hc)
        elif fd == 'down': hnd.rect(x, y+1, 1.6, 4, hc)
        elif fd == 'side': hnd.rect(x+1, y-1, 4, 1.6, hc)
        hnd.outline(); out.over(hnd)
    if S['old'] and pose in ('idle1', 'idle2', 'walk2'):
        sw = L(W, H); sw.ell(P['hl'][0], P['hl'][1]-4, 2.6, 2.6, '28'); sw.outline(); sw.set(P['hl'][0], P['hl'][1]-4, k); out.over(sw)   # stopwatch
    return out


# big count numbers 1..10, drawn in a chunky NES-style font
DIG = {
 '0': ['111', '101', '101', '101', '111'], '1': ['010', '110', '010', '010', '111'], '2': ['111', '001', '111', '100', '111'],
 '3': ['111', '001', '011', '001', '111'], '4': ['101', '101', '111', '001', '001'], '5': ['111', '100', '111', '001', '111'],
 '6': ['111', '100', '111', '101', '111'], '7': ['111', '001', '010', '010', '010'], '8': ['111', '101', '111', '101', '111'],
 '9': ['111', '101', '111', '001', '111'],
}

def number(n, w=32, h=24):
    l = L(w, h); s = str(n); u = 4
    tw = len(s)*3*u + (len(s)-1)*u; x0 = (l.w-tw)//2 - l.ox; y0 = (l.h-5*u)//2 - l.oy
    for i, ch in enumerate(s):
        for r, row in enumerate(DIG[ch]):
            for c, v in enumerate(row):
                if v == '1': l.rect(x0+i*4*u+c*u, y0+r*u, u, u, '30')
    l.outline(); return l


if __name__ == '__main__':
    L.MX, L.MY = 8, 8
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'elf_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    L.MX, L.MY = 0, 0
    sheet([number(i) for i in range(1, 11)], 4).save('elf_numbers.png')
    print(json.dumps(info))
