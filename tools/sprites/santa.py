"""Santa, seen from behind (the player's boxer, behind-the-back view). Frame 64x112; feet at the bottom, headroom above for punches."""
import json
from px import L, star, sheet

W, H = 64, 112          # drawing space (logical)
OX, OY = 8, 8           # margin so wide or high poses never get cut off
FW, FH = W+2*OX, H+OY   # real frame size: 80x120, feet still on the bottom row

class OL(L):
    def __init__(s):
        L.__init__(s, FW, FH); s.ox, s.oy = 0, 0
    def set(s, x, y, c, clip=False):
        x = int(round(x)) if isinstance(x, float) else x
        y = int(round(y)) if isinstance(y, float) else y
        L.set(s, x+OX, y+OY, c, clip)
POSES = ['idle1', 'idle2', 'bodyL', 'bodyR', 'headL', 'headR', 'block', 'duck', 'dodgeL', 'dodgeR',
         'hurt', 'tired', 'down1', 'down2', 'getup', 'starwind', 'star', 'win1', 'win2', 'win3', 'win4']
k = '0F'

SPEC = {
 'A': dict(name='Classic Suit', suit='16', fur='30', skin='36', glove='1A', legs='16', torso='coat', bw=18, round=False, cane=False, bell=False),
 'B': dict(name='Fight Night', suit='16', fur='30', skin='36', glove='1A', legs='36', torso='vest', bw=17, round=False, cane=False, bell=False),
 'C': dict(name='Jolly and Round', suit='16', fur='30', skin='36', glove='1A', legs='16', torso='coat', bw=22, round=True, cane=True, bell=True),
}

# b: (dx of hips, dy), u: extra dx/dy for shoulders+head (lean), gl/gr glove pos + radius, lg: legs mode
POSE = {
 'idle1': dict(),
 'idle2': dict(b=(0, 1), gl=(12, 51, 7.5), gr=(52, 51, 7.5)),
 'bodyL': dict(u=(-2, 1), gl=(13, 36, 5.5), gr=(52, 50, 7.5), ext='L'),
 'bodyR': dict(u=(2, 1), gl=(12, 50, 7.5), gr=(51, 36, 5.5), ext='R'),
 'headL': dict(u=(-2, -1), gl=(22, 6, 5.5), gr=(52, 49, 7.5), ext='L'),
 'headR': dict(u=(2, -1), gl=(12, 49, 7.5), gr=(42, 6, 5.5), ext='R'),
 'block': dict(b=(0, 1), gl=(19, 46, 8), gr=(45, 46, 8)),
 'duck':  dict(b=(0, 14), u=(0, 4), gl=(13, 72, 7.5), gr=(51, 72, 7.5), lg='crouch'),
 'dodgeL': dict(b=(-6, 2), u=(-9, 3), gl=(5, 62, 7.5), gr=(36, 62, 7.5), lg='lean', lean=-1),
 'hurt':  dict(b=(0, 3), u=(0, 3), gl=(4, 44, 7), gr=(60, 44, 7), hat=(0, -5), flash=1),
 'tired': dict(b=(0, 3), u=(0, 6), gl=(13, 75, 7), gr=(51, 75, 7), sweat=1, puff=1),
 'down1': dict(b=(0, 22), u=(0, 4), gl=(6, 52, 7), gr=(58, 50, 7), lg='fall', hat=(6, -8)),
 'down2': dict(b=(0, 36), u=(0, 6), gl=(10, 92, 7), gr=(54, 92, 7), lg='sit', hat=(-5, 4), stars=1),
 'getup': dict(b=(0, 20), u=(0, 4), gl=(12, 80, 7.5), gr=(52, 76, 7.5), lg='kneel'),
 'starwind': dict(b=(0, 5), u=(3, 4), gl=(14, 64, 7.5), gr=(52, 84, 7.5), spark=(56, 74), lg='crouch'),
 'star':  dict(b=(0, -3), u=(1, -4), gl=(13, 54, 7.5), gr=(41, 0, 6.5), ext='R', trail=1, lg='toes'),
 'win':   dict(b=(0, -2), gl=(10, 14, 7), gr=(54, 14, 7), hat=(0, -2), win=1),
}

