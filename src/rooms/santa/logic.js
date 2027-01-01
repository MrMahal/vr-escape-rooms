// Puzzle maths for Santa's Workshop. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], sum = a => a.reduce((p, q) => p + q, 0), mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1)), pick = (R, a) => a[Math.floor(R() * a.length)];
const near = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; if (x) o.push(i - 1); if (x < w - 1) o.push(i + 1); if (y) o.push(i - w); if (y < h - 1) o.push(i + w); return o; };
export const round8 = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if ((a || b) && x + a >= 0 && x + a < w && y + b >= 0 && y + b < h) o.push((y + b) * w + x + a); return o; };
const orders = a => a.length < 2 ? [a] : a.flatMap((v, i) => orders([...a.slice(0, i), ...a.slice(i + 1)]).map(r => [v, ...r]));

// ---- cube: a flat card with six squares folds up into a box. Put the pictures where they'd have to be
/** The eleven ways to cut a box out flat, as [x, y] squares with y going down. */
export const NETS = ['.#..|####|.#..', '#...|####|#...', '#...|####|.#..', '#...|####|..#.', '#...|####|...#', '.#..|####|..#.', '##..|.###|.#..', '##..|.###|..#.', '##..|.###|...#', '###..|..###', '##..|.##.|..##'].map(s => s.split('|').flatMap((r, y) => [...r].flatMap((c, x) => c === '#' ? [[x, y]] : [])));
const neg = v => v.map(q => -q || 0), key = v => v.join();
/** Which way each square of the card faces once it's folded, printed side out. */
export function fold(net) {
  const at = new Map(net.map((c, i) => [key(c), i])), F = Array(net.length).fill(null); F[0] = { n: [0, 0, 1], r: [1, 0, 0], u: [0, 1, 0] }; const Q = [0];
  while (Q.length) { const i = Q.shift(), [x, y] = net[i], { n, r, u } = F[i]; for (const [dx, dy, f] of [[1, 0, { n: r, r: neg(n), u }], [-1, 0, { n: neg(r), r: n, u }], [0, -1, { n: u, r, u: neg(n) }], [0, 1, { n: neg(u), r, u: n }]]) { const j = at.get(key([x + dx, y + dy])); if (j !== undefined && !F[j]) { F[j] = f; Q.push(j); } } }
  return F;
}
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], AX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
/** The 24 ways to turn a box round, as where its x, y and z sides go. */
const TURNS = AX.flatMap(x => AX.filter(y => !dot(x, y)).map(y => [x, y, cross(x, y)])); const spin = (T, v) => [0, 1, 2].map(k => v[0] * T[0][k] + v[1] * T[1][k] + v[2] * T[2][k]);
/** Every filling-in of the card that folds into the same box and agrees with what was printed on it already. */
export function cards(r, fixed = r.given) { const F = fold(r.net).map(f => f.n), side = {}; F.forEach((n, i) => { side[key(n)] = r.sol[i]; }); const seen = new Set(), out = []; for (const T of TURNS) { const v = F.map(n => side[key(spin(T, n))]); if (fixed.every((g, i) => g === null || v[i] === g) && !seen.has(key(v))) { seen.add(key(v)); out.push(v); } } return out; }
export const folds = (r, v) => cards(r).some(s => s.every((q, i) => q === v[i]));
/** The right answer that needs the fewest changes from here. */
export const closest = (r, v) => cards(r).map(s => [s.filter((q, i) => v[i] !== null && v[i] !== q).length, s]).sort((a, b) => a[0] - b[0])[0][1];
export function makeCube(R, level) {
  const keep = { easy: 3, medium: 2, hard: 1 }[level];
  for (;;) { let net = pick(R, level === 'easy' ? NETS.slice(0, 6) : level === 'medium' ? NETS.slice(1, 9) : NETS.slice(6)).map(c => [...c]); if (R() < .5) net = net.map(([x, y]) => [-x, y]); if (R() < .5) net = net.map(([x, y]) => [x, -y]); if (R() < .4) net = net.map(([x, y]) => [y, x]); const x0 = Math.min(...net.map(c => c[0])), y0 = Math.min(...net.map(c => c[1])); net = net.map(([x, y]) => [x - x0, y - y0]).sort((a, b) => a[1] - b[1] || a[0] - b[0]);
    const sol = mix(R, range(6)), F = fold(net).map(f => f.n), g = mix(R, range(6)).slice(0, keep), r = { net, sol, given: range(6).map(i => g.includes(i) ? sol[i] : null) }; if (keep > 1 && dot(F[g[0]], F[g[1]])) continue; /* two sides that meet, or the card could be held either way */ return r; }
}

