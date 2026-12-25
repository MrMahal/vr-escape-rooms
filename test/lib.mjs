// Shared: serve the source with the published art, open it in Chromium, report anything the page complains about.
import { chromium } from 'playwright-core'; import { createServer } from 'vite';
export async function serve() { const srv = await createServer({ server: { port: 0, hmr: false, forwardConsole: false, watch: null }, logLevel: 'silent', plugins: [{ name: 'docs', configureServer(s) { s.middlewares.use((q, r, n) => { const p = q.url.split('?')[0]; if (/^\/(a|lib|fonts|profiles|voice)\//.test(p)) q.url = '/docs' + q.url; n(); }); } }] }); await srv.listen(); return { url: srv.resolvedUrls.local[0], close: () => srv.close() }; }
export const launch = () => chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
export async function open(b, url, query, { w = 1120, h = 700, init, wait = 'window.game?.playing', ctx = {} } = {}) {
  const c = await b.newContext({ viewport: { width: w, height: h }, ...ctx }); const pg = await c.newPage(); if (init) await pg.addInitScript(init); pg.errors = [];
  pg.on('console', m => { if (/error|warning/.test(m.type()) && !/GPU stall|\[vite\]|KHR_parallel|GroupMarker|favicon/.test(m.text())) pg.errors.push(m.text().slice(0, 600)); }); pg.on('pageerror', e => pg.errors.push('!! ' + String(e.stack).slice(0, 600))); pg.on('requestfailed', r => { if (!/voice\//.test(r.url())) pg.errors.push('failed ' + r.url()); });
  await pg.goto(`${url}?test&${query}`); await pg.waitForFunction(wait, null, { timeout: 120000 }); return pg;
}
