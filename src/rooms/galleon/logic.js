// Puzzle maths for the Pirate Galleon. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
/** Shortest way from `s` to somewhere `done` likes. moves(state) gives [name, next] pairs. Returns the list of names, or null. */
function search(s, done, moves, key = JSON.stringify, limit = 60000) {
  if (done(s)) return []; const seen = new Map([[key(s), null]]); let Q = [s];
  while (Q.length && seen.size < limit) { const N = []; for (const c of Q) for (const [m, n] of moves(c)) { const k = key(n); if (seen.has(k)) continue; seen.set(k, [key(c), m]); if (done(n)) { const P = []; for (let q = k; seen.get(q); q = seen.get(q)[0]) P.unshift(seen.get(q)[1]); return P; } N.push(n); } Q = N; } return null;
}

// ---- the sea chest. A key is five teeth, each 0 (missing) to 3 long, and a shape of handle.
export const BOWS = ['ring', 'heart', 'clover', 'diamond'];
export function makeKeys(R, level) {
  const n = { easy: 5, medium: 7, hard: 9 }[level], teeth = { easy: 3, medium: 4, hard: 5 }[level]; const one = () => range(teeth).map(() => R.int(4)); const fine = c => c.filter(v => v).length >= teeth - 1 && new Set(c).size > 1 && c[0] !== 0;
  for (let t = 0; t < 9999; t++) {
    const c = one(); if (!fine(c)) continue; const back = [...c].reverse(); if (level === 'hard' && same(c, back)) continue; const L = [c]; if (level === 'hard' && back[0]) L.push(back);
    for (let k = 0; k < 400 && L.length < n; k++) { const d = [...c]; for (const i of R.shuffle(range(teeth)).slice(0, level === 'easy' ? 2 : 1 + R.int(2))) d[i] = (d[i] + 1 + R.int(3)) % 4; if (fine(d) && !L.some(q => same(q, d)) && (level !== 'easy' || L.every(q => d.reduce((s, v, i) => s + Math.abs(v - q[i]), 0) > 1))) L.push(d); }
    if (L.length < n) continue; const o = R.shuffle(range(n)); return { n, teeth, keys: o.map(i => ({ cut: L[i], bow: R.int(4) })), sol: o.indexOf(0) };
  } throw new Error('no keys');
}

// ---- the cook's grog. Two jugs, a tap, a drain. State is [pints in the small jug, pints in the big one].
export const POUR = ['fill the small jug', 'fill the big jug', 'empty the small jug', 'empty the big jug', 'pour the small jug into the big one', 'pour the big jug into the small one'];
export function pour(G, s, m) { const [a, b] = s, [A, B] = G.size; const up = Math.min(a, B - b), dn = Math.min(b, A - a); return [[A, b], [a, B], [0, b], [a, 0], [a - up, b + up], [a + dn, b - dn]][m]; }
export const pours = (G, s) => search(s, q => q.includes(G.goal), q => range(6).map(m => [m, pour(G, q, m)]));
export function makeGrog(R, level) {
  const P = { easy: [[2, 5], [3, 5], [3, 4], [2, 7]], medium: [[3, 5], [4, 7], [3, 8], [5, 7], [4, 9]], hard: [[5, 7], [5, 8], [4, 9], [7, 9], [5, 9]] }[level], [lo, hi] = { easy: [2, 4], medium: [5, 7], hard: [8, 11] }[level]; const L = [];
  for (const size of P) for (let goal = 1; goal < size[1]; goal++) if (goal !== size[0]) { const G = { size, goal }, k = pours(G, [0, 0])?.length; if (k >= lo && k <= hi) L.push({ ...G, best: k }); } return R.pick(L);
}

