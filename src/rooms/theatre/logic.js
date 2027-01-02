// The nine puzzles of the Magician's Theatre: making them, checking them and working out what to say next.
import { rudeGrid } from '../../core/clean.js';
const range = n => [...Array(n).keys()], shuffle = (L, R) => { L = [...L]; for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } return L; }, pick = (L, R) => L[Math.floor(R() * L.length)];

// ---- 1. mind-reading cards. Card i holds every number with that bit in it, so the first numbers of the right cards add up to the answer.
export const cardNumbers = (i, bits) => range(1 << bits).filter(v => v >> i & 1);
export function makeMinds(R, lv) {
  const bits = { easy: 4, medium: 5, hard: 6 }[lv], n = { easy: 3, medium: 3, hard: 4 }[lv], L = shuffle(range(1 << bits).filter(v => { const k = range(bits).filter(i => v >> i & 1).length; return k >= 2 && k < bits; }), R).slice(0, n);
  return { bits, n, want: L, order: shuffle(range(bits), R), last: (1 << bits) - 1 };
}
export const read = (M, v) => M.want.every((w, i) => v[i] === w);

// ---- 2. the light-up sign. A whole row or column slides along by one, and what falls off one end comes back on at the other.
const FOUR = ['WAND', 'DOVE', 'HATS', 'CARD', 'ROSE', 'COIN', 'CAPE', 'SILK', 'STAR', 'ROPE', 'MASK', 'TRAP', 'PUFF', 'GONE'], FIVE = ['MAGIC', 'WANDS', 'DOVES', 'CARDS', 'TRICK', 'STAGE', 'CLOAK', 'SILKS', 'ROSES', 'COINS', 'SMOKE', 'GHOST'];
/** way: [0, row, 1 or -1] slides a row right or left, [1, column, 1 or -1] slides a column down or up. */
export function slide(w, h, g, [col, i, d]) { const a = [...g], n = col ? h : w, at = k => col ? k * w + i : i * w + k; for (let k = 0; k < n; k++) a[at((k + d + n) % n)] = g[at(k)]; return a; }
export const slides = (w, h) => [...range(h).flatMap(i => [[0, i, 1], [0, i, -1]]), ...range(w).flatMap(i => [[1, i, 1], [1, i, -1]])];
export function makeMarquee(R, lv) {
  const [w, h, k] = { easy: [4, 3, 3], medium: [4, 4, 4], hard: [5, 4, 5] }[lv], words = shuffle(w === 4 ? FOUR : FIVE, R).slice(0, h), goal = words.join('').split(''), W = slides(w, h);
  for (;;) { let g = goal; const did = []; while (did.length < k) { const m = pick(W, R), p = did.at(-1); if (p && p[0] === m[0] && (p[1] === m[1] || did.length > 1 && did.at(-2)[0] === m[0])) continue; g = slide(w, h, g, m); did.push(m); } if (rudeGrid(g, w)) continue; const s = sort(w, h, g, goal, k); if (s && s.length >= k - (lv === 'easy' ? 1 : 1)) return { w, h, words, goal, start: g, k: s.length }; }
}
/** The shortest way home, worked out from both ends at once. Gives null if it's further than `far` slides. */
export function sort(w, h, g, goal, far = 7) {
  const W = slides(w, h), key = a => a.join(''), A = new Map([[key(g), []]]), B = new Map([[key(goal), []]]); if (key(g) === key(goal)) return []; let FA = [g], FB = [goal], done = 0;
  while (done < far) { const fore = FA.length <= FB.length, F = fore ? FA : FB, S = fore ? A : B, O = fore ? B : A, next = []; for (const a of F) { const p = S.get(key(a)); for (const m of W) { const b = slide(w, h, a, m), q = key(b); if (S.has(q)) continue; const path = fore ? [...p, m] : [[m[0], m[1], -m[2]], ...p]; S.set(q, path); const o = O.get(q); if (o) return fore ? [...path, ...o] : [...o, ...path]; next.push(b); } } if (fore) FA = next; else FB = next; done++; if (next.length > 60000) return null; }
  return null;
}

