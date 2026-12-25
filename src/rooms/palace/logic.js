// Puzzle maths for the Maharaja's Palace. No three.js in here, so the tests can check it on its own.

// ---- sliding procession. A piece is [row, col, length, across]. Piece 0 is the elephant and has to reach the right-hand edge.
export const N = 6; const grid = P => { const g = new Int8Array(36).fill(-1); P.forEach(([r, c, l, h], i) => { for (let k = 0; k < l; k++) g[(r + (h ? 0 : k)) * N + c + (h ? k : 0)] = i; }); return g; };
export function canStep(P, i, d) { const [r, c, l, h] = P[i], a = h ? c : r, q = d > 0 ? a + l : a - 1; if (q < 0 || q >= N) return false; return grid(P)[h ? r * N + q : q * N + c] < 0; }
export const step = (P, i, d) => P.map((p, k) => k === i ? (p[3] ? [p[0], p[1] + d, p[2], p[3]] : [p[0] + d, p[1], p[2], p[3]]) : p);
export const out = P => P[0][1] + P[0][2] === N;
/** Shortest way home. Moves are [piece, how many squares, + or -]. Sliding a piece any distance is one move. */
export function solveSlide(P0, limit = 60000) {
  const key = P => P.map(p => p[3] ? p[1] : p[0]).join(''); const seen = new Map([[key(P0), null]]); let Q = [P0]; if (out(P0)) return [];
  while (Q.length && seen.size < limit) { const nx = []; for (const P of Q) { const k0 = key(P); for (let i = 0; i < P.length; i++) for (const d of [1, -1]) { let q = P, n = 0; while (canStep(q, i, d)) { q = step(q, i, d); n++; const k = key(q); if (seen.has(k)) continue; seen.set(k, [k0, [i, d * n]]); if (out(q)) { const L = []; let s = k; while (seen.get(s)) { const [b, m] = seen.get(s); L.unshift(m); s = b; } return L; } nx.push(q); } } } Q = nx; } return null;
}

// ---- jewel cabinet: four kinds, once in every row, column and quarter
const fits = (g, k, v) => { const r = k >> 2, c = k & 3; for (let j = 0; j < 16; j++) if (j !== k && g[j] === v && (j >> 2 === r || (j & 3) === c || ((j >> 3) === (k >> 3) && ((j & 3) >> 1) === (c >> 1)))) return false; return true; };
export function countLatin(g, cap = 2) { const k = g.indexOf(-1); if (k < 0) return 1; let n = 0; for (let v = 0; v < 4 && n < cap; v++) if (fits(g, k, v)) { g[k] = v; n += countLatin(g, cap - n); g[k] = -1; } return n; }
export const okLatin = g => g.every((v, k) => v >= 0 && fits(g, k, v));
export function makeLatin(R, givens) {
  let best = null; for (let t = 0; t < 60; t++) { const g = Array(16).fill(-1); const fill = k => { if (k === 16) return true; for (const v of R.shuffle([0, 1, 2, 3])) if (fits(g, k, v)) { g[k] = v; if (fill(k + 1)) return true; g[k] = -1; } return false; }; fill(0); const sol = [...g]; let left = 16; for (const k of R.shuffle([...Array(16).keys()])) { if (left <= givens) break; const v = g[k]; g[k] = -1; if (countLatin([...g]) !== 1) g[k] = v; else left--; } if (!best || left < best.left) best = { sol, given: g.map(v => v >= 0), left }; if (left <= givens) break; } return best;
}

