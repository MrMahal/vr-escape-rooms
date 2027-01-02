import * as THREE from 'three';
import { canvasTex } from '../../core/ui.js';
import { still, settle, mat, hoverable, fuse, cyl, box } from '../../core/props.js';
import { lit, cin, tap } from '../train/kit.js';
import { blend, shiny } from '../candy/kit.js';
export { V, E, placer, force, glowSprite, sparks, tap, lit, cin, canvasTex, NUM } from '../train/kit.js'; export { say, range, big, and } from '../pharaoh/kit.js'; export { ease } from '../../core/theme.js'; export { still, settle, mat, hoverable, fuse, cyl, box, blend, shiny }; export { crowd } from '../atlantis/kit.js'; export { glowTex, portrait } from '../sleuth/kit.js';
export const ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'];
export const PLUM = '#3c1230', NIGHT = '#151b45', RED = '#a3202e', TEAL = '#125257', CREAM = '#fdf1d8', INK = '#2a161c', GOLD = '#f5c869', LIME = '#b9f39c', BAD = '#ff9c86', PAPER = '#f6e6c2', SKY = '#a9d8ff';
export const gold = () => mat(0xe0a548, .26, 1), wood = () => mat(0x46201a, .42), velvet = () => mat(0x7a0f1e, .9);
export function star(c, x, y, r, col, n = 5, k = .42, a0 = -Math.PI / 2) { c.fillStyle = col; c.beginPath(); for (let i = 0; i < n * 2; i++) { const a = a0 + Math.PI * i / n, q = i % 2 ? r * k : r; c.lineTo(x + q * Math.cos(a), y + q * Math.sin(a)); } c.fill(); }
/** The theatre's boards: plum velvet under a soft light, a double gold line, and a star in each corner. */
export function board(c, w, h, { tone = PLUM, edge = true } = {}) {
  c.fillStyle = tone; c.fillRect(0, 0, w, h); const k = Math.min(w, h), q = c.createRadialGradient(w / 2, h * .40, k * .08, w / 2, h / 2, Math.max(w, h) * .70); q.addColorStop(0, 'rgba(255,170,210,.17)'); q.addColorStop(1, 'rgba(10,0,12,.44)'); c.fillStyle = q; c.fillRect(0, 0, w, h); if (!edge) return;
  const m = Math.max(14, Math.min(34, k * .026)); c.strokeStyle = GOLD; c.lineWidth = m * .30; c.strokeRect(m, m, w - 2 * m, h - 2 * m); c.lineWidth = m * .11; c.strokeRect(m * 1.62, m * 1.62, w - 3.24 * m, h - 3.24 * m);
  for (const [x, y] of [[m * 1.3, m * 1.3], [w - m * 1.3, m * 1.3], [m * 1.3, h - m * 1.3], [w - m * 1.3, h - m * 1.3]]) { c.fillStyle = tone; c.beginPath(); c.arc(x, y, m * 1.25, 0, 7); c.fill(); star(c, x, y, m * 1.05, GOLD); }
}
/** Old playbill paper. */
export function playbill(c, w, h, { col = RED } = {}) { c.fillStyle = PAPER; c.fillRect(0, 0, w, h); const q = c.createRadialGradient(w / 2, h / 2, Math.min(w, h) * .35, w / 2, h / 2, Math.max(w, h) * .72); q.addColorStop(0, 'rgba(160,110,50,0)'); q.addColorStop(1, 'rgba(150,96,40,.32)'); c.fillStyle = q; c.fillRect(0, 0, w, h); const m = Math.max(9, Math.min(26, Math.min(w, h) * .030)); c.strokeStyle = col; c.lineWidth = m * .42; c.strokeRect(m, m, w - 2 * m, h - 2 * m); c.lineWidth = m * .12; c.strokeRect(m * 1.6, m * 1.6, w - 3.2 * m, h - 3.2 * m); }
/** A picture in a gilt frame. */
/** deep: how far the board stands off the wall, for one that has to clear a rail. */
export function sign(w, h, draw, { px = 1800, k = .97, deep = 0, rim = 0x46201a } = {}) { const t = canvasTex(Math.round(w * px), Math.round(h * px), draw), m = lit(w, h, t, k), g = new THREE.Group(), b = box(w + .056, h + .056, .020 + deep, gold()), l = box(w + .018, h + .018, .0205, mat(rim, .42)); b.position.z = -.0130 - deep / 2; l.position.z = -.01165; g.add(b, l); m.add(fuse(g, true)); m.tex = t; return m; }
/** Two turned gold legs so a sign can stand on something. */
export function legs(o, w, h, drop) { const g = new THREE.Group(), m = gold(); for (const s of [-1, 1]) { const L = drop + h * .6, a = cyl(.0085, L, m, .0085, 14); a.position.set(s * w * .36, -h / 2 - drop + L / 2, -.032); g.add(a); const f = cyl(.034, .012, m, .026, 22); f.position.set(s * w * .36, -h / 2 - drop + .006, -.032); g.add(f); } o.add(fuse(g, true)); return o; }
const ARROW = { '<': Math.PI, '>': 0, '^': -Math.PI / 2, v: Math.PI / 2 };
export function arrow(c, x, y, k, a, col) { c.save(); c.translate(x, y); c.rotate(a); c.fillStyle = col; c.beginPath(); c.moveTo(k, 0); c.lineTo(-k * .75, -k); c.lineTo(-k * .75, k); c.closePath(); c.fill(); c.restore(); }
/** An enamel button with a gold edge. */
export function plate(T, parent, x, y, w, h, text, onPress, { z = 0, col = RED, ink = '#fff4dc', px = 1900 } = {}) {
  const b = box(w + .014, h + .014, .018, gold()), f = lit(w, h, canvasTex(Math.round(w * px), Math.round(h * px), (c, a, d) => { c.fillStyle = col; c.fillRect(0, 0, a, d); const q = c.createLinearGradient(0, 0, 0, d); q.addColorStop(0, 'rgba(255,255,255,.28)'); q.addColorStop(.45, 'rgba(255,255,255,0)'); q.addColorStop(1, 'rgba(0,0,0,.24)'); c.fillStyle = q; c.fillRect(0, 0, a, d); c.strokeStyle = 'rgba(245,200,105,.8)'; c.lineWidth = 5; c.strokeRect(11, 11, a - 22, d - 22); if (text in ARROW) arrow(c, a / 2, d / 2, Math.min(a, d) * .32, ARROW[text], ink); else cin(c, text, a / 2, d * .66, d * .46, ink, a * .84); }), .98);
  b.position.set(x, y, z - .0095); f.position.set(x, y, z + .0006); still(b); parent.add(b, f); return tap(T, parent, x, y, w, h, onPress, { z: z + .004, op: .42 });
}
/** What's still to do in a room, as tonight's programme. */
export function steps(T, title, L) { const m = sign(.90, 1.10, (c, a, b) => { playbill(c, a, b); cin(c, "TONIGHT'S PROGRAMME", a / 2, b * .125, b * .046, TEAL, a * .8); cin(c, title, a / 2, b * .215, b * .070, RED, a * .82); star(c, a * .5, b * .275, b * .018, '#b8862e'); L.forEach(([id, s], i) => { const y = b * (.395 + i * .20), done = T.solved.has(id), k = b * .070; c.strokeStyle = INK; c.lineWidth = k * .10; c.strokeRect(a * .11, y - k * .84, k, k); if (done) { c.strokeStyle = '#1f7a4a'; c.lineWidth = k * .22; c.beginPath(); c.moveTo(a * .11 + k * .18, y - k * .38); c.lineTo(a * .11 + k * .42, y - k * .06); c.lineTo(a * .11 + k * 1.05, y - k * .96); c.stroke(); } c.textAlign = 'left'; c.fillStyle = done ? '#1f6a44' : INK; const W = s.split('|'); let q = b * .066; do c.font = `${q--}px Fell`; while (W.some(w => c.measureText(w).width > a * .84 - k * 1.5)); W.forEach((w, j) => c.fillText(w, a * .11 + k * 1.5, y + j * b * .072)); }); }); T.texts.push(m.tex); return m; }
/** A table-top board that leans towards you, held up by two legs at the back. */
export function tray(T, at, name, FW, FH, draw, { lean = .36, up = .178, px = 1700, rim = 0x46201a } = {}) { const wood = () => mat(rim, .42);
  const o = new THREE.Group(), face = new THREE.Group(); at(o, name, 0, 0, 0, .030); face.rotation.x = -Math.PI / 2 + lean; face.position.set(0, up, .010); o.add(face); const b = box(FW + .050, FH + .050, .030, wood()); b.position.z = -.0165; face.add(still(b)); const q = new THREE.Group(); for (const s of [-1, 1]) { const p = box(.045, up + FH / 2 * Math.sin(lean) - Math.max(.045, .1025 * Math.tan(lean) + .010), .045, wood()); p.position.set(s * (FW / 2 - .12), p.geometry.parameters.height / 2, -FH / 2 * Math.cos(lean) + .080); q.add(p); const f = box(.045, Math.max(.012, up - FH / 2 * Math.sin(lean) + .0 - .020), .045, wood()); f.position.set(s * (FW / 2 - .12), f.geometry.parameters.height / 2, FH / 2 * Math.cos(lean) - .060); q.add(f); } still(...q.children); o.add(q);
  const tex = canvasTex(Math.round(FW * px), Math.round(FH * px), (c, w, h) => { const u = w / FW; draw(c, u, x => w / 2 + x * u, y => h / 2 - y * u, w, h); }); T.texts.push(tex); face.add(lit(FW, FH, tex, .97)); face.updateWorldMatrix(true, true); return { o, face, tex };
}