# Victory: Santa turns round to face the player and jumps up and down, pumping his gloves.
# j = how high he is off the mat, sq = squat, legs mode, gl/gr glove pos (+radius), mouth: smile / open
WIN = {
 'win1': dict(j=0, sq=6, lg='squat', gl=(16, 66, 7.5), gr=(48, 66, 7.5), mouth='smile'),
 'win2': dict(j=8, sq=0, lg='stretch', gl=(14, 10, 7), gr=(51, 52, 7.5), mouth='open'),
 'win3': dict(j=14, sq=0, lg='tuck', gl=(9, 14, 7), gr=(55, 14, 7), mouth='open', sparkle=1),
 'win4': dict(j=8, sq=0, lg='stretch', gl=(13, 52, 7.5), gr=(50, 10, 7), mouth='open'),
}

def win_front(st, pose):
    S = SPEC[st]; P = WIN[pose]
    dy = P['sq'] - P['j']                  # vertical offset of the whole upper body
    out = OL(); bw = S['bw']
    sx, sy = 32, 52+dy; hx, hy = 32, 40+dy
    feet = 111 - P['j']
    # shadow on the mat, smaller the higher he jumps
    if P['j']:
        sh = OL(); r = 13 - P['j']*.4
        sh.ell(32, 110, r, 2.4, '0F'); out.over(sh)
    # legs, seen from the front
    lg = OL(); c = S['legs']; hip = 80+dy
    def leg(x0, y0, kx, ky, x1, y1):
        lg.line(x0, y0, kx, ky, c, 3.4); lg.line(kx, ky, x1, y1-6, c, 3.2)
        lg.set(kx, ky, '26')
        lg.rect(x1-4, y1-11, 8, 3, '30'); lg.rect(x1-4, y1-11, 8, 1, '16')
        lg.rect(x1-4.5, y1-8, 9, 8, k); lg.rect(x1-3, y1-7, 3, 2, '06')   # boot with a toe shine
    if P['lg'] == 'squat':
        leg(25, hip, 16, hip+12, 20, 111); leg(39, hip, 48, hip+12, 44, 111)
    elif P['lg'] == 'tuck':
        leg(25, hip, 17, hip+11, 21, feet-4); leg(39, hip, 47, hip+11, 43, feet-4)
    else:
        leg(25, hip, 24, hip+14, 24, feet); leg(39, hip, 40, hip+14, 40, feet)
    lg.outline(); out.over(lg)
    # torso, front: vest with fur placket, braces straight down, belt and buckle, trunks
    to = OL(); tb = 84+dy
    to.poly([(sx-bw, sy), (sx+bw, sy), (32+bw-4, tb-4), (32-bw+4, tb-4)], S['suit'])
    to.ell(sx-bw+4, sy+3, 6, 5, S['suit']); to.ell(sx+bw-4, sy+3, 6, 5, S['suit'])
    to.rect(32-bw+3, tb-10, (bw-3)*2, 10, S['suit'])
    to.line(32-bw+6, sy+6, 32-bw+8, tb-14, '06', .7, clip=True)              # shade under the arms
    to.line(32+bw-6, sy+6, 32+bw-8, tb-14, '06', .7, clip=True)
    to.rect(30, sy+2, 4, tb-sy-15, S['fur'], clip=True)                       # fur placket down the front
    for yy in (sy+10, sy+17, sy+24): to.rect(31, yy, 2, 2, k, clip=True)       # buttons
    for x_ in (23, 40): to.rect(x_, sy+1, 2, tb-sy-14, k, clip=True)            # braces
    to.rect(32-bw+3, tb-15, (bw-3)*2, 3, k, clip=True)                         # belt
    to.rect(29, tb-16, 6, 5, '30', clip=True); to.rect(31, tb-15, 2, 3, k, clip=True)   # buckle
    to.rect(32-bw+3, tb-12, (bw-3)*2, 2, S['fur'])
    for x in range(int(32-bw+4), int(32+bw-3), 2): to.set(x, tb-10, '30', clip=True)
    to.line(32, tb-9, 32, tb-1, '06', 0, clip=True)
    for sd in (-1, 1): to.rect(32+sd*(bw-4)-1, tb-9, 2, 9, '30', clip=True)
    for sd in (-1, 1): to.ell(sx+sd*(bw-3), sy+2, 4, 4, S['fur'], clip=True)    # fur armholes
    to.outline(); out.over(to)
    # head, front: face, brows, cheeks, nose, moustache, big beard over the chest
    hd = OL()
    for sd in (-1, 1): hd.ell(hx+sd*8, hy+1, 3, 5, S['fur'])                   # hair at the sides
    hd.ell(hx, hy+1, 7.5, 7, S['skin'])
    hd.ell(hx, hy+12, 11, 9, S['fur'])                                         # beard
    hd.poly([(hx-8, hy+16), (hx+8, hy+16), (hx, hy+25)], S['fur'])
    hd.outline()
    for sd in (-1, 1):
        hd.rect(hx+sd*3-1 - (1 if sd < 0 else 0), hy-3, 3, 1, S['fur'])        # bushy brows
        hd.rect(hx+sd*3-(1 if sd < 0 else 0), hy-1, 1, 2, k)                   # eyes
        hd.set(hx+sd*5-(1 if sd < 0 else 0), hy+2, '26')                       # rosy cheeks
        hd.set(hx+sd*6-(1 if sd < 0 else 0), hy+2, '26')
    if P['mouth'] == 'smile':
        for sd in (-1, 1): hd.rect(hx+sd*1-(1 if sd < 0 else 0), hy-2, 1, 1, '30')   # happy squint
    hd.rect(hx-1, hy+2, 2, 2, '26')                                            # nose
    for sd in (-1, 1):                                                         # moustache wings
        hd.poly([(hx, hy+4), (hx+sd*7, hy+4), (hx+sd*8, hy+7), (hx+sd*3, hy+7)], S['fur'])
        hd.set(hx+sd*7, hy+7, k) if False else None
    if P['mouth'] == 'open':
        hd.rect(hx-2, hy+8, 4, 3, k); hd.rect(hx-1, hy+10, 2, 1, '06')         # shouting HO HO HO
    else:
        hd.rect(hx-2, hy+8, 4, 1, k); hd.set(hx-3, hy+7, k); hd.set(hx+2, hy+7, k)
    for xx in (-6, -2, 2, 6): hd.set(hx+xx, hy+16, '10' if False else '30')
    hd.line(hx-4, hy+14, hx-2, hy+20, '36' if False else '30', 0)
    out.over(hd)
    # hat, front: band across the brow, cone flopping to one side
    ht = OL(); tx, ty = hx, hy-3
    flop = -1 if pose == 'win4' else 1
    ht.ell(tx, ty-5, 9, 6, S['suit'])
    for yy in range(int(ty-2)+OY, FH):
        for xx in range(FW): ht.a[yy][xx] = None
    ht.poly([(tx-8, ty-7), (tx+8, ty-7), (tx+flop*13, ty-17), (tx+flop*4, ty-14)], S['suit'])
    ht.poly([(tx+flop*1, ty-7), (tx+flop*8, ty-7), (tx+flop*13, ty-17), (tx+flop*7, ty-12)], '06', clip=True)
    ht.rect(tx-10, ty-4, 20, 4, S['fur'])
    for x in range(int(tx-9), int(tx+10), 3): ht.set(x, ty, S['fur'])
    ht.outline()
    pc = OL(); pc.ell(tx+flop*14, ty-18, 3.4, 3.4, S['fur']); pc.ell(tx+flop*16, ty-19, 2, 2, S['fur']); pc.outline()
    ht.over(pc); out.over(ht)
    # arms and gloves in front of him (now he faces us)
    for side, g in ((-1, P['gl']), (1, P['gr'])):
        gx, gy, r = g
        shx, shy = sx+side*(bw-3), sy+3
        a = OL(); ac = S['skin']
        if gy < shy-10:                          # pumped straight up
            ex, ey = shx+side*3, shy-10
        else:                                    # fist pump down by the chest, elbows out
            ex, ey = shx+side*7, shy+9
        a.line(shx, shy, ex, ey, ac, 3.4); a.line(ex, ey, gx, gy+(4 if gy < shy else -3), ac, 3.1)
        a.outline()
        cx_, cy_ = gx+(ex-gx)*.22, gy+(ey-gy)*.22
        a.ell(cx_, cy_, 3, 2.4, '30', clip=True)                                # hand wraps
        out.over(a); glove(out, gx, gy, r, S['glove'])
    if P.get('sparkle'):
        star(out, 4, 2); star(out, 60, 2); star(out, 32, -3, '30')
    return out


