// Puzzle maths for the Museum Heist. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()];

// ---- broken vase: one smooth outline cut into rings. Every join is a different width, so only one order runs smooth.
export function makeVase(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level], gap = { easy: .012, medium: .010, hard: .0085 }[level], H = .40;
  for (let t = 0; t < 20000; t++) {
    const kb = .28 + R() * .22, belly = .104 + R() * .016, foot = .050 + R() * .008, neck = .040 + R() * .008, lip = .062 + R() * .010, kn = .80 + R() * .06; const K = [[0, foot], [kb, belly], [kn, neck], [1, lip]];
    const r = u => { let i = 0; while (i < 2 && u > K[i + 1][0]) i++; const [a, p] = K[i], [b, q] = K[i + 1], k = Math.max(0, Math.min(1, (u - a) / (b - a))); return p + (q - p) * (.5 - .5 * Math.cos(Math.PI * k)); };
    const w = range(n).map(() => .75 + R() * .5), s = w.reduce((a, b) => a + b, 0); const cut = [0]; w.forEach(v => cut.push(cut.at(-1) + v / s)); cut[n] = 1; const J = cut.map(r); let ok = true; for (let a = 0; a <= n; a++) for (let b = 0; b < a; b++) if (Math.abs(J[a] - J[b]) < gap && !(b === 0 && a === n)) ok = false; if (!ok) continue;
    return { n, H, rings: range(n).map(i => ({ h: (cut[i + 1] - cut[i]) * H, out: range(9).map(k => r(cut[i] + (cut[i + 1] - cut[i]) * k / 8)) })) };
  } throw new Error('no vase');
}
/** How many joins in this order don't run smooth. */
export const lumps = (V, order) => order.reduce((t, a, i) => t + (i && Math.abs(V.rings[order[i - 1]].out[8] - V.rings[a].out[0]) > .004 ? 1 : 0), 0) + (order[0] !== 0 ? 1 : 0);

// ---- keypad
export const makeCode = (R, level) => R.shuffle(range(10)).slice(0, { easy: 3, medium: 4, hard: 5 }[level]);

// ---- the alphabet stone. Names in both scripts; the wanted name can be spelt from the letters in the examples.
export const GLYPHS = ['eye', 'cross with a loop', 'water', 'feather', 'sun', 'bird', 'beetle', 'snake', 'pyramid', 'flower'];
const NAMES = ['TETI', 'SETI', 'ISIS', 'PTAH', 'AMUN', 'HORUS', 'KHUFU', 'MENES', 'RAMSES', 'OSIRIS', 'NARMER', 'SNEFRU', 'HATHOR', 'THOTH', 'ANUBIS', 'MERIT', 'TIYE', 'UNAS', 'SENET', 'TAHARQA', 'MEMPHIS', 'ATEN', 'APRIES', 'NEFER', 'PIYE', 'THEBES', 'SESHAT', 'HAPI'];
const set = s => new Set(s);
export function makeName(R, level) {
  const [lo, hi, k] = { easy: [4, 5, 0], medium: [5, 6, 2], hard: [6, 7, 3] }[level];
  for (let t = 0; t < 50000; t++) {
    const name = R.pick(NAMES.filter(n => n.length >= lo && n.length <= hi)), L = [...set(name)]; const others = R.shuffle(NAMES.filter(n => n !== name)); let ex = []; if (k) { ex = others.slice(0, k); const U = set(ex.join('')); if (L.some(c => !U.has(c)) || U.size > 10 || ex.some(e => !L.some(c => e.includes(c)))) continue; if (ex.some((e, i) => { const V = set(ex.filter((_, j) => j !== i).join('')); return L.every(c => V.has(c)); })) continue; }
    const letters = k ? [...set(ex.join(''))] : [...L]; if (!k) { const pool = R.shuffle([...'AEINRSTUMHPKO'].filter(c => !letters.includes(c))); while (letters.length < 8) letters.push(pool.pop()); } if (letters.length > 10) continue; const g = R.shuffle(range(10)), map = {}; letters.sort().forEach((c, i) => { map[c] = g[i]; }); return { name, ex, letters, map, sol: [...name].map(c => map[c]) };
  } throw new Error('no name');
}

