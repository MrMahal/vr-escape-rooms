import * as THREE from 'three';
import * as audio from './audio.js';
const V = () => new THREE.Vector3(), inv = new THREE.Matrix4(), lr = new THREE.Ray(), hitp = V(), box = new THREE.Box3(), tmp = V(), tmp2 = V(), q = new THREE.Quaternion();
const REACH = 7;

/** Anything you can point at. Uses padded boxes, so aiming is forgiving. */
export class Thing {
  constructor(game, o, opt = {}) {
    Object.assign(this, { game, o, enabled: true, pad: .012, kind: 'button' }, opt); this.hovered = 0; this.mats = []; const src = this.glow ?? [o];
    src.forEach(r => r.traverse(m => { if (m.isMesh && m.material?.userData?.hover) { if (!m.userData.own) { m.material = m.material.clone(); const h = m.material.userData.hover = { value: 0 }; const base = m.material.onBeforeCompile; m.material.onBeforeCompile = (s, r2) => { base(s, r2); s.uniforms.uHover = h; }; m.userData.own = 1; } this.mats.push(m.material.userData.hover); } }));
    this.bounds = opt.bounds ?? localBounds(o); this.section = opt.section ?? game.building ?? 0; const I = game.interact; this.nid = ++I.count; I.byId.set(this.nid, this); I.things.push(this);
  }
  /** `within(local point)` narrows the box for odd shapes that sit close together, so neighbours can't steal a tap. */
  raycast(ray, near, extra = 0) { if (!this.enabled || !this.o.visible) return null; const b = box.copy(this.bounds).expandByScalar((this.pad + extra) / (this.o.getWorldScale(tmp).x || 1)); inv.copy(this.o.matrixWorld).invert(); lr.copy(ray).applyMatrix4(inv); if (b.containsPoint(lr.origin)) return !this.within || this.within(lr.origin) ? 0 : null; if (!lr.intersectBox(b, hitp) || (this.within && !this.within(hitp))) return null; hitp.applyMatrix4(this.o.matrixWorld); const d = hitp.distanceTo(ray.origin); return d < near ? d : null; }
  setHover(v) { this.mats.forEach(h => h.value = v); }
  center(t = V()) { return (this.mid ? t.copy(this.mid) : this.bounds.getCenter(t)).applyMatrix4(this.o.matrixWorld); }
}
export function localBounds(o) { o.updateWorldMatrix(true, true); const b = new THREE.Box3(), i = o.matrixWorld.clone().invert(), v = V(); o.traverse(m => { if (m.isMesh && m.geometry?.attributes.position) { const g = m.geometry; if (!g.boundingBox) g.computeBoundingBox(); const M = i.clone().multiply(m.matrixWorld); for (let k = 0; k < 8; k++) b.expandByPoint(v.set(k & 1 ? g.boundingBox.max.x : g.boundingBox.min.x, k & 2 ? g.boundingBox.max.y : g.boundingBox.min.y, k & 4 ? g.boundingBox.max.z : g.boundingBox.min.z).applyMatrix4(M)); } }); return b; }

