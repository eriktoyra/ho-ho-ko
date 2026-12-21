"""Story art for the prologue and the ending.
- sleigh sheet (136x60 per frame, facing right): the sleigh with two reindeer, driven by Santa or by Krampus,
  two flying frames each, plus 'parked' (empty, reindeer standing) for the workshop scene.
- two 256x240 night backdrops: 'workshop' (Santa's workshop on Christmas Eve) and 'sky' (big moon over a snowy village).
"""
import math
from px import L, sheet

SW, SH = 136, 60
FRAMES = ['santa1', 'santa2', 'krampus1', 'krampus2', 'parked']


def reindeer(out, cx, cy, f, lead=False):
    """Side view, facing right. f: 0 = legs stretched (flying), 1 = legs tucked, 2 = standing."""
    r = L(SW, SH)
    # legs first (behind the body)
    legs = {0: [(-9, -15, 7), (-6, -12, 8), (8, 15, 6), (11, 17, 4)],     # (hip x offset, foot x offset, foot y)
            1: [(-9, -6, 6), (-6, -3, 6), (8, 5, 6), (11, 8, 6)],
            2: [(-9, -10, 9), (-6, -6, 9), (8, 8, 9), (11, 12, 9)]}[f]
    for i, (hx, fx, fy) in enumerate(legs):
        c = '07' if i % 2 == 0 else '17'
        r.line(cx+hx, cy+2, cx+fx, cy+fy+2, c, .9)
        r.rect(cx+fx-1, cy+fy+2, 3, 2, '0F')                                    # hooves
    r.ell(cx, cy, 13, 6, '17')                                                  # body
    r.ell(cx-1, cy+3, 10, 2.6, '27', clip=True)                                 # belly
    r.ell(cx-12, cy-3, 2.5, 2, '30')                                            # tail
    r.poly([(cx+7, cy-3), (cx+12, cy-12), (cx+16, cy-11), (cx+13, cy+1)], '17')  # neck
    r.ell(cx+17, cy-12, 5, 3.6, '17')                                           # head
    r.ell(cx+21, cy-11, 2.6, 2.2, '27')                                         # muzzle
    r.ell(cx+12, cy-6, 3.2, 3.5, '16')                                          # harness collar
    r.set(cx+12, cy-5, '28'); r.set(cx+13, cy-7, '28')
    r.outline()
    out.over(r)
    a = L(SW, SH)                                                               # antlers (thin, drawn over the outline)
    for s in (0, 3):
        bx, by = cx+14-s, cy-15
        a.path([(bx, by), (bx-3, by-6), (bx-6, by-9)], '18')
        a.line(bx-2, by-4, bx+1, by-8, '18'); a.line(bx-5, by-8, bx-4, by-11, '18')
    out.over(a)
    out.set(cx+17, cy-13, '0F')                                                 # eye
    out.ell(cx+13, cy-13, 1.4, 1, '07')                                         # ear
    if lead:
        out.ell(cx+23.5, cy-11, 1.8, 1.6, '16'); out.set(cx+23, cy-12, '30')    # the red nose
    else:
        out.set(cx+23, cy-11, '0F'); out.set(cx+23, cy-10, '0F')


def rider_santa(l, x, y):
    p = L(SW, SH)
    p.rect(x-6, y, 13, 12, '16')                                                # coat
    p.rect(x-6, y+5, 13, 2, '0F')                                               # belt
    p.rect(x-1, y+5, 3, 2, '28')
    p.ell(x+1, y-5, 5.5, 5, '36')                                               # face
    p.poly([(x-4, y-6), (x+8, y-5), (x+6, y+5), (x+1, y+8), (x-3, y+3)], '30')  # beard
    p.poly([(x-6, y-8), (x+6, y-9), (x+2, y-16), (x-6, y-13)], '16')            # hat
    p.rect(x-6, y-9, 13, 2, '30'); p.ell(x-7, y-13, 2, 2, '30')                 # fur trim, pom
    p.line(x+3, y+3, x+11, y+3, '16', .9)                                       # arm to the reins
    p.ell(x+12, y+3, 1.8, 1.8, '30')                                            # white glove
    p.outline()
    l.over(p)
    l.set(x+3, y-6, '0F'); l.set(x+4, y-3, '26')                                # eye, rosy cheek
    l.rect(x, y-7, 3, 1, '30')                                                  # bushy brow


def rider_krampus(l, x, y):
    p = L(SW, SH)
    p.ell(x, y+5, 7, 7, '07')                                                   # shaggy body
    for i in range(6): p.set(x-6+i*2, y-1+(i % 2), '17')
    p.ell(x+1, y-5, 5, 5, '07')                                                 # head
    p.ell(x+4, y-3, 3, 2.2, '17')                                               # snout
    p.line(x+3, y+3, x+11, y+3, '07', .9); p.ell(x+12, y+3, 1.8, 1.8, '17')     # arm, claw
    for k in range(10):                                                         # horns sweeping back
        t = k/9
        p.ell(x-1-t*9, y-9-math.sin(t*2.4)*6, 1.8-t*1.1, 1.8-t*1.1, '27')
    p.outline()
    l.over(p)
    l.set(x+3, y-6, '16'); l.set(x+4, y-6, '28')                                # glowing eye
    l.rect(x+5, y-1, 1, 3, '15'); l.set(x+6, y+2, '15')                         # long tongue
    l.set(x+6, y-2, '30'); l.set(x+3, y-2, '30')                                # fangs


