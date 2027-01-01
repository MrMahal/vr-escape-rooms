// Puzzle maths for the Victorian Detective. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], sum = a => a.reduce((p, q) => p + q, 0), mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1)), pick = (R, a) => a[Math.floor(R() * a.length)];
const near = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; if (x) o.push(i - 1); if (x < w - 1) o.push(i + 1); if (y) o.push(i - w); if (y < h - 1) o.push(i + w); return o; };
const around = (w, h, i) => { const x = i % w, y = i / w | 0, o = []; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if ((a || b) && x + a >= 0 && x + a < w && y + b >= 0 && y + b < h) o.push(i + a + b * w); return o; };

// ---- mantel: put everything back the way it is in the photograph
/** What stands on the mantelpiece, and how many ways each one can be. */
export const THINGS = { clock: 4, candles: 4, dog: 3, glass: 2, fan: 3, soldier: 3, plate: 4, box: 2 };
export function makeMantel(R, level) { const n = { easy: 4, medium: 6, hard: 8 }[level], must = ['clock', 'dog'], rest = mix(R, Object.keys(THINGS).filter(k => !must.includes(k))).slice(0, n - 2), what = mix(R, [...must, ...rest]), sol = what.map(k => Math.floor(R() * THINGS[k])), start = what.map((k, i) => (sol[i] + 1 + Math.floor(R() * (THINGS[k] - 1))) % THINGS[k]); return { n, what, sol, start, mirror: level === 'hard' }; }
export const restored = (r, v) => v.every((q, i) => q === r.sol[i]);

// ---- alibi: who was where, and what did they have with them?
/** A clue is [kind, a, b, c]: people are 0.., places and things are numbered the same way. */
export const fits = (c, P, T) => { const [k, a, b, d] = c, who = (L, q) => L.indexOf(q); return k === 'at' ? P[a] === b : k === 'notat' ? P[a] !== b : k === 'had' ? T[a] === b : k === 'nothad' ? T[a] !== b : k === 'both' ? P[who(T, a)] === b : k === 'notboth' ? P[who(T, a)] !== b : k === 'either' ? (P[a] === d) !== (P[b] === d) : /* eitherhad */ (T[a] === d) !== (T[b] === d); };
const orders = a => a.length < 2 ? [a] : a.flatMap((v, i) => orders([...a.slice(0, i), ...a.slice(i + 1)]).map(r => [v, ...r]));
export function alibis(r, most = 2) { const A = orders(range(r.n)), out = []; for (const P of A) { if (r.clues.some(c => ['at', 'notat', 'either'].includes(c[0]) && !fits(c, P, P))) continue; for (const T of A) if (r.clues.every(c => fits(c, P, T))) { out.push([P, T]); if (out.length >= most) return out; } } return out; }
export function makeAlibi(R, level) {
  const n = level === 'easy' ? 3 : 4, most = { easy: 4, medium: 7, hard: 8 }[level], kinds = { easy: ['at', 'notat', 'nothad', 'both', 'notboth'], medium: ['at', 'notat', 'nothad', 'both', 'notboth', 'either'], hard: ['notat', 'nothad', 'notboth', 'either', 'eitherhad', 'both'] }[level];
  for (;;) {
    const P = mix(R, range(n)), T = mix(R, range(n)), all = []; for (const a of range(n)) for (const b of range(n)) { for (const k of kinds.filter(k => !k.startsWith('either'))) all.push([k, a, b]); for (const d of range(n)) if (a < b) for (const k of kinds.filter(k => k.startsWith('either'))) all.push([k, a, b, d]); }
    const good = mix(R, all.filter(c => fits(c, P, T))), clues = [], cap = { at: 1, both: level === 'hard' ? 1 : 2, either: 3, eitherhad: 3 }; let left = 999; const r = { n, clues, P, T };
    while (left !== 1 && clues.length < most) { /* of every few, keep the one that tells you most */ let best = null; for (const c of mix(R, good.filter(c => !clues.includes(c) && clues.filter(q => q[0] === c[0]).length < (cap[c[0]] ?? 2))).slice(0, 7)) { clues.push(c); const k = alibis(r, 999).length; clues.pop(); if (k < left && (!best || k < best[0])) best = [k, c]; } if (!best) break; left = best[0]; clues.push(best[1]); } if (left !== 1) continue;
    for (let i = clues.length; i--;) { const c = clues.splice(i, 1)[0]; if (alibis(r).length !== 1) clues.splice(i, 0, c); } if (clues.length < (level === 'easy' ? 3 : 4)) continue; return { n, clues: mix(R, clues), P, T, who: mix(R, range(5)).slice(0, n), where: mix(R, range(5)).slice(0, n), what: mix(R, range(5)).slice(0, n) };
  }
}
/** v holds a mark for each square, n places and then n things along each row: 0 nothing, 1 no, 2 yes. */
export const placed = (r, v) => range(r.n).every(a => range(r.n).every(b => (v[a * 2 * r.n + b] === 2) === (r.P[a] === b) && (v[a * 2 * r.n + r.n + b] === 2) === (r.T[a] === b)));

