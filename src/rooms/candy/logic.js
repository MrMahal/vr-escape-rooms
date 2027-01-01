// Puzzle maths for the Sweet Factory. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], sum = a => a.reduce((p, q) => p + q, 0), mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1)), pick = (R, a) => a[Math.floor(R() * a.length)];
const near = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; if (x) o.push(i - 1); if (x < w - 1) o.push(i + 1); if (y) o.push(i - w); if (y < h - 1) o.push(i + w); return o; };
const orders = a => a.length < 2 ? [a] : a.flatMap((v, i) => orders([...a.slice(0, i), ...a.slice(i + 1)]).map(r => [v, ...r]));

// ---- labels: every tin has the wrong label on it. One sweet from each, and a bit of thought
export const FLAVOURS = ['lemon', 'mint', 'cherry', 'orange'];
/** What could be in the tins: label k belongs to a tin holding the flavours kinds[k]. */
export const fillings = (r, tried = range(r.n)) => orders(range(r.n)).filter(p => p.every((k, t) => k !== r.start[t] && (!tried.includes(t) || r.kinds[k].includes(r.taste[t]))));
export function makeLabels(R, level) {
  const all = { easy: [[0], [1], [0, 1]], medium: [[0], [1], [2], [0, 1], [1, 2], [0, 2]], hard: [[0], [1], [2], [3], [0, 1], [1, 2], [2, 3], [0, 3], [0, 2], [1, 3]] }[level], n = { easy: 3, medium: 4, hard: 5 }[level];
  for (;;) {
    const f = mix(R, range(4)), kinds = (level === 'easy' ? all : mix(R, all).slice(0, n)).map(k => k.map(q => f[q]).sort((a, b) => a - b)); if (kinds.filter(k => k.length > 1).length < (level === 'hard' ? 2 : 1)) continue;
    const sol = mix(R, range(n)), start = mix(R, range(n)); if (start.some((k, t) => k === sol[t])) continue; const taste = sol.map(k => pick(R, kinds[k])), r = { n, kinds, start, taste, sol };
    if (fillings(r).length !== 1) continue; if (orders(range(n)).filter(p => p.every((k, t) => kinds[k].includes(taste[t]))).length < (level === 'easy' ? 1 : 2)) continue;      // the sweets alone must not be enough: the labels being wrong has to matter
    return r;
  }
}
export const labelled = (r, v) => v.every((k, t) => k === r.sol[t]);

// ---- mix: so many sweets, this heavy, for that much money
export const SWEETS = ['humbugs', 'pear drops', 'bonbons', 'toffees', 'fruit gums', 'sherbet lemons', 'aniseed balls', 'mint creams'];
export const bagged = (r, v) => [sum(v), sum(v.map((q, i) => q * r.g[i])), sum(v.map((q, i) => q * r.p[i]))];
export const rightBag = (r, v) => bagged(r, v).join() === [r.count, r.grams, r.pence].join();
export function bags(r, most = 9) { const n = r.g.length, out = [], go = (i, v, c, g, p) => { if (out.length >= most || c < 0 || g < 0 || p < 0) return; if (i === n - 1) { if (c * r.g[i] === g && c * r.p[i] === p) out.push([...v, c]); return; } for (let q = 0; q <= c; q++) go(i + 1, [...v, q], c - q, g - q * r.g[i], p - q * r.p[i]); }; go(0, [], r.count, r.grams, r.pence); return out; }
export function makeMix(R, level) {
  const [n, a, b] = { easy: [3, 5, 7], medium: [4, 7, 9], hard: [4, 10, 13] }[level];
  for (;;) { const kind = mix(R, range(SWEETS.length)).slice(0, n), g = range(n).map(() => among(R, 2, 9)), p = range(n).map(() => among(R, 1, level === 'easy' ? 5 : 8)); if (new Set(g).size < n || new Set(p).size < n || new Set(g.map((q, i) => q / p[i])).size < n) continue; const count = among(R, a, b), sol = Array(n).fill(0); for (let i = 0; i < count; i++) sol[Math.floor(R() * n)]++; if (sol.filter(q => q).length < Math.min(3, n) || Math.max(...sol) > count * .6) continue;
    const r = { kind, g, p, count, sol }; r.grams = sum(sol.map((q, i) => q * g[i])); r.pence = sum(sol.map((q, i) => q * p[i])); if (bags(r, 2).length === 1) return r; }
}