// ---- presents: every tree has one present beside it, up, down, left or right. Presents never touch, not even at the corners
/** r.trees = squares, r.row / r.col = how many presents in each. */
export function shared(r, on) { const P = new Set(on), m = new Map(); const go = (t, seen) => { for (const p of near(r.n, r.n, t)) if (P.has(p) && !seen.has(p)) { seen.add(p); if (!m.has(p) || go(m.get(p), seen)) { m.set(p, t); return true; } } return false; }; return r.trees.every(t => go(t, new Set())) && m.size === P.size; }
export const given = (r, on) => { const P = new Set(on); return on.length === r.trees.length && on.every(p => !r.trees.includes(p) && !round8(r.n, r.n, p).some(q => P.has(q))) && range(r.n).every(k => on.filter(p => (p / r.n | 0) === k).length === r.row[k] && on.filter(p => p % r.n === k).length === r.col[k]) && shared(r, on); };
export function giving(r, most = 2, start = []) {
  const { n } = r, T = new Set(r.trees), out = [], seen = new Set(), cand = range(n * n).filter(i => !T.has(i) && near(n, n, i).some(t => T.has(t))), row = [...r.row], col = [...r.col], on = new Set(); let left = 2e5;
  const go = y => { if (out.length >= most || left-- < 0) return; if (y === n) { if (col.every(v => !v)) { const a = [...on].sort((p, q) => p - q); if (start.every(s => on.has(s)) && !seen.has(key(a)) && shared(r, a)) { seen.add(key(a)); out.push(a); } } return; } const C = cand.filter(i => (i / n | 0) === y); const put = (k, need) => { if (!need) { const spare = range(n).every(x => col[x] <= cand.filter(i => i % n === x && (i / n | 0) > y).length); if (spare) go(y + 1); return; } for (let j = k; j < C.length; j++) { const i = C[j], x = i % n; if (!col[x] || round8(n, n, i).some(q => on.has(q))) continue; on.add(i); col[x]--; put(j + 1, need - 1); on.delete(i); col[x]++; } }; put(0, row[y]); };
  go(0); return out;
}
export function makePresents(R, level) {
  const [n, k] = { easy: [5, 5], medium: [6, 7], hard: [7, 10] }[level];
  for (;;) { const on = [], trees = []; for (const i of mix(R, range(n * n))) { if (on.length === k) break; if (trees.includes(i) || round8(n, n, i).some(q => on.includes(q))) continue; const t = near(n, n, i).filter(q => !on.includes(q) && !trees.includes(q)); if (!t.length) continue; on.push(i); trees.push(pick(R, t)); } if (on.length < k) continue;
    const r = { n, trees: trees.sort((a, b) => a - b), sol: on.sort((a, b) => a - b), row: range(n).map(y => on.filter(p => (p / n | 0) === y).length), col: range(n).map(x => on.filter(p => p % n === x).length) }; if (r.row.filter(v => !v).length > 1 || r.col.filter(v => !v).length > 1 || giving(r).length !== 1) continue; return r; }
}

