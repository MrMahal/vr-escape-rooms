// Puzzle maths for Dinosaur Island. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1)), pick = (R, a) => a[Math.floor(R() * a.length)];
const near = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; if (x) o.push(i - 1); if (x < w - 1) o.push(i + 1); if (y) o.push(i - w); if (y < h - 1) o.push(i + w); return o; };
const joined = (w, h, on) => { const all = range(w * h).filter(on); if (!all.length) return true; const seen = new Set([all[0]]), q = [all[0]]; while (q.length) for (const j of near(w, h, q.pop())) if (on(j) && !seen.has(j)) { seen.add(j); q.push(j); } return seen.size === all.length; };

// ---- strata: every pit shows a few of the layers, oldest at the bottom. Put all of them in order
/** order[0] is the oldest. A pit is some of the layers, also oldest first. */
export const orders = (n, pits, most = 2) => { const under = range(n).map(() => new Set()); pits.forEach(p => p.forEach((a, i) => i && under[a].add(p[i - 1]))); const out = []; const go = L => { if (out.length >= most) return; if (L.length === n) { out.push(L); return; } for (const a of range(n)) if (!L.includes(a) && [...under[a]].every(b => L.includes(b))) go([...L, a]); }; go([]); return out; };
export const agrees = (pit, v) => pit.every((a, i) => !i || v.indexOf(pit[i - 1]) < v.indexOf(a));
export function makeStrata(R, level) {
  const n = { easy: 5, medium: 6, hard: 8 }[level], k = { easy: 3, medium: 4, hard: 5 }[level], size = { easy: [2, 3], medium: [2, 4], hard: [3, 4] }[level];
  for (;;) { const order = mix(R, range(8)).slice(0, n), at = mix(R, range(n)), pits = range(k).map(() => mix(R, range(n)).slice(0, among(R, ...size)).sort((a, b) => a - b)); if (orders(n, pits).length !== 1) continue; if (pits.some((p, i) => pits.some((q, j) => i !== j && p.every(a => q.includes(a))))) continue; if (!pits.every(p => p.some((a, i) => i && a - p[i - 1] > 1)) && level !== 'easy') continue; const P = mix(R, pits).map(p => p.map(i => order[i])), start = at.map(i => order[i]); if (P.filter(p => agrees(p, start)).length > 1) continue; return { n, order, pits: P, start }; }
}
export const sorted = (r, v) => r.pits.every(p => agrees(p, v));

