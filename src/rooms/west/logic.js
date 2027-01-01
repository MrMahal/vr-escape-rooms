// Puzzle maths for the Wild West Bank. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], sum = a => a.reduce((p, q) => p + q, 0), mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1)), one = (R, a) => a[Math.floor(R() * a.length)];

// ---- cattle brands: every brand is worth a number of dollars, no two the same. The rows and columns are added up
export const rowsOf = r => [...range(r.h).map(y => range(r.w).map(x => r.cell[y * r.w + x])), ...range(r.w).map(x => range(r.h).map(y => r.cell[y * r.w + x]))];
export const branded = (r, v) => rowsOf(r).every((L, i) => r.total[i] === null || sum(L.map(b => v[b])) === r.total[i]);
/** Can it be worked out a line at a time, each with only one brand you don't know yet? Gives the order, or null. */
export function brandPath(r) { const v = Array(r.k).fill(null), out = [], L = rowsOf(r); for (let go = true; go;) { go = false; for (const [i, l] of L.entries()) { if (r.total[i] === null) continue; const un = [...new Set(l.filter(b => v[b] === null))]; if (un.length !== 1) continue; v[un[0]] = (r.total[i] - sum(l.map(b => v[b] ?? 0))) / l.filter(b => b === un[0]).length; out.push([i, un[0]]); go = true; } } return v.some(q => q === null) ? null : out; }
function brandSums(r) { let n = 0; const v = [], go = () => { if (v.length === r.k) { if (branded(r, v)) n++; return; } for (let d = 1; d < 10; d++) if (!v.includes(d)) { v.push(d); go(); v.pop(); } }; go(); return n; }
export function makeBrands(R, level) {
  const [w, h, k, hide] = { easy: [3, 3, 3, 1], medium: [3, 3, 4, 2], hard: [4, 4, 5, 3] }[level];
  for (;;) { const cell = range(w * h).map(() => among(R, 0, k - 1)), v = mix(R, range(9)).slice(0, k).map(q => q + 1), r = { w, h, k, cell, v, mark: mix(R, range(6)).slice(0, k), total: [] }; if (new Set(cell).size < k || range(k).some(b => cell.filter(c => c === b).length > cell.length * .45)) continue; r.total = rowsOf(r).map(L => sum(L.map(b => v[b]))); if (Math.max(...v) < 5) continue;
    for (const i of mix(R, range(w + h)).slice(0, hide)) r.total[i] = null; const p = brandPath(r); if (!p || rowsOf(r).filter((L, i) => r.total[i] !== null && new Set(L).size === 1).length !== 1 && level !== 'hard') continue; if (level === 'hard' && (p.length < 5 || rowsOf(r).some((L, i) => r.total[i] !== null && new Set(L).size === 1) && R() < .5)) continue; if (brandSums(r) !== 1) continue; return r; }
}

