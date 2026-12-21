# Ho-Ho-K.O!

An 8-bit Christmas boxing game for the browser. On Christmas Eve, Krampus steals Santa's sleigh. Santa fights his way up the North Pole League (Gingerbread Gus, Snowball Sam, Billy Yule, Captain Crackjaw and Big Bjorn) to win it back from Krampus in the ring.

**Play it:** https://eriktoyra.github.io/ho-ho-ko/

<table>
  <tr>
    <td><img src="assets/screenshots/title.png" width="400" alt="Title screen: a red and a blue boxing glove touching under the HO-HO-K.O! logo"></td>
    <td><img src="assets/screenshots/fight.png" width="400" alt="Santa, seen from behind, faces Captain Crackjaw, a nutcracker soldier, whose eye twinkles before a punch"></td>
  </tr>
  <tr>
    <td align="center">Gloves up</td>
    <td align="center">Watch for the twinkle: Captain Crackjaw winds up</td>
  </tr>
  <tr>
    <td><img src="assets/screenshots/knockdown.png" width="400" alt="Big Bjorn, a polar bear, sits dazed on the canvas while the elf referee counts 3"></td>
    <td><img src="assets/screenshots/krampus.png" width="400" alt="Krampus, glowing red in his rage phase, winds up a punch"></td>
  </tr>
  <tr>
    <td align="center">The elf referee counts out Big Bjorn</td>
    <td align="center">Krampus sees red below half health</td>
  </tr>
  <tr>
    <td><img src="assets/screenshots/vs.png" width="400" alt="VS screen with Krampus's portrait: SANTA... THIS YEAR YOU ARE ON THE NAUGHTY LIST!"></td>
    <td><img src="assets/screenshots/corner.png" width="400" alt="Mrs. Claus in Santa's corner with a tip for beating Snowball Sam"></td>
  </tr>
  <tr>
    <td align="center">Every opponent talks trash</td>
    <td align="center">Mrs. Claus has a game plan for each fight</td>
  </tr>
</table>

Keyboard: ←/→ dodge, ↓ block, Z body punch, X head punch, Space star uppercut, Enter confirm, P pause. On phones and tablets an NES-style controller appears on screen.

## What's here

- `game/template.html`: the game source. `python3 game/build_game.py` embeds the sprites, favicon and version and writes `game/ho-ho-ko-v2.html`, one self-contained file you can open straight in a browser (a build output, not committed).
- `assets/sprites/`: the sprite sheets at native NES size, plus `manifest.json` with frame sizes and names.
- `tools/sprites/`: the Python scripts that draw every sprite. Rebuild with `python3 tools/sprites/build_sprites.py` (needs Pillow: `pip install pillow`).
- `tools/social/capture.mjs`: renders the link-preview image and favicon (`assets/social/`) from the built game with headless Chrome.
- `tools/social/screenshots.mjs`: renders the README screenshots (`assets/screenshots/`) the same way, driving the game to each scene.
- `tools/ci/smoke.mjs`: loads the built game in headless Chrome and checks the title screen and a fight run without errors.
- `tools/playtest/sim.js`: a headless bot play-tester used to tune difficulty.
- `prototype/v1-prototype.html`: the first prototype, kept for reference.
- `CLAUDE.md`: the full project brief (decisions, roster, art rules, gameplay).

## Releasing

Every version is a git tag (`v1.0.0`) with a section in [CHANGELOG.md](CHANGELOG.md), and the version shows on the title screen and in the credits. Pushes to `main` are only built and tested; the live site changes only on a release:

1. Add a `## X.Y.Z – YYYY-MM-DD` section to `CHANGELOG.md` and push it to `main`.
2. `git tag vX.Y.Z && git push origin vX.Y.Z`

The [release workflow](.github/workflows/release.yml) then builds and tests the game, publishes it to GitHub Pages and creates a GitHub Release with the single-file game attached for offline play. Downloads of every version are on the [Releases page](https://github.com/eriktoyra/ho-ho-ko/releases).

## Licence

Ho-Ho-K.O! is an independent game. It is not affiliated with, endorsed by or connected to Nintendo or any other game company.


- **Code** (game engine, build, test and release scripts): [MIT](LICENSE).
- **Art, characters and story** (sprites and the generators that draw them, portraits, backgrounds, the bitmap font, dialogue): [CC BY-NC 4.0](LICENSE-ART.md). Share and remix them with credit, but not commercially.

The Christmas songs are in the public domain.