// ---- the signs on the cards: the four suits, a star and a moon, each with a colour of its own
export const MARK = ['heart', 'spade', 'star', 'club', 'moon', 'diamond'], TINT = ['#d3263a', '#2b2f5e', '#c98a12', '#1f7a44', '#2f6fc0', '#c2541c'], SUIT = ['spades', 'hearts', 'clubs', 'diamonds'];
export function mark(c, k, x, y, r, col = TINT[k]) {
  c.save(); c.translate(x, y); c.scale(r, r); c.fillStyle = col; const heart = (s, dy) => { c.beginPath(); for (let i = 0; i <= 60; i++) { const t = i / 60 * Math.PI * 2; c.lineTo(.92 * Math.sin(t) ** 3, s * (-(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 15.5 - .10) + dy); } c.fill(); }, stem = () => { c.beginPath(); c.moveTo(-.06, .1); c.lineTo(.06, .1); c.lineTo(.10, .72); c.lineTo(.34, .98); c.lineTo(-.34, .98); c.lineTo(-.10, .72); c.fill(); };
  if (k === 0) heart(1, 0); else if (k === 1) { heart(-.86, -.14); stem(); } else if (k === 2) { c.restore(); star(c, x, y, r * 1.05, col); return; } else if (k === 3) { for (const [a, b] of [[0, -.55], [-.46, .18], [.46, .18]]) { c.beginPath(); c.arc(a, b, .42, 0, 7); c.fill(); } c.fillRect(-.2, -.25, .4, .5); stem(); } else if (k === 4) { c.beginPath(); c.arc(0, 0, .92, .62, Math.PI * 2 - .95 + .33); c.arc(.36, -.14, .72, Math.PI * 2 - 1.05, .85, true); c.closePath(); c.fill(); } else { c.beginPath(); c.moveTo(0, -1); c.lineTo(.74, 0); c.lineTo(0, 1); c.lineTo(-.74, 0); c.closePath(); c.fill(); } c.restore();
}
/** A playing card with its middle at x, y. Suits are 0 spades, 1 hearts, 2 clubs, 3 diamonds; v counts from nought. */
export function card(c, x, y, w, v, suit, { face = true } = {}) {
  const h = w * 1.42, col = suit % 2 ? '#c01f32' : '#231f30', k = [1, 0, 3, 5][suit]; c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.roundRect(x - w / 2 + w * .03, y - h / 2 + w * .04, w, h, w * .09); c.fill(); c.fillStyle = face ? '#fffaf0' : '#8f1526'; c.beginPath(); c.roundRect(x - w / 2, y - h / 2, w, h, w * .09); c.fill(); c.strokeStyle = 'rgba(70,40,20,.45)'; c.lineWidth = w * .012; c.stroke();
  if (!face) { c.strokeStyle = '#f0cc88'; c.lineWidth = w * .025; c.beginPath(); c.roundRect(x - w * .41, y - h / 2 + w * .09, w * .82, h - w * .18, w * .05); c.stroke(); star(c, x, y, w * .24, '#f0cc88'); return; }
  cin(c, v ? String(v + 1) : 'A', x - w * .27, y - h * .215, w * .42, col, w * .44); mark(c, k, x + w * .06, y + h * .14, w * .30, col);
}

/** Lots of little pictures off one sheet, drawn in one go, each of which can move and change size. */
export function quads(n, tex, { rough = .6, glow = 0 } = {}) {
  const g = new THREE.BufferGeometry(), P = new Float32Array(n * 12), U = new Float32Array(n * 8), N = new Float32Array(n * 12), I = []; for (let i = 0; i < n; i++) { I.push(i * 4, i * 4 + 1, i * 4 + 2, i * 4, i * 4 + 2, i * 4 + 3); for (let k = 0; k < 4; k++) N[i * 12 + k * 3 + 2] = 1; } g.setIndex(I); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3));
  const m = new THREE.MeshStandardMaterial({ map: tex, roughness: rough, transparent: true, alphaTest: .02, depthWrite: false }); if (glow) { m.emissive.set(0xffffff); m.emissiveMap = tex; m.emissiveIntensity = glow; } const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 1;
  o.put = (i, x, y, z, w, h, a = 0) => { const c = Math.cos(a) / 2, s = Math.sin(a) / 2; [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([p, q], k) => { P[i * 12 + k * 3] = x + p * w * c - q * h * s; P[i * 12 + k * 3 + 1] = y + p * w * s + q * h * c; P[i * 12 + k * 3 + 2] = z; }); g.attributes.position.needsUpdate = true; };
  o.cell = (i, u0, v0, u1, v1) => { [[u0, v0], [u1, v0], [u1, v1], [u0, v1]].forEach(([p, q], k) => { U[i * 8 + k * 2] = p; U[i * 8 + k * 2 + 1] = q; }); g.attributes.uv.needsUpdate = true; }; return o;
}
/** A hundred small bulbs in a row round a sign: one draw for the lot. They chase each other when `go` is above nought. */
export function bulbs(T, w, h, every, r = .0105) {
  const L = [], nx = Math.round(w / every), ny = Math.round(h / every); for (let i = 0; i < nx; i++) L.push([-w / 2 + w * i / nx, h / 2]); for (let i = 0; i < ny; i++) L.push([w / 2, h / 2 - h * i / ny]); for (let i = 0; i < nx; i++) L.push([w / 2 - w * i / nx, -h / 2]); for (let i = 0; i < ny; i++) L.push([-w / 2, -h / 2 + h * i / ny]);
  const m = new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: true }), o = new THREE.InstancedMesh(new THREE.SphereGeometry(r, 10, 8), m, L.length), q = new THREE.Matrix4(), c = new THREE.Color(); L.forEach(([x, y], i) => { o.setMatrixAt(i, q.makeTranslation(x, y, 0)); o.setColorAt(i, c.setRGB(1, .80, .48)); }); o.instanceMatrix.needsUpdate = true; o.computeBoundingSphere(); o.go = 0; let was = -1;
  T.onTick((dt, t) => { const k = Math.floor(t * 3); if (k === was) return; was = k; for (let i = 0; i < L.length; i++) { const on = o.go ? (i + k) % 3 !== 0 : (i * 7 + (k >> 3)) % 23 !== 0; o.setColorAt(i, on ? c.setRGB(1.25, 1.0, .62) : c.setRGB(.42, .24, .10)); } o.instanceColor.needsUpdate = true; }); return o;
}
