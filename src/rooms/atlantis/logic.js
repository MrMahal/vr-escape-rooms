// Puzzle maths for the Lost City of Atlantis. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], sum = a => a.reduce((p, q) => p + q, 0), mix = (R, a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, among = (R, a, b) => a + Math.floor(R() * (b - a + 1));
export const near = (n, i) => { const x = i % n, y = i / n | 0, o = []; if (x) o.push(i - 1); if (x < n - 1) o.push(i + 1); if (y) o.push(i - n); if (y < n - 1) o.push(i + n); return o; };
/** Does it all hang together? `on` is a set of squares. */
const whole = (n, on) => { const s = new Set(on); if (!s.size) return true; const P = [[...s][0]], seen = new Set(P); while (P.length) for (const d of near(n, P.pop())) if (s.has(d) && !seen.has(d)) { seen.add(d); P.push(d); } return seen.size === s.size; };

// ---- mouths: a pearl of every size in every row and column, and each fish opens her mouth for the bigger of her two neighbours
/** r.fish = [[small, big], ...] neighbouring squares. r.given[i] = size or null. Sizes run 1 to n. */
export const fed = (r, v) => v.length === r.n * r.n && v.every(Boolean) && range(r.n).every(k => new Set(range(r.n).map(x => v[k * r.n + x])).size === r.n && new Set(range(r.n).map(y => v[y * r.n + k])).size === r.n) && r.fish.every(([a, b]) => v[a] < v[b]);
export function feeds(r, most = 2, start = r.given) {
  const { n } = r, v = start.map(q => q ?? 0), out = []; const ok = i => { const x = i % n, y = i / n | 0; for (let k = 0; k < n; k++) if (k !== x && v[y * n + k] === v[i] || k !== y && v[k * n + x] === v[i]) return false; return r.fish.every(([a, b]) => !(a === i || b === i) || !v[a] || !v[b] || v[a] < v[b]); };
  for (let i = 0; i < n * n; i++) if (v[i] && !ok(i)) return out; const go = () => { if (out.length >= most) return; let best = -1, few = null; for (let i = 0; i < n * n; i++) if (!v[i]) { const c = []; for (let q = 1; q <= n; q++) { v[i] = q; if (ok(i)) c.push(q); } v[i] = 0; if (!few || c.length < few.length) { few = c; best = i; } if (!c.length) return; } if (best < 0) { out.push([...v]); return; } for (const q of few) { v[best] = q; go(); } v[best] = 0; }; go(); return out;
}
export function makeMouths(R, level) {
  const [n, keep, fish] = { easy: [3, 1, 5], medium: [4, 2, 8], hard: [5, 3, 11] }[level];
  for (;;) {
    const p = mix(R, range(n)), q = mix(R, range(n)), m = mix(R, range(n)), sol = range(n * n).map(i => m[(p[i % n] + q[i / n | 0]) % n] + 1), all = []; for (let i = 0; i < n * n; i++) for (const d of near(n, i)) if (d > i) all.push(sol[i] < sol[d] ? [i, d] : [d, i]);
    const r = { n, sol, fish: all, given: range(n * n).map(() => null) }, g = mix(R, range(n * n)).slice(0, keep); g.forEach(i => { r.given[i] = sol[i]; }); if (feeds(r).length !== 1) continue;
    for (const f of mix(R, all)) { if (r.fish.length <= fish) break; const was = r.fish; r.fish = was.filter(x => x !== f); if (feeds(r).length !== 1) r.fish = was; } if (r.fish.length > fish + 3) continue; r.fish.sort((a, b) => Math.min(...a) - Math.min(...b)); return r;
  }
}