/** Pick up, carry, turn over, put in a socket. Let go anywhere else and it glides back to where it lives. */
export class Item extends Thing {
  constructor(game, o, opt = {}) {
    const { hold, ...rest } = opt; super(game, o, { kind: 'item', pad: .03, ...rest }); game.scene.attach(o); this.spin = 0; this.home = { p: o.position.clone(), q: o.quaternion.clone() }; this.holdQ = hold ? new THREE.Quaternion().setFromEuler(new THREE.Euler(...hold)) : new THREE.Quaternion(); this.off = V().fromArray(opt.offset ?? [0, 0, -.10]); this.view = V().fromArray(opt.view ?? [.10, -.10, -.42]); this.socket = null;
    const h = localBounds(o), k = o.getWorldScale(V()); this.half = h.getSize(V()).multiply(k).multiplyScalar(.5); this.mid0 = h.getCenter(V()).multiply(k); const z = tmp.set(0, 0, 1).applyQuaternion(tmpQ.copy(this.holdQ).invert()), thin = Math.abs(z.x) * this.half.x + Math.abs(z.y) * this.half.y + Math.abs(z.z) * this.half.z, big = [this.half.x, this.half.y, this.half.z].sort((m, n) => n - m); this.flat = opt.flat ?? thin < big[1] * .3;
  }
  setHome(p, quat) { this.home.p.copy(p); if (quat) this.home.q.copy(quat); }
  grab(p) { this.came = this.socket; if (this.socket) { const s = this.socket; this.socket = null; s.item = null; s.onRemove?.(this); } this.fly = null; this.t = 0; this.pan = null; this.game.scene.attach(this.o); this.from = { p: this.o.position.clone(), q: this.o.quaternion.clone() }; this.by = p; p.held = this; this.spin = 0; this.spinTo = 0; this.over = null; this.flicked = Math.abs(p.stick.x) > .5; audio.play(this.sound ?? 'grab', this.o); p.pulse(.5, 30); if (this.back && !p.isMouse && !p.remote && !this.game.toldBack) { this.game.toldBack = true; this.game.toast('To see the back of something, flick the stick sideways or turn your wrist over.', 7); } this.onGrab?.(p); }
  hold(p, dt) {
    this.t = Math.min(1, this.t + dt / .16); const e = this.t * this.t * (3 - 2 * this.t); if (this.turnable !== false) { const x = p.stick.x, on = Math.abs(x) > .5; if (!this.flat) { if (on) this.spin += x * dt * 3.2; } else { if (on && !this.flicked) this.turnOver(Math.sign(x)); this.flicked = on; if (!p.isMouse) this.wrist(p); } } if (this.spinTo) { const d = this.spinTo * Math.min(1, dt * 9); this.spin += d; this.spinTo -= d; if (Math.abs(this.spinTo) < .01) this.spinTo = 0; }
    const g = this.game; if (p.isMouse) { g.camera.getWorldQuaternion(q); tmp.copy(this.view); if (g.camera.aspect < 1) tmp.z *= this.flat ? this.fit(g.camera) : 1.35; if (this.flat) this.slideBy(g.camera, tmp); tmp.applyQuaternion(q).add(p.pos); } else { if (this.tool) { q.copy(p.quat); tmp.copy(this.off).applyQuaternion(q).add(p.pos); if (!this.rigid) q.multiply(tilt); } else return this.present(p, e); }
    q.multiply(spinQ.setFromAxisAngle(UP, this.spin)).multiply(this.holdQ); if (e < 1) { this.o.position.lerpVectors(this.from.p, tmp, e); this.o.quaternion.slerpQuaternions(this.from.q, q, e); } else { this.o.position.copy(tmp); this.o.quaternion.copy(q); } this.o.updateMatrixWorld(true);
  }
  /** Something you only read: a letter, a photograph. It has nowhere to go but back. */
  get page() { return this.flat && !this.tool && !this.game.interact.sockets.some(s => s.accepts(this)); }
  /** Zoomed in on a page, dragging slides it about so you can read right to its edges. `pan` is in screen halves. */
  slideBy(cam, at) {
    if (cam.zoom < 1.05) { this.pan = null; return; } if (!this.pan) return; const t = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)) * -at.z / cam.zoom, h = pa.copy(this.half).applyQuaternion(this.holdQ);
    for (const [k, half, see] of [['x', Math.abs(h.x), t * cam.aspect], ['y', Math.abs(h.y), t]]) { const far = Math.max(0, half - see * .8), w = THREE.MathUtils.clamp(at[k] + this.pan[k] * see, Math.min(at[k], -far), Math.max(at[k], far)); this.pan[k] = (w - at[k]) / see; at[k] = w; }
  }
  /** On an upright phone a page fills the width of the screen, however big it is. */
  fit(cam) { const t = Math.tan(THREE.MathUtils.degToRad(cam.fov / 2)), h = pa.copy(this.half).applyQuaternion(this.holdQ), w = Math.max(Math.abs(h.x) / (t * cam.aspect * .92), Math.abs(h.y) / (t * .66)); return THREE.MathUtils.clamp(w / -this.view.z, .5, 1.5); }
  turnOver(dir = 1) { this.spinTo = (this.spinTo ?? 0) + Math.PI * dir; audio.play(this.sound === 'paper' ? 'paper' : 'click', this.o, .4); this.by?.pulse?.(.3, 15); }
  /** Turning your wrist right over shows the back, as it would with a real letter. Counted from how you were holding it when you picked it up. */
  wrist(p) { const r = Math.abs(roll(p)), over = this.over === null ? r > 1.2 : this.over ? r > .8 : r > 1.35; if (this.over !== null && over !== this.over) this.turnOver(1); this.over = over; }
  /** In a headset: float just above the hand and face the player's eyes, so the hand never covers it and it never needs angling. Flat things face you square on; solid things stay upright. */
  present(p, e) {
    const g = this.game, hand = p.pos, out = pa.copy(g.eye).sub(hand); g.camera.getWorldQuaternion(q); const fwd = pb.set(0, 0, -1).applyQuaternion(q); fwd.y = 0; if (fwd.lengthSq() < .04) fwd.set(0, 1, 0).applyQuaternion(q).setY(0); fwd.normalize().multiplyScalar(.10);
    const c = this.c ??= V(), lift = this.lift ?? .1; let up = pc.set(-out.x, 0, -out.z).add(fwd).normalize().multiplyScalar(.6); up.y += 1; const n = out.normalize(); up.addScaledVector(n, -up.dot(n)).normalize(); c.copy(hand).addScaledVector(up, lift); const away = c.distanceTo(g.eye); const room = THREE.MathUtils.clamp(Math.max(this.half.x, this.half.y, this.half.z) / .42, .26, .52); if (away < room) c.addScaledVector(n, away - room);
    const z = pd.copy(g.eye).sub(c); if (!this.flat) z.y *= .45; z.normalize(); up.set(-z.x, 0, -z.z).add(fwd).normalize().multiplyScalar(.6); up.y += 1; const x = pe.crossVectors(up, z).normalize(); up.crossVectors(z, x); q.setFromRotationMatrix(pm.makeBasis(x, up, z));
    const sway = THREE.MathUtils.clamp(roll(p) * .12, -.10, .10); q.multiply(spinQ.setFromAxisAngle(FWD, sway)).multiply(spinQ.setFromAxisAngle(UP, this.spin)).multiply(this.holdQ);
    const H = this.half, y = V1.set(0, 1, 0).applyQuaternion(tmpQ.copy(q).invert().multiply(pq2.setFromRotationMatrix(pm))); const hy = Math.abs(y.x) * H.x + Math.abs(y.y) * H.y + Math.abs(y.z) * H.z; const want = Math.min(hy + .025, .19); this.lift = lift + (want - lift) * (this.lift === undefined ? 1 : .25);
    tmp.copy(this.mid0).applyQuaternion(q).negate().add(c); if (e < 1) { this.o.position.lerpVectors(this.from.p, tmp, e); this.o.quaternion.slerpQuaternions(this.from.q, q, e); } else { this.o.position.copy(tmp); this.o.quaternion.copy(q); } this.o.updateMatrixWorld(true);
  }
  drop(p, home) {
    const I = this.game.interact; let best = home ? null : I.landing(this, p); if (!best && !home && !p.isMouse && p.aim && performance.now() - p.aimAt < 250 && I.free(p.aim, this)) best = p.aim; // squeezing or letting go always nudges the hand, so the spot it was on a moment ago still counts
    const N = this.game.net; if (best?.touch) { const keep = p.isMouse && best.keep !== false; N.act('t', this, p, best.sid, keep ? 1 : 0); best.touch(this); if (keep) return; best = null; } else N.act(best ? 'u' : 'd', this, p, best?.sid);      // a torch lights the brazier and stays in your hand
    this.settle(p, best);
  }
  settle(p, s) { p.held = null; this.by = null; if (s) { s.put(this); p.pulse(.8, 50); } else { this.goHome(); audio.play('drop', this.o, .5); } this.onDrop?.(p); if (this.spent) this.enabled = false; }
  /** Arrive now, instead of finishing the glide. */
  land() { const f = this.fly; if (!f) return; this.fly = null; this.o.position.copy(f.to.p); this.o.quaternion.copy(f.to.q); f.done?.(); }
  /** Finished with: nobody can pick it up again, though whoever has it in their hand can still put it down. */
  retire() { if (this.by) this.spent = true; else this.enabled = false; }
  goHome(ms = .45) { this.game.scene.attach(this.o); /* it may still hang from whatever it was put on */ this.fly = { t: 0, d: ms, p: this.o.position.clone(), q: this.o.quaternion.clone(), to: this.home }; }
  tick(dt) { if (!this.fly) return; const f = this.fly; f.t = Math.min(1, f.t + dt / f.d); const e = f.t * f.t * (3 - 2 * f.t); this.o.position.lerpVectors(f.p, f.to.p, e); this.o.position.y += Math.sin(Math.PI * e) * .04; this.o.quaternion.slerpQuaternions(f.q, f.to.q, e); if (f.t >= 1) { this.fly = null; f.done?.(); } }
}
const ghostMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1, vertexShader: 'varying vec3 n, v; void main(){ vec4 p = modelViewMatrix * vec4( position, 1.0 ); v = -p.xyz; n = normalMatrix * normal; gl_Position = projectionMatrix * p; }', fragmentShader: 'varying vec3 n, v; void main(){ float f = 1.0 - abs( dot( normalize( n ), normalize( v ) ) ); gl_FragColor = vec4( 1.0, 0.80, 0.45, 0.22 + 0.60 * f * f ); }' });
const FWD = new THREE.Vector3(0, 0, 1), V1 = V(), pa = V(), pb = V(), pc = V(), pd = V(), pe = V(), pm = new THREE.Matrix4(), tmpQ = new THREE.Quaternion(), pq2 = new THREE.Quaternion();
const UP = new THREE.Vector3(0, 1, 0), spinQ = new THREE.Quaternion(), tilt = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), .5);

