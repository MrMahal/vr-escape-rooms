import * as THREE from 'three';
import * as audio from '../../core/audio.js';
import { Thing } from '../../core/interact.js';
import { canvasTex, wrap } from '../../core/ui.js';
export { V, E, placer, list, force } from '../temple/kit.js'; export { glowSprite, sparks } from '../wizard/kit.js'; import { glowSprite } from '../wizard/kit.js';
export const INK = { cyan: '#7fe6ff', amber: '#ffb648', green: '#7dffa6', white: '#eaf6ff', dim: '#4d7a92', red: '#ff7a5c', bg: '#061420' };
export const font = (g, s, col) => { g.font = `700 ${s}px Chakra`; if (col) g.fillStyle = col; };
export const text = (g, t, x, y, s, col = INK.white, max, align = 'center') => { g.textAlign = align; g.textBaseline = 'alphabetic'; do font(g, s--, col); while (max && g.measureText(t).width > max && s > 10); g.fillText(t, x, y); };
export const para = (g, t, x, y, s, col, max, lh = s * 1.25) => { g.textAlign = 'center'; font(g, s, col); return wrap(g, t, x, y, max, lh); };
/** A ship's screen: deep blue glass, a faint grid, a title bar. */
export function glass(g, w, h, title, { col = INK.cyan, bar = 74, grid = 48 } = {}) {
  const q = g.createLinearGradient(0, 0, w, h); q.addColorStop(0, '#08202f'); q.addColorStop(1, '#040d16'); g.fillStyle = q; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(110,210,255,.055)'; g.lineWidth = 1.5; g.beginPath(); for (let x = grid; x < w; x += grid) { g.moveTo(x, 0); g.lineTo(x, h); } for (let y = grid; y < h; y += grid) { g.moveTo(0, y); g.lineTo(w, y); } g.stroke();
  g.strokeStyle = col; g.globalAlpha = .55; g.lineWidth = 3; g.strokeRect(9, 9, w - 18, h - 18); g.globalAlpha = 1; if (title) { g.fillStyle = col; g.globalAlpha = .16; g.fillRect(12, 12, w - 24, bar); g.globalAlpha = 1; text(g, title, w / 2, 12 + bar * .72, Math.round(bar * .62), col, w * .9); }
}
/** Screens make their own light, so the room's lighting never dims them. */
export const screen = (w, h, tex) => new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex }));
/** A tappable patch on a screen that lights up when pointed at. x, y is its middle, measured from the screen's middle. */
export function tap(T, parent, x, y, w, h, onPress, { col = 0x9fe8ff, z = .003, pad = .004, depth = .02 } = {}) {
  const o = new THREE.Group(); o.position.set(x, y, z); parent.add(o); const hl = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); hl.visible = false; hl.renderOrder = 2; o.add(hl); o.updateWorldMatrix(true, true);
  const th = new Thing(T.game, o, { pad, bounds: new THREE.Box3(new THREE.Vector3(-w / 2, -h / 2, -depth), new THREE.Vector3(w / 2, h / 2, depth)), onPress }); th.setHover = v => { hl.visible = v > .04; hl.material.opacity = v * .26; }; return th;
}
/** Colours always come with a shape and a name, so nobody needs to tell them apart by colour alone. */
export const TINTS = [
  { name: 'red', hex: 0xff3b30, css: '#ff5a4c', sh: 'circle' }, { name: 'yellow', hex: 0xffc928, css: '#ffd23e', sh: 'triangle' }, { name: 'green', hex: 0x2fd65a, css: '#4fe878', sh: 'square' },
  { name: 'blue', hex: 0x2f7dff, css: '#5a9dff', sh: 'star' }, { name: 'white', hex: 0xf2f6ff, css: '#f4f8ff', sh: 'moon' }, { name: 'purple', hex: 0xa64dff, css: '#bd7aff', sh: 'cross' },
];
export function shape(g, sh, x, y, r, col, line) {
  g.save(); g.translate(x, y); g.beginPath(); const P = a => a.forEach(([u, v], i) => g[i ? 'lineTo' : 'moveTo'](u * r, v * r)); if (sh === 'circle') g.arc(0, 0, r * .82, 0, 7); else if (sh === 'triangle') P([[0, -.92], [.92, .72], [-.92, .72]]); else if (sh === 'square') P([[-.76, -.76], [.76, -.76], [.76, .76], [-.76, .76]]); else if (sh === 'star') P(Array.from({ length: 10 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? .42 : 1; return [q * Math.cos(a), q * Math.sin(a) + .06]; })); else if (sh === 'moon') { g.arc(-r * .06, 0, r * .86, .70, 5.58); g.arc(r * .34, 0, r * .64, 5.15, 1.13, true); } else if (sh === 'cross') P([[-.3, -.9], [.3, -.9], [.3, -.3], [.9, -.3], [.9, .3], [.3, .3], [.3, .9], [-.3, .9], [-.3, .3], [-.9, .3], [-.9, -.3], [-.3, -.3]]);
  g.closePath(); g.fillStyle = col; g.fill(); if (line) { g.strokeStyle = line; g.lineWidth = Math.max(2, r * .09); g.lineJoin = 'round'; g.stroke(); } g.restore();
}
/** Slide a pair of door leaves apart. */
export function part(T, S, inst) { const L = S.get('gateL'), R = S.get('gateR'); const go = (o, s) => { const p = o.position.clone(); p.z += s * .592; if (inst) { o.position.copy(p); o.visible = false; return; } T.to(o, { p }, 1.5, false, () => { o.visible = false; }, .5); }; go(L, 1); go(R, -1); if (!inst) { audio.play('steam', L, .8); audio.play('unlock', L, .8, .2); audio.play('whoosh', L, .9, .5); } }
export { canvasTex };
/** A small round lamp that shows what's done: red until it is, then green. */
export function lampOn(T, view, o, name, dx, dy, dz, at) { const m = new THREE.MeshBasicMaterial({ color: 0xff5a3c }); const b = new THREE.Mesh(new THREE.SphereGeometry(.016, 18, 12), m); const gl = glowSprite(0xff5a3c, .16, .5); b.add(gl); at(b, name, 0, dx, dy, dz); return { set: v => { m.color.setHex(v ? 0x5cff90 : 0xff5a3c); gl.material.color.setHex(v ? 0x5cff90 : 0xff5a3c); } }; }