// ---- names: every name fits on the board, and where two cross they share a letter
export const NAMES = ['PIP', 'FIG', 'IVY', 'FERN', 'MOSS', 'PLUM', 'SAGE', 'MINT', 'DILL', 'HAZEL', 'OLIVE', 'MAPLE', 'BASIL', 'TANSY', 'POPPY', 'CLOVER', 'PEBBLE', 'SORREL', 'WILLOW', 'NETTLE', 'ACORN', 'THISTLE', 'JUNIPER', 'BRACKEN', 'PARSLEY'];
/** slot = [x, y, across?, length] */
export const cellsOf = ([x, y, a, n]) => range(n).map(i => a ? [x + i, y] : [x, y + i]);
export function fillings(r, most = 2) {
  const grid = {}, used = new Set(), out = [], left = new Set(range(r.slots.length)), key = ([x, y]) => x + ',' + y; const put = (s, w) => { const fresh = []; cellsOf(r.slots[s]).forEach((q, i) => { if (!(key(q) in grid)) { grid[key(q)] = r.words[w][i]; fresh.push(key(q)); } }); used.add(w); left.delete(s); return fresh; }, off = (s, w, f) => { f.forEach(q => delete grid[q]); used.delete(w); left.add(s); }, can = s => range(r.words.length).filter(w => !used.has(w) && r.words[w].length === r.slots[s][3] && cellsOf(r.slots[s]).every((q, i) => (grid[key(q)] ?? r.words[w][i]) === r.words[w][i]));
  put(r.given, r.sol[r.given]); const at = { [r.given]: r.sol[r.given] }; const go = () => { if (out.length >= most) return; if (!left.size) { out.push({ ...at }); return; } let best = null; for (const s of left) { const c = can(s); if (!best || c.length < best[1].length) best = [s, c]; if (!c.length) return; } for (const w of best[1]) { const f = put(best[0], w); at[best[0]] = w; go(); delete at[best[0]]; off(best[0], w, f); } }; go(); return out;
}
export function makeNames(R, level) {
  const n = { easy: 5, medium: 7, hard: 9 }[level], [W, H] = { easy: [8, 7], medium: [9, 8], hard: [10, 9] }[level], longest = { easy: 6, medium: 7, hard: 7 }[level];
  for (;;) {
    const pool = mix(R, NAMES.filter(w => w.length <= longest)), grid = new Map(), slots = [], words = []; const key = (x, y) => x + ',' + y, free = (x, y) => !grid.has(key(x, y));
    const fitsAt = (w, x, y, a) => { let cross = 0; for (let i = -1; i <= w.length; i++) { const u = a ? x + i : x, v = a ? y : y + i; if (i < 0 || i === w.length) { if (!free(u, v)) return 0; continue; } if (!free(u, v)) { const g = grid.get(key(u, v)); if (g[0] !== w[i] || g[1] === a || g[2]) return 0; cross++; } else if (!free(a ? u : u - 1, a ? v - 1 : v) || !free(a ? u : u + 1, a ? v + 1 : v)) return 0; } return cross; };
    const lay = (w, x, y, a) => { slots.push([x, y, a, w.length]); words.push(w); [...w].forEach((ch, i) => { const k = key(a ? x + i : x, a ? y : y + i), g = grid.get(k); grid.set(k, [ch, a, !!g]); }); };
    lay(pool.find(w => w.length >= 5), 0, 0, true); let x0 = 0, y0 = 0, x1 = words[0].length, y1 = 1;
    for (const w of pool) { if (slots.length >= n) break; if (words.includes(w)) continue; const opts = []; for (let y = y0 - 6; y < y1 + 1; y++) for (let x = x0 - 6; x < x1 + 1; x++) for (const a of [true, false]) { const k = fitsAt(w, x, y, a); if (!k) continue; const X0 = Math.min(x0, x), Y0 = Math.min(y0, y), X1 = Math.max(x1, a ? x + w.length : x + 1), Y1 = Math.max(y1, a ? y + 1 : y + w.length); if (X1 - X0 <= W && Y1 - Y0 <= H) opts.push([k * 2 + R() * 1.5, x, y, a, X0, Y0, X1, Y1]); } if (!opts.length) continue; const o = opts.sort((p, q) => q[0] - p[0])[0]; lay(w, o[1], o[2], o[3]); [x0, y0, x1, y1] = o.slice(4); }
    if (slots.length < n) continue; const at = slots.map(([x, y, a, k]) => [x - x0, y - y0, a, k]), lens = words.map(w => w.length), same = range(8).some(k => lens.filter(l => l === k).length > 1); if (!same) continue; const given = lens.indexOf(Math.max(...lens)), list = mix(R, range(n)), r = { w: x1 - x0, h: y1 - y0, slots: at, words: list.map(i => words[i]), sol: range(n).map(i => list.indexOf(i)), given }; if (fillings(r).length === 1) return r;
  }
}
/** Which letters a half-filled board shows, as 'x,y' to letter. */
export const letters = (r, v) => { const g = {}; r.slots.forEach((s, i) => { if (v[i] >= 0) cellsOf(s).forEach(([x, y], k) => { g[x + ',' + y] = r.words[v[i]][k]; }); }); return g; };
export const suits = (r, v, s, w) => { if (r.words[w].length !== r.slots[s][3]) return false; const g = letters(r, v.map((q, i) => i === s || q === w ? -1 : q)); return cellsOf(r.slots[s]).every(([x, y], k) => (g[x + ',' + y] ?? r.words[w][k]) === r.words[w][k]); };
export const named = (r, v) => v.every((w, i) => w === r.sol[i]);