// ---- tangle: floats on pegs, ropes between them. Swap floats until no two ropes cross and none runs over somebody else's float
/** r.peg = [[x, y], ...] in 0..1. r.rope = [[a, b], ...] float numbers. at[float] = peg. */
const turn = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);
const meet = (a, b, c, d) => { const o = [turn(a, b, c), turn(a, b, d), turn(c, d, a), turn(c, d, b)]; return o[0] * o[1] < -1e-12 && o[2] * o[3] < -1e-12; };
const over = (a, b, p) => { const L = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2, t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L; if (t <= 0 || t >= 1) return false; return Math.hypot(a[0] + t * (b[0] - a[0]) - p[0], a[1] + t * (b[1] - a[1]) - p[1]) < .055; };
/** Which ropes are in trouble, by number. */
export function knots(r, at) { const P = at.map(i => r.peg[i]), bad = new Set(); r.rope.forEach(([a, b], i) => { r.rope.forEach(([c, d], j) => { if (j > i && a !== c && a !== d && b !== c && b !== d && meet(P[a], P[b], P[c], P[d])) { bad.add(i); bad.add(j); } }); P.forEach((p, k) => { if (k !== a && k !== b && over(P[a], P[b], p)) bad.add(i); }); }); return [...bad]; }
export const swap = (at, a, b) => { at = [...at]; [at[a], at[b]] = [at[b], at[a]]; return at; };
/** The fewest swaps from here to the answer it was made with. */
export const toward = (r, at) => { const bad = at.map((p, k) => k).filter(k => at[k] !== r.sol[k]); return bad.length ? [bad[0], at.indexOf(r.sol[bad[0]])] : null; };
export function makeTangle(R, level) {
  const [n, ropes, swaps] = { easy: [6, 7, 3], medium: [8, 10, 5], hard: [10, 14, 8] }[level];
  const ring = (k, rx, ry, off) => range(k).map(i => { const a = off + i / k * Math.PI * 2; return [.5 + rx * Math.sin(a), .5 + ry * Math.cos(a)]; }); const peg = { easy: ring(6, .46, .46, 0), medium: [...ring(6, .48, .47, .3), [.36, .44], [.64, .56]], hard: [...ring(7, .48, .48, 0), ...ring(3, .20, .20, .6)] }[level];
  for (let guard = 0; ; guard++) {
    const r = { n, peg, rope: [], sol: range(n) }; const pairs = mix(R, range(n).flatMap(a => range(a).map(b => [b, a]))); for (const e of pairs) { if (r.rope.length >= ropes) break; r.rope.push(e); if (knots(r, r.sol).length) r.rope.pop(); } if (r.rope.length < ropes) continue;
    const deg = range(n).map(i => r.rope.filter(e => e.includes(i)).length); if (deg.some(d => d < 2 || d > 5)) continue; const name = mix(R, range(n)), inv = range(n).map(i => name.indexOf(i)); r.rope = r.rope.map(([a, b]) => [name[a], name[b]].sort((x, y) => x - y)).sort((x, y) => x[0] - y[0] || x[1] - y[1]); r.sol = inv;
    let at = [...r.sol]; for (let k = 0; k < swaps; k++) { const [a, b] = mix(R, range(n)).slice(0, 2); at = swap(at, a, b); } if (knots(r, at).length < Math.min(ropes - 1, 4 + swaps / 2)) continue;
    let soon = false; for (let a = 0; a < n && !soon; a++) for (let b = 0; b < a; b++) if (!knots(r, swap(at, a, b)).length) { soon = true; break; } if (soon) continue; r.start = at; return r;
  }
}

// ---- leaps: the dolphin jumps exactly as many squares as it says where she is, straight up, down or across
export const jumps = (r, i) => { const { n } = r, x = i % n, y = i / n | 0, k = r.num[i]; return k ? [x - k >= 0 && i - k, x + k < n && i + k, y - k >= 0 && i - k * n, y + k < n && i + k * n].filter(v => v !== false) : []; };
/** The shortest way home from a square: the list of squares after it, or null. */
export function swim(r, from) { const back = { [from]: -1 }, Q = [from]; while (Q.length) { const i = Q.shift(); if (i === r.to) { const P = []; for (let k = i; k !== from; k = back[k]) P.unshift(k); return P; } for (const d of jumps(r, i)) if (!(d in back)) { back[d] = i; Q.push(d); } } return null; }
export function makeLeaps(R, level) {
  const [n, lo, hi] = { easy: [4, 5, 7], medium: [5, 8, 11], hard: [6, 11, 15] }[level]; let most = -1, best = null;
  for (let t = 0; ; t++) { const r = { n, from: n * (n - 1), to: n - 1, num: range(n * n).map(i => { const x = i % n, y = i / n | 0, far = Math.max(x, n - 1 - x, y, n - 1 - y); return among(R, 1, Math.min(far, level === 'hard' ? 4 : 3)); }) }; r.num[r.to] = 0; const P = swim(r, r.from); if (!P) continue; if (P.length < lo || P.length > hi) continue; r.best = P.length; const seen = new Set([r.from]), Q = [r.from]; while (Q.length) for (const d of jumps(r, Q.shift())) if (!seen.has(d)) { seen.add(d); Q.push(d); } if (range(n * n).some(i => seen.has(i) && !swim(r, i)) && level !== 'hard') continue; if (seen.size < n * n * .6) continue; return r; }
}

