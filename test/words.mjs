// node test/words.mjs <out folder> [room ...] : every sentence on every sign, panel and hint, on each level, for a person to read against what's really on the board. Lines that are the same on every level have no tag, so a number in one of those has to be true on all three.
import { serve, launch, open } from './lib.mjs'; import fs from 'node:fs';
const [out, ...pick] = process.argv.slice(2), all = fs.readFileSync('src/rooms/index.js', 'utf8').match(/id: '(\w+)'/g).map(s => s.slice(5, -1)), srv = await serve(), b = await launch(); fs.mkdirSync(out, { recursive: true });
for (const room of pick.length ? pick : all) {
  const got = new Map();
  for (const level of ['easy', 'medium', 'hard']) for (const seed of [3, 8]) {
    const p = await open(b, srv.url, `auto&fresh&room=${room}&seed=${seed}`, { w: 120, h: 90, init: `localStorage.setItem('ver.settings', JSON.stringify({ music: 0, level: '${level}' })); const P = CanvasRenderingContext2D.prototype, ft = P.fillText, cr = P.clearRect; window.CAN = new Set(); P.clearRect = function (x, y, w, h) { if (!x && !y) this.canvas.__t = []; return cr.call(this, x, y, w, h); }; P.fillText = function (t, ...a) { CAN.add(this.canvas); (this.canvas.__t ??= []).push(String(t)); return ft.call(this, t, ...a); };` });
    const r = await p.evaluate(() => { const T = game.theme, L = []; const grab = k => { const live = new Set(); game.scene.traverse(o => { for (const m of [o.material].flat()) { const c = m?.map?.image ?? m?.uniforms?.map?.value?.image; if (c?.__t) live.add(c); } }); for (const c of live) { const s = c.__t.filter(t => t.trim()).join(' ').replace(/\s+/g, ' ').trim(); if (s.split(' ').filter(w => /[a-z]{2}/i.test(w)).length >= 3) L.push(['sign', s]); } }; game.dismiss(); grab(); for (const q of T.puzzles) { q.hints.forEach((h, i) => L.push([`${q.id} hint ${i + 1}`, typeof h === 'function' ? String(h()) : h])); } for (const q of T.puzzles) { T.solve(q.id, true); for (let i = 0; i < 60; i++) T.tick(.05); grab(); } return L; }).catch(e => [['FAILED', e.message.slice(0, 200)]]);
    for (const [w, t] of r) { const k = w + '|' + t; if (!got.has(k)) got.set(k, new Set()); got.get(k).add(level + seed); } await p.close();
  }
  const L = [...got].map(([k, v]) => { const i = k.indexOf('|'), lv = ['easy', 'medium', 'hard'].filter(l => v.has(l + 3) || v.has(l + 8)); return `${v.size === 6 ? '' : `(${lv.length === 3 ? 'varies' : lv.join(' ')}) `}${k.slice(0, i)}: ${k.slice(i + 1)}`; }); fs.writeFileSync(`${out}/${room}.txt`, L.join('\n')); console.log(room, L.length, 'lines');
}
await b.close(); await srv.close();
