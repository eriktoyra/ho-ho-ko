# Ho-Ho-K.O!

An 8-bit Christmas boxing game for the desktop browser. Santa takes on the North Pole League (Gingerbread Gus, Snowball Sam, Billy Yule, Captain Crackjaw, Big Bjorn) and the final boss, Krampus.

## What's here

- `CLAUDE.md` – the full project brief: decisions, roster, NES art rules, sprite layouts and gameplay. Claude Code reads it automatically.
- `assets/sprites/` – the chosen fighters' sprite sheets at native NES size, plus `manifest.json` with frame sizes and names.
- `tools/sprites/` – the Python scripts that draw every sprite. Rebuild with `python3 build_sprites.py` (needs Pillow: `pip install pillow`).
- `prototype/v1-prototype.html` – the first playable version. Open it in a browser to try it.

## Working on it with Claude Code

1. Unzip this folder somewhere on your computer.
2. In a terminal: `cd ho-ho-ko` and then `claude`.
3. Ask, for example: "Read CLAUDE.md and start the rebuild: set up the project structure and get the fight screen running with the new sprites."

To play the rebuild while it's in progress: `python3 -m http.server` in this folder, then open http://localhost:8000.
