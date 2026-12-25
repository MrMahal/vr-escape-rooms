// Puzzle maths for the Space Station. No three.js in here, so the tests can check it on its own.
const sum = a => a.reduce((x, y) => x + y, 0);

// ---- power board: switch squares on or off so every row and column adds up. n x n numbers.
export function countGrid(num, rows, cols, n, cap = 2) {
  const sub = num.map((_, r) => 0); const S = []; for (let r = 0; r < n; r++) { S[r] = []; for (let m = 0; m < 1 << n; m++) { let t = 0; for (let c = 0; c < n; c++) if (m >> c & 1) t += num[r * n + c]; if (t === rows[r]) S[r].push(m); } }
  const left = [...cols]; let k = 0; const go = r => { if (k >= cap) return; if (r === n) { if (left.every(v => !v)) k++; return; } for (const m of S[r]) { let ok = true; for (let c = 0; c < n; c++) if (m >> c & 1) { left[c] -= num[r * n + c]; if (left[c] < 0) ok = false; } if (ok) go(r + 1); for (let c = 0; c < n; c++) if (m >> c & 1) left[c] += num[r * n + c]; } }; go(0); return k;
}
export const totals = (num, on, n) => ({ rows: Array.from({ length: n }, (_, r) => sum(num.slice(r * n, r * n + n).map((v, c) => on[r * n + c] ? v : 0))), cols: Array.from({ length: n }, (_, c) => sum(Array.from({ length: n }, (_, r) => on[r * n + c] ? num[r * n + c] : 0))) });
export function makeGrid(R, level) {
  const n = { easy: 3, medium: 4, hard: 5 }[level], hi = { easy: 6, medium: 9, hard: 9 }[level];
  for (let t = 0; t < 20000; t++) { const num = Array.from({ length: n * n }, () => R.int(hi) + 1), sol = num.map(() => R() < .55); const w = totals(num, sol, n); const q = a => { const k = sum(a.map(v => v ? 1 : 0)); return k > 0 && k < n; }; let ok = true; for (let i = 0; i < n && ok; i++) ok = q(sol.slice(i * n, i * n + n)) && q(sol.filter((_, k) => k % n === i)); if (!ok) continue; if (countGrid(num, w.rows, w.cols, n) === 1) return { n, num, sol, ...w }; }
  throw new Error('no grid');
}

// ---- cargo bay: crates cut from a full bay, so there is always a way to fill it. Crates never need turning.
export function makeCargo(R, level) {
  const [w, h, k] = { easy: [4, 4, 4], medium: [5, 4, 5], hard: [5, 5, 6] }[level]; const N = (i) => { const x = i % w, y = i / w | 0; return [x && i - 1, x < w - 1 && i + 1, y && i - w, y < h - 1 && i + w].map((v, q) => v === false || (v === 0 && !(q === 0 && x === 1) && !(q === 2 && y === 1)) ? -1 : v).filter(v => v >= 0); };
  for (let t = 0; t < 20000; t++) {
    const g = Array(w * h).fill(-1), P = Array.from({ length: k }, () => []); R.shuffle([...g.keys()]).slice(0, k).forEach((c, i) => { g[c] = i; P[i].push(c); }); let left = w * h - k;
    while (left) { const L = P.map((p, i) => [i, p.flatMap(N).filter(c => g[c] < 0)]).filter(q => q[1].length).sort((a, b) => P[a[0]].length - P[b[0]].length); const [i, c] = L[R() < .75 ? 0 : R.int(L.length)]; const q = R.pick(c); g[q] = i; P[i].push(q); left--; }
    if (P.some(p => p.length < 3 || p.length > 5)) continue; const box = P.map(p => { const xs = p.map(c => c % w), ys = p.map(c => c / w | 0), x = Math.min(...xs), y = Math.min(...ys); return { x, y, w: Math.max(...xs) - x + 1, h: Math.max(...ys) - y + 1, cells: p.map(c => [c % w - x, (c / w | 0) - y]).sort((a, b) => a[1] - b[1] || a[0] - b[0]) }; });
    if (box.some(b => b.w > 4 || b.h > 3)) continue; if (box.some(b => b.w * b.h === b.cells.length && b.cells.length === 4 && b.w === 4)) continue; if (new Set(box.map(b => b.cells.join('|'))).size < k) continue; return { w, h, pieces: box };
  } throw new Error('no cargo');
}
/** Does crate p fit with its corner at x, y, given the squares already taken? */
export const cargoFits = (w, h, taken, p, x, y) => p.cells.every(([a, b]) => x + a >= 0 && x + a < w && y + b >= 0 && y + b < h && !taken.has((y + b) * w + x + a));
/** Finish the packing from here: an array of [x, y] for each crate not yet placed, or null. */
export function finishCargo(C, placed) { const taken = new Set(); C.pieces.forEach((p, i) => { if (placed[i]) p.cells.forEach(([a, b]) => taken.add((placed[i][1] + b) * C.w + placed[i][0] + a)); }); const out = placed.map(q => q && [...q]); const go = () => { let c = 0; while (c < C.w * C.h && taken.has(c)) c++; if (c === C.w * C.h) return true; for (let i = 0; i < C.pieces.length; i++) { if (out[i]) continue; const p = C.pieces[i], [a, b] = p.cells[0], x = c % C.w - a, y = (c / C.w | 0) - b; if (!cargoFits(C.w, C.h, taken, p, x, y)) continue; p.cells.forEach(([u, v]) => taken.add((y + v) * C.w + x + u)); out[i] = [x, y]; if (go()) return true; out[i] = null; p.cells.forEach(([u, v]) => taken.delete((y + v) * C.w + x + u)); } return false; }; return go() ? out : null; }