// ---- jam: carts stuck in the street. Slide them out of the way until the lamplighter's cart can leave
/** A street is 36 letters, '.' for a gap; 'A' is the lamplighter's cart, lying along the third row, and it leaves on the right. */
export const carts = s => { const o = new Map(); [...s].forEach((c, i) => { if (c !== '.') (o.get(c) ?? o.set(c, []).get(c)).push(i); }); return [...o].sort((a, b) => a[0] < b[0] ? -1 : 1).map(([id, L]) => ({ id, at: L[0], len: L.length, flat: L[1] === L[0] + 1 })); };
export const canRoll = (V, v, k, d) => { const c = V[k], full = new Set(); V.forEach((q, i) => { if (i !== k) for (let j = 0; j < q.len; j++) full.add(v[i] + j * (q.flat ? 1 : 6)); }); const s = c.flat ? 1 : 6, a = d < 0 ? v[k] - s : v[k] + s * c.len; if (c.flat ? (a / 6 | 0) !== (v[k] / 6 | 0) || a < 0 : a < 0 || a > 35) return false; return !full.has(a); };
export const freed = (V, v) => v[0] % 6 === 6 - V[0].len;
/** The fewest steps (one square each) from here to freedom: a list of [cart, direction]. */
export function unjam(V, v, most = 60000) {
  const key = v => String.fromCharCode(...v.map(q => q + 48)), seen = new Map([[key(v), null]]); let Q = [v]; if (freed(V, v)) return [];
  while (Q.length && seen.size < most) { const N = []; for (const s of Q) { const g = Array(36).fill(false); V.forEach((q, i) => { for (let j = 0; j < q.len; j++) g[s[i] + j * (q.flat ? 1 : 6)] = true; });
    for (let k = 0; k < V.length; k++) { const c = V[k], st = c.flat ? 1 : 6; for (const d of [-1, 1]) { const a = d < 0 ? s[k] - st : s[k] + st * c.len; if (a < 0 || a > 35 || g[a] || c.flat && (a / 6 | 0) !== (s[k] / 6 | 0)) continue; const t = [...s]; t[k] += d * st; const q = key(t); if (seen.has(q)) continue; seen.set(q, [key(s), k, d]); if (freed(V, t)) { const out = []; for (let z = q; seen.get(z); z = seen.get(z)[0]) out.unshift(seen.get(z).slice(1)); return out; } N.push(t); } } } Q = N; }
  return null;
}
import { STREETS } from './streets.js';
export function makeJam(R, level) { let s = pick(R, STREETS[level]); if (R() < .5) { /* the same street seen from the other side of the road */ const rows = range(6).map(y => s.slice(y * 6, y * 6 + 6)); if ([...rows[2]].includes('A')) { const up = [...rows].reverse(); /* the cart has to stay in the third row from the top or the bottom */ s = up.join(''); } } const V = carts(s); return { V, start: V.map(c => c.at), row: V[0].at / 6 | 0, look: V.map((c, i) => i ? Math.floor(R() * 4) : 0) }; }

