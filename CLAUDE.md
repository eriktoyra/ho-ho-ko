# Ho-Ho-K.O! — project brief for Claude

An 8-bit Christmas boxing game in the spirit of classic NES boxing games. The player is Santa (seen from behind) and fights five opponents, then the final boss Krampus. Everything in the game is in English.

## Decisions already made (don't revisit without asking)

- **Name:** Ho-Ho-K.O! (exact spelling).
- **Platform:** browser. Desktop plays with the keyboard; on touch devices an on-screen NES-style controller appears (see Mobile). Gamepad support welcome but not built yet.
- **Tech:** plain HTML, CSS and JavaScript. No game framework (Phaser etc. was considered and rejected as overkill). One `<canvas>` at 256×240 internal resolution, scaled up with nearest-neighbour (`image-rendering: pixelated`, integer scale where possible).
- **Hosting:** GitHub repo `eriktoyra/ho-ho-ko` (public), played at https://eriktoyra.github.io/ho-ho-ko/. GitHub Pages is deployed by `.github/workflows/release.yml` **only when a release tag is pushed** (see Releases); pushes to `main` just build and smoke-test. Link previews and the tab icon: `assets/social/og.png` (1200×630, the title screen at 3× with a tagline) and `assets/social/favicon.png` (a 16×16 red glove at 2×), rendered from the built game by `node tools/social/capture.mjs`; rerun it only if the title screen changes. README screenshots (`assets/screenshots/`, 768×720 = the screen at 3×): `node tools/social/screenshots.mjs [name…]` drives the built game through `#test` to each scene (title, vs, corner, fight, knockdown, krampus); rerun when those scenes change. The build embeds the favicon; the workflow copies `og.png` next to the page, which the Open Graph/Twitter tags in the template point at.
- **Licence:** code under MIT (`LICENSE`); art, characters and story under CC BY-NC 4.0 (`LICENSE-ART.md`: `assets/`, `tools/sprites/`, `tools/font/`, the characters, dialogue and story text). The sprite generators count as art. A licence comment sits at the top of `game/template.html` and so of every build.
- **Original characters only.** No copyrighted characters (an early request for the Grinch was replaced by Krampus). Likewise no names, text, logos or music from existing games; public text (README, page metadata) describes the game as inspired by classic NES boxing games and never names another game. The README carries a non-affiliation note.
- **Front-on fighters.** A three-quarter angled variant was tested and rejected because it made animation harder. All opponents face the player straight on.

## NES art rules

