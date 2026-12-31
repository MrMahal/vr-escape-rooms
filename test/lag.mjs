// A quick player and a friend on a phone that can barely keep up: every move has to land there too, even ones made the instant something stops moving.
// node test/lag.mjs [palace|wizard|mansion]
import { serve, crowd, open, broker } from './lib.mjs';
const want = process.argv[2], srv = await serve(), b = await crowd(), br = await broker(), t0 = Date.now(); let bad = 0; const ok = (n, v, x = '') => { if (!v) bad++; console.log(v ? 'ok  ' : 'FAIL', n, v ? '' : x, Math.round((Date.now() - t0) / 1000) + 's'); };
const init = n => `localStorage.setItem('ver.settings', JSON.stringify({ music: 0, level: 'easy' })); localStorage.setItem('ver.name', '${n}')`, Q = `&broker=${br.at}`, sleep = ms => new Promise(r => setTimeout(r, ms)), until = (p, f, a, t = 30000) => p.waitForFunction(f, a, { timeout: t }).then(() => true, () => false);
const PLAY = {
  // pour the instant the last pour stops
  palace: { before: ['jewels', 'ledger'], id: 'attar', go: async () => { const { solveJugs } = await import('/src/rooms/palace/logic.js'); const st = game.theme.treasury, tap = i => { const t = st.jug[i].th, m = game.input.mouse; net.act('p', t, m); t.onPress(m); }, free = () => new Promise(r => { const f = () => st.busy ? setTimeout(f, 4) : r(); f(); }); for (const [a, c] of [[0, 1], [1, 0], [0, 2], [2, 0], ...solveJugs(st.s, st.cap, st.goal)]) { await free(); tap(a); tap(c); } return true; }, see: () => game.theme.treasury.s.join() },
  // join two stars that don't belong together, then start on the right picture the moment the sky has wiped itself
  wizard: { before: [], id: 'stars', go: async () => { const T = game.theme, st = T.tower, m = game.input.mouse, tap = q => { net.act('p', q.th, m); q.th.onPress(m); }, free = () => new Promise(r => { const f = () => st.fade ? setTimeout(f, 4) : r(); f(); }); const good = st.stars.filter(q => q.s === st.tgt), other = st.stars.find(q => q.s !== st.tgt); for (let k = 0; k < 3; k++) { tap(good[0]); tap(other); await free(); } good.forEach(tap); return true; }, see: () => game.theme.tower.stars.map(q => +q.on).join('') },
};
for (const [room, P] of Object.entries(PLAY)) {
  if (want && want !== room) continue; const A = await open(b, srv.url, `auto&fresh&room=${room}&seed=5${Q}`, { w: 200, h: 150, init: init('Ann') }), code = await A.evaluate(() => net.host()); const B = await open(b, srv.url, `join=${code}${Q}`, { w: 200, h: 150, init: init('Bo'), wait: "window.net?.hub && window.game && !net.loading && !document.getElementById('flat').disabled" }); await B.click('#flat'); await until(B, () => game.playing);
  await A.evaluate(L => L.forEach(i => game.theme.solve(i)), P.before); await until(B, L => L.every(i => game.theme.solved.has(i)), P.before); await sleep(4000);
  await B.evaluate(() => { net.forced = 0; net.forcedIds = []; game.renderer.setAnimationLoop(null); let k = 0; const f = () => { game.frame(); setTimeout(f, k++ % 4 ? 260 : 700); }; f(); }); // three frames a second, with stutters
  await A.evaluate(P.go); ok(`${room}: solved by the quick one`, await until(A, i => game.theme.solved.has(i), P.id, 15000)); ok(`${room}: and by the slow one`, await until(B, i => game.theme.solved.has(i), P.id, 15000)); const [x, y] = [await A.evaluate(P.see), await B.evaluate(P.see)]; ok(`${room}: the slow phone got there by itself`, await B.evaluate(() => !net.forcedIds.length), await B.evaluate(() => net.forcedIds.join())); ok(`${room}: both look the same`, x === y, x + ' | ' + y);
  for (const p of [A, B]) { if (p.errors.length) { bad++; console.log(p.errors.slice(0, 4)); } await p.context().close(); }
}
console.log(bad ? `FAILED ${bad}` : 'PASSED'); await b.close(); br.close(); await srv.close(); process.exit(bad ? 1 : 0);
