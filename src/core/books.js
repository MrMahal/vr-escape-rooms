/** The saved games list, the score sheet and asking for a name, on the panel that floats in front of you. The start page has its own copies of the first two (`src/page.js`), made of ordinary buttons. */
import { ROOMS } from '../rooms/index.js'; import { saves, people, scores, clean, clockText, ago, who, hintText, withText, howFar, NAME } from './keep.js';
const roomOf = id => ROOMS.find(r => r.id === id), cap = s => s[0].toUpperCase() + s.slice(1), pairs = L => { const out = []; for (let i = 0; i < L.length; i += 2) out.push(L.slice(i, i + 2)); return out; };
/** Saved games and scores from a room this copy of the game doesn't have are left alone, but not shown. */
export const known = L => L.filter(s => roomOf(s.room));
export const saveLine = s => `${howFar(s)}, ${s.level}, ${ago(s.when)}`;

export const books = {
  // ------------------------------------------------------------ whose is it?
  /** Calls `then` with a name, or with '' if they'd rather not say. Anyone who's played here before is one press away. */
  askName(title, then, back, now = '') {
    const done = n => { const name = clean(n); if (name) people.met(name); then(name); }; if (!this.renderer.xr.isPresenting && this.net.opts.askName) return this.net.opts.askName(title, done, back, now);
    const all = people.all().slice(0, 6), again = () => this.askName(title, then, back, now); if (!all.length) return this.letters(title, done, back, now);
    this.menuAgain = null; this.openMenu([{ title }, ...pairs(all).map(p => ({ buttons: p.map(n => ({ label: n, on: n === now, act: () => done(n) })) })), { buttons: [{ label: 'Somebody else', act: () => this.letters(title, done, again) }, { label: 'No name', act: () => done('') }] }, { buttons: [{ label: 'Back', act: back }] }]);
  },
  /** A keyboard to point at. Capitals look after themselves. */
  letters(title, done, back, name = '') {
    const put = c => { const n = name + c; if (n.length <= NAME) this.letters(title, done, back, n); }, key = l => { const c = /[a-z]$/i.test(name) ? l.toLowerCase() : l; return { label: l, act: () => put(c) }; };
    this.menuAgain = null; this.openMenu([{ title }, { big: name + (name.length < NAME ? '_' : '') }, ...['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM'].map(r => ({ buttons: [...r].map(key) })), { buttons: [{ label: 'Rub out', act: () => this.letters(title, done, back, name.slice(0, -1)) }, { label: 'Space', act: () => { if (/\S$/.test(name)) put(' '); } }, { label: 'Done', on: !!clean(name), act: () => { if (clean(name)) done(name); } }] }, { buttons: [{ label: 'Back', act: back }, { label: 'No name', act: () => done('') }] }]);
  },

  // ------------------------------------------------------------ saved games
  /** Every saved game on this device, newest first, or only the ones in one room. */
  showSaved(page = 0, back = () => this.showRooms(), room) {
    const PER = 5, L = known(saves.all(room)), pages = Math.max(1, Math.ceil(L.length / PER)), n = Math.min(page, pages - 1), again = () => this.showSaved(n, back, room); this.menuAgain = null;
    this.openMenu([{ title: 'Saved games' }, ...(L.length ? [] : ["There's nothing saved yet. While you're playing, open the menu and press Save game. You can save the same room as many times as you like, one for each person."]),
      ...L.slice(n * PER, (n + 1) * PER).map(s => ({ tall: true, buttons: [{ label: room ? cap(who(s)) : `${roomOf(s.room).title}${s.name ? `: ${s.name}` : ''}`, sub: `${s.name || room ? '' : `${who(s)}. `}${saveLine(s)}`, act: () => this.openSaved(s, again) }] })),
      ...(pages > 1 ? [{ buttons: [{ label: n + 1 < pages ? 'Older ones' : 'Back to the newest', act: () => this.showSaved((n + 1) % pages, back, room) }] }] : []), { buttons: [{ label: 'Back', on: !L.length, act: back }] }]);
  },
  openSaved(s, back) {
    const again = () => this.openSaved(saves.get(s.sid) ?? s, back), mine = this.playing && this.sid === s.sid, sure = () => this.openMenu([{ title: 'Delete this game?' }, `${roomOf(s.room).title}, ${who(s)}, ${howFar(s)}. You can't get it back afterwards.`, { buttons: [{ label: 'Yes, delete it', act: () => { saves.drop(s.sid); back(); } }, { label: 'Keep it', on: true, act: again }] }]);
    this.openMenu([{ title: roomOf(s.room).title }, `${s.name ? `${s.name}'s game` : who(s)}. ${cap(howFar(s))} on ${s.level}, with ${clockText(s.elapsed)} on the clock. Saved ${ago(s.when)}.`, { buttons: [{ label: mine ? "You're in this one now" : 'Carry on', on: true, act: () => mine ? this.closeMenu() : this.carryOnWith(s) }] },
      { buttons: [{ label: s.name ? 'Change the name' : 'Put a name on it', act: () => this.askName('Whose game is this?', name => { this.rename(s.sid, name); again(); }, again, s.name) }, ...(mine ? [] : [{ label: 'Delete it', act: sure }])] }, { buttons: [{ label: 'Back', act: back }] }]);
  },
  rename(sid, name) { const { sid: _, ...s } = saves.get(sid) ?? {}; if (!s.room) return; saves.put(sid, { ...s, name, auto: s.auto && !name }); if (this.sid === sid) { this.player = name; this.keep ||= !!name; } },
  /** Whatever you're in the middle of is kept first. */
  carryOnWith(s) { if (this.playing) this.save(); if (this.theme?.id === s.room) return this.carryOn(s.sid); return this.go(roomOf(s.room), s.sid); },

  // ------------------------------------------------------------ the score sheet
  /** With a room, everyone who's escaped it, best first. Without one, everyone who plays here. */
  showScores(room, back = () => this.showRooms(), page = 0) {
    this.menuAgain = null; const PER = 8, L = room ? scores.all(room) : scores.players(), pages = Math.max(1, Math.ceil(L.length / PER)), n = Math.min(page, pages - 1), part = L.slice(n * PER, (n + 1) * PER), at = n * PER, all = known(scores.all()), again = () => this.showScores(room, back, n), loose = all.filter(s => !s.name && (!room || s.room === room)), mine = s => room ? s.id === this.score?.id : !!this.player && s.name.toLowerCase() === this.player.toLowerCase();
    const table = { at: room ? [54, 128, 470, 660, 820] : [54, 128, 520, 700, 850], head: room ? ['', 'Name', 'Level', 'Time', 'Hints'] : ['', 'Name', 'Stars', 'Rooms', 'Hints'], on: part.findIndex(mine), table: part.map((s, i) => room ? [at + i + 1, `${s.name || 'No name'}${withText(s)}`, cap(s.level), clockText(s.time), s.hints ?? ''] : [at + i + 1, s.name, s.stars, s.rooms, s.hints]) };
    this.openMenu([{ title: room ? roomOf(room).title : 'Score sheet' }, ...(part.length ? [table] : [room ? "Nobody's escaped from here yet." : all.length ? "There are escapes on the sheet, but nobody's put a name to them yet." : "Nobody's escaped yet. Finish a room and you'll be the first one on here."]), ...(room || !part.length ? [] : ['A room is worth one star on easy, two on medium, three on hard.']),
      ...(pages > 1 ? [{ buttons: [{ label: n + 1 < pages ? 'Further down' : 'Back to the top', act: () => this.showScores(room, back, (n + 1) % pages) }] }] : []), ...(loose.length ? [{ buttons: [{ label: loose.length > 1 ? 'Put names to the nameless' : 'Put a name to the nameless one', act: () => this.nameThem(room, again) }] }] : []),
      ...(all.length ? [{ buttons: [{ label: room ? 'Everybody' : 'Room by room', act: () => room ? this.showScores(null, back) : this.scoreRooms(back) }, ...(room ? [{ label: 'Other rooms', act: () => this.scoreRooms(back) }] : [])] }] : []), { buttons: [{ label: 'Back', on: !all.length, act: back }] }]);
  },
  /** The rooms somebody's got out of, with the best of each. */
  scoreRooms(back, page = 0) {
    const PER = 12, L = ROOMS.filter(r => scores.all(r.id).length), pages = Math.ceil(L.length / PER), best = r => { const s = scores.all(r.id)[0]; return `${s.name || 'No name'}, ${s.level}, ${clockText(s.time)}`; };
    this.openMenu([{ title: 'Room by room' }, ...pairs(L.slice(page * PER, (page + 1) * PER)).map(p => ({ tall: true, buttons: p.map(r => ({ label: r.title, sub: best(r), act: () => this.showScores(r.id, back) })) })), ...(pages > 1 ? [{ buttons: [{ label: page + 1 < pages ? 'More rooms' : 'Back to the first rooms', act: () => this.scoreRooms(back, (page + 1) % pages) }] }] : []), { buttons: [{ label: 'Everybody', act: () => this.showScores(null, back) }, { label: 'Back', act: back }] }]);
  },
  nameThem(room, back) {
    const L = known(scores.all(room)).filter(s => !s.name).slice(0, 6); if (!L.length) return back();
    this.openMenu([{ title: 'Whose is this?' }, ...L.map(s => ({ tall: true, buttons: [{ label: roomOf(s.room).title, sub: `${clockText(s.time)}, ${s.level}${s.hints === null ? '' : `, ${hintText(s.hints)}`}${s.when ? `, ${ago(s.when)}` : ''}`, act: () => this.askName('Who escaped?', name => { if (name) scores.edit(s.id, { name }); this.nameThem(room, back); }, () => this.nameThem(room, back)) }] })), { buttons: [{ label: 'Done', on: true, act: back }] }]);
  },
};
