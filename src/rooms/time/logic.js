// The nine puzzles of the Time Machine: making them, checking them and working out what to say next.
export const range = n => [...Array(n).keys()], shuffle = (L, R) => { L = [...L]; for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } return L; }, pick = (L, R) => L[Math.floor(R() * L.length)];
const sides = (w, h, i) => { const x = i % w, y = i / w | 0, L = []; if (x) L.push(i - 1); if (x < w - 1) L.push(i + 1); if (y) L.push(i - w); if (y < h - 1) L.push(i + w); return L; };
const round = (w, h, i, self) => { const x = i % w, y = i / w | 0, L = []; for (let b = y - 1; b <= y + 1; b++) for (let a = x - 1; a <= x + 1; a++) if (a >= 0 && b >= 0 && a < w && b < h && (self || a !== x || b !== y)) L.push(b * w + a); return L; };

// ---- 1. the calendar. Every patch of n days has 1 to n in it, and no two the same ever touch, corners included.
export function dayings(C, given, most = 2) {
  const n = C.w * C.h, size = C.patch.map(p => C.patch.filter(q => q === p).length), mates = range(n).map(i => [...new Set([...range(n).filter(j => j !== i && C.patch[j] === C.patch[i]), ...round(C.w, C.h, i)])]), out = [], D0 = range(n).map(i => given[i] ? 1 << given[i] : (1 << size[i] + 1) - 2), one = m => (m & m - 1) === 0, count = m => { let c = 0; for (; m; m &= m - 1) c++; return c; }; let left = 20000;
  const put = (D, i) => { const q = [i]; while (q.length) { const a = q.pop(); for (const j of mates[a]) if (D[j] & D[a]) { D[j] &= ~D[a]; if (!D[j]) return false; if (one(D[j])) q.push(j); } } return true; };
  const go = D => { if (out.length >= most || --left < 0) return; let b = -1, c = 99; for (let i = 0; i < n; i++) if (!one(D[i])) { const k = count(D[i]); if (k < c) { b = i; c = k; } } if (b < 0) return void out.push(D.map(m => 31 - Math.clz32(m))); for (let v = 1; v < 9; v++) if (D[b] >> v & 1) { const E = [...D]; E[b] = 1 << v; if (put(E, b)) go(E); } };
  const D = [...D0]; for (let i = 0; i < n; i++) if (one(D[i]) && !put(D, i)) return []; go(D); return left < 0 ? [...out, null, null] : out;
}
export function makeCalendar(R, lv) {
  const [w, h, big, keep] = { easy: [4, 4, 4, 3], medium: [5, 5, 5, 2], hard: [6, 6, 5, 0] }[lv], n = w * h;
  for (;;) {
    const patch = Array(n).fill(-1); let k = 0; for (const i of shuffle(range(n), R)) { if (patch[i] >= 0) continue; const L = [i], want = 2 + Math.floor(R() * (big - 1)) + (R() < .6 ? 1 : 0); patch[i] = k; while (L.length < Math.min(big, want)) { const F = [...new Set(L.flatMap(q => sides(w, h, q)))].filter(q => patch[q] < 0); if (!F.length) break; const q = pick(F, R); patch[q] = k; L.push(q); } k++; }
    const sz = range(k).map(q => patch.filter(p => p === q).length); if (sz.filter(s => s === 1).length > (lv === 'easy' ? 2 : 2) || !sz.includes(big)) continue;
    const C = { w, h, patch, k, size: patch.map(p => sz[p]) }, seedCell = Math.floor(R() * n), first = Array(n).fill(0); first[seedCell] = 1 + Math.floor(R() * C.size[seedCell]); const S = dayings(C, first, 30).filter(Boolean); if (!S.length) continue; const sol = pick(S, R);
    let given = [...sol]; for (const i of shuffle(range(n), R)) { const g = [...given]; g[i] = 0; if (dayings(C, g).length === 1) given = g; } if (given.filter(Boolean).length > n * .42) continue; for (const i of shuffle(range(n).filter(i => !given[i] && C.size[i] > 1), R).slice(0, keep)) given[i] = sol[i]; return { ...C, sol, given };
  }
}
/** Squares that break a rule as things stand. */
export const clashing = (C, v) => new Set(range(v.length).filter(i => v[i] && range(v.length).some(j => j !== i && v[j] === v[i] && (C.patch[i] === C.patch[j] || round(C.w, C.h, i).includes(j)))));
export const dated = (C, v) => v.every(Boolean) && !clashing(C, v).size;