// ---- tray: swap two neighbours to line up three or more. They pop, and the rest slide down
// A tray is a list of columns, each listed from the bottom up.
export const lines3 = C => { const on = new Set(), at = (x, y) => C[x]?.[y] ?? null; C.forEach((c, x) => c.forEach((q, y) => { for (const [a, b] of [[1, 0], [0, 1]]) if (q !== null && at(x + a, y + b) === q && at(x + 2 * a, y + 2 * b) === q) for (let k = 0; k < 3; k++) on.add((x + k * a) + ',' + (y + k * b)); })); return on; };
/** Swap two and let it all settle. Gives every stage on the way, or null if nothing lines up. */
export function swap(C, [x, y], [X, Y]) { if (C[x]?.[y] === undefined || C[X]?.[Y] === undefined || C[x][y] === C[X][Y] || Math.abs(x - X) + Math.abs(y - Y) !== 1) return null; let D = C.map(c => [...c]); [D[x][y], D[X][Y]] = [D[X][Y], D[x][y]]; const first = D.map(c => [...c]), pops = []; for (let L = lines3(D); L.size; L = lines3(D)) { pops.push([...L]); D = D.map((c, i) => c.filter((_, j) => !L.has(i + ',' + j))); } return pops.length ? { first, pops, end: D } : null; }
export const moves3 = C => C.flatMap((c, x) => c.flatMap((_, y) => [[x + 1, y], [x, y + 1]].map(q => [[x, y], q]).filter(([a, b]) => swap(C, a, b))));
const keyT = C => C.map(c => c.join('')).join('|'), bare = C => C.every(c => !c.length);
/** The swaps that clear it, or null. */
export function clearing(C, memo = new Map()) { if (bare(C)) return []; const k = keyT(C); if (memo.has(k)) return memo.get(k); memo.set(k, null); let best = null; for (const m of moves3(C)) { const r = clearing(swap(C, ...m).end, memo); if (r && (!best || r.length + 1 < best.length)) best = [m, ...r]; } memo.set(k, best); return best; }
export function makeTray(R, level) {
  const [k, W, H, kinds] = { easy: [3, 5, 4, 3], medium: [4, 5, 5, 4], hard: [5, 6, 5, 4] }[level];
  const seedT = () => { for (;;) { const [a, b] = mix(R, range(kinds)), L = mix(R, [a, a, a, b, b, b]), C = range(W).map(() => []), x0 = among(R, 0, W - 3); while (L.length) { const c = x0 + among(R, 0, 2); if (C[c].length < 3) C[c].push(L.pop()); } if (!lines3(C).size && moves3(C).some(m => bare(swap(C, ...m).end))) return C; } };
  for (;;) {
    let C = seedT(), ok = true; const path = [];
    for (let i = 1; i < k && ok; i++) { ok = false; for (let t = 0; t < 160 && !ok; t++) { const q = among(R, 0, kinds - 1), D = C.map(c => [...c]), up = R() < .35, x = among(R, 0, W - (up ? 1 : 3)), T = []; if (up) { const y = among(R, 0, D[x].length); D[x].splice(y, 0, q, q, q); T.push([x, y], [x, y + 1], [x, y + 2]); } else { const y = among(R, 0, Math.min(D[x].length, D[x + 1].length, D[x + 2].length)); for (let j = 0; j < 3; j++) { D[x + j].splice(y, 0, q); T.push([x + j, y]); } } if (D.some(c => c.length > H)) continue;
      const a = pick(R, T), b = pick(R, [[a[0] + 1, a[1]], [a[0] - 1, a[1]], [a[0], a[1] + 1], [a[0], a[1] - 1]].filter(([X, Y]) => D[X]?.[Y] !== undefined && D[X][Y] !== q && !T.some(v => v[0] === X && v[1] === Y)).concat([null])); if (!b) continue; [D[a[0]][a[1]], D[b[0]][b[1]]] = [D[b[0]][b[1]], D[a[0]][a[1]]]; if (lines3(D).size) continue; const s = swap(D, a, b); if (s && keyT(s.end) === keyT(C)) { C = D; ok = true; } } }
    if (!ok) continue; const memo = new Map(), sol = clearing(C, memo); if (!sol || sol.length < k) continue; const first = moves3(C), stuck = first.filter(m => !clearing(swap(C, ...m).end, memo)).length; if (level !== 'easy' && !stuck || level === 'easy' && first.length > 5) continue; if (new Set(C.flat()).size < 3) continue; return { W, H, C, sol, stuck, first: first.length };
  }
}
export const emptied = bare;

