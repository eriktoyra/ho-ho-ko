"""Build the game: embed assets/sprites/*.png, the favicon (assets/social/favicon.png) and the version into
game/template.html and write game/ho-ho-ko-v2.html, one self-contained file (a build output, not committed).
Run after tools/sprites/build_sprites.py whenever a sprite changes:  python3 game/build_game.py

The version comes from git: on a release tag vX.Y.Z it is X.Y.Z; between releases `git describe` gives e.g.
1.0.0-3-gabc1234 (3 commits after 1.0.0), with -dirty for uncommitted changes. Set VERSION=... to override.
Publishing happens in .github/workflows/release.yml when a v* tag is pushed (see CHANGELOG.md)."""
import json, base64, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, '..')


def version():
    if os.environ.get('VERSION'):
        return os.environ['VERSION'].lstrip('v')
    try:
        d = subprocess.run(['git', 'describe', '--tags', '--match', 'v[0-9]*', '--dirty'], cwd=root,
                           capture_output=True, text=True, check=True).stdout.strip()
        return d.lstrip('v')
    except (OSError, subprocess.CalledProcessError):
        return 'dev'


def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()


A = os.path.join(root, 'assets', 'sprites')
m = json.load(open(os.path.join(A, 'manifest.json')))
spr = {k: {'src': 'data:image/png;base64,' + b64(os.path.join(A, v['file'])),
           'fw': v['frameW'], 'fh': v['frameH'], 'frames': v['frames']} for k, v in m.items()}
ver = version()
out = open(os.path.join(here, 'template.html')).read()
for key, val in (('/*__SPRITES__*/', 'const SPR=' + json.dumps(spr, separators=(',', ':')) + ';'),
                 ('__FAVICON__', 'data:image/png;base64,' + b64(os.path.join(root, 'assets', 'social', 'favicon.png'))),
                 ('__VERSION__', ver)):
    assert out.count(key) == 1, f'template.html must contain {key} exactly once'
    out = out.replace(key, val)
open(os.path.join(here, 'ho-ho-ko-v2.html'), 'w').write(out)
print(f'wrote game/ho-ho-ko-v2.html (version {ver})')