// ---- tracks: cross the mud stepping only on the prints in the order on the card, over and over
export function crossings(r, most = 2) { const out = [], n = r.w * r.h, seen = new Uint8Array(n); const go = (i, L) => { if (out.length >= most) return; if (i === r.to) { out.push([...L]); return; } for (const j of near(r.w, r.h, i)) if (!seen[j] && r.cell[j] === r.beat[L.length % r.beat.length]) { seen[j] = 1; L.push(j); go(j, L); L.pop(); seen[j] = 0; } }; if (r.cell[r.from] !== r.beat[0]) return out; seen[r.from] = 1; go(r.from, [r.from]); return out; }
export function makeTracks(R, level) {
  const [w, h, k, lo, hi] = { easy: [5, 4, 3, 8, 11], medium: [6, 5, 3, 12, 17], hard: [7, 6, 4, 17, 24] }[level], beat = { easy: [0, 1, 2], medium: [0, 1, 2], hard: [0, 1, 2, 3] }[level];
  for (let go = 0; ; go++) {
    const from = among(R, 0, h - 1) * w, to = among(R, 0, h - 1) * w + w - 1, L = [from], seen = new Set(L); for (let t = 0; t < 400 && L.at(-1) !== to; t++) { const o = near(w, h, L.at(-1)).filter(j => !seen.has(j) && near(w, h, j).filter(q => seen.has(q)).length < 2 + (R() < .12)); if (!o.length || L.length > hi) { L.length = 1; seen.clear(); seen.add(from); continue; } const j = pick(R, o); L.push(j); seen.add(j); } if (L.at(-1) !== to || L.length < lo || L.length > hi) continue;
    const order = mix(R, range(4)).slice(0, k), cell = range(w * h).map(() => among(R, 0, k - 1)); L.forEach((q, i) => cell[q] = beat[i % k]); const r = { w, h, from, to, beat, cell, order, sol: L }; const s = crossings(r); if (s.length === 1) return r;
  }
}
export const crossed = (r, p) => p[0] === r.from && p.at(-1) === r.to && p.every((q, i) => r.cell[q] === r.beat[i % r.beat.length]);

// ---- xray: glass plates with a few bones on each. Pick the ones that make a whole skeleton with nothing showing twice
export const shown = (r, v) => range(r.n).map(b => r.plates.reduce((k, p, i) => k + (v[i] && p.includes(b) ? 1 : 0), 0));
export const whole = (r, v) => shown(r, v).every(k => k === 1);
export const pickings = (r, most = 2) => { const out = [], m = r.plates.map(p => p.reduce((a, b) => a | 1 << b, 0)), all = (1 << r.n) - 1; const go = (have, L) => { if (out.length >= most) return; if (have === all) { out.push([...L].sort((a, b) => a - b)); return; } let b = 0; while (have >> b & 1) b++; m.forEach((q, i) => { if (q >> b & 1 && !(q & have)) { L.push(i); go(have | q, L); L.pop(); } }); }; go(0, []); return out; };
export function makeXray(R, level) {
  const n = { easy: 9, medium: 12, hard: 14 }[level], k = { easy: 3, medium: 4, hard: 5 }[level], all = { easy: 6, medium: 8, hard: 10 }[level];
  for (;;) {
    const B = mix(R, range(n)), cut = mix(R, range(n - 1)).slice(0, k - 1).map(q => q + 1).sort((a, b) => a - b), sol = [0, ...cut].map((c, i) => B.slice(c, cut[i] ?? n)); if (sol.some(p => p.length < 2 || p.length > Math.ceil(n / k) + 1)) continue; const plates = [...sol];
    for (let t = 0; t < 300 && plates.length < all; t++) { const p = mix(R, range(n)).slice(0, among(R, 2, Math.ceil(n / k) + 1)); if (plates.some(q => q.every(b => p.includes(b)) || p.every(b => q.includes(b)))) continue; plates.push(p); } if (plates.length < all) continue; const seat = mix(R, range(all)), r = { n, plates: seat.map(i => plates[i].sort((a, b) => a - b)) }; if (pickings(r).length !== 1) continue; if (range(n).some(b => r.plates.filter(p => p.includes(b)).length < 2) && level !== 'easy') continue; return { ...r, sol: pickings(r)[0] };
  }
}