// ---- 2. the tubes. Each fills from its bulb, as far as you like. The numbers say how many squares are lit in each row and column.
const lit = (T, v) => { const a = Array(T.w * T.h).fill(0); T.tubes.forEach((t, k) => t.forEach((i, j) => { a[i] = +(j < v[k]); })); return a; };
export const litCells = lit, sums = (T, a) => ({ rows: range(T.h).map(y => range(T.w).reduce((s, x) => s + a[y * T.w + x], 0)), cols: range(T.w).map(x => range(T.h).reduce((s, y) => s + a[y * T.w + x], 0)) });
export function fillings(T, most = 2) {
  const K = T.tubes.length, L = [...T.rows, ...T.cols], on = T.tubes.map(t => t.map(i => [i / T.w | 0, T.h + i % T.w])), room = Array(K + 1).fill(0).map(() => Array(L.length).fill(0)), out = []; for (let k = K - 1; k >= 0; k--) { room[k] = [...room[k + 1]]; on[k].forEach(p => p.forEach(l => room[k][l]++)); } let steps = 200000;
  const go = (k, need, v) => { if (out.length >= most || --steps < 0) return; if (need.some((q, l) => q < 0 || q > room[k][l])) return; if (k === K) return void out.push([...v]); const q = [...need]; go(k + 1, q, [...v, 0]); on[k].forEach((p, j) => { p.forEach(l => q[l]--); go(k + 1, q, [...v, j + 1]); }); }; go(0, L, []); return steps < 0 ? [...out, null, null] : out;
}
export function makeTubes(R, lv) {
  const [w, h, far, bend] = { easy: [4, 4, 4, 0], medium: [5, 5, 4, .25], hard: [6, 6, 5, .35] }[lv], n = w * h;
  for (;;) {
    const at = Array(n).fill(-1), tubes = []; for (const i of shuffle(range(n), R)) { if (at[i] >= 0) continue; const t = [i], len = 2 + Math.floor(R() * (far - 1)); at[i] = tubes.length; let d = 0; while (t.length < len) { const e = t.at(-1), F = sides(w, h, e).filter(q => at[q] < 0), on = F.find(q => q - e === d); if (!F.length) break; const q = d && on !== undefined && R() > bend ? on : d && R() > bend ? undefined : pick(F, R); if (q === undefined) break; d = q - e; at[q] = tubes.length; t.push(q); } if (t.length < 2) { at[i] = -2; continue; } tubes.push(t); }
    if (at.filter(q => q < 0).length > (lv === 'easy' ? 2 : 3)) continue; const T = { w, h, tubes }, sol = tubes.map(t => Math.floor(R() * (t.length + 1))), { rows, cols } = sums(T, lit(T, sol)); if (sol.filter((v, k) => v > 0 && v < tubes[k].length).length < 2 || sol.filter(v => !v).length > tubes.length * .4) continue; Object.assign(T, { rows, cols, sol }); if (fillings(T).length === 1) return T;
  }
}
export const charged = (T, v) => { const s = sums(T, lit(T, v)); return s.rows.every((q, i) => q === T.rows[i]) && s.cols.every((q, i) => q === T.cols[i]); };

// ---- 3. lost property. Things that have ended up in the wrong age.
export const AGES = ['dinosaurs', 'pharaohs', 'knights', 'pirates', 'steam', 'moon', 'robots'];
export function makeLost(R, lv) { const n = { easy: 5, medium: 6, hard: 7 }[lv], drop = lv === 'hard' ? [] : lv === 'medium' ? [pick([2, 3, 4], R)] : shuffle([2, 3, 4], R).slice(0, 2), ages = range(7).filter(i => !drop.includes(i)); for (;;) { const start = shuffle(range(n), R); if (start.every((q, i) => q !== i)) return { n, ages, start }; } }
export const sorted = v => v.every((q, i) => q === i);

