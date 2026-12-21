"""Embed assets/sprites/*.png into game/template.html and write game/ho-ho-ko-v2.html (one self-contained file),
plus a copy at docs/index.html, which GitHub Pages serves (main branch, /docs folder).
Run after tools/sprites/build_sprites.py whenever a sprite changes:  python3 game/build_game.py"""
import json, base64, os
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'assets', 'sprites')
m = json.load(open(os.path.join(A, 'manifest.json')))
spr = {k: {'src': 'data:image/png;base64,' + base64.b64encode(open(os.path.join(A, v['file']), 'rb').read()).decode(),
           'fw': v['frameW'], 'fh': v['frameH'], 'frames': v['frames']} for k, v in m.items()}
t = open(os.path.join(here, 'template.html')).read()
out = t.replace('/*__SPRITES__*/', 'const SPR=' + json.dumps(spr, separators=(',', ':')) + ';')
open(os.path.join(here, 'ho-ho-ko-v2.html'), 'w').write(out)
docs = os.path.join(here, '..', 'docs')
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, 'index.html'), 'w').write(out)
open(os.path.join(docs, '.nojekyll'), 'w').close()
print('wrote game/ho-ho-ko-v2.html and docs/index.html')