/** A place an item can go. */
export class Socket {
  constructor(game, parent, pos, opt = {}) { Object.assign(this, { game, enabled: true, radius: .16, accepts: () => true, quat: new THREE.Quaternion(), section: game.building ?? 0 }, opt); this.o = new THREE.Object3D(); this.o.position.copy(pos); this.o.quaternion.copy(this.quat); parent.add(this.o); this.item = null; this.sid = game.interact.sockets.length; game.interact.sockets.push(this); }
  world(t = V()) { return this.o.getWorldPosition(t); }
  /** In a headset, either bring your hand to the spot or point at it from anywhere. Lower is closer; the nearest wins, so the reach can be generous. */
  reach(item, p) {
    const w = this.world(tmp2), R = Math.max(this.radius, .10) + .03, near = Math.min(item.o.position.distanceTo(w), p.pos.distanceTo(w)) / R; const t = w.sub(p.ray.origin), along = t.dot(p.ray.direction); let s = near < 1 ? near : 9;
    if (along > 0 && along < REACH) { const off = t.addScaledVector(p.ray.direction, -along).length() / (Math.max(this.radius, .08) + along * .055); if (off < 1) s = Math.min(s, .08 + off * .8); } return s > 1 ? null : p.aim === this ? s * .8 - .05 : s;
  }
  score(item, p) { if (!p.isMouse) return this.reach(item, p); const w = this.world(tmp2); /* on a flat screen only pointing at it counts, or every tap made beside it would put the thing back */ const t = w.clone().sub(p.ray.origin); const along = t.dot(p.ray.direction); if (along < 0 || along > REACH || (p.ray.direction.y < 0 && along > (p.ray.origin.y - (this.game.loco.floorY ?? 0)) / -p.ray.direction.y + .15)) return null; const off = t.addScaledVector(p.ray.direction, -along).length(); return off < this.radius + along * .025 ? off : null; }
  put(item, instant) { this.before?.(item); /* stacks work out how high this one will sit */ const other = this.item, back = item.came; if (item.socket && item.socket !== this && item.socket.item === item) item.socket.item = null; this.item = item; item.socket = this; /* first, so that whatever it pushes out can't think this place is still free */ if (other && other !== item) { other.socket = null; if (back && back !== this && !back.item) back.put(other, instant); else { other.goHome(); other.onDrop?.(null); /* somebody has filled the gap in the meantime: pieces that only live in slots find themselves another */ } } const done = () => { this.before?.(item); item.o.position.copy(this.world(V())); this.o.getWorldQuaternion(item.o.quaternion); this.attach && this.attach.attach(item.o); if (!instant) audio.play(this.sound ?? 'place', item.o); this.onPut?.(item, instant); }; if (instant) { item.fly = null; this.game.scene.attach(item.o); done(); } else { this.game.scene.attach(item.o); item.fly = { t: 0, d: .22, p: item.o.position.clone(), q: item.o.quaternion.clone(), to: { p: this.world(V()), q: this.o.getWorldQuaternion(new THREE.Quaternion()) }, done, end: this.game.net.clock() + 220 }; } }
}