def sleigh(rider, f):
    l = L(SW, SH)
    bob = 0 if f != 1 else -1
    # reins behind everything
    rein = L(SW, SH)
    # sack of presents
    sk = L(SW, SH)
    sk.ell(16, 22+bob, 10, 9, '18'); sk.ell(13, 25+bob, 6, 5, '08', clip=True)
    sk.rect(10, 9+bob, 7, 7, '1A'); sk.rect(13, 9+bob, 1, 7, '28'); sk.rect(10, 12+bob, 7, 1, '28')
    sk.rect(18, 7+bob, 6, 8, '11'); sk.rect(20, 7+bob, 2, 8, '30')
    sk.outline(); l.over(sk)
    if rider == 'santa': rider_santa(l, 36, 18+bob)
    elif rider == 'krampus': rider_krampus(l, 36, 18+bob)
    # sleigh body
    b = L(SW, SH)
    body = [(4, 20), (12, 19), (16, 31), (58, 31), (64, 24), (70, 22), (72, 30), (66, 41), (52, 45), (14, 45), (6, 38)]
    b.poly([(x, y+bob) for x, y in body], '16')
    b.poly([(x, y+bob) for x, y in [(6, 38), (66, 38), (66, 41), (52, 45), (14, 45)]], '06', clip=True)
    b.path([(x, y+bob) for x, y in [(5, 21), (12, 20), (16, 32), (58, 32), (64, 25), (70, 23)]], '28')  # gold trim
    for sx in (24, 44):                                                         # scroll decoration
        b.ell(sx, 38+bob, 3, 2.5, '28'); b.ell(sx, 38+bob, 1.5, 1.2, '16')
    for sx in (18, 54): b.line(sx, 45+bob, sx-2, 51+bob, '28', .6)              # struts
    b.path([(6, 51+bob), (60, 51+bob), (68, 49+bob), (73, 45+bob), (73, 41+bob), (70, 40+bob)], '28', .7)  # runner
    b.outline(); l.over(b)
    # reins from the driver's hand to the lead reindeer
    if rider:
        for x in range(49, 122, 2): l.set(x, 21+bob+int((x-49)*.02), '08')
    leg = 2 if rider is None else f
    ry = 30 if rider is None else 27
    reindeer(l, 84, ry+(0 if rider is None else (1 if f else -1)), leg)
    reindeer(l, 112, ry+(0 if rider is None else (-1 if f else 1)), leg, lead=True)
    return l


def frame(name):
    if name == 'parked': return sleigh(None, 0)
    rider, n = name[:-1], int(name[-1])-1
    return sleigh(rider, n)


# ------------------------------------------------------------------ backdrops (256x240)
BW, BH = 256, 240


