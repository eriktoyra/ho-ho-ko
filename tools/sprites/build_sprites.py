"""Build the game's sprite sheets (chosen designs) at native NES size into assets/sprites/.

Run from this folder:  python3 build_sprites.py          (1x sheets for the game)
                       python3 build_sprites.py --scale 4 (bigger previews, written to previews/)
Requires Pillow (pip install pillow).
"""
import json, os, sys
from PIL import Image
from px import sheet, L
# Opponents get an 8 px safety margin on the left, right and top so no pose is cut off
# (feet stay on the bottom row). Santa has his own built-in margin, so his modules use 0.
L.MX, L.MY = 8, 8
import gus, sam, billy, crack, bjorn, krampus, santa, elf, arena, mrsclaus3, portraits, story, titlegloves, training
import gus_kd, sam_kd, billy_kd, crack_kd, bjorn_kd, krampus_kd

scale = int(sys.argv[sys.argv.index('--scale')+1]) if '--scale' in sys.argv else 1
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', '..', 'assets', 'sprites') if scale == 1 else os.path.join(here, 'previews')
os.makedirs(out, exist_ok=True)

FIGHTERS = [
    # id, module, style, frame names
    ('santa', santa, 'B', santa.POSES),
    ('gus', gus, 'A', gus.POSES + ['walk1', 'walk2', 'walk3']),
    ('sam', sam, 'A', sam.POSES),
    ('billy', billy, 'A', billy.POSES),
    ('crackjaw', crack, 'A', crack.POSES),
    ('bjorn', bjorn, 'A', bjorn.POSES),
]
# Knockdown frames, appended to each opponent's sheet under generic names:
# kd1 = hit reaction, kd2 = falling, down1/down2 = loop while the referee counts, up1/up2 = getting up.
# Chosen pattern per opponent (B = Crumple, A = Timber).
KD_NAMES = ['kd1', 'kd2', 'down1', 'down2', 'up1', 'up2']
KD = {
    'gus': (gus_kd, ['buckle', 'kneel', 'fdown1', 'fdown2', 'getup1', 'getup2']),        # B
    'sam': (sam_kd, ['buckle', 'topple', 'fdown1', 'fdown2', 'getup1', 'getup2']),       # B
    'billy': (billy_kd, ['wobble', 'splits', 'fdown1', 'fdown2', 'getup1', 'getup2']),   # B
    'crackjaw': (crack_kd, ['knock', 'fall', 'down1', 'down2', 'getup1', 'getup2']),     # A
    'bjorn': (bjorn_kd, ['wobble', 'sit', 'slump1', 'slump2', 'getup1', 'getup2']),      # B
    'krampus': (krampus_kd, ['knock', 'fall', 'down1', 'down2', 'getup1', 'getup2']),    # A
}
def edge(f):  # True if any pixel touches the left, right or top edge (would look cut off)
    return any(f.a[0][x] for x in range(f.w)) or any(f.a[y][0] or f.a[y][f.w-1] for y in range(f.h))
manifest = {}
for fid, mod, st, names in FIGHTERS:
    if fid == 'santa': L.MX, L.MY = 0, 0
    frames = [mod.frame(st, p) for p in names]
    if fid in KD:
        kmod, knames = KD[fid]
        frames += [kmod.frame(p) for p in knames]; names = names + KD_NAMES
    L.MX, L.MY = 8, 8
    w, h = frames[0].w, frames[0].h
    clipped = [n for n, f in zip(names, frames) if edge(f)]
    if clipped: print('WARNING', fid, 'frames touch the edge:', clipped)
    sheet(frames, scale).save(os.path.join(out, f'{fid}.png'))
    manifest[fid] = {'file': f'{fid}.png', 'frameW': w, 'frameH': h, 'frames': names, 'rows': ['normal']}
    print('built', fid, len(names), 'frames')

# Krampus: row 0 = phase 1, row 1 = phase 2 (palette swap)
names = krampus.POSES + KD_NAMES
kn = KD['krampus'][1]
fa = [krampus.frame('A', p) for p in krampus.POSES] + [krampus_kd.frame(p) for p in kn]
a = sheet(fa, scale)
b = sheet([krampus.frame('A', p, rage=True) for p in krampus.POSES] + [krampus_kd.frame(p, rage=True) for p in kn], scale)
im = Image.new('RGBA', (a.width, a.height*2), (0, 0, 0, 0)); im.paste(a, (0, 0)); im.paste(b, (0, a.height))
im.save(os.path.join(out, 'krampus.png'))
manifest['krampus'] = {'file': 'krampus.png', 'frameW': fa[0].w, 'frameH': fa[0].h, 'frames': names, 'rows': ['phase1', 'phase2']}
print('built krampus', len(names), 'frames x 2 rows')