// ---- machine: a toy rolls through a row of boxes, and each box changes it, sometimes only if it's the right sort of toy
/** A toy is [coat, hat, drum, size]. A box is { if: [part, value] or null, to: [part, value] }; value 'next' moves a coat on one colour and 'flip' swaps a size. */
export const COAT = ['red', 'green', 'blue'];
export const press = (box, t) => { if (box.if && t[box.if[0]] !== box.if[1]) return t; t = [...t]; const [k, v] = box.to; t[k] = v === 'next' ? (t[k] + 1) % 3 : v === 'flip' ? 1 - t[k] : v; return t; };
export const roll = (r, ord) => ord.reduce((a, b) => [...a, b === null ? a.at(-1) : press(r.box[b], a.at(-1))], [r.start]);
export const made = (r, ord) => ord.length === r.box.length && !ord.includes(null) && key(roll(r, ord).at(-1)) === key(r.goal);
export const makings = r => orders(range(r.box.length)).filter(o => made(r, o));
export function makeMachine(R, level) {
  const k = { easy: 3, medium: 4, hard: 5 }[level]; const when = () => pick(R, [...COAT.map((_, i) => [0, i]), ...COAT.map((_, i) => [0, i]), [1, 1], [1, 0], [2, 1], [2, 0], [3, 1], [3, 0]]), to = () => pick(R, [[0, 'next'], [0, among(R, 0, 2)], [0, among(R, 0, 2)], [1, 1], [1, 0], [2, 1], [2, 0], [3, 'flip'], [3, 'flip']]);
  for (;;) {
    const box = []; for (let g = 0; box.length < k && g < 200; g++) { const b = { if: R() < (level === 'easy' ? .6 : .8) ? when() : null, to: to() }; if (b.if && b.if[0] === b.to[0] && (b.if[1] === b.to[1] || b.to[1] === 'next' || b.to[1] === 'flip')) continue; if (box.some(q => key(q.to) === key(b.to) || key(q.to.slice(0, 1)) === key(b.to.slice(0, 1)) && key(q.if ?? []) === key(b.if ?? []))) continue; box.push(b); } if (box.length < k || box.filter(b => !b.if).length > 2 || new Set(box.map(b => b.to[0])).size < Math.min(3, k)) continue;
    const r = { box, start: [among(R, 0, 2), 0, 0, among(R, 0, 1)] }, all = orders(range(k)), g = {}; all.forEach(o => { const e = key(roll(r, o).at(-1)); (g[e] ??= []).push(o); }); const ends = Object.values(g).filter(a => a.length <= { easy: 2, medium: 2, hard: 3 }[level]); if (Object.keys(g).length < { easy: 3, medium: 5, hard: 7 }[level] || !ends.length) continue;
    const good = pick(R, ends), sol = pick(R, good); r.goal = roll(r, sol).at(-1); if (key(r.goal) === key(r.start)) continue; const P = roll(r, sol); if (range(k).some(i => key(P[i]) === key(P[i + 1]))) continue; /* every box does something on the way */ r.sol = sol; let tray = mix(R, range(k)); if (made(r, tray)) continue; r.tray = tray; return r;
  }
}

// ---- snips: a folded paper, and what it looks like opened out. Each snip is a little shape cut from the folded wedge
/** Places to cut: [which edge, how far out, how long, how deep]. edge 'a' is the fold down the middle of an arm, 'b' the fold between two arms, 'm' is right through the middle of the wedge. */
export const SNIPS = [['a', .24, .15, .075], ['a', .46, .17, .085], ['a', .70, .19, .095], ['b', .30, .13, .062], ['b', .50, .17, .085], ['b', .72, .15, .100], ['m', .41, .11, .042], ['m', .60, .13, .055], ['m', .80, .13, .065], ['a', .895, .10, .075]];
export const clipped = (r, on) => key([...on].sort((a, b) => a - b)) === key(r.sol);
export function makeSnips(R, level) { const [n, k] = { easy: [6, 3], medium: [8, 4], hard: [10, 6] }[level], all = { easy: [0, 2, 4, 5, 7, 8], medium: [0, 1, 2, 3, 4, 5, 7, 8], hard: range(10) }[level]; for (;;) { const sol = mix(R, all).slice(0, k).sort((a, b) => a - b); if (new Set(sol.map(i => SNIPS[i][0])).size < (k > 3 ? 3 : 2)) continue; return { all, sol, n }; } }

// ---- letters: nice children always tell the truth, and naughty ones always fib. Who's who?
export const KIDS = ['Ada', 'Ben', 'Clara', 'Dev', 'Elsie', 'Finn', 'Gita', 'Hugo'];
/** A letter says one of: ['is', who, nice], ['same', a, b], ['differ', a, b], ['count', how many are naughty], ['one', a, b] at least one of those two is naughty. */
export const honest = (s, v) => s[0] === 'is' ? v[s[1]] === s[2] : s[0] === 'same' ? v[s[1]] === v[s[2]] : s[0] === 'differ' ? v[s[1]] !== v[s[2]] : s[0] === 'count' ? v.filter(q => !q).length === s[1] : !v[s[1]] || !v[s[2]];
export const sorted = (r, v) => v.every(q => q === true || q === false) && r.says.every((s, i) => honest(s, v) === v[i]);
export const sortings = (r, known = []) => range(1 << r.n).map(m => range(r.n).map(i => !!(m >> i & 1))).filter(v => sorted(r, v) && known.every((k, i) => k == null || k === v[i]));
export function makeLetters(R, level) {
  const [n, kinds] = { easy: [3, ['is', 'is', 'differ', 'count']], medium: [4, ['is', 'same', 'differ', 'count', 'one']], hard: [5, ['is', 'same', 'differ', 'count', 'one', 'one']] }[level];
  for (;;) { const sol = range(n).map(() => R() < .5), bad = sol.filter(v => !v).length; if (!bad || bad === n) continue; const says = range(n).map(i => { const o = mix(R, range(n).filter(j => j !== i)), k = pick(R, kinds); return k === 'is' ? ['is', o[0], R() < .5] : k === 'count' ? ['count', among(R, 1, n - 1)] : [k, ...(R() < .55 || k === 'one' ? [o[0], o[1]] : [i, o[0]])]; });
    const r = { n, who: mix(R, range(KIDS.length)).slice(0, n).sort((a, b) => a - b), says, sol }; if (!sorted(r, sol) || new Set(says.map(key)).size < n || says.filter(s => s[0] === 'count').length > 1 || new Set(says.map(s => s[0])).size < (n > 3 ? 3 : 2) || says.some((s, i) => s[0] !== 'is' && s[0] !== 'count' && s[1] === s[2])) continue; if (sortings(r).length === 1) return r; }
}