// ---- reactor rods: guess the colours. Green for right colour in the right slot, amber for right colour, wrong slot.
export const RODS = { easy: [3, 4], medium: [4, 5], hard: [4, 6] };
export const makeRods = (R, level) => { const [n, k] = RODS[level]; return { n, k, code: R.shuffle([...Array(k).keys()]).slice(0, n) }; };
export const mark = (g, code) => { const right = g.filter((v, i) => v === code[i]).length; const all = g.reduce((t, v, i) => t + (code.includes(v) && g.indexOf(v) === i ? 1 : 0), 0); return [right, Math.max(0, all - right)]; };

// ---- plant strands: every sign has one partner, and the left-hand side repeats. Some signs have been eaten.
export function makeStrand(R, level) {
  const [len, per, gone] = { easy: [6, 2, 3], medium: [8, 3, 6], hard: [9, 4, 8] }[level], p = R.shuffle([0, 1, 2, 3]), mate = []; mate[p[0]] = p[1]; mate[p[1]] = p[0]; mate[p[2]] = p[3]; mate[p[3]] = p[2];
  for (let t = 0; t < 9999; t++) { const base = Array.from({ length: per }, () => R.int(4)); if (new Set(base).size < Math.min(per, 3) - (per > 2 ? 0 : 0)) continue; if (per === 4 && (base[0] === base[2] && base[1] === base[3])) continue; const L = Array.from({ length: len }, (_, i) => base[i % per]), Q = L.map(v => mate[v]); const cells = [...L, ...Q], show = cells.map(() => true); const off = R.shuffle([...cells.keys()]).slice(0, gone + (level === 'hard' ? 2 : level === 'medium' ? 1 : 1)); off.forEach(i => { show[i] = false; });
    // at least one rung has lost both signs, so the repeat matters, and every step of the repeat can still be seen somewhere
    const both = L.map((_, i) => !show[i] && !show[i + len]); if (level !== 'easy' && !both.some(v => v)) continue; if (both.filter(v => v).length > (level === 'hard' ? 3 : 2)) continue; let ok = true; for (let q = 0; q < per; q++) if (!L.some((_, i) => i % per === q && !both[i])) ok = false; if (!ok) continue; if (both.slice(0, per).some(v => v)) continue; return { len, per, mate, cells, show }; }
  throw new Error('no strand');
}