// ---- cannonballs on a board of gates. Row r has r+1 gates; each points left (0) or right (1) and flips when a ball has gone past.
export const COLOURS = ['red', 'blue', 'yellow', 'green'];
export const gateAt = (r, c) => r * (r + 1) / 2 + c;
export function roll(B, bits) { const s = [...bits], out = [], paths = []; for (let k = 0; k < B.balls.length; k++) { let c = 0; const P = []; for (let r = 0; r < B.rows; r++) { const g = gateAt(r, c); P.push([g, s[g]]); c += s[g]; s[g] ^= 1; } out.push(c); paths.push(P); } return { out, paths, bits: s }; }
export const chuteGood = (B, bits) => roll(B, bits).out.every((c, k) => c === B.home[B.balls[k]]);
const bitsOf = (v, n) => range(n).map(i => v >> i & 1);
/** Every setting of the gates that sends all the balls home, nearest to `from` first. */
export const chuteAll = (B, from) => range(1 << B.n).map(v => bitsOf(v, B.n)).filter(b => chuteGood(B, b)).sort((a, b) => a.filter((v, i) => v !== from[i]).length - b.filter((v, i) => v !== from[i]).length);
export function makeChute(R, level) {
  const [rows, balls, most] = { easy: [2, 3, 4], medium: [3, 3, 12], hard: [3, 5, 4] }[level], n = rows * (rows + 1) / 2;
  for (let t = 0; t < 20000; t++) {
    const cols = R.shuffle([0, 1, 2, 3]).slice(0, rows + 1), home = {}; cols.forEach((c, i) => { home[c] = i; }); const B = { rows, n, home, buckets: cols, balls: Array(balls).fill(cols[0]) }; const goal = bitsOf(R.int(1 << n), n), out = roll(B, goal).out; B.balls = out.map(c => cols[c]); if (new Set(out).size < Math.min(3, balls)) continue;
    const sols = range(1 << n).map(v => bitsOf(v, n)).filter(b => chuteGood(B, b)); if (sols.length > most) continue; const start = bitsOf(R.int(1 << n), n); if (sols.some(s => s.filter((v, i) => v !== start[i]).length < 2)) continue; return { ...B, start };
  } throw new Error('no chute');
}

// ---- torn map. Pieces are cells of a grid with ragged edges; some have to be found first.
export const SPOTS = ['hammock', 'bucket', 'barrel', 'rope', 'cannon', 'lantern', 'crate', 'boot'];
export function makePieces(R, level) { const [cols, rows, lost] = { easy: [2, 2, 3], medium: [3, 2, 5], hard: [4, 2, 7] }[level]; const n = cols * rows, o = R.shuffle(range(n)), spots = R.shuffle(range(SPOTS.length)); return { cols, rows, n, at: o.map((_, i) => i < lost ? spots[i] : -1), ids: o }; }

// ---- the ship's log. Squares are [column from the left, row from the bottom].
export const DIRS = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west']; export const STEP = [[0, 1], [1, 1], [1, 0], [1, -1], [0, -1], [-1, -1], [-1, 0], [-1, 1]]; export const SIDE = 9;
export const square = ([x, y]) => 'ABCDEFGHI'[x] + (y + 1);
export function track(C) { const P = [[...C.start]]; for (const [d, n] of C.legs) { const [x, y] = P.at(-1); let q = [x + STEP[d][0] * n, y + STEP[d][1] * n]; P.push(q); if (C.drift !== null) { q = [q[0] + STEP[C.drift][0], q[1] + STEP[C.drift][1]]; P.push(q); } } return P; }
export function makeChart(R, level) {
  const [k, diag] = { easy: [3, false], medium: [5, true], hard: [5, true] }[level], ok = p => p.every(v => v >= 0 && v < SIDE);
  for (let t = 0; t < 99999; t++) {
    const C = { start: [R.int(SIDE), R.int(SIDE)], legs: [], drift: level === 'hard' ? R.pick([0, 2, 4, 6]) : null }; let last = -9; for (let i = 0; i < k; i++) { let d; do d = diag ? R.int(8) : R.int(4) * 2; while (d === last || (d + 4) % 8 === last); C.legs.push([d, 1 + R.int(diag ? 4 : 5)]); last = d; }
    if (diag && C.legs.filter(([d]) => d % 2).length < 2) continue; const P = track(C); if (!P.every(ok)) continue; const e = P.at(-1); if (P.slice(0, -1).some(q => Math.max(Math.abs(q[0] - e[0]), Math.abs(q[1] - e[1])) < 2 && C.drift === null || same(q, e))) continue; if (Math.max(Math.abs(e[0] - C.start[0]), Math.abs(e[1] - C.start[1])) < 3) continue;
    const naive = track({ ...C, drift: null }).at(-1); if (C.drift !== null && same(naive, e)) continue; return { ...C, end: e, cables: 4 + R.int(9) };
  } throw new Error('no chart');
}