// ---- soda: tanks of sherbet. Open a tap between two, and they level out
export const level2 = (v, i) => { const q = (v[i] + v[i + 1]) / 2; return v.map((a, k) => k === i || k === i + 1 ? q : a); };
export const filled = (r, v) => Math.abs(v[r.goal] - r.mark) < .001;
export function pours(r, from = r.start, deep = 9) { if (filled(r, from)) return []; const seen = new Set([from.map(q => q.toFixed(4)).join()]); let Q = [[from, []]]; for (let d = 0; d < deep && Q.length; d++) { const N = []; for (const [v, p] of Q) for (let i = 0; i < v.length - 1; i++) { if (Math.abs(v[i] - v[i + 1]) < 1e-6) continue; const w = level2(v, i), k = w.map(q => q.toFixed(4)).join(); if (seen.has(k)) continue; if (filled(r, w)) return [...p, i]; seen.add(k); N.push([w, [...p, i]]); } Q = N; if (Q.length > 60000) break; } return null; }
export function makeSoda(R, level) {
  const [n, D] = { easy: [3, 3], medium: [4, 4], hard: [5, 5] }[level];
  for (;;) { const start = range(n).map(() => 4 * among(R, 0, 4)), goal = n - 1; if (new Set(start).size < Math.min(n, 3) || start[goal] === 16) continue; let Q = [[start, []]], ends = new Map(), ok = true; const seen = new Set([start.join()]), early = new Set([start[goal]]);
    for (let d = 1; d <= D && ok; d++) { const N = []; for (const [v, p] of Q) for (let i = 0; i < n - 1; i++) { if (v[i] === v[i + 1]) continue; const w = level2(v, i), k = w.join(); if (seen.has(k)) continue; seen.add(k); N.push([w, [...p, i]]); } for (const [w, p] of N) if (d < D) early.add(w[goal]); else if (!early.has(w[goal]) && (w[goal] * 2) % 1 === 0) ends.set(w[goal], [...(ends.get(w[goal]) ?? []), p]); Q = N; }
    const L = [...ends].filter(([m, p]) => m > 1 && m < 15 && p.length <= 2 && p.every(q => new Set(q).size > 1)); if (!L.length) continue; const [mark, p] = pick(R, L); if ([...early].some(q => Math.abs(q - mark) < .24)) continue; return { n, start, goal, mark, sol: p[0] }; }
}

// ---- toffee: every row and column has each number once, and each piece says what its numbers make
export const makes = (op, a) => op === '+' ? sum(a) : op === '×' ? a.reduce((p, q) => p * q, 1) : op === '−' ? Math.abs(a[0] - a[1]) : op === '÷' ? Math.max(...a) / Math.min(...a) : a[0];
export const cut = (r, v) => v.every(q => q > 0) && range(r.n).every(k => new Set(range(r.n).map(x => v[k * r.n + x])).size === r.n && new Set(range(r.n).map(y => v[y * r.n + k])).size === r.n) && r.bits.every(b => makes(b.op, b.at.map(i => v[i])) === b.to);
export function cuts(r, most = 2) { const n = r.n, v = Array(n * n).fill(0), of = []; r.bits.forEach(b => b.at.forEach(i => { of[i] = b; })); const out = []; const ok = i => { const b = of[i], L = b.at.map(j => v[j]), left = L.filter(q => !q).length; if (!left) return makes(b.op, L) === b.to; if (b.op === '+') { const s = sum(L); return s + left <= b.to && s + left * n >= b.to; } if (b.op === '×') return b.to % L.reduce((p, q) => p * (q || 1), 1) === 0; return true; };
  const go = i => { if (out.length >= most) return; if (i === n * n) { out.push([...v]); return; } const x = i % n, y = i / n | 0; for (let q = 1; q <= n; q++) { let bad = false; for (let k = 0; k < x && !bad; k++) bad = v[y * n + k] === q; for (let k = 0; k < y && !bad; k++) bad = v[k * n + x] === q; if (bad) continue; v[i] = q; if (ok(i)) go(i + 1); v[i] = 0; } }; go(0); return out; }
