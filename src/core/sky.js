import * as THREE from 'three';
/** Painted views outside windows run out somewhere. These carry them on, so there's no edge to find however you lean: every view melts into a plain colour at its top (and its bottom), and that colour goes on from there.
 *  All of it stays in the view's own mesh, so it costs no more to draw. These pictures have their top at v = 0. */
const first = n => { let m = null; n.traverse(o => { if (!m && o.isMesh) m = o; }); return m; }, rgb = c => `vec3(${new THREE.Color(c).toArray().map(x => x.toFixed(5)).join(', ')})`;
/** Melt the top of a picture into `high` and the bottom into `low` (either can be left out). */
function melt(m, high, low, by, v0 = 0, v1 = 1) {
  const M = m.material, was = M.onBeforeCompile, key = M.customProgramCacheKey?.() ?? ''; if (M.userData.melted) return; M.userData.melted = true; const edge = (c, v) => c === null ? '' : `diffuseColor.rgb = mix(${rgb(c)}, diffuseColor.rgb, smoothstep(.004, ${by.toFixed(3)}, ${v}));`, add = edge(high, `vMapUv.y - ${v0.toFixed(4)}`) + edge(low, `${v1.toFixed(4)} - vMapUv.y`);
  M.onBeforeCompile = (s, r) => { s.fragmentShader = s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n/*melt*/'); was?.call(M, s, r); s.fragmentShader = s.fragmentShader.replace('/*melt*/', add); }; M.customProgramCacheKey = () => key + add; M.needsUpdate = true;
}
const swap = (m, pos, uv, ix) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeBoundingBox(); g.computeBoundingSphere(); m.geometry.dispose(); m.geometry = g; m.material.side = THREE.DoubleSide; return m; };
/** For a flat view: on round both sides in mirror image, over the top and underneath.
 *  toward: somewhere on the side you look from. side, up, down: how far it goes on for, as a share of the picture's width and height. */
