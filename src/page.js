/** The start page's own screens: saved games, the score sheet, and the box that asks for a name. Names can come from other people's devices, so they're only ever put on the page as plain text. */
import { ROOMS } from './rooms/index.js'; import { saves, people, scores, clean, clockText, who, hintText, howFar, NAME } from './core/keep.js'; import { known, saveLine } from './core/books.js';
const $ = id => document.getElementById(id), roomOf = id => ROOMS.find(r => r.id === id), cap = s => s[0].toUpperCase() + s.slice(1);
const el = (tag, o = {}, ...kids) => { const e = document.createElement(tag); Object.assign(e, o); e.append(...kids.filter(k => k !== null && k !== undefined && k !== false).map(k => k instanceof Node ? k : String(k))); return e; }, btn = (t, onclick, o = {}) => el('button', { type: 'button', textContent: t, onclick, ...o });
/** A saved game in a few words. */
export const tale = s => `${roomOf(s.room)?.title ?? 'A room'}${s.name ? ` (${s.name})` : ''}, ${howFar(s)} on ${s.level}`;

export function pages({ game, open, changed }) {
  let ask = null, from = null; const shut = () => { $('pane').hidden = true; changed(); from?.focus?.(); }, show = (title, ...kids) => { const was = $('pane').hidden; $('paneh').textContent = title; $('paneb').replaceChildren(...kids.filter(Boolean)); if (was) { from = document.activeElement; $('pane').hidden = false; $('pane').scrollTop = 0; $('panex').focus({ preventScroll: true }); } };
  /** Calls `then` with a name, or '' for none. */
  const askName = (title, then, back, now = '') => {
    ask = { then, back }; $('askh').textContent = title; $('askn').value = now || ''; $('askp').replaceChildren(...people.all().slice(0, 6).map(n => btn(n, () => end(n)))); $('ask').hidden = false; if (!people.all().length || now) { $('askn').focus(); $('askn').select(); } else $('askp').firstElementChild.focus();
  }, end = name => { const a = ask; ask = null; $('ask').hidden = true; if (!a) return; if (name === null) return a.back?.(); const n = clean(name); if (n) people.met(n); a.then(n); };
  $('askn').maxLength = NAME; $('askf').onsubmit = e => { e.preventDefault(); if (clean($('askn').value)) end($('askn').value); else $('askn').focus(); }; $('askno').onclick = () => end(''); $('askx').onclick = () => end(null);

  const showSaves = () => {
    const L = known(saves.all()); const row = s => {
      const acts = el('div', { className: 'acts' }), usual = () => acts.replaceChildren(btn('Carry on', () => { $('pane').hidden = true; open(s); }, { className: 'go' }), btn(s.name ? 'Change name' : 'Add a name', () => askName('Whose game is this?', n => { game.rename(s.sid, n); showSaves(); }, () => {}, s.name)), btn('Delete', () => { acts.replaceChildren(el('span', { textContent: 'Delete it for good?' }), btn('Yes, delete', () => { saves.drop(s.sid); if (game.sid === s.sid) { game.sid = null; game.keep = false; } showSaves(); }), btn('Keep it', usual)); })); usual();
      return el('div', { className: 'game' }, el('div', {}, el('b', { textContent: roomOf(s.room).title }), el('i', { textContent: who(s) }), `${saveLine(s)}. ${clockText(s.elapsed)} on the clock.`), acts);
    };
    show('Saved games', ...(L.length ? L.map(row) : [el('p', { textContent: "There's nothing saved yet. While you're playing, open the menu and press Save game. You can save the same room as many times as you like, one for each person." })]), L.length ? el('p', { textContent: 'These are kept on this device, in this browser.' }) : null);
  };
  let tab = 'rooms'; const showScores = () => {
    const all = known(scores.all()), tabs = el('div', { className: 'acts tabs' }, ...[['rooms', 'Room by room'], ['people', 'Everybody']].map(([k, t]) => btn(t, () => { tab = k; showScores(); }, { ariaPressed: String(tab === k) })));
    const tr = (cells, tag = 'td', o = {}) => el('tr', o, ...cells.map(c => el(tag, {}, c))), table = (head, rows) => el('table', {}, el('thead', {}, tr(head, 'th')), el('tbody', {}, ...rows));
    if (!all.length) return show('Score sheet', el('p', { textContent: "Nobody's escaped yet. Finish a room and you'll be the first one on here." }));
    if (tab === 'people') { const P = scores.players(); return show('Score sheet', tabs, P.length ? table(['', 'Name', 'Stars', 'Rooms', 'Hints'], P.map((p, i) => tr([i + 1, p.name, p.stars, p.rooms, p.hints]))) : el('p', { textContent: "Nobody's put a name to an escape yet. Go to Room by room and press one that says Add a name." }), el('p', { textContent: 'A room is worth one star on easy, two on medium, three on hard. Your hardest counts.' })); }
    const line = (s, i) => { const name = btn(s.name || 'Add a name', () => askName('Who escaped?', n => { scores.edit(s.id, { name: n }); showScores(); }, () => {}, s.name), { className: s.name ? '' : 'blank' }); const x = btn('\u00d7', () => { if (x.textContent !== 'Sure?') { x.textContent = 'Sure?'; setTimeout(() => { x.textContent = '\u00d7'; }, 4000); } else { scores.drop(s.id); showScores(); } }, { title: 'Take this one off the sheet', ariaLabel: 'Take this one off the sheet', className: 'off' }); return tr([i + 1, el('span', {}, name, s.with?.length ? el('small', { textContent: ` with ${s.with.join(' and ')}` }) : null), cap(s.level), clockText(s.time), hintText(s.hints) ? s.hints : '', x], 'td', { className: s.id === game.score?.id ? 'me' : '' }); };
    show('Score sheet', tabs, ...ROOMS.flatMap(r => { const L = scores.all(r.id); return L.length ? [el('h3', { textContent: r.title }), table(['', 'Name', 'Level', 'Time', 'Hints', ''], L.map(line))] : []; }), el('p', { textContent: 'Harder comes first, then quicker. This is kept on this device, in this browser.' }));
  };
  $('saved').onclick = showSaves; $('sheet').onclick = showScores; $('panex').onclick = shut; addEventListener('keydown', e => { if (e.key !== 'Escape') return; if (ask) { e.preventDefault(); end(null); } else if (!$('pane').hidden) shut(); });
  return { askName, showSaves, showScores };
}