// ---- atoll: a number is an island with that many squares and only one number on it. Islands never touch side by side, the sea is all one sea, and there's never a pool of four
/** r.num = {square: size}. land = list of squares that are up. */
export function fault(r, land) { // the first thing wrong with a finished map, or null
  const { n } = r, L = new Set(land), seen = new Set(); for (const c of Object.keys(r.num)) if (!L.has(+c)) return ['bare', +c];
  for (const s of land) { if (seen.has(s)) continue; const P = [s], I = []; seen.add(s); while (P.length) { const c = P.pop(); I.push(c); for (const d of near(n, c)) if (L.has(d) && !seen.has(d)) { seen.add(d); P.push(d); } } const k = I.filter(c => r.num[c]); if (k.length > 1) return ['joined', k[0]]; if (!k.length) return ['nameless', I[0]]; if (I.length !== r.num[k[0]]) return [I.length < r.num[k[0]] ? 'small' : 'large', k[0]]; }
  const sea = range(n * n).filter(i => !L.has(i)); for (const i of sea) if (i % n < n - 1 && i < n * (n - 1) && [i + 1, i + n, i + n + 1].every(q => !L.has(q))) return ['pool', i]; return whole(n, sea) ? null : ['split', -1];
}
export const risen = (r, land) => !fault(r, land);
export function atolls(r, most = 2, limit = 60000) {
  const { n } = r, N = n * n, keys = Object.keys(r.num).map(Number).sort((a, b) => r.num[b] - r.num[a]), v = new Int8Array(N), own = new Int8Array(N).fill(-1), out = []; let left = limit; // v: 1 land, 2 sea
  const pool = i => { const x = i % n, y = i / n | 0; for (const [a, b] of [[0, 0], [-1, 0], [0, -1], [-1, -1]]) { const X = x + a, Y = y + b; if (X >= 0 && Y >= 0 && X < n - 1 && Y < n - 1) { const q = Y * n + X; if (v[q] === 2 && v[q + 1] === 2 && v[q + n] === 2 && v[q + n + 1] === 2) return true; } } return false; };
  // every island in turn, every shape it could be
  const shapes = (k, size, block) => { const res = [], start = keys[k], seenS = new Set(); const grow = (set, edge, dead) => { if (left-- < 0) return; if (set.length === size) { const key = [...set].sort((a, b) => a - b).join(); if (!seenS.has(key)) { seenS.add(key); res.push([...set]); } return; } const E = [...edge]; const D = new Set(dead); for (const e of E) { D.add(e); const ne = new Set(edge); ne.delete(e); for (const q of D) ne.delete(q); for (const d of near(n, e)) if (!set.includes(d) && !D.has(d) && !block(d)) ne.add(d); grow([...set, e], ne, D); } }; grow([start], new Set(near(n, start).filter(d => !block(d))), new Set()); return res; };
  const place = k => { if (out.length >= most || left < 0) return; if (k === keys.length) { const land = range(N).filter(i => own[i] >= 0); if (risen(r, land)) out.push(land); return; } const mine = keys[k], bad = d => own[d] >= 0 || (r.num[d] && d !== mine) || near(n, d).some(q => own[q] >= 0 || (r.num[q] && q !== mine)); if (near(n, mine).some(q => own[q] >= 0)) return; for (const s of shapes(k, r.num[mine], bad)) { s.forEach(c => { own[c] = k; }); place(k + 1); s.forEach(c => { own[c] = -1; }); if (out.length >= most) return; } }; place(0); return left < 0 ? [...out, null, null].slice(0, most) : out;
}
export function makeAtoll(R, level) {
  const [n, lo, hi, big] = { easy: [5, 9, 12, 4], medium: [6, 14, 18, 5], hard: [7, 20, 25, 6] }[level], N = n * n;
  for (;;) { // dig land wherever there's a pool of four, as long as the sea stays whole
    const L = new Set(); let ok = true; for (let t = 0; t < 200; t++) { const pools = []; for (let i = 0; i < N; i++) if (i % n < n - 1 && i < n * (n - 1)) { const q = [i, i + 1, i + n, i + n + 1]; if (q.every(c => !L.has(c))) pools.push(q); } const c = pools.length ? mix(R, pools[among(R, 0, pools.length - 1)])[0] : among(R, 0, N - 1); if (!pools.length && L.size >= lo) break; if (L.has(c)) continue; L.add(c); if (!whole(n, range(N).filter(i => !L.has(i)))) L.delete(c); } if (L.size < lo || L.size > hi) continue;
    const seen = new Set(), num = {}; for (const s of L) { if (seen.has(s)) continue; const P = [s], I = []; seen.add(s); while (P.length) { const c = P.pop(); I.push(c); for (const d of near(n, c)) if (L.has(d) && !seen.has(d)) { seen.add(d); P.push(d); } } if (I.length > big) { ok = false; break; } num[I[among(R, 0, I.length - 1)]] = I.length; } const k = Object.values(num); if (!ok || k.length < n - 2 || k.filter(v => v === 1).length > n / 2 - .5 || new Set(k).size < 3 || !k.includes(1) /* the hint says to start with the ones */) continue;
    const r = { n, num, sol: [...L].sort((a, b) => a - b) }; if (fault(r, r.sol)) continue; if (atolls(r, 2, 3500).length !== 1) continue; return r;
  }
}