- Sprites drawn 1:1, no smoothing, rotation or scaling at runtime (the NES can't). Movement is in whole pixels.
- Colours only from the NES 2C02 palette (hex values in `tools/sprites/px.py`, `NES` dict).
- Each fighter = black outline (0F) + two 3-colour palettes (body + gear). Effects (dizzy stars, sparkles, smoke) are separate small sprites with their own colours.
- Opponents are big, drawn like background-layer opponents in classic NES boxing games. Santa is a smaller sprite in front.
- Animation in held poses, few frames, no in-betweens. Mirrored frames are allowed (Billy's dodge right = flipped dodge left).
- Every fighter has a distinct silhouette.
- Tells: **white eye twinkle** = normal punch (block or dodge). **Red sparkle** = special attack (dodge only).

## Santa, the player (B, Fight Night)

Seen from behind, smaller than every opponent. Coat off: sleeveless red vest with fur collar, armholes and hem, black braces crossing his back (ring + white clips), red trunks with white side stripes, white hand wraps, socks with a red stripe, black boots, green gloves. Keeps the shaded hat with scalloped fur band and fluffy pompom, white hair and beard tips. Because he faces away from the player, his gloves are in front of him: they are drawn behind his back, head and hat, so only the elbows (at his sides) and the outer part of each glove show over his shoulders. Punches reach past his head, where the glove shows beside it (body) or above it (head, star uppercut). The one exception is the victory: he turns round to face the player and jumps up and down pumping his gloves. Skin-coloured arms against the red vest keep every move readable. Palettes: 16/30/36 + 1A/26/06.

## Roster (in fight order) — the chosen designs

| # | Fighter | Look | Gameplay identity |
|---|---|---|---|
| 1 | Gingerbread Gus (A, Cookie Cutter) | Small star-shaped gingerbread man, icing details, red gloves, green shorts | Easy first opponent, slow tells, shuffles around |
| 2 | Snowball Sam (A, Top Hat) | Sinister three-ball snowman, top hat tilted low, red-glinting coal eyes, crooked smirk, no feet | Slow but tough (lots of health). Moves by **bouncing**; hat floats off at the top of each bounce. Snowball throw (red tell) |
| 3 | Billy Yule (A, Classic Julbock) | Lanky Swedish straw goat, big curled horns, red ribbons, slot-pupil goat eyes | Quick on his feet, hard to hit: weaves away from some punches in neutral stance (not while winding up / dizzy / recovering). Head-butt special (red tell) |
| 4 | Captain Crackjaw (A, Royal Guard) | Classic painted nutcracker soldier, red coat, black shako, chomping jaw | Fast jab-jab-hook combos and sturdy (lots of health, solid block that punches clank off, wood chips fly when hit). Stiff toy-soldier march |
| 5 | Big Bjorn (A, Ice Champion) | Mean heavyweight polar bear, head sunk into shoulders, light-blue gloves, red trunks, gold champion belt | Raw power: slow wind-ups but one clean hit knocks Santa down. **Bear hug** (arms wide, red tell; caught = mash to break free). **Ground pound** (fists overhead, red tell, shockwave) only once he's hurt. Tight boxer guard (elbows tucked, gloves at cheeks), head bobs as he lumbers |
| 6 | Krampus (A, Alpine) — final boss | Dark-brown shaggy fur, curved goat horns, long red tongue, chains, bells, birch switch on his back | Fast combos, **birch whip** (anticipation with red tell → 1 smear frame → follow-through; dodge only), **teleport** (into smoke → cloud → reappears across the ring), taunt. **Phase 2** below half health: palette swap to fiery red, faster. Extra animation detail (4-frame breathing idle with tongue/chain/tail secondary motion) |

Rejected alternatives (B/C directions) and the full design exploration live on the design canvas: https://claude.ai/artifact/QC64Pr4eKhXEVD2aCgkhb1

## Sprite sheets (`assets/sprites/`)

Built by `tools/sprites/build_sprites.py` (Python 3 + Pillow). Frames are laid out left to right in one row; Krampus has two rows (phase 1, phase 2). Every frame has an 8 px empty safety margin on the left, right and top so wide or high poses (star uppercut, dodges, hits, horns, plumes) are never cut off; feet stay on the bottom row, so anchor fighters by the bottom centre of the frame. `manifest.json` lists each sheet's frame size and frame names in order:

- **santa** 80×120 (style B, Fight Night): idle1, idle2, bodyL, bodyR, headL, headR, block, duck, dodgeL, dodgeR (flipped), hurt, tired, down1 (knocked down), down2 (on the mat), getup, starwind, star (uppercut), win1 (squat), win2 (jump, left glove up), win3 (top of the jump, both gloves up, sparkle), win4 (right glove up). The win frames face the player so his face shows; loop win1→win2→win3→win4 about every 0.9 s (lift comes from the frames, shadow included). Feet at the bottom of the frame, with headroom above for punches; place him at the bottom centre of the screen in front of the opponent
- **gus** 80×104: idle1, idle2, wind, punch, hurt, dizzy, walk1, walk2, walk3
- **sam** 96×112: idle1, idle2, wind, punch, hurt, dizzy, swind (snowball + red tell), throw, walk1 (squash), walk2 (spring), walk3 (airborne, hat floats)
- **billy** 96×120: idle1, idle2, wind, punch, hurt, dizzy, bwind (head-butt + red tell), butt, dodgeL, dodgeR, step1, step2, step3
- **crackjaw** 96×128: idle1, idle2 (jaw chomp), wind, jabL, jabR, hook, block, hurt (wood chips), dizzy, march1, march2, march3
- **bjorn** 128×136: idle1, idle2, wind, punch, hugwind, hug, poundwind, pound, hurt, dizzy, walk1, walk2, walk3
- **krampus** 128×144 ×2 rows: idle1–idle4, step1–step3 (prowl), sw1 (birch wind-up), sw2 (smear), sw3 (strike), jabL, jabR, tp1 (into smoke), tp2 (cloud), tp3 (reappear), hurt, dizzy, taunt
- **referee** 64×88 (Santa's Little Helper, style B, Workshop Whistle): idle1, idle2, walk1, walk2, walk3, fight (whistle in mouth, arms out: "Fight!"), countup, countdown, point (to the neutral corner), ko1 (arms crossed overhead), ko2 (arms open), raise (raises the winner's arm). Front view. Count: alternate countdown/countup once a second, showing the next number as the arm comes down; at 10 without the fighter up, alternate ko1/ko2.
- **count_numbers** 32×24: big white pixel numbers 1–10 (no margin) to show during a count, like the NES
- **mrsclaus** 88×80 (no margin; a close-up that fills her portrait box): sturdy, warm and dependable, Santa's rock. Broad round face, strong jaw, thick neck in a green knitted scarf with yellow stripes, red coat with white fur trim and gold buttons, gold-rimmed spectacles, holly in her white bun, gold bell earrings. Turned three-quarters towards her speech box. Drawn like an NES between-rounds portrait (background tiles), so it uses three palettes: 36/27/26 skin, 16/30/10 coat and hair, 1A/28/0A scarf and gold. Frames: neutral/happy/worried/stern × closed/half/open mouth, a blink for each mood, neutral_look and happy_wink. Mood between rounds: worried if Santa was knocked down that round or is low on health, happy if he leads on points, stern if he's behind, neutral if it's close. Cycle the mouth frames while the tip types out, blink every few seconds
- **portraits** 88×80 (no margin, same box as Mrs. Claus): close-up faces of the six opponents for the VS screen, more detailed than their fight sprites but true to them. Frames `<id>_still` and `<id>_talk` (ids gus, sam, billy, crackjaw, bjorn, krampus). Drawn as background tiles like Mrs. Claus, so up to three palettes. Toggle still/talk every ~0.11 s while the trash-talk quote types out
- **arena** 256×240 ×2 frames (North Pole Arena): the full-screen background, frames side by side. Swap frames about every 0.5 s: the roof lights change colour and the elf and snowman crowd bobs and waves. Built to NES background rules: backdrop 0C (night-navy) plus four palettes (0F/0A/1C dim crowd, 30/21/11 ice-blue canvas, 16/30/1A candy canes, ropes and trees, 28/16/1A lights), one palette per 16×16 block; `build_sprites.py` warns if a block breaks this. Rows 0–31 stay plain backdrop for the HUD (hearts, stars, points, clock). Ring layout in screen pixels: candy-cane corner posts at x=40 and x=216 (hooks from y≈96, bases at y=128), back ropes at y=104/112/120 (red, white, green), side ropes from the posts towards the camera, aimed at the floor edges' vanishing point (≈ x=128, y=−9) so they run with the floor instead of floating off it; the green one sits close enough to the floor edge that a few 16×16 blocks hold green rope next to the canvas, the one accepted exception to the palette rule (`ROPE_OVER_CANVAS` in `arena.py`), canvas from y=128 down. Place the opponent's feet around y=160 (centred, x=128; Krampus at y=170 so his horns stay out of the HUD) and Santa's frame top around y=136 so he covers only the opponent's legs, never the face or gloves. The arena was tuned so every character stands out: the night-navy backdrop keeps black outlines visible, the ice-blue canvas keeps Sam and Bjorn from melting into it, and the crowd is dim so it never competes with a fighter's face or tells. Keep it that way if you change colours

To change a sprite, edit the generator (`gus.py`, `sam.py`, `billy.py`, `crack.py`, `bjorn.py`, `krampus.py`, style 'A' is the chosen one; `santa.py` and `elf.py`, style 'B' is the chosen one; `mrsclaus3.py` for Mrs. Claus; `portraits.py` for the VS-screen faces; `arena.py`, scene 'A') and rebuild. `python3 build_sprites.py --scale 4` writes enlarged previews to `tools/sprites/previews/`.

**Still to design:** nothing. The cast, arena, portraits, title gloves and story art are all done.

## Gameplay

- 3 rounds of 60 seconds. Win by KO (count of 10), TKO (3 knockdowns) or points decision after round 3.
- The elf referee, Santa's Little Helper, walks in and blows his whistle to start each round, counts knockdowns, sends the standing fighter to the neutral corner, waves off a KO and raises the winner's arm. His green tunic is close to Santa's green gloves, so during a count stand him to the side of Santa rather than in front. Mrs. Claus gives a fighter-specific tip in Santa's corner before the fight (tips[0]) and between rounds (tips[1] after round 1, tips[2] after round 2).
- Santa: dodge left/right, block (hold), body punch, head punch, star punch. Stars earned by countering right after a successful dodge (max 3, lost when hit). Hearts = stamina: blocked punches and hits cost hearts; at 0 Santa is out of breath for a few seconds. Knocked down = mash punch to get up.
- Opponents read guard high/low (body punch beats high guard, head punch beats low guard), get dizzy after a dodged attack (counter window), and now **move around the ring** using their walk/prowl/bounce frames.
- Difficulty climbs through the roster: shorter wind-ups, more combos and feints, more health.
- Keyboard: ←/A and →/D dodge, ↓/S block, Z/J body, X/K/↑ head, Space/L star punch, Enter confirm, P/Esc pause.

## v2 game (working build)

`game/ho-ho-ko-v2.html` is **the game**: a complete single-file build that uses the real sprite sheets, the North Pole Arena and the referee: one page, plain JS, no modules, so it also opens straight from `file://`. It is a build output (git-ignored): edit `game/template.html`, then run `python3 game/build_game.py` to embed the sprites, favicon and version. `node tools/ci/smoke.mjs` loads the build in headless Chrome and checks the title and a fight run without errors (the workflow runs it too). What it does:
- Opponents wander the ring with their walk/step/march/bounce frames and Santa follows them; punching before he has caught up whiffs. Billy weaves away from punches, Krampus teleports (tp1-3), taunts and turns red below half health (phase-2 row).
- Every attack uses its wind-up frame with the tell baked in (white = block or dodge, red = special, dodge only); Krampus's jabs and Crackjaw's hook get a drawn twinkle at the eyes. Specials: Sam's snowball, Billy's head-butt, Crackjaw's hook, Bjorn's bear hug and ground pound (only once hurt), Krampus's birch whip with its smear frame.
- The referee walks in, points, blows the whistle for FIGHT!, counts knockdowns beside the fallen fighter with the big count numbers above him, waves off a KO and raises Santa's arm. Santa turns to face the player and jumps for the victory.
- Opening the page with `#test` exposes a small test hook (`window.__hh`) for automated checks.
- VS screen: the opponent's close-up portrait talks while their quote types out (a punch skips the typing, the next goes on). Then Santa's corner: Mrs. Claus gives the game plan before every fight, so she is seen even when a fight ends in round 1.
- Between rounds, Mrs. Claus's portrait talks while her tip types out, with a mood that follows the fight.
- Knockdowns use each opponent's own fall, down loop and get-up frames (see Knockdowns).

## Releases
- Versions are `MAJOR.MINOR.PATCH` and live only in git tags (`v1.0.0`); there is no version file. PATCH = fixes and balance, MINOR = features or content that keep old passwords and saves working, MAJOR = breaks passwords or saves (e.g. a new password format) or a big new chunk of game. Keep `pwEncode/pwDecode` compatible within a major version.
- `build_game.py` stamps the version from `git describe` into `const VER` (`1.0.0` on a tag, `1.0.0-3-gabc1234[-dirty]` between releases, `dev` without tags; `VERSION=` overrides). It shows in grey at the bottom right of the title screen and as a VERSION line at the end of the staff roll.
- `CHANGELOG.md` has one player-facing section per version, headed `## X.Y.Z – YYYY-MM-DD`.
- To release: add the CHANGELOG section, commit and push `main`, then `git tag vX.Y.Z && git push origin vX.Y.Z`. The workflow checks the tag is on `main` and has a CHANGELOG section, builds, smoke-tests, deploys Pages and creates a GitHub Release with the notes and `ho-ho-ko-X.Y.Z.html` attached. The `github-pages` environment allows deployments from `main` and `v*` tags.
- Headless Chrome helper for scripts: `tools/chrome.mjs` (`CHROME` = browser binary, `HHKO_TMP` = writable temp folder if a sandbox blocks the system one, `CI` adds `--no-sandbox`).

## Knockdowns (all opponents)

Every opponent sheet ends with six knockdown frames under the same names: `kd1` (hit reaction), `kd2` (falling), `down1`/`down2` (loop while the referee counts), `up1`/`up2` (getting up). Krampus has them in both rows (phase 1 and phase 2). They stay inside the fighter's normal frame with the feet on the same floor line, so the game only swaps frames. Chosen pattern per opponent (generators in `tools/sprites/*_kd.py`):
- Gus: B Crumple (buckles, drops to his knees, flops face down)
- Sam: B Crumple (head sinks, tumbles off, falls apart into a heap; gets up by putting his head back on)
- Billy: B Crumple (wobbly foal legs, the splits, chin-first flop)
- Crackjaw: A Timber (jaw flies open, shako knocked off, falls stiff as a plank)
- Bjorn: B Crumple (knees buckle, sits like a dazed teddy bear, head lolls side to side)
- Krampus: A Timber (birch flies off, falls flat on his back, tongue lolling)
Timing: kd1 0.22 s, kd2 0.24 s, then down1/down2 every 0.35 s. Get-up: up1 0.5 s, up2 0.5 s, then idle. A K.O. stays in the down loop; a points decision doesn't knock him down (he shows `dizzy`). While the opponent is down, Santa steps aside towards a neutral corner so he never covers him; he walks back when the round restarts.

Health at a knockdown:
- **Opponent gets up** with his health set to `regain` × max (Gus .45, Sam .55, Billy .52, Crackjaw .58, Bjorn .80, Krampus .80), ×0.75 after his second knockdown; the third is a T.K.O.
- **Trick knockdowns never heal him** (`o.kdHp`): after a trick knockdown he gets up with at most the health he had when the trick landed. Before 1.1 the refill applied, so silencing Krampus's bell (only possible below half health) healed him.
- **Second wind:** when the opponent gets up, Santa gets +20 health (max 100), at least 12 hearts and is no longer out of breath; SECOND WIND! blinks beside his health bar while GET READY is up. Crackjaw's health went from 180 to 225, Bjorn's from 235 to 310 (regain .7 → .8) and Krampus's from 230 to 300 to keep their difficulty.
- **Santa gets up** with max(25, 70 − 15 × his knockdowns) health and at least 12 hearts. Between rounds Santa gets +25 health and full hearts, the opponent +6%.

## Title screen (gloves touching)
A red and a blue boxing glove slide in from the sides, angled slightly upwards, and meet with their knuckles slightly crossed (red in front), like two boxers greeting before the bell: a white flash, a punch sound, then a twinkling sparkle where they cross. Plain gloves, no decorations. **titlegloves** sheet, 136×128 per glove: `red` (Santa's) and `blue` (a mirror), tilted 18° about the wrist; generator `tools/sprites/titlegloves.py`. In the game red is drawn at x=12 and blue at x=109 (knuckles overlap ~14 px). Around them: a string of blinking Christmas lights along the top, baubles on strings swinging at both sides, a teal spotlight with a dithered edge, falling snow. (An earlier Santa-vs-Krampus face-off was dropped.) Title HO-HO-K.O! on top, blinking PRESS ENTER; pressing it opens the menu **NEW GAME / CONTINUE / OPTIONS** (NEW GAME asks "START A NEW GAME?" when there's a save). Esc on the title replays the story.

## Story (prologue and ending)
Backstory: on Christmas Eve Krampus steals Santa's sleigh and dares him to win it back in the ring, so Santa fights his way up the North Pole League to reach him.
- **Prologue** (`story` scene, 4 panels): plays when a new game starts (no fights won yet); returning players can watch it with Esc on the title screen. 1) the packed sleigh parked outside the North Pole Workshop, 2) Krampus teleports into the driver's seat (magic sparks spiral in, he flickers in with a flash and laughs "HEH HEH!") and flies off with it, 3) Krampus taunts Santa (his talking portrait) as the sleigh crosses the moon, 4) Santa pumps his gloves in the arena. Then the map.
- **Ending** (`ending` scene, after beating Krampus, 3 panels): 1) Krampus down in the ring, hands back the reins, 2) Santa lands the sleigh at the workshop and Mrs. Claus (talking portrait) welcomes him home, 3) the sleigh races across the moon dropping presents. Then the **credits** roll over the night sky with the sleigh looping across: Santa, Mrs. Claus, the referee, the five challengers with their portraits, Krampus "as himself", then the **staff roll** (Director / Game design / Characters / Story: Erik Töyrä Silfverswärd; Special thanks: you, for playing!) and MERRY CHRISTMAS. Then **Santa's Record** (stats from real bouts: fights won, losses, K.O. wins, knockdowns, times down, star uppercuts, fight time, points, plus a rank: Legend of the North Pole / Champion of Christmas / Tough Old Elf / Never Gave Up), **THE END** over the moon, and a **stinger**: black screen, Krampus's glowing eyes, "HEH HEH HEH... SEE YOU NEXT CHRISTMAS, OLD MAN!", THE END?
- Panels type their text out; a punch finishes the text, the next press moves on, Esc (B on touch) skips the whole sequence. No panel counter or skip hint is drawn, so the art and text have the screen to themselves. Krampus panels play the boss music.
- Art: **sleigh** sheet, 136×60 per frame, facing right (flip for leftward flight): `santa1/2`, `krampus1/2` (flying, legs alternate), `parked` (empty, reindeer standing). Red sleigh with gold trim and runners, a sack of presents, two reindeer (the lead one has the red nose). **story_bg** sheet, 256×240 per frame: `workshop` (North Pole Workshop at night; its chimney smoke and five twinkling stars are animated in code, `workshopLife()`) and `sky` (big moon over a snowy village). Generator: `tools/sprites/story.py`.