def glove(l, x, y, r, c):
    g = OL(); g.ell(x, y, r, r*.95, c)
    g.ell(x-r*.3, y-r*.45, r*.32, r*.22, '30', clip=True)
    if r >= 6.5: g.rect(x-r*.6, y+r*.5, r*1.2+1, 2, '30', clip=True)
    g.outline(); l.over(g)

def legs(l, S, bx, by, mode):
    lg = OL(); c = S['legs']
    def leg(x0, y0, x1, y1, boot_up=False):
        lg.line(x0, y0, x1, y1-6, c, 3.4 if not S['round'] else 3.8)
        sd = -1 if x1 < 32 else 1
        if S['torso'] == 'vest':
            lg.line(x0+sd*2, y0+3, x1+sd*2, y1-12, '26', 0, clip=True)
            lg.set((x0+x1)/2, (y0+y1)/2-2, '26'); lg.set((x0+x1)/2+1, (y0+y1)/2-2, '26')
            lg.rect(x1-4, y1-11, 8, 3, '30'); lg.rect(x1-4, y1-11, 8, 1, '16')    # socks with a red stripe
        lg.rect(x1-4.5, y1-8, 9, 8, k)
        lg.rect(x1-3, y1-7, 1, 4, '06' if S['torso'] == 'vest' else k)            # heel seam
        if boot_up: lg.rect(x1-4, y1-1, 8, 2, '26')
    hy = 80+by
    if mode == 'crouch':
        leg(24+bx, hy, 18+bx, 111); leg(40+bx, hy, 46+bx, 111)
    elif mode == 'lean':
        leg(24+bx, hy, 18+bx, 111); leg(40+bx, hy, 44, 111)
    elif mode == 'fall':
        leg(24, hy, 14, 104, True); leg(40, hy, 50, 104, True)
    elif mode == 'sit':
        lg.line(22, hy+2, 6, 106, c, 3.4); lg.line(42, hy+2, 58, 106, c, 3.4)
        lg.ell(5, 106, 5, 4, k); lg.ell(59, 106, 5, 4, k)
    elif mode == 'kneel':
        leg(24, hy, 20, 111); lg.line(40, hy, 44, 100, c, 3.4); lg.ell(44, 104, 5, 5, c); lg.rect(40, 104, 9, 6, k)
    elif mode == 'toes':
        leg(25+bx, hy, 24, 109); leg(39+bx, hy, 40, 109)
    else:
        leg(25+bx, hy, 22+bx, 111); leg(39+bx, hy, 42+bx, 111)
    lg.outline(); l.over(lg)