// ---- oysters: a hidden row of pearls. Each try says how many are in the right place, and how many are right but in the wrong place
export const judge = (sol, t) => { const here = t.filter((v, i) => v === sol[i]).length, all = t.filter(v => sol.includes(v)).length; return [here, all - here]; };
const orders = (k, n) => { const out = [], go = a => { if (a.length === n) { out.push(a); return; } for (let i = 0; i < k; i++) if (!a.includes(i)) go([...a, i]); }; go([]); return out; };
/** Every answer that still fits what's been tried. tries = [[...pearls], ...] */
export const could = (r, tries) => orders(r.k, r.n).filter(s => tries.every(t => judge(s, t).join() === judge(r.sol, t).join()));
/** A good next try: one that could be the answer, and splits what's left the most ways. */
export const nextTry = (r, tries) => { const C = could(r, tries); if (C.length < 3) return C[0]; const pick = C.length > 60 ? C.filter((_, i) => i % Math.ceil(C.length / 40) === 0) : C; let best = pick[0], few = 1e9; for (const t of pick) { const g = {}; C.forEach(s => { const q = judge(s, t).join(); g[q] = (g[q] ?? 0) + 1; }); const w = Math.max(...Object.values(g)); if (w < few) { few = w; best = t; } } return best; };
export function makeOysters(R, level) { const [n, k, clues] = { easy: [3, 5, 1], medium: [4, 6, 1], hard: [4, 7, 0] }[level]; for (;;) { const sol = mix(R, range(k)).slice(0, n), r = { n, k, sol, old: [] }; while (r.old.length < clues) r.old.push(mix(R, range(k)).slice(0, n)); if (r.old.some(t => { const [a, b] = judge(sol, t); return a + b === 0 || a > 1 || a + b === n; })) continue; return r; } }

// ---- turtles: three rocks, and a big turtle never sits on a small one. s[size] = rock; size 0 is the littlest
export const top = (s, rock) => s.findIndex(v => v === rock);
export const canHop = (s, a, b) => { const i = top(s, a), j = top(s, b); return a !== b && i >= 0 && (j < 0 || i < j); };
export const hop = (s, a, b) => { s = [...s]; s[top(s, a)] = b; return s; };
/** The quickest way to get everybody onto `to`: [[from, to], ...]. */
export function parade(s, to) { const out = []; let c = [...s]; const go = (k, t) => { if (k < 0) return; if (c[k] === t) return go(k - 1, t); const o = 3 - c[k] - t; go(k - 1, o); out.push([c[k], t]); c[k] = t; go(k - 1, t); }; go(s.length - 1, to); return out; }
export function makeTurtles(R, level) { const [n, lo, hi] = { easy: [3, 7, 7], medium: [4, 11, 15], hard: [5, 18, 26] }[level]; for (;;) { const s = level === 'hard' || level === 'medium' && R() < .5 ? range(n).map(() => among(R, 0, 2)) : range(n).map(() => 0), to = 2, k = parade(s, to).length; if (k < lo || k > hi) continue; return { n, start: s, to, best: k }; } }