// ---- the gunner's rules for loading, and the notch for the range
export const LOAD = ['powder', 'wad', 'ball', 'sock', 'cheese']; const SAY = { powder: 'the powder', wad: 'the wad', ball: 'the cannonball', sock: "Gus's lucky sock", cheese: 'the cheese' }; export const sayLoad = i => SAY[LOAD[i]];
const perms = a => a.length < 2 ? [a] : a.flatMap((v, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(p => [v, ...p])); const NTH = ['first', 'second', 'third', 'fourth', 'fifth'];
const RULES = { before: (o, a, b) => o.indexOf(a) < o.indexOf(b), next: (o, a, b) => o.indexOf(a) + 1 === o.indexOf(b), last: (o, a) => o.at(-1) === a, notfirst: (o, a) => o[0] !== a, nth: (o, a, n) => o[n] === a };
export const ruleOk = (o, [k, a, b]) => RULES[k](o, a, b); const big = s => s[0].toUpperCase() + s.slice(1);
export const ruleSay = ([k, a, b]) => big({ before: () => `${sayLoad(a)} goes in some time before ${sayLoad(b)}.`, next: () => `${sayLoad(a)} goes in straight before ${sayLoad(b)}.`, last: () => `${sayLoad(a)} goes in last.`, notfirst: () => `${sayLoad(a)} never goes in first.`, nth: () => `${sayLoad(a)} goes in ${NTH[b]}.` }[k]());
export function makeLoad(R, level) {
  const n = { easy: 3, medium: 4, hard: 5 }[level], all = perms(range(n)); for (let t = 0; t < 9999; t++) {
    const o = R.shuffle(range(n)); if (o.indexOf(0) > o.indexOf(1) || o.indexOf(0) > o.indexOf(2)) continue; /* powder before wad and ball, as any gunner will tell you */ if (level === 'easy') return { n, order: o, rules: o.map((a, i) => ['nth', a, i]) };
    const pool = R.shuffle([...range(n).flatMap(a => range(n).filter(b => a !== b).flatMap(b => [['before', a, b], ['next', a, b]])), ...range(n).flatMap(a => [['last', a], ['notfirst', a]])].filter(r => ruleOk(o, r))); let L = [], left = all; for (const r of pool) { const m = left.filter(q => ruleOk(q, r)); if (m.length < left.length) { L.push(r); left = m; } if (left.length === 1) break; }
    if (left.length > 1) continue; for (const r of [...L]) { const M = L.filter(q => q !== r); if (all.filter(q => M.every(x => ruleOk(q, x))).length === 1) L = M; } if (L.length < n - 1 || L.length > n || L.filter(r => r[0] === 'last' || r[0] === 'notfirst').length > 2) continue; return { n, order: o, rules: L };
  } throw new Error('no load');
}
/** A table of ranges and notches with the wanted range in it. Further always needs more height, but never by an even amount. */
export function makeRange(R, cables) { const lo = Math.max(3, cables - 1 - R.int(4)), rows = []; let notch = R.int(2) + 1; for (let i = 0; i < 6; i++) { rows.push([lo + i, notch]); notch += 1 + R.int(2); } return { rows, notch: rows.find(r => r[0] === cables)[1], max: 14 }; }

// ---- jumping pearls, on a five by five board without its corners. The state is a list of 25, true where there's a pearl.
export const HOLE = i => { const x = i % 5, y = i / 5 | 0; return !((x === 0 || x === 4) && (y === 0 || y === 4)); };
const D4 = [[1, 0], [-1, 0], [0, 1], [0, -1]], cell = (x, y) => x < 0 || y < 0 || x > 4 || y > 4 || !HOLE(y * 5 + x) ? -1 : y * 5 + x;
export const jumps = P => range(25).flatMap(i => P[i] ? D4.map(([a, b]) => [i, cell(i % 5 + a, (i / 5 | 0) + b), cell(i % 5 + 2 * a, (i / 5 | 0) + 2 * b)]).filter(([, m, t]) => m >= 0 && t >= 0 && P[m] && !P[t]) : []);
export const jump = (P, [i, m, t]) => P.map((v, k) => k === t ? 1 : k === i || k === m ? 0 : v); export const count = P => P.filter(Boolean).length;
export const pearlsDone = (L, P) => count(P) === 1 && (!L.middle || P[12]);
export const pearlPath = (L, P) => search(P, q => pearlsDone(L, q), q => jumps(q).map(j => [j, jump(q, j)]), q => q.map(v => v ? 1 : 0).join(''));
export function makePearls(R, level) {
  const n = { easy: 4, medium: 6, hard: 8 }[level], middle = level === 'hard';
  for (let t = 0; t < 20000; t++) {
    const P = Array(25).fill(0); P[middle ? 12 : R.pick(range(25).filter(HOLE))] = 1; let ok = true; for (let k = 1; k < n && ok; k++) { const U = range(25).flatMap(i => P[i] ? D4.map(([a, b]) => [i, cell(i % 5 + a, (i / 5 | 0) + b), cell(i % 5 + 2 * a, (i / 5 | 0) + 2 * b)]).filter(([, m, q]) => m >= 0 && q >= 0 && !P[m] && !P[q]) : []); if (!U.length) { ok = false; break; } const [i, m, q] = R.pick(U); P[i] = 0; P[m] = P[q] = 1; }
    if (!ok) continue; const L = { n, middle, start: P }, J = jumps(P); if (J.length < 2) continue; const good = J.filter(j => pearlPath(L, jump(P, j))).length; if (level !== 'easy' && good === J.length) continue; return L;
  } throw new Error('no pearls');
}

// ---- sand tray: every hole says how many steps away the treasure is, going along the squares and never slantwise
export function makeSand(R, level) { const n = { easy: 5, medium: 6, hard: 7 }[level]; return { n, at: R.int(n * n), holes: { easy: 99, medium: 6, hard: 4 }[level] }; }
export const steps = (S, a, b = S.at) => Math.abs(a % S.n - b % S.n) + Math.abs((a / S.n | 0) - (b / S.n | 0));
export const maybe = (S, dug) => range(S.n * S.n).filter(c => dug.every(d => steps(S, d) === steps(S, d, c)));
/** The square that leaves the fewest places it could be. */
export function bestDig(S, dug) { const L = maybe(S, dug); if (L.length < 3) return L[0]; let b = null, bs = 1e9; for (const c of range(S.n * S.n)) { if (dug.includes(c)) continue; const g = {}; for (const q of L) g[steps(S, c, q)] = (g[steps(S, c, q)] ?? 0) + 1; const w = Math.max(...Object.values(g)) - (L.includes(c) ? .5 : 0); if (w < bs) { bs = w; b = c; } } return b; }

// ---- the captain's map: landmarks that sit in line with each other, and the way round them
export const MARKS = ['Skull Rock', 'the Old Palm', 'the Wreck', 'Whale Bay', 'the Smoking Hill', 'the Fort']; export const MAPW = 7, MAPH = 5;
export function heading(a, b) { const dx = b[0] - a[0], dy = b[1] - a[1]; if (!dx && !dy || dx && dy && Math.abs(dx) !== Math.abs(dy)) return -1; return STEP.findIndex(([x, y]) => x === Math.sign(dx) && y === Math.sign(dy)); }
export function makeMap(R, level) {
  const k = { easy: 2, medium: 3, hard: 4 }[level], turn = level === 'hard' ? R.pick([2, 6]) : 0; // on hard the compass drawn on the map isn't straight, so north isn't up
  for (let t = 0; t < 99999; t++) {
    const at = R.shuffle(range(MAPW * MAPH)).slice(0, 6).map(c => [c % MAPW, c / MAPW | 0]); if (at.some((p, i) => at.some((q, j) => j < i && Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]) < 2)) || at.some(p => p[0] === MAPW - 1 && p[1] === MAPH - 1 || p[0] === 0 && p[1] === 0)) continue; const route = R.shuffle(range(6)).slice(0, k + 1), up = route.slice(1).map((m, i) => heading(at[route[i]], at[m]));
    if (up.includes(-1) || up.some((h, i) => i && h === up[i - 1]) || new Set(up).size < Math.min(k, 3)) continue; if (up.some((h, i) => at.some((q, m) => m !== route[i] && m !== route[i + 1] && heading(at[route[i]], q) === h && Math.hypot(q[0] - at[route[i]][0], q[1] - at[route[i]][1]) < Math.hypot(at[route[i + 1]][0] - at[route[i]][0], at[route[i + 1]][1] - at[route[i]][1])))) continue;
    return { at, route, turn, sol: up.map(h => (h + 8 - turn) % 8) };
  } throw new Error('no map');
}
