"""Title screen art: a red and a blue boxing glove, angled slightly upwards, meeting with their knuckles slightly
crossed, like two boxers greeting before the bell. Plain gloves (no decorations), NES background-tile style:
black outline, 3-colour shading. 136x128 per glove, no margin.
Frames: red (Santa's, from the left, pointing up-right) and blue (from the right, pointing up-left, a mirror)."""
import math
from px import L

W, H = 136, 128
k = '0F'
FRAMES = ['red', 'blue']
TILT = math.radians(-18)            # knuckles raised
PIV = (18, 104)                     # rotate about the wrist
OX, OY = 0, 32                      # where the flat design sits before tilting

DARK = {'16': '06', '06': '0F', '26': '16', '30': '10', '10': '00', '11': '01', '21': '11', '31': '21', '01': '0F', '00': '0F'}


def tf(x, y):
    """Design coords (glove pointing right) -> frame coords, tilted up about the wrist."""
    x, y = x+OX, y+OY
    dx, dy = x-PIV[0], y-PIV[1]
    c, s = math.cos(TILT), math.sin(TILT)
    return PIV[0]+dx*c-dy*s, PIV[1]+dx*s+dy*c


def rell(l, cx, cy, rx, ry, col, clip=False):
    """Ellipse given in design coords, drawn tilted."""
    X, Y = tf(cx, cy); c, s = math.cos(-TILT), math.sin(-TILT); r = max(rx, ry)+2
    for y in range(int(Y-r), int(Y+r)+1):
        for x in range(int(X-r), int(X+r)+1):
            dx, dy = x+.5-X, y+.5-Y
            u, v = dx*c-dy*s, dx*s+dy*c
            if (u/rx)**2+(v/ry)**2 <= 1: l.set(x, y, col, clip)


def rpoly(l, pts, col, clip=False): l.poly([tf(*p) for p in pts], col, clip)
def rpath(l, pts, col, clip=False): l.path([tf(*p) for p in pts], col, 0, clip)


def shade(l, dx, dy, depth):
    ch = []
    for y in range(l.h):
        for x in range(l.w):
            c = l.a[y][x]
            if c is None: continue
            for i in range(1, depth+1):
                if l.raw(x+dx*i, y+dy*i) is None:
                    ch.append((x, y, DARK.get(c, c))); break
    for x, y, c in ch: l.a[y][x] = c


def glove(base, hi, spec, trim):
    out = L(W, H)
    cu = L(W, H)                                                            # cuff with a white band and the opening
    rpoly(cu, [(4, 50), (44, 42), (48, 100), (6, 94)], base); rell(cu, 6, 72, 5, 22, base)
    shade(cu, -1, 0, 6); shade(cu, 0, 1, 7)
    rell(cu, 5, 72, 3, 18, k, clip=True)
    rpoly(cu, [(26, 46), (36, 44), (38, 98), (28, 96)], trim, clip=True)
    shade(cu, 0, 1, 2); cu.outline(); out.over(cu)
    fi = L(W, H)                                                            # fist with the thumb along the top
    rell(fi, 85, 72, 42, 37, base); rell(fi, 100, 41, 25, 13, base)
    shade(fi, -1, 0, 8); shade(fi, 0, 1, 9)
    rell(fi, 88, 54, 26, 9, hi, clip=True); rell(fi, 76, 46, 7, 3.5, spec, clip=True); rell(fi, 106, 35, 10, 3, hi, clip=True)
    rpath(fi, [(74, 52), (90, 53), (108, 51), (122, 47)], DARK[base], clip=True)
    for y0 in (66, 78, 90): rpath(fi, [(110, y0-6), (115, y0-3), (117, y0+2)], DARK[base], clip=True)
    fi.outline(); out.over(fi)
    return out


def frame(name):
    if name == 'red': return glove('16', '26', '30', '30')
    l = glove('11', '21', '31', '30')
    for row in l.a: row.reverse()
    return l


if __name__ == '__main__':
    from PIL import Image
    r, b = frame('red'), frame('blue')
    im = Image.new('RGBA', (256, 132), (0, 64, 88, 255))
    im.paste(b.image(), (109, 2), b.image()); im.paste(r.image(), (12, 2), r.image())   # as placed in the game
    im.resize((1024, 528), Image.NEAREST).save('/tmp/claude-0/s/306909881370/gloves_check.png')
