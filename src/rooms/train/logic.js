// Puzzle maths for the Midnight Express. No three.js in here, so the tests can check it on its own.
const range = n => [...Array(n).keys()], same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
function search(s, done, moves, key = JSON.stringify, limit = 200000) {
  if (done(s)) return []; const seen = new Map([[key(s), null]]); let Q = [s];
  while (Q.length && seen.size < limit) { const N = []; for (const c of Q) for (const [m, n] of moves(c)) { const k = key(n); if (seen.has(k)) continue; seen.set(k, [key(c), m]); if (done(n)) { const P = []; for (let q = k; seen.get(q); q = seen.get(q)[0]) P.unshift(seen.get(q)[1]); return P; } N.push(n); } Q = N; } return null;
}

// ---- pictures drawn in the frost. Every window has a sign and a number; the lock names the signs in order.
export const SIGNS = ['star', 'moon', 'tree', 'bell', 'fish', 'crown'];
export function makeFrost(R, level) { const [wins, len] = { easy: [4, 3], medium: [5, 4], hard: [6, 5] }[level]; const at = R.shuffle(range(6)).slice(0, wins), sign = R.shuffle(range(6)).slice(0, wins), num = R.shuffle([1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, wins), ask = R.shuffle(range(wins)).slice(0, len); return { wins, at, sign, num, ask: ask.map(i => sign[i]), code: ask.map(i => num[i]) }; }

// ---- the false ticket. Fares go by the stop, the punch changes every night, and the train only runs one way.
export const STOPS = ['Applecross', 'Birchwood', 'Cold Ash', 'Duskfell', 'Elderhope', 'Foxbridge', 'Gullhaven', 'Hartsea']; export const CLASS = ['First', 'Second', 'Third'], RATE = [3, 2, 1]; export const PUNCH = ['heart', 'star', 'bell', 'leaf']; export const SEATS = [[1, 20], [21, 60], [61, 99]];
export const fare = t => Math.abs(t.to - t.from) * RATE[t.cls]; export const faults = (t, punch) => [t.punch !== punch && 'punch', t.price !== fare(t) && 'price', t.to < t.from && 'way', (t.seat < SEATS[t.cls][0] || t.seat > SEATS[t.cls][1]) && 'seat'].filter(Boolean);
export function makeTickets(R, level) {
  const n = { easy: 4, medium: 5, hard: 6 }[level], punch = R.pick(PUNCH), kinds = { easy: ['punch', 'way'], medium: ['price', 'way', 'seat'], hard: ['price', 'seat'] }[level]; const one = () => { const from = R.int(6), to = from + 1 + R.int(7 - from), cls = R.int(3), t = { from, to, cls, punch, seat: SEATS[cls][0] + R.int(SEATS[cls][1] - SEATS[cls][0] + 1) }; t.price = fare(t); return t; };
  const L = []; while (L.length < n) { const t = one(); if (!L.some(q => q.from === t.from && q.to === t.to || q.seat === t.seat)) L.push(t); } const bad = R.int(n), b = L[bad], kind = R.pick(kinds); if (kind === 'punch') b.punch = R.pick(PUNCH.filter(p => p !== punch)); if (kind === 'way') [b.from, b.to] = [b.to, b.from]; if (kind === 'seat') { const c = (b.cls + 1 + R.int(2)) % 3; b.seat = SEATS[c][0] + R.int(SEATS[c][1] - SEATS[c][0] + 1); } if (kind === 'price') { const k = Math.abs(b.to - b.from), o = [k * RATE[(b.cls + 1) % 3], k * RATE[(b.cls + 2) % 3], (k + 1) * RATE[b.cls]].filter(v => v !== b.price); b.price = R.pick(o); }
  return { n, punch, list: L, bad, kind };
}

// ---- sugar lumps. Heights on a square tray; one picture shows them from the front, the other from the side.
export const frontOf = (n, H) => range(n).map(x => Math.max(...range(n).map(y => H[y * n + x]))), sideOf = (n, H) => range(n).map(y => Math.max(...range(n).map(x => H[y * n + x]))); export const lumps = H => H.reduce((a, b) => a + b, 0);
export const sugarOk = (G, H) => same(frontOf(G.n, H), G.front) && same(sideOf(G.n, H), G.side) && (!G.count || lumps(H) === G.count);
export function makeSugar(R, level) {
  const n = level === 'hard' ? 4 : 3, top = level === 'easy' ? 2 : 3; for (let t = 0; t < 9999; t++) {
    const H = range(n * n).map(() => R() < .55 ? 0 : 1 + R.int(top)), front = frontOf(n, H), side = sideOf(n, H); if (front.includes(0) || side.includes(0) || new Set(front).size < 2 || new Set(side).size < 2 || !front.includes(top)) continue; if (n === 4 && (new Set(front).size < 3 || new Set(side).size < 3)) continue;
    const G = { n, top, front, side, count: 0 }, few = fewest(G); if (level === 'easy') return { ...G, sol: few }; if (level === 'hard') return { ...G, count: lumps(few), sol: few }; const more = [...few], room = range(n * n).filter(i => more[i] < Math.min(front[i % n], side[i / n | 0])); if (room.length < 2) continue; more[R.pick(room)]++; return { ...G, count: lumps(more), sol: more };
  } throw new Error('no sugar');
}
/** The fewest lumps that give both pictures: a tall column can stand in for the same height in each. */
export function fewest(G) { const { n, front, side } = G, H = Array(n * n).fill(0), used = new Set(); for (const [x, h] of front.map((h, x) => [x, h]).sort((a, b) => b[1] - a[1])) { const y = range(n).find(y => side[y] === h && !used.has(y)); if (y !== undefined) { used.add(y); H[y * n + x] = h; } else H[side.findIndex(s => s >= h) * n + x] = h; } for (const y of range(n)) if (!used.has(y)) { const x = front.findIndex(f => f >= side[y]); H[y * n + x] = Math.max(H[y * n + x], side[y]); } return H; }

// ---- the telegraph
export const MORSE = { A: '.-', B: '-...', C: '-.-.', D: '-..', E: '.', F: '..-.', G: '--.', H: '....', I: '..', J: '.---', K: '-.-', L: '.-..', M: '--', N: '-.', O: '---', P: '.--.', Q: '--.-', R: '.-.', S: '...', T: '-', U: '..-', V: '...-', W: '.--', X: '-..-', Y: '-.--', Z: '--..' };
const HALT = { easy: ['PINE', 'MOOR', 'GLEN', 'TARN', 'WICK', 'FORD', 'LOCH', 'BRAE'], medium: ['STONE', 'STORM', 'STOAT', 'HAVEN', 'HAZEL', 'HEATH', 'RIDGE', 'RIVER'], hard: ['MOOR', 'MOON', 'MOAT', 'MOSS', 'LOCH', 'LOCK', 'ROCK', 'ROOK'] };
export function makeWire(R, level) { const names = R.shuffle(HALT[level]), k = level === 'hard' ? 2 : 1; return { names, ask: R.shuffle(range(8)).slice(0, k) }; }
/** What the lamp does: a list of [letter, on, beats]. A dot is one beat, a dash three. */
export const beats = w => [...w].flatMap((c, i) => [...[...MORSE[c]].flatMap((s, j) => [...(j ? [[i, 0, 1]] : []), [i, 1, s === '-' ? 3 : 1]]), [i, 0, i === w.length - 1 ? 9 : 4]]);

// ---- shunting. Three sidings, each a list from the buffers to the points. The engine takes the last k wagons off one and pushes them onto another.
export const WAGON = ['red', 'blue', 'yellow', 'green', 'white', 'black'];
export const shunts = (G, s) => range(3).flatMap(a => range(3).filter(b => b !== a).flatMap(b => range(Math.min(s[a].length, G.cap[b] - s[b].length, G.pull)).map(k => { const n = s.map(l => [...l]); n[b].push(...n[a].splice(n[a].length - k - 1)); return [[a, b, k + 1], n]; })));
export const shuntDone = (G, s) => same(s[0], G.goal); export const shuntPath = (G, s) => search(s, q => shuntDone(G, q), q => shunts(G, q), q => q.map(l => l.join('')).join('|'));
export function makeShunt(R, level) {
  const [n, cap, pull, lo, hi] = { easy: [3, [3, 3, 2], 3, 3, 4], medium: [4, [4, 3, 2], 2, 5, 6], hard: [5, [5, 3, 2], 2, 7, 9] }[level]; for (let t = 0; t < 9999; t++) { const w = R.shuffle(range(6)).slice(0, n), G = { n, cap, pull, goal: R.shuffle(w) }, s = [[], [], []]; for (const c of R.shuffle(w)) { const o = range(3).filter(i => s[i].length < cap[i]); s[R.pick(o)].push(c); } const p = shuntPath(G, s); if (p && p.length >= lo && p.length <= hi) return { ...G, start: s, best: p.length }; } throw new Error('no shunting');
}

// ---- a ticket is folded and punched. Which squares have holes when it's opened out? The ticket is four by four.
export const FOLD = ['the left half over to the right', 'the right half over to the left', 'the top half down', 'the bottom half up'];
export function foldAll(folds) { // cells[y][x] = the squares lying there, all in place on the original grid
  let c = range(4).map(y => range(4).map(x => [y * 4 + x])), x0 = 0, x1 = 4, y0 = 0, y1 = 4; const at = () => ({ x0, x1, y0, y1 }), steps = [at()];
  for (const f of folds) { const w = x1 - x0, h = y1 - y0; if (f < 2) { for (let y = y0; y < y1; y++) for (let i = 0; i < w / 2; i++) { const a = f ? x1 - 1 - i : x0 + i, b = f ? x0 + i : x1 - 1 - i; c[y][b] = [...c[y][b], ...c[y][a]]; c[y][a] = []; } if (f) x1 -= w / 2; else x0 += w / 2; } else { for (let x = x0; x < x1; x++) for (let i = 0; i < h / 2; i++) { const a = f === 2 ? y0 + i : y1 - 1 - i, b = f === 2 ? y1 - 1 - i : y0 + i; c[b][x] = [...c[b][x], ...c[a][x]]; c[a][x] = []; } if (f === 2) y0 += h / 2; else y1 -= h / 2; } steps.push(at()); } return { cells: c, steps };
}
export function makePunch(R, level) {
  const [nf, np] = { easy: [1, 2], medium: [2, 2], hard: [3, 1] }[level]; for (let t = 0; t < 9999; t++) { const folds = []; let h = 0, v = 0; while (folds.length < nf) { const f = R.int(4); if (f < 2 ? h < 2 : v < 2) { folds.push(f); f < 2 ? h++ : v++; } } if (nf > 1 && (!h || !v)) continue; const { cells, steps } = foldAll(folds), b = steps.at(-1), P = []; for (let y = b.y0; y < b.y1; y++) for (let x = b.x0; x < b.x1; x++) P.push(y * 4 + x); if (P.length <= np) continue; const punch = R.shuffle(P).slice(0, np), holes = punch.flatMap(p => cells[p / 4 | 0][p % 4]).sort((a, c) => a - c); return { folds, steps, punch, holes }; } throw new Error('no punch');
}

// ---- the stoker's game. Take as many lumps as you like from one heap (or up to `most`); whoever takes the last lump wins.
export const heaps = (G, h) => h.flatMap((n, i) => range(Math.min(n, G.most)).map(k => [i, k + 1]));
export const take = (h, [i, k]) => h.map((n, j) => j === i ? n - k : n); const nim = (G, h) => h.reduce((a, n) => a ^ (n % (G.most + 1)), 0);
/** A move that leaves the other side with no way to win, or null. */
export const nimBest = (G, h) => heaps(G, h).find(m => nim(G, take(h, m)) === 0) ?? null;
/** What the dormouse does. On easy he often just grabs one; otherwise he only slips when he's already losing. */
export function mouse(G, h, turn) { const b = nimBest(G, h); if (b && !(G.sleepy && turn % 2 === 0 && h.reduce((a, c) => a + c) > 3)) return b; const i = h.indexOf(Math.max(...h)); return [i, 1]; }
export function makeCoal(R, level) { const G = { most: level === 'easy' ? 3 : 9, sleepy: level === 'easy' }; for (;;) { const h = level === 'easy' ? [9 + R.int(5)] : level === 'medium' ? [1 + R.int(3), 2 + R.int(3), 3 + R.int(3)] : [2 + R.int(3), 4 + R.int(3), 5 + R.int(4)]; if (nim(G, h) && (level === 'easy' || new Set(h).size === 3)) return { ...G, start: h }; } }

// ---- the signal levers. Lever 0 always moves. Any other moves only when the one before it is pulled and all the ones before that are pushed back.
export const leverFree = (s, i) => i === 0 || s[i - 1] === 1 && s.slice(0, i - 1).every(v => !v); export const pull = (s, i) => s.map((v, k) => k === i ? 1 - v : v);
export const leverPath = s => search(s, q => q.every(Boolean), q => range(q.length).filter(i => leverFree(q, i)).map(i => [i, pull(q, i)]), q => q.join(''));
export function makeLevers(R, level) { const [n, lo, hi] = { easy: [3, 3, 5], medium: [4, 6, 9], hard: [5, 11, 16] }[level], L = range(1 << n).map(v => range(n).map(i => v >> i & 1)).filter(s => { const k = leverPath(s)?.length; return k >= lo && k <= hi; }); return { n, start: R.pick(L) }; }

// ---- the whistle code. Look round the cab, then follow the rule book from the top. 0 is short, 1 is long.
export const FLAGS = ['red', 'green', 'blue', 'white']; const DO = { end1: p => [...p, 1], end0: p => [...p, 0], start1: p => [1, ...p], start0: p => [0, ...p], swap: p => p.map(v => 1 - v), back: p => [...p].reverse() };
const SAYDO = { end1: 'add a long one to the end', end0: 'add a short one to the end', start1: 'put a long one at the start', start0: 'put a short one at the start', swap: 'swap every long for a short, and every short for a long', back: 'play it backwards' };
const IF = { odd: s => s.engine % 2 === 1, even: s => s.engine % 2 === 0, lamps: (s, n) => s.lamps > n, few: (s, n) => s.lamps < n, hot: (s, n) => s.steam > n, snow: (s, n) => s.snow >= n };
const SAYIF = { odd: () => "the engine's number is odd", even: () => "the engine's number is even", lamps: n => `more than ${['no', 'one', 'two', 'three', 'four'][n]} lamps are lit on the signal post`, few: n => `fewer than ${['no', 'one', 'two', 'three', 'four'][n]} lamps are lit on the signal post`, hot: n => `the steam gauge reads more than ${n}`, snow: n => `the snow is up to ${n} or more on the marker post` };
export const ruleOn = (s, [c, n]) => IF[c](s, n), codeSay = ([c, n, d]) => `If ${SAYIF[c](n)}, ${SAYDO[d]}.`; export const codeOf = W => W.rules.reduce((p, r) => ruleOn(W.see, r) ? DO[r[2]](p) : p, W.base[W.see.flag]);
export function makeWhistle(R, level) {
  const k = { easy: 1, medium: 2, hard: 4 }[level]; for (let t = 0; t < 9999; t++) { const see = { flag: R.int(4), engine: 100 + R.int(900), lamps: 1 + R.int(4), steam: 60 + 10 * R.int(12), snow: 1 + R.int(5) }, base = []; while (base.length < 4) { const p = range(level === 'easy' ? 3 : 3 + R.int(2)).map(() => R.int(2)); if (new Set(p).size > 1 && !base.some(q => same(q, p))) base.push(p); }
    const conds = R.shuffle([[R.int(2) ? 'odd' : 'even', 0], R.int(2) ? ['lamps', 1 + R.int(3)] : ['few', 2 + R.int(3)], ['hot', 80 + 10 * R.int(8)], ['snow', 2 + R.int(3)]]).slice(0, k), acts = R.shuffle(Object.keys(DO)).slice(0, k), rules = conds.map((c, i) => [...c, acts[i]]), W = { see, base, rules }, on = rules.filter(r => ruleOn(see, r)).length; if (on < Math.min(k, Math.ceil(k / 2)) || k > 2 && on === k) continue; const code = codeOf(W); if (same(code, base[see.flag]) || new Set(code).size < 2 || code.length > 7) continue; return { ...W, code }; } throw new Error('no whistle');
}
