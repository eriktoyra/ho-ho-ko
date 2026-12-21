"""Embed assets/sprites/*.png into game/template.html and write game/ho-ho-ko-v2.html (one self-contained file).
Run after tools/sprites/build_sprites.py whenever a sprite changes:  python3 game/build_game.py"""
import json, base64, os
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'assets', 'sprites')
m = json.load(open(os.path.join(A, 'manifest.json')))
spr = {k: {'src': 'data:image/png;base64,' + base64.b64encode(open(os.path.join(A, v['file']), 'rb').read()).decode(),
           'fw': v['frameW'], 'fh': v['frameH'], 'frames': v['frames']} for k, v in m.items()}
t = open(os.path.join(here, 'template.html')).read()
open(os.path.join(here, 'ho-ho-ko-v2.html'), 'w').write(t.replace('/*__SPRITES__*/', 'const SPR=' + json.dumps(spr, separators=(',', ':')) + ';'))
print('wrote game/ho-ho-ko-v2.html')