export function makeToffee(R, level) {
  const [n, ops, big, ones] = { easy: [3, '+', 3, 2], medium: [4, '+−×', 3, 2], hard: [5, '+−×÷', 3, 2] }[level];
  for (;;) { const p = mix(R, range(n)), q = mix(R, range(n)), d = mix(R, range(n)), sol = range(n * n).map(i => d[(p[i % n] + q[i / n | 0]) % n] + 1), left = new Set(range(n * n)), bits = [];
    while (left.size) { const at = [[...left][Math.floor(R() * left.size)]]; left.delete(at[0]); const want = R() < .12 ? 1 : among(R, 2, big); while (at.length < want) { const c = [...new Set(at.flatMap(i => near(n, n, i)))].filter(i => left.has(i)); if (!c.length) break; const k = pick(R, c); at.push(k); left.delete(k); } at.sort((a, b) => a - b); bits.push({ at }); } if (bits.filter(b => b.at.length === 1).length > ones) continue;
    for (const b of bits) { const a = b.at.map(i => sol[i]), c = [...ops].filter(o => a.length < 2 ? false : o === '−' || o === '÷' ? a.length === 2 && (o === '−' || makes('÷', a) % 1 === 0) : true); b.op = a.length < 2 ? '' : pick(R, c); b.to = makes(b.op, a); } const r = { n, bits, sol }; if (cuts(r).length === 1) return r; }
}

// ---- layers: stencils go on one after another, and the later ones cover the earlier ones
// Each is a shape on a round biscuit of radius 1: is this point inside the hole?
const ang = (x, y) => Math.atan2(x, -y), starry = (x, y, n, a, b) => { const t = ((ang(x, y) / (2 * Math.PI) * n) % 1 + 1) % 1, k = Math.abs(t - .5) * 2; return Math.hypot(x, y) < b + (a - b) * k; };
export const PLATES = { star: (x, y) => starry(x, y, 5, .92, .40), ring: (x, y) => { const d = Math.hypot(x, y); return d > .52 && d < .80; }, heart: (x, y) => { const a = x / .78, b = -(y - .06) / .74; return (a * a + b * b - .55) ** 3 - a * a * b * b * b * 1.1 < 0; }, bars: (x, y) => Math.abs(((y + 1.0) * 2.5) % 1 - .5) < .25 && Math.hypot(x, y) < .90, cross: (x, y) => (Math.abs(x) < .20 || Math.abs(y) < .20) && Math.hypot(x, y) < .92, spot: (x, y) => Math.hypot(x, y) < .44, diamond: (x, y) => Math.abs(x) + Math.abs(y) < .82, half: (x, y) => x > 0 && Math.hypot(x, y) < .90, dots: (x, y) => range(6).some(k => Math.hypot(x - .62 * Math.sin(k * Math.PI / 3), y + .62 * Math.cos(k * Math.PI / 3)) < .19) };
export const ICING = ['pink', 'white', 'chocolate', 'mint', 'yellow'], GRID = 26; const PTS = range(GRID * GRID).map(i => [(i % GRID + .5) / GRID * 2 - 1, ((i / GRID | 0) + .5) / GRID * 2 - 1]), MASK = Object.fromEntries(Object.entries(PLATES).map(([k, f]) => [k, PTS.map(([x, y]) => f(x, y))]));
/** What the biscuit looks like after these plates, as one letter for each little square. */
export const iced = (r, ord) => PTS.map((_, i) => { for (let k = ord.length - 1; k >= 0; k--) if (ord[k] != null && MASK[r.plates[ord[k]].shape][i]) return ord[k]; return '.'; }).join('');
export const pressed = (r, ord) => ord.length === r.use && !ord.includes(null) && iced(r, ord) === iced(r, r.sol);
export function makeLayers(R, level) {
  const [n, use] = { easy: [3, 3], medium: [4, 4], hard: [5, 4] }[level];
  for (;;) { const S = mix(R, Object.keys(PLATES)).slice(0, n), C = mix(R, range(5)).slice(0, n), plates = S.map((shape, i) => ({ shape, icing: C[i] })), r = { n, use, plates }, sol = mix(R, range(n)).slice(0, use); r.sol = sol; const goal = iced(r, sol), pic = range(n).map(k => [...goal].filter(q => q === String(k)).length); if (sol.some(k => pic[k] < 18)) continue;
    const all = (use === n ? orders(range(n)) : range(n).flatMap(o => orders(range(n).filter(k => k !== o)))); if (all.filter(o => iced(r, o) === goal).length !== 1) continue; if (new Set(all.map(o => iced(r, o))).size < all.length * (level === 'easy' ? .99 : .6)) continue; if (sol.every((k, i) => k === i)) continue; return r; }
}