/** Dials, wheels, clock hands, valves, cranks. Point and drag around it, or tap to click it on one step. */
export class Rotary extends Thing {
  constructor(game, o, opt = {}) { super(game, o, { kind: 'rotary', axis: new THREE.Vector3(0, 0, 1), steps: 12, value: 0, sound: 'ratchet', mode: 'drag', dir: 1, ...opt }); this.base = opt.baseQ?.clone() ?? o.quaternion.clone(); this.angle = this.value * this.step; this.shown = this.angle; this.apply(); }
  get step() { return 2 * Math.PI / this.steps; }
  apply() { this.o.quaternion.copy(this.base).multiply(q.setFromAxisAngle(this.axis, (this.shown + (this.ex ?? 0) * this.step) * this.dir)); }
  frame() { const o = this.o; const n = this.axis.clone().applyQuaternion(this.base); const pq = o.parent.getWorldQuaternion(new THREE.Quaternion()); n.applyQuaternion(pq).normalize(); const c = o.getWorldPosition(V()); const u = Math.abs(n.y) > .9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0); u.addScaledVector(n, -u.dot(n)).normalize(); return { n, c, u, v: n.clone().cross(u) }; }
  /** Which way round the dial the hand is pointing. Too close to the middle to tell is null. */
  pointerAngle(p) { const { n, c, u, v } = this.fr; if (this.mode === 'drum') { const d = this.grabDist; const h = p.ray.origin.clone().addScaledVector(p.ray.direction, d); return -(h.y - c.y) / (this.radius ?? .05); } const dn = p.ray.direction.dot(n); if (Math.abs(dn) < .12) return null; const t = c.clone().sub(p.ray.origin).dot(n) / dn; const h = t > 0 ? p.ray.origin.clone().addScaledVector(p.ray.direction, t).sub(c) : p.pos.clone().sub(c); const x = h.dot(u), y = h.dot(v); if (x * x + y * y < (p.isMouse ? 1e-5 : this.eyeOf ** 2)) return null; return Math.atan2(y, x); }
  begin(p) { this.fr = this.frame(); const c = this.o.getWorldPosition(V()); this.grabDist = c.distanceTo(p.ray.origin); const b = this.bounds.getSize(tmp); this.eyeOf = Math.max(b.x, b.y, b.z) * .5 * (this.o.getWorldScale(tmp2).x || 1) * .16; this.a0 = this.pointerAngle(p); this.r0 = roll(p); this.live = this.from = this.angle; this.moved = 0; this.how = p.isMouse || this.twist === false || this.mode === 'drum' ? 'point' : null; this.sum = { point: 0, twist: 0, given: 0, p: 0, t: 0 }; this.t0 = performance.now(); this.by = p; p.grabbed = this; }
  /** People turn a dial by circling it or by twisting the wrist. Whichever they start with is the one we follow, so the two never fight; change over and it changes with you. */
  turned(p) {
    let d = 0; const a = this.pointerAngle(p); if (a !== null && this.a0 !== null) { d = a - this.a0; if (this.mode !== 'drum') d = Math.atan2(Math.sin(d), Math.cos(d)); if (Math.abs(d) > 1.2) d = 0; } if (a !== null || !p.isMouse) this.a0 = a; if (this.how === 'point' && (p.isMouse || this.twist === false || this.mode === 'drum')) return d;
    const r = roll(p); let w = r - this.r0; this.r0 = r; w = Math.atan2(Math.sin(w), Math.cos(w)) * Math.sign(this.fr.n.dot(p.ray.direction)); if (Math.abs(w) > 1.2) w = 0; const S = this.sum;
    if (!this.how) { S.point += d; S.twist += w; const best = Math.abs(S.point) >= Math.abs(S.twist) ? 'point' : 'twist'; const out = S[best] - S.given; S.given = S[best]; if (Math.abs(S[best]) > .12) this.how = best; return out; }
    S.p = S.p * .96 + d; S.t = S.t * .96 + w; const mine = this.how === 'point' ? S.p : S.t, other = this.how === 'point' ? S.t : S.p; if (Math.abs(other) > .30 && Math.abs(other) > Math.abs(mine) * 4) { this.how = this.how === 'point' ? 'twist' : 'point'; S.p = S.t = 0; } return this.how === 'point' ? d : w;
  }
  drag(p) {
    const d = this.turned(p) * this.dir; this.live += d; if (this.limits) this.live = THREE.MathUtils.clamp(this.live, this.limits[0] * this.step, this.limits[1] * this.step); this.moved = Math.max(this.moved, Math.abs(this.live - this.from)); if (this.free) { this.onTurn?.(d, p); this.angle = this.live; return; } this.turning = true;
    const at = this.live / this.step, was = Math.round(this.angle / this.step); if (Math.abs(at - was) > .56) { const n = Math.round(at); this.game.net.act('r', this, p, n); this.to(n, p); }
  }
  tapped() { return this.moved < Math.max(this.step * .35, .07) && performance.now() - this.t0 < (this.game.tapMs ?? 900); }
  end(p, tap = this.tapped()) { p.grabbed = null; this.by = null; this.turning = false; if (tap) { if (this.onTap) this.onTap(p); else if (!this.free) { let n = Math.round(this.angle / this.step) + 1; if (this.limits && n > this.limits[1]) n = this.limits[0]; this.to(n, p); } } this.onRelease?.(this.value); }
  to(n, p, quiet) { if (n === Math.round(this.angle / this.step)) return; this.angle = n * this.step; this.value = this.limits ? n : ((n % this.steps) + this.steps) % this.steps; if (!quiet) { audio.play(this.sound, this.o, .7); p?.pulse(.35, 12); } this.onChange?.(this.value, n); }
  /** While it's in your hand the dial stays with your hand, resting a little at each mark the way a good lock does. */
  feel(x) { const k = x / this.step; return this.steps > 40 ? x : (k - Math.sin(2 * Math.PI * k) * .55 / (2 * Math.PI)) * this.step; }
  tick(dt) { if (this.extra !== undefined && Math.abs(this.extra - (this.ex ?? 0)) > 1e-3) { this.ex = (this.ex ?? 0) + (this.extra - (this.ex ?? 0)) * Math.min(1, dt * 14); this.apply(); } const mine = this.turning && this.by && !this.by.remote, d = (mine ? this.feel(this.live) : this.angle) - this.shown; if (Math.abs(d) > 1e-4) { this.shown += d * Math.min(1, dt * (mine ? 30 : 16)); this.apply(); this.onShow?.(this.shown); } }
}
const roll = p => { const r = new THREE.Vector3(1, 0, 0).applyQuaternion(p.quat); return Math.atan2(r.y, Math.hypot(r.x, r.z) * Math.sign(new THREE.Vector3(0, 1, 0).applyQuaternion(p.quat).y || 1)); };

