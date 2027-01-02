// node test/aside.mjs [room ...] : solve each puzzle, then from every open room look all the way round, and back through each doorway with your back to it. Nothing may go wrong in any frame. (In January this froze the picture at the Palace's third doorway: a jewel had changed shape and had no measurements.)
import { serve, launch, open } from './lib.mjs'; import fs from 'node:fs';
const all = fs.readFileSync('src/rooms/index.js', 'utf8').match(/id: '(\w+)'/g).map(s => s.slice(5, -1)), pick = process.argv.slice(2).filter(a => all.includes(a)), srv = await serve(), b = await launch(); let bad = 0;
for (const room of pick.length ? pick : all) {
  const pg = await open(b, srv.url, `fresh&auto&seed=3&room=${room}`, { w: 120, h: 90 });
  const r = await pg.evaluate(() => {
    const T = game.theme; let views = 0; game.dismiss(); game.renderer.setAnimationLoop(null); T.speak = () => {}; game.finish = () => {}; game.toast = () => {}; const faults = new Map(), was = game.fault; game.fault = (w, e) => { const k = `${w}: ${e?.message ?? e}`; if (!faults.has(k)) faults.set(k, `${at}  ${String(e?.stack ?? '').split('\n').slice(1, 4).map(l => l.trim().replace(/https?:\S*\//, '')).join(' < ')}`); }; let at = '';
    const look = fresh => [...T.sections.keys()].reverse().forEach(i => { for (let k = 0; k < i; k++) if (!T.gates[k]) return; const s = T.maps?.[i]?.spawn ?? [0, 0]; const q = game.loco.nearest(s[0], s[1], 4) ?? s; for (let a = 0; a < 8; a++) { if (fresh) for (const s of T.sections) for (const m of s._parts ?? []) m.geometry.boundingBox = null; game.loco.place(q[0], q[1], a * Math.PI / 4); game.camera.rotation.set(0, a * Math.PI / 4, 0); game.camera.updateMatrixWorld(true); game.camera.getWorldPosition(game.eye); T.tick(.02); views++; } });
    at = 'at the start'; look(); for (const p of T.puzzles) { at = `after ${p.id}`; T.solve(p.id); for (let i = 0; i < 4; i++) T.tick(.02); look(); for (let i = 0; i < 200; i++) T.tick(.05); look(); }
    at = 'with every piece changed'; look(true); game.fault = was; return { views, faults: [...faults].map(([k, v]) => `${k} ${v}`) };
  }).catch(e => ({ views: 0, faults: ['could not do it: ' + e.message.slice(0, 300)] }));
  if (r.faults.length || !r.views) { bad++; console.log('FAIL', room); r.faults.slice(0, 6).forEach(f => console.log('    ', f.slice(0, 400))); } else console.log('ok  ', room, r.views, 'views'); await pg.close();
}
await b.close(); await srv.close(); console.log(bad ? `ASIDE FAILED ${bad}` : 'ASIDE PASSED'); process.exit(bad ? 1 : 0);
