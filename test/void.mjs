// node test/void.mjs [room ...] : stands everywhere you can stand, looks every way, and counts anything you can see that's nothing at all:
// past the end of a painted sky, through a crack, under a floor. The empty world is painted bright pink for the test, so it can't hide as black.
// The engine hides what you can't see from where you stand, just as it does in play, so this also shows anything it hides that it shouldn't.
// SHOT=prefix saves the worst view of each section.
import { serve, launch, open } from './lib.mjs'; import fs from 'node:fs';
const all = fs.readFileSync('src/rooms/index.js', 'utf8').match(/id: '(\w+)'/g).map(s => s.slice(5, -1)), rooms = process.argv.slice(2).length ? process.argv.slice(2) : all; let bad = 0;
const fine = Object.fromEntries(fs.readFileSync('test/void.ok', 'utf8').split('\n').filter(Boolean).map(l => l.split(' ')).map(([a, n]) => [a, +n]));      // looked at and harmless, up to so many dots
const srv = await serve(), b = await launch();
for (const room of rooms) {
  const pg = await open(b, srv.url, `fresh&auto&seed=3&room=${room}`, { w: 200, h: 150 }), t0 = Date.now();
  const out = await pg.evaluate(async () => {
    const T = game.theme, r = game.renderer, N = 80; game.dismiss(); T.puzzles.forEach(p => T.solve(p.id, true)); await new Promise(q => setTimeout(q, 1500)); r.setAnimationLoop(null); game.speech.visible = false;
    const cam = game.camera.clone(false); cam.fov = 90; cam.aspect = 1; cam.near = .05; cam.updateProjectionMatrix(); game.scene.add(cam); const own = game.camera; game.camera = cam; cam.rotation.order = 'YXZ'; cam.layers.enableAll();
    const RT = new THREE.WebGLRenderTarget(N, N), px = new Uint8Array(N * N * 4), bg = game.scene.background, fog = game.scene.fog; game.scene.background = null; game.scene.fog = null; r.setClearColor(0xff00ff, 1); const res = [];
    const maps = T.maps?.[0]?.zones ? T.maps : [T.studyMap, T.workshopMap, T.towerMap], lean = .15;      // heads lean out a little further than feet can go
    const step = k => { if (k === T.current && !game.scene.background) return; game.scene.background = bg; T.enter(k); game.scene.background = null; };
    for (const [i, m] of maps.entries()) {
      step(i);
      const P = []; for (const q of m.zones) { const x0 = q[0] - lean, x1 = q[1] + lean, z0 = q[2] - lean, z1 = q[3] + lean; const nx = Math.max(2, Math.round((x1 - x0) / 1.7)), nz = Math.max(2, Math.round((z1 - z0) / 1.7)); for (let a = 0; a <= nx; a++) for (let c = 0; c <= nz; c++) { const x = x0 + (x1 - x0) * a / nx, z = z0 + (z1 - z0) * c / nz; if (!(m.blocks ?? []).some(([p, q, u, v]) => x > p + .02 && x < q - .02 && z > u + .02 && z < v - .02)) P.push([x, z]); } }
      let worst = { n: 0 }, spots = 0;
      for (const g of T.portals) for (const d of [-.5, -.3, -.1, .1, .3, .5]) { const x = g[0].x + d, mid = (g[0].z + g[1].z) / 2; if (T.sectionAt(x) === i) P.push([x, mid + (Math.abs(d) < .2 ? .2 : 0)]); }      // and stood right in the doorways
      for (const [k, [x, z]] of P.entries()) for (const e of k % 2 ? [1.25] : [1.78]) { let hit = 0; const k2 = T.sectionAt(x); step(k2); for (const [yaw, pitch] of [[0, .12], [Math.PI / 2, .12], [Math.PI, .12], [-Math.PI / 2, .12], [0, 1.45]]) { cam.position.set(x, e, z); cam.rotation.set(pitch, yaw, 0); cam.updateMatrixWorld(true); T.peek?.(cam.position, k2); r.setRenderTarget(RT); r.clear(); r.render(game.scene, cam); r.readRenderTargetPixels(RT, 0, 0, N, N, px); let n = 0, sx = 0, sy = 0; for (let q = 0; q < px.length; q += 4) if (px[q] > 225 && px[q + 1] < 40 && px[q + 2] > 225) { n++; sx += (q >> 2) % N; sy += (q >> 2) / N | 0; } hit += n; if (n > worst.n) worst = { n, x: +x.toFixed(2), z: +z.toFixed(2), e, yaw: +yaw.toFixed(2), pitch, at: [+(sx / n / N).toFixed(2), +(1 - sy / n / N).toFixed(2)] }; } if (hit > 3) spots++; await 0; }
      let pic = null; if (worst.n > 3) { const M = 360, R2 = new THREE.WebGLRenderTarget(M, M, { samples: 4 }), d = new Uint8Array(M * M * 4), c = document.createElement('canvas'); c.width = c.height = M; step(T.sectionAt(worst.x)); cam.position.set(worst.x, worst.e, worst.z); cam.rotation.set(worst.pitch, worst.yaw, 0); cam.updateMatrixWorld(true); T.peek?.(cam.position, T.current); r.setRenderTarget(R2); r.clear(); r.render(game.scene, cam); r.readRenderTargetPixels(R2, 0, 0, M, M, d); const g = c.getContext('2d'), im = g.createImageData(M, M); for (let y = 0; y < M; y++) for (let x = 0; x < M * 4; x++) im.data[(M - 1 - y) * M * 4 + x] = x % 4 === 3 ? 255 : 255 * (d[y * M * 4 + x] / 255) ** .45; g.putImageData(im, 0, 0); pic = c.toDataURL('image/png'); R2.dispose(); }
      res.push({ pic, art: T.sections[i].name, points: P.length, spots, worst });
    }
    r.setRenderTarget(null); game.scene.background = bg; game.scene.fog = fog; game.camera = own; return res;
  }).catch(e => [{ art: room, err: e.message.slice(0, 300) }]);
  for (const o of out) { if (o.pic && process.env.SHOT) fs.writeFileSync(`${process.env.SHOT}${o.art}.png`, Buffer.from(o.pic.split(',')[1], 'base64')); const ok = !o.err && o.worst.n <= Math.max(3, fine[o.art] ?? 0); if (!ok) bad++; console.log(ok ? 'ok  ' : 'LOOK', o.art, o.err ?? (ok ? `${o.points} places` : `${o.spots} of ${o.points} places see nothing at all. Worst: ${JSON.stringify(o.worst)}`)); }
  console.log(`     ${room} ${Math.round((Date.now() - t0) / 1000)}s`); await pg.close();
}
await b.close(); await srv.close(); process.exit(bad ? 1 : 0);