// ---- 4. the valley, then and now and later. 0 bare, 1 acorn or tree, 2 pond, 3 sheep, 4 tent or cottage; and later 5 blossom, 6 tower, 7 ruin.
export function grow(row) {
  const by = (L, i, v) => L[i - 1] === v || L[i + 1] === v, now = row.map((q, i) => q === 1 && by(row, i, 3) ? 0 : q);
  return [now, now.map((q, i) => q === 1 ? by(now, i, 2) ? 5 : 1 : q === 0 ? by(now, i, 1) && !by(now, i, 3) ? 1 : 0 : q === 4 ? by(now, i, 1) ? 6 : 7 : q)];
}
const deals = L => { const out = [], go = (a, left) => { if (!left.length) return out.push(a); [...new Set(left)].forEach(v => { const q = [...left]; q.splice(q.indexOf(v), 1); go([...a, v], q); }); }; go([], [...L].sort()); return out; };
export const plantings = V => deals(V.things).filter(r => grow(r)[1].join() === V.want.join());
export function makeValley(R, lv) {
  const sets = { easy: [[1, 2, 3, 0, 4], [1, 1, 2, 3, 0], [1, 2, 0, 0, 4]], medium: [[1, 1, 2, 3, 0, 4], [1, 2, 3, 0, 0, 4], [1, 1, 2, 3, 4, 4]], hard: [[1, 1, 2, 3, 0, 0, 4], [1, 1, 2, 3, 0, 4, 4], [1, 1, 2, 2, 3, 0, 4]] }[lv];
  for (;;) { const things = pick(sets, R), sol = shuffle(things, R), want = grow(sol)[1], V = { n: things.length, things: [...things], want, sol }; if (plantings(V).length !== 1 || lv !== 'easy' && want.filter(q => q === 7).length > 1) continue; const changed = want.filter((q, i) => q !== sol[i]).length; if (changed < 2) continue; for (let t = 0; t < 60; t++) { const start = shuffle(things, R), off = start.filter((q, i) => q !== sol[i]).length; if (off >= V.n - 1 && grow(start)[1].filter((q, i) => q === want[i]).length <= V.n / 2) return { ...V, start }; } }
}
export const grown = (V, v) => grow(v)[1].join() === V.want.join();

// ---- 5. rewind. Nine blocks, and four buttons that each turn four of them a quarter turn. Move: [which four, 1 clockwise or -1 back].
export const spin = (g, [q, d]) => { const a = [...g], i = (q >> 1) * 3 + q % 2, L = [i, i + 1, i + 4, i + 3]; L.forEach((c, k) => { a[L[(k + d + 4) % 4]] = g[c]; }); return a; };
const SPINS = range(4).flatMap(q => [[q, 1], [q, -1]]);
export function unwind(g, goal, far = 8) {
  const key = a => a.join(''), A = new Map([[key(g), []]]), B = new Map([[key(goal), []]]); if (key(g) === key(goal)) return []; let FA = [g], FB = [goal], done = 0;
  while (done < far) { const fore = FA.length <= FB.length, F = fore ? FA : FB, S = fore ? A : B, O = fore ? B : A, next = []; for (const a of F) { const p = S.get(key(a)); for (const m of SPINS) { const b = spin(a, m), q = key(b); if (S.has(q)) continue; const path = fore ? [...p, m] : [[m[0], -m[1]], ...p]; S.set(q, path); const o = O.get(q); if (o) return fore ? [...path, ...o] : [...o, ...path]; next.push(b); } } if (fore) FA = next; else FB = next; done++; if (!next.length) break; } return null;
}
export function makeRewind(R, lv) {
  const [k, lost] = { easy: [3, 0], medium: [4, 1], hard: [6, 2] }[lv], goals = [[0, 0, 0, 1, 1, 1, 2, 2, 2], [0, 1, 2, 0, 1, 2, 0, 1, 2], [0, 1, 0, 1, 2, 1, 0, 1, 0], [0, 0, 1, 0, 2, 1, 2, 2, 1]];
  for (;;) { const goal = pick(goals, R), log = []; while (log.length < k) { const m = Math.floor(R() * 4); if (log.length > 1 && log.at(-1) === m && log.at(-2) === m) continue; log.push(m); } const start = log.reduce((g, q) => spin(g, [q, 1]), goal), s = unwind(start, goal, k); if (!s || s.length < k || new Set(log).size < Math.min(3, k - 1)) continue; const mid = range(k - 2).map(i => i + 1), gone = shuffle(mid, R).slice(0, lost).sort((a, b) => a - b); if (gone.length === 2 && gone[1] - gone[0] === 1) continue; return { goal, start, log, gone }; }
}

