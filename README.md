# Ho-Ho-K.O!

An 8-bit Christmas boxing game for the browser. On Christmas Eve, Krampus steals Santa's sleigh. Santa fights his way up the North Pole League (Gingerbread Gus, Snowball Sam, Billy Yule, Captain Crackjaw and Big Bjorn) to win it back from Krampus in the ring.

**Play it:** https://eriktoyra.github.io/ho-ho-ko/

Keyboard: ←/→ dodge, ↓ block, Z body punch, X head punch, Space star uppercut, Enter confirm, P pause. On phones and tablets an NES-style controller appears on screen.

## What's here

- `game/template.html`: the game source. `python3 game/build_game.py` embeds the sprites and writes `game/ho-ho-ko-v2.html` (one self-contained file) plus `docs/index.html`, the copy GitHub Pages serves.
- `assets/sprites/`: the sprite sheets at native NES size, plus `manifest.json` with frame sizes and names.
- `tools/sprites/`: the Python scripts that draw every sprite. Rebuild with `python3 tools/sprites/build_sprites.py` (needs Pillow: `pip install pillow`).
- `tools/social/capture.mjs`: renders the link-preview image and favicon (`assets/social/`) from the built game with headless Chrome.
- `tools/playtest/sim.js`: a headless bot play-tester used to tune difficulty.
- `prototype/v1-prototype.html`: the first prototype, kept for reference.
- `CLAUDE.md`: the full project brief (decisions, roster, art rules, gameplay).

## Publishing

Edit `game/template.html`, run `python3 game/build_game.py`, then commit and push `main`. The site updates within a minute or two.