// ---- advent: 24 little doors. Every number touches the next one, and corners count
export const W = 4, H = 6;
export const counted = v => v.every(Boolean) && new Set(v).size === 24 && range(23).every(k => round8(W, H, v.indexOf(k + 1)).includes(v.indexOf(k + 2)));
const far = (a, b) => Math.max(Math.abs(a % W - b % W), Math.abs((a / W | 0) - (b / W | 0))), NB = range(W * H).map(i => round8(W, H, i));
export function countings(start, most = 2, limit = 3e5) {
  const v = start.map(q => q ?? 0), at = Array(26).fill(-1), out = []; v.forEach((q, i) => { if (q) at[q] = i; }); let left = limit; const nextKnown = k => { for (let q = k; q <= 24; q++) if (at[q] >= 0) return q; return 0; };
  const go = k => { if (out.length >= most || left-- < 0) return; if (k > 24) { out.push([...v]); return; } if (at[k] >= 0) { if (k === 1 || NB[at[k - 1]].includes(at[k])) go(k + 1); return; } const q = nextKnown(k), C = k === 1 ? range(24) : NB[at[k - 1]]; for (const c of C) { if (v[c]) continue; if (q && far(c, at[q]) > q - k) continue; v[c] = k; at[k] = c; if (range(24).every(i => v[i] || i === c || NB[i].some(j => !v[j] || v[j] >= k))) go(k + 1); v[c] = 0; at[k] = -1; } }; go(1); return left < 0 ? [...out, null, null].slice(0, most) : out;
}
export function makeAdvent(R, level) {
  const keep = { easy: 14, medium: 10, hard: 7 }[level];
  for (;;) { const v = Array(24).fill(0); let c = among(R, 0, 23), ok = true; for (let k = 1; k <= 24; k++) { v[c] = k; if (k === 24) break; const C = NB[c].filter(i => !v[i]); if (!C.length) { ok = false; break; } const f = i => NB[i].filter(j => !v[j]).length; const m = Math.min(...C.map(f)); c = pick(R, R() < .75 ? C.filter(i => f(i) === m) : C); } if (!ok) continue;
    const g = [...v]; let left = 24; for (const i of mix(R, range(24))) { if (left <= keep) break; if (v[i] === 1 || v[i] === 24) continue; g[i] = 0; if (countings(g).length !== 1) g[i] = v[i]; else left--; } if (left > keep + 1) continue; let gap = 0, w = 0; for (let k = 1; k <= 24; k++) { w = g.includes(k) ? 0 : w + 1; gap = Math.max(gap, w); } if (gap < 2 || gap > { easy: 3, medium: 4, hard: 6 }[level]) continue; return { sol: v, given: g.map(q => q || null) }; }
}

