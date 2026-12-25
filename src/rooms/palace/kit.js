import * as THREE from 'three';
import { mat } from '../../core/props.js';
export { V, E, placer, list, force } from '../temple/kit.js'; export { glowSprite, sparks } from '../wizard/kit.js';
/** Six jewels, each with its own colour and its own shape, so nobody has to tell them apart by colour alone. */
export const GEMS = {
  ruby: { name: 'ruby', col: '#c5142f', hex: 0xd01030, tone: 'red' }, emerald: { name: 'emerald', col: '#0f9a52', hex: 0x0a9048, tone: 'green' }, sapphire: { name: 'sapphire', col: '#2050d8', hex: 0x1a48e0, tone: 'blue' },
  pearl: { name: 'pearl', col: '#f3ead6', hex: 0xf6eee0, tone: 'white' }, topaz: { name: 'topaz', col: '#f09a18', hex: 0xf08a08, tone: 'orange' }, amethyst: { name: 'amethyst', col: '#8a3cc8', hex: 0x8030d0, tone: 'purple' },
};
export const KINDS = Object.keys(GEMS); export const an = k => (/^[aeiou]/.test(k) ? 'an ' : 'a ') + k;
const poly = (n, r = 40, a0 = -Math.PI / 2, sx = 1) => Array.from({ length: n }, (_, i) => [50 + sx * r * Math.cos(a0 + i * 2 * Math.PI / n), 50 + r * Math.sin(a0 + i * 2 * Math.PI / n)]);
const SH = { ruby: poly(8, 40, Math.PI / 8), emerald: [[28, 8], [72, 8], [84, 20], [84, 80], [72, 92], [28, 92], [16, 80], [16, 20]], sapphire: null, pearl: null, topaz: [[50, 4], [92, 50], [50, 96], [8, 50]], amethyst: [[50, 92], [6, 42], [26, 12], [74, 12], [94, 42]] };
/** The jewel drawn flat, in a 100 x 100 box, for labels and boards. */
export function gemIcon(g, k, x, y, s, line = '#2a1608') {
  g.save(); g.translate(x, y); g.scale(s / 100, s / 100); g.lineJoin = 'round'; const out = q => { g.beginPath(); if (k === 'pearl') g.arc(50, 50, 38 * q, 0, 7); else if (k === 'sapphire') { g.moveTo(50, 50 - 46 * q); g.bezierCurveTo(50 + 12 * q, 50 - 20 * q, 50 + 34 * q, 50 - 4 * q, 50 + 34 * q, 50 + 14 * q); g.arc(50, 50 + 12 * q, 34 * q, 0, Math.PI); g.bezierCurveTo(50 - 34 * q, 50 - 4 * q, 50 - 12 * q, 50 - 20 * q, 50, 50 - 46 * q); } else { SH[k].forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](50 + (a - 50) * q, 50 + (b - 50) * q)); g.closePath(); } };
  out(1); const gr = g.createLinearGradient(10, 0, 90, 100); gr.addColorStop(0, '#fff'); gr.addColorStop(.28, GEMS[k].col); gr.addColorStop(1, k === 'pearl' ? '#c9b994' : '#1a0a14'); g.fillStyle = gr; g.fill(); out(.60); g.fillStyle = GEMS[k].col; g.fill(); if (k === 'pearl') { g.fillStyle = '#fff'; g.beginPath(); g.arc(38, 36, 9, 0, 7); g.fill(); } else { g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 2.5; out(.60); g.stroke(); } out(1); g.strokeStyle = line; g.lineWidth = 5; g.stroke(); g.restore();
}
/** A cut stone about 1 unit across, table facing +z. */
const geo = {};
export function gemGeo(k) {
  if (geo[k]) return geo[k]; if (k === 'pearl') return geo[k] = new THREE.SphereGeometry(.40, 26, 18); let P = SH[k]; if (k === 'sapphire') { P = []; const c = [[50, 4], [61, 24], [74, 42], [83, 58], [80, 76], [66, 91], [50, 96], [34, 91], [20, 76], [17, 58], [26, 42], [39, 24]]; P = c; }
  const v = []; const p = P.map(([x, y]) => [(x - 50) / 100, (50 - y) / 100]), n = p.length; const tri = (a, b, c) => v.push(...a, ...b, ...c); const R = (i, s, z) => [p[i % n][0] * s, p[i % n][1] * s, z];
  const sgn = p.reduce((a, q, i) => a + q[0] * p[(i + 1) % n][1] - p[(i + 1) % n][0] * q[1], 0) > 0; for (let i = 0; i < n; i++) { const a = sgn ? i : i + 1, b = sgn ? i + 1 : i; const rings = [[1, -.02], [1, .06], [.86, .16], [.58, .24]]; for (let q = 0; q < 3; q++) { const [s0, z0] = rings[q], [s1, z1] = rings[q + 1]; tri(R(a, s0, z0), R(b, s0, z0), R(b, s1, z1)); tri(R(a, s0, z0), R(b, s1, z1), R(a, s1, z1)); } tri([0, 0, .25], R(a, .58, .24), R(b, .58, .24)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(v.length / 3 * 2), 2)); g.computeVertexNormals(); return geo[k] = g;
}
/** Jewel shapes are shared between games, so hand out copies the engine may throw away. */
export const gem = (k, size) => { const m = mat(GEMS[k].hex, k === 'pearl' ? .22 : .06, .05, { emissive: new THREE.Color(GEMS[k].hex).multiplyScalar(k === 'pearl' ? .10 : .30) }); m.envMapIntensity = 1.6; const o = new THREE.Mesh(gemGeo(k).clone(), m); o.scale.setScalar(size); return o; };
export const regem = (o, k) => { o.geometry.dispose(); o.geometry = gemGeo(k).clone(); o.material.color.setHex(GEMS[k].hex); o.material.emissive.setHex(GEMS[k].hex).multiplyScalar(k === 'pearl' ? .10 : .30); o.material.roughness = k === 'pearl' ? .22 : .06; };
/** Old ivory with a painted red and gold border, for every board in the palace. */
export function ivory(g, w, h, tone = '#efe0bc') { g.fillStyle = tone; g.fillRect(0, 0, w, h); const e = g.createRadialGradient(w / 2, h / 2, h * .2, w / 2, h / 2, w * .72); e.addColorStop(0, 'rgba(120,70,20,0)'); e.addColorStop(1, 'rgba(110,56,14,.42)'); g.fillStyle = e; g.fillRect(0, 0, w, h); const b = Math.min(w, h) * .032; g.strokeStyle = '#8a1626'; g.lineWidth = b; g.strokeRect(b, b, w - 2 * b, h - 2 * b); g.strokeStyle = '#c8922c'; g.lineWidth = b * .28; g.strokeRect(b * 1.9, b * 1.9, w - 3.8 * b, h - 3.8 * b); g.fillStyle = '#c8922c'; for (const [x, y] of [[b, b], [w - b, b], [b, h - b], [w - b, h - b]]) { g.beginPath(); g.arc(x, y, b * .9, 0, 7); g.fill(); } }
export const title = (g, t, x, y, s, max, col = '#7a1222') => { g.textAlign = 'center'; g.fillStyle = col; do g.font = `700 ${s--}px Cinzel`; while (max && g.measureText(t).width > max && s > 10); g.fillText(t, x, y); };
