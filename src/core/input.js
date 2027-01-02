import * as THREE from 'three';
import { XRControllerModelFactory } from 'three/examples/jsm/webxr/XRControllerModelFactory.js';
import { XRHandModelFactory } from 'three/examples/jsm/webxr/XRHandModelFactory.js';

const sp = new THREE.Vector3(), sq = new THREE.Quaternion(), ss = new THREE.Vector3();
const near = new THREE.Vector3(), near2 = new THREE.Vector3();
/** One pointer per hand in VR, plus one for mouse or touch. Same interface for all of them. */
class Pointer {
  constructor(game, i) { this.game = game; this.i = i; this.ray = new THREE.Ray(); this.pos = new THREE.Vector3(); this.quat = new THREE.Quaternion(); this.active = false; this.down = false; this.held = null; this.grabbed = null; this.stick = { x: 0, y: 0 }; this.snapReady = true; }
  /** Take the tremble out of a hand without making it lag: heavy smoothing while it's nearly still, none once it's really moving. Worked out inside the player's own space, so a teleport never drags the hand behind. */
  steady(m, dt, rig) {
    m.decompose(sp, sq, ss); if (!this.lp || dt <= 0) { this.lp ??= new THREE.Vector3(); this.lq ??= new THREE.Quaternion(); this.lp.copy(sp); this.lq.copy(sq); }
    else { const v = sp.distanceTo(this.lp) / dt, w = sq.angleTo(this.lq) / dt, k = this.isHand ? .6 : 1; this.lp.lerp(sp, 1 - Math.exp(-6.3 * dt * k * (3.5 + 34 * v))); this.lq.slerp(sq, 1 - Math.exp(-6.3 * dt * k * (1.8 + 3 * w))); }
    this.pos.copy(this.lp).applyMatrix4(rig.matrixWorld); rig.getWorldQuaternion(this.quat).multiply(this.lq); this.ray.origin.copy(this.pos); this.ray.direction.set(0, 0, -1).applyQuaternion(this.quat);
  }
  pulse(v = .4, ms = 25) { const g = this.source?.gamepad; try { (g?.hapticActuators?.[0])?.pulse(v, ms); } catch { /* no haptics */ } }
}
export class Input {
  constructor(game) {
    this.game = game; const { renderer, rig } = game; this.pointers = [new Pointer(game, 0), new Pointer(game, 1)]; this.mouse = new Pointer(game, 2); this.mouse.isMouse = true;
    const cf = new XRControllerModelFactory().setPath('./profiles'); const hf = new XRHandModelFactory().setPath('./profiles/generic-hand/');
    this.pointers.forEach((p, i) => {
      const c = p.ctrl = renderer.xr.getController(i), g = p.grip = renderer.xr.getControllerGrip(i), h = p.hand = renderer.xr.getHand(i); rig.add(c, g, h);
      const model = cf.createControllerModel(g); g.add(model); p.shown = [model]; try { const m = hf.createHandModel(h, 'mesh'); h.add(m); p.shown.push(m); } catch { /* hands are optional */ }
      const lg = new THREE.CylinderGeometry(.0011, .0017, 1, 6, 1, true); lg.rotateX(-Math.PI / 2); lg.translate(0, 0, -.5); lg.setAttribute('color', new THREE.Float32BufferAttribute(Array.from({ length: lg.attributes.position.count }, (_, k) => lg.attributes.position.getZ(k) < -.5 ? [.42, .30, .15] : [.95, .74, .42]).flat(), 3)); // a slim beam: a plain line is one dot wide and all but disappears in a headset
      p.line = new THREE.Mesh(lg, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .75, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); p.line.renderOrder = 40; p.line.frustumCulled = false; rig.add(p.line);
      c.addEventListener('connected', e => { p.source = e.data; p.active = true; p.handed = e.data.handedness; p.isHand = !!e.data.hand; p.lp = null; game.onPointer?.(p); });
      c.addEventListener('disconnected', () => { game.interact.release(p, true); p.active = false; p.down = false; p.source = null; });
      c.addEventListener('selectstart', () => game.interact.press(p, 'trigger')); c.addEventListener('selectend', () => game.interact.release(p, false, 'trigger'));
      c.addEventListener('squeezestart', () => game.interact.press(p, 'grip')); c.addEventListener('squeezeend', () => game.interact.release(p, false, 'grip'));
      this.reticle(p);
    });
    this.reticle(this.mouse); this.desktop();
  }
  reticle(p) { p.dot = new THREE.Mesh(new THREE.RingGeometry(.35, 1, 20), new THREE.MeshBasicMaterial({ color: 0xffdf9e, transparent: true, opacity: .95, depthTest: false, toneMapped: false })); p.dot.renderOrder = 70; p.dot.visible = false; this.game.scene.add(p.dot); }
  desktop() {
    const el = this.game.renderer.domElement, g = this.game; let drag = null, moved = 0, pinch = 0; const touches = new Map(); this.yaw = 0; this.pitch = 0; this.keys = new Set();
    const nd = (e, v = this.ndc ??= new THREE.Vector2()) => v.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2);
    // two fingers (or the wheel) bring small things closer; nothing moves but the picture
    const zoom = z => { g.camera.zoom = THREE.MathUtils.clamp(z, 1, 3.2); if (g.camera.zoom < 1.04) g.camera.zoom = 1; g.camera.updateProjectionMatrix(); }; this.zoom = z => { this.zoomTo = null; zoom(z); }; this.setZoom = zoom; const span = () => { const [a, b] = [...touches.values()]; return Math.hypot(a.x - b.x, a.y - b.y); };
    // Nothing is touched until we know what the finger is doing. Still when it lifts: a tap. Moving: turn the dial it started on, or look around. A second finger: zoom.
    const m = this.mouse, at = (x, y) => { nd({ clientX: x, clientY: y }); m.active = true; this.updateMouse(); g.interact.update(0); };
    el.addEventListener('pointerdown', e => {
      if (g.renderer.xr.isPresenting) return; touches.set(e.pointerId, { x: e.clientX, y: e.clientY }); try { el.setPointerCapture(e.pointerId); } catch { /* already gone */ }
      if (touches.size === 2) { if (drag?.mode === 'use') g.interact.release(m, true); drag = null; pinch = span() / g.camera.zoom; return; } if (touches.size > 2) return; drag = { x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, mode: null, slop: e.pointerType === 'touch' ? 11 : 5 }; at(e.clientX, e.clientY);
    });
    el.addEventListener('pointermove', e => {
      const f = touches.get(e.pointerId); if (f) { f.x = e.clientX; f.y = e.clientY; } if (touches.size > 1) { if (touches.size === 2) this.zoom(span() / pinch); return; } if (!drag) return nd(e);
      if (!drag.mode) { if (Math.hypot(e.clientX - drag.sx, e.clientY - drag.sy) < drag.slop) return; at(drag.sx, drag.sy); const t = m.hover; drag.mode = !m.held && !m.panel && t?.enabled && t.kind === 'rotary' && g.interact.press(m, 'trigger') ? 'use' : 'look'; drag.x = e.clientX; drag.y = e.clientY; }
      nd(e); const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; if (drag.mode === 'look' && g.camera.zoom > 1.05 && m.held?.page) { const n = m.held.pan ??= { x: 0, y: 0 }; n.x += dx / innerWidth * 2; n.y -= dy / innerHeight * 2; } else if (drag.mode === 'look') { const k = .0038 / g.camera.zoom; this.yaw += dx * k; this.pitch = THREE.MathUtils.clamp(this.pitch + dy * k, -1.35, 1.35); }
    });
    const up = (e, lost) => {
      touches.delete(e.pointerId); if (touches.size === 1) { const [q] = touches.values(); drag = { ...q, sx: q.x, sy: q.y, mode: 'look' }; return; } if (!drag || touches.size) return; const d = drag; drag = null;
      if (d.mode === 'use') return g.interact.release(m, lost); if (d.mode || lost) return; at(d.sx, d.sy); g.interact.tap(m, e.pointerType === 'touch' ? (dx, dy) => at(d.sx + dx, d.sy + dy) : null);
    };
    el.addEventListener('pointerup', e => up(e, false)); el.addEventListener('pointercancel', e => up(e, true));
    el.addEventListener('wheel', e => { if (this.mouse.held) this.mouse.held.spin += Math.sign(e.deltaY) * .35; else if (!g.renderer.xr.isPresenting) this.zoom(g.camera.zoom * (e.deltaY < 0 ? 1.15 : 1 / 1.15)); }, { passive: true });
    addEventListener('keydown', e => { if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target?.tagName)) return; /* somebody's typing their name */ this.keys.add(e.code); if (e.code === 'KeyR' || e.code === 'KeyF') { const h = this.mouse.held; if (h) h.spinTo = (h.spinTo ?? 0) + Math.PI; } if (e.code === 'KeyM' || e.code === 'Escape') g.toggleMenu?.(); if (e.code === 'KeyH') g.hint(); if (e.code === 'Enter' && g.story.visible) g.okay(); if (e.code === 'KeyQ') this.yaw += Math.PI / 6; if (e.code === 'KeyE') this.yaw -= Math.PI / 6; });
    addEventListener('keyup', e => this.keys.delete(e.code)); this.dragging = () => !!drag;
  }
  updateMouse() { const p = this.mouse, c = this.game.camera; if (!this.ndc) return; c.updateMatrixWorld(); p.pos.setFromMatrixPosition(c.matrixWorld); const v = new THREE.Vector3(this.ndc.x, this.ndc.y, .5).unproject(c); p.ray.origin.copy(p.pos); p.ray.direction.copy(v.sub(p.pos).normalize()); c.getWorldQuaternion(p.quat); }
  update(dt) {
    const g = this.game, xr = g.renderer.xr.isPresenting;
    if (xr) {
      this.mouse.active = false; this.mouse.dot.visible = false;
      for (const p of this.pointers) {
        if (!p.active) { p.dot.visible = p.line.visible = false; continue; } const c = p.ctrl; p.tracked = c.visible; const inWay = !!p.held || (!!p.grabbed?.o && p.grabbed.o.getWorldPosition(near).distanceTo(c.getWorldPosition(near2)) < .32); p.shown.forEach(m => { m.visible = !inWay; }); c.updateWorldMatrix(true, false); p.steady(c.matrix, dt, g.rig); p.line.position.copy(p.lp); p.line.quaternion.copy(p.lq);
        const gp = p.source?.gamepad; if (gp && !p.isHand) { const a = gp.axes; const x = a.length > 2 ? a[2] : a[0] ?? 0, y = a.length > 2 ? a[3] : a[1] ?? 0; p.stick.x = Math.abs(x) > .12 ? x : 0; p.stick.y = Math.abs(y) > .12 ? y : 0; const b = gp.buttons; const ax = !!b[4]?.pressed, by = !!b[5]?.pressed; if (by && !p.by) g.toggleMenu?.(); if (ax && !p.ax) g.onPrimary?.(p); p.ax = ax; p.by = by; } else { p.stick.x = p.stick.y = 0; }
      }
    } else {
      this.mouse.active = !!this.ndc; const c = g.camera; if (this.mouse.held && !this.had) this.zoomWas = this.zoomTo ?? c.zoom; else if (!this.mouse.held && this.had) this.zoomTo = Math.min(this.zoomWas, c.zoom); this.had = this.mouse.held; // put a page down and you're looking at the room as you were before
      if (this.zoomTo) { const z = c.zoom + (this.zoomTo - c.zoom) * Math.min(1, dt * 12); if (Math.abs(z - this.zoomTo) < .02) { this.setZoom(this.zoomTo); this.zoomTo = null; } else this.setZoom(z); }
      c.rotation.set(this.pitch, this.yaw, 0, 'YXZ'); this.updateMouse();
      const k = this.keys; let f = (k.has('KeyW') || k.has('ArrowUp') ? 1 : 0) - (k.has('KeyS') || k.has('ArrowDown') ? 1 : 0), s = (k.has('KeyD') || k.has('ArrowRight') ? 1 : 0) - (k.has('KeyA') || k.has('ArrowLeft') ? 1 : 0); if ((f || s) && g.started) g.loco.slide(s, -f, dt, 1.9);
      for (const p of this.pointers) p.dot.visible = p.line.visible = false;
    }
  }
  get all() { return this.game.renderer.xr.isPresenting ? this.pointers : [this.mouse]; }
}