// ---- patience: fill the gaps so that every row of five is the hand on its sign. A card is [number 1 to 13, suit 0 to 3]
export const HANDS = { pair: 'A PAIR', two: 'TWO PAIRS', three: 'THREE ALIKE', run: 'FIVE IN A ROW', suit: 'ALL ONE SUIT', full: 'THREE AND TWO', four: 'FOUR ALIKE' };
export function handOf(c) { const n = {}; c.forEach(([v]) => n[v] = (n[v] ?? 0) + 1); const k = Object.values(n).sort((a, b) => b - a).join(''), v = c.map(q => q[0]).sort((a, b) => a - b), one = c.every(q => q[1] === c[0][1]), run = k === '11111' && (v[4] - v[0] === 4 || v.join() === '1,10,11,12,13'); return run && one ? 'both' : run ? 'run' : one ? 'suit' : { 41: 'four', 32: 'full', 311: 'three', 221: 'two', 2111: 'pair' }[k] ?? 'none'; }
/** r.rows[i] = { kind, cards: five cards with null for a gap }. put = which spare goes in each gap, in reading order. */
export const gapsOf = r => r.rows.flatMap((q, i) => q.cards.flatMap((c, j) => c ? [] : [[i, j]]));
export const dealt = (r, put) => { const g = gapsOf(r); return put.length === g.length && put.every(v => v !== null && v !== undefined) && new Set(put).size === put.length && r.rows.every((q, i) => handOf(q.cards.map((c, j) => c ?? r.spare[put[g.findIndex(([a, b]) => a === i && b === j)]])) === q.kind); };
export function deals(r, most = 2) { const by = r.rows.map(q => q.cards.filter(c => !c).length), out = []; const go = (i, used, put) => { if (out.length >= most) return; if (i === r.rows.length) { out.push(put); return; } const q = r.rows[i], have = q.cards.filter(Boolean), pick = (from, got) => { if (got.length === by[i]) { if (handOf([...have, ...got.map(s => r.spare[s])]) === q.kind) go(i + 1, new Set([...used, ...got]), [...put, ...got]); return; } for (let s = from; s < r.spare.length; s++) if (!used.has(s)) pick(s + 1, [...got, s]); }; pick(0, []); }; go(0, new Set(), []); return out; }
export function makeCards(R, level) {
  const [n, gaps, extra, kinds] = { easy: [3, [1, 1, 1], 1, ['pair', 'three', 'run', 'suit', 'four']], medium: [4, [1, 1, 1, 2], 1, ['two', 'three', 'run', 'suit', 'full', 'four']], hard: [5, [1, 1, 2, 2, 1], 2, ['two', 'three', 'run', 'suit', 'full', 'four', 'pair']] }[level];
  const deal = (kind, left) => { for (let t = 0; t < 500; t++) { const L = mix(R, left); let c; if (kind === 'run') { const a = among(R, 1, 10); c = range(5).map(i => L.find(q => q[0] === (a + i - 1) % 13 + 1)); } else if (kind === 'suit') { const s = among(R, 0, 3); c = L.filter(q => q[1] === s).slice(0, 5); } else { const want = { pair: [2, 1, 1, 1], two: [2, 2, 1], three: [3, 1, 1], full: [3, 2], four: [4, 1] }[kind]; c = mix(R, range(13)).slice(0, want.length).flatMap((v, i) => { const q = L.filter(z => z[0] === v + 1).slice(0, want[i]); return q.length === want[i] ? q : [undefined]; }); } if (c.length === 5 && c.every(Boolean) && handOf(c) === kind) return c; } return null; };
  for (;;) { let left = range(52).map(i => [i % 13 + 1, Math.floor(i / 13)]); const K = mix(R, kinds).slice(0, n), G = mix(R, gaps), rows = [], spare = []; let ok = true;
    for (const [i, kind] of K.entries()) { const c = deal(kind, left); if (!c) { ok = false; break; } left = left.filter(q => !c.includes(q)); const show = kind === 'run' ? c : kind === 'suit' ? [...c].sort((a, b) => a[0] - b[0]) : c, out = mix(R, range(5)).slice(0, G[i]); out.forEach(j => spare.push(show[j])); rows.push({ kind, cards: show.map((q, j) => out.includes(j) ? null : q) }); } if (!ok) continue;
    const r = { rows, spare: mix(R, [...spare, ...mix(R, left).slice(0, extra)]) }, S = deals(r, 2); if (S.length !== 1) continue; const loose = r.rows.filter(q => { const g = q.cards.filter(c => !c).length, have = q.cards.filter(Boolean); return g > 1 || r.spare.filter(s => handOf([...have, s]) === q.kind).length > 1; }).length; if (loose < (level === 'easy' ? 1 : 2)) continue;
    r.sol = S[0]; return r; }
}

