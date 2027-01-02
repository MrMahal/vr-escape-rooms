// node test/inway.mjs [room ...] : is any piece of one room standing inside another room, or across an open doorway between them? Looks at the real shapes, triangle by triangle, with every door open and every puzzle done,
// from each room in turn (rooms hide some things when you leave them). A painted sky that runs on round through the room next door is the sort of thing it's for.
import { serve, launch, open } from './lib.mjs'; import fs from 'node:fs';
const all = fs.readFileSync('src/rooms/index.js', 'utf8').match(/id: '(\w+)'/g).map(s => s.slice(5, -1)), rooms = process.argv.slice(2).length ? process.argv.slice(2) : all; let bad = 0;
/** Looked at, and nothing's wrong. */ const FINE = [/^samurai_tower "flat".*at -11\.84,/ /* the gold ring halfway through its moon gate */, / at 0,0?\.31,0 / /* candle flames: the shader puts them where they belong, so their shapes all sit at the middle of the world */];
const srv = await serve(), b = await launch();
for (const room of rooms) {
  const pg = await open(b, srv.url, `fresh&auto&seed=3&room=${room}`, { w: 120, h: 90 });
  const out = await pg.evaluate(async () => {
    const T = game.theme; game.dismiss(); T.puzzles.forEach(p => T.solve(p.id, true)); await new Promise(q => setTimeout(q, 1500)); game.renderer.setAnimationLoop(null); for (let i = 0; i < 60; i++) T.tick(.05);
    const maps = T.maps?.[0]?.zones ? T.maps : [T.studyMap, T.workshopMap, T.towerMap], P = T.portals, found = new Map(), fl = game.loco.floorY ?? 0;
    // where people's heads and bodies can be in each room, and in each doorway
    const boxes = []; maps.forEach((m, j) => { const lo = P[j]?.[0].x, hi = P[j - 1]?.[0].x; for (const z of m.zones) { const x0 = Math.max(z[0], lo === undefined ? -99 : lo + .05), x1 = Math.min(z[1], hi === undefined ? 99 : hi - .05); if (x1 > x0) boxes.push({ j, b: new THREE.Box3(new THREE.Vector3(x0, fl + .25, z[2]), new THREE.Vector3(x1, fl + 2.05, z[3])) }); } });
    P.forEach((g, d) => { const z = g.map(v => v.z), x = g[0].x; boxes.push({ j: d, door: d, b: new THREE.Box3(new THREE.Vector3(x - .5, fl + .25, Math.min(...z) + .12), new THREE.Vector3(x + .5, fl + Math.max(...g.map(v => v.y)) - .25, Math.max(...z) - .12)) }); });
    const tri = [0, 1, 2].map(() => new THREE.Vector3()), tb = new THREE.Box3(), mb = new THREE.Box3(), t3 = new THREE.Triangle();
    for (let i = 0; i < T.sections.length; i++) {
      T.enter(i); game.scene.updateMatrixWorld(true); const own = m => { for (let o = m; o; o = o.parent) if (!o.visible) return false; return true; };
      T.sections.forEach((S, k) => { const L = []; for (const root of [S.group, (T.view ?? T.views)?.[k]]) root?.traverse(o => { if (o.isMesh && !o.isInstancedMesh && o.geometry.attributes.position && own(o)) L.push(o); });
        for (const m of L) { const g = m.geometry, A = g.attributes.position, ix = g.index, n = ix ? ix.count : A.count; if (!g.boundingBox) g.computeBoundingBox(); mb.copy(g.boundingBox).applyMatrix4(m.matrixWorld);
          for (const q of boxes) { if (q.door === undefined ? q.j === k : q.door === k || q.door === k - 1 ? !m.material.isMeshBasicMaterial || mb.getSize(tri[0]).length() < 4 : false) continue; if (!mb.intersectsBox(q.b)) continue; let hit = 0, at = null;
            for (let t = 0; t < n; t += 3) { for (let c = 0; c < 3; c++) tri[c].fromBufferAttribute(A, ix ? ix.getX(t + c) : t + c).applyMatrix4(m.matrixWorld); tb.setFromPoints(tri); if (!tb.intersectsBox(q.b)) continue; t3.set(...tri); if (q.b.intersectsTriangle(t3)) { hit++; at ??= tb.clone().intersect(q.b).getCenter(new THREE.Vector3()).toArray().map(v => +v.toFixed(2)); } }
            const clip = (m.material.clippingPlanes ?? []).length || m.userData.boxed; if (hit && !clip) { let nm = m; while (nm && !nm.name) nm = nm.parent; const key = `${S.name} "${nm?.name}" (${m.material.name || m.material.type}) is in ${q.door === undefined ? 'room ' + (q.j + 1) : 'doorway ' + (q.door + 1)}`; const f = found.get(key) ?? { from: [], at, hit }; f.from.push(i + 1); found.set(key, f); } } } });
    } return [...found].map(([k, f]) => `${k}, seen from room ${[...new Set(f.from)].join(', ')}, at ${f.at} (${f.hit} pieces)`);
  }).catch(e => ['could not look: ' + e.message.slice(0, 200)]);
  const look = out.filter(o => !FINE.some(f => f.test(o))); if (look.length) { bad++; look.forEach(o => console.log('LOOK', o)); } else console.log('ok  ', room); await pg.close();
}
await b.close(); await srv.close(); process.exit(bad ? 1 : 0);
