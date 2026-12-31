import * as THREE from 'three';
import { canvasTex } from './ui.js';
/** What each button does, written beside the real one on the controller in your hand. Only up while the How to play page is. */
const ROWS = [['xr_standard_trigger_pressed_value', 'Trigger', 'Pick up, press, turn'], ['xr_standard_thumbstick_pressed_value', 'Stick', 'Push to move, flick to turn'], [/^[by]_button_pressed_value$/, { left: 'Y', right: 'B' }, 'Menu'], [/^[ax]_button_pressed_value$/, { left: 'X', right: 'A' }, 'Hint']]; // front to back, so the lines don't cross
const W = .15, H = .092, at = new THREE.Vector3(), q = new THREE.Quaternion(), v = new THREE.Vector3();
export class Coach {
  constructor(game) { this.game = game; this.cards = new Map(); this.on = false; }
  card(p) {
    const left = p.handed === 'left', g = new THREE.Group(), t = canvasTex(600, 368, c => { c.fillStyle = 'rgba(15,10,7,.95)'; c.beginPath(); c.roundRect(3, 3, 594, 362, 26); c.fill(); c.lineWidth = 4; c.strokeStyle = '#e8c478'; c.stroke(); ROWS.forEach(([, k, s], i) => { const y = 24 + i * 82; c.textAlign = 'left'; c.fillStyle = '#e8c478'; c.font = '700 34px Cinzel'; const n = typeof k === 'string' ? k : k[p.handed] ?? k.right; c.fillText(n, 26, y + 34); c.fillStyle = '#fff6e2'; c.font = '34px Fell'; c.fillText(s, n.length > 1 ? 26 : 84, y + (n.length > 1 ? 70 : 35)); }); });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(W, H), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false })); m.renderOrder = 62; g.add(m);
    const line = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(24), 3)), new THREE.LineBasicMaterial({ color: 0xe8c478, toneMapped: false, depthTest: false })); line.frustumCulled = false; line.renderOrder = 61; this.game.scene.add(g, line); const c = { g, line, side: left ? -1 : 1, nodes: null }; this.cards.set(p, c); return c;
  }
  show(on) { this.on = on; }
  update() {
    const g = this.game, live = this.on && g.menu.visible && g.renderer.xr.isPresenting; if (!live) this.on = false;
    for (const p of g.input.pointers) {
      let c = this.cards.get(p); if (!live || !p.active || p.isHand || !p.grip.visible) { if (c) c.g.visible = c.line.visible = false; continue; } c ??= this.card(p);
      if (!c.nodes) { const find = k => { let n = null; p.grip.traverse(o => { if (!n && (typeof k === 'string' ? o.name === k : k.test(o.name))) n = o; }); return n; }; const n = ROWS.map(r => find(r[0])); if (n.some(Boolean)) c.nodes = n; }
      g.camera.getWorldQuaternion(q); p.grip.getWorldPosition(at); c.g.quaternion.copy(q); c.g.position.copy(at).add(v.set(c.side * (.055 + W / 2), .045, 0).applyQuaternion(q)); c.g.updateMatrixWorld(true); const a = c.line.geometry.attributes.position;
      ROWS.forEach((_, i) => { const n = c.nodes?.[i]; v.set(-c.side * W / 2, H / 2 - H * (.12 + i * .223), 0).applyMatrix4(c.g.matrixWorld); a.setXYZ(i * 2, v.x, v.y, v.z); if (n) n.getWorldPosition(v); a.setXYZ(i * 2 + 1, v.x, v.y, v.z); }); a.needsUpdate = true; c.g.visible = c.line.visible = true;
    }
  }
}