// ---- 6. the mouse and his echo. The echo does everything the mouse did, so many beats later. A gate is open while the echo's on its plate.
/** State: where the mouse has been, newest last, `late`+1 of them. A move to the same square is a wait. */
export const ghost = s => s[0];
export function can(E, s, to) { const at = s.at(-1); if (to !== at && !sides(E.w, E.h, at).includes(to) || E.wall[to]) return false; const g = E.gates.find(q => q.at === to); return !g || to === at || s[1] === g.plate; }
export const beat = (s, to) => [...s.slice(1), to];
export const met = (E, s) => s.at(-1) !== s[0] && E.ends.includes(s.at(-1)) && E.ends.includes(s[0]);
export function walk(E, s, far = 60) {
  const key = a => a.reduce((n, q) => n * 64 + q, 0), seen = new Map([[key(s), null]]); let F = [s]; if (met(E, s)) return []; for (let d = 0; d < far && F.length; d++) { const next = []; for (const a of F) for (const to of [...sides(E.w, E.h, a.at(-1)), a.at(-1)]) { if (!can(E, a, to)) continue; const b = beat(a, to), k = key(b); if (seen.has(k)) continue; seen.set(k, [key(a), to]); if (met(E, b)) { const path = []; let q = k; while (seen.get(q)) { const [p, m] = seen.get(q); path.unshift(m); q = p; } return path; } next.push(b); } F = next; } return null;
}
export const opening = E => Array(E.late + 1).fill(E.from);
/** How soon the mouse and his echo can be on each pair of squares at once: one look round covers them all. */
function pairsIn(E, far) {
  const N = range(E.w * E.h).map(i => [...sides(E.w, E.h, i), i].filter(q => !E.wall[q])), gate = Array(E.w * E.h).fill(-1), seen = new Set(), out = new Map(), key = a => a.reduce((n, q) => n * 64 + q, 0); E.gates.forEach(g => { gate[g.at] = g.plate; }); let F = [opening(E)]; seen.add(key(F[0]));
  for (let d = 1; d <= far && F.length; d++) { const next = []; for (const a of F) { const at = a.at(-1); for (const to of N[at]) { if (to !== at && gate[to] >= 0 && a[1] !== gate[to]) continue; const b = beat(a, to), k = key(b); if (seen.has(k)) continue; seen.add(k); const p = Math.min(b[0], to) * 64 + Math.max(b[0], to); if (b[0] !== to && !out.has(p)) out.set(p, d); next.push(b); } } F = next; } return out;
}
export function makeEcho(R, lv) {
  const [w, h, late, ng, nw, lo, hi] = { easy: [5, 4, 2, 1, 4, 7, 12], medium: [5, 5, 3, 1, 6, 10, 17], hard: [6, 5, 3, 2, 8, 14, 24] }[lv], n = w * h;
  for (;;) {
    const L = shuffle(range(n), R), wall = Array(n).fill(0); L.slice(0, nw).forEach(i => { wall[i] = 1; }); const rest = L.slice(nw), from = rest[0], gates = range(ng).map(k => ({ at: rest[1 + k * 2], plate: rest[2 + k * 2] })), E = { w, h, late, wall, from, gates }, spare = new Set(rest.slice(1 + ng * 2));
    // nothing walled in, and the gates have to matter
    const reach = open => { const s = new Set([from]), q = [from]; while (q.length) for (const j of sides(w, h, q.pop())) if (!wall[j] && !s.has(j) && (open || !gates.some(g => g.at === j))) { s.add(j); q.push(j); } return s; }; if (reach(true).size !== n - nw) continue; const shut = reach(false); if (shut.size > n - nw - ng - 2) continue;
    const all = pairsIn(E, hi), good = [...all].filter(([p, d]) => d >= lo && spare.has(p >> 6) && spare.has(p % 64) && !(shut.has(p >> 6) && shut.has(p % 64))); if (!good.length) continue;
    const less = ng < 2 ? [] : gates.map(g => pairsIn({ ...E, gates: gates.filter(q => q !== g), wall: wall.map((v, i) => i === g.at ? 1 : v) }, hi + 4)), L2 = good.filter(([p]) => less.every(m => !m.has(p))); if (!L2.length) continue;
    const far = Math.max(...L2.map(q => q[1])), [p] = pick(L2.filter(q => q[1] >= far - 2), R); E.ends = [p >> 6, p % 64]; return { ...E, sol: walk(E, opening(E), hi) };
  }
}