// ---- eggs: too many alike in a row. Take some out, never two side by side, and keep the rest together
export const pickings2 = (n, eg, most = 2) => { const out = [], v = Array(n * n).fill(0); /* 1 stays, 2 comes out */ const ok = i => { const x = i % n, y = i / n | 0; if (v[i] === 2) return !near(n, n, i).some(j => v[j] === 2); for (let k = 0; k < n; k++) { const a = y * n + k, b = k * n + x; if (a !== i && v[a] === 1 && eg[a] === eg[i]) return false; if (b !== i && v[b] === 1 && eg[b] === eg[i]) return false; } return true; }; const go = i => { if (out.length >= most) return; if (i === n * n) { if (joined(n, n, j => v[j] === 1)) out.push(v.map(q => q === 2 ? 1 : 0)); return; } for (const q of [1, 2]) { v[i] = q; if (ok(i) && (q === 1 || joined(n, n, j => v[j] !== 2))) go(i + 1); } v[i] = 0; }; go(0); return out; };
export function makeEggs(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level], want = { easy: [3, 5], medium: [5, 8], hard: [8, 12] }[level];
  for (;;) {
    const out = Array(n * n).fill(0); for (const i of mix(R, range(n * n))) { if (near(n, n, i).some(j => out[j])) continue; out[i] = 1; if (!joined(n, n, j => !out[j]) || out.filter(Boolean).length > want[1]) out[i] = 0; } const k = out.filter(Boolean).length; if (k < want[0]) continue;
    const a = mix(R, range(n)), b = mix(R, range(n)), c = mix(R, range(n)), eg = range(n * n).map(i => c[(a[i % n] + b[i / n | 0]) % n]); for (const i of range(n * n)) if (out[i]) { const x = i % n, y = i / n | 0, L = range(n * n).filter(j => j !== i && !out[j] && (j % n === x || (j / n | 0) === y)).map(j => eg[j]); eg[i] = pick(R, L); } const s = pickings2(n, eg); if (s.length === 1) return { n, eg, sol: s[0] };
  }
}
/** Which eggs still have a twin in their row or column, and which gaps are side by side. */
export const twins = (r, v) => range(r.n * r.n).filter(i => !v[i] && range(r.n * r.n).some(j => j !== i && !v[j] && r.eg[j] === r.eg[i] && (j % r.n === i % r.n || (j / r.n | 0) === (i / r.n | 0))));
export const gaps = (r, v) => range(r.n * r.n).filter(i => v[i] && near(r.n, r.n, i).some(j => v[j]));
export const snug = (r, v) => !twins(r, v).length && !gaps(r, v).length && joined(r.n, r.n, i => !v[i]);

// ---- fence: switches at the bottom, and boxes that each do one thing with the two wires coming in
export const GATES = ['both', 'either', 'one', 'neither'];
export const gate = (g, a, b) => g === 'both' ? a && b : g === 'either' ? a || b : g === 'one' ? a !== b : !(a || b);
/** Gives every row of wires, the switches first and the lamps last. */
export const flow = (r, v) => { const L = [v.map(Boolean)]; r.rows.forEach(row => { const q = L.at(-1); L.push(row.map((g, i) => !!gate(g, q[i], q[i + 1]))); }); return L; };
export const powered = (r, v) => flow(r, v).at(-1).every(Boolean);
export const settings = r => range(1 << r.n).map(m => range(r.n).map(i => m >> i & 1)).filter(v => powered(r, v));
export function makeFence(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level], deep = { easy: 2, medium: 3, hard: 3 }[level], kinds = { easy: ['both', 'either', 'one'], medium: GATES, hard: GATES }[level];
  for (;;) { const r = { n, rows: range(deep).map(d => range(n - 1 - d).map(() => pick(R, kinds))) }; if (new Set(r.rows.flat()).size < kinds.length || r.rows.some(q => q.length > 2 && new Set(q).size < 2)) continue; const s = settings(r); if (s.length !== 1) continue; const on = s[0].filter(Boolean).length; if (on < 2 || on === n) continue; if (flow(r, Array(n).fill(0)).at(-1).filter(Boolean).length > r.rows.at(-1).length / 2) continue; return { ...r, sol: s[0] }; }
}

