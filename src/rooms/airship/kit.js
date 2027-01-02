import * as THREE from 'three';
import { canvasTex } from '../../core/ui.js';
import { mat, hoverable, fuse, cyl, box } from '../../core/props.js';
import { lit, cin, tap } from '../train/kit.js';
import { say } from '../pharaoh/kit.js';
export { V, E, placer, force, glowSprite, sparks, tap, lit, cin, canvasTex, NUM, ORD } from '../train/kit.js'; export { say, range, big, and } from '../pharaoh/kit.js'; export { many, ease } from '../giant/kit.js'; export { SYM, HUES } from '../samurai/kit.js'; export { mat, hoverable, fuse, cyl, box };
export const INK = '#1f2d36', TEAL = '#12404b', CORAL = '#bf4128', GOLD = '#eabf68', CREAM = '#f8eed4', GREEN = '#1f7a52', LIME = '#8ff0a8';
export const brass = () => mat(0xd9a248, .28, 1), walnut = () => mat(0x3a1c0e, .35), dark = () => mat(0x14333c, .3);
/** Cream card with a coral line and round corners cut in, the airline's own style. */
export function paper(c, w, h, tone = CREAM) {
  c.fillStyle = tone; c.fillRect(0, 0, w, h); for (let i = 0; i < Math.min(260, w * h / 7000); i++) { c.fillStyle = i % 2 ? 'rgba(140,104,54,.05)' : 'rgba(255,255,255,.22)'; c.fillRect(Math.random() * w, Math.random() * h, 20 + 60 * Math.random(), 2); }
  const m = Math.max(9, Math.min(26, Math.min(w, h) * .034)), r = m * 1.8; c.strokeStyle = CORAL; c.lineWidth = m * .30; c.beginPath(); c.moveTo(m + r, m); c.lineTo(w - m - r, m); c.arc(w - m, m, r, Math.PI, Math.PI / 2, true); c.lineTo(w - m, h - m - r); c.arc(w - m, h - m, r, -Math.PI / 2, Math.PI, true); c.lineTo(m + r, h - m); c.arc(m, h - m, r, 0, -Math.PI / 2, true); c.lineTo(m, m + r); c.arc(m, m, r, Math.PI / 2, 0, true); c.closePath(); c.stroke();
}
/** Deep teal enamel with a gold line and a little star in each corner. */
export function enamel(c, w, h, tone = TEAL) {
  c.fillStyle = tone; c.fillRect(0, 0, w, h); const q = c.createLinearGradient(0, 0, w * .4, h); q.addColorStop(0, 'rgba(190,240,255,.10)'); q.addColorStop(1, 'rgba(0,10,20,.20)'); c.fillStyle = q; c.fillRect(0, 0, w, h); const m = Math.max(10, Math.min(26, Math.min(w, h) * .024)); c.strokeStyle = GOLD; c.lineWidth = m * .34; c.strokeRect(m, m, w - 2 * m, h - 2 * m); c.lineWidth = m * .14; c.strokeRect(m * 1.8, m * 1.8, w - 3.6 * m, h - 3.6 * m);
  for (const [x, y] of [[m * 1.8, m * 1.8], [w - m * 1.8, m * 1.8], [m * 1.8, h - m * 1.8], [w - m * 1.8, h - m * 1.8]]) { c.fillStyle = GOLD; c.beginPath(); for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8, r = i % 4 === 0 ? m * 1.5 : i % 2 ? m * .42 : m * .85; c.lineTo(x + r * Math.sin(a), y - r * Math.cos(a)); } c.closePath(); c.fill(); }
}
/** A sign in a brass-edged walnut frame, w by h metres. */
export function sign(w, h, draw, { px = 1800, k = .96 } = {}) { const t = canvasTex(Math.round(w * px), Math.round(h * px), draw), m = lit(w, h, t, k), b = box(w + .028, h + .028, .016, walnut()), e = box(w + .010, h + .010, .0155, brass()); b.position.z = -.0092; e.position.z = -.00825; /* the brass stays inside the wood at the back */ m.add(b, e); m.tex = t; return m; }
/** Two thin legs so a sign can stand on a table. */
export function legs(o, w, h, drop) { for (const s of [-1, 1]) { const c = cyl(.009, drop + h * .6, brass(), .009, 12); c.position.set(s * w * .36, -h / 2 - drop / 2 + h * .30, -.026); const f = cyl(.026, .010, brass(), .022, 20); f.position.set(s * w * .36, -h / 2 - drop + .005, -.026); o.add(c, f); } return o; }
const ARROW = { '<': -1, '>': 1 };
/** An enamel button with a brass edge. '+', '-', '<' and '>' are drawn rather than written. */
export function plate(T, parent, x, y, w, h, text, onPress, { z = 0, col = CORAL, ink = '#fff6dd', px = 1900 } = {}) {
  const b = box(w + .014, h + .014, .018, brass()), f = lit(w, h, canvasTex(Math.round(w * px), Math.round(h * px), (c, a, d) => {
    c.fillStyle = col; c.fillRect(0, 0, a, d); const q = c.createLinearGradient(0, 0, 0, d); q.addColorStop(0, 'rgba(255,255,255,.22)'); q.addColorStop(.5, 'rgba(255,255,255,0)'); q.addColorStop(1, 'rgba(0,0,0,.20)'); c.fillStyle = q; c.fillRect(0, 0, a, d); c.strokeStyle = 'rgba(255,232,170,.65)'; c.lineWidth = 5; c.strokeRect(11, 11, a - 22, d - 22); c.fillStyle = ink;
    if (ARROW[text]) { const s = ARROW[text], k = Math.min(a, d) * .30; c.beginPath(); c.moveTo(a / 2 + s * k, d / 2); c.lineTo(a / 2 - s * k * .75, d / 2 - k); c.lineTo(a / 2 - s * k * .75, d / 2 + k); c.closePath(); c.fill(); } else if (text === '+' || text === '-') { const k = Math.min(a, d); c.fillRect(a / 2 - k * .28, d * .43, k * .56, d * .14); if (text === '+') c.fillRect(a / 2 - k * .07, d / 2 - k * .28, k * .14, k * .56); } else cin(c, text, a / 2, d * .67, d * .50, ink, a * .84);
  }), .98); b.position.set(x, y, z - .0095); f.position.set(x, y, z + .0006); parent.add(b, f); return tap(T, parent, x, y, w, h, onPress, { z: z + .004, op: .42 });
}
/** What's still to do in a room, pinned up in a frame. */
export function steps(T, title, L) { const m = sign(.90, 1.10, (c, a, b) => { paper(c, a, b); c.fillStyle = TEAL; c.fillRect(a * .07, b * .060, a * .86, b * .195); cin(c, 'TO DO IN', a / 2, b * .122, b * .044, GOLD, a * .7); cin(c, title, a / 2, b * .218, b * .080, '#fff6dd', a * .80); L.forEach(([id, s], i) => { const y = b * (.385 + i * .20), done = T.solved.has(id), k = b * .070; c.strokeStyle = TEAL; c.lineWidth = k * .10; c.strokeRect(a * .11, y - k * .84, k, k); if (done) { c.strokeStyle = GREEN; c.lineWidth = k * .22; c.beginPath(); c.moveTo(a * .11 + k * .18, y - k * .38); c.lineTo(a * .11 + k * .42, y - k * .06); c.lineTo(a * .11 + k * 1.05, y - k * .96); c.stroke(); } c.textAlign = 'left'; c.fillStyle = done ? GREEN : INK; const W = s.split('|'); let q = b * .066; do c.font = `${q--}px Fell`; while (W.some(w => c.measureText(w).width > a * .84 - k * 1.5)); W.forEach((w, j) => c.fillText(w, a * .11 + k * 1.5, y + j * b * .072)); }); }, { px: 1600, k: .97 }); T.texts.push(m.tex); return m; }
