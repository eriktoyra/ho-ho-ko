# Ho-Ho-K.O!

An 8-bit Christmas boxing game for the browser. On Christmas Eve, Krampus steals Santa's sleigh. Santa fights his way up the North Pole League (Gingerbread Gus, Snowball Sam, Billy Yule, Captain Crackjaw and Big Bjorn) to win it back from Krampus in the ring.

**Play it:** https://eriktoyra.github.io/ho-ho-ko/

Keyboard: ←/→ dodge, ↓ block, Z body punch, X head punch, Space star uppercut, Enter confirm, P pause. On phones and tablets an NES-style controller appears on screen.

## What's here

- `game/template.html`: the game source. `python3 game/build_game.py` embeds the sprites, favicon and version and writes `game/ho-ho-ko-v2.html`, one self-contained file you can open straight in a browser (a build output, not committed).
- `assets/sprites/`: the sprite sheets at native NES size, plus `manifest.json` with frame sizes and names.
- `tools/sprites/`: the Python scripts that draw every sprite. Rebuild with `python3 tools/sprites/build_sprites.py` (needs Pillow: `pip install pillow`).
- `tools/social/capture.mjs`: renders the link-preview image and favicon (`assets/social/`) from the built game with headless Chrome.
- `tools/ci/smoke.mjs`: loads the built game in headless Chrome and checks the title screen and a fight run without errors.
- `tools/playtest/sim.js`: a headless bot play-tester used to tune difficulty.
- `prototype/v1-prototype.html`: the first prototype, kept for reference.
- `CLAUDE.md`: the full project brief (decisions, roster, art rules, gameplay).

## Releasing

Every version is a git tag (`v1.0.0`) with a section in [CHANGELOG.md](CHANGELOG.md), and the version shows on the title screen and in the credits. Pushes to `main` are only built and tested; the live site changes only on a release:

1. Add a `## X.Y.Z – YYYY-MM-DD` section to `CHANGELOG.md` and push it to `main`.
2. `git tag vX.Y.Z && git push origin vX.Y.Z`

The [release workflow](.github/workflows/release.yml) then builds and tests the game, publishes it to GitHub Pages and creates a GitHub Release with the single-file game attached for offline play. Downloads of every version are on the [Releases page](https://github.com/eriktoyra/ho-ho-ko/releases).