// ---- 3. a deal. The top card goes on the table, and so many after it go underneath, and so on till they're all down.
export function dealt(L, under) { const q = [...L], out = []; while (q.length) { out.push(q.shift()); for (let i = 0; i < under && q.length > 1; i++) q.push(q.shift()); } return out; }
/** How the packet has to be stacked, from the top down. */
export const stacked = (n, under) => { const d = dealt(range(n), under), a = Array(n); d.forEach((slot, k) => { a[slot] = k; }); return a; };
export function makeDeal(R, lv) { const n = { easy: 5, medium: 7, hard: 9 }[lv], under = lv === 'hard' ? 2 : 1, sol = stacked(n, under); for (;;) { const start = shuffle(range(n), R); if (start.filter((c, i) => c === sol[i]).length <= 1) return { n, under, sol, start, suit: Math.floor(R() * 4) }; } }
export const inOrder = (D, L) => dealt(L, D.under).every((c, i) => c === i);

// ---- 4. linking rings. At each place where two rings cross, one is on top. Two rings are joined if it's a different one each time.
export const meets = (a, b) => { const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy); if (d >= a.r + b.r || d <= Math.abs(a.r - b.r)) return []; const k = (d * d + a.r * a.r - b.r * b.r) / (2 * d), h = Math.sqrt(Math.max(0, a.r * a.r - k * k)), mx = a.x + dx * k / d, my = a.y + dy * k / d; return [[mx - dy * h / d, my + dx * h / d], [mx + dy * h / d, my - dx * h / d]]; };
const covers = (n, E, k) => { const out = [], go = (i, c, set) => { const e = E.find(([a, b]) => !set.has(a) && !set.has(b)); if (!e) { if (set.size === k) out.push([...set].sort((a, b) => a - b).join()); else if (set.size < k) range(n).filter(v => !set.has(v)).forEach(v => go(i + 1, c, new Set([...set, v]))); return; } if (set.size >= k) return; for (const v of e) go(i + 1, c, new Set([...set, v])); }; go(0, 0, new Set()); return [...new Set(out)].map(s => s ? s.split(',').map(Number) : []); };
export function makeRings(R, lv) {
  const [n, k, w, h] = { easy: [6, 2, 2.3, 1.5], medium: [8, 3, 2.9, 1.7], hard: [10, 4, 3.4, 1.9] }[lv];
  for (let t = 0; ; t++) {
    // one ring at a time, and never with two crossings so close that you couldn't tell which was which
    const C = [], X = []; for (let s = 0; C.length < n && s < 500; s++) { const q = { x: (R() - .5) * (w - 1), y: (R() - .5) * (h - 1), r: .42 + .10 * R() }, j = C.length; if (!C.every(c => { const d = Math.hypot(c.x - q.x, c.y - q.y); return d > .36 && (d < (c.r + q.r) * .93 || d > c.r + q.r + .07); })) continue; const N = C.flatMap((c, i) => meets(c, q).map((p, m) => ({ i, j, m, p }))); if (j && !N.length) continue; if (N.some((a, u) => X.some(b => Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1]) < .125) || N.some((b, v) => v > u && Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1]) < .125))) continue; C.push(q); X.push(...N); } if (C.length < n) continue;
    const P = [...new Set(X.map(x => x.i + '-' + x.j))].map(s => s.split('-').map(Number)); if (P.length < n || range(n).some(i => !P.some(p => p.includes(i)))) continue;
    const linked = P.map(() => R() < (lv === 'hard' ? .52 : .56)), E = P.filter((_, i) => linked[i]); if (E.length < k + 2 || P.length - E.length < 2) continue; const min = range(k).some(q => covers(n, E, q).length), S = min ? [] : covers(n, E, k); if (S.length !== 1) continue;
    X.forEach(x => { const q = P.findIndex(p => p[0] === x.i && p[1] === x.j); x.top = x.m === 0 ? (P[q].top ??= R() < .5 ? x.i : x.j) : linked[q] ? (P[q].top === x.i ? x.j : x.i) : P[q].top; });
    return { n, k, w, h, C, X: X.map(({ i, j, p, top }) => ({ i, j, p, top })), P: P.map(p => [p[0], p[1]]), E: E.map(p => [p[0], p[1]]), sol: S[0] };
  }
}
/** Two rings are joined when neither is on top both times. */
export const joined = (G, a, b) => { const x = G.X.filter(q => q.i === a && q.j === b || q.i === b && q.j === a); return x.length === 2 && x[0].top !== x[1].top; };
export const loose = (G, off) => off.length <= G.k && G.P.every(([a, b]) => off.includes(a) || off.includes(b) || !joined(G, a, b));
export const ringCovers = G => covers(G.n, G.E, G.k);