// ---- the corral: a horse in every row, every column and every pen, and no two next to each other, not even at the corners
const near = (n, a, b) => Math.abs(a % n - b % n) < 2 && Math.abs(Math.floor(a / n) - Math.floor(b / n)) < 2;
export const penned = (r, at) => at.length === r.n && new Set(at.map(i => i % r.n)).size === r.n && new Set(at.map(i => Math.floor(i / r.n))).size === r.n && new Set(at.map(i => r.pen[i])).size === r.n && at.every((a, i) => at.every((b, j) => i === j || !near(r.n, a, b)));
export function herds(r, most = 2) { const { n, pen } = r, out = [], c = [], go = (y, pens) => { if (out.length >= most) return; if (y === n) { out.push(c.map((x, i) => i * n + x)); return; } for (let x = 0; x < n; x++) { if (c.includes(x) || y && Math.abs(c[y - 1] - x) < 2 || pens & 1 << pen[y * n + x]) continue; c.push(x); go(y + 1, pens | 1 << pen[y * n + x]); c.pop(); } }; go(0, 0); return out; }
export function makeCorral(R, level) {
  const n = { easy: 5, medium: 6, hard: 7 }[level], sides = i => [i % n && i - 1, i % n < n - 1 && i + 1, i >= n && i - n, i < n * (n - 1) && i + n].filter(v => v !== false);
  for (;;) { const c = []; while (c.length < n) { const o = range(n).filter(x => !c.includes(x) && (!c.length || Math.abs(c.at(-1) - x) > 1)); if (!o.length) c.length = 0; else c.push(one(R, o)); } const sol = c.map((x, y) => y * n + x), pen = Array(n * n).fill(-1); sol.forEach((i, k) => pen[i] = k); const pull = range(n).map(() => .25 + R() * R() * 3);
    for (let left = n * n - n; left;) { const o = range(n * n).filter(i => pen[i] < 0 && sides(i).some(j => pen[j] >= 0)); const i = one(R, o), P = sides(i).filter(j => pen[j] >= 0).map(j => pen[j]), t = sum(P.map(p => pull[p])); let q = R() * t, k = 0; while ((q -= pull[P[k]]) > 0 && k < P.length - 1) k++; pen[i] = P[k]; left--; }
    const size = range(n).map(k => pen.filter(p => p === k).length); if (Math.max(...size) > n * 2.2 || level !== 'easy' && Math.min(...size) < 2 && R() < .6) continue; const r = { n, pen, sol }; if (herds(r, 2).length === 1) return r; }
}

// ---- the folding map. Each square has a front and a back. Every fold turns the outside row or column over onto its neighbour. A face shows quarter q (0 to 3) of the star, or one of the other marks, and may be upside down
/** A layer is { c: square, f: 0 front or 1 back, t: 1 if it's upside down }. Backs are drawn the way you'd see them after turning the sheet over like a page. */
export const flat = r => range(r.h).map(y => range(r.w).map(x => [{ c: y * r.w + x, f: 0, t: 0 }]));
export function fold(S, d) { const h = S.length, w = S[0].length, over = (a, b, tip) => [...b, ...[...a].reverse().map(l => ({ c: l.c, f: 1 - l.f, t: tip ? 1 - l.t : l.t }))]; if (d === 'L' || d === 'R') { if (w < 3) return null; return S.map(r => d === 'L' ? [over(r[0], r[1], false), ...r.slice(2)] : [...r.slice(0, -2), over(r.at(-1), r.at(-2), false)]); } if (h < 3) return null; return d === 'U' ? [S[0].map((a, x) => over(a, S[1][x], true)), ...S.slice(2)] : [...S.slice(0, -2), S.at(-1).map((a, x) => over(a, S.at(-2)[x], true))]; }
export const folded = (r, S) => S.length === 2 && S[0].length === 2 && S.every((R, y) => R.every((l, x) => { const a = l.at(-1), p = r.face[a.f][a.c]; return p[0] === y * 2 + x && (p[1] + a.t) % 2 === 0; }));
export const foldAll = (r, s) => s.reduce((S, d) => S && fold(S, d), flat(r));
export function foldings(r) { const out = [], go = (S, s) => { if (S.length === 2 && S[0].length === 2) { if (folded(r, S)) out.push(s); return; } for (const d of 'LRUD') { const T = fold(S, d); if (T) go(T, [...s, d]); } }; go(flat(r), []); return out; }
export function makeFold(R, level) {
  const [w, h] = { easy: [4, 2], medium: [4, 3], hard: [4, 4] }[level], n = w - 2 + h - 2;
  for (;;) { const s = []; let S = flat({ w, h }); while (s.length < n) { const d = one(R, [...'LRUD']), T = fold(S, d); if (T) { S = T; s.push(d); } } const top = S.flatMap(q => q.map(l => l.at(-1))); if (top.filter(l => l.f).length < 2) continue; const face = [0, 1].map(() => range(w * h).map(() => [R() < .62 ? among(R, 0, 3) : among(R, 4, 6), R() < .3 ? 1 : 0])); top.forEach((l, i) => face[l.f][l.c] = [i, l.t]); const r = { w, h, face, sol: s }, A = foldings(r); const all = level === 'easy' ? 4 : level === 'medium' ? 24 : 96; if (A.length > Math.max(1, all * .05) || folded(r, flat(r).slice(0, 2).map(q => q.slice(0, 2)))) continue; r.ways = A.length; return r; }
}