// ---- clocks: it's a different time everywhere. Hours ahead of London in the middle of winter
export const TOWNS = [['New York', -5], ['Rio', -3], ['Paris', 1], ['Cairo', 2], ['Nairobi', 3], ['Dubai', 4], ['Bangkok', 7], ['Tokyo', 9], ['Sydney', 11], ['Los Angeles', -8], ['Delhi', 5.5], ['Chicago', -6]];
const wrap = h => ((h % 12) + 12) % 12;
/** r.town = [town, ...], the first has its clock right already. r.link = [[a, b, hours b is ahead of a], ...]. Hands are in half hours, 0 to 23. */
export const ticking = (r, v) => v.every((h, i) => h === r.sol[i]);
export function makeClocks(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level];
  for (;;) { const town = mix(R, range(TOWNS.length)).slice(0, n), off = town.map(t => TOWNS[t][1]); if (level !== 'hard' && town.includes(10) || level === 'hard' && !town.includes(10) || town[0] === 10) continue; const t0 = among(R, 1, 11), sol = off.map(o => wrap(t0 + o - off[0]) * 2); if (new Set(sol).size < n) continue;
    const link = []; let ok = true; for (let i = 1; i < n; i++) { const a = level === 'easy' ? (i > 2 ? i - 1 : 0) : level === 'medium' ? (i > 1 && R() < .75 ? i - 1 : among(R, 0, i - 1)) : i - 1, d = off[i] - off[a]; if (!d || Math.abs(d) > 11) ok = false; link.push(R() < .5 || level === 'easy' ? [a, i, d] : [i, a, -d]); } if (!ok) continue; return { n, town, off, sol, t0, link: level === 'easy' ? link : mix(R, link), start: sol.map((s, i) => { if (!i) return s; let q; do q = among(R, 0, 11) * 2; while (q === s); return q; }) }; }
}
/** Work the clocks out from the first one, using only what the notes say. */
export function told(r) { const v = Array(r.n).fill(null); v[0] = r.sol[0]; for (let t = 0; t < r.n; t++) for (const [a, b, d] of r.link) { if (v[a] !== null && v[b] === null) v[b] = wrap(v[a] / 2 + d) * 2; else if (v[b] !== null && v[a] === null) v[a] = wrap(v[b] / 2 - d) * 2; } return v; }

// ---- quilt: no patch twice in any row or column. Cover the spare ones with snow, never two side by side, and the rest stay joined up
export function fussy(r, on) { const S = new Set(on), { n } = r; for (const i of on) if (near(n, n, i).some(q => S.has(q))) return ['touch', i]; for (let i = 0; i < n * n; i++) if (!S.has(i)) for (let j = i + 1; j < n * n; j++) if (!S.has(j) && r.p[i] === r.p[j] && ((i / n | 0) === (j / n | 0) || i % n === j % n)) return ['twice', i, j]; const L = range(n * n).filter(i => !S.has(i)), seen = new Set([L[0]]), Q = [L[0]]; while (Q.length) for (const d of near(n, n, Q.pop())) if (!S.has(d) && !seen.has(d)) { seen.add(d); Q.push(d); } return seen.size === L.length ? null : ['split', L.find(i => !seen.has(i))]; }
export const sewn = (r, on) => !fussy(r, on);
export function sewings(r, most = 2) {
  const { n } = r, N = n * n, v = new Int8Array(N), out = [], NN = range(N).map(i => near(n, n, i)), L = range(N).map(i => range(N).filter(j => j !== i && r.p[i] === r.p[j] && ((i / n | 0) === (j / n | 0) || i % n === j % n))); // 1 stays, 2 snow
  const set = (i, q, log) => { if (v[i]) return v[i] === q; v[i] = q; log.push(i); if (q === 2) return NN[i].every(d => set(d, 1, log)); return L[i].every(d => set(d, 2, log)); };
  const go = () => { if (out.length >= most) return; let i = -1; for (let k = 0; k < N; k++) if (!v[k] && (i < 0 || L[k].length > L[i].length)) i = k; if (i < 0) { const on = range(N).filter(k => v[k] === 2); if (sewn(r, on)) out.push(on); return; } for (const q of L[i].length ? [2, 1] : [1, 2]) { const log = []; if (set(i, q, log)) go(); log.forEach(k => { v[k] = 0; }); if (out.length >= most) return; } }; go(); return out;
}
export function makeQuilt(R, level) {
  const [n, lo, hi, kinds] = { easy: [4, 3, 4, 4], medium: [5, 5, 7, 5], hard: [6, 8, 10, 6] }[level], N = n * n;
  for (;;) {
    const on = []; for (const i of mix(R, range(N))) { if (on.length >= hi) break; if (near(n, n, i).some(q => on.includes(q))) continue; on.push(i); const S = new Set(on), L = range(N).filter(k => !S.has(k)), seen = new Set([L[0]]), Q = [L[0]]; while (Q.length) for (const d of near(n, n, Q.pop())) if (!S.has(d) && !seen.has(d)) { seen.add(d); Q.push(d); } if (seen.size !== L.length) on.pop(); } if (on.length < lo) continue; on.sort((a, b) => a - b);
    const a = mix(R, range(n)), b = mix(R, range(n)), m = mix(R, range(n)), p = range(N).map(i => m[(a[i % n] + b[i / n | 0]) % n]); let ok = true; for (const i of on) { const x = i % n, y = i / n | 0, c = [...new Set(range(N).filter(j => j !== i && !on.includes(j) && (j % n === x || (j / n | 0) === y)).map(j => p[j]))]; if (!c.length) { ok = false; break; } p[i] = pick(R, c); } if (!ok || new Set(p).size > kinds) continue;
    const r = { n, p, sol: on }; if (sewings(r).length === 1) return r;
  }
}