// ---- paddock: fence the field into pens that are all the same size, each with one animal of every kind
/** who[i] is -1 for grass, or which kind is standing there. Gives the pen each square is in. */
export function pens(r, most = 2, effort = 4e5) {
  const N = r.w * r.h, pen = Array(N).fill(-1), out = []; let work = 0; const go = k => {
    if (out.length >= most || work > effort) return; const a = pen.indexOf(-1); if (a < 0) { out.push([...pen]); return; } const tried = new Set();
    const grow = (L, kinds, edge, ban) => { if (out.length >= most || ++work > effort) return; if (L.length === r.size) { if (kinds !== (1 << r.kinds) - 1) return; const key = [...L].sort((p, q) => p - q).join(); if (tried.has(key)) return; tried.add(key); /* nobody left in a corner too small for a pen */ const seen = new Set(); for (let s = 0; s < N; s++) if (pen[s] < 0 && !seen.has(s)) { const q = [s]; seen.add(s); let c = 0; while (q.length) { const t = q.pop(); c++; for (const j of near(r.w, r.h, t)) if (pen[j] < 0 && !seen.has(j)) { seen.add(j); q.push(j); } } if (c % r.size) return; } go(k + 1); return; }
      const B = new Set(ban); for (const j of edge) { if (B.has(j) || pen[j] >= 0) continue; B.add(j); const t = r.who[j], m = t < 0 ? 0 : 1 << t; if (kinds & m) continue; if (t < 0 && L.filter(q => r.who[q] < 0).length >= r.size - r.kinds) continue; pen[j] = k; grow([...L, j], kinds | m, [...edge.filter(q => q !== j), ...near(r.w, r.h, j).filter(q => pen[q] < 0 && !edge.includes(q))], B); pen[j] = -1; } };
    pen[a] = k; const t = r.who[a]; grow([a], t < 0 ? 0 : 1 << t, near(r.w, r.h, a).filter(q => pen[q] < 0), []); pen[a] = -1; }; go(0); return work > effort ? [0, 0] : out;
}
export function makePaddock(R, level) {
  const [w, h, size, kinds] = { easy: [4, 4, 4, 3], medium: [5, 5, 5, 3], hard: [6, 6, 6, 4] }[level], N = w * h;
  for (;;) {
    const pen = Array(N).fill(-1); let ok = true; for (let k = 0; ok && pen.includes(-1); k++) { const free = range(N).filter(i => pen[i] < 0), few = i => near(w, h, i).filter(j => pen[j] < 0).length, a = free.sort((p, q) => few(p) - few(q) || R() - .5)[0]; const L = [a]; pen[a] = k; while (L.length < size) { const e = [...new Set(L.flatMap(i => near(w, h, i).filter(j => pen[j] < 0)))]; if (!e.length) { ok = false; break; } const j = mix(R, e).sort((p, q) => few(p) - few(q))[R() < .7 ? 0 : Math.floor(R() * e.length)]; pen[j] = k; L.push(j); } } if (!ok) continue;
    const box = range(N / size).some(k => { const L = range(N).filter(i => pen[i] === k); return new Set(L.map(i => i % w)).size === 1 || new Set(L.map(i => i / w | 0)).size === 1; }); if (box && R() < .8) continue;
    for (let t = 0; t < 30; t++) { const who = Array(N).fill(-1); for (const k of range(N / size)) mix(R, range(N).filter(i => pen[i] === k)).slice(0, kinds).forEach((i, q) => who[i] = q); const r = { w, h, size, kinds, who }; const s = pens(r); if (s.length === 1) return { ...r, sol: s[0] }; }
  }
}
/** The gaps a fence can go in: [a, b] are the squares on each side. */
export const edges = (w, h) => range(w * h).flatMap(i => [...(i % w < w - 1 ? [[i, i + 1]] : []), ...(i + w < w * h ? [[i, i + w]] : [])]);
/** Follow the fences round and say which pen each square is in, and which pens are right. */
export function penned(r, E, v) { const N = r.w * r.h, shut = new Set(E.flatMap(([a, b], i) => v[i] ? [a + ',' + b, b + ',' + a] : [])), pen = Array(N).fill(-1), good = []; let k = 0; for (const s of range(N)) if (pen[s] < 0) { const q = [s], L = [s]; pen[s] = k; while (q.length) { const i = q.pop(); for (const j of near(r.w, r.h, i)) if (pen[j] < 0 && !shut.has(i + ',' + j)) { pen[j] = k; q.push(j); L.push(j); } } const who = L.map(i => r.who[i]).filter(t => t >= 0); good.push(L.length === r.size && who.length === r.kinds && new Set(who).size === r.kinds); k++; } return { pen, good }; }
export const fenced = (r, E, v) => { const { good } = penned(r, E, v); return good.length === r.w * r.h / r.size && good.every(Boolean); };