// ---- dancers: every little figure is a letter
export const NOTES = ['FOLLOW THE SMALL GREY CAT', 'THE KEY IS ON THE ROOF', 'LOOK UP AT THE STARS', 'MEET ME BY THE RIVER', 'THE FOG HIDES A BARGE', 'WAIT FOR THE LAST BELL', 'BRING A WARM COAT', 'THE OLD CLOCK IS SLOW', 'NOBODY LOOKS AT CHIMNEYS', 'PUT OUT EVERY LAMP', 'THE MOON KNOWS WHERE', 'COUNT THE CHIMNEY POTS', 'ASK THE MAN WITH THE LAMP', 'THE LADDER IS BEHIND YOU', 'TEA AND CAKE AT MIDNIGHT', 'WATCH THE TALL TOWER', 'NEVER TRUST A PIGEON', 'THE CAT HAS THE KEY', 'CLIMB THE STAIRS QUIETLY', 'A LIGHT IN THE WINDOW'];
import { CODES } from './notes.js';
const code = (R, text, gone, extra) => { const L = [...new Set(text.replaceAll(' ', ''))].sort(), figs = mix(R, range(26)); return { text, letters: L, gone, tiles: [...gone, ...extra].sort(), fig: Object.fromEntries(L.map((c, i) => [c, figs[i]])) }; };
/** `fresh` makes a new one from scratch, which might be readable two ways; tools/notes.mjs keeps the ones that aren't. */
export function makeDancers(R, level, fresh) {
  if (!fresh) { const [n, gone, extra] = pick(R, CODES[level]).split('|'); return code(R, NOTES[n], [...gone], [...extra]); }
  const text = pick(R, NOTES.filter(t => level === 'easy' ? t.length < 21 : level === 'hard' ? t.length > 17 : true)), L = [...new Set(text.replaceAll(' ', ''))], miss = Math.min(L.length - 2, { easy: 4, medium: 6, hard: 8 }[level]);
  for (;;) { const gone = mix(R, L).slice(0, miss).sort(); if (text.split(' ').some(w => w.length > 2 && [...w].every(c => gone.includes(c)))) continue; return code(R, text, gone, mix(R, [...'BCDFGHJKLMNPQRSTUVWXYZ'].filter(c => !L.includes(c))).slice(0, { easy: 1, medium: 2, hard: 2 }[level])); }
}
/** v says which letter has been pencilled under each missing figure. */
export const decoded = (r, v) => r.gone.every(c => v[c] === c);

