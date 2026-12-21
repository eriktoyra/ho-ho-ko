"""Training montage sprites (side view, facing right), NES style.
- Santa jogging in his boxing gear: 48x64, 4-frame run cycle (run1..run4).
- Mrs. Claus riding a red snowmobile: 80x56, 2 frames (sled1, sled2: scarf flaps, track treads move).
No margin; feet / skis on the bottom row."""
from px import L, sheet

SW, SH = 48, 64
MW, MH = 80, 56
FRAMES = ['run1', 'run2', 'run3', 'run4', 'sled1', 'sled2']
k = '0F'

LEGS = [((33, 53), (37, 61), (24, 54), (17, 58)),
        ((31, 54), (31, 62), (27, 54), (24, 61)),
        ((24, 54), (17, 58), (33, 53), (37, 61)),
        ((27, 54), (24, 61), (31, 54), (31, 62))]
ARMS = [((39, 31), (19, 36)), ((33, 34), (25, 34)), ((19, 36), (39, 31)), ((25, 34), (33, 34))]


def limb(l, a, b, c, w=2.0):
    l.line(a[0], a[1], b[0], b[1], c, w)


def santa_run(f):
    l = L(SW, SH)
    dy = -1 if f % 2 else 0
    kA, fA, kB, fB = LEGS[f]
    gF, gB = ARMS[f]
    # back leg and arm (darker)
    bk = L(SW, SH)
    limb(bk, (27, 47+dy), kB, '27'); limb(bk, kB, fB, '27')
    bk.rect(fB[0]-3, fB[1]-2, 6, 3, '00')
    limb(bk, (27, 26+dy), (gB[0], gB[1]+dy), '27', 1.2); bk.ell(gB[0], gB[1]+dy, 4.5, 4, '0A')
    bk.outline(); l.over(bk)
    # body: red top with white trim, red shorts, belt
    b = L(SW, SH)
    b.poly([(21, 22+dy), (33, 21+dy), (38, 32+dy), (37, 40+dy), (20, 40+dy)], '16')
    b.ell(31, 33+dy, 8, 7, '16')                                         # round belly
    b.rect(33, 23+dy, 2, 16, '30', clip=True)
    b.rect(20, 38+dy, 19, 2, k, clip=True)
    b.rect(20, 40+dy, 17, 8, '16'); b.rect(20, 46+dy, 17, 2, '30')
    b.rect(21, 24+dy, 3, 14, '06', clip=True)                            # shade on the back
    # head: face, beard, hat with brim and pom
    b.ell(29, 15+dy, 6.5, 6.5, '36')
    b.ell(31, 21+dy, 6, 5, '30'); b.ell(26, 19+dy, 3, 4, '30')
    b.poly([(21, 11+dy), (35, 9+dy), (31, 3+dy), (21, 3+dy), (13, 8+dy)], '16')
    b.rect(21, 9+dy, 15, 3, '30')
    b.ell(12, 9+dy, 3, 3, '30')
    b.outline(); l.over(b)
    l.ell(36, 15+dy, 2, 1.8, '26'); l.set(32, 13+dy, k); l.rect(30, 11+dy, 4, 1, '30')   # nose, eye, brow
    l.ell(32, 18+dy, 3, 1.5, '30')                                                       # moustache
    # front leg and arm
    fr = L(SW, SH)
    limb(fr, (30, 47+dy), kA, '36'); limb(fr, kA, fA, '36')
    fr.rect(fA[0]-3, fA[1]-2, 6, 3, k); fr.set(fA[0]+2, fA[1]-2, '10')
    limb(fr, (30, 25+dy), (gF[0], gF[1]+dy), '36', 1.2); fr.ell(gF[0], gF[1]+dy, 4.5, 4, '1A'); fr.set(gF[0]-1, gF[1]-2+dy, '2A')
    fr.outline(); l.over(fr)
    return l


def mrs_sled(f):
    l = L(MW, MH)
    # skis and track
    sk = L(MW, MH)
    sk.line(36, 53, 74, 53, '10', .8); sk.path([(74, 53), (78, 51), (79, 48)], '10', .8)
    sk.line(48, 46, 46, 52, '00', .6); sk.line(66, 46, 66, 52, '00', .6)
    sk.rect(6, 46, 38, 7, k)
    for x in range(8 + (f*3) % 6, 42, 6): sk.rect(x, 47, 3, 5, '00')
    sk.outline(); l.over(sk)
    # Mrs. Claus seated: red coat, white fur, green scarf flapping back, white hair bun, glasses
    m = L(MW, MH)
    m.poly([(20, 18), (34, 18), (38, 38), (16, 38)], '16')
    m.rect(32, 20, 2, 16, '30', clip=True)
    m.rect(16, 34, 22, 3, '30', clip=True)
    m.ell(29, 12, 6, 6, '36')
    m.ell(26, 7, 5, 3.5, '30'); m.ell(24, 11, 3, 4, '30'); m.ell(20, 8, 3.5, 3.5, '30')   # white hair and bun
    m.rect(22, 16, 13, 3, '1A')                                                # scarf
    tail = [(22, 16), (12, 14 + f*2), (8, 18 + f), (14, 19), (22, 19)]
    m.poly(tail, '1A')
    m.outline(); l.over(m)
    l.rect(30, 11, 4, 2, k); l.set(31, 11, '31')                               # glasses
    l.set(35, 13, '26'); l.ell(30, 15, 1.5, 1, '26')                           # nose, rosy cheek
    l.line(17, 17, 12 if f else 13, 15 + f*2, '0A', 0)                         # scarf stripe
    # snowmobile body over her legs: red with a yellow stripe, windshield, handlebar
    s = L(MW, MH)
    s.poly([(4, 36), (30, 34), (58, 30), (72, 34), (76, 40), (62, 46), (8, 46)], '16')
    s.poly([(52, 31), (60, 20), (64, 22), (59, 32)], '31')
    s.rect(8, 42, 66, 2, '06', clip=True)
    s.outline(); l.over(s)
    l.line(10, 39, 70, 36, '28', .7)
    ar = L(MW, MH); ar.line(34, 23, 50, 29, '16', 1.8); ar.ell(51, 29, 3, 3, '1A'); ar.outline(); l.over(ar)           # arm and green mitten on the handlebar
    l.rect(70, 36, 3, 2, '38')                                                 # headlight
    return l


def frame(name):
    if name.startswith('run'): return santa_run(int(name[3])-1)
    return mrs_sled(int(name[4])-1)


if __name__ == '__main__':
    from PIL import Image
    a = sheet([frame(n) for n in FRAMES[:4]], 4); b = sheet([frame(n) for n in FRAMES[4:]], 4)
    im = Image.new('RGBA', (max(a.width, b.width), a.height+b.height+8), (255, 255, 255, 255))
    im.paste(a, (0, 0), a); im.paste(b, (0, a.height+8), b)
    im.save('/tmp/claude-0/s/306909881370/training_check.png')