// ---- planks: cross the swamp with a few planks. You can only carry one, and it has to reach exactly
/** pos = { at: stump, held: length or 0, on: ['a-b', …] } with a < b */
const keyOf = (a, b) => a < b ? a + '-' + b : b + '-' + a;
export const gapsOf = r => { const out = []; for (const a of range(r.st.length)) for (const b of range(r.st.length)) if (a < b) { const [x, y] = r.st[a], [u, v] = r.st[b]; if (x !== u && y !== v) continue; const d = Math.abs(x - u) + Math.abs(y - v); if (d > 3) continue; if (r.st.some(([p, q], i) => i !== a && i !== b && (x === u ? p === x && q > Math.min(y, v) && q < Math.max(y, v) : q === y && p > Math.min(x, u) && p < Math.max(x, u)))) continue; out.push([a, b, d]); } return out; };
const crosses = (r, a, b) => { const P = s => s.split('-').map(i => r.st[+i]), [[x, y], [u, v]] = P(a), [[p, q], [s, t]] = P(b); const ver = x === u, ver2 = p === s; if (ver === ver2) return false; const [V, H] = ver ? [[x, y, v], [q, p, s]] : [[p, q, t], [y, x, u]]; return V[0] > Math.min(H[1], H[2]) && V[0] < Math.max(H[1], H[2]) && H[0] > Math.min(V[1], V[2]) && H[0] < Math.max(V[1], V[2]); };
export const reach = (r, on, at) => { const s = new Set([at]), q = [at]; while (q.length) { const i = q.pop(); for (const k of on) { const [a, b] = k.split('-').map(Number), j = a === i ? b : b === i ? a : -1; if (j >= 0 && !s.has(j)) { s.add(j); q.push(j); } } } return s; };
export const spanOf = (r, k) => { const [a, b] = k.split('-').map(Number); return Math.abs(r.st[a][0] - r.st[b][0]) + Math.abs(r.st[a][1] - r.st[b][1]); };
/** Where the plank in hand could go. */
export const spots = (r, p, G = gapsOf(r)) => { if (!p.held) return []; const s = reach(r, p.on, p.at); return G.filter(([a, b, d]) => d === p.held && (s.has(a) || s.has(b)) && !p.on.includes(keyOf(a, b)) && !p.on.some(k => crosses(r, k, keyOf(a, b)))).map(([a, b]) => keyOf(a, b)); };
/** Which planks can be picked up. */
export const loose = (r, p) => { if (p.held) return []; const s = reach(r, p.on, p.at); return p.on.filter(k => k.split('-').some(i => s.has(+i))); };
export function swamp(r, most = 60000) {
  const G = gapsOf(r), name = p => Math.min(...reach(r, p.on, p.at)) + '|' + p.held + '|' + [...p.on].sort().join(), s0 = { at: r.from, held: 0, on: r.on }, seen = new Map([[name(s0), null]]), q = [[s0, null]]; for (let i = 0; i < q.length && i < most; i++) { const [p] = q[i], s = reach(r, p.on, p.at); if (s.has(r.to)) { const L = []; for (let k = q[i]; k[1]; k = k[1]) L.unshift(k[2]); return L; } const next = []; for (const k of loose(r, p)) { const on = p.on.filter(t => t !== k); for (const e of k.split('-').map(Number)) if (s.has(e)) next.push([{ at: e, held: spanOf(r, k), on }, ['up', k, e]]); } for (const k of spots(r, p, G)) next.push([{ at: p.at, held: 0, on: [...p.on, k] }, ['down', k]]); for (const [n, m] of next) { const k = name(n); if (!seen.has(k)) { seen.set(k, 1); q.push([n, q[i], m]); } } } return null;
}
export function makePlanks(R, level) {
  const [w, h, stumps, planks, lo, hi] = { easy: [5, 4, 9, 3, 4, 7], medium: [6, 4, 11, 3, 8, 11], hard: [6, 5, 13, 4, 12, 17] }[level];
  for (let t = 0; ; t++) {
    const from = [0, among(R, 0, h - 1)], to = [w - 1, among(R, 0, h - 1)], rest = mix(R, range(w * h)).map(i => [i % w, i / w | 0]).filter(([x, y]) => x > 0 && x < w - 1 || R() < .25).filter(q => q.join() !== from.join() && q.join() !== to.join()).slice(0, stumps - 2), st = [from, ...rest, to], r = { w, h, st, from: 0, to: st.length - 1, on: [] }; const G = gapsOf(r), first = pick(R, G.filter(g => g[0] === 0)); if (!first) continue; r.on.push(keyOf(first[0], first[1])); for (const g of mix(R, G)) { if (r.on.length >= planks) break; const k = keyOf(g[0], g[1]); if (!r.on.includes(k) && !r.on.some(q => crosses(r, q, k)) && !(g[1] === r.to)) r.on.push(k); } if (r.on.length < planks || new Set(r.on.map(k => spanOf(r, k))).size < 2) continue; const s = swamp(r, 5000); if (!s || s.length < lo || s.length > hi) continue; /* no stump that can never be used */ return { ...r, sol: s };
  }
}