def frame(st, pose):
    if pose in WIN: return win_front(st, pose)
    if pose == 'dodgeR':
        f = frame(st, 'dodgeL'); o = L(FW, FH); o.a = [row[::-1] for row in f.a]; return o
    S = SPEC[st]; P = POSE[pose]
    bx, by = P.get('b', (0, 0)); ux, uy = P.get('u', (0, 0))
    out = OL()
    legs(out, S, bx, by, P.get('lg'))
    sx, sy = 32+bx+ux, 52+by+uy        # shoulder line centre
    hx, hy = sx+ux*.3, 40+by+uy*1.2    # head centre
    bw = S['bw']
    # far arms first when a glove is extended (the arm reaches away from us, behind the shoulder line)
    def arm(side, g, front):
        gx, gy, r = g
        shx, shy = sx+side*(bw-3), sy+2
        a = OL()
        ac = S['skin'] if S['torso'] == 'vest' else S['suit']
        if gy < shy-12 and abs(gx-shx) < 16:   # extended forward: foreshortened arm
            a.line(shx, shy, gx, gy+3, ac, 3.2)
        elif gy < shy+4:                         # guard: elbow down, forearm up
            ex, ey = min(max(shx+side*9, 0), W), shy+16
            a.line(shx, shy, ex, ey, ac, 3.6); a.line(ex, ey, gx, gy+4, ac, 3.2)
        else:
            a.line(shx, shy, gx, gy-2, ac, 3.4)
        if S['torso'] == 'vest':
            a.line(shx-side, shy+2, shx+side*(1), shy+10, '26', .8, clip=True)
        a.outline()
        if S['torso'] == 'vest':
            cx_, cy_ = gx+(shx-gx)*.16, gy+(shy-gy)*.16+r*.45
            a.ell(cx_, cy_, 3, 2.2, '30', clip=True); a.set(cx_, cy_, '26')
        if S['torso'] != 'vest':
            cx_, cy_ = gx+(shx-gx)*.18, gy+(shy-gy)*.18+r*.4
            a.ell(cx_, cy_, 3.2, 2.4, S['fur'], clip=True)
        out.over(a); glove(out, gx, gy, r, S['glove'])
    gl = P.get('gl', (12, 50, 7.5)); gr = P.get('gr', (52, 50, 7.5))
    ext = P.get('ext')
    # Santa faces away from us, so his gloves are in front of HIM: draw both arms first and let the
    # back, head and hat cover them. Only the elbows and the outer edge of each glove peek out.
    if ext == 'L': arm(-1, gl, False); arm(1, gr, True)
    elif ext == 'R': arm(1, gr, False); arm(-1, gl, True)
    else: arm(-1, gl, True); arm(1, gr, True)
    # torso (back)
    to = OL(); tb = 84+by
    if S['round']:
        to.ell(sx, sy+14, bw, 18, S['suit']); to.ell(32+bx, tb-8, bw+2, 12, S['suit'])
    else:
        to.poly([(sx-bw, sy), (sx+bw, sy), (32+bx+bw-4, tb-4), (32+bx-bw+4, tb-4)], S['suit'])
        to.ell(sx-bw+4, sy+3, 6, 5, S['suit']); to.ell(sx+bw-4, sy+3, 6, 5, S['suit'])
    if S['torso'] == 'coat':
        to.poly([(32+bx-bw+1, tb-10), (32+bx+bw-1, tb-10), (32+bx+bw+2, tb), (32+bx-bw-2, tb)], S['suit'])
        to.rect(32+bx-bw-3, tb-3, (bw+3)*2, 4, S['fur'], clip=False)
        to.rect(32+bx-bw, tb-15, bw*2, 3, k, clip=True)
    else:
        to.rect(32+bx-bw+3, tb-10, (bw-3)*2, 10, S['suit'])
        to.rect(32+bx-bw+3, tb-12, (bw-3)*2, 3, S['fur'])
        to.line(sx+bw-6, sy+6, 32+bx+bw-8, tb-14, '06', .7, clip=True)          # shadow side of the vest
        to.line(32+bx+2, tb-9, 32+bx+2, tb-1, '06', 0, clip=True)                # trunks fold
        for s in (-1, 1): to.rect(32+bx+s*(bw-4)-1, tb-9, 2, 9, '30', clip=True)  # trunks side stripes
        for x in range(int(32+bx-bw+4), int(32+bx+bw-3), 2): to.set(x, tb-9, '30', clip=True)  # fluffy trim
        to.line(sx-bw+5, sy+1, 32+bx+3, tb-13, k, .6, clip=True); to.line(sx+bw-5, sy+1, 32+bx-3, tb-13, k, .6, clip=True)
        for s in (-1, 1): to.ell(sx+s*(bw-3), sy+2, 4, 4, S['fur'], clip=True)
        mx_, my_ = (sx+32+bx)/2, (sy+1+tb-13)/2
        to.rect(mx_-2, my_-1, 4, 3, '30', clip=True); to.set(mx_-1, my_, '0F'); to.set(mx_, my_, '0F')   # brace crossing ring
        for s in (-1, 1): to.rect(32+bx+s*3-1, tb-15, 2, 2, '30', clip=True)                  # brace clips
        to.rect(sx-8, sy-1, 16, 3, S['fur'])                                                   # fur collar
    to.outline()
    if S['cane']:
        c = OL(); c.line(32+bx+9, tb-26, 32+bx+7, tb-6, '30', 1.2); c.path([(32+bx+9, tb-26), (32+bx+12, tb-30), (32+bx+15, tb-27)], '30', 1.2); c.outline()
        for yy in range(int(tb-28), int(tb-6), 3): c.set(32+bx+8, yy, '16', clip=True); c.set(32+bx+9, yy, '16', clip=True)
        to.over(c)
    out.over(to)
    # head from behind: hair, beard tufts, ears, hat
    hd = OL()
    for s in (-1, 1): hd.ell(hx+s*9, hy+8, 4, 5, S['fur'])     # beard poking out at the sides
    for s in (-1, 1): hd.ell(hx+s*8, hy+1, 2, 3, S['skin'])    # ears
    hd.ell(hx, hy+3, 9, 9, S['fur'])                          # white hair, back of head
    for s in (-1, 1): hd.poly([(hx+s*7, hy+11), (hx+s*11, hy+11), (hx+s*10, hy+15)], S['fur'])
    hd.outline()
    for s in (-1, 1): hd.set(hx+s*8, hy+1, '26')
    for xx in (-4, 0, 4): hd.set(hx+xx, hy+9, '36') if False else None
    out.over(hd)
    hox, hoy = P.get('hat', (0, 0))
    ht = OL(); tx, ty = hx+hox, hy+hoy
    ht.ell(tx, ty-6, 10, 8, S['suit'])
    for yy in range(int(ty-2)+OY, FH):
        for xx in range(FW): ht.a[yy][xx] = None
    flop = 1 if not P.get('win') else -1
    ht.poly([(tx-8, ty-8), (tx+8, ty-8), (tx+flop*12, ty-20), (tx+flop*4, ty-16)], S['suit'])
    ht.poly([(tx+flop*1, ty-8), (tx+flop*8, ty-8), (tx+flop*12, ty-20), (tx+flop*7, ty-14)], '06', clip=True)
    ht.rect(tx-11, ty-5, 22, 5, S['fur'])
    for x in range(int(tx-10), int(tx+11), 3): ht.set(x, ty, S['fur'])
    ht.outline()
    for x in range(int(tx-9), int(tx+10), 4): ht.set(x, ty-4, '36' if False else S['fur'])
    pc = OL(); pc.ell(tx+flop*13, ty-21, 3.4, 3.4, S['fur'] if not S['bell'] else '28')
    if not S['bell']: pc.ell(tx+flop*15, ty-22, 2, 2, S['fur']); pc.ell(tx+flop*12, ty-24, 2, 2, S['fur'])
    pc.outline()
    if S['bell']: pc.set(tx+flop*13, ty-19, k); pc.set(tx+flop*12, ty-22, '30')
    ht.over(pc)
    out.over(ht)
    # effects
    if P.get('sweat'):
        for (x, y) in ((hx-14, hy-6), (hx+14, hy-2), (hx+10, hy-12)):
            out.set(x, y, '31'); out.set(x, y+1, '31'); out.set(x, y+2, '21')
    if P.get('puff'):
        p = OL(); p.ell(hx+6, hy-28, 5, 3.4, '30'); p.ell(hx+11, hy-30, 3.4, 2.6, '30'); p.outline(); out.over(p)
    if P.get('spark'):
        x, y = P['spark']
        for d in range(-4, 5): out.set(x+d, y, '28'); out.set(x, y+d, '28')
        out.set(x, y, '30')
    if P.get('trail'):
        for (x, y) in ((44, 16), (45, 26), (46, 36), (42, 10)): out.set(x, y, '28'); out.set(x+1, y, '30')
        for d in range(-3, 4): out.set(36+d, 0, '28') if False else None
    if P.get('stars'):
        star(out, int(hx)-12, int(hy)-18); star(out, int(hx)+12, int(hy)-20); star(out, int(hx), int(hy)-24, '30')
    if P.get('flash'):
        for (a, b, c, d) in ((4, 20, 10, 24), (60, 20, 54, 24), (2, 34, 8, 34), (62, 34, 56, 34)): out.line(a, b, c, d, '30')
    return out

if __name__ == '__main__':
    info = {}
    for st in 'ABC':
        fr = [frame(st, p) for p in POSES]
        sheet(fr, 4).save(f'santa_{st}.png'); info[st] = sorted(set(c for f in fr for c in f.colors()))
    print(json.dumps(info))