// ---- lamps: light every street, and no lamp may shine on another
/** What a lamp at i can see: along the streets until a building's in the way. */
export const beams = (r, i) => { const o = [], x = i % r.n, y = i / r.n | 0; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) for (let p = x + a, q = y + b; p >= 0 && p < r.n && q >= 0 && q < r.n && r.wall[q * r.n + p] === null; p += a, q += b) o.push(q * r.n + p); return o; };
export const shone = (r, on) => { const s = new Set(on); on.forEach(i => beams(r, i).forEach(j => s.add(j))); return s; };
export const clashing = (r, on) => on.filter(i => beams(r, i).some(j => on.includes(j)));
export const short = (r, on) => range(r.n * r.n).filter(i => typeof r.wall[i] === 'number' && r.wall[i] >= 0 && near(r.n, r.n, i).filter(j => on.includes(j)).length !== r.wall[i]);
export const bright = (r, on) => on.every(i => r.wall[i] === null) && !clashing(r, on).length && !short(r, on).length && shone(r, on).size === r.wall.filter(q => q === null).length;
/** Every way to light the town, up to `most`. A wall is -1 with no number, 0 to 4 with one, and null is a street. */
export function lightings(r, most = 2, cap = 60000) {
  const N = r.n * r.n, B = range(N).map(i => r.wall[i] === null ? beams(r, i) : []), S = Array(N).fill(0), lit = Array(N).fill(0), out = []; let steps = 0; /* S: 0 open, 1 lamp, 2 no lamp */
  const nums = range(N).filter(i => r.wall[i] !== null && r.wall[i] >= 0).map(i => [near(r.n, r.n, i).filter(j => r.wall[j] === null), r.wall[i]]);
  const go = () => {
    if (out.length >= most || ++steps > cap) return; const undo = []; const set = (i, q) => { if (S[i]) return S[i] === q; S[i] = q; undo.push(i); if (q === 1) { lit[i]++; for (const j of B[i]) { if (S[j] === 1) return false; lit[j]++; if (!S[j]) { S[j] = 2; undo.push(j); } } } return true; };
    const back = () => { for (const i of undo.reverse()) { if (S[i] === 1) { lit[i]--; B[i].forEach(j => { lit[j]--; }); } S[i] = 0; } };
    let ok = true, moved = true; while (ok && moved) { moved = false; for (const [L, k] of nums) { let a = 0, f = 0; for (const j of L) { if (S[j] === 1) a++; else if (!S[j]) f++; } if (a > k || a + f < k) { ok = false; break; } if (f && a === k) { for (const j of L) if (!S[j]) set(j, 2); moved = true; } else if (f && a + f === k) { for (const j of L) if (!S[j] && ok) ok = set(j, 1); moved = true; } if (!ok) break; } if (!ok) break; for (let i = 0; i < N && ok; i++) if (r.wall[i] === null && !lit[i]) { const can = [i, ...B[i]].filter(j => !S[j]); if (!can.length) ok = false; else if (can.length === 1) { ok = set(can[0], 1); moved = true; } } }
    if (ok) { let best = null; for (let i = 0; i < N; i++) if (r.wall[i] === null && !lit[i]) { const can = [i, ...B[i]].filter(j => !S[j]); if (!best || can.length < best.length) best = can; } if (!best) out.push(range(N).filter(i => S[i] === 1)); else { const mine = []; for (const j of best) { const n0 = undo.length; if (S[j]) continue; const keep = undo.splice(0); undo.length = 0; if (set(j, 1)) go(); back(); undo.length = 0; undo.push(...keep); void n0; if (out.length >= most) break; S[j] = 2; undo.push(j); mine.push(j); } } }
    back();
  }; go(); return steps > cap ? null : out;
}
export function makeLamps(R, level) {
  const n = { easy: 5, medium: 6, hard: 7 }[level], [lo, hi] = { easy: [5, 7], medium: [8, 11], hard: [11, 15] }[level];
  for (;;) {
    const wall = Array(n * n).fill(null), k = among(R, lo, hi); for (let t = 0; t < k; t++) { const i = Math.floor(R() * n * n); wall[i] = -1; if (R() < .6) wall[n * n - 1 - i] = -1; } const r = { n, wall }, free = range(n * n).filter(i => wall[i] === null); if (free.some(i => !near(n, n, i).some(j => wall[j] === null)) || wall.filter(q => q !== null).length > hi + 2) continue;
    const on = [], lit = new Set(); for (const i of mix(R, free)) if (!lit.has(i)) { on.push(i); lit.add(i); beams(r, i).forEach(j => lit.add(j)); } range(n * n).forEach(i => { if (wall[i] !== null) wall[i] = near(n, n, i).filter(j => on.includes(j)).length; });
    if (lightings(r)?.length !== 1) continue; const drop = { easy: .2, medium: .5, hard: .75 }[level]; let gone = 0; const walls = mix(R, range(n * n).filter(i => wall[i] !== null)); for (const i of walls) { if (gone >= walls.length * drop) break; const q = wall[i]; wall[i] = -1; if (lightings(r)?.length !== 1) wall[i] = q; else gone++; }
    if (on.length < n - 1) continue; return { n, wall, sol: on.sort((a, b) => a - b) };
  }
}