// ---- treasurer's sums. Three prices, lines of [counts, total], and one question.
export function makeLedger(R, level) {
  const D = (a, b) => a + Math.floor(R() * (b - a + 1)); for (let t = 0; t < 5000; t++) {
    const n = level === 'easy' ? 2 : 3, p = [D(2, 9), D(2, 9), D(2, 9)].slice(0, n); if (new Set(p).size < n) continue;
    const L = level === 'easy' ? [[D(2, 3), 0], [1, D(1, 2)]] : level === 'medium' ? [[D(2, 3), 0, 0], [1, D(1, 2), 0], [0, 1, D(1, 2)]] : [[1, 1, 0], [0, 1, 1], [1, 0, 1]]; const o = R.shuffle([0, 1, 2].slice(0, n)); const lines = L.map(q => { const c = Array(n).fill(0); q.slice(0, n).forEach((v, i) => { c[o[i]] = v; }); return c; });
    const ask = o.map(() => D(0, 2)); if (ask.filter(v => v > 0).length < 2) continue; if (level === 'hard' && ask.some(v => !v)) continue; if (lines.some(l => l.join() === ask.join())) continue; const sum = c => c.reduce((a, v, i) => a + v * p[i], 0); const owe = sum(ask); if (owe < 11 || owe > 39) continue; return { p, lines: lines.map(c => [c, sum(c)]), ask, owe };
  } throw new Error('no ledger');
}
/** Every set of whole prices from 1 to 40 that fits the lines, as a player with a pencil would find. */
export function ledgerAnswers({ lines, ask }) { const n = ask.length, S = new Set(), rec = p => { if (p.length === n) { if (lines.every(([c, t]) => c.reduce((a, v, i) => a + v * p[i], 0) === t)) S.add(ask.reduce((a, v, i) => a + v * p[i], 0)); return; } for (let v = 1; v <= 40; v++) rec([...p, v]); }; rec([]); return S; }

// ---- perfume jugs
export const JUGS = { easy: [[[5, 3, 2], 4], [[7, 4, 3], 6], [[7, 5, 2], 4], [[8, 4, 3], 7]], medium: [[[8, 5, 3], 4], [[7, 4, 3], 5], [[9, 7, 2], 1], [[10, 7, 3], 2]], hard: [[[10, 7, 3], 5], [[11, 7, 4], 2], [[12, 7, 5], 6], [[11, 8, 3], 7]] };
export const pour = (s, cap, a, b) => { const n = Math.min(s[a], cap[b] - s[b]); if (!n || a === b) return null; const q = [...s]; q[a] -= n; q[b] += n; return q; };
export function solveJugs(s0, cap, goal) { const seen = new Map([[s0.join(), null]]); let Q = [s0]; if (s0.includes(goal)) return []; while (Q.length) { const nx = []; for (const s of Q) for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) { const q = pour(s, cap, a, b); if (!q || seen.has(q.join())) continue; seen.set(q.join(), [s.join(), [a, b]]); if (q.includes(goal)) { const L = []; let k = q.join(); while (seen.get(k)) { const [p, m] = seen.get(k); L.unshift(m); k = p; } return L; } nx.push(q); } Q = nx; } return null; }

// ---- lamp path: a walk that covers every lamp once
export const nbrs = (k, n) => { const r = k / n | 0, c = k % n; return [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]].filter(([a, b]) => a >= 0 && b >= 0 && a < n && b < n).map(([a, b]) => a * n + b); };
export function solveLamps(cells, n, path, budget = 200000) { const S = new Set(cells), P = [...path], on = new Set(P); let left = budget; const go = () => { if (P.length === cells.length) return true; if (--left < 0) return false; const at = P.at(-1); const free = k => nbrs(k, n).filter(j => S.has(j) && !on.has(j)); let dead = 0; for (const k of cells) if (!on.has(k) && !nbrs(at, n).includes(k) && free(k).length < 2 && ++dead > 1) return false; for (const k of free(at).sort((a, b) => free(a).length - free(b).length)) { P.push(k); on.add(k); if (go()) return true; P.pop(); on.delete(k); } return false; }; if (P.length) return go() ? P : null; for (const k of cells) { P.push(k); on.add(k); if (go()) return P; P.length = 0; on.clear(); } return null; }
export function makeLamps(R, n, count) { for (let t = 0; t < 4000; t++) { const P = [Math.floor(R() * n * n)], on = new Set(P); while (P.length < count) { const f = nbrs(P.at(-1), n).filter(j => !on.has(j)); if (!f.length) break; const w = R.shuffle(f).sort((a, b) => nbrs(a, n).filter(j => !on.has(j)).length - nbrs(b, n).filter(j => !on.has(j)).length); const k = R() < .7 ? w[0] : w.at(-1); P.push(k); on.add(k); } if (P.length < count) continue; let bend = 0; for (let i = 2; i < P.length; i++) if (P[i] - P[i - 1] !== P[i - 1] - P[i - 2]) bend++; if (bend < count * .4) continue; return { cells: [...P].sort((a, b) => a - b), path: P }; } throw new Error('no lamp path'); }
