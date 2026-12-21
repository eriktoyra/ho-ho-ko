// Renders the link-preview image (assets/social/og.png, 1200x630) and the favicon (assets/social/favicon.png, 32x32)
// from the built game, using headless Chrome. Run after python3 game/build_game.py:
//   node tools/social/capture.mjs        (then run build_game.py again to embed/copy the results)
// Needs Node 22+ (built-in WebSocket) and Google Chrome.
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9333;
const profile = mkdtempSync(join(process.env.HHKO_TMP || tmpdir(), 'hhko-chrome-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  '--no-first-run', '--mute-audio', '--window-size=1024,960', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

// 16x16 favicon: a red boxing glove (NES 0F outline, 26/16/06 red shading, 30 cuff), drawn 2x.
const ICON = [
  '................',
  '.....KKKKK......',
  '...KKLLLRRKK....',
  '..KLLRRRRRRRK...',
  '..KLRRRRRRRRRK..',
  '.KLRRRRRRRRRRK..',
  '.KRRRRRRRRRRRDK.',
  '.KRRRRRRRRRRRDK.',
  '.KRRKKKKRRRRRDK.',
  '.KRKLLRRKRRRDDK.',
  '.KRKRRRRKRRRDK..',
  '..KKRRRDKRRDDK..',
  '...KKKKKKKKKK...',
  '...KWWWWWWWWK...',
  '...KWWWWWWWWK...',
  '...KKKKKKKKKK...'];

try {
  let targets;
  for (let i = 0; i < 50 && !targets; i++) {
    try { targets = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); } catch { await sleep(200); }
  }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r, { once: true }));
  let id = 0; const pending = new Map();
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const evaluate = async expr => {
    const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
    if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
    return r.result.result.value;
  };

  // #test exposes window.__hh; wait on the title scene's own clock: gloves slide in (0.5 s), flash, sparkle settles
  await send('Page.navigate', { url: pathToFileURL(join(root, 'game', 'ho-ho-ko-v2.html')).href + '#test' });
  for (let i = 0; i < 150; i++) {
    await sleep(100);
    if (await evaluate(`!!(window.__hh && window.__hh.scene() == 'title' && window.__hh.S().t > 1.6)`)) break;
  }

  const out = await evaluate(`(() => {
    const src = document.getElementById('scr');
    const grab = (y, h) => { const c = document.createElement('canvas'); c.width = 256; c.height = h;
      c.getContext('2d').drawImage(src, 0, y, 256, h, 0, 0, 256, h); return c; };
    const title = grab(0, 178);                       // lights, baubles, title and gloves (above the menu bar)
    R(0, 0, 256, 240, '#000');                          // reuse the game's own font for the tagline
    T('AN 8-BIT CHRISTMAS BOXING GAME', 128, 2, '#fcfcfc', 8, 'center');
    const tag = grab(0, 12);
    const og = document.createElement('canvas'); og.width = 1200; og.height = 630;
    const o = og.getContext('2d'); o.imageSmoothingEnabled = false;
    o.fillStyle = '#000'; o.fillRect(0, 0, 1200, 630);
    o.drawImage(title, (1200 - 768) / 2, 12, 768, 534); // 3x, whole pixels
    o.drawImage(tag, (1200 - 512) / 2, 568, 512, 24);   // 2x
    const ic = document.createElement('canvas'); ic.width = ic.height = 32;
    const q = ic.getContext('2d'), P = { K: '#000000', L: '#F87858', R: '#F83800', D: '#A81000', W: '#FCFCFC' };
    ${JSON.stringify(ICON)}.forEach((row, y) => [...row].forEach((ch, x) => { if (P[ch]) { q.fillStyle = P[ch]; q.fillRect(x * 2, y * 2, 2, 2); } }));
    return { og: og.toDataURL('image/png'), icon: ic.toDataURL('image/png') };
  })()`);

  const dir = join(root, 'assets', 'social');
  mkdirSync(dir, { recursive: true });
  for (const [k, f] of [['og', 'og.png'], ['icon', 'favicon.png']]) writeFileSync(join(dir, f), Buffer.from(out[k].split(',')[1], 'base64'));
  console.log('wrote assets/social/og.png and assets/social/favicon.png');
  ws.close();
} finally {
  chrome.kill();
  await sleep(300);
  rmSync(profile, { recursive: true, force: true });
}