// ---- round: call at every house once and come home, without going further than the reindeer can manage
/** r.at = [[x, y], ...] in 0..1, place 0 is home. r.road = { 'a-b': miles }. */
export const road = (r, a, b) => r.road[a < b ? a + '-' + b : b + '-' + a] ?? 0;
export const miles = (r, way) => sum(way.slice(1).map((b, i) => road(r, way[i], b)));
export const done = (r, way) => way.length === r.n + 1 && way[0] === 0 && way.at(-1) === 0 && new Set(way).size === r.n && way.slice(1).every((b, i) => road(r, way[i], b)) && miles(r, way) <= r.most;
/** Every way round, shortest first. `from` is the start of a round already travelled. */
export function rounds(r, from = [0]) { const out = [], go = (w, m) => { const h = w.at(-1); if (w.length === r.n) { const d = road(r, h, 0); if (d) out.push([m + d, [...w, 0]]); return; } for (let b = 1; b < r.n; b++) { const d = road(r, h, b); if (d && !w.includes(b)) go([...w, b], m + d); } }; go(from, miles(r, from)); return out.sort((a, b) => a[0] - b[0]); }
const greedy = r => { const w = [0]; while (w.length < r.n) { const b = range(r.n).filter(i => !w.includes(i) && road(r, w.at(-1), i)).sort((p, q) => road(r, w.at(-1), p) - road(r, w.at(-1), q))[0]; if (b === undefined) return null; w.push(b); } w.push(0); return road(r, w.at(-2), 0) ? miles(r, w) : null; };
export function makeRound(R, level) {
  const [n, extra, gap] = { easy: [6, 9, 2], medium: [7, 12, 2], hard: [9, 17, 1] }[level], far = (a, b) => Math.hypot((a[0] - b[0]) * 1.45, a[1] - b[1]), turn = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]), meet = (a, b, c, d) => turn(a, b, c) * turn(a, b, d) < 0 && turn(c, d, a) * turn(c, d, b) < 0;
  for (;;) {
    const at = [[.08, .5]]; for (let g = 0; at.length < n && g < 400; g++) { const p = [.04 + .92 * R(), .05 + .90 * R()]; if (at.every(q => far(p, q) > { easy: .42, medium: .38, hard: .31 }[level])) at.push(p); } if (at.length < n) continue;
    const all = range(n).flatMap(a => range(a).map(b => [b, a])).sort((p, q) => far(at[p[0]], at[p[1]]) - far(at[q[0]], at[q[1]])), E = []; for (const [a, b] of all) { if (E.length >= extra) break; if (E.some(([c, d]) => a !== c && a !== d && b !== c && b !== d && meet(at[a], at[b], at[c], at[d]))) continue; if (range(n).some(k => { if (k === a || k === b) return false; const L = far(at[a], at[b]), t = Math.max(0, Math.min(1, ((at[k][0] - at[a][0]) * (at[b][0] - at[a][0]) * 1.45 ** 2 + (at[k][1] - at[a][1]) * (at[b][1] - at[a][1])) / L ** 2)); return far(at[k], [at[a][0] + t * (at[b][0] - at[a][0]), at[a][1] + t * (at[b][1] - at[a][1])]) < .15; })) continue; E.push([a, b]); }
    if (range(n).some(i => E.filter(e => e.includes(i)).length < 2)) continue; const r = { n, at: at.map(p => p.map(v => +v.toFixed(3))), road: {} }; for (const [a, b] of E) r.road[a + '-' + b] = Math.max(1, Math.round(far(at[a], at[b]) * 10 + (R() - .5) * 2.4)); const S = rounds(r); if (S.length < { easy: 4, medium: 6, hard: 10 }[level]) continue; const two = S.find(s => s[0] > S[0][0]); if (!two || two[0] - S[0][0] < gap || S.filter(s => s[0] === S[0][0]).length > 2) continue; r.most = S[0][0]; r.sol = S[0][1]; if (level !== 'easy') { const q = greedy(r); if (q !== null && q <= r.most) continue; } return r;
  }
}
