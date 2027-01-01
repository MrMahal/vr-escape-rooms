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