// ---- stepped pyramid. pos[i] is the stand block i is on; block 0 is the smallest. Everything ends on stand `goal`.
export const tops = P => [0, 1, 2].map(s => { const i = P.findIndex(v => v === s); return i; });
export const legal = (P, i, s) => tops(P)[P[i]] === i && s !== P[i] && !P.some((v, j) => j < i && v === s);
export function nextMove(P, goal) { let g = goal, m = null; for (let i = P.length - 1; i >= 0; i--) { if (P[i] !== g) { m = [i, g]; g = 3 - P[i] - g; } } return m; }
export const movesLeft = (P, goal) => { const Q = [...P]; let k = 0; for (let m; (m = nextMove(Q, goal)); k++) Q[m[0]] = m[1]; return k; };
export function makePyramid(R, level) { const n = { easy: 3, medium: 4, hard: 5 }[level]; if (level !== 'hard') { const goal = R.pick([0, 2]); return { n, goal, pos: Array(n).fill(2 - goal) }; } for (;;) { const goal = R.pick([0, 2]), pos = range(n).map(() => R.int(3)), k = movesLeft(pos, goal); if (k >= 15 && k <= 21) return { n, goal, pos }; } }

// ---- stone maze. open[c] is a set of neighbours. The scarab has to pass over every gem, then reach the sun.
export function makeMaze(R, level) {
  const [n, gems] = { easy: [6, 1], medium: [8, 2], hard: [9, 3] }[level]; const nb = c => { const x = c % n, y = c / n | 0; return [x && c - 1, x < n - 1 && c + 1, y && c - n, y < n - 1 && c + n].filter((v, i) => v !== false && !(v === 0 && ((i === 0 && !x) || (i === 2 && !y)))); };
  for (let t = 0; t < 999; t++) {
    const open = range(n * n).map(() => []), seen = new Set([0]), S = [0]; while (S.length) { const c = S.at(-1), L = nb(c).filter(v => !seen.has(v)); if (!L.length) { S.pop(); continue; } const v = R.pick(L); open[c].push(v); open[v].push(c); seen.add(v); S.push(v); }
    // a few extra openings on hard, so it isn't one long corridor
    const M = { n, open, start: n * (n - 1) + (n >> 1), goal: (n >> 1), gems: [] }; const ends = R.shuffle(range(n * n).filter(c => open[c].length === 1 && c !== M.start && c !== M.goal)); if (ends.length < gems + 1) continue; const L = trail(M, M.start, M.goal).length; if (L < n * 1.6) continue; M.gems = ends.slice(0, gems); if (M.gems.some(g => trail(M, M.start, g).length < n)) continue; let at = M.start, got = [], len = 0; while (at !== M.goal || got.length < gems) { const p = mazeNext(M, at, got); len += p.length - 1; p.forEach(c => { if (M.gems.includes(c) && !got.includes(c)) got.push(c); }); at = p.at(-1); } if (len > { easy: 32, medium: 62, hard: 92 }[level]) continue; return M;
  } throw new Error('no maze');
}
/** Cells from a to b, both ends included. */
export function trail(M, a, b) { const from = { [a]: -1 }; let Q = [a]; while (Q.length) { const N = []; for (const c of Q) { if (c === b) { const P = []; for (let k = b; k !== -1; k = from[k]) P.unshift(k); return P; } for (const v of M.open[c]) if (!(v in from)) { from[v] = c; N.push(v); } } Q = N; } return null; }
export const mazeNext = (M, at, got) => { const left = M.gems.filter(g => !got.includes(g)); const T = left.length ? left.sort((a, b) => trail(M, at, a).length - trail(M, at, b).length)[0] : M.goal; return trail(M, at, T); };

