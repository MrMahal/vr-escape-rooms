// Everything you can carry, put in every place that takes it, swapped for something else, and let go: does it end up where it should, right size, right way, and can you pick it up again?
// node test/home.mjs <theme> [level]
import { serve, launch, open } from './lib.mjs'; const [room, level = 'medium'] = process.argv.slice(2); const srv = await serve(), b = await launch();
const pg = await open(b, srv.url, `fresh&auto&room=${room}&seed=7`, { w: 220, h: 160, init: `localStorage.setItem('ver.settings', JSON.stringify({ level: '${level}', music: 0 }))` });
const r = await pg.evaluate(async () => {
  const V = () => new THREE.Vector3(), T = game.theme, I = game.interact, p = game.input.mouse, bad = [], out = { tries: 0, swaps: 0, items: 0 }; game.toast = game.tell = () => {}; T.speak = () => {}; const real = T.solve.bind(T); const wait = ms => new Promise(r => setTimeout(r, ms));
  const label = t => `thing ${I.things.indexOf(t)} of section ${t.section}`, at = t => t.o.getWorldPosition(V()), size = t => t.o.getWorldScale(V()), turn = t => t.o.getWorldQuaternion(new THREE.Quaternion()); const S0 = new Map();
  const homeOK = (t, why) => { t.land(); if (t.socket) { const d = at(t).distanceTo(t.socket.world(V())); if (d > .03) bad.push(`${why}: went to a place but sits ${d.toFixed(2)} m off it`); return; } /* some things have a better place to go than where they were hidden */ t.o.updateMatrixWorld(true); const d = at(t).distanceTo(t.home.p), a = turn(t).angleTo(t.home.q), s = size(t).distanceTo(S0.get(t)); if (d > .01 || a > .05 || s > .01) bad.push(`${why}: ${label(t)} is ${d.toFixed(2)} m from home, turned ${(a * 57.3).toFixed(0)}°, size off by ${s.toFixed(2)}`); };
  const put = (t, s) => { t.grab(p); t.settle(p, s); t.land(); }, away = t => { if (p.held && p.held !== t) p.held.settle(p, null); t.grab(p); t.settle(p, null); };
  for (let stage = 0; stage < 14; stage++) {
    const items = I.things.filter(t => t.kind === 'item' && t.enabled && !t.socket), socks = I.sockets.filter(s => s.enabled); items.forEach(t => { if (!S0.has(t)) { S0.set(t, size(t)); out.items++; } }); T.solve = () => {};
    for (const t of items) {
      if (!t.enabled || t.socket) continue; const L = socks.filter(s => s.enabled && !s.touch && !s.item && s.accepts(t)); away(t); homeOK(t, 'let go');
      for (const s of L.slice(0, 3)) {
        if (!t.enabled) break; if (t.socket) away(t); if (s.item) continue; out.tries++; put(t, s); if (!t.enabled || t.socket !== s) { t.land(); if (t.enabled && !t.socket) homeOK(t, 'turned away'); continue; }
        const d = at(t).distanceTo(s.world(V())); if (d > .03 && t.socket === s) bad.push(`${label(t)} sits ${d.toFixed(2)} m off its place`);
        const u = s.swap && items.find(q => q !== t && q.enabled && !q.socket && s.accepts(q)); if (u) { out.swaps++; put(u, s); if (!t.socket) homeOK(t, 'swapped out'); if (u.enabled && u.socket) { const o = L.find(k => k !== s && !k.item); if (o && t.enabled && !t.socket) { put(t, o); put(t, s); if (u.socket !== o) homeOK(u, 'swapped across'); else if (at((u.land(), u)).distanceTo(o.world(V())) > .03) bad.push(`${label(u)} swapped across but isn't there`); } away(u); homeOK(u, 'taken out'); } }
        if (t.enabled && t.socket) { away(t); homeOK(t, 'taken out'); }
      }
      if (t.enabled && t.socket) away(t); t.land();
    }
    await wait(120); T.solve = real; const n = T.next?.[0]; if (!n) break; for (let i = 0; i < 40 && !T.solved.has(n.id); i++) { T.solve(n.id, true); await wait(30); } T.anims?.forEach?.(() => {}); await wait(500);
  }
  return { ...out, bad: [...new Set(bad)], solved: T.solved.size };
});
r.bad.forEach(x => console.log('FAIL', x)); pg.errors.slice(0, 6).forEach(e => console.log('PAGE', e)); const n = r.bad.length + pg.errors.length; console.log(n ? `HOME FAILED ${n}` : 'HOME PASSED', room, `${r.items} things, ${r.tries} places tried, ${r.swaps} swaps, ${r.solved} puzzles`); await b.close(); await srv.close(); process.exit(n ? 1 : 0);