// ---- sand rover. Heading 0 up, 1 right, 2 down, 3 left. Rocks block; the sample has to be collected before the pad.
export const DIR = [[0, -1], [1, 0], [0, 1], [-1, 0]];
export function drive(M, s, c) { if (c === 'L') return { ...s, d: (s.d + 3) % 4 }; if (c === 'R') return { ...s, d: (s.d + 1) % 4 }; const x = s.x + DIR[s.d][0], y = s.y + DIR[s.d][1]; if (x < 0 || y < 0 || x >= M.n || y >= M.n || M.rocks.includes(y * M.n + x)) return { ...s, bump: true }; return { ...s, x, y, got: s.got || y * M.n + x === M.sample }; }
export const home = (M, s) => s.got && s.y * M.n + s.x === M.pad;
export function route(M, s0 = M.start) { const K = s => `${s.x},${s.y},${s.d},${+s.got}`; let Q = [[s0, '']]; const seen = new Set([K(s0)]); if (home(M, s0)) return ''; while (Q.length) { const N = []; for (const [s, p] of Q) for (const c of 'FLR') { const q = drive(M, s, c); if (q.bump) continue; if (home(M, q)) return p + c; const k = K(q); if (seen.has(k)) continue; seen.add(k); N.push([q, p + c]); } Q = N; } return null; }
export function makeRover(R, level) {
  const [n, rocks, lo, hi, max] = { easy: [4, 3, 6, 8, 10], medium: [5, 6, 9, 12, 14], hard: [6, 10, 13, 16, 18] }[level];
  for (let t = 0; t < 20000; t++) { const c = R.shuffle([...Array(n * n).keys()]), d = R.int(4), M = { n, max, rocks: c.slice(3, 3 + rocks), sample: c[1], pad: c[2], start: { x: c[0] % n, y: c[0] / n | 0, d, got: false } }; const r = route(M); if (r === null || r.length < lo || r.length > hi) continue; M.best = r.length; return M; } throw new Error('no rover');
}

// ---- star chart: hop from star to star, never the same one twice, and burn exactly the fuel you have.
export const STARS = ['VEGA', 'ALTAIR', 'RIGEL', 'SIRIUS', 'POLARIS', 'DENEB', 'ANTARES', 'CASTOR', 'MIRA', 'ORION', 'LYRA', 'HALE'];
export function routes(M, fuel, cap = 99) { const out = []; const go = (a, left, P) => { if (out.length >= cap) return; if (a === M.end) { if (!left) out.push([...P]); return; } for (const [b, c] of M.adj[a]) if (c <= left && !P.includes(b)) { P.push(b); go(b, left - c, P); P.pop(); } }; go(M.start, fuel, [M.start]); return out; }
export const burnt = (M, P) => P.slice(1).reduce((t, b, i) => t + M.adj[P[i]].find(q => q[0] === b)[1], 0);
export function makeChart(R, level) {
  const [cx, cy, lo, hi, extra] = { easy: [4, 2, 3, 5, .35], medium: [4, 3, 5, 7, .30], hard: [5, 3, 6, 9, .40] }[level]; const n = cx * cy;
  for (let t = 0; t < 20000; t++) {
    const pos = Array.from({ length: n }, (_, i) => [(i % cx + .5 + (R() - .5) * .42) / cx, ((i / cx | 0) + .5 + (R() - .5) * .40) / cy]), E = []; for (let i = 0; i < n; i++) { if (i % cx < cx - 1) E.push([i, i + 1]); if (i + cx < n) E.push([i, i + cx]); const x = i % cx; if (x < cx - 1 && i + cx < n) { if (R() < extra) E.push(R() < .5 ? [i, i + cx + 1] : [i + 1, i + cx]); } }
    const adj = pos.map(() => []); E.filter(() => R() < .86).forEach(([a, b]) => { const c = 1 + R.int(9); adj[a].push([b, c]); adj[b].push([a, c]); }); const M = { pos, adj, start: (R.int(cy)) * cx, end: R.int(cy) * cx + cx - 1 }; const all = []; const go = (a, P, f) => { if (all.length > 4000) return; if (a === M.end) { all.push([f, P.length - 1, [...P]]); return; } for (const [b, c] of adj[a]) if (!P.includes(b)) { P.push(b); go(b, P, f + c); P.pop(); } }; go(M.start, [M.start], 0);
    const byF = {}; all.forEach(q => (byF[q[0]] ??= []).push(q)); const least = Math.min(...all.map(q => q[0])); const C = all.filter(q => byF[q[0]].length === 1 && q[1] >= lo && q[1] <= hi && q[0] !== least); if (!C.length || adj.some(q => !q.length)) continue; const pick = R.pick(C); M.fuel = pick[0]; M.sol = pick[2]; return M;
  } throw new Error('no chart');
}