// ---- cab: the cabbie never turns right
/** Ways are 0 east, 1 north, 2 west, 3 south (as you look at the plan), so a left turn adds one. */
export const ahead = (r, at, way) => { const x = at % r.w, y = at / r.w | 0, [a, b] = [[1, 0], [0, -1], [-1, 0], [0, 1]][way], X = x + a, Y = y + b; return X < 0 || Y < 0 || X >= r.w || Y >= r.h ? null : Y * r.w + X; };
const roadKey = (a, b) => a < b ? a + '-' + b : b + '-' + a; export const isRoad = (r, a, b) => r.roads.includes(roadKey(a, b));
export const mayGo = (r, [at, way], turns = [0, 1]) => turns.map(t => (way + t) % 4).map(w => [ahead(r, at, w), w]).filter(([b]) => b !== null && isRoad(r, at, b));
export const turning = (way, next) => (next - way + 4) % 4; // 0 straight on, 1 left, 2 back the way it came, 3 right
export function drive(r, from = [r.from, r.way], turns = [0, 1]) { if (from[0] === r.to) return []; const seen = new Map([[from.join(), null]]); let Q = [from]; while (Q.length) { const N = []; for (const s of Q) for (const t of mayGo(r, s, turns)) { if (seen.has(t.join())) continue; seen.set(t.join(), s); if (t[0] === r.to) { const out = []; for (let z = t; z && z.join() !== from.join(); z = seen.get(z.join())) out.unshift(z); return out; } N.push(t); } Q = N; } return null; }
export function makeCab(R, level) {
  const [w, h, lo, hi, cut] = { easy: [4, 4, 6, 8, 5], medium: [5, 5, 10, 13, 9], hard: [6, 5, 14, 19, 12] }[level];
  for (;;) {
    const all = range(w * h).flatMap(i => [...(i % w < w - 1 ? [[i, i + 1]] : []), ...(i < w * (h - 1) ? [[i, i + w]] : [])]).map(([a, b]) => roadKey(a, b)), roads = mix(R, all).slice(cut), deg = range(w * h).map(i => near(w, h, i).filter(j => roads.includes(roadKey(i, j))).length); if (deg.some(q => q < 2)) continue;
    const r = { w, h, roads: roads.sort(), from: 0, to: 0, way: 0 }, seen = new Set([0]), st = [0]; while (st.length) { const a = st.pop(); near(w, h, a).forEach(b => { if (isRoad(r, a, b) && !seen.has(b)) { seen.add(b); st.push(b); } }); } if (seen.size !== w * h) continue;
    for (let t = 0; t < 12; t++) { const side = Math.floor(R() * h); r.from = side * w; r.way = 0; r.to = Math.floor(R() * w * h); if (r.to === r.from) continue; const p = drive(r), s = drive(r, [r.from, 0], [0, 1, 3]); if (!p || !s || p.length < lo || p.length > hi || p.length < s.length + 3) continue; return { ...r, sol: p.map(q => q[0]), plain: s.length }; }
  }
}