// ---- ferns: she always walks to the nearest fern she can see, and when there aren't any she looks for the nest
/** wall[i] is a tree she can't see past. Gives the places she stops, and how it ends: 'nest', 'torn' between two, or 'lost'. */
export function wander(r, ferns) {
  const left = new Set(ferns), stops = [r.from]; let at = r.from; const look = (i, want) => { const x = i % r.w, y = i / r.w | 0, o = []; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (let d = 1, u = x + a, v = y + b; u >= 0 && v >= 0 && u < r.w && v < r.h; d++, u += a, v += b) { const j = v * r.w + u; if (r.wall[j]) break; if (want(j)) { o.push([d, j]); break; } } return o.sort((p, q) => p[0] - q[0]); };
  for (;;) { const o = look(at, j => left.has(j)); if (o.length > 1 && o[0][0] === o[1][0]) return { stops, end: 'torn', two: [o[0][1], o[1][1]] }; if (o.length) { at = o[0][1]; left.delete(at); stops.push(at); continue; } const n = look(at, j => j === r.to); if (n.length) { stops.push(r.to); return { stops, end: 'nest', left: left.size }; } return { stops, end: 'lost' }; }
}
export const home = (r, ferns) => wander(r, ferns).end === 'nest';
/** Every way to do it with at most k ferns. */
export function leading(r, k, most = 99) { const free = range(r.w * r.h).filter(i => !r.wall[i] && i !== r.from && i !== r.to), out = []; const go = (i, L) => { if (out.length >= most) return; if (L.length && home(r, L)) out.push([...L]); if (L.length === k) return; for (let j = i; j < free.length; j++) { L.push(free[j]); go(j + 1, L); L.pop(); } }; go(0, []); return out; }
/** Turning places between her and the nest if the ferns never got in each other's way: the fewest that could do. */
const fewest = r => { const d = Array(r.w * r.h).fill(-1), q = [r.from]; d[r.from] = 0; while (q.length) { const i = q.shift(), x = i % r.w, y = i / r.w | 0; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (let u = x + a, v = y + b; u >= 0 && v >= 0 && u < r.w && v < r.h; u += a, v += b) { const j = v * r.w + u; if (r.wall[j]) break; if (d[j] < 0) { d[j] = d[i] + 1; q.push(j); } } } return d[r.to] < 0 ? 99 : d[r.to] - 1; };
export function makeFerns(R, level) {
  const [w, h, k, most, trees] = { easy: [6, 5, 3, 12, 9], medium: [7, 5, 4, 8, 11], hard: [7, 6, 5, 6, 14] }[level];
  for (;;) { const wall = Array(w * h).fill(0), from = among(R, 0, h - 1) * w, to = among(R, 0, h - 1) * w + w - 1; mix(R, range(w * h).filter(i => i !== from && i !== to)).slice(0, trees).forEach(i => wall[i] = 1); const r = { w, h, wall, from, to, k }; const f = fewest(r); if (f < k - 1 || f > k) continue; if (leading(r, k - 1, 1).length) continue; const s = leading(r, k, most + 1); if (!s.length || s.length > most) continue; return { ...r, sol: s[0], ways: s.length }; }
}
