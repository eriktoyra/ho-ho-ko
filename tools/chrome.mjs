// Minimal headless-Chrome driver over the DevTools protocol (Node 22+, built-in fetch/WebSocket, no npm packages).
//   const page = await openPage('file:///…/game.html#test');
//   await page.evaluate('1+1'); page.errors; await page.close();
// Env: CHROME = browser binary (default: macOS Google Chrome), HHKO_TMP = folder for the throwaway profile
// (defaults to the system temp; set it if a sandbox blocks that), CI = add --no-sandbox (GitHub's Ubuntu runners need it).
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const CHROME = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
export const sleep = ms => new Promise(r => setTimeout(r, ms));

// Chrome picks a free debugging port (port 0) and writes it to DevToolsActivePort in the profile, so several
// scripts can run at once without clashing.
export async function openPage(url) {
  const profile = mkdtempSync(join(process.env.HHKO_TMP || tmpdir(), 'hhko-chrome-'));
  const args = ['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`,
    '--no-first-run', '--mute-audio', '--autoplay-policy=no-user-gesture-required', '--window-size=1024,960'];
  if (process.env.CI) args.push('--no-sandbox');
  const chrome = spawn(CHROME, [...args, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  let stderr = ''; chrome.stderr.on('data', d => { stderr = (stderr + d).slice(-2000); });
  const close = async () => { chrome.kill(); await sleep(300); rmSync(profile, { recursive: true, force: true }); };
  try {
    let targets;
    for (let i = 0; i < 150 && !targets; i++) { // up to 30 s: a cold start on a CI runner can be slow
      try {
        const port = readFileSync(join(profile, 'DevToolsActivePort'), 'utf8').split('\n')[0];
        targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
      } catch { await sleep(200); }
    }
    if (!targets) throw new Error(`Chrome did not open its debugging port within 30 s (CHROME=${CHROME})\n${stderr.trim().split('\n').slice(-8).join('\n')}`);
    const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
    await new Promise((r, j) => { ws.addEventListener('open', r, { once: true }); ws.addEventListener('error', j, { once: true }); });
    let id = 0; const pending = new Map(), errors = [];
    ws.addEventListener('message', e => {
      const m = JSON.parse(e.data);
      if (m.method === 'Runtime.exceptionThrown') { const d = m.params.exceptionDetails; errors.push(d.exception?.description || d.text); }
      if (pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
    });
    const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
    const evaluate = async expr => {
      const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
      if (r.result.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text);
      return r.result.result.value;
    };
    await send('Runtime.enable');
    await send('Page.navigate', { url });
    // Wait until the condition (a JS expression) is true, polling every 100 ms.
    const waitFor = async (expr, ms = 15000) => {
      for (let t = 0; t < ms; t += 100) { await sleep(100); if (await evaluate(`!!(${expr})`)) return true; }
      throw new Error(`timed out waiting for: ${expr}`);
    };
    return { evaluate, waitFor, send, errors, close: async () => { ws.close(); await close(); } };
  } catch (e) { await close(); throw e; }
}