// ---- 5. the cloak. Every piece has one gold button, and looks the same turned upside down about it. A button sits at (x, y) in half squares.
const twin = (G, i, b) => { const x = b[0] - (i % G.w), y = b[1] - (i / G.w | 0); return x < 0 || y < 0 || x >= G.w || y >= G.h ? -1 : y * G.w + x; };
const own = (G, b) => { const xs = b[0] % 2 ? [(b[0] - 1) / 2, (b[0] + 1) / 2] : [b[0] / 2], ys = b[1] % 2 ? [(b[1] - 1) / 2, (b[1] + 1) / 2] : [b[1] / 2]; return ys.flatMap(y => xs.map(x => y * G.w + x)); };
const nb = (G, i) => { const x = i % G.w, y = i / G.w | 0, L = []; if (x) L.push(i - 1); if (x < G.w - 1) L.push(i + 1); if (y) L.push(i - G.w); if (y < G.h - 1) L.push(i + G.w); return L; };
/** Every way of cutting it up, up to `most`. Each square works out which buttons it could still belong to. */
export function cuttings(G, most = 2, budget = 20000) {
  const n = G.w * G.h, K = G.dots.length, out = [], N = range(n).map(i => nb(G, i)), TW = G.dots.map(b => range(n).map(i => twin(G, i, b))), O = G.dots.map(b => own(G, b)), one = m => (m & m - 1) === 0, count = m => { let c = 0; for (; m; m &= m - 1) c++; return c; }, seen = new Int32Array(n); let left = budget, stamp = 0;
  const D0 = new Int32Array(n); TW.forEach((w, k) => w.forEach((j, i) => { if (j >= 0) D0[i] |= 1 << k; })); O.forEach((o, k) => o.forEach(i => { D0[i] = 1 << k; }));
  const tidy = D => { for (let again = true; again;) { again = false;
    for (let k = 0; k < K; k++) { const b = 1 << k, w = TW[k], q = [...O[k]]; stamp++; for (const i of q) seen[i] = stamp; while (q.length) for (const j of N[q.pop()]) if (seen[j] !== stamp && D[j] & b && D[w[j]] & b) { seen[j] = stamp; q.push(j); } /* only squares that can be walked to from the button */ for (let i = 0; i < n; i++) if (D[i] & b && seen[i] !== stamp) { D[i] &= ~b; again = true; if (!D[i]) return false; } }
    for (let i = 0; i < n; i++) if (one(D[i])) { const k = 31 - Math.clz32(D[i]), j = TW[k][i]; if (!(D[j] & D[i])) return false; if (D[j] !== D[i]) { D[j] = D[i]; again = true; } } } return true; };
  const go = D => { if (out.length >= most || --left < 0 || !tidy(D)) return; let b = -1, c = 99; for (let i = 0; i < n; i++) if (!one(D[i])) { const q = count(D[i]); if (q < c) { b = i; c = q; } } if (b < 0) { out.push([...D].map(m => 31 - Math.clz32(m))); return; } for (let k = 0; k < K; k++) if (D[b] >> k & 1) { const E = D.slice(); E[b] = 1 << k; go(E); } }; go(D0); return left < 0 ? [...out, null, null] : out;
}
export function makeCloak(R, lv) {
  const [w, h, lo, hi] = { easy: [5, 5, 5, 7], medium: [6, 6, 7, 10], hard: [7, 7, 8, 13] }[lv], n = w * h, G = { w, h }, most = { easy: 7, medium: 9, hard: 11 }[lv];
  for (;;) {
    const a = Array(n).fill(-1), dots = []; let ok = true;
    while (a.includes(-1)) { const i = pick(range(n).filter(i => a[i] < 0), R), x = i % w, y = i / w | 0, big = R() < .86; let c = [2 * x, 2 * y]; if (big) { const d = pick([[0, 0], [1, 0], [0, 1], [1, 1]], R); c = [c[0] + d[0], c[1] + d[1]]; } if (c[0] > 2 * w - 2 || c[1] > 2 * h - 2) continue; if (dots.length > hi) { ok = false; break; } const k = dots.length, mine = own(G, c); if (mine.some(j => a[j] >= 0)) { if (R() < .1) { dots.push([2 * x, 2 * y]); a[i] = k; } continue; } mine.forEach(j => { a[j] = k; }); dots.push(c); const size = 3 + Math.floor(R() * (most - 1)); for (let t = 0; t < 40 && a.filter(v => v === k).length < size; t++) { const f = range(n).filter(j => a[j] < 0 && nb(G, j).some(q => a[q] === k)); if (!f.length) break; const j = pick(f, R), q = twin(G, j, c); if (q < 0 || a[q] >= 0) continue; a[j] = a[q] = k; } if (dots.length > hi) break; }
    if (!ok || dots.length < lo || dots.length > hi) continue; const size = dots.map((_, k) => a.filter(v => v === k).length); if (size.filter(s => s === 1).length > (lv === 'easy' ? 1 : 2) || Math.max(...size) > n * .42) continue; const g = { w, h, dots }, S = cuttings(g, 2, 900); if (S.length !== 1) continue; return { w, h, dots, sol: S[0] };
  }
}
export const turned = (G, i, k) => twin(G, i, G.dots[k]), buttonSquares = (G, k) => own(G, G.dots[k]);
/** Is every square in a piece, every piece in one bit, and every one the same upside down? */
export const tailored = (G, v) => v.every(k => k >= 0) && G.dots.every((b, k) => { const L = range(v.length).filter(i => v[i] === k), o = own(G, b); if (!o.every(i => v[i] === k) || !L.every(i => v[twin(G, i, b)] === k)) return false; const seen = new Set([o[0]]), q = [o[0]]; while (q.length) for (const j of nb(G, q.pop())) if (v[j] === k && !seen.has(j)) { seen.add(j); q.push(j); } return seen.size === L.length; });

