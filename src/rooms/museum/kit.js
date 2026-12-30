import * as THREE from 'three';
import { Thing } from '../../core/interact.js';
import { canvasTex, wrap, line } from '../../core/ui.js';
import { mat } from '../../core/props.js';
export { V, E, placer, list, force } from '../temple/kit.js'; export { glowSprite, sparks } from '../wizard/kit.js'; export { canvasTex, line };
export const cin = (g, t, x, y, s, col, max, align = 'center', f = 'Cinzel') => { g.textAlign = align; g.textBaseline = 'alphabetic'; if (col) g.fillStyle = col; do g.font = `700 ${s--}px ${f}`; while (max && g.measureText(t).width > max && s > 10); g.fillText(t, x, y); };
export const fell = (g, t, x, y, s, col, max, lh = s * 1.12) => { g.textAlign = 'center'; g.fillStyle = col; g.font = `${s}px Fell`; return wrap(g, t, x, y, max, lh); };
export const plane = (w, h, tex, opt = {}) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex, roughness: .7, ...opt }));
/** Pictures and signs that must always read clearly are lit by themselves. */
export const lit = (w, h, tex, k = .92, opt = {}) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, ...opt })); m.material.color.setScalar(k); return m; };
/** A printed museum card, cream with a thin brown line. */
export const cardArt = (g, w, h) => { g.fillStyle = '#efe4c8'; g.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(120,84,40,${Math.random() * .035})`; g.fillRect(Math.random() * w, Math.random() * h, 40 * Math.random(), 2); } g.strokeStyle = '#8a6230'; g.lineWidth = Math.max(3, w * .005); g.strokeRect(w * .022, w * .022, w * .956, h - w * .044); g.lineWidth = Math.max(1.5, w * .002); g.strokeRect(w * .032, w * .032, w * .936, h - w * .064); };
export const brassArt = (g, w, h) => { const q = g.createLinearGradient(0, 0, w, h); q.addColorStop(0, '#d9ae5a'); q.addColorStop(.5, '#f0cf86'); q.addColorStop(1, '#b98a3a'); g.fillStyle = q; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(70,40,10,.6)'; g.lineWidth = w * .008; g.strokeRect(w * .025, w * .025, w * .95, h - w * .05); };
export function tap(T, parent, x, y, w, h, onPress, { col = 0xffe6b0, z = .004, pad = .004, depth = .02, op = .28, round = false } = {}) {
  const o = new THREE.Group(); o.position.set(x, y, z); parent.add(o); const hl = new THREE.Mesh(round ? new THREE.CircleGeometry(w / 2, 32) : new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); hl.visible = false; hl.renderOrder = 2; o.add(hl); o.updateWorldMatrix(true, true);
  const th = new Thing(T.game, o, { pad, bounds: new THREE.Box3(new THREE.Vector3(-w / 2, -h / 2, -depth), new THREE.Vector3(w / 2, h / 2, depth)), onPress }); th.setHover = v => { hl.visible = v > .04; hl.material.opacity = v * op; }; return th;
}
const RED = '#a23a22', BLUE = '#24548a', OCH = '#cf9636', GRN = '#3c7050', INK = '#2e1c12';
/** The ten signs of the tomb, in a box of side s. */
export function glyph(g, k, x, y, s, line = INK) {
  g.save(); g.translate(x, y); g.scale(s, s); g.lineCap = g.lineJoin = 'round'; const w = .075, P = (...q) => { g.beginPath(); q.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a, b)); }; const L = (c, lw, ...q) => { P(...q); g.strokeStyle = c; g.lineWidth = lw; g.stroke(); }, F = (c, ...q) => { P(...q); g.closePath(); g.fillStyle = c; g.fill(); }, C = (c, a, b, r, r2 = r) => { g.beginPath(); g.ellipse(a, b, r, r2, 0, 0, 7); g.fillStyle = c; g.fill(); };
  if (k === 0) { g.strokeStyle = line; g.lineWidth = w; g.beginPath(); g.moveTo(.06, .44); g.quadraticCurveTo(.5, .06, .94, .42); g.quadraticCurveTo(.5, .74, .06, .44); g.stroke(); C(BLUE, .5, .41, .13); C(line, .5, .41, .05); L(line, w, [.10, .20], [.50, .08], [.90, .20]); L(line, w, [.42, .60], [.38, .92], [.24, .86]); L(line, w, [.62, .58], [.86, .84]); }
  else if (k === 1) { g.beginPath(); g.ellipse(.5, .26, .16, .21, 0, 0, 7); g.strokeStyle = RED; g.lineWidth = w * 1.3; g.stroke(); L(RED, w * 1.6, [.5, .48], [.5, .95]); L(RED, w * 1.6, [.20, .56], [.80, .56]); }
  else if (k === 2) [-.24, 0, .24].forEach(q => L(BLUE, w, ...Array.from({ length: 9 }, (_, i) => [.06 + i * .11, .5 + q + (i % 2 ? .08 : -.08)])));
  else if (k === 3) { g.beginPath(); g.moveTo(.5, .04); g.quadraticCurveTo(.86, .22, .62, .95); g.lineTo(.42, .95); g.quadraticCurveTo(.20, .30, .5, .04); g.fillStyle = GRN; g.fill(); L('#dfe8c8', w * .5, [.52, .18], [.52, .95]); }
  else if (k === 4) { C(RED, .5, .5, .34); C(OCH, .5, .5, .12); }
  else if (k === 5) { F(BLUE, [.12, .40], [.30, .20], [.46, .24], [.60, .42], [.97, .78], [.62, .74], [.42, .72], [.26, .56]); C(BLUE, .30, .22, .13); F(OCH, [.19, .18], [.02, .27], [.20, .30]); C('#fff', .28, .19, .03); L(line, w * .8, [.44, .72], [.44, .94], [.34, .94]); L(line, w * .8, [.56, .74], [.56, .94], [.46, .94]); }
  else if (k === 6) { C(GRN, .5, .62, .25, .30); C(line, .5, .26, .16, .13); L(line, w * .6, [.5, .38], [.5, .90]); for (const q of [-1, 1]) for (const z of [.48, .66, .84]) L(line, w * .9, [.5 + q * .23, z], [.5 + q * .42, z - .08], [.5 + q * .42, z - .20]); }
  else if (k === 7) { L(GRN, w * 1.7, [.06, .82], [.20, .62], [.36, .82], [.52, .62], [.68, .80], [.80, .56], [.74, .28]); C(GRN, .74, .22, .13, .11); C('#fff', .78, .20, .025); L(RED, w * .5, [.86, .24], [.97, .22]); }
  else if (k === 8) { F(OCH, [.5, .12], [.95, .88], [.05, .88]); F('#96682a', [.5, .12], [.95, .88], [.62, .88]); }
  else { g.beginPath(); g.moveTo(.06, .30); g.quadraticCurveTo(.5, -.04, .94, .30); g.lineTo(.5, .60); g.closePath(); g.fillStyle = RED; g.fill(); F(OCH, [.5, .58], [.24, .20], [.38, .12]); F(OCH, [.5, .58], [.76, .20], [.62, .12]); L(GRN, w * 1.3, [.5, .58], [.5, .96]); }
  g.restore();
}
/** Painted limestone. */
export const lime = (g, w, h, tone = '#d9bd8c') => { g.fillStyle = tone; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { g.fillStyle = Math.random() < .5 ? 'rgba(110,74,34,.06)' : 'rgba(255,240,206,.08)'; const s = 4 + Math.random() * w * .03; g.beginPath(); g.ellipse(Math.random() * w, Math.random() * h, s, s * .5, Math.random() * 3, 0, 7); g.fill(); } };
export const bands = (g, w, h) => { [['#a23a22', .014], ['#efe0b8', .024], ['#24548a', .033]].forEach(([c, k]) => { g.strokeStyle = c; g.lineWidth = w * .0085; g.strokeRect(w * k, w * k, w - 2 * w * k, h - 2 * w * k); }); };
/** A moonstone: milky blue, cut in facets. */
export function moonstone(r = .034) { const o = new THREE.Group(); const m = mat(0xbcd2ee, .10, .0, { flatShading: true, emissive: new THREE.Color(0x3c5f9c), emissiveIntensity: .55 }); const P = [[0, -.72], [.62, -.28], [1, .06], [.84, .34], [.52, .50], [0, .50]].map(q => new THREE.Vector2(q[0] * r, q[1] * r)); const a = new THREE.Mesh(new THREE.LatheGeometry(P, 12).toNonIndexed(), m); a.geometry.computeVertexNormals(); a.position.y = .72 * r; o.add(a); o.userData = { m }; return o; }
export const seg = (a, b, r, m) => { const d = b.clone().sub(a), o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 1, 8), m); o.position.copy(a).addScaledVector(d, .5); o.scale.y = d.length(); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); return o; };
/** Something you slide about on a flat board: hold and move, or just tap it. at() is in the board's own x and y. */
export class Slide extends Thing {
  constructor(game, o, board, opt = {}) { super(game, o, { kind: 'rotary', slack: .02, ...opt }); this.board = board; }
  at(p) { const M = this.board.matrixWorld, i = M.clone().invert(), r = p.ray.clone().applyMatrix4(i); const t = -r.origin.z / r.direction.z; if (!(t > 0)) { const q = p.pos.clone().applyMatrix4(i); return Math.abs(q.z) < .3 ? q : null; } return r.origin.addScaledVector(r.direction, t); }
  begin(p) { p.grabbed = this; this.by = p; this.moved = false; this.p0 = this.at(p); this.off = this.grip && this.p0 ? this.o.position.clone().sub(this.p0).setZ(0) : null; this.onStart?.(p); }
  drag(p) { const q = this.at(p); if (!q || !this.p0) return; if (!this.moved && Math.hypot(q.x - this.p0.x, q.y - this.p0.y) > this.slack) this.moved = true; if (this.moved) { if (this.off) { q.add(this.off); this.off.multiplyScalar(.96); } this.game.net.slide(this, p, q); this.onMove?.(q, p); } }
  tapped() { return !this.moved; }
  end(p, tap = this.tapped()) { p.grabbed = null; this.by = null; if (tap) this.onTap?.(p); else this.onEnd?.(p); }
}
