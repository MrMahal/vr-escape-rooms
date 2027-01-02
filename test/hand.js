// Runs in the page. A robot player: finds somewhere you're allowed to stand, looks at a thing, and says where on screen to click.
window.bot = {
  V: (...a) => new THREE.Vector3(...a),
  thing(o) { const t = game.interact.things.filter(t => t.o === o || t === o); return t.find(q => q.enabled) ?? t[0]; },
  held() { return game.input.all.map(p => p.held).find(Boolean) ?? null; },
  look(t) { this.target = t.clone(); const e = game.camera.getWorldPosition(this.V()); const d = t.clone().sub(e); game.input.yaw = Math.atan2(-d.x, -d.z); game.input.pitch = Math.atan2(d.y, Math.hypot(d.x, d.z)); game.camera.rotation.set(game.input.pitch, game.input.yaw, 0, 'YXZ'); game.camera.updateMatrixWorld(true); game.eye.copy(e); return e; },
  /** Every place you may stand within reach, nearest a comfortable arm's length first. */
  spots(p, max = 2.6) { const L = []; for (let x = p.x - max; x <= p.x + max; x += .2) for (let z = p.z - max; z <= p.z + max; z += .2) { const d = Math.hypot(x - p.x, z - p.z); if (d <= max && d > .3 && game.loco.ok(x, z)) L.push([x, z, Math.abs(d - .95)]); } return L.sort((a, b) => a[2] - b[2]); },
  /** For something a long way off, out of a window: anywhere you can stand in this section, starting near where you are. */
  about() { const e = game.camera.getWorldPosition(this.V()), L = []; for (let x = e.x - 6.4; x <= e.x + 6.4; x += .4) for (let z = -3.2; z <= 3.2; z += .4) if (game.loco.ok(x, z) && game.theme.sectionAt(x) === game.theme.current) L.push([x, z, Math.hypot(x - e.x, z - e.z)]); return L.sort((a, b) => a[2] - b[2]); },
  /** Stand where the thing can be picked. Returns null if nowhere works. */
  goto(t, { held = false, at } = {}) {
    const p = at ? at.clone() : t.center(); const live = new Set(game.liveSections);
    // carrying something: stand where the place it goes isn't lined up behind another one that would take it too
    const hand = held && this.held(), rest = hand ? game.interact.sockets.filter(k => k.enabled && k.accepts(hand)).map(k => k.world(new THREE.Vector3())).filter(w => w.distanceTo(p) > .02) : []; const clear = e => { const d = p.clone().sub(e).normalize(); return rest.every(w => w.clone().sub(e).normalize().angleTo(d) > Math.min(.10, w.distanceTo(p) / e.distanceTo(p) * .7)); }; let first = null;
    for (const [x, z] of t?.far ? this.about() : this.spots(p)) { game.loco.place(x, z); const i = game.theme.sectionAt(x); if (i !== game.theme.current) game.theme.enter(i); const e = this.look(p); if (held) { if (clear(e)) return { x, z, d: e.distanceTo(p) }; first ??= [x, z]; continue; }
      const m = game.input.mouse; const ray = m.ray; ray.origin.copy(e); ray.direction.copy(p).sub(e).normalize(); m.pos.copy(e); const got = game.interact.pick(m).thing; if (got === t) return { x, z, d: e.distanceTo(p) }; }
    if (first) { game.loco.place(...first); return { x: first[0], z: first[1], d: this.look(p).distanceTo(p) }; }
    return null;
  },
  state() { return { solved: [...game.theme.solved], next: game.theme.next.map(p => p.id), section: game.theme.current, held: !!this.held() }; },
};
/** Does a whole move the way a real hand would, through the game's own press and release, so it's written down for friends and for saved games. Returns what it did, or null if it couldn't be reached. */
window.bot.seen = o => { for (; o; o = o.parent) if (!o.visible) return false; return true; };
window.bot.top = () => { const T = game.theme; let k = 0; while (k < T.sections.length - 1 && T.gates[k]) k++; return k; };
window.bot.name = q => q ? `${q.o?.name || 'thing ' + q.nid} in room ${q.section + 1}` : 'nothing';
window.bot.move = (rnd, tick) => {
  const I = game.interact, m = game.input.mouse, any = L => L[Math.floor(rnd() * L.length)], top = bot.top(), held = m.held; m.panel = null;
  if (held) { const S = I.sockets.filter(s => s.enabled && s.section <= top && (!s.item || s.swap) && s.accepts(held)), s = rnd() < .75 && S.length ? any(S) : null; if (!s) { m.dropNext = 'home'; I.release(m); return `let go of ${bot.name(held)}`; } const at = s.world(bot.V()); if (bot.goto(null, { held: true, at })) { const e = game.camera.getWorldPosition(bot.V()); m.pos.copy(e); m.ray.origin.copy(e); m.ray.direction.copy(at).sub(e).normalize(); tick(.05); m.ray.origin.copy(e); m.ray.direction.copy(at).sub(e).normalize(); } m.dropNext = true; I.release(m); return `put ${bot.name(held)} somewhere${held.socket === s ? '' : ' (missed)'}`; }
  const L = I.things.filter(q => q.enabled && q.section <= top && bot.seen(q.o) && (q.kind === 'item' ? !q.by && !q.fly : q.kind === 'rotary' || q.onPress)); if (!L.length) return 'nothing to touch'; const q = any(L); if (!bot.goto(q)) return null; m.hover = q; const was = q.kind === 'item' ? 'take' : q.kind === 'rotary' ? 'turn' : 'press';
  for (let i = q.kind === 'rotary' ? 1 + Math.floor(rnd() * 3) : 1; i-- && q.enabled;) { m.hover = q; I.press(m, 'trigger'); if (q.kind !== 'item') I.release(m); if (i) tick(.1); } return `${was} ${bot.name(q)}`;
};