export function wrapRound(node, toward, { side = .9, up = 1.1, down = 0, bend = .55, arch = .8, high = 0x000000, low = null, by = .12 } = {}) {
  const m = first(node); m.updateWorldMatrix(true, false); const P = m.geometry.attributes.position, U = m.geometry.attributes.uv, at = {}, v = i => new THREE.Vector3().fromBufferAttribute(P, i); for (let i = 0; i < U.count; i++) at[`${Math.round(U.getX(i))}${Math.round(U.getY(i))}`] ??= v(i);
  const o = at['01'], X = at['11'].clone().sub(o), Y = at['00'].clone().sub(o), w = X.length(), h = Y.length(); X.normalize(); Y.normalize(); const N = X.clone().cross(Y).normalize(), c = m.worldToLocal(toward.clone()).sub(o); if (c.dot(N) < 0) N.negate();
  const curl = (d, r, most = Math.PI * .62) => { const a = Math.min(d / r, most), more = Math.max(0, d - r * most); return [r * Math.sin(a) + more * Math.cos(a), r * (1 - Math.cos(a)) + more * Math.sin(a)]; };      // how far along, and how far back towards you
  const S = [0, 1], V = [0, 1]; for (let i = 1; i <= 14; i++) S.push(-i / 14 * side, 1 + i / 14 * side); for (let i = 1; i <= 12; i++) { V.push(1 + i / 12 * up); if (down) V.push(-i / 12 * down); } S.sort((a, b) => a - b); V.sort((a, b) => a - b); const pos = [], uv = [], ix = [], n = S.length;
  for (const t of V) for (const s of S) { const [x, nx] = s < 0 ? (([a, b]) => [-a, b])(curl(-s * w, w * bend)) : s > 1 ? (([a, b]) => [w + a, b])(curl((s - 1) * w, w * bend)) : [s * w, 0], [y, ny] = t > 1 ? (([a, b]) => [h + a, b])(curl((t - 1) * h, h * arch)) : t < 0 ? (([a, b]) => [-a, b])(curl(-t * h, h * .35, Math.PI / 2)) : [t * h, 0]; const q = o.clone().addScaledVector(X, x).addScaledVector(Y, y).addScaledVector(N, nx + ny); pos.push(q.x, q.y, q.z); const k = ((s % 2) + 2) % 2; uv.push(k > 1 ? 2 - k : k, 1 - Math.min(.998, Math.max(.002, t))); }
  for (let j = 0; j < V.length - 1; j++) for (let i = 0; i < n - 1; i++) { const a = j * n + i; ix.push(a, a + 1, a + n + 1, a, a + n + 1, a + n); }
  if (down) { const k = pos.length / 3; for (const [x, n] of [[-w, -w], [2 * w, -w], [2 * w, 2 * w], [-w, 2 * w]]) { const q = o.clone().addScaledVector(X, x).addScaledVector(Y, -h * .352).addScaledVector(N, n); pos.push(q.x, q.y, q.z); uv.push(.5, .999); } ix.push(k, k + 1, k + 2, k, k + 2, k + 3); }      // and plain dark ground a long way under it all
  melt(m, high, low, by); return swap(m, pos, uv, ix);
}
/** For a view on a round wall or a dome: close it over at the top, and underneath. rise, sink: how much further up and down the middle of the lid is, in metres. round: go the whole way round, even where the view doesn't. */
export function capRound(node, { high = null, low = null, by = .10, rise = 6, sink = 4, round = true, on = 0 } = {}) {
  const m = first(node); m.updateWorldMatrix(true, false); const inv = m.matrixWorld.clone().invert(), g = m.geometry, P = g.attributes.position, U = g.attributes.uv, pos = [], uv = [], ix = g.index ? [...g.index.array] : [...Array(P.count).keys()], q = new THREE.Vector3(); for (let i = 0; i < P.count; i++) { q.fromBufferAttribute(P, i); pos.push(q.x, q.y, q.z); uv.push(U.getX(i), U.getY(i)); }
  let U0 = 9, U1 = -9, V0 = 9, V1 = -9; for (let i = 0; i < U.count; i++) { U0 = Math.min(U0, U.getX(i)); U1 = Math.max(U1, U.getX(i)); V0 = Math.min(V0, U.getY(i)); V1 = Math.max(V1, U.getY(i)); }
  const rimOf = edge => { const L = []; for (let i = 0; i < P.count; i++) if (Math.abs(U.getY(i) - edge) < .003) L.push([U.getX(i), m.localToWorld(new THREE.Vector3().fromBufferAttribute(P, i))]); L.sort((a, b) => a[0] - b[0]); const rim = L.map(a => a[1]).filter((p, i, A) => !i || p.distanceTo(A[i - 1]) > 1e-3); if (rim.length < 3) throw new Error(`${node.name}: no rim at ${edge}`); return rim; };
  const middle = rim => { const [A, M, B] = [rim[0], rim[rim.length >> 1], rim[rim.length - 1 - (rim[0].distanceTo(rim[rim.length - 1]) < .01 ? rim.length >> 2 : 0)]], D = 2 * (A.x * (M.z - B.z) + M.x * (B.z - A.z) + B.x * (A.z - M.z)), sq = p => p.x * p.x + p.z * p.z; return [(sq(A) * (M.z - B.z) + sq(M) * (B.z - A.z) + sq(B) * (A.z - M.z)) / D, (sq(A) * (B.x - M.x) + sq(M) * (A.x - B.x) + sq(B) * (M.x - A.x)) / D]; };      // the middle of the circle it's part of
  if (on) {      // carry it on past both ends, in mirror image, for this share of its width
    const ends = [U0, U1].map(s => { const L = []; for (let i = 0; i < P.count; i++) if (Math.abs(U.getX(i) - s) < .003) L.push(m.localToWorld(new THREE.Vector3().fromBufferAttribute(P, i))); return L.reduce((b, p) => p.y > b.y ? p : b); }), c = middle(rimOf(V0)), n0 = ix.length;
    for (const [k, s] of [U0, U1].entries()) {
      let hinge = ends[k], far = ends[1 - k], from = 0, to = n0, u = s;
      for (let turn = 1; turn <= Math.max(1, Math.ceil(on)); turn++) {      // more than 1: the whole picture over again, and again
        const ax = hinge.x - c[0], az = hinge.z - c[1], l = ax * ax + az * az, seen = new Map(), flip = (p, o) => { const dx = p.x - c[0], dz = p.z - c[1], f = 2 * (dx * ax + dz * az) / l; return p.set(c[0] + (f * ax - dx) * o, p.y, c[1] + (f * az - dz) * o); };
        const edge = u; const put = i => { if (Math.abs(uv[i * 2] - edge) < 2e-3 * (U1 - U0)) return i; /* the two halves share their join, so there's no crack */ if (!seen.has(i)) { m.localToWorld(q.fromArray(pos, i * 3)); flip(q, turn > 1 ? 1 : 1 + .012 * Math.min(1, Math.abs(uv[i * 2] - s) / (U1 - U0) / .03)).applyMatrix4(inv); /* a touch further out, so it never fights with a neighbour */ pos.push(q.x, q.y, q.z); uv.push(uv[i * 2], uv[i * 2 + 1]); seen.set(i, pos.length / 3 - 1); } return seen.get(i); };
        const start = ix.length, share = Math.min(1, on - turn + 1) * (U1 - U0); for (let j = from; j < to; j += 3) { const T = [ix[j], ix[j + 1], ix[j + 2]]; if (T.every(i => Math.abs(uv[i * 2] - u) <= share + 1e-6)) ix.push(...T.map(put)); } from = start; to = ix.length; const old = hinge; hinge = flip(far.clone(), 1); far = old; u = u === U0 ? U1 : U0;
      }
    }
  }
  const lid = (edge, lift) => {
    const rim = rimOf(edge), [cx, cz] = middle(rim);
    const a0 = Math.atan2(rim[0].z - cz, rim[0].x - cx), e = rim[rim.length - 1], r = Math.hypot(rim[0].x - cx, rim[0].z - cz); if (round && e.distanceTo(rim[0]) > .05) { const way = Math.sign(Math.sin(Math.atan2(rim[1].z - cz, rim[1].x - cx) - a0)), a1 = Math.atan2(e.z - cz, e.x - cx); let gap = ((a0 - a1) * way % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2); const n = Math.ceil(gap / .15); for (let i = 1; i <= n; i++) { const a = a1 + way * gap * i / n; rim.push(new THREE.Vector3(cx + r * Math.cos(a), rim[0].y, cz + r * Math.sin(a))); } }
    let last = -1; for (const [k, up] of [[1.015, 0], [1, 0], [.8, .36], [.45, .8], [0, 1]]) { const here = pos.length / 3; for (const p of rim) { q.set(cx + (p.x - cx) * k, p.y + lift * up, cz + (p.z - cz) * k).applyMatrix4(inv); pos.push(q.x, q.y, q.z); uv.push((U0 + U1) / 2, edge === V1 ? V1 - .0015 : V0 + .0015); } if (last >= 0) for (let i = 0; i < rim.length - 1; i++) ix.push(last + i, last + i + 1, here + i + 1, last + i, here + i + 1, here + i); last = here; }
  };
  if (high !== null) lid(V0, rise); if (low !== null) lid(V1, -sink); melt(m, high, low, by, V0, V1); return swap(m, pos, uv, ix);
}
/** For a flat piece of sky over a hole in the roof: more of the same all round it, in mirror image, `n` deep. */
export function tile(node, n = 1) {
  const m = first(node), P = m.geometry.attributes.position, U = m.geometry.attributes.uv; m.geometry.computeBoundingBox(); const B = m.geometry.boundingBox, s = B.getSize(new THREE.Vector3()), flat = s.x < s.y ? (s.x < s.z ? 0 : 2) : s.y < s.z ? 1 : 2, [a, b] = [0, 1, 2].filter(k => k !== flat), c = B.getCenter(new THREE.Vector3()).toArray(), L = s.toArray(), pos = [], uv = [], ix = [], src = m.geometry.index?.array ?? [...Array(P.count).keys()], pp = P.array.length === P.count * 3 && !P.normalized ? i => [P.array[i * 3], P.array[i * 3 + 1], P.array[i * 3 + 2]] : i => [P.getX(i), P.getY(i), P.getZ(i)];
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) { const at = pos.length / 3; for (let k = 0; k < P.count; k++) { const p = pp(k); p[a] = c[a] + (i % 2 ? -1 : 1) * (p[a] - c[a]) + i * L[a]; p[b] = c[b] + (j % 2 ? -1 : 1) * (p[b] - c[b]) + j * L[b]; pos.push(...p); uv.push(U.getX(k), U.getY(k)); } for (const k of src) ix.push(at + k); }
  return swap(m, pos, uv, ix);
}
/** Every view that needs it, by room. The colours are the ones at the edge of each painting. */
const at = (x, z) => new THREE.Vector3(x, 1.6, z), CARRY = {
  mansion_study: { sky: s => wrapRound(s, at(0, 0), { high: 0x1c2440, low: 0x1c1c24, side: 1.3, down: .8 }) },
  mansion_tower: { dawn: s => wrapRound(s, at(-14.7, 0), { high: 0x7088b4, low: 0x46313b, side: 1.3, up: 2.2, down: 1.3, by: .24 }) },
  temple_court: { sky: s => tile(s) }, temple_sun: { sky: s => tile(s) },
  temple_sanctum: { sunset: s => wrapRound(s, at(-17, 0), { high: 0x9c8190, low: 0x241926, side: 1.6, up: 2.4, down: 1.2, by: .32 }) },
  wizard_tower: { dawn: s => wrapRound(s, at(-15, 0), { high: 0x7088b4, low: 0x46313b, side: .6, down: .8 }) },
  palace_court: { garden: s => capRound(s, { high: 0x1c1949, low: 0x324242, rise: 5, sink: 1, round: false }) },
  palace_pavilion: { sky: s => capRound(s, { high: 0x050718 }) },
  museum_vault: { dawn: s => capRound(s, { high: 0x3c5d96, on: .3, by: .24 }) },
  galleon_hold: { moonsky: s => tile(s) },
  galleon_cabin: { nightview: s => capRound(s, { high: 0x0a0e26, low: 0x142143 }), dawnview: s => capRound(s, { high: 0x4871b0, low: 0x9c90ac, by: .28 }) },
  train_dining: { nightview: s => capRound(s, { high: 0x080d23 }) },
  train_cab: { nightview: s => capRound(s, { high: 0x080d23, low: 0x5f78af }), dawnview: s => capRound(s, { high: 0x4366a7, low: 0xd0b4c8, by: .22 }) },
  apartment_lounge: { nightview: s => capRound(s, { high: 0x05081a, low: 0x282832 }) },
  apartment_kitchen: { nightview: s => capRound(s, { high: 0x05081a, low: 0x282832 }) },
  apartment_dressing: { nightview: s => capRound(s, { high: 0x05081a, low: 0x282832 }), partyview: s => capRound(s, { high: 0x05081b, low: 0x292a34 }) },
  pharaoh_king: { desertview: s => capRound(s, { high: 0x426aad, low: 0x937058, on: .3, by: .26 }) },
  giant_sill: { garden: s => capRound(s, { on: .15 }) },
  airship_bridge: { sky_port: s => capRound(s, { on: 2.5 }), sky_star: s => capRound(s, { on: 2.5 }) },
  west_office: { sky_office: s => capRound(s, { high: 0x476795, low: 0xb9785a, rise: 10, sink: 0, by: .08, on: .3 }) },
  west_vault: { sky_west: s => capRound(s, { high: 0x476695, rise: 10 }) },
  viking_hall: { stars: s => tile(s) },
  viking_dock: { sky_west: s => capRound(s, { high: 0x473b69, by: .16, rise: 7 }) },
  atlantis_hall: { seaoutside: s => capRound(s, { high: 0x70d3df, rise: 3, round: false }) },
  santa_shop: { sky_shop: s => capRound(s, { high: 0x172b6b, rise: 12, on: .3 }) },
  candy_garden: { sky_north: s => capRound(s, { on: .12 }), sky_south: s => capRound(s, { on: .12 }) },
  dino_hall: { vista: s => capRound(s, { high: 0x657c72, rise: 2 }) },
};
export function carryOn(section) { for (const [n, f] of Object.entries(CARRY[section.name] ?? {})) if (section.nodes[n]) f(section.nodes[n]); }