// ---- laser board: pegs in a grid of holes, beams between them. Fine when no two beams cross and none runs through a peg.
export const HOLES = [6, 4]; const HX = h => [h % HOLES[0], h / HOLES[0] | 0]; const cr = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
export function crossing(p, q, r, s) { const [a, b, c, d] = [p, q, r, s].map(HX); const o1 = cr(a, b, c), o2 = cr(a, b, d), o3 = cr(c, d, a), o4 = cr(c, d, b); if (o1 * o2 < 0 && o3 * o4 < 0) return true; const on = (u, v, w) => cr(u, v, w) === 0 && Math.min(u[0], v[0]) <= w[0] && w[0] <= Math.max(u[0], v[0]) && Math.min(u[1], v[1]) <= w[1] && w[1] <= Math.max(u[1], v[1]); const sh = p === r || p === s || q === r || q === s; if (sh) { const k = p === r || p === s ? p : q, u = k === p ? q : p, w = k === r ? s : r; return on(HX(k), HX(u), HX(w)) || on(HX(k), HX(w), HX(u)); } return on(a, b, c) || on(a, b, d) || on(c, d, a) || on(c, d, b); }
/** Which beams are in trouble, given the hole each peg is in. */
export function tangled(E, at) { const bad = new Set(); E.forEach(([a, b], i) => E.forEach(([c, d], j) => { if (j < i && crossing(at[a], at[b], at[c], at[d])) { bad.add(i); bad.add(j); } })); E.forEach(([a, b], i) => at.forEach((h, k) => { if (k !== a && k !== b) { const [u, v, w] = [at[a], at[b], h].map(HX); if (cr(u, v, w) === 0 && Math.min(u[0], v[0]) <= w[0] && w[0] <= Math.max(u[0], v[0]) && Math.min(u[1], v[1]) <= w[1] && w[1] <= Math.max(u[1], v[1])) bad.add(i); } })); return bad; }
export function makeLasers(R, level) {
  const [n, e, lo] = { easy: [5, 6, 3], medium: [6, 8, 5], hard: [8, 11, 7] }[level], N = HOLES[0] * HOLES[1];
  for (let t = 0; t < 20000; t++) {
    const sol = R.shuffle(range(N)).slice(0, n), E = []; for (const [a, b] of R.shuffle(range(n).flatMap(a => range(a).map(b => [a, b])))) { if (E.length === e) break; E.push([a, b]); if (tangled(E, sol).size) E.pop(); } if (E.length < e) continue; const deg = range(n).map(i => E.filter(q => q.includes(i)).length); if (deg.some(d => d < 2)) continue;
    for (let k = 0; k < 60; k++) { const at = R.shuffle(range(N)).slice(0, n); if (tangled(E, at).size >= lo && at.filter((h, i) => h === sol[i]).length === 0) return { n, E, sol, at }; }
  } throw new Error('no lasers');
}

// ---- safe
export const TICKS = 40;
export function makeSafe(R, level) { const k = level === 'easy' ? 2 : 3; for (;;) { const c = range(k).map(() => R.int(TICKS)); const far = (a, b) => { const d = Math.abs(a - b) % TICKS; return Math.min(d, TICKS - d); }; if (far(c[0], 0) < 7 || c.some((v, i) => i && far(v, c[i - 1]) < 7)) continue; return { code: c, near: { easy: 6, medium: 4, hard: 3 }[level] }; } }
/** How far the needle swings, 0 to 1, when the dial shows v and the next number is c. */
export const swing = (v, c, near) => { const d = Math.abs(v - c) % TICKS, k = Math.min(d, TICKS - d); return k === 0 ? 1 : k > near ? 0 : .72 * (1 - (k - .3) / (near + .7)); };

// ---- five moonstones, one real. Each has a glow, a weight and a coldness; the copies are each wrong somewhere.
export const GLOW = ['blue', 'green', 'violet', 'gold'];
export function makeGems(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level]; for (let t = 0; t < 9999; t++) {
    const real = { glow: R.int(4), weight: 42 + R.int(28), cold: 2 + R.int(3) }, G = [real]; const other = (a, k) => { const v = R.int(k - 1); return v >= a ? v + 1 : v; };
    for (let i = 1; i < n; i++) { const g = { ...real }, w = R.shuffle([0, 1, 2]).slice(0, i <= 3 ? 1 : 2); const forced = i <= 3 ? [i - 1] : w; for (const q of forced) { if (q === 0) g.glow = other(real.glow, 4); if (q === 1) g.weight = real.weight + R.pick([-9, -7, -5, 5, 7, 9]); if (q === 2) g.cold = 1 + other(real.cold - 1, 5); } G.push(g); }
    const key = g => `${g.glow},${g.weight},${g.cold}`; if (set(G.map(key)).size < n) continue; const order = R.shuffle(range(n)), gems = order.map(i => ({ ...G[i], glow: GLOW[G[i].glow] })), sol = order.indexOf(0);
    if (level !== 'hard') return { gems, sol, card: null }; const lo = real.weight - 2 - R.int(3), hi = real.weight + 2 + R.int(3); if (gems.filter(g => g.glow === GLOW[real.glow] && g.weight > lo && g.weight < hi && g.cold === real.cold).length !== 1) continue; return { gems, sol, card: { lo, hi } };
  } throw new Error('no gems');
}