// ---- wanted: every witness drew the face, and the stamp says how many things they got right
export const PARTS = ['hat', 'eyes', 'moustache', 'scarf'], rights = (a, b) => a.filter((v, i) => v === b[i]).length, caught = (r, f) => r.saw.every(s => rights(s.face, f) === s.n);
export const faces = (r) => { const out = []; const go = a => { if (a.length === r.p) { if (caught(r, a)) out.push(a); return; } for (let v = 0; v < r.m; v++) go([...a, v]); }; go([]); return out; };
export function makeWanted(R, level) {
  const [p, m, most, fix] = { easy: [3, 3, 3, 1], medium: [4, 3, 4, 0], hard: [4, 4, 5, 0] }[level];
  for (;;) { const sol = range(p).map(() => among(R, 0, m - 1)), saw = []; while (saw.length < most) { const f = range(p).map(() => among(R, 0, m - 1)), n = rights(f, sol); if (n > 2 || n === p || fix && n > 1 || saw.some(s => s.face.join() === f.join()) || saw.filter(s => s.n === n).length > (n === 0 ? 0 : 3)) continue; saw.push({ face: f, n }); } const r = { p, m, sol, saw, start: range(p).map(() => among(R, 0, m - 1)) }; if (rights(r.start, sol) > 1 || faces(r).length !== 1) continue; if (range(saw.length).some(i => faces({ ...r, saw: saw.filter((_, j) => j !== i) }).length === 1)) continue; return r; }
}

// ---- the cattle trail: ride 1, 2, 3... through every square once, never cornerwise, and be on each painted number when its turn comes
export const stepsFrom = (r, i) => [i % r.w && i - 1, i % r.w < r.w - 1 && i + 1, i >= r.w && i - r.w, i < r.w * (r.h - 1) && i + r.w].filter(v => v !== false && !r.rock.includes(v));
export const rode = (r, P) => P.length === r.len && new Set(P).size === r.len && P.every((i, k) => !r.rock.includes(i) && (!k || stepsFrom(r, P[k - 1]).includes(i)) && (r.num[i] === null || r.num[i] === k + 1)) && r.num.every((n, i) => n === null || P[n - 1] === i);
export function rides(r, most = 2, P = [r.num.indexOf(1)]) {
  const out = [], at = Array(r.len + 1).fill(-1); r.num.forEach((n, i) => { if (n) at[n] = i; }); const nextN = range(r.len + 1).map(k => { for (let n = k + 1; n <= r.len; n++) if (at[n] >= 0) return n; return 0; }), on = new Uint8Array(r.w * r.h), far = (a, b) => Math.abs(a % r.w - b % r.w) + Math.abs(Math.floor(a / r.w) - Math.floor(b / r.w)); P = [...P]; if (P.some((i, k) => r.num[i] !== null && r.num[i] !== k + 1)) return []; P.forEach(i => on[i] = 1); let work = 0;
  const go = () => { if (out.length >= most || ++work > 400000) return; const k = P.length, i = P[k - 1]; if (k === r.len) { out.push([...P]); return; } const nn = nextN[k]; if (nn && far(i, at[nn]) > nn - k) return;
    // a square with no way in is a dead end, and so are two with only one
    let odd = 0; for (let j = 0; j < on.length; j++) if (!on[j] && !r.rock.includes(j)) { let f = 0; for (const q of stepsFrom(r, j)) if (!on[q] || q === i) f++; if (!f || f < 2 && ++odd > 1) return; }
    for (const j of stepsFrom(r, i)) { if (on[j] || at[k + 1] >= 0 && at[k + 1] !== j || r.num[j] !== null && r.num[j] !== k + 1) continue; on[j] = 1; P.push(j); go(); P.pop(); on[j] = 0; } }; go(); return work > 400000 ? [...out, null] : out;
}
export function makeTrail(R, level) {
  const [w, h, rocks, keep] = { easy: [5, 4, 2, 6], medium: [6, 5, 3, 7], hard: [7, 6, 4, 8] }[level];
  for (;;) { const rock = []; while (rock.length < rocks) { const i = among(R, 0, w * h - 1); if (!rock.some(j => near(w, i, j)) ) rock.push(i); } const len = w * h - rocks, free = range(w * h).filter(i => !rock.includes(i)), r = { w, h, rock, len, num: Array(w * h).fill(null) };
    // a random walk that likes tight corners, tried a few times, then tidied by turning its tail round
    let P = [one(R, free)], on = new Set(P); for (let t = 0; t < 6000 && P.length < len; t++) { const N = stepsFrom(r, P.at(-1)).filter(j => !on.has(j)); if (N.length) { /* each one is weighed once: rolling dice inside a sort gives different games on different devices */ const k = N.map(a => stepsFrom(r, a).filter(j => !on.has(j)).length + R() * 1.2), q = N[k.indexOf(Math.min(...k))]; P.push(q); on.add(q); } else { const e = P.at(-1), j = one(R, stepsFrom(r, e).filter(q => q !== P.at(-2))); if (j === undefined) { P.reverse(); continue; } const k = P.indexOf(j); P = [...P.slice(0, k + 1), ...P.slice(k + 1).reverse()]; if (R() < .1) P.reverse(); } } if (P.length < len) continue;
    P.forEach((i, k) => r.num[i] = k + 1); r.sol = P; let left = len; for (const k of mix(R, range(len - 2).map(k => k + 1))) { if (left <= keep) break; r.num[P[k]] = null; const S = rides(r, 2); if (S.length === 1 && S[0]) left--; else r.num[P[k]] = k + 1; } if (left > keep + 4) continue; return r; }
}

