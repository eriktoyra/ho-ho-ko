# Changelog

What changed in each release of Ho-Ho-K.O!, written for players. Versions follow `MAJOR.MINOR.PATCH`:

- **PATCH** (1.0.1): bug fixes, balance tweaks, text fixes.
- **MINOR** (1.1.0): new features or content that keep old passwords and saves working.
- **MAJOR** (2.0.0): anything that breaks old passwords or saves, or a big new chunk of game.

To release: collect changes under `## Unreleased`, rename it to `## X.Y.Z – YYYY-MM-DD`, commit, then `git tag vX.Y.Z && git push origin vX.Y.Z`.
The release workflow builds and tests the game, publishes it to GitHub Pages and creates a GitHub Release with
this section as the notes and the single-file game attached.

## Unreleased

- The side ropes of the ring now follow the ring floor in perspective instead of drifting up away from it.
- The story and ending panels no longer show a page counter or a skip hint. Esc (B on touch) still skips.
- On phones and tablets, holding a button (like ▼ to block) no longer opens the browser's long-press menu, and touches on or around the game and controller no longer scroll or zoom the page. The page still scrolls from the title and the help text.

## 1.1.0 – 2026-12-22

- No more text running outside its frame: a few lines (a tip, two in-ring taunts, the training and result lines when you reach the North Pole Circuit, and one prologue panel) were shortened to fit.
- Opponent taunts and shouted words no longer cover round information: GET READY, FIGHT!, DOWN!, ROUND OVER and the K.O. banners always show clearly. Opponents no longer start a taunt or trick in the last seconds of a round, and a get-up taunt waits until FIGHT! has gone.
- The knockdown count numbers and the MASH PUNCH box no longer overlap.
- Second wind: when you knock an opponent down, Santa catches his breath while the referee counts. He gets back 20 health and at least 12 hearts as the opponent gets up.
- Punishing a trick no longer heals the opponent. Silencing Krampus's bell used to send him back up with more health than before.
- Captain Crackjaw, Big Bjorn and Krampus are tougher (Crackjaw 225 health instead of 180, Bjorn 310 instead of 235 and gets up a little stronger, Krampus 300 instead of 230), so with the second wind they stay about as hard as before.

## 1.0.1 – 2026-12-21

- The circuits are now called the Snowflake Circuit and the North Pole Circuit. Your passwords still work.
- Added licence information: the code is MIT, the art, characters and story are CC BY-NC 4.0.

## 1.0.0 – 2026-12-21

The first release.

- Fight your way up the North Pole League as Santa: Gingerbread Gus, Snowball Sam and Billy Yule in the Minor Circuit, then Captain Crackjaw, Big Bjorn and Krampus in the World Circuit.
- Every opponent has a trick to spot and punish, and Mrs. Claus has a tip for each fight.
- Elf referee with knockdown counts, K.O., T.K.O. and points decisions.
- Story prologue and ending, credits and Santa's Record.
- Three chances per circuit and a 10-digit password to continue.
- Chiptune Christmas music and sound effects, with options to turn them off.
- Play with the keyboard on desktop, or the on-screen NES-style controller on phones and tablets.