// ---- barges: how many squares of barge are in each line, and no two barges touch
export const counts = (n, on) => [range(n).map(x => range(n).filter(y => on[y * n + x]).length), range(n).map(y => range(n).filter(x => on[y * n + x]).length)];
/** Lengths of the barges in a picture, or null if any of them touch or bend. */
export function fleetOf(n, on) { const seen = new Set(), out = []; for (let i = 0; i < n * n; i++) { if (!on[i] || seen.has(i)) continue; const S = [i]; seen.add(i); for (let k = 0; k < S.length; k++) for (const j of around(n, n, S[k])) if (on[j] && !seen.has(j)) { seen.add(j); S.push(j); } const xs = new Set(S.map(q => q % n)), ys = new Set(S.map(q => q / n | 0)); if (xs.size > 1 && ys.size > 1) return null; out.push(S.length); } return out.sort((a, b) => b - a); }
export const moored = (r, on) => { const [c, w] = counts(r.n, on), f = fleetOf(r.n, on); return f && f.join() === r.fleet.join() && c.join() === r.cols.join() && w.join() === r.rows.join() && r.given.every(([i, q]) => !!on[i] === !!q); };
export function moorings(r, most = 2, cap = 200000) {
  const n = r.n, on = Array(n * n).fill(0), ban = Array(n * n).fill(0), c = [...r.cols], w = [...r.rows], out = [], water = new Set(r.given.filter(g => !g[1]).map(g => g[0])), must = r.given.filter(g => g[1]).map(g => g[0]); let steps = 0;
  const go = (k, last) => { if (out.length >= most || ++steps > cap) return; if (k === r.fleet.length) { if (must.every(i => on[i]) && c.every(q => !q) && w.every(q => !q)) out.push([...on]); return; } const L = r.fleet[k], same = k && r.fleet[k - 1] === L;
    for (let p = same ? last + 1 : 0; p < n * n * 2; p++) { const i = p >> 1, v = p & 1; if (L === 1 && v) continue; const x = i % n, y = i / n | 0; if (v ? y + L > n : x + L > n) continue; const S = range(L).map(q => v ? i + q * n : i + q); if (S.some(j => on[j] || ban[j] || water.has(j))) continue; const cc = {}, ww = {}; S.forEach(j => { cc[j % n] = (cc[j % n] ?? 0) + 1; ww[j / n | 0] = (ww[j / n | 0] ?? 0) + 1; }); if (Object.entries(cc).some(([a, q]) => c[a] < q) || Object.entries(ww).some(([a, q]) => w[a] < q)) continue;
      S.forEach(j => { on[j] = 1; c[j % n]--; w[j / n | 0]--; }); const B = new Set(S.flatMap(j => around(n, n, j))); B.forEach(j => { ban[j]++; }); go(k + 1, p); B.forEach(j => { ban[j]--; }); S.forEach(j => { on[j] = 0; c[j % n]++; w[j / n | 0]++; }); if (out.length >= most) return; } };
  go(0, -1); return steps > cap ? null : out;
}
export function makeBarges(R, level) {
  const [n, fleet, most] = { easy: [5, [3, 2, 1, 1], 2], medium: [6, [3, 2, 2, 1, 1, 1], 2], hard: [7, [4, 3, 2, 2, 1, 1, 1], 1] }[level];
  for (;;) {
    const on = Array(n * n).fill(0), ban = Array(n * n).fill(0); let ok = true; for (const L of fleet) { let put = false; for (let t = 0; t < 60 && !put; t++) { const v = R() < .5, i = Math.floor(R() * n * n), x = i % n, y = i / n | 0; if (v ? y + L > n : x + L > n) continue; const S = range(L).map(q => v ? i + q * n : i + q); if (S.some(j => on[j] || ban[j])) continue; S.forEach(j => { on[j] = 1; around(n, n, j).forEach(b => { ban[b] = 1; }); }); put = true; } if (!put) { ok = false; break; } } if (!ok) continue;
    const [cols, rows] = counts(n, on), r = { n, fleet, cols, rows, given: [], sol: on }; const hide = mix(R, range(n * n)); let S = moorings(r, 2); while (S?.length > 1 && r.given.length < most) { const other = S.find(s => s.some((q, i) => q !== on[i])), i = hide.find(i => other[i] !== on[i]); r.given.push([i, on[i]]); S = moorings(r, 2); } if (S?.length !== 1) continue; if (level !== 'easy' && !r.given.length && R() < .5) continue; return r;
  }
}

