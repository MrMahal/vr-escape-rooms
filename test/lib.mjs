// Shared: serve the source with the published art, open it in Chromium, report anything the page complains about.
import { chromium } from 'playwright-core'; import { createServer } from 'vite';
export async function serve() { const srv = await createServer({ server: { port: 0, hmr: false, forwardConsole: false, watch: null }, logLevel: 'silent', plugins: [{ name: 'docs', configureServer(s) { s.middlewares.use((q, r, n) => { const p = q.url.split('?')[0]; if (/^\/(a|lib|fonts|profiles|voice)\//.test(p)) q.url = '/docs' + q.url; n(); }); } }] }); await srv.listen(); return { url: srv.resolvedUrls.local[0], close: () => srv.close() }; }
export const launch = () => chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
export async function open(b, url, query, { w = 1120, h = 700, init, wait = 'window.game?.playing', ctx = {} } = {}) {
  const c = await b.newContext({ viewport: { width: w, height: h }, ...ctx }); const pg = await c.newPage(); if (init) await pg.addInitScript(init); pg.errors = [];
  pg.on('console', m => { if (/error|warning/.test(m.type()) && !/GPU stall|\[vite\]|KHR_parallel|GroupMarker|favicon|KHR_parallel|menu_pressed_min|IWER/.test(m.text())) pg.errors.push(m.text().slice(0, 600)); }); pg.on('pageerror', e => pg.errors.push('!! ' + String(e.stack).slice(0, 600))); pg.on('requestfailed', r => { if (!/voice\//.test(r.url())) pg.errors.push('failed ' + r.url()); });
  await pg.goto(`${url}?test&${query}`); await pg.waitForFunction(wait, null, { timeout: 120000 }); return pg;
}
import fs from 'node:fs'; const here = n => fs.readFileSync(new URL(n, import.meta.url), 'utf8');
/** Wait until two more frames have been drawn. */
export const tick = pg => pg.evaluate(() => new Promise(r => { const f = game.renderer.info.render.frame; const t = Date.now(), w = () => game.renderer.info.render.frame > f + 1 || Date.now() - t > 8000 ? r() : setTimeout(w, 5); w(); }));
/** Opens the game as if on a Quest 3, presses Enter VR, then Begin with the controller. */
export async function openVR(b, url, query, { init = '', begin = true, ...o } = {}) {
  const pg = await open(b, url, query, { w: 500, h: 500, wait: "window.game && !document.getElementById('vr').disabled", ...o, init: fs.readFileSync(new URL('../node_modules/iwer/build/iwer.min.js', import.meta.url), 'utf8') + ';' + here('./quest.js') + ';' + init });
  await pg.addScriptTag({ content: here('./hand.js') }); await pg.click('#vr'); await pg.waitForFunction(() => game.renderer.xr.isPresenting && game.xrFrames >= 12 && game.menu.visible, null, { timeout: 30000 }); await tick(pg);
  if (begin) { await pressButton(pg, 'menu', 'Begin'); await pg.waitForFunction(() => game.playing, null, { timeout: 10000 }); } return pg;
}
export async function pressButton(pg, panel, label) { const ok = await pg.evaluate(([p, l]) => { const t = Q.button(game[p], l); if (t) Q.point(t); return !!t; }, [panel, label]); if (!ok) throw new Error('no button ' + label); await tick(pg); await pg.evaluate(() => Q.btn('trigger', 1)); await tick(pg); await pg.evaluate(() => Q.btn('trigger', 0)); await tick(pg); }