// ---- 6. the running order. Nobody can be in two acts running. The first and the last stay where they are.
export const orders = (n, ok, first, last, most = 2) => { const out = [], go = (p, left) => { if (out.length >= most) return; if (left.length === 1) { if (left[0] === last && ok(p.at(-1), last)) out.push([...p, last]); return; } for (const q of left) if (q !== last && ok(p.at(-1), q)) go([...p, q], left.filter(t => t !== q)); }; go([first], range(n).filter(i => i !== first)); return out; };
export function makeBill(R, lv) {
  const [n, most] = { easy: [5, 4], medium: [7, 5], hard: [8, 6] }[lv];
  for (;;) {
    const sol = shuffle(range(n), R), free = new Set(), key = (a, b) => a < b ? a * n + b : b * n + a; sol.slice(1).forEach((q, i) => free.add(key(sol[i], q))); const all = shuffle(range(n).flatMap(a => range(a).map(b => [b, a])).filter(([a, b]) => !free.has(key(a, b))), R), ok = (a, b) => free.has(key(a, b));
    for (const [a, b] of all) { free.add(key(a, b)); if (orders(n, ok, sol[0], sol.at(-1)).length !== 1) free.delete(key(a, b)); else if (R() < .22) free.delete(key(a, b)); }
    // share the clashes out among as few people as will cover them
    let E = all.filter(([a, b]) => !free.has(key(a, b))); const cast = []; while (E.length) { let best = null; for (let t = 0; t < 30; t++) { const c = [...pick(E, R)]; for (const v of shuffle(range(n), R)) if (!c.includes(v) && c.length < 4 && c.every(u => !free.has(key(u, v)))) c.push(v); const g = E.filter(([a, b]) => c.includes(a) && c.includes(b)).length; if (!best || g > best.g) best = { c, g }; } cast.push(best.c.sort((a, b) => a - b)); E = E.filter(([a, b]) => !(best.c.includes(a) && best.c.includes(b))); }
    const acts = range(n).map(i => range(cast.length).filter(p => cast[p].includes(i))); if (cast.length > most || cast.length < 3 || acts.some(a => !a.length || a.length > 3)) continue; const mid = shuffle(sol.slice(1, -1), R), start = [sol[0], ...mid, sol.at(-1)], B = { n, acts, cast: cast.length, sol, first: sol[0], last: sol.at(-1), start }; if (clashes(B, start).length < (lv === 'easy' ? 1 : 2)) continue; return B;
  }
}
export const share = (B, a, b) => B.acts[a].filter(p => B.acts[b].includes(p));
export const clashes = (B, L) => range(L.length - 1).filter(i => share(B, L[i], L[i + 1]).length);
export const billed = (B, L) => L[0] === B.first && L.at(-1) === B.last && !clashes(B, L).length;

