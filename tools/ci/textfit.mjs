// Text-fit check for a built game: draws every scene that shows text, with every line of dialogue the game can put
// there (VS quotes, Mrs. Claus's tips in every mood, taunts, in-fight speech, training lines, game over, story panels,
// credits, menus), and fails if any text leaves its frame or runs into other text in the same frame.
//   node tools/ci/textfit.mjs [game.html]
// How: the #test hook's rec() makes the game record every box() and every text line it draws (word-wrapped texts are
// recorded line by line, all of them, even before the typewriter reveals them). A text belongs to the smallest box its
// first pixel falls in; it must sit inside that box's border (shadow included, 2 px of air at the sides) and must not
// touch another text in it. Texts outside any box must stay on the 256x240 screen and not touch each other either.
// Uses its own debugging port (HHKO_PORT, default 9335). Run by .github/workflows/release.yml after the smoke test.
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { openPage } from '../chrome.mjs';

const file = resolve(process.argv[2] || 'game/ho-ho-ko-v2.html');
const W = 256, H = 240, B = 2, PAD = 2; // screen size, box border, least air between a text and the side borders

// Each case: a label and JS run in the page that sets a scene up; the check then draws one frame and records it.
// Text scenes jump their clock far ahead so every typewriter text is fully shown.
function cases(n) {
  const c = [];
  const add = (label, setup, opt = {}) => c.push({ label, setup, ...opt });
  add('title', `__hh.go('title');__hh.S().t=5`);
  add('title menu', `__hh.go('title');Object.assign(__hh.S(),{t:5,menu:1})`);
  add('title confirm', `__hh.go('title');Object.assign(__hh.S(),{t:5,menu:1,conf:1})`);
  for (const p of [0, 3, 6]) add(`map prog ${p}`, `__hh.setProg(${p});__hh.go('map');__hh.S().t=5`);
  add('options', `__hh.go('options');__hh.S().t=5`);
  add('password', `__hh.setProg(2);__hh.go('password');Object.assign(__hh.S(),{t:5,err:1})`);
  for (let i = 0; i < n; i++) {
    const o = `__hh.OPP[${i}]`;
    add(`intro ${i}`, `__hh.setProg(5);__hh.S().sel=${i};__hh.go('intro');__hh.S().t=60`);
    add(`corner ${i}`, `__hh.S().sel=${i};__hh.go('corner');__hh.S().t=60`);
    for (const r of [1, 2]) {
      add(`break ${i} r${r} taunt`, `__hh.newFight(${i});__hh.F().round=${r};__hh.go('break');Object.assign(__hh.S(),{t:60,stage:'opp'})`);
      for (const m of ['happy', 'stern', 'worried', 'neutral'])
        add(`break ${i} r${r} tip ${m}`, `__hh.newFight(${i});__hh.F().round=${r};__hh.go('break');
          Object.assign(__hh.S(),{t:60,stage:'mrs',mood:'${m}',tip:__hh.MOOD_LEAD['${m}']+${o}.tips[${r}]})`);
    }
    for (const q of ['kdLine', 'upLine'])
      add(`fight ${i} ${q}`, `__hh.newFight(${i});__hh.setScene('fight');__hh.F().phase='fight';__hh.F().quip={txt:${o}.${q},t:60}`);
    for (const [how, win] of [['K.O.', 1], ['T.K.O.', 1], ['DECISION', 1], ['K.O.', 0], ['DECISION', 0]])
      add(`result ${i} ${how} ${win ? 'win' : 'lose'}`, `__hh.newFight(${i});__hh.setScene('fight');__hh.F().real=1;__hh.F().res={how:'${how}',win:${win}};
        __hh.F().newCirc=${i == 2 ? 1 : 0};__hh.F().et=9;__hh.setScene('result')`);
    add(`train next ${i}`, `__hh.newFight(0);__hh.setProg(${i});__hh.go('train');__hh.S().t=6.5`);
  }
  for (let k = 0; k < 4; k++)
    add(`train tip ${k}`, `__hh.newFight(0);__hh.setProg(3);__hh.go('train');Object.assign(__hh.S(),{t:6.5,tip:__hh.TRAIN_TIPS[${k}]})`);
  add('train new circuit', `__hh.newFight(2);__hh.F().newCirc=1;__hh.setProg(3);__hh.go('train');__hh.S().t=6.5`);
  for (const p of [1, 4]) add(`game over prog ${p}`, `__hh.setProg(${p});__hh.go('gameover');__hh.S().t=60`);
  for (const [sc, list] of [['story', 'STORY'], ['ending', 'ENDING']])
    add(`${sc} panels`, null, { panels: { sc, list } });
  add('credits', null, { credits: true });
  add('stats', `__hh.go('stats');__hh.S().t=60`);
  for (const t of [2, 12]) add(`the end ${t}s`, `__hh.go('theend');__hh.S().t=${t}`);
  return c;
}

