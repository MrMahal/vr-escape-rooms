/**
 * Everything the game remembers on this device: saved games (as many as you like in any room, each with somebody's name on it), the score sheet, and the names of the people who play here.
 * It all stays in this browser. Nothing is sent anywhere.
 */
const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; /* a private window, or it's full */ } };
const drop = k => { try { localStorage.removeItem(k); } catch { /* nothing there */ } }, keys = p => { try { return Object.keys(localStorage).filter(k => k.startsWith(p)); } catch { return []; } };
const PRE = 'ver.game.', AUTO = 3, MOST = 400; export const LEVELS = ['easy', 'medium', 'hard'], NAME = 14;
export const clean = s => String(s ?? '').replace(/\s+/g, ' ').trim().slice(0, NAME).trim();

// ------------------------------------------------------------ saved games
/** One that the game made by itself, because nobody had saved it yet, is `auto`. Only the last few of those are kept. */
export const saves = {
  get(sid) { const s = sid && get(PRE + sid, null); return s?.seed !== undefined && Array.isArray(s.solved) && s.room ? { ...s, sid } : null; },
  /** Newest first. */
  all(room) { return keys(PRE).map(k => saves.get(k.slice(PRE.length))).filter(s => s && (!room || s.room === room)).sort((a, b) => (b.when ?? 0) - (a.when ?? 0)); },
  put(sid, s) { const ok = put(PRE + sid, s); if (ok && s.auto) saves.all().filter(q => q.auto).slice(AUTO).forEach(q => saves.drop(q.sid)); return ok; },
  drop(sid) { if (sid) drop(PRE + sid); if (live.get() === sid) live.end(); },
  fresh: () => `${Date.now().toString(36)}${Math.random().toString(36).slice(2, 5)}`,
};
/** The game that's being played this minute. If it's still set when the page opens again, something cut it short. */
export const live = { get: () => get('ver.live', null), is(sid) { if (live.get() !== sid) put('ver.live', sid); }, end() { drop('ver.live'); } };

// ------------------------------------------------------------ the people who play here
export const people = {
  all() { const L = get('ver.people', []); return Array.isArray(L) ? L.filter(n => typeof n === 'string' && n) : []; },
  /** The last one to play goes to the front. */
  met(name) { const n = clean(name); if (!n) return; put('ver.people', [n, ...people.all().filter(q => q.toLowerCase() !== n.toLowerCase())].slice(0, 12)); },
};

// ------------------------------------------------------------ the score sheet
/** Harder first, then quicker. */
const better = (a, b) => LEVELS.indexOf(b.level) - LEVELS.indexOf(a.level) || a.time - b.time || (a.when ?? 0) - (b.when ?? 0);
export const scores = {
  all(room) { const L = get('ver.scores', []); return (Array.isArray(L) ? L : []).filter(s => s?.room && s.time > 0 && (!room || s.room === room)).sort(better); },
  add(s) { const e = { id: saves.fresh(), ...s }; let L = get('ver.scores', []); if (!Array.isArray(L)) L = []; L.push(e); while (L.length > MOST) L.shift(); put('ver.scores', L); return e; },
  edit(id, f) { const L = get('ver.scores', []), e = L.find(s => s.id === id); if (e) { Object.assign(e, f); put('ver.scores', L); } return e; },
  drop(id) { put('ver.scores', get('ver.scores', []).filter(s => s.id !== id)); },
  /** Where a finish comes among everyone who's escaped that room: [place, how many]. */
  place(e) { const L = scores.all(e.room); return [L.findIndex(s => s.id === e.id) + 1, L.length]; },
  /** The quickest escape from a room, at one level or at any. */
  best(room, level) { const L = scores.all(room).filter(s => !level || s.level === level); return L.length ? Math.min(...L.map(s => s.time)) : null; },
  /** Everybody, best first. Each room you've escaped is worth one star on easy, two on medium and three on hard, and only your hardest counts. Level on stars, fewer hints wins. */
  players() {
    const P = new Map(); for (const s of scores.all()) { if (!s.name) continue; const k = s.name.toLowerCase(), p = P.get(k) ?? { name: s.name, rooms: new Map(), hints: 0, games: 0 }; p.games++; p.hints += s.hints ?? 0; p.rooms.set(s.room, Math.max(p.rooms.get(s.room) ?? 0, LEVELS.indexOf(s.level) + 1)); P.set(k, p); }
    return [...P.values()].map(p => ({ name: p.name, rooms: p.rooms.size, games: p.games, hints: p.hints, stars: [...p.rooms.values()].reduce((a, v) => a + v, 0) })).sort((a, b) => b.stars - a.stars || a.hints - b.hints || a.name.localeCompare(b.name));
  },
};

// ------------------------------------------------------------ how to say it
export const clockText = s => `${s >= 3600 ? Math.floor(s / 3600) + ':' : ''}${s >= 3600 ? String(Math.floor(s / 60) % 60).padStart(2, '0') : Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
export const nth = n => n + (n % 100 > 10 && n % 100 < 14 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] ?? 'th');
export const ago = t => { if (!t) return ''; const d = new Date(t), now = new Date(), days = Math.round((new Date(now).setHours(0, 0, 0, 0) - new Date(t).setHours(0, 0, 0, 0)) / 864e5), at = `${d.getHours()}:${String(d.getMinutes()).padStart(2, '0')}`; return days < 1 ? `today at ${at}` : days === 1 ? `yesterday at ${at}` : days < 7 ? `${days} days ago` : `${d.getDate()} ${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.getMonth()]}`; };
export const who = s => s.name || (s.auto ? 'Kept automatically' : 'No name'), hintText = n => n === null || n === undefined ? '' : n ? `${n} hint${n === 1 ? '' : 's'}` : 'no hints', withText = s => s.with?.length ? ` with ${s.with.join(' and ')}` : '';
export const howFar = s => `${s.solved.length} of ${s.total} solved`;

/** Older copies of the game kept one save for each room, and only the best time at each level. Bring those along. */
export function bringForward(rooms) {
  for (const r of rooms) {
    drop('ver.save.' + r.id); const s = get('ver.saved.' + r.id, null); if (s?.seed !== undefined && Array.isArray(s.solved)) { if (saves.put('old-' + r.id, { ...s, room: r.id, name: '' })) drop('ver.saved.' + r.id); } else drop('ver.saved.' + r.id);
    const b = get('ver.best.' + r.id, null); if (b) { for (const l of LEVELS) if (b[l] >= 60 && /* nobody gets out in no time: an early version could write down 0 */ !scores.all(r.id).some(s => s.level === l && s.time === b[l])) scores.add({ room: r.id, level: l, time: b[l], name: '', hints: null, when: 0 }); drop('ver.best.' + r.id); }
  }
  drop('ver.room');
}
