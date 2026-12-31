// Does anything turn upside down when it's tilted? A thing that faces back towards the start has its turn written as "half over, half round", so changing one of those numbers alone flips it.
// Listens for exactly that, in every room, while everything is solved and every handle is moved. node test/flip.mjs <theme> [seed]
import { serve, launch, open } from './lib.mjs'; const [room, seed = '5'] = process.argv.slice(2); const srv = await serve(), b = await launch();
const pg = await open(b, srv.url, `fresh&auto&room=${room}&seed=${seed}`, { w: 220, h: 160, init: `localStorage.setItem('ver.settings', JSON.stringify({ level: 'hard', music: 0 }))` });
const r = await pg.evaluate(async seed => {
  const P = THREE.Euler.prototype, hits = new Map(), near = v => Math.abs(Math.abs(v) - Math.PI) < .02, wait = ms => new Promise(r => setTimeout(r, ms));
  const trap = (k, others, to0) => { const d = Object.getOwnPropertyDescriptor(P, k); Object.defineProperty(P, k, { ...d, set(v) { if (this.order === 'XYZ' && others.every(o => near(this['_' + o])) && (k === 'y' || !near(v))) { const at = (new Error().stack.split('\n').find(l => /\/src\//.test(l)) ?? '?').replace(/^.*\/src\//, '').replace(/\?[^:]*/, '').replace(/\)$/, ''); hits.set(k + ' ' + at, (hits.get(k + ' ' + at) ?? 0) + 1); } d.set.call(this, v); } }); };
  trap('x', ['z']); trap('z', ['x']); trap('y', ['x', 'z']);
  game.toast = game.tell = () => {}; await game.load(game.theme.constructor, { seed }); const T = game.theme, I = game.interact; T.speak = () => {};
  for (let k = 0; k < 14; k++) { for (const t of I.things) if (t.enabled && t.kind !== 'item' && typeof t.set === 'function' && Number.isFinite(t.value)) { const v = t.value; try { t.set(v + .3); await 0; t.set(v); } catch {} } await wait(250); const n = T.next?.[0]; if (!n) break; for (let i = 0; i < 40 && !T.solved.has(n.id); i++) { T.solve(n.id, k % 2 === 0); await wait(30); } await wait(700); }
  return { hits: [...hits], solved: T.solved.size };
}, +seed);
r.hits.forEach(h => console.log('FAIL', ...h)); console.log(r.hits.length ? `FLIP FAILED ${r.hits.length}` : 'FLIP PASSED', room, r.solved, 'puzzles'); await b.close(); await srv.close(); process.exit(r.hits.length ? 1 : 0);