// ---- stand: pictures in bits of hanging glass. Which pictures, and in what order
export const SIGNS = ['shell', 'trident', 'wave', 'star', 'fish', 'crown', 'anchor', 'moon', 'turtle'];
export function makeStand(R, level) { const k = { easy: 2, medium: 3, hard: 3 }[level]; return { sol: mix(R, range(SIGNS.length)).slice(0, k), cut: { easy: 5, medium: 7, hard: 9 }[level], seed: among(R, 1, 9999) }; }

// ---- song: the whale sings a few notes, you sing them back, and each time she adds one
export function makeSong(R, level) { const [n, k] = { easy: [4, 4], medium: [5, 5], hard: [7, 6] }[level]; for (;;) { const s = range(n).map(() => among(R, 0, k - 1)); if (s.some((v, i) => i > 1 && v === s[i - 1] && v === s[i - 2]) || new Set(s).size < Math.min(3, k)) continue; return { k, sol: s }; } }

// ---- streets: a street of light joins each pair of crystals. Streets never cross or share a square, and every square gets lit
/** r.pair = [[a, b], ...]. way[c] = the squares of street c in order, starting at either end. */
export const lit = (r, way) => { const seen = new Set(way.flat()); return seen.size === r.n * r.n && way.flat().length === seen.size && way.every((w, c) => w.length > 1 && r.pair[c].includes(w[0]) && r.pair[c].includes(w.at(-1)) && w[0] !== w.at(-1) && w.every((q, i) => !i || near(r.n, w[i - 1]).includes(q))); };
export function lightings(r, most = 2, limit = 4e5) {
  const { n } = r, N = n * n, own = new Int8Array(N).fill(-1), out = []; let left = limit; r.pair.forEach(([a, b], c) => { own[a] = own[b] = c; }); const ways = r.pair.map(([a]) => [a]), NB = range(N).map(i => near(n, i));
  // a square that's still dark needs two ways out; a street's own end needs one
  const sound = (c, head) => { for (let i = 0; i < N; i++) if (own[i] < 0) { let k = 0; for (const d of NB[i]) if (own[d] < 0 || d === head || r.pair.some(([a, b], e) => (e > c && (d === a || d === b)) || (e === c && d === b))) k++; if (k < 2) return false; } return true; };
  const go = c => { if (out.length >= most || left-- < 0) return; const w = ways[c], h = w.at(-1), goal = r.pair[c][1]; for (const d of NB[h]) { if (d === goal) { w.push(d); if (c + 1 === r.pair.length) { if (own.every(v => v >= 0)) out.push(ways.map(q => [...q])); } else if (sound(c + 1, r.pair[c + 1][0])) go(c + 1); w.pop(); } else if (own[d] < 0) { if (NB[d].filter(q => w.includes(q)).length > 1) continue; own[d] = c; w.push(d); if (sound(c, d)) go(c); w.pop(); own[d] = -1; } if (out.length >= most) return; } };
  go(0); return left < 0 ? [...out, null, null].slice(0, most) : out;
}
export function makeStreets(R, level) {
  const [n, lo, hi] = { easy: [5, 4, 5], medium: [6, 5, 6], hard: [7, 6, 8] }[level], N = n * n;
  for (;;) { // cut a path that covers everything into streets
    let P = []; { const x0 = R() < .5; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const q = y % 2 ? n - 1 - x : x; P.push(x0 ? y * n + q : q * n + y); } } for (let t = 0; t < N * 12; t++) { if (R() < .5) P.reverse(); const h = P[0], d = near(n, h).filter(q => q !== P[1]); if (!d.length) continue; const k = P.indexOf(d[among(R, 0, d.length - 1)]); P = [...P.slice(0, k).reverse(), ...P.slice(k)]; }
    const S = [[P[0]]]; for (const q of P.slice(1)) { const w = S.at(-1); if (near(n, q).filter(d => w.includes(d)).length > 1 || w.length > 3 && R() < .07) S.push([q]); else w.push(q); } if (S.length < lo || S.length > hi || S.some(s => s.length < 3 || s.length > N / 2.2)) continue;
    if (S.some(s => s.some((q, i) => near(n, q).filter(d => s.includes(d)).length > (i && i < s.length - 1 ? 2 : 1)))) continue; const sol = mix(R, S), r = { n, pair: sol.map(s => [s[0], s.at(-1)]), sol }; if (lightings(r, 2).length !== 1) continue; return r;
  }
}
