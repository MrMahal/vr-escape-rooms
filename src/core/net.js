import * as THREE from 'three';
import { Avatar } from './avatar.js'; import { log } from './report.js'; import * as audio from './audio.js';
/**
 * Playing together. Everyone builds the same room from the same seed, then the things people do (press, pick up, turn, slide, put down) are passed on and done again on every other screen.
 * A solved puzzle is the point where everyone is brought back into line: whoever solves it tells the rest.
 * Two people can press at the same moment, and then it matters which came first. The host settles that: a guest's press is done when word of it comes back, about a tenth of a second later, so every screen does every press in the same order.
 * Picking up and putting down can't wait, so those happen at once. If two people ever clash there, the host's room is right, and `tidy` quietly puts the others straight.
 * The person who invited is the hub: the others connect to them and they pass messages along. Players talk directly to each other; the public PeerJS service only introduces them.
 */
/** The minute this copy was built. Everyone in a game must have the same one: rooms are built in the same order only by the same code. */
export const VERSION = typeof __BUILD__ === 'undefined' ? 1 : __BUILD__, MAX = 4, QUIET = 22000; const PREFIX = 'vrer-', DELAY = 70, RATE = 1 / 15; const r3 = v => Math.round(v * 1000) / 1000, now = () => performance.now(); const arr = (p, q) => [p.x, p.y, p.z, q.x, q.y, q.z, q.w].map(r3);
const store = (k, v) => { try { v === undefined ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch { /* private mode */ } }, stored = k => { try { return localStorage.getItem(k); } catch { return null; } };
/** Stands in for a friend's hand, so the puzzles can treat it like any other. */
class Remote { constructor(i, mouse) { this.i = i; this.remote = true; this.isMouse = mouse; this.active = true; this.held = null; this.grabbed = null; this.ray = new THREE.Ray(); this.pos = new THREE.Vector3(); this.quat = new THREE.Quaternion(); this.stick = { x: 0, y: 0 }; } pulse() { /* not our controller */ } }

export class Net {
  constructor(game) { this.game = game; this.role = null; this.players = new Map(); this.conns = new Map(); this.log = []; this.q = []; this.applying = false; this.epoch = 0; this.n = 0; this.forced = 0; this.t = 0; this.stat = ''; this.listeners = []; this.opts = {}; this.calls = new Map(); this.voices = new Map(); this.boxes = new Map(); this.box = { sent: [], got: 0 }; this.when = null; this.lane = { q: [], off: Infinity }; this.asked = new Map(); this.asks = 0; this.ghost = new Remote(0, true); setInterval(() => this.heartbeat(), 2000); }
  /** The time by which tweens are timed: now, or, while something a friend did is being done here, the moment it was due. */
  clock() { return this.when ?? now(); } at(t, f) { const w = this.when; this.when = t; try { return f(); } finally { this.when = w; } }
  get on() { return this.players.size > 0; } get guest() { return this.role === 'guest'; }
  changed(why) { if (why !== undefined) this.stat = why; this.listeners.forEach(f => f()); }
  myName() { return (stored('ver.name') ?? '').trim().slice(0, 14) || { vr: 'Headset', phone: 'Phone', pc: 'Computer' }[this.kind()]; } setName(s) { store('ver.name', s.trim().slice(0, 14)); }
  kind() { return this.opts.vr?.() ? 'vr' : matchMedia('(pointer: coarse)').matches ? 'phone' : 'pc'; }
  // ------------------------------------------------------------ connecting
  async peer(id) {
    const { Peer } = await import('peerjs'); const o = { debug: 0 }; if (this.opts.broker) { const [host, port] = this.opts.broker.split(':'); Object.assign(o, { host, port: +port, path: '/', secure: false }); }
    return new Promise((ok, no) => { const p = id ? new Peer(id, o) : new Peer(o); const t = setTimeout(() => { p.destroy(); no(Object.assign(new Error('no service'), { type: 'network' })); }, 15000); p.once('open', () => { clearTimeout(t); ok(p); }); let was = false; p.once('open', () => { was = true; }); p.on('error', e => { log('net ' + e.type); clearTimeout(t); if (!was) p.destroy(); /* once it has worked, never: that would cut off everybody already playing */ no(e); p.onFail?.(e); }); p.on('disconnected', () => { setTimeout(() => { try { if (this.pr === p && !p.destroyed && p.disconnected) p.reconnect(); } catch { /* tries again on the next one */ } }, 2500); }); });
  }
  /** Open a shared game and get a five-figure code for it. */
  async host() {
    if (this.role === 'host') return this.code; if (this.busy) return this.busy; this.busy = (async () => {
      this.changed('Getting a code...'); const last = (stored('ver.code') ?? '').split(' '); let code = Date.now() - last[1] < 3 * 3600e3 ? last[0] : null, tries = 0;
      for (;;) { code ??= String(10000 + Math.floor(Math.random() * 90000)); try { this.pr = await this.peer(PREFIX + code); break; } catch (e) { if (e.type !== 'unavailable-id' || ++tries > 6) { this.changed("Couldn't reach the service that connects players. Check your internet and try again."); throw e; } if (tries > 1 || code !== last[0]) code = null; else await new Promise(r => setTimeout(r, 2500)); } }
      this.code = code; this.role = 'host'; this.n = 0; this.boxes.clear(); store('ver.code', `${code} ${Date.now()}`); this.pr.on('connection', c => this.greet(c)); this.pr.on('call', c => this.answer(c)); log('hosting'); this.changed('Waiting for someone to join.'); return code;
    })(); try { return await this.busy; } finally { this.busy = null; }
  }
  greet(c) {
    const bye = () => { const n = c.n; if (n !== undefined && this.conns.get(n) === c) { this.conns.delete(n); this.gone(n); this.send({ t: 'bye', n }); } }; c.on('close', bye); c.on('error', bye); c.bye = bye; const no = (why, x = {}) => { this.raw(c, { t: 'no', why, ...x }); setTimeout(() => c.close(), 1500); };
    c.on('data', m => {
      c.seen = now(); if (m.t === 'hello') {
        if (m.v !== VERSION) { if (m.v > VERSION) { const s = 'Your friend has a newer copy of this page. Refresh yours, then invite them again.'; this.changed(s); if (this.game.playing) this.game.toast(s + ' Save first if you want to keep your place.', 10); } return no(m.v > VERSION ? "Your friend's page is an old copy. Ask them to refresh it and invite you again." : 'This page is an old copy. Refresh it and join again.', { old: m.v < VERSION }); } let n = 1; for (const [k, o] of this.conns) if (o.key === m.key) { o.bye(); o.close(); n = k; } while (this.conns.has(n)) n++; if (n >= MAX) return no(`That game is full. Up to ${MAX} can play.`);
        c.n = n; c.key = m.key; this.conns.set(n, c); const names = [this.myName(), ...[...this.players.values()].map(p => p.info.name)], first = String(m.name).slice(0, 14) || 'Friend'; let name = first; for (let i = 2; names.includes(name); i++) name = `${first} ${i}`; const me = { n, name, kind: m.kind, id: c.peer }; c.send({ t: 'you', n, players: [{ n: 0, name: this.myName(), kind: this.kind(), id: this.pr.id }, ...[...this.players.values()].map(p => p.info)] }); this.send({ t: 'join', p: me }, n); this.join(me); const box = this.boxes.get(m.key), T = this.game.theme; if (T && box && m.k === this.epoch && m.room === `${T.id}${T.seed}${T.built}`) { c.box = box; c.send({ ...this.room(), got: box.got }); box.sent.slice(m.got).forEach(e => this.raw(c, e)); } else { this.boxes.set(m.key, c.box = { sent: [], got: 0 }); if (T) c.send(this.room(true)); } return;
      }
      if (c.n === undefined) return; m.f = c.n; if (m.t === 'ev') c.box.got++; if (m.t === 'pose' || m.t === 'mic') this.send(m, c.n); this.take(m);
    });
  }
  async join_(code) {
    if (this.role) this.leave(); this.changed('Looking for that game...'); this.role = 'guest'; this.code = String(code).trim(); this.key = stored('ver.key') ?? Math.random().toString(36).slice(2); store('ver.key', this.key);
    // Friends often tap the link before the other person is ready, or while that person's phone is still in their messages. So it waits and keeps trying.
    const mine = this.waiting = {}, t0 = now(); let deaf = 0; for (;;) try { await this.dial(); if (this.waiting !== mine) { this.hub?.close(); this.hub = null; return false; } this.waiting = null; return true; } catch (e) {
      if (this.waiting !== mine) return false; const lost = e.type === 'peer-unavailable', slow = e.message === 'no answer'; if (slow) deaf++;
      if (!lost && !slow && !/network|socket|server|disconnected/.test(e.type ?? '') || now() - t0 > 10 * 60e3) { this.leave(); this.changed(e.type === 'no' ? e.message : lost || slow ? `Couldn't find game ${this.code}. Ask your friend for a new code.` : "Couldn't connect. Check your internet and try again."); throw e; }
      this.changed(lost ? `Can't find game ${this.code} yet. Check the number, and that your friend still has the page open. I'll keep trying.` : slow ? `Found game ${this.code}, but it isn't answering yet. Ask your friend to have it open on their screen.${deaf > 2 ? " If it is, try both being on the same Wi-Fi." : ''} I'll keep trying.` : "Can't reach the service that connects players. I'll keep trying."); await new Promise(r => setTimeout(r, 3000)); if (this.waiting !== mine) return false;
    }
  }
  async dial() {
    if (!this.pr || this.pr.destroyed) { this.pr = await this.peer(); this.pr.on('call', c => this.answer(c)); } if (this.pr.disconnected) this.pr.reconnect();
    await new Promise((ok, no) => {
      const c = this.pr.connect(PREFIX + this.code, { reliable: true }); const t = setTimeout(() => { c.close(); no(new Error('no answer')); }, 20000); this.pr.onFail = e => { clearTimeout(t); no(e); };
      c.on('open', () => { c.send({ t: 'hello', v: VERSION, key: this.key, name: this.myName(), kind: this.kind(), k: this.epoch, room: this.game.theme?.shareKey, got: this.box.got }); }); const lost = () => { if (this.hub === c) this.lost(); }; c.on('close', lost); c.on('error', lost);
      c.on('data', m => { c.seen = now(); if (m.t === 'no') { clearTimeout(t); if (m.old && this.opts.refresh?.()) return; /* the page is reloading itself */ const e = new Error(m.why); e.type = 'no'; return no(e); } if (m.t === 'you') { clearTimeout(t); this.hub = c; this.n = m.n; [...this.players.keys()].forEach(n => this.gone(n, true)); m.players.forEach(p => { if (p.n !== this.n) this.join(p, true); }); this.pr.onFail = null; log('joined as ' + m.n); this.changed(''); ok(); return; } if (m.t === 'ev') this.box.got++; this.take(m); });
    });
  }
  /** The other end has gone quiet. Keep playing, and keep trying to get back. */
  lost() { this.hub = null; this.hurry(); [...this.players.keys()].forEach(n => this.gone(n, true)); if (this.role !== 'guest' || this.trying) return; this.trying = true; log('lost host'); this.changed(this.hubLeft ? 'Your friend has closed their game. If they come back, you\'ll be joined up again.' : 'Lost the connection. Trying to get it back...'); if (this.game.playing) this.game.toast(this.hubLeft ? "Your friend has gone. Carry on, and if they come back you'll be joined up again." : 'Lost touch with your friend. Carry on, it will reconnect by itself.', 6); this.hubLeft = false; const t0 = now(); const go = async () => { if (this.role !== 'guest') { this.trying = false; return; } try { await this.dial(); this.trying = false; if (this.game.playing) this.game.toast("You're back together.", 4); } catch { if (now() - t0 < 15 * 60e3) setTimeout(go, 4000); else { this.trying = false; this.leave(); this.changed('The connection was lost.'); } } }; setTimeout(go, 1500); }
  leave() { this.hurry(); this.lane = { q: [], off: Infinity }; this.waiting = null; this.started = false; this.stopMic(); this.send({ t: 'bye' }); const pr = this.pr; this.role = null; this.hub = null; this.pr = null; this.conns.clear(); [...this.players.keys()].forEach(n => this.gone(n, true)); setTimeout(() => pr?.destroy(), 200); this.changed(''); }
  link() { return `${location.origin}${location.pathname}?join=${this.code}`; } address() { return (location.host + location.pathname).replace(/\/(index\.html)?$/, ''); }
  raw(c, m) { try { if (c.open) c.send(m); } catch (e) { log('send ' + e.message); } }
  /** Actions are also kept, so that after a dropped link each side can send what the other missed. */
  send(m, except) { if (m.t === 'ev') { if (this.role === 'host') { const x = this.conns.get(except)?.box, e = { ...m, f: m.f ?? 0 }; for (const b of this.boxes.values()) if (b !== x) b.sent.push(e); } else this.box.sent.push(m); } if (this.role === 'host') for (const [n, c] of this.conns) { if (n !== except) this.raw(c, m); } else if (this.hub) this.raw(this.hub, m); }
  join(info, quiet) { if (this.players.has(info.n)) this.gone(info.n, true); const mouse = info.kind !== 'vr'; this.players.set(info.n, { info, ptrs: [new Remote(0, mouse), new Remote(1, mouse), new Remote(2, true)], av: new Avatar(this.game, info.n, info.name, info.kind), items: new Map(), q: [], off: Infinity, seen: now() }); if (!quiet) { log('player joined'); audio.play('success', null, .4); if (this.game.playing) this.game.toast(`${info.name} has joined you.`, 4); } this.changed(this.role === 'host' ? '' : undefined); if (this.mic) setTimeout(() => this.ring(info.id), 600); }
  gone(n, quiet) { const p = this.players.get(n); if (!p) return; for (const r of p.ptrs) this.letGo(r); p.av.dispose(); this.players.delete(n); this.voices.get(p.info.id)?.remove(); this.voices.delete(p.info.id); if (!quiet && this.game.playing) this.game.toast(`${p.info.name} has left.`, 4); this.changed(); }
  letGo(r) { if (r.held) { const t = r.held; r.held = null; if (t.by === r) { t.by = null; t.goHome(); } } if (r.grabbed) { const t = r.grabbed; t.moved = 9; t.end(r, false); } }
  // ------------------------------------------------------------ the room itself
  /** Everything needed to build the same room, plus what has been done to it so far. */
  room(full) { const g = this.game, T = g.theme; return { t: 'room', k: this.epoch, theme: T.id, seed: T.seed, level: T.built, solved: [...T.solved], started: !!g.started && !g.lobby || !!this.started, elapsed: g.elapsed, timer: g.settings.timer, hints: g.hintsUsed, hintLevel: { ...g.hintLevel }, log: full ? this.history() : [] }; }
  /** Called by the game whenever a room has been built. */
  loaded(log) { if (this.role !== 'guest') this.started = false; this.log = log ? [...log] : []; this.zero = null; this.asked.clear(); this.odd = null; this.fixed = new Set(); this.lane.q = this.lane.q.filter(e => e.k > this.epoch); this.box = { sent: [], got: 0 }; for (const b of this.boxes.values()) { b.sent = []; b.got = 0; } for (const p of this.players.values()) { p.ptrs.forEach(r => { r.held = r.grabbed = null; }); p.items.clear(); } if (this.role === 'host') { this.epoch++; this.send(this.room(!!log)); } }
  begun() { if (!this.applying) this.send({ t: 'start', f: this.n }); }
  setting(k, v) { if (this.role === 'host' && k === 'timer') this.send({ t: 'timer', v }); }
  /** Partly finished puzzles for someone who joins late: what has been done to things that are still in play. */
  history(all) {
    const I = this.game.interact, T = this.game.theme, out = []; for (const e of this.log) { if (e[0] === 's') { out.push(e); continue; } if (e[0] === 'c') { if (T.solved.has(T.shared[e[3]]?.id)) continue; } else { const t = I.byId.get(e[1]); if (!t || t.done && !t.enabled) continue; /* others can be off for a moment, or because they're already in the right place */ } const l = out.at(-1); if (l && e[0] === 'r' && l[0] === 'r' && l[1] === e[1]) out.pop(); out.push(e); }
    const last = new Map(); out.forEach((e, i) => { if (e[0] === 'g' || e[0] === 'b') last.set(e[1], i); else if ('udte'.includes(e[0])) last.delete(e[1]); }); const held = new Set(last.values()); return all ? out : out.filter((e, i) => !held.has(i)); // whatever is in somebody's hand this second is left out
  }
  /** Puts a fresh copy of the room the way it was left. Puzzles are finished at the point in the story where they were finished, because a press that did nothing before one was solved would count if it came after. */
  restore(solved, L) { const T = this.game.theme, told = new Set(L.filter(e => e[0] === 's').map(e => e[3])), rest = f => { const w = this.applying; this.applying = true; for (const id of solved) if (f(id)) T.solve(id, true); this.applying = w; }; rest(id => !told.has(id)); if (L.length) this.replay(L); rest(() => true); }
  replay(L) {
    const g = this.game, T = g.theme, hand = [new Remote(0, true), new Remote(1, true), new Remote(2, true)], vol = audio.volumes.sfx; audio.volumes.sfx = 0; g.quiet = this.applying = this.replaying = true; /* as long went by as went by then, or until everything has stopped moving: what was refused because something else was still going on has to be refused again */ const settle = (s = 3, all) => { for (let i = Math.min(240, Math.round(s * 20)); i > 0; i--) { let busy = T.anims.some(q => all || q.d < 3); for (const t of g.interact.things) { t.tick?.(.05); if (t.fly) busy = true; } T.tick(.05); if (!busy) break; } }; let was = null;
    for (const e of L) try { if (was) was[5] != null && e[5] != null ? settle(e[5] - was[5], true) : 'gb'.includes(was[0]) || settle(); was = e; if (e[0] === 's') T.solve(e[3], true); else this.act_(e, hand[e[2] ?? 0]); } catch (x) { /* one that goes wrong mustn't cost you the rest */ log('replay ' + e[0] + ' ' + x.message); } hand.forEach(h => this.letGo(h)); settle(); audio.volumes.sfx = vol; g.quiet = this.applying = this.replaying = false;
  }
  // ------------------------------------------------------------ what people do
  /** Note something the player here has just done, and tell the others. */
  act(kind, t, p, ...x) { if (this.applying || p?.remote) return; if (this.role && this.game.theme && kind !== 'm') this.catchUp(now()); const e = [kind, t?.nid ?? 0, p?.i ?? 0, ...x]; this.note(e); if (this.role) { if (kind !== 'm') this.flush(); this.send({ t: 'ev', k: this.epoch, at: Math.round(now()), a: this.game.theme?.anims.length ?? 0, e }); } }
  /** What's been done so far, for late joiners and saved games. When it gets long, finished puzzles are dropped from it. */
  note(e) { if (this.replaying) return; const t = this.clock(); this.zero ??= t - ((this.log.at(-1)?.[5] ?? 0) + 10) * 1000; this.log.push([e[0], e[1], e[2], e[3] ?? null, e[4] ?? null, Math.round((t - this.zero) / 10) / 100]); if (this.log.length % 1000 === 0) this.log = this.history(true); }
  /** Sliding is continuous, so it goes out a few times a second, with the last spot always sent before letting go. */
  slide(t, p, q) { if (!this.applying && !p.remote) (this.pend ??= new Map()).set(t, [p, r3(q.x), r3(q.y)]); }
  flush() { if (!this.pend?.size) return; const L = [...this.pend]; this.pend.clear(); for (const [t, [p, x, y]] of L) this.act('m', t, p, x, y); }
  solved(id) { this.note(['s', 0, 0, id]); if (!this.applying) { const e = ['s', 0, 0, id]; if (this.role) this.send({ t: 'ev', k: this.epoch, at: Math.round(now()), e }); } }
  /** Somebody here has pressed something. */
  press(t, p) {
    if (t.mine) return t.onPress?.(p); if (this.role !== 'guest' || !this.hub || this.applying || p?.remote || now() < (this.slow ?? 0)) { if (this.role && !this.applying && !p?.remote && this.game.theme) { this.catchUp(now()); if (!t.enabled) return; } this.act('p', t, p); return t.onPress?.(p); }
    this.catchUp(now()); this.flush(); const id = ++this.asks, e = ['p', t.nid, p?.i ?? 0]; this.asked.set(id, { t, p, e, at: now() }); this.send({ t: 'ev', k: this.epoch, at: Math.round(now()), a: this.game.theme?.anims.length ?? 0, e, id });
  }
  /** Word has come back (or hasn't, and we've waited long enough): do the press here. */
  pressed(id) { const q = this.asked.get(id); if (!q) return; this.asked.delete(id); if (!q.t.enabled) return; /* it came to nothing, so it isn't written down either */ this.note(q.e); try { q.t.onPress?.(q.p); } catch (x) { log('press ' + x.message); console.error(x); } }
  /** The host isn't answering, so stop waiting for it. */
  hurry() { for (const id of [...this.asked.keys()]) this.pressed(id); }
  act_(e, r) {
    const [kind, nid, , x, y] = e, g = this.game, I = g.interact, T = g.theme; if (kind === 's') return T.solve(x); if (kind === 'c') return T.shared[x]?.fn(...y);
    const t = I.byId.get(nid); if (!t) return log('no thing ' + nid); if (!t.by && t.enabled && 'tudrme'.includes(kind)) { this.letGo(r); if (t.kind === 'item') t.grab(r); else if (t.begin) { t.by = r; r.grabbed = t; } /* its start was lost on the way */ } const mine = t.by === r;
    if (kind === 'p') { if (t.enabled) t.onPress?.(r); } else if (kind === 'g' || kind === 'b') { if (!t.enabled || !this.yields(t, r)) return; this.letGo(r); if (kind === 'g') t.grab(r); else { t.by = r; r.grabbed = t; t.moved = false; t.onStart?.(r); } }
    else if (!mine) return; else if (kind === 't') { const s = I.sockets[x]; s?.touch?.(t); if (!y && t.by === r) t.settle(r, null); } else if (kind === 'u') t.settle(r, I.sockets[x]); else if (kind === 'd') t.settle(r, null);
    else if (kind === 'r') { if (t.enabled) t.to(x, r); } else if (kind === 'm') { t.moved = true; if (t.enabled) t.onMove?.(new THREE.Vector3(x, y, 0), r); } else if (kind === 'e') t.end(r, !!x);
  }
  /** Two people reached for the same thing at once: the lower number keeps it, and every screen agrees on that. */
  yields(t, r) { const b = t.by; if (!b || b === r) return true; const other = b.remote ? this.owner(b) : this.n; if (this.owner(r) > other) return false; if (b.held === t) { b.held = null; b.dot && (b.dot.visible = false); } if (b.grabbed === t) b.grabbed = null; t.by = null; return true; }
  owner(r) { for (const [n, p] of this.players) if (p.ptrs.includes(r)) return n; return 9; }
  // ------------------------------------------------------------ messages in
  take(m) {
    const p = this.players.get(m.f ?? 0), g = this.game; if (p) p.seen = now();
    switch (m.t) {
      case 'ev': { const L = this.role === 'guest' ? this.lane : p; if (!L) break; L.off = Math.min(L.off + 1, now() - m.at); if (this.role === 'host' && now() - (this.drawn ?? 0) > 600) { m.told = true; this.pass(m, now()); } /* this screen is asleep, but the others needn't wait for it */ L.q.push(m); break; }
      case 'state': this.tidy(m); break;
      case 'pose': if (p) this.posed(p, m); break;
      case 'join': this.join(m.p); break;
      case 'bye': if (this.role === 'guest' && m.n === undefined) { this.hubLeft = true; this.lost(); break; } this.gone(m.n ?? m.f); if (this.role === 'host') { this.conns.delete(m.f); this.send({ t: 'bye', n: m.f }); } break;
      case 'room': this.enterRoom(m); break;
      case 'solved': for (const id of m.ids) if (g.theme && m.k === this.epoch && !g.theme.solved.has(id)) g.theme.solve(id, m.now); break;
      case 'start': this.started = true; this.changed(); if (this.role === 'host') this.send(m, m.f); if (g.theme && g.lobby && (g.renderer.xr.isPresenting || this.opts.inside?.())) { this.applying = true; try { g.begin(true); } finally { this.applying = false; } } break;
      case 'timer': this.timer = m.v; g.warned.end = 0; break;
      case 'clock': if (Math.abs(g.elapsed - m.e) > .8) g.elapsed = m.e; break;
      case 'hint': g.hintLevel[m.id] = Math.max(m.l, g.hintLevel[m.id] ?? 0); g.hintsUsed = Math.max(m.u, g.hintsUsed); if (this.role === 'host') this.send(m, m.f); break;
      case 'again': if (this.role === 'host') g.restart(); break;
      case 'ping': break;
    }
  }
  async enterRoom(m) {
    const g = this.game, T = g.theme; this.timer = m.timer; this.started = m.started; if (T && !this.loading && T.id === m.theme && T.seed === m.seed && T.built === m.level && T.shareKey === `${m.theme}${m.seed}${m.level}`) { // only lost touch for a moment: swap what each of us solved meanwhile
      this.epoch = m.k; this.box.sent.slice(m.got).forEach(e => this.raw(this.hub, e)); this.send({ t: 'solved', k: m.k, ids: [...T.solved].filter(id => !m.solved.includes(id)) }); this.applying = true; for (const id of m.solved) T.solve(id, true); this.applying = false; g.elapsed = Math.max(g.elapsed, m.elapsed); return; }
    this.loading = m; if (g.renderer.xr.isPresenting || this.opts.inside?.()) g.openMenu([{ title: 'Opening the room' }, 'One moment.']); const mine = m; for (const p of [this.lane, ...this.players.values()]) p.q = p.q.filter(e => e.k >= m.k);
    try { await this.opts.open(m); if (this.loading !== mine) return; this.epoch = m.k; g.theme.shareKey = `${m.theme}${m.seed}${m.level}`; g.elapsed = m.elapsed; g.hintsUsed = m.hints; g.hintLevel = m.hintLevel; this.restore(m.solved, m.log); this.log = [...m.log, ...m.solved.filter(id => !m.log.some(e => e[0] === 's' && e[3] === id)).map(id => ['s', 0, 0, id])]; /* if the other person goes, this copy can still be saved */ g.placeAtSpawn(); } catch (e) { log('room ' + e.message); console.error(e); } finally { this.applying = false; if (this.loading === mine) this.loading = null; }
    if (g.renderer.xr.isPresenting || this.opts.inside?.()) { if (this.started) { this.applying = true; try { g.begin(true); } finally { this.applying = false; } } else { g.menu.visible = false; g.showLobby(); } } this.changed();
  }
  posed(p, m) {
    const w = p.av.want ??= { p: new THREE.Vector3(), q: new THREE.Quaternion() }; w.p.fromArray(m.p); w.q.fromArray(m.p, 3); const seen = [null, null]; for (const [i, ...v] of m.h) { const r = p.ptrs[i]; if (!r) continue; r.pos.fromArray(v); r.quat.fromArray(v, 3); r.ray.origin.copy(r.pos); r.ray.direction.set(0, 0, -1).applyQuaternion(r.quat); const k = i === 2 ? 1 : v[7] ? 1 : 0; const o = seen[k] = { p: r.pos.clone(), q: r.quat.clone() }; if (i === 2) { o.p.addScaledVector(r.ray.direction, .42); o.p.y -= .10; } } p.av.hw = seen; p.av.dw = m.d ? (p.av.dw ?? new THREE.Vector3()).fromArray(m.d) : null;
    for (const [nid, ...v] of m.o) { const it = this.game.interact.byId.get(nid); if (it) p.items.set(it, { p: new THREE.Vector3().fromArray(v), q: new THREE.Quaternion().fromArray(v, 3) }); }
  }
  // ------------------------------------------------------------ every frame
  update(dt) {
    this.drawn = now(); if (!this.role) return; const g = this.game, T = g.theme; this.t += dt; if (this.asked.size && now() - this.asked.values().next().value.at > 900 && now() - (this.hub?.seen ?? 0) > 1500) { /* not a word from the host; if it's only slow, waiting is better than getting out of step */ log('host is slow'); this.slow = now() + 5000; this.hurry(); }
    if (T && !this.loading) for (const L of this.role === 'guest' ? [this.lane] : [...this.players.values()]) while (L.q.length) {
        const m = L.q[0], mine = this.role === 'guest' && m.f === this.n; if (m.k < this.epoch) { L.q.shift(); continue; } if (m.k > this.epoch) break; if (m.x) { L.q.shift(); this.asked.delete(mine ? m.id : 0); continue; } /* an answered press goes ahead at once, but everything is timed as if it had waited its turn like the rest, so what had finished by then is the same everywhere */ let due = m.at + L.off + DELAY; if (now() < due - (m.id ? DELAY : 0)) break; if (this.role === 'host') due = Math.min(due, now()); this.catchUp(due, m.a); if (this.ahead(m.e) && now() < due + (!m.id && (T.anims.length || g.interact.things.some(t => t.fly)) ? 3000 : 350)) break; /* let our own copy finish what it's doing first: it nearly always gets there by itself */ L.q.shift(); if (this.role === 'host' && !m.told) this.pass(m, due); this.at(due, () => mine ? this.pressed(m.id) : this.run(m.e, this.players.get(m.f ?? 0)));
    }
    if (T && !this.loading) for (const p of this.players.values()) {
      p.av.update(dt); const e = 1 - Math.exp(-dt * 16); for (const r of p.ptrs) if (r.held) { const it = r.held, w = p.items.get(it); if (w) { it.o.position.lerp(w.p, e); it.o.quaternion.slerp(w.q, e); it.o.updateMatrixWorld(true); } if (i2(p, r)) { const h = p.av.hands[1]; if (p.av.hw[1]) p.av.hw[1].p.copy(it.o.position).y -= Math.min(.14, it.half.y + .03); } }
    }
    if (this.t > RATE) { this.t %= RATE; this.flush(); if (this.on && T) this.pose(); }
  }
  /** The host passes on what a guest did, at the moment it does it here, so that everyone has the same order. The one who pressed hears about it too, and `x` says it came to nothing because somebody else got there first. */
  pass(m, due) { const x = m.e[0] === 'p' && !this.game.interact.byId.get(m.e[1])?.enabled || undefined; this.send({ t: 'ev', k: m.k, at: Math.round(due), a: this.game.theme?.anims.length ?? 0, e: m.e, f: m.f, id: m.id, x }, m.id ? undefined : m.f); }
  /** Nothing moving, nothing in anybody's hand, nothing on its way. */
  get still() { const g = this.game, T = g.theme; return !!T && !this.loading && now() - g.lastAction > 1200 && !this.asked.size && !this.lane.q.length && [...this.players.values()].every(p => !p.q.length && p.ptrs.every(r => !r.held && !r.grabbed)) && g.input.all.every(p => !p.held && !p.grabbed) && !T.anims.some(a => a.d < 6) && !g.interact.things.some(t => t.fly); }
  state() { const I = this.game.interact; return { r: I.things.filter(t => t.kind === 'rotary' && t.enabled && !t.mine && Number.isFinite(t.value)).map(t => [t.nid, t.value]), s: I.sockets.map(s => s.item?.nid ?? 0), d: [...this.game.theme.solved] }; }
  /** When all is quiet the host says how its room stands. If this one has stood differently twice running, put it right. */
  tidy(m) {
    const g = this.game, T = g.theme, I = g.interact, p = this.players.get(0); if (m.k !== this.epoch || !p || !this.still || m.n !== this.box.got || m.g !== this.box.sent.length) { this.odd = null; return; } const me = this.state(), R = new Map(me.r), L = [];
    for (const id of m.d) if (!T.solved.has(id)) L.push('s' + id); const more = me.d.filter(id => !m.d.includes(id)); if (more.length) L.push('d' + more); for (const [nid, v] of m.r) if (R.has(nid) && R.get(nid) !== v) L.push(`r${nid}:${v}`); m.s.forEach((v, i) => { if (me.s[i] !== v && !I.sockets[i]?.item?.done && !I.byId.get(v)?.done) L.push(`u${i}:${v}`); /* what's finished with may have been finished another right way */ });
    const key = L.join(); if (!key || this.fixed.has(key)) { this.odd = null; return; } if (this.odd !== key) { this.odd = key; return; } this.odd = null; this.fixed.add(key); log('tidied ' + key.slice(0, 80)); (this.tidied ??= []).push(key); const as = (...e) => { this.run(e, p); I.landAll(); };
    if (more.length) this.send({ t: 'solved', f: this.n, k: this.epoch, ids: more }); this.applying = true; try { for (const id of m.d) if (!T.solved.has(id)) T.solve(id); } finally { this.applying = false; } I.landAll();
    for (const [nid, v] of m.r) { const t = I.byId.get(nid); if (t?.enabled && R.has(nid) && t.value !== v) { as('b', nid, 0); as('r', nid, 0, v); as('e', nid, 0, 0); } }
    m.s.forEach((v, i) => { const s = I.sockets[i], was = s.item, it = v && I.byId.get(v); if ((was?.nid ?? 0) === v || v && !it || was?.done || it?.done) return; for (const t of [was, it]) if (t) t.enabled = true; /* it may have been out of reach under something */ if (was && !(v && s.swap)) { as('g', was.nid, 0); as('d', was.nid, 0); } if (v) { as('g', v, 0); as('u', v, 0, i); } });
  }
  /** Most puzzles ignore you while something is still pouring or sliding. So before a move is made, here or on a friend's screen, finish whatever is due to have finished by then and nothing else, or it would be ignored on one screen and not on the other. `n` is how many tweens the one who made the move still had going, which settles the close calls. */
  catchUp(due, n = 99) {
    const g = this.game, T = g.theme; for (const t of [...g.interact.things]) if (t.fly?.done && t.fly.end < due) t.land();
    for (let i = 0; i < 200; i++) { let a = null; for (const q of T.anims) if (!a || q.end < a.end) a = q; if (!a || !(a.end <= due - (n === 99 ? 0 : 20) || a.end < due + 300 && T.anims.length > n)) break; T.finish(a); }
  }
  /** Has a friend's screen got further than ours? Either it says a puzzle is solved, or it's using something that hasn't finished arriving here, like a key in a drawer that's still sliding open. */
  ahead(e) { const g = this.game; if (e[0] === 's') return !g.theme.solved.has(e[3]); if (!'gbp'.includes(e[0]) || !g.theme.anims.length) return false; const t = g.interact.byId.get(e[1]); return !!t && !t.enabled; }
  /** Runs by the clock, not by frames, so a phone that's briefly in the background isn't taken for gone. */
  heartbeat() {
    const gap = now() - (this.beat ?? now()); this.beat = now(); if (gap > 5000) for (const c of [this.hub, ...this.conns.values()]) if (c) c.seen = now(); // it was this device that went quiet, not them
    if (!this.role) return; const g = this.game, T = g.theme; if (this.role === 'host' && T && g.playing && this.on && this.still) { const q = this.state(); for (const c of this.conns.values()) this.raw(c, { t: 'state', k: this.epoch, n: c.box.sent.length, g: c.box.got, ...q }); } this.send(this.role === 'host' && T && g.playing ? { t: 'clock', e: g.elapsed } : { t: 'ping', f: this.n }); const old = c => c.seen && now() - c.seen > QUIET; for (const c of [...this.conns.values()]) if (old(c)) { log('quiet player'); c.bye(); c.close(); } if (this.hub && old(this.hub)) { const c = this.hub; this.lost(); c.close(); }
  }
  run(e, p) { const g = this.game, r = p?.ptrs[e[2]] ?? p?.ptrs[2] ?? this.ghost; /* they may have gone since */ if (e[0] === 's') { if (g.theme.solved.has(e[3])) return; g.interact.landAll(); /* a friend's screen can be a moment ahead of ours */ if (g.theme.solved.has(e[3])) return; this.forced++; (this.forcedIds ??= []).push(e[3]); } else if (e[0] === 'p' && !g.interact.byId.get(e[1])?.enabled) return; /* came to nothing */ else this.note(e); this.applying = g.quiet = true; try { this.act_(e, r); } catch (x) { log('apply ' + e[0] + ' ' + x.message); console.error(x); } finally { this.applying = g.quiet = false; } g.lastAction = now(); }
  pose() { const g = this.game, c = g.camera, h = [], o = []; let d = null; const H = c.getWorldQuaternion(new THREE.Quaternion()); for (const p of g.input.all) { if (!p.active) continue; const q = p.isMouse ? new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, -1), p.ray.direction) : p.quat; if (!p.isMouse || p.held || p.grabbed || p.dot.visible) h.push([p.i, ...arr(p.pos, q), p.handed === 'left' ? 0 : 1]); if (p.held) o.push([p.held.nid, ...arr(p.held.o.position, p.held.o.quaternion)]); else if (p.dot.visible && !p.panel) d = p.dot.position.toArray().map(r3); } this.send({ t: 'pose', f: this.n, p: arr(g.eye, H), h, o, d }); }
  hinted(id) { const g = this.game; if (this.on) this.send({ t: 'hint', f: this.n, id, l: g.hintLevel[id], u: g.hintsUsed }); }
  // ------------------------------------------------------------ talking
  /** The microphone is off unless someone turns it on. The browser asks first. */
  async startMic() { if (this.mic) { this.mic.getAudioTracks().forEach(t => { t.enabled = true; }); this.muted = false; return this.changed(); } this.mic = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }); this.muted = false; for (const p of this.players.values()) this.ring(p.info.id); this.changed(); }
  mute() { this.mic?.getAudioTracks().forEach(t => { t.enabled = false; }); this.muted = true; this.changed(); }
  stopMic() { this.mic?.getTracks().forEach(t => t.stop()); this.mic = null; this.muted = false; for (const c of this.calls.values()) c.close(); this.calls.clear(); for (const a of this.voices.values()) a.remove(); this.voices.clear(); }
  ring(id) { if (!this.mic || !this.pr || !id) return; try { this.calls.get(id)?.close(); const c = this.pr.call(id, this.mic); if (c) this.calls.set(id, c); } catch (e) { log('call ' + e.message); } }
  answer(c) { c.on('stream', s => { this.voices.get(c.peer)?.remove(); const a = document.createElement('audio'); a.autoplay = true; a.playsInline = true; a.srcObject = s; a.className = 'friend'; document.body.append(a); a.play().catch(() => {}); this.voices.set(c.peer, a); }); c.answer(); }
}
const i2 = (p, r) => r === p.ptrs[2];