const inside = (r, b) => r.x >= b.x && r.y >= b.y && r.x + r.w <= b.x + b.w && r.y + r.h <= b.y + b.h;
const hits = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;

// Checks one recorded frame; returns problems as strings.
function check(rec, label, { anyY = false } = {}) {
  const boxes = rec.filter(r => r.box), texts = rec.filter(r => !r.box && r.s.trim());
  const out = [];
  for (const t of texts) {
    t.r = { x: t.x, y: t.y, w: t.w + t.sh, h: t.h + t.sh }; // ink incl. drop shadow
    t.in = boxes.filter(b => t.x >= b.x && t.x < b.x + b.w && t.y >= b.y && t.y < b.y + b.h).sort((a, b) => a.w * a.h - b.w * b.h)[0];
    const where = `${label}: "${t.s}"`;
    if (t.mw && t.w > t.mw) out.push(`${where} has a word wider than its wrap width (${t.w} > ${t.mw} px)`);
    if (t.in) {
      const b = t.in, inner = { x: b.x + B + PAD, y: b.y + B, w: b.w - 2 * (B + PAD), h: b.h - 2 * B };
      if (!inside(t.r, inner)) out.push(`${where} overflows its box ${b.x},${b.y} ${b.w}x${b.h} (text ${t.r.x},${t.r.y} ${t.r.w}x${t.r.h})`);
    } else if (t.r.x < 0 || t.r.x + t.r.w > W || (!anyY && (t.r.y < 0 || t.r.y + t.r.h > H)))
      out.push(`${where} runs off the screen (text ${t.r.x},${t.r.y} ${t.r.w}x${t.r.h})`);
  }
  // glyphs are 7x7 in their 8x8 cell; texts in the same frame (or both outside any frame) need a pixel of air between rows
  const ink = t => { const k = t.h / 8; return { x: t.x, y: t.y - 1, w: 7 * k + t.sh, h: 7 * k + t.sh + 2 }; };
  for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
    const a = texts[i], b = texts[j];
    if (a.in === b.in && a.id !== b.id && hits(ink(a), ink(b))) out.push(`${label}: "${a.s}" runs into "${b.s}"`);
  }
  return out;
}

const page = await openPage(pathToFileURL(file).href + '#test', { port: +process.env.HHKO_PORT || 9335 });
let problems = [], frames = 0, lines = 0;
try {
  await page.waitFor(`window.__hh && __hh.scene() == 'title'`);
  const grab = async setup => {
    const rec = await page.evaluate(`(() => { ${setup}; __hh.rec(true); __hh.draw(1, 0); return __hh.rec(false) })()`);
    frames++; lines += rec.filter(r => !r.box).length; return rec;
  };
  const n = await page.evaluate(`__hh.OPP.length`);
  for (const c of cases(n)) {
    if (c.panels) {
      const { sc, list } = c.panels, np = await page.evaluate(`__hh.${list}.length`);
      for (let i = 0; i < np; i++)
        problems.push(...check(await grab(`__hh.go('${sc}');__hh.S().pi=${i};__hh.S().pt=60`), `${c.label} ${i + 1}`));
    } else if (c.credits) {
      await page.evaluate(`__hh.go('credits')`);
      for (let t = 0; t < 120; t += 1) {
        const rec = await grab(`__hh.S().t=${t}`);
        problems.push(...check(rec, `credits at ${t}s`, { anyY: true }));
        if (await page.evaluate(`__hh.scene() != 'credits'`)) break;
      }
    } else problems.push(...check(await grab(c.setup), c.label));
  }
  if (page.errors.length) problems.push('page errors:\n' + page.errors.join('\n'));
} catch (e) {
  problems.push('textfit check crashed: ' + e.message);
} finally {
  await page.close();
}
problems = [...new Set(problems)];
if (problems.length) {
  console.error(`text-fit check FAILED: ${problems.length} problem(s)\n  ` + problems.join('\n  '));
  process.exit(1);
}
console.log(`text-fit check passed: ${lines} text lines in ${frames} frames, all inside their frames`);