// ---- cat: corner the kitten on the rooftops
/** Rooftops, and which of them you can jump between. Places are on a grid so that they can be drawn. */
export const hops = (r, a) => r.links.filter(l => l.includes(a)).map(([p, q]) => p === a ? q : p).sort((p, q) => p - q);
const reach = r => range(r.n).map(a => { const d = Array(r.n).fill(99); d[a] = 0; let Q = [a]; while (Q.length) { const N = []; for (const p of Q) for (const q of hops(r, p)) if (d[q] === 99) { d[q] = d[p] + 1; N.push(q); } Q = N; } return d; });
/** Where she means to run next: to the free roof next door that's furthest from both of you. */
export function plans(r, men, cat) { const D = r.far ??= reach(r), free = hops(r, cat).filter(q => !men.includes(q)); if (!free.length) return null; return free.map(q => [Math.min(...men.map(m => D[m][q])), sum(men.map(m => D[m][q])), -q, q]).sort((a, b) => b[0] - a[0] || b[1] - a[1] || b[2] - a[2])[0][3]; }
/** One of you moves, and then she goes where she'd already decided to, unless you've just stood there. */
export function chase(r, [men, cat], k, to) { if (men.includes(to) || to === cat || !hops(r, men[k]).includes(to)) return null; const was = plans(r, men, cat), M = men.map((q, i) => i === k ? to : q), free = hops(r, cat).filter(q => !M.includes(q)); if (!free.length) return [M, cat]; return [M, was !== null && was !== to ? was : plans(r, M, cat)]; }
export const cornered = (r, [men, cat]) => plans(r, men, cat) === null;
export function pounce(r, from = [r.men, r.cat]) { if (cornered(r, from)) return []; const key = ([m, c]) => [...m].sort((a, b) => a - b).join() + '/' + c, seen = new Map([[key(from), null]]); let Q = [from]; while (Q.length) { const N = []; for (const s of Q) for (const k of range(s[0].length)) for (const to of hops(r, s[0][k])) { const t = chase(r, s, k, to); if (!t) continue; const q = key(t); if (seen.has(q)) continue; seen.set(q, [s, [s[0][k], to]]); if (cornered(r, t)) { const out = []; for (let z = t; seen.get(key(z)); z = seen.get(key(z))[0]) out.unshift(seen.get(key(z))[1]); return out; } N.push(t); } Q = N; } return null; }
export function makeCat(R, level) {
  const [w, h, n, lo, hi, more] = { easy: [4, 3, 9, 3, 4, .45], medium: [5, 3, 12, 5, 7, .4], hard: [5, 4, 15, 8, 12, .35] }[level];
  for (;;) {
    const spots = mix(R, range(w * h)).slice(0, n).sort((a, b) => a - b), id = new Map(spots.map((s, i) => [s, i])), L = []; spots.forEach((s, i) => { const x = s % w, y = s / w | 0; for (const [a, b, p] of [[1, 0, 1], [0, 1, 1], [1, 1, more * .6], [-1, 1, more * .6]]) { const X = x + a, Y = y + b, j = id.get(Y * w + X); if (X < 0 || X >= w || Y >= h || j === undefined || R() > p * (p === 1 ? .88 : 1)) continue; if (a && b && L.some(([p, q]) => { /* two jumps never cross in mid air */ const P = spots[p], Q = spots[q], px = P % w, py = P / w | 0, qx = Q % w, qy = Q / w | 0; return px + qx === x + X && py + qy === y + Y && px !== qx && py !== qy; })) continue; L.push([i, j]); } });
    const r = { n, w, h, spots, links: L }; if (range(n).some(i => { const q = hops(r, i).length; return q < 2 || q > 5; })) continue; const D = reach(r); if (D[0].some(q => q === 99)) continue; r.far = D;
    for (let t = 0; t < 10; t++) { const [a, b, c] = mix(R, range(n)); if (D[a][c] < 2 || D[b][c] < 2) continue; r.men = [a, b]; r.cat = c; const p = pounce(r); if (!p || p.length < lo || p.length > hi) continue; return { ...r, sol: p }; }
  }
}

