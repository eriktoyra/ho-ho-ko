"""Tiny NES-style pixel toolkit: hard-edged shapes, layered parts with 1px black outlines."""
from PIL import Image

# Common NES 2C02 palette values (hex code -> RGB)
NES = {
 '0F':'000000','00':'7C7C7C','10':'BCBCBC','20':'F8F8F8','30':'FCFCFC','2D':'787878',
 '01':'0000FC','11':'0078F8','21':'3CBCFC','31':'A4E4FC','02':'0000BC','12':'0058F8','22':'6888FC','32':'B8B8F8',
 '05':'A80020','15':'E40058','25':'F85898','35':'F8A4C0','06':'A81000','16':'F83800','26':'F87858','36':'F0D0B0',
 '07':'881400','17':'E45C10','27':'FCA044','37':'FCE0A8','08':'503000','18':'AC7C00','28':'F8B800','38':'F8D878',
 '09':'007800','19':'00B800','29':'B8F818','1A':'00A800','2A':'58D854','0A':'006800','1B':'00A844','2B':'58F898',
 '0C':'004058','1C':'008888','2C':'00E8D8','3C':'00FCFC','04':'940084','14':'D800CC','24':'F878F8',
}
def rgb(c): h = NES[c]; return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

class L:
    # Optional margin: drawing coordinates stay the same, the canvas grows by MX on both sides and MY on top.
    MX, MY = 0, 0
    def __init__(s, w=64, h=96):
        s.ox, s.oy = L.MX, L.MY
        s.w, s.h = w+2*s.ox, h+s.oy
        s.a = [[None]*s.w for _ in range(s.h)]
    def set(s, x, y, c, clip=False):
        x, y = int(round(x)) if isinstance(x, float) else x, int(round(y)) if isinstance(y, float) else y
        x += s.ox; y += s.oy
        if 0 <= x < s.w and 0 <= y < s.h and (not clip or s.a[y][x] is not None):
            s.a[y][x] = c
    def get(s, x, y):
        x += s.ox; y += s.oy
        return s.a[y][x] if 0 <= x < s.w and 0 <= y < s.h else None
    def raw(s, x, y):
        return s.a[y][x] if 0 <= x < s.w and 0 <= y < s.h else None
    def ell(s, cx, cy, rx, ry, c, clip=False):
        for y in range(int(cy-ry-2), int(cy+ry+2)):
            for x in range(int(cx-rx-2), int(cx+rx+2)):
                dx = (x+.5-cx)/rx; dy = (y+.5-cy)/ry
                if dx*dx+dy*dy <= 1: s.set(x, y, c, clip)
    def rect(s, x, y, w, h, c, clip=False):
        for yy in range(int(y), int(y+h)):
            for xx in range(int(x), int(x+w)): s.set(xx, yy, c, clip)
    def poly(s, pts, c, clip=False):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        for y in range(int(min(ys))-1, int(max(ys))+2):
            for x in range(int(min(xs))-1, int(max(xs))+2):
                px, py = x+.5, y+.5; ins = False; j = len(pts)-1
                for i in range(len(pts)):
                    xi, yi = pts[i]; xj, yj = pts[j]
                    if (yi > py) != (yj > py) and px < (xj-xi)*(py-yi)/(yj-yi)+xi: ins = not ins
                    j = i
                if ins: s.set(x, y, c, clip)
    def line(s, x0, y0, x1, y1, c, r=0, clip=False):
        n = int(max(abs(x1-x0), abs(y1-y0))*2)+1
        for i in range(n+1):
            t = i/n; x = x0+(x1-x0)*t; y = y0+(y1-y0)*t
            if r <= 0: s.set(int(x), int(y), c, clip)
            else: s.ell(x, y, r, r, c, clip)
    def path(s, pts, c, r=0, clip=False):
        for a, b in zip(pts, pts[1:]): s.line(a[0], a[1], b[0], b[1], c, r, clip)
    def erase_ell(s, cx, cy, rx, ry):
        for y in range(int(cy-ry-2), int(cy+ry+2)):
            for x in range(int(cx-rx-2), int(cx+rx+2)):
                dx = (x+.5-cx)/rx; dy = (y+.5-cy)/ry
                X, Y = x+s.ox, y+s.oy
                if dx*dx+dy*dy <= 1 and 0 <= X < s.w and 0 <= Y < s.h: s.a[Y][X] = None
    def outline(s, c='0F'):
        add = []
        for y in range(s.h):
            for x in range(s.w):
                if s.a[y][x] is None and any(s.raw(x+dx, y+dy) not in (None, c) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
                    add.append((x, y))
        for x, y in add: s.a[y][x] = c
        return s
    def over(s, o):
        for y in range(s.h):
            for x in range(s.w):
                if o.a[y][x] is not None: s.a[y][x] = o.a[y][x]
        return s
    def colors(s):
        return sorted({c for row in s.a for c in row if c is not None})
    def image(s, scale=1, sil=None):
        im = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0))
        for y in range(s.h):
            for x in range(s.w):
                c = s.a[y][x]
                if c is not None: im.putpixel((x, y), (sil or rgb(c)) + (255,))
        return im.resize((s.w*scale, s.h*scale), Image.NEAREST) if scale > 1 else im

def part(fn, w=64, h=96, outline=True):
    l = L(w, h); fn(l)
    if outline: l.outline()
    return l

def star(l, x, y, c='28'):
    for dx, dy in ((0,-2),(0,-1),(0,0),(0,1),(0,2),(-2,0),(-1,0),(1,0),(2,0),(-1,-1),(1,-1),(-1,1),(1,1)):
        l.set(x+dx, y+dy, c)
    for dx, dy in ((0,-3),(0,3),(-3,0),(3,0)): l.set(x+dx, y+dy, '0F')

def twinkle(l, x, y):
    for d in range(-3, 4):
        l.set(x+d, y, '30'); l.set(x, y+d, '30')
    l.set(x-1, y-1, '30'); l.set(x+1, y+1, '30'); l.set(x+1, y-1, '30'); l.set(x-1, y+1, '30')

def sheet(frames, scale=4, sil=None):
    w, h = frames[0].w, frames[0].h
    im = Image.new('RGBA', (w*len(frames)*scale, h*scale), (0, 0, 0, 0))
    for i, f in enumerate(frames): im.paste(f.image(scale, sil), (i*w*scale, 0))
    return im