def sky_base(seed=3, twinkles=True):
    import random
    rnd = random.Random(seed)
    l = L(BW, BH)
    l.rect(0, 0, BW, BH, '0C')
    l.rect(0, 0, BW, 60, '02')                                                  # deeper blue higher up, dithered edge
    for x in range(0, BW, 2):
        for y in range(60, 72, 3): l.set(x+(y//3) % 2, y, '02')
    for _ in range(70):
        x, y = rnd.randrange(BW), rnd.randrange(150)
        l.set(x, y, rnd.choice(['30', '30', '38', '21']))
    for x, y in ((30, 24), (70, 52), (160, 18), (232, 70), (110, 92)) if twinkles else ():  # a few bright twinkles
        for d in (-1, 1): l.set(x+d, y, '31'); l.set(x, y+d, '31')
        l.set(x, y, '30')
    return l


def moon(l, cx, cy, r):
    l.ell(cx, cy, r+3, r+3, '1C')                                               # glow ring
    l.ell(cx, cy, r, r, '38')
    for dx, dy, cr in ((-r*.3, -r*.2, r*.22), (r*.35, r*.25, r*.16), (-r*.1, r*.45, r*.12), (r*.2, -r*.45, r*.1)):
        l.ell(cx+dx, cy+dy, cr, cr, '28')


def hills(l, base, amp, period, c, phase=0):
    for x in range(BW):
        top = int(base - amp*math.sin((x+phase)*math.pi/period)**2)
        l.rect(x, top, 1, BH-top, c)


def house(l, x, y, w, h, roof='30', wall='07', lit=True):
    l.rect(x, y, w, h, wall)
    for yy in range(y+3, y+h, 4): l.rect(x, yy, w, 1, '17' if wall == '07' else '0F')
    l.poly([(x-3, y+1), (x+w//2, y-w//2+1), (x+w+3, y+1)], roof)
    l.rect(x+w-8, y-w//2+2, 4, 8, '16')                                         # chimney
    l.rect(x+w-9, y-w//2+1, 6, 2, '30')
    if lit:
        for wx in range(x+3, x+w-5, 9):
            l.rect(wx, y+4, 5, 5, '28'); l.rect(wx+2, y+4, 1, 5, '0F'); l.rect(wx, y+6, 5, 1, '0F')


def tree(l, cx, top, h):
    for i in range(3):
        t = top+i*h//4
        w = 5+i*4
        l.poly([(cx, t), (cx+w, t+h//3+2), (cx-w, t+h//3+2)], '0A' if i % 2 else '1A')
    l.rect(cx-1, top+h-2, 3, 4, '07')


def text(l, s, x, y, c):
    import arena
    arena.text(l, s, x, y, c)


def workshop():
    l = sky_base(5, twinkles=False)   # the workshop's twinkling stars and chimney smoke are animated in the game
    moon(l, 214, 34, 14)
    hills(l, 132, 14, 90, '21', 20)
    hills(l, 150, 8, 60, '31', 0)
    l.rect(0, 156, BW, BH-156, '30')
    # the workshop: big barn-like building with a snowy roof and warm windows
    x, y, w, h = 58, 92, 140, 66
    l.rect(x, y, w, h, '07')
    for yy in range(y+4, y+h, 6): l.rect(x, yy, w, 1, '17')
    l.poly([(x-10, y+2), (x+w//2, y-34), (x+w+10, y+2)], '16')                  # red roof
    l.poly([(x-10, y+2), (x+w//2, y-34), (x+w+10, y+2), (x+w+10, y-2), (x+w//2, y-38), (x-10, y-2)], '30')  # snow on top
    for i in range(0, w+20, 7): l.ell(x-10+i, y+3, 3, 2, '30')                  # icicle edge
    l.rect(x+w-30, y-40, 10, 18, '06'); l.rect(x+w-32, y-42, 14, 3, '30')       # chimney
    # (chimney smoke is animated in the game: puffs rise from the chimney top at x 166-180, y 50)
    for wx in (x+12, x+36, x+w-56, x+w-32):
        l.rect(wx, y+16, 18, 16, '28'); l.rect(wx+8, y+16, 2, 16, '0F'); l.rect(wx, y+23, 18, 2, '0F')
        l.rect(wx-2, y+14, 22, 2, '30')
    l.rect(x+w//2-12, y+26, 24, h-26, '16'); l.rect(x+w//2-1, y+26, 2, h-26, '06')  # big door
    l.ell(x+w//2-4, y+46, 1.5, 1.5, '28'); l.ell(x+w//2+4, y+46, 1.5, 1.5, '28')
    l.ell(x+w//2, y+14, 8, 8, '1A'); l.ell(x+w//2, y+14, 4, 4, '07'); l.set(x+w//2, y+6, '16')  # wreath
    sign = 'NORTH POLE WORKSHOP'
    sw = len(sign)*6-1
    l.rect(x+w//2-sw//2-3, y-16, sw+6, 11, '0F'); l.rect(x+w//2-sw//2-2, y-15, sw+4, 9, '06')
    text(l, sign, x+w//2-sw//2, y-13, '30')
    # light strings along the roof edge
    for i, xx in enumerate(range(x-6, x+w+8, 6)): l.rect(xx, y+5, 2, 2, ['16', '28', '1A', '11'][i % 4])
    tree(l, 30, 112, 48); tree(l, 228, 118, 42); tree(l, 14, 130, 32)
    for x0 in (0,): pass
    return l


def skyscene():
    l = sky_base(9)
    moon(l, 128, 66, 34)
    hills(l, 168, 12, 70, '21', 30)
    l.rect(0, 186, BW, BH-186, '30')
    hx = 4
    for i, (w, h, wall) in enumerate(((30, 20, '07'), (24, 16, '06'), (34, 22, '07'), (26, 18, '06'), (30, 20, '07'), (28, 16, '06'), (32, 22, '07'))):
        house(l, hx+4, 188-h, w, h, wall=wall)
        hx += w+8
    for cx in (44, 120, 196): tree(l, cx, 160, 28)
    l.rect(0, 188, BW, BH-188, '30')
    for x in range(0, BW, 3): l.set(x, 188, '31')
    return l


if __name__ == '__main__':
    from PIL import Image
    fr = [frame(n) for n in FRAMES]
    sheet(fr, 4).save('/tmp/claude-0/s/306909881370/sleigh_check.png')
    im = Image.new('RGBA', (BW*2, BH))
    im.paste(workshop().image(), (0, 0)); im.paste(skyscene().image(), (BW, 0))
    im.resize((BW*4, BH*2), Image.NEAREST).save('/tmp/claude-0/s/306909881370/story_bg_check.png')
    print(fr[0].w, fr[0].h)