// ---- docking: three dials, each from -6 to 6. The first two also tilt the ship a little.
export const dockPose = (v, level) => { const c = { easy: 0, medium: 1, hard: 1 }[level]; return { x: v[0] + (level === 'hard' ? v[1] : 0), y: v[1], r: v[2] + c * (v[0] - v[1]) }; };
export function makeDock(R, level) { for (;;) { const goal = [0, 1, 2].map(() => R.int(9) - 4), v = [0, 1, 2].map(() => R.int(11) - 5); const a = dockPose(goal, level), b = dockPose(v, level); if (Math.abs(a.x) > 5 || Math.abs(a.r) > 6 || goal.some(q => !q)) continue; if (v.filter((q, i) => Math.abs(q - goal[i]) > 1).length < 3 || Math.abs(b.x) > 7) continue; return { goal, v }; } }

// ---- launch checklist. Each line can be worked out from things already seen and from the switches above it.
export function makeLaunch(R, level, F) {
  const NAMES = ['LIGHTS', 'HEATING', 'RADIO', 'ENGINES', 'SHIELDS', 'ANCHOR'], n = level === 'easy' ? 5 : 6; for (;;) {
    const v = [], L = []; const col = F.rod.name, other = R.pick(F.rods.filter(c => c !== col)), ask = R() < .55 ? [col, other] : R.shuffle(F.rods.filter(c => c !== col)).slice(0, 2); R() < .5 && ask.reverse(); L.push(`UP if the first reactor rod is ${ask[0]} or ${ask[1]}.`); v.push(ask.includes(col));
    const lim = F.fuel + R.pick([-3, -2, 2, 3]); L.push(`UP if the star route burnt more than ${lim} fuel.`); v.push(F.fuel > lim);
    const rel = R.pick([0, 1]); const same = R() < .5; L.push(`${same ? 'The same as' : 'The opposite of'} ${NAMES[rel]}.`); v.push(same ? v[rel] : !v[rel]);
    if (level === 'easy') { const k = R.pick([0, 1, 2]), s2 = R() < .5; L.push(`${s2 ? 'The same as' : 'The opposite of'} ${NAMES[k]}.`); v.push(s2 ? v[k] : !v[k]); }
    else { const [a, b] = R.shuffle([0, 1, 2]).slice(0, 2).sort(), t = R.pick(['same', 'both', 'either']); L.push(t === 'same' ? `UP only if ${NAMES[a]} and ${NAMES[b]} match.` : t === 'both' ? `UP only if ${NAMES[a]} and ${NAMES[b]} are both up.` : `UP if ${NAMES[a]} or ${NAMES[b]} is up.`); v.push(t === 'same' ? v[a] === v[b] : t === 'both' ? v[a] && v[b] : v[a] || v[b]); }
    if (n === 6 && level === 'hard') { const c = 1 + R.int(3); L.push(`UP if exactly ${['', 'one', 'two', 'three'][c]} of the four above ${c === 1 ? 'is' : 'are'} up.`); v.push(v.filter(q => q).length === c); }
    else if (n === 6) { const c = v.filter(q => q).length; const s3 = R() < .5; L.push(`${s3 ? 'The same as' : 'The opposite of'} ${NAMES[3]}.`); v.push(s3 ? v[3] : !v[3]); }
    { const want = R() < .5 ? 'odd' : 'even'; const c = v.filter(q => q).length; L.push(`UP if the number of switches up so far is ${want}.`); v.push((c % 2 === 1) === (want === 'odd')); }
    const up = v.filter(q => q).length; if (up < 2 || up > n - 1) continue; return { names: NAMES.slice(0, n), lines: L, want: v };
  }
}