// ---- one lamp, one narrow tunnel: two can go at a time, and a pair walks as slowly as the slower one. Somebody has to bring the lamp back
/** s = [who's still inside as bits, lamp: 1 inside or 0 outside, minutes used] */
export function walk(r, s, who) { const [m, l, t] = s; if (!who.length || who.length > 2 || who.some(i => !!(m & 1 << i) !== !!l)) return null; const T = t + Math.max(...who.map(i => r.min[i])); if (T > r.oil) return null; return [who.reduce((q, i) => q ^ 1 << i, m), 1 - l, T]; }
export function quickest(r, s = [(1 << r.min.length) - 1, 1, 0]) { const D = new Map([[s[0] * 2 + s[1], [s[2], null]]]), Q = [[s[0], s[1], s[2]]]; while (Q.length) { Q.sort((a, b) => b[2] - a[2]); const [m, l, t] = Q.pop(), k = m * 2 + l; if (D.get(k)[0] < t) continue; if (!m) { const P = []; let c = k; while (D.get(c)[1]) { const [p, w] = D.get(c)[1]; P.unshift(w); c = p; } return { t, path: P }; } const H = range(r.min.length).filter(i => !!(m & 1 << i) === !!l); for (const w of [...H.map(i => [i]), ...H.flatMap((a, x) => H.slice(x + 1).map(b => [a, b]))]) { const M = w.reduce((q, i) => q ^ 1 << i, m), T = t + Math.max(...w.map(i => r.min[i])), K = M * 2 + 1 - l; if (!D.has(K) || D.get(K)[0] > T) { D.set(K, [T, [k, w]]); Q.push([M, 1 - l, T]); } } } return null; }
/** What you'd need if the quickest one always did the fetching. */
const plain = m => { const s = [...m].sort((a, b) => a - b), n = s.length; return sum(s.slice(1)) + s[0] * (n - 2); };
export function makeLamp(R, level) { for (;;) { const n = { easy: 3, medium: 4, hard: 5 }[level], min = mix(R, range(level === 'hard' ? 12 : 10)).slice(0, n).map(v => v + 1).sort((a, b) => a - b); if (level === 'easy') { if (min[0] > 3 || min[2] < 5 || sum(min) > 18) continue; return { min, oil: quickest({ min }).t }; } const q = quickest({ min }); if (min[1] > 4 || q.t >= plain(min) || min.at(-1) < 7) continue; return { min, oil: q.t }; } }

