import * as THREE from 'three';
import { canvasTex } from '../../core/ui.js';
export const V = (x, y, z) => new THREE.Vector3(x, y, z); export const E = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z));
/** Places things at the marks left in the art. `yaw` turns the thing from the way the mark faces. */
export const placer = (S, view) => (o, n, yaw = 0, dx = 0, dy = 0, dz = 0) => { const k = S.get(n), q = k.getWorldQuaternion(new THREE.Quaternion()).multiply(E(0, yaw, 0)); o.quaternion.copy(q); o.position.copy(S.pos(n)).add(V(dx, dy, dz).applyQuaternion(q)); view.add(o); o.updateMatrixWorld(true); return o; };
/** Letters cut into stone, with a worn pale halo so they read from across the room. */
/** Words over a door: gold letters let into a dark band, so they read from right across the room. */
export const inlay = (g, w, h, ...lines) => { const m = h * .05; g.fillStyle = 'rgba(24,16,10,.86)'; g.beginPath(); g.roundRect(m, m, w - 2 * m, h - 2 * m, h * .10); g.fill(); g.strokeStyle = '#c9973f'; g.lineWidth = h * .022; g.beginPath(); g.roundRect(m * 1.9, m * 1.9, w - 3.8 * m, h - 3.8 * m, h * .07); g.stroke(); let s = h * (lines.length > 1 ? .37 : .56); g.textAlign = 'center'; const fits = () => { g.font = `700 ${s}px Cinzel`; return lines.every(l => g.measureText(l).width < w * .90); }; while (!fits() && s > 10) s -= 1; g.fillStyle = '#ffd989'; lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + s * .35 + (i - (lines.length - 1) / 2) * s * 1.06)); };
export const cut = (g, text, x, y, size, max) => { g.textAlign = 'center'; g.font = `700 ${size}px Cinzel`; while (max && g.measureText(text).width > max && size > 10) g.font = `700 ${--size}px Cinzel`; g.save(); g.shadowColor = 'rgba(255,226,170,.85)'; g.shadowBlur = size * .34; g.fillStyle = 'rgba(255,226,170,.28)'; g.fillText(text, x, y); g.fillText(text, x, y); g.restore(); g.fillStyle = 'rgba(255,236,190,.45)'; g.fillText(text, x + size * .035, y + size * .035); g.fillStyle = 'rgba(20,11,5,.95)'; g.fillText(text, x, y); };
/** Dark letters for smooth pale stone, a touch heavier than the font. */
export const inkOn = g => { g.fillStyle = 'rgba(20,11,5,.97)'; g.strokeStyle = 'rgba(20,11,5,.97)'; g.lineJoin = 'round'; };
export const ink = (g, text, x, y, size, max) => { g.textAlign = 'center'; g.font = `700 ${size}px Cinzel`; while (max && g.measureText(text).width > max && size > 10) g.font = `700 ${--size}px Cinzel`; inkOn(g); g.lineWidth = size * .035; g.strokeText(text, x, y); g.fillText(text, x, y); };
/** A stone slab face with a painted border, for the mosaic and tablets. */
export const stoneTex = (w, h, draw, tone = [176, 150, 104]) => canvasTex(w, h, g => { g.fillStyle = `rgb(${tone})`; g.fillRect(0, 0, w, h); for (let i = 0; i < w * h / 260; i++) { const v = Math.random(); g.fillStyle = v < .5 ? 'rgba(70,48,20,.10)' : 'rgba(255,238,200,.10)'; g.fillRect(Math.random() * w, Math.random() * h, 1 + Math.random() * 5, 1 + Math.random() * 3); } draw(g, w, h); });
export const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' then ' + a.at(-1);
/** Put an item straight into a socket, whoever is holding it. */
export function force(it, slot) { if (it.by) { it.by.held = null; it.by = null; } it.o.visible = true; if (slot.item === it) return; if (it.socket) { it.socket.item = null; it.socket = null; } it.came = null; slot.put(it, true); }