// ---- 7. the picture in lights. Each number says how many are lit in the three by three round it, itself as well.
const ART = {
  easy: [['.###.', '#.#.#', '#.###', '#...#', '.###.'], ['.#.#.', '#####', '#####', '.###.', '..#..'], ['#####', '.###.', '..#..', '.###.', '#####'], ['..#..', '.###.', '#####', '..#..', '..#..'], ['..#..', '.###.', '#####', '.###.', '.#.#.']],
  medium: [['.####..', '.#.###.', '##.#.#.', '...###.', '.#####.', '.####..', '..#.#..'], ['#######', '.#####.', '..###..', '...#...', '..###..', '.#####.', '#######'], ['...#...', '..###..', '..#.#..', '..###..', '.#####.', '##.#.##', '...#...'], ['.##.##.', '#######', '##.#.##', '.#####.', '...#...', '.#.#.#.', '..###..'], ['#######', '#######', '#.###.#', '.#####.', '..###..', '...#...', '.#####.']],
  hard: [['.####...', '##.###..', '#####...', '...##...', '..#####.', '.######.', '..####..', '...#.#..'], ['########', '.#....#.', '..####..', '...##...', '...##...', '..#..#..', '.#.##.#.', '########'], ['..####..', '.#.##.#.', '#..#...#', '#..##..#', '#......#', '#......#', '.#....#.', '..####..'], ['...##...', '..####..', '..#..#..', '..####..', '..####..', '.######.', '##.##.##', '...##...'], ['.##..##.', '########', '###..###', '.######.', '...##...', '.#.##...', '..###.#.', '...####.']] };
export const around = (M, i) => round(M.w, M.h, i, true);
export function picturings(M, clues, most = 2) {
  const n = M.w * M.h, C = clues.map(([i, v]) => [around(M, i), v]), by = range(n).map(i => C.flatMap((c, k) => c[0].includes(i) ? [k] : [])), out = []; let left = 4000;
  const tidy = (v, q) => { while (q.length) { const [L, want] = C[q.pop()]; let on = 0, un = 0; for (const i of L) if (v[i] === 1) on++; else if (v[i] < 0) un++; if (on > want || on + un < want) return false; if (!un || on !== want && on + un !== want) continue; const s = on === want ? 0 : 1; for (const i of L) if (v[i] < 0) { v[i] = s; q.push(...by[i]); } } return true; };
  const go = v => { if (out.length >= most || --left < 0) return; const i = range(n).filter(i => v[i] < 0).sort((a, b) => by[b].length - by[a].length)[0]; if (i === undefined) return void out.push(v); for (const s of [1, 0]) { const a = [...v]; a[i] = s; if (tidy(a, [...by[i]])) go(a); } }; const v = Array(n).fill(-1); if (tidy(v, range(C.length))) go(v); return left < 0 ? [...out, null, null] : out;
}
export function makeMosaic(R, lv) {
  const a = pick(ART[lv], R), flip = R() < .5, rows = flip ? a.map(r => [...r].reverse().join('')) : a, h = rows.length, w = rows[0].length, sol = rows.join('').split('').map(c => +(c === '#')), M = { w, h, sol }, all = range(w * h).map(i => [i, around(M, i).reduce((s, j) => s + sol[j], 0)]); if (picturings(M, all).length !== 1) return makeMosaic(R, lv);
  let clues = all; const keep = { easy: .62, medium: .52, hard: .44 }[lv] * w * h; for (const c of shuffle(all, R)) { if (clues.length <= keep) break; const q = clues.filter(k => k !== c); if (picturings(M, q).length === 1) clues = q; } return { ...M, clues, art: ART[lv].indexOf(a) };
}
/** marks: 0 not touched, 1 lit, 2 crossed off. */
export const pictured = (M, v) => v.every((q, i) => (q === 1 ? 1 : 0) === M.sol[i]);
export const upset = (M, v) => new Set(M.clues.filter(([i, want]) => { const L = around(M, i), on = L.filter(j => v[j] === 1).length, un = L.filter(j => !v[j]).length; return on > want || on + un < want; }).map(c => c[0]));