// ---- 7. red and gold seats. Never three the same in a line, and as many of each in every row and every column.
const linesOf = n => [...range(n).map(y => range(n).map(x => y * n + x)), ...range(n).map(x => range(n).map(y => y * n + x))];
export function seatings(n, given, most = 2) { const L = linesOf(n), at = range(n * n).map(i => L.filter(l => l.includes(i))), v = [...given], out = []; const fine = i => at[i].every(l => { const a = l.map(j => v[j]); return a.filter(q => q === 1).length <= n / 2 && a.filter(q => q === 2).length <= n / 2 && !range(n - 2).some(k => a[k] && a[k] === a[k + 1] && a[k] === a[k + 2]); });
  const go = () => { if (out.length >= most) return; const set = []; let bad = false; for (let again = true; again && !bad;) { again = false; for (let i = 0; i < n * n && !bad; i++) if (!v[i]) { const c = [1, 2].filter(q => { v[i] = q; const o = fine(i); v[i] = 0; return o; }); if (!c.length) bad = true; else if (c.length === 1) { v[i] = c[0]; set.push(i); again = true; } } } if (!bad) { const i = v.indexOf(0); if (i < 0) out.push([...v]); else for (const q of [1, 2]) { v[i] = q; go(); v[i] = 0; } } set.forEach(i => { v[i] = 0; }); }; if (given.every((q, i) => !q || fine(i))) go(); return out; }
export function makeSeats(R, lv) { const n = { easy: 4, medium: 6, hard: 8 }[lv], extra = { easy: 1, medium: 3, hard: 3 }[lv]; for (;;) { const g = Array(n * n).fill(0); for (const i of shuffle(range(n * n), R).slice(0, n)) { g[i] = 1 + Math.floor(R() * 2); } const s = seatings(n, g, 1)[0]; if (!s) continue; const given = [...s]; for (const i of shuffle(range(n * n), R)) { const q = given[i]; given[i] = 0; if (seatings(n, given).length !== 1) given[i] = q; } for (const i of shuffle(range(n * n).filter(i => !given[i]), R).slice(0, extra)) given[i] = s[i]; return { n, given, sol: s }; } }
export const crowded = (n, v) => { const bad = new Set(); for (const l of linesOf(n)) for (let k = 0; k < n - 2; k++) if (v[l[k]] && v[l[k]] === v[l[k + 1]] && v[l[k]] === v[l[k + 2]]) [0, 1, 2].forEach(q => bad.add(l[k + q])); return bad; };
export const seated = (n, v) => v.every(Boolean) && !crowded(n, v).size && linesOf(n).every(l => l.filter(i => v[i] === 1).length === n / 2);