export class Interact {
  constructor(game) { this.game = game; this.clear(); }
  clear() { const I = this.game.input; for (const p of I ? [...I.pointers, I.mouse] : []) { p.held = p.grabbed = p.aim = null; p.keep = p.aiming = false; p.ghost?.removeFromParent(); p.ghost = p.ghostOf = null; } this.things = []; this.sockets = []; this.byId = new Map(); this.count = 0; }
  pick(p) {
    const live = this.game.liveSections, ok = t => !t.by && (!live || live.has(t.section) || t.section === '*'); let best = null, bd = REACH; for (const t of this.things) { if (!ok(t)) continue; const d = t.raycast(p.ray, bd); if (d !== null && d < bd) { bd = d; best = t; } } if (best || p.isMouse || p.remote) return { thing: best, dist: bd };
    // Just missed? In a headset take the nearest thing within a finger's width of the beam, or anything loose right by the hand. What was lit a moment ago stays lit, so it doesn't flicker on its edge.
    let bs = 1; for (const t of this.things) { if (!ok(t)) continue; const c = t.center(tmp2), far = c.distanceTo(p.ray.origin); if (far > 3.5) continue; const slack = .008 + far * (t === p.lastHover ? .026 : .016), d = t.raycast(p.ray, REACH, slack); let s = 2; if (d !== null) { const along = c.sub(p.ray.origin).dot(p.ray.direction); s = Math.min(.99, c.addScaledVector(p.ray.direction, -along).length() / 2); } else if (t.kind === 'item' && t.enabled && t.o.visible && far < .14) s = .5 + far; if (t === p.lastHover) s *= .7; if (s < bs) { bs = s; best = t; bd = d ?? far; } } return { thing: best, dist: bd };
  }
  /** Anything gliding into its place gets there at once. Done before a puzzle is marked solved, or whatever the puzzle does with the thing next would happen to it in mid-air. */
  landAll() { for (const t of [...this.things]) if (t.fly?.done) t.land(); }
  free(s, item) { return s.enabled && (!s.item || s.swap) && s.accepts(item); }
  /** Where the thing in your hand would go if you let go now. */
  landing(item, p) { let s = null, bd = 1e9; for (const k of this.sockets) { if (!this.free(k, item)) continue; const d = k.score(item, p); if (d !== null && d < bd) { bd = d; s = k; } } return s; }
  /** A pale copy of what you're holding, standing where it will land. */
  ghost(p, s) {
    const it = p.held; if (!s || s.touch) { if (p.ghost) p.ghost.visible = false; return; } if (p.ghostOf !== it) { p.ghost?.removeFromParent(); p.ghostOf = it; const G = p.ghost = new THREE.Group(), i = inv.copy(it.o.matrixWorld).invert().clone(); G.matrixAutoUpdate = false; it.o.traverseVisible(m => { if (!m.isMesh || !m.geometry?.attributes.normal || m.material.isShaderMaterial || m.material.blending === THREE.AdditiveBlending || G.children.length > 30) return; const c = new THREE.Mesh(m.geometry, ghostMat); c.matrixAutoUpdate = false; c.matrix.multiplyMatrices(i, m.matrixWorld); c.renderOrder = 8; G.add(c); }); this.game.scene.add(G); }
    p.ghost.visible = true; const at = s.shows?.(it) ?? s.world(V()); p.ghost.matrix.compose(at, s.o.getWorldQuaternion(q), it.o.getWorldScale(tmp)); p.ghost.matrixWorldNeedsUpdate = true;
  }
  update(dt) {
    for (const t of this.things) t.tick?.(dt); const g = this.game; const want = new Set();
    for (const p of g.input.all) {
      if (!p.active) continue; p.hover = null; p.panel = null; let dist = 3; let show = false;
      if (p.held) {
        p.held.hold(p, dt); const s = this.landing(p.held, p); if (s) { if (p.aim !== s && !p.isMouse) p.pulse(.18, 12); p.aim = s; p.aimAt = performance.now(); p.dot.position.copy(s.world(tmp)); p.dot.visible = true; const cd = p.dot.position.distanceTo(g.eye); p.dot.scale.setScalar(.018 + cd * .008); p.dot.lookAt(g.eye); } else { p.dot.visible = false; if (p.aim && performance.now() - p.aimAt > 250) p.aim = null; }
        if (p.line) { this.ghost(p, s); p.line.visible = !p.isHand || !!s; p.line.scale.z = s ? Math.max(.05, p.ray.origin.distanceTo(s.world(tmp))) : .9; if (s) this.lean(p, s.world(tmp)); } continue;
      } if (p.ghost?.visible) p.ghost.visible = false; p.aim = null;
      if (p.grabbed) { p.grabbed.drag(p); want.add(p.grabbed); p.dot.visible = false; if (p.line) { p.line.visible = true; p.line.scale.z = Math.max(.05, Math.min(p.grabbed.grabDist ?? 1, 2.2)); } continue; }
      let ph = null; for (const pan of g.panels) { const h = pan.hit(p.ray); if (h && (!ph || h.dist < ph.dist)) ph = { ...h, pan }; }
      if (ph) { p.panel = ph; dist = ph.dist; show = true; } else if (g.playing || g.lobby) { const { thing, dist: d } = this.pick(p); if (thing) { p.hover = thing; want.add(thing); dist = d; show = true; if (p.lastHover !== thing) p.pulse(.12, 8); } } p.lastHover = p.hover;
      if (!ph && !p.hover && g.playing) { const f = g.loco.aim(p); if (f && !p.isMouse) dist = f.dist; }
      p.dot.visible = show; if (show) { p.dot.position.copy(p.ray.origin).addScaledVector(p.ray.direction, Math.max(.02, dist - .004)); p.dot.scale.setScalar(.004 + dist * .0045); p.dot.lookAt(g.eye); }
      if (p.line) { p.line.visible = show || (!!p.floor && !p.isHand); p.line.scale.z = Math.max(.05, Math.min(dist, 2.2)); }
    }
    for (const pan of g.panels) { const p = g.input.all.find(x => x.panel?.pan === pan); pan.hover(p ? p.panel.index : -1); }
    for (const t of this.things) { const w = want.has(t) ? 1 : t.pulse ? .35 + .35 * Math.sin(performance.now() * .004) : 0; if (Math.abs(w - t.hovered) > .01) { t.hovered += (w - t.hovered) * Math.min(1, dt * 14); if (Math.abs(w - t.hovered) <= .01) t.hovered = w; t.setHover(t.hovered); } }
  }
  /** Bend the beam to the spot it has found, so you can see it has taken. */
  lean(p, at) { const rig = this.game.rig; q.setFromUnitVectors(FWD, pa.copy(p.ray.origin).sub(at).normalize()); p.line.quaternion.copy(rig.getWorldQuaternion(tmpQ).invert()).multiply(q); }
  /** Bare hands have no menu button, so the watch is one: point at it with the other hand and pinch. */
  onWatch(p) { const w = this.game.wm; if (!w.visible || p.handed === 'left') return false; w.getWorldPosition(pa); const d = pa.distanceTo(p.ray.origin); return d < .9 && p.ray.distanceToPoint(pa) < .045 || d < .06; }
  /** A passing remark never stands between you and a puzzle: work something through it, and it's gone. */
  brush(p) { const s = this.game.speech; if (s?.visible && s.hit(p.ray, true)) s.visible = false; }
  press(p, btn) {
    audio.unlock(); this.brush(p); if (p.held) { if (p.keep) p.btn = btn; return !p.isMouse; } if (p.grabbed && !p.isMouse) return true; p.btn = btn;
    if (p.isHand && this.onWatch(p)) { this.game.toggleMenu(); return true; }
    if (p.panel) { p.panel.pan.press(p.panel.index); if (p.panel.index >= 0) { audio.play('click', p.dot.position, .5); p.pulse(.4, 15); } return true; }
    const t = p.hover; if (t && t.enabled) { const N = this.game.net; this.game.lastAction = performance.now(); if (t.kind === 'item') { N.act('g', t, p); t.grab(p); p.heldAt = performance.now(); p.keep = false; } else if (t.kind === 'rotary') { N.act('b', t, p); t.begin(p); } else { p.pulse(.5, 25); N.press(t, p); } return true; }
    if (btn === 'trigger' && !p.isMouse && this.game.playing) { p.aiming = true; return true; } return false;
  }
  /** Trigger and grip both pick things up, and it's easy to brush one while holding with the other. Only the one that took hold lets go, except that a pull of the other right on the spot puts the thing there. */
  release(p, lost, btn) {
    if (btn && !lost && btn !== p.btn && !(p.held && this.landing(p.held, p))) return;
    if (p.held) { if (p.isMouse && !p.dropNext && !lost) return; if (!p.isMouse && !lost && !p.keep && performance.now() - p.heldAt < (this.game.clickMs ?? 280)) { p.keep = true; if (!this.toldClick) { this.toldClick = true; this.game.toast("It's in your hand, so you can let go of the button. Point where it goes and press again.", 6); } return; } const home = p.dropNext === 'home'; p.dropNext = false; p.held.drop(p, home); } if (p.grabbed) { const t = p.grabbed, tap = !lost && t.tapped(), N = this.game.net; N.flush(); N.act('e', t, p, +tap); t.end(p, tap); } if (p.aiming) { p.aiming = false; if (!lost && p.floor) this.game.loco.teleport(p.floor); }
  }
  /** A tap on a flat screen: use what's under it, or walk there. `near` moves the aim a few pixels, because fingers are wider than keys. */
  tap(p, near) {
    const g = this.game; this.brush(p); if (p.held) return this.tapHolding(p); if (!p.panel && !p.hover && near && g.playing) this.feel(p, near); if (p.panel || p.hover) { this.press(p, 'trigger'); this.release(p); return; } if (g.playing) this.walk(p);
  }
  feel(p, near) { for (const r of [12, 22]) for (let k = 0; k < 8; k++) { near(r * Math.cos(k * Math.PI / 4), r * Math.sin(k * Math.PI / 4)); if (p.panel || p.hover) return; } near(0, 0); }
  target(p) { return this.sockets.some(s => s.enabled && (!s.item || s.swap) && s.accepts(p.held) && s.score(p.held, p) !== null); }
  /** With something in hand: tap where it goes to use it, a button or dial to work that, anywhere else to walk. It only leaves your hand if you say so; a page you've finished reading goes back with a tap. */
  tapHolding(p) {
    const g = this.game, h = p.held; let ph = null; for (const pan of g.panels) { const hit = pan.hit(p.ray); if (hit && (!ph || hit.dist < ph.dist)) ph = { ...hit, pan }; } if (ph) { if (ph.index >= 0) audio.play('click', null, .5); return ph.pan.press(ph.index); } if (!g.playing) return; const back = () => { p.dropNext = 'home'; this.release(p); }; if (this.target(p)) { p.dropNext = true; return this.release(p); }
    const page = h.page; if (page && h.raycast(p.ray, REACH) !== null) return back();
    const t = this.pick(p).thing; if (t?.enabled && t.kind !== 'item') { if (t.kind !== 'rotary') { p.hover = t; g.lastAction = performance.now(); return g.net.press(t, p); } const free = { i: 0 }; g.net.act('b', t, free); t.begin(p); g.net.act('e', t, free, 1); return t.end(p, true); }
    if (page && !g.loco.aim(p)) return back(); if (!this.walk(p) && !this.toldKeep) { this.toldKeep = true; g.toast("You're still holding that. Tap where it goes, or press Put back.", 5); }
  }
  walk(p) { const g = this.game, f = g.loco.aim(p) ?? g.loco.towards(p); if (!f) return false; g.loco.teleport(f); g.input.zoomTo = 1; g.input.zoomWas = 1; return true; }
}