// ---- accuse: turn down everybody who doesn't fit
export const LOOKS = { hat: ['none', 'top', 'bowler', 'bonnet', 'cap'], hair: ['black', 'brown', 'ginger', 'white'], face: ['none', 'moustache', 'beard'], eyes: ['none', 'glasses', 'monocle'], neck: ['none', 'scarf', 'bow', 'pearls'], coat: ['green', 'blue', 'plum'] };
export const YES = { hat: p => p.hat > 0, top: p => p.hat === 1, bonnet: p => p.hat === 3, ginger: p => p.hair === 2, white: p => p.hair === 3, dark: p => p.hair < 2, hairy: p => p.face > 0, beard: p => p.face === 2, glass: p => p.eyes > 0, specs: p => p.eyes === 1, scarf: p => p.neck === 1, bow: p => p.neck === 2, bare: p => p.neck === 0, green: p => p.coat === 0, blue: p => p.coat === 1, plum: p => p.coat === 2 };
/** is, isnt, either (one or the other, not both), ifthen (anyone with the first has the second), same (both or neither) */
export const holds = ([k, a, b], p) => { const A = YES[a](p), B = b && YES[b](p); return k === 'is' ? A : k === 'isnt' ? !A : k === 'either' ? A !== B : k === 'ifthen' ? !A || B : A === B; };
export const suspects = r => range(r.people.length).filter(i => r.clues.every(c => holds(c, r.people[i])));
export function makeAccuse(R, level) {
  const [w, h, nc] = { easy: [4, 3, 3], medium: [5, 3, 4], hard: [6, 4, 5] }[level], n = w * h, kinds = { easy: ['is', 'isnt'], medium: ['is', 'isnt', 'either'], hard: ['isnt', 'either', 'ifthen', 'same'] }[level], about = { hat: 'hat', top: 'hat', bonnet: 'hat', ginger: 'hair', white: 'hair', dark: 'hair', hairy: 'face', beard: 'face', glass: 'eyes', specs: 'eyes', scarf: 'neck', bow: 'neck', bare: 'neck', green: 'coat', blue: 'coat', plum: 'coat' };
  for (;;) {
    const people = [], seen = new Set(); while (people.length < n) { const p = Object.fromEntries(Object.entries(LOOKS).map(([k, v]) => [k, R() < .28 && ['hat', 'face', 'eyes', 'neck'].includes(k) ? 0 : Math.floor(R() * v.length)])); if (p.hat === 3 && p.face) continue; const q = JSON.stringify(p); if (!seen.has(q)) { seen.add(q); people.push(p); } }
    const it = Math.floor(R() * n), A = Object.keys(YES), pool = []; for (const a of A) for (const k of kinds) { if (k === 'is' || k === 'isnt') pool.push([k, a]); else for (const b of A) if (about[a] !== about[b] && (k === 'ifthen' || a < b)) pool.push([k, a, b]); } const good = mix(R, pool.filter(c => holds(c, people[it])));
    const r = { w, h, people, clues: [], it }; let left = n; for (const c of good) { if (r.clues.length === nc) break; if (r.clues.some(q => q[0] === 'is' && c[0] === 'is' && about[q[1]] === about[c[1]] || q.slice(1).join() === c.slice(1).join()) || r.clues.filter(q => q[0] === c[0]).length >= (level === 'easy' ? 2 : level === 'medium' ? 2 : 2)) continue; const last = r.clues.length === nc - 1; r.clues.push(c); const k = suspects(r).length; if (k > left * .78 || k < 1 || last && k !== 1 || !last && k < 2 || !last && k > left - 1) { r.clues.pop(); continue; } left = k; }
    if (r.clues.length !== nc || left !== 1) continue; if (range(nc).some(i => suspects({ ...r, clues: r.clues.filter((_, j) => j !== i) }).length === 1)) continue; return r;
  }
}
/** up is who's still standing. */
export const accused = (r, up) => up.length === 1 && up[0] === r.it;