// ---- 8. coloured lamps. One lamp at the end of every row and every column; each square of the stage shows the two mixed. 1 red, 2 green, 3 blue.
export const mix = (a, b) => a > b ? b * 4 + a : a * 4 + b;
export const lightings = (w, h, card, most = 2) => { const out = [], v = Array(w + h).fill(0), P = []; /* take the lamps in an order that keeps them talking to each other */ const C = card.map((m, i) => m ? [h + i % w, i / w | 0, m] : null).filter(Boolean), seen = new Set(); while (P.length < w + h) { let q = P.length ? range(w + h).find(k => !seen.has(k) && C.some(([a, b]) => a === k && seen.has(b) || b === k && seen.has(a))) : range(w + h).find(k => C.some(([a, b]) => a === k || b === k)); q ??= range(w + h).find(k => !seen.has(k)); seen.add(q); P.push(q); }
  const go = i => { if (out.length >= most) return; if (i === P.length) { out.push([...v]); return; } const k = P[i]; for (let c = 1; c <= 3; c++) { v[k] = c; if (C.every(([a, b, m]) => !v[a] || !v[b] || mix(v[a], v[b]) === m)) go(i + 1); } v[k] = 0; }; go(0); return out; };
export function makeGels(R, lv) { const [w, h] = { easy: [4, 3], medium: [5, 4], hard: [6, 5] }[lv]; for (;;) { const sol = range(w + h).map(() => 1 + Math.floor(R() * 3)); if ([1, 2, 3].some(c => sol.filter(q => q === c).length < 2)) continue; const card = range(w * h).map(i => mix(sol[h + i % w], sol[i / w | 0])); if (lightings(w, h, card).length !== 1) continue; for (const i of shuffle(range(w * h), R)) { const q = card[i]; card[i] = 0; if (lightings(w, h, card).length !== 1) card[i] = q; } const back = shuffle(range(w * h).filter(i => !card[i]), R).slice(0, { easy: 2, medium: 1, hard: 0 }[lv]); back.forEach(i => { card[i] = mix(sol[h + i % w], sol[i / w | 0]); }); return { w, h, card, sol }; } }
export const litUp = (G, v) => G.card.every((m, i) => !m || v[G.h + i % G.w] && v[i / G.w | 0] && mix(v[G.h + i % G.w], v[i / G.w | 0]) === m);

// ---- 9. the cabinets. He only ever walks to the right. Into a cabinet, out of its twin, and on he goes.
/** Where he goes: a list of [row, from, to] walks, the pairs he used, and the row he ends in (or -1 if he's going round for ever or a cabinet has no twin). */
export function stroll(G, pair) { let r = G.from, x = -1; const walks = [], used = new Set(); for (let t = 0; t < 60; t++) { const c = G.cab.map((q, i) => ({ i, x: q[0], y: q[1] })).filter(q => q.y === r && q.x > x).sort((a, b) => a.x - b.x)[0]; if (!c) { walks.push([r, x, G.w]); return { walks, used, end: r }; } walks.push([r, x, c.x]); const o = pair[c.i]; if (o < 0) return { walks, used, end: -1, stuck: c.i }; used.add(c.i); used.add(o); [x, r] = G.cab[o]; } return { walks: walks.slice(0, 24), used, end: -1 }; }
export const homeward = (G, pair) => { const s = stroll(G, pair); return s.end === G.to && s.used.size === G.cab.length; };
export function pairings(G, most = 2) { const n = G.cab.length, p = Array(n).fill(-1), out = [], go = () => { if (out.length >= most) return; const i = p.indexOf(-1); if (i < 0) { if (homeward(G, p)) out.push([...p]); return; } for (let j = i + 1; j < n; j++) if (p[j] < 0) { p[i] = j; p[j] = i; go(); p[i] = p[j] = -1; } }; go(); return out; }
export function makeCabinets(R, lv) { const [w, h, n] = { easy: [5, 4, 6], medium: [6, 5, 8], hard: [7, 6, 10] }[lv]; for (;;) { const from = Math.floor(R() * h), to = Math.floor(R() * h), cells = shuffle(range(w * h), R).slice(0, n).sort((a, b) => a - b), cab = cells.map(i => [i % w, i / w | 0]); if (from === to || !cab.some(q => q[1] === from) || range(h).some(y => cab.filter(q => q[1] === y).length > w - 2)) continue; const G = { w, h, cab, from, to }, S = pairings(G, 10); /* there can be a few ways to do it, and any of them will do */ if (!S.length || S.length > { easy: 2, medium: 6, hard: 9 }[lv] || stroll(G, S[0]).walks.length < n / 2 + 1) continue; return { ...G, sol: S[0] }; } }