// ---- cowbells: hang them from the lowest note to the highest. Notes are half steps above the lowest bell
export const ringing = (r, hang) => hang.length === r.note.length && hang.every((b, i) => b !== null && (!i || r.note[b] > r.note[hang[i - 1]]));
export function makeBells(R, level) { const [n, gap] = { easy: [4, [3, 4, 5]], medium: [5, [2, 3, 4]], hard: [6, [1, 2, 3]] }[level]; for (;;) { const up = [0]; while (up.length < n) up.push(up.at(-1) + one(R, gap)); if (up.at(-1) > 15) continue; const o = mix(R, range(n)), note = o.map(i => up[i]), size = level === 'easy' ? note.map(v => n - 1 - up.indexOf(v)) : mix(R, range(n)); if (note.every((v, i) => !i || v > note[i - 1]) || level !== 'easy' && note.every((v, i) => up.indexOf(v) === n - 1 - size[i])) continue; return { note, size, sol: range(n).sort((a, b) => note[a] - note[b]) }; } }

// ---- two mustangs: Pepper goes where you say, and Salt does the same in a mirror. Get both of them through the gate at once
export const WAYS = { N: [0, -1], S: [0, 1], W: [-1, 0], E: [1, 0] };
/** r.wall holds 'a,b' for a fence between squares a < b. s = [Pepper, Salt]. */
const blocked = (r, a, b) => r.wall.includes(`${Math.min(a, b)},${Math.max(a, b)}`), step = (r, i, [dx, dy]) => { const x = i % r.w + dx, y = Math.floor(i / r.w) + dy; if (x < 0 || y < 0 || x >= r.w || y >= r.h) return i; const j = y * r.w + x; return r.rock.includes(j) || blocked(r, i, j) ? i : j; };
export function gallop(r, [a, b], d) { const [dx, dy] = WAYS[d]; let p = step(r, a, [dx, dy]), q = step(r, b, [-dx, dy]); if (p === q || p === b && q === a) { if (p === b && q === b) p = a; else if (q === a && p === a) q = b; else { p = a; q = b; } } return [p, q]; }
export const home = (r, s) => s[0] === r.goal[0] && s[1] === r.goal[1];
export function route(r, s = r.start) { const key = q => q[0] * 100 + q[1], from = new Map([[key(s), null]]); let Q = [s]; while (Q.length) { const N = []; for (const q of Q) { if (home(r, q)) { const P = []; let c = key(q); while (from.get(c)) { P.unshift(from.get(c)[1]); c = from.get(c)[0]; } return P; } for (const d of 'NSWE') { const t = gallop(r, q, d), k = key(t); if (!from.has(k)) { from.set(k, [key(q), d]); N.push(t); } } } Q = N; } return null; }
export function makeMustangs(R, level) {
  const [w, h, rocks, walls, lo, hi] = { easy: [5, 4, 3, 1, 5, 8], medium: [6, 5, 4, 4, 9, 13], hard: [7, 5, 5, 6, 14, 20] }[level];
  for (;;) { const c = mix(R, range(w * h)), g = among(R, 0, w - 1), goal = R() < .5 ? [g, w - 1 - g] : [g, among(R, 0, w - 1)]; if (goal[0] === goal[1]) continue; const pool = c.filter(i => !goal.includes(i)), rock = pool.splice(0, rocks), low = pool.filter(i => i >= w * 2), start = low.slice(0, 2); if (start.length < 2) continue; const wall = []; while (wall.length < walls) { const a = among(R, 0, w * h - 1), b = R() < .5 ? a + 1 : a + w; if (b < w * h && (b !== a + 1 || a % w < w - 1) && !wall.includes(`${a},${b}`)) wall.push(`${a},${b}`); }
    const r = { w, h, rock, wall, start, goal }, P = route(r); if (!P || P.length < lo || P.length > hi || new Set(P).size < 3) continue; r.best = P.length; return r; }
}