# Referee: Santa's Little Helper (style B, Workshop Whistle), plus the big count numbers 1-10
fr = [elf.frame('B', p) for p in elf.POSES]
sheet(fr, scale).save(os.path.join(out, 'referee.png'))
manifest['referee'] = {'file': 'referee.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': elf.POSES, 'rows': ['normal']}
L.MX, L.MY = 0, 0
nums = [elf.number(i) for i in range(1, 11)]
sheet(nums, scale).save(os.path.join(out, 'count_numbers.png'))
manifest['count_numbers'] = {'file': 'count_numbers.png', 'frameW': nums[0].w, 'frameH': nums[0].h, 'frames': [str(i) for i in range(1, 11)], 'rows': ['normal']}
L.MX, L.MY = 8, 8
print('built referee', len(fr), 'frames + count numbers')

# Mrs. Claus: close-up portrait (no margin, fills her box), 4 moods x 3 mouths + blinks, glance, wink
L.MX, L.MY = 0, 0
fr = [mrsclaus3.frame(p) for p in mrsclaus3.POSES]
sheet(fr, scale).save(os.path.join(out, 'mrsclaus.png'))
manifest['mrsclaus'] = {'file': 'mrsclaus.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': mrsclaus3.POSES, 'rows': ['normal']}
print('built Mrs. Claus', len(fr), 'frames')

# Opponent close-up portraits for the VS screen: 88x80 like Mrs. Claus, 'still' + 'talk' per opponent
L.MX, L.MY = 0, 0
fr = [portraits.frame(w, f) for w in portraits.ORDER for f in portraits.FRAMES]
names = [w+'_'+f for w in portraits.ORDER for f in portraits.FRAMES]
sheet(fr, scale).save(os.path.join(out, 'portraits.png'))
manifest['portraits'] = {'file': 'portraits.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': names, 'rows': ['normal']}
L.MX, L.MY = 8, 8
print('built opponent portraits', len(fr), 'frames')

# Story art: the sleigh (Santa or Krampus driving, two reindeer) and the prologue/ending backdrops
L.MX, L.MY = 0, 0
fr = [story.frame(n) for n in story.FRAMES]
sheet(fr, scale).save(os.path.join(out, 'sleigh.png'))
manifest['sleigh'] = {'file': 'sleigh.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': story.FRAMES, 'rows': ['normal']}
bg = [story.workshop(), story.skyscene()]
sheet(bg, scale).save(os.path.join(out, 'story_bg.png'))
manifest['story_bg'] = {'file': 'story_bg.png', 'frameW': bg[0].w, 'frameH': bg[0].h, 'frames': ['workshop', 'sky'], 'rows': ['normal']}
L.MX, L.MY = 8, 8
print('built sleigh + story backdrops')

# Title screen: a red and a blue boxing glove touching knuckles, decorated for Christmas (128x120 each)
L.MX, L.MY = 0, 0
fr = [titlegloves.frame(n) for n in titlegloves.FRAMES]
sheet(fr, scale).save(os.path.join(out, 'titlegloves.png'))
manifest['titlegloves'] = {'file': 'titlegloves.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': titlegloves.FRAMES, 'rows': ['normal']}
L.MX, L.MY = 8, 8
print('built title gloves')

# Training montage: Santa jogging (48x64, 4 frames) and Mrs. Claus on her snowmobile (80x56, 2 frames)
L.MX, L.MY = 0, 0
fr = [training.frame(n) for n in training.FRAMES[:4]]
sheet(fr, scale).save(os.path.join(out, 'jog.png'))
manifest['jog'] = {'file': 'jog.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': training.FRAMES[:4], 'rows': ['normal']}
fr = [training.frame(n) for n in training.FRAMES[4:]]
sheet(fr, scale).save(os.path.join(out, 'sled.png'))
manifest['sled'] = {'file': 'sled.png', 'frameW': fr[0].w, 'frameH': fr[0].h, 'frames': training.FRAMES[4:], 'rows': ['normal']}
L.MX, L.MY = 8, 8
print('built training montage')

# Arena: North Pole Arena (A), 256x240 NES background, 2 frames side by side (lights cycle, crowd bobs)
L.MX, L.MY = 0, 0
name, fn, pal = arena.SCENES['A']
frames = [fn(f) for f in (0, 1)]
bad = [b for fr in frames for b in arena.check(fr, pal)]
if bad: print('WARNING arena blocks break the NES palette rule:', bad[:5])
im = Image.new('RGB', (arena.SW*2*scale, arena.SH*scale))
for i, fr in enumerate(frames): im.paste(arena.render(fr, pal, scale), (i*arena.SW*scale, 0))
im.save(os.path.join(out, 'arena.png'))
manifest['arena'] = {'file': 'arena.png', 'frameW': arena.SW, 'frameH': arena.SH, 'frames': ['frame1', 'frame2'], 'rows': ['normal'],
                     'backdrop': pal['bg'], 'palettes': [list(p) for p in pal['p']]}
L.MX, L.MY = 8, 8
print('built arena (North Pole Arena), 2 frames')

if scale == 1:
    with open(os.path.join(out, 'manifest.json'), 'w') as f: json.dump(manifest, f, indent=2)
    print('wrote manifest.json')
