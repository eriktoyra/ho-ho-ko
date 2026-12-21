"""Mrs. Claus v3: sturdy, warm, Santa's rock. A close-up portrait (face, neck and shoulders fill the frame),
turned three-quarters towards her speech box. 88x80 frame, no margin (the portrait is cropped by its box,
so the top of her bun may be cut on purpose). Drawn like an NES between-rounds portrait (background tiles),
so it uses three palettes: skin 36/27/26, coat and hair 16/30/10, scarf and gold 1A/28/0A, plus black outline.
Frames: <mood>_<mouth> for neutral/happy/worried/stern and closed/half/open, <mood>_blink, neutral_look, happy_wink."""
import json
from px import L, sheet

W, H = 88, 80
k = '0F'
EXPR = ['neutral', 'happy', 'worried', 'stern']
MOUTHS = ['closed', 'half', 'open']
POSES = [f'{e}_{m}' for e in EXPR for m in MOUTHS] + [f'{e}_blink' for e in EXPR] + ['neutral_look', 'happy_wink']


def frame(pose):
    expr, var = pose.split('_')
    out = L(W, H)
    hx, hy = 42, 33
    # ---- broad shoulders: red coat with a thick white fur trim
    b = L(W, H)
    b.ell(44, 100, 50, 34, '16')
    b.rect(30, 50, 26, 16, '36')                                      # sturdy neck
    b.outline(); out.over(b)
    f = L(W, H)
    f.ell(44, 69, 27, 5, '30')                                         # fur trim round the neckline
    f.poly([(30, 70), (36, 70), (32, 80), (26, 80)], '30')             # fur down the coat front
    f.outline()
    for x in range(19, 70, 4): f.set(x, 70 + (x % 3) - 1, '10', clip=True)
    for y in (74, 79): f.ell(40, y, 1.6, 1.6, '28')                    # gold buttons
    f.ell(13, 76, 1, 1, '06' if False else '16')
    out.over(f)
    # ---- knitted scarf: green with yellow stripes, knot and tail on the far side
    s = L(W, H)
    s.ell(43, 61, 19, 7, '1A')
    s.poly([(52, 60), (62, 62), (66, 80), (56, 80)], '1A')              # tail
    s.ell(55, 63, 5, 4, '1A')                                          # knot
    s.outline()
    for x in range(25, 62, 5): s.line(x, 56, x-2, 67, '28', 0, clip=True)
    for y in (66, 71, 76): s.line(55, y, 64, y+1, '28', 0, clip=True)
    for x in range(26, 60, 3): s.set(x, 66, '0A', clip=True)
    out.over(s)
    # ---- head: broad, round face with a strong jaw
    hd = L(W, H)
    hd.ell(hx, hy, 22, 23, '36')
    hd.ell(hx+2, hy+10, 21, 15, '36')                                  # full cheeks and jaw
    hd.ell(hx+21, hy+9, 4, 3.4, '36')                                 # round nose on the far side
    hd.ell(hx-21, hy+3, 4, 6, '36')                                    # near ear
    hd.ell(hx-4, hy-18, 22, 9, '30')                                   # hair swept up
    hd.ell(hx-20, hy-6, 6, 13, '30')                                   # hair over the back
    hd.ell(hx+14, hy-15, 8, 5, '30')                                   # front wave
    hd.ell(hx-12, hy-29, 13, 9, '30')                                  # big bun (cropped by the frame)
    hd.outline()
    for i, x in enumerate(range(hx-22, hx+16, 5)): hd.set(x, hy-12+(i % 2), '10', clip=True)   # hair waves
    hd.line(hx-22, hy-30, hx-6, hy-26, '10', 0, clip=True)
    hd.line(hx-20, hy-24, hx-4, hy-21, '10', 0, clip=True)
    hd.ell(hx-21, hy+3, 1.5, 3, '27', clip=True)                       # inner ear
    hd.line(hx+2, hy+24, hx+14, hy+23, '27', 0, clip=True)             # chin line
    out.over(hd)
    # holly in the bun, gold bell earring
    ho = L(W, H)
    ho.ell(hx-24, hy-24, 2.4, 5, '1A'); ho.ell(hx-19, hy-20, 5, 2.4, '1A')
    ho.outline()
    for (dx, dy) in ((-22, -21), (-20, -23), (-23, -19)): ho.ell(hx+dx, hy+dy, 1.4, 1.4, '16')
    out.over(ho)
    er = L(W, H); er.ell(hx-21, hy+12, 2.4, 2.6, '28'); er.outline(); er.set(hx-21, hy+13, k); out.over(er)
    # ---- face
    fc = L(W, H)
    near, far = (hx, hy+1), (hx+14, hy+1)
    for i, (x, y) in enumerate((near, far)):
        w = 2 if i == 0 else 2
        # eyes
        if var == 'blink' or (var == 'wink' and i == 1):
            fc.rect(x-2, y+1, 5 if i == 0 else 4, 1, k)
        elif expr == 'happy':
            fc.set(x-2, y+1, k); fc.set(x-1, y, k); fc.rect(x, y-1, 1, 1, k); fc.set(x+1, y, k); fc.set(x+2, y+1, k)
        else:
            dx = 1 if var == 'look' else 0
            h = 2 if expr == 'stern' else 4
            fc.rect(x-1+dx, y-h//2, w, h, k)
            if expr != 'stern': fc.set(x-1+dx, y-h//2, '30')               # twinkle in her eye
        # gold-rimmed spectacles
        rx = 6.2 if i == 0 else 4.4
        for ddx in range(-7, 8):
            for ddy in range(-6, 7):
                d = ((ddx-.3)/rx)**2 + (ddy/5.4)**2
                if .62 < d <= 1.12: fc.set(x+ddx, y+ddy, '28')
        # thick white brows
        by = y-8
        for t in (0, 1):
            if expr == 'happy': fc.line(x-4, by+2+t, x, by+t, '10', 0); fc.line(x, by+t, x+4, by+1+t, '10', 0)
            elif expr == 'worried':
                (fc.line(x-4, by+2+t, x+4, by-1+t, '10', 0) if i == 0 else fc.line(x-4, by-1+t, x+4, by+2+t, '10', 0))
            elif expr == 'stern':
                (fc.line(x-4, by-1+t, x+4, by+2+t, k, 0) if i == 0 else fc.line(x-4, by+2+t, x+4, by-1+t, k, 0))
            else: fc.rect(x-4, by+t, 9, 1, '10')
    fc.line(near[0]+6, near[1], far[0]-5, far[1], '28', 0)             # bridge
    fc.line(near[0]-6, near[1], hx-19, hy+3, '28', 0)                  # temple arm to the ear
    fc.ell(hx-5, hy+11, 5, 3.4, '26'); fc.ell(hx+17, hy+11, 2.6, 3, '26')    # big rosy cheeks
    fc.ell(hx+22, hy+9, 2.2, 2, '26')                                  # rosy button nose
    # mouth
    mx, my = hx+9, hy+17
    if var in ('closed', 'blink', 'look', 'wink'):
        if expr == 'happy':
            fc.rect(mx-6, my, 12, 1, k); fc.set(mx-7, my-1, k); fc.set(mx+6, my-1, k); fc.rect(mx-4, my+1, 8, 2, k); fc.rect(mx-3, my+1, 6, 1, '30')
        elif expr == 'worried':
            fc.rect(mx-3, my, 6, 1, k); fc.set(mx-4, my+1, k); fc.set(mx+3, my+1, k)
        elif expr == 'stern':
            fc.rect(mx-5, my, 10, 1, k); fc.set(mx+5, my-1, k)
        else:
            fc.rect(mx-4, my, 9, 1, k); fc.set(mx-5, my-1, k); fc.set(mx+5, my-1, k)
    elif var == 'half':
        if expr == 'worried': fc.ell(mx, my+1, 2, 2.2, k)
        else: fc.rect(mx-4, my-1, 8, 3, k); fc.rect(mx-3, my+1, 6, 1, '16'); fc.rect(mx-3, my-1, 6, 1, '30')
    else:
        if expr == 'happy':
            fc.ell(mx, my+1, 7, 4.4, k); fc.rect(mx-5, my-2, 10, 2, '30'); fc.ell(mx, my+3, 3.5, 1.6, '16')
        elif expr == 'worried':
            fc.ell(mx, my+1.5, 3, 4, k); fc.ell(mx, my+3, 1.6, 1.2, '16')
        elif expr == 'stern':
            fc.rect(mx-6, my-2, 12, 6, k); fc.rect(mx-5, my-2, 10, 2, '30'); fc.rect(mx-5, my+2, 10, 1, '30')
        else:
            fc.ell(mx, my+1, 5, 3.6, k); fc.rect(mx-3, my-2, 6, 1, '30'); fc.ell(mx, my+2.5, 2.5, 1.2, '16')
    out.over(fc)
    if expr == 'worried':
        sw = L(W, H); sw.ell(hx+24, hy-6, 1.8, 2.6, '30'); sw.set(hx+24, hy-9, '30'); sw.outline(); out.over(sw)
    return out


if __name__ == '__main__':
    L.MX, L.MY = 0, 0
    fr = [frame(p) for p in POSES]
    sheet(fr, 4).save('mrs3.png')
    print(len(fr), fr[0].w, fr[0].h, sorted(set(c for f in fr for c in f.colors())))