// ---- 8. the flower beds. Each kind opens once every so many years. Two levers jump forward and back.
export const stage = (B, k, y) => ((y - B.late[k]) % B.every[k] + B.every[k]) % B.every[k];   // 0 is wide open
export const blooming = (B, y) => B.every.every((_, k) => stage(B, k, y) === 0);
export function jumps(B, y, most = 40) { const seen = new Map([[y, null]]); let F = [y]; if (blooming(B, y)) return []; for (let d = 0; d < most && F.length; d++) { const next = []; for (const a of F) for (const [k, j] of B.jump.entries()) { const b = a + j; if (b < 0 || b > B.top || seen.has(b)) continue; seen.set(b, [a, k]); if (blooming(B, b)) { const p = []; let q = b; while (seen.get(q)) { p.unshift(seen.get(q)[1]); q = seen.get(q)[0]; } return p; } next.push(b); } F = next; } return null; }
export function makeBloom(R, lv) {
  const [E, J, top, lo, hi] = { easy: [[[2, 3, 5], [3, 4, 2]], [[5, -2], [4, -3], [5, -3]], 30, 3, 6], medium: [[[3, 4, 5], [2, 5, 7], [3, 5, 4]], [[7, -4], [8, -5], [7, -5]], 60, 5, 9], hard: [[[3, 4, 5, 7], [3, 5, 7, 2], [4, 3, 7, 5]], [[11, -6], [9, -7], [13, -8]], 99, 7, 14] }[lv];
  for (;;) { const every = shuffle(pick(E, R), R), late = every.map(p => Math.floor(R() * p)), B = { every, late, jump: pick(J, R), top, from: Math.floor(R() * top * .5) }, p = jumps(B, B.from); if (!p || p.length < lo || p.length > hi || new Set(p).size < 2 || every.some((_, k) => stage(B, k, B.from) === 0) && lv !== 'hard') continue; return { ...B, sol: p }; }
}

// ---- 9. the great clock. Touch a number and it goes out, and both hands swing that many places, one each way. Put them all out.
export const swing = (H, i) => [(i + H.num[i]) % H.n, (i - H.num[i] + H.n) % H.n];
/** did: the places touched so far, in order. */
export const allowed = (H, did) => { if (!did.length) return range(H.n); return [...new Set(swing(H, did.at(-1)))].filter(i => !did.includes(i)); };
export function strokes(H, did = [], budget = 60000) { let left = budget; const go = L => { if (L.length === H.n) return L; if (--left < 0) return null; const A = allowed(H, L).map(i => [i, allowed(H, [...L, i]).length]).sort((a, b) => a[1] - b[1]); for (const [i] of A) { const s = go([...L, i]); if (s) return s; } return null; }; return go([...did]); }
export function makeHands(R, lv) {
  const n = { easy: 6, medium: 8, hard: 11 }[lv], top = Math.floor(n / 2);
  for (;;) { const order = shuffle(range(n), R), num = Array(n).fill(0); order.forEach((a, i) => { const b = order[i + 1]; if (b === undefined) { num[a] = 1 + Math.floor(R() * top); return; } const d = (b - a + n) % n; num[a] = Math.min(d, n - d); }); const H = { n, num }; if (new Set(num).size < Math.min(3, top)) continue; const good = range(n).filter(i => strokes(H, [i], 20000)).length; if (good > n * (lv === 'easy' ? .67 : .5)) continue; return { ...H, sol: order }; }
}
export const struck = (H, did) => did.length === H.n;