// ---- lace: one loop of liquorice. It goes straight on at a white bonbon and turns at a black one
// Grid n by n. Steps are numbered: across from (x, y) to the right is y * (n - 1) + x, and down from (x, y) is n * (n - 1) + y * n + x.
export const stepR = (n, x, y) => y * (n - 1) + x, stepD = (n, x, y) => n * (n - 1) + y * n + x, steps = n => 2 * n * (n - 1);
export const joins = (n, e) => e < n * (n - 1) ? (y => [y * n + e % (n - 1), y * n + e % (n - 1) + 1])(e / (n - 1) | 0) : (q => [q, q + n])(e - n * (n - 1));
const arms = (n, on, i) => { const x = i % n, y = i / n | 0; return [x > 0 && on[stepR(n, x - 1, y)], x < n - 1 && on[stepR(n, x, y)], y > 0 && on[stepD(n, x, y - 1)], y < n - 1 && on[stepD(n, x, y)]].map(Boolean); };
const through = A => A[0] && A[1] || A[2] && A[3], deg = A => A.filter(Boolean).length, turn = A => deg(A) === 2 && !through(A);
/** Is the bonbon at i happy with the loop round it? */
export const content = (n, on, i, col) => { const A = arms(n, on, i), to = [i - 1, i + 1, i - n, i + n]; if (deg(A) !== 2) return false; const N = range(4).filter(k => A[k]).map(k => arms(n, on, to[k])); return col === 'w' ? through(A) && N.some(turn) : turn(A) && N.every(through); };
export function looped(r, on) { const n = r.n, L = range(steps(n)).filter(e => on[e]); if (!L.length) return false; for (let i = 0; i < n * n; i++) { const d = deg(arms(n, on, i)); if (d && d !== 2) return false; } const g = new Map(); L.forEach(e => { const [a, b] = joins(n, e); (g.get(a) ?? g.set(a, []).get(a)).push(b); (g.get(b) ?? g.set(b, []).get(b)).push(a); }); const s = [L.length && joins(n, L[0])[0]], seen = new Set(s); while (s.length) for (const q of g.get(s.pop())) if (!seen.has(q)) { seen.add(q); s.push(q); } return seen.size === g.size && Object.entries(r.bon).every(([i, c]) => content(n, on, +i, c)); }
export function laces(r, most = 2, cap = 4e5) {
  const n = r.n, on = Array(steps(n)).fill(false), out = [], B = r.bon; let spent = 0, end = range(n * n), total = 0, want = Object.keys(B).length;
  const look = i => { const c = B[i]; return !c || content(n, on, i, c); };
  const rec = i => { if (out.length >= most || spent++ > cap) return; if (i === n * n) { if (looped(r, on)) out.push([...on]); return; } const x = i % n, y = i / n | 0, have = (x > 0 && on[stepR(n, x - 1, y)] ? 1 : 0) + (y > 0 && on[stepD(n, x, y - 1)] ? 1 : 0), L = x > 0 && on[stepR(n, x - 1, y)], U = y > 0 && on[stepD(n, x, y - 1)];
    for (const [a, b] of have === 2 ? [[0, 0]] : have === 1 ? [[1, 0], [0, 1]] : B[i] ? [[1, 1]] : [[0, 0], [1, 1]]) { if (a && x === n - 1 || b && y === n - 1) continue; if (B[i] === 'w' && !(L && a || U && b)) continue; if (B[i] === 'b' && (L && a || U && b || !(have + a + b))) continue;
      const save = end; let closed = false; if (a || b || have === 2) { end = [...end]; const tie = (p, q) => { const P = end[p], Q = end[q]; if (P === q) return true; end[P] = Q; end[Q] = P; return false; }; if (a) { on[stepR(n, x, y)] = true; closed = tie(i, i + 1) || closed; } if (b) { on[stepD(n, x, y)] = true; closed = tie(i, i + n) || closed; } }
      let ok = true; if (closed) { ok = false; const S = range(steps(n)).filter(e => on[e]); if (range(n * n).every(q => q <= i || !B[q] || deg(arms(n, on, q)) === 2) && looped(r, on)) { out.push([...on]); } void S; } else { if (x > 0 && done3(i - 1, i)) ok = look(i - 1); if (ok && y > 0) ok = look(i - n); if (ok && B[i] === 'b') { const A = arms(n, on, i); if (A[0] && !through(arms(n, on, i - 1)) || A[2] && !through(arms(n, on, i - n))) ok = false; } }
      if (ok) rec(i + 1); if (a) on[stepR(n, x, y)] = false; if (b) on[stepD(n, x, y)] = false; end = save; } };
  // a bonbon can be judged once the squares to its right and below it are settled
  const done3 = (i) => { const A = arms(n, on, i); return !A[3]; }; rec(0); void total; void want; return spent > cap ? null : out;
}
export function makeLace(R, level) {
  const [n, keep] = { easy: [5, 9], medium: [6, 9], hard: [7, 10] }[level], m = n - 1;
  for (;;) { const F = Array(m * m).fill(false), at = (x, y) => x >= 0 && y >= 0 && x < m && y < m && F[y * m + x]; F[Math.floor(R() * m * m)] = true; const size = Math.round(m * m * (.45 + R() * .15)); let k = 1;
    for (let t = 0; t < 900 && k < size; t++) { const i = Math.floor(R() * m * m), x = i % m, y = i / m | 0; if (F[i]) continue; const N = [at(x, y - 1), at(x + 1, y - 1), at(x + 1, y), at(x + 1, y + 1), at(x, y + 1), at(x - 1, y + 1), at(x - 1, y), at(x - 1, y - 1)], turns = N.filter((q, j) => q !== N[(j + 1) % 8]).length; if (turns !== 2 || ![0, 2, 4, 6].some(j => N[j])) continue; if (near(m, m, i).filter(j => F[j]).length > 2 && R() < .8) continue; F[i] = true; k++; }
    if (k < size) continue; const on = Array(steps(n)).fill(false); for (let y = 0; y < n; y++) for (let x = 0; x < m; x++) on[stepR(n, x, y)] = at(x, y - 1) !== at(x, y); for (let y = 0; y < m; y++) for (let x = 0; x < n; x++) on[stepD(n, x, y)] = at(x - 1, y) !== at(x, y);
    const all = {}; range(n * n).forEach(i => { for (const c of 'wb') if (content(n, on, i, c)) all[i] = c; }); if (Object.keys(all).length < keep || !Object.values(all).includes('b') || Object.values(all).filter(c => c === 'b').length < 2) continue; const r = { n, bon: { ...all }, sol: on }; const u = laces(r); if (!u || u.length !== 1) continue;
    for (const i of mix(R, Object.keys(all))) { if (Object.keys(r.bon).length <= keep) break; const c = r.bon[i]; delete r.bon[i]; const q = laces(r, 2, 6e4); if (!q || q.length !== 1) r.bon[i] = c; } return r; }
}