## Opponent tricks (each opponent is a puzzle)
Every opponent has a signature tell and a weak spot. Punishing a trick knocks him down (once per round; after that it's a long stun). Mrs. Claus hints at the trick before each fight (tips[0]).
- **Gus, Cookie taunt**: stops, bounces and shouts COME ON! (two-note taunt sound). A head punch = knockdown (CRUMBLE!).
- **Sam, Brain freeze**: when he lifts his snowball (red twinkle), a body punch in the first half of the wind-up stuns him for 2.2 s (BRAIN FREEZE!).
- **Billy, Ram charge**: stamps his hooves three times (stomp sounds, screen shake), then charges (0.75 s wind-up). Punches during the stomp do nothing (TOUGH!). The charge and his head-butt are *heavy* blows: they can be blocked, but the guard takes half the damage (normal blocks take a quarter). Dodge the charge and he rams the ropes: 2.6 s stun (INTO THE ROPES!). Billy was eased after play-testing: damage ×1.3, head-butt 12, charge 13.
- **Captain Crackjaw, Jaw snap**: his jaw clacks (CLACK! sounds). A head punch into the open jaw = knockdown (JAW JAMMED!). Otherwise a fast, unstoppable jab follows.
- **Bjorn, Belly flop**: when his arms are up for the bear hug, two body blows (after the first 30% of the wind-up) = knockdown (BELLY FLOP!). A head punch spoils the combo.
- **Krampus, Bell toll** (rage phase only): rings his bell (RING-A-LING!, jingle). Only a star uppercut lands = knockdown (SILENCED!); other punches bounce off. Otherwise an unstoppable birch whip follows.
New states: `trick` (with per-opponent frames) and `stun` (dizzy frame, every punch lands). Trick rates: `trick` per second while idle (Gus .22, Billy .16, Crackjaw .18, Krampus .3).

## Opponents talk back
- Between rounds the opponent taunts first (his talking portrait, `taunts[round-1]`), then Mrs. Claus gives her tip.
- In the fight, a speech box with his head pops up under the HUD when he knocks Santa down (`kdLine`) and when he gets back up (`upLine`).
- Round information always wins (`bannerUp()`): while ROUND n / GET READY / FIGHT!, DOWN!, ROUND OVER or the K.O./decision banner is up, the speech box and floating words are cut and not drawn. The `upLine` waits until FIGHT! is gone; the `kdLine` is cut when Santa gets up or the fight ends; nothing carries into the next round. Taunts and tricks don't start in the last 1.6 s of a round. The count numbers (y=68) and MASH PUNCH box (y=118) sit below the speech box.

## Career: circuits, chances, password
- **Snowflake Circuit**: Gus, Sam, Billy. **North Pole Circuit**: Crackjaw, Bjorn, Krampus. (Renamed in 1.0.1 from names that echoed an existing game; keep names and text original.)
- **3 chances per circuit**: each lost real bout costs one (shown as hearts on the map and the result screen). Lose the third and it's **GAME OVER** (Mrs. Claus, worried, plus your password): back to the first fight of that circuit. Reaching the North Pole Circuit refills the chances. Replays of won fights are practice and don't count.
- **Password** (10 digits, classic NES style, `pwEncode/pwDecode`): circuit + wins/losses/K.O. wins, with a checksum, shuffled. Shown on the map footer, the training montage and the game-over screen. CONTINUE opens the password screen pre-filled with your current password (up/down change a digit, left/right move).
- Career stats (`CAR` in localStorage `hhko-car`) feed Santa's Record at the end.

## Training montage
After each real win (except the last) Santa jogs through the snowy night while Mrs. Claus rides her snowmobile alongside (sheets **jog** 48×64 run1-4 and **sled** 80×56 sled1-2, generator `tools/sprites/training.py`). Parallax hills, pines and snow streaks scroll; she calls out encouragement ("Keep it up, dear! Knees up!") and shows NEXT: opponent and the password. Auto-continues after 7 s.

## Menus and options
OPTIONS: Music on/off, Sound FX on/off, Music test (title, fight, Krampus, victory, defeat) and Sound test (punch, big hit, star, bell, knockdown, whistle, Krampus bell). Settings are saved. M / N still toggle music / sound anywhere.

## Mobile: on-screen NES-style controller
Desktop plays with the keyboard. On touch devices (CSS `(hover:none) and (pointer:coarse)`) a classic NES-style controller appears **below the game**: grey body, black face plate, D-pad on the left, OPTIONS and START pills in the middle (with stripes; stacked on narrow phones), red **B** and **A** buttons in light wells on the right. In landscape the game sits in the middle with the D-pad on the left and A/B + OPTIONS/START on the right.
- Every button sends the same key the keyboard would, so the game code has one input path: in a fight **A** = head punch, **B** = body punch, **START** = star uppercut, **OPTIONS** = pause, D-pad ◀ ▶ dodge, ▼ hold to block, ▲ head punch; in menus **A / START** = confirm, **B / OPTIONS** = back or skip, D-pad moves.
- The D-pad tracks the finger (slide between directions), buttons use pointer capture so several can be held at once (block + punch), a short vibration confirms each press where supported.
- On-screen prompts name the right buttons on touch (PRESS START, PRESS OPTIONS TO RESUME, A: OK / B: BACK); the M / N hint is hidden.
- The whole game area (`.stage`: screen, controller and the gaps round them) is play-only on touch: `touch-action:none`, no selection or callouts, and non-passive `touchstart`/`touchmove` handlers that cancel the touch (iOS ignores touch-action for some long-press menus). Pointer events still fire, so the buttons and canvas taps work. The page scrolls only from the header and the help below.
- The page has a `width=device-width` viewport meta so the standalone HTML works on phones; the "How to play" list switches to controller buttons on touch.

## NES presentation rules (applied everywhere)
- **One 8×8 bitmap font**, capitals only (bold 7×7 glyphs, incl. Ö Ä Å É Ü © ♥ ★ ▶ ◀ ▼), drawn on whole pixels: 8 = one tile, ≥12 = 2×2 tiles, ≥24 = 3×3. Generator `tools/font/font.py` writes the glyph table embedded in the game. No browser fonts on the game screen.
- **No transparency.** Darkened backgrounds use `nesDark(steps)`: every colour steps down the NES palette (e.g. 30 → 10 → 00 → black). Every scene change is a black cut followed by a 4-step palette fade-in. Flashes are full white frames; hurt Santa flickers instead of going see-through; no sprite rotation.

## Difficulty (tuned with a bot play-tester)
`tools/playtest/sim.js` (Playwright) or `tools/playtest/sim.mjs` (no packages, uses `tools/chrome.mjs`: `node tools/playtest/sim.mjs [fights] [bot]`, `FROM=5` for Krampus only, `TUNE=<json>` to try stats per opponent id) runs the real game logic headless at 60 ticks/s with bots that play like people: `pro` (0.24 s reactions, rarely slips), `good` (0.30 s), `avg` (0.34 s, slips 1 in 5), `wind` (punches every wind-up instead of dodging) and `masher` (spams punches). Each fight is played to the end and it prints win rate, fight length and knockdowns per opponent.

Mechanics added so later opponents can't be stun-locked or mashed:
- **armor**: chance a punch thrown into a wind-up doesn't stop it (the opponent takes reduced damage, shows TOUGH! and the attack still comes). **redArmor**: red specials can never be stopped by a punch.
- **hurtCap**: punches that land on a stunned opponent before he covers up (Gus 3, the rest 2).
- **ctr / ctrW**: chance to counter-punch after Santa's punch is blocked, and how fast that wind-up is. **brk**: chance to counter right after breaking out of a stun. Counter-punches can't be interrupted.
- Combo follow-ups wait until Santa has recovered from the hit, so he can always block or dodge the next one.
- **delay**: chance of a held (late) wind-up that catches an early dodge (Bjorn, Krampus; doubled when Krampus rages). **rageSp / rageDmg**: Krampus's rage speed and damage.

Win rates after tuning (150 fights each; Krampus pooled over four runs; 1.1 numbers, with second wind, no trick heal, Crackjaw at 225 health, Bjorn at 310 health / regain .8 and Krampus at 300 health):

Bots now also know the tricks some of the time (`knows`: pro 100%, good 85%, avg 55%).

| Opponent | pro | good | avg | masher |
|---|---|---|---|---|
| Gingerbread Gus | 100% | 100% | 100% | 100% |
| Snowball Sam | 100% | 100% | 100% | 100% |
| Billy Yule | 100% | 100% | 100% | ~1% |
| Captain Crackjaw | ~99% | ~96% | ~88% | ~1% |
| Big Bjorn | ~99% | ~81% | ~66% | ~10% |
| Krampus | ~79% | ~35% | ~6% | 0% |

Before 1.1 (no second wind, Krampus 230): Crackjaw 100/97/89, Bjorn 100/82/64, Krampus 81/31/2. The second wind made Crackjaw and Bjorn easier for average players; Crackjaw (180 → 225 health), Bjorn (235 → 310 health, regain .7 → .8) and Krampus (230 → 300) were re-tuned to stay where they were.

With 3 chances, a 'good' player beats Krampus within one circuit attempt about two times in three.

Before tuning every bot (including the masher) beat the first five, mostly in under 40 s. Keep this curve if numbers change: re-run the sim after any balance edit. Mrs. Claus's tips explain the new rules (counter-punches, TOUGH! wind-ups, held swings).

## Setting, music and sound

- Arena outdoors at night under the northern lights: candy-cane corner posts, red/white/green ropes, crowd in Santa hats, falling snow, twinkling garland lights.
- 8-bit chiptune via Web Audio (square lead, triangle bass, noise drums) of public-domain songs: Jingle Bells (fights), We Wish You a Merry Christmas (menus/victory), God Rest Ye Merry Gentlemen (Krampus).
- Sound effects: punch, block, whoosh (dodge), bell, crowd cheer, star earned, star punch, knockdown, referee count, tired.

## The v1 prototype

`prototype/v1-prototype.html` is the first, single-file playable version (shapes drawn in code, not sprites, plus old touch buttons since replaced by the NES controller). Kept for reference only; everything worth keeping has moved into v2.

## Possible modular structure (not started)

The game lives in one template file. If it ever grows past that, this was the planned split into ES modules (they need a static server, e.g. `python3 -m http.server`, since ES modules and `fetch()` don't work from `file://`):

```
index.html
src/main.js          game loop, scene manager
src/input.js         keyboard + gamepad
src/sprites.js       load sheets + manifest, frame animator
src/audio.js         chiptune player + sfx
src/fight/*.js       fight state, Santa, opponent AI, referee
src/fighters/*.js    one data file per opponent (stats, moves, tells, tips)
src/scenes/*.js      title (menu), options, password, story, map, intro (VS), corner, fight, break, result, train, gameover, ending, credits, stats, theend
assets/sprites/      generated sheets + manifest.json
tools/sprites/       Python sprite generators
```