// ---- pairs: box the chocolates two by two, every box different
export const boxes = k => range(k).flatMap(a => range(k).slice(a).map(b => a + '' + b)), pairKey = (r, a, b) => [r.v[a], r.v[b]].sort((p, q) => p - q).join('');
export const boxed = (r, P) => P.length * 2 === r.w * r.h && new Set(P.flat()).size === r.w * r.h && new Set(P.map(([a, b]) => pairKey(r, a, b))).size === P.length;
export function boxings(r, most = 2, has = []) { const N = r.w * r.h, used = new Set(has.map(([a, b]) => pairKey(r, a, b))), full = Array(N).fill(false), out = [], P = [...has]; has.flat().forEach(i => { full[i] = true; }); const go = () => { if (out.length >= most) return; let best = -1, opts = null; for (let i = 0; i < N; i++) if (!full[i]) { const o = near(r.w, r.h, i).filter(j => !full[j] && !used.has(pairKey(r, i, j))); if (!opts || o.length < opts.length) { best = i; opts = o; if (!o.length) return; } } if (best < 0) { out.push(P.map(p => [...p].sort((a, b) => a - b))); return; } for (const j of opts) { const k = pairKey(r, best, j); full[best] = full[j] = true; used.add(k); P.push([best, j]); go(); P.pop(); used.delete(k); full[best] = full[j] = false; } }; go(); return out; }
export function makePairs(R, level) { const k = { easy: 3, medium: 4, hard: 5 }[level], w = k + 1, h = k; for (;;) { const full = Array(w * h).fill(false), L = []; const lay = () => { const i = full.indexOf(false); if (i < 0) return true; for (const j of mix(R, near(w, h, i).filter(j => j > i && !full[j]))) { full[i] = full[j] = true; L.push([i, j]); if (lay()) return true; L.pop(); full[i] = full[j] = false; } return false; }; lay(); const v = Array(w * h), B = mix(R, boxes(k)); L.forEach(([a, b], i) => { const q = R() < .5; v[a] = +B[i][q ? 0 : 1]; v[b] = +B[i][q ? 1 : 0]; }); const r = { k, w, h, v, sol: L }; if (boxings(r).length === 1) return r; } }

// ---- fountain: every spout sends its chocolate left, right, or half each way
// Spout (row, place) pours into places `place` and `place + 1` of the row below. 0 left, 1 both, 2 right.
export const spout = (row, k) => row * (row + 1) / 2 + k;
export function flowing(r, s) { let now = [r.pour]; const rows = [now]; for (let y = 0; y < r.rows; y++) { const nx = Array(y + 2).fill(0); now.forEach((q, k) => { const a = s[spout(y, k)]; nx[k] += a === 0 ? q : a === 1 ? q / 2 : 0; nx[k + 1] += a === 2 ? q : a === 1 ? q / 2 : 0; }); rows.push(now = nx); } return rows; }
export const served = (r, s) => flowing(r, s).at(-1).every((q, i) => q === r.want[i]);
/** The setting that fills every bowl with the fewest changes from s. */
export function toServe(r, s) { const n = s.length; let best = null; const go = (y, now, set, cost) => { if (best && cost >= best[0]) return; if (y === r.rows) { if (now.every((q, i) => q === r.want[i])) best = [cost, [...set]]; return; } const go2 = (k, nx, cost) => { if (best && cost >= best[0]) return; if (k > y) return go(y + 1, nx, set, cost); const i = spout(y, k), q = now[k]; for (const a of q ? [s[i], ...[0, 1, 2].filter(a => a !== s[i])] : [s[i]]) { const m = [...nx]; m[k] += a === 0 ? q : a === 1 ? q / 2 : 0; m[k + 1] += a === 2 ? q : a === 1 ? q / 2 : 0; set[i] = a; go2(k + 1, m, cost + (a === s[i] ? 0 : 1)); } }; go2(0, Array(y + 2).fill(0), cost); }; go(0, [r.pour], Array(n), 0); return best?.[1] ?? null; }
export function makeFountain(R, level) { const rows = { easy: 2, medium: 3, hard: 4 }[level], n = rows * (rows + 1) / 2; for (;;) { const sol = range(n).map(() => pick(R, [0, 1, 1, 2])), r = { rows, pour: 2 ** rows * (level === 'easy' ? 2 : 1), want: null }; r.want = flowing(r, sol).at(-1); if (r.want.filter(q => q).length < rows || new Set(r.want).size < 2 || sol.filter(q => q === 1).length < rows - 1 || flowing(r, sol).slice(0, -1).some(L => L.some(q => !q))) continue; const start = range(n).map(() => 1); if (served(r, start) || sol.filter((q, i) => q !== 1).length < 1) continue; r.sol = sol; r.start = start; return r; } }
