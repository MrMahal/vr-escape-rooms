import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { canvasTex } from './ui.js';
/** The brass owl who gives hints. Built from simple shapes so any theme can recolour it. */
export function owl(body = 0xb9853f, dark = 0x5a3a1c, eye = 0xffb347) {
  const g = new THREE.Group(); const M = (c, r = .28, m = 1) => { const x = new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m }); x.userData.hover = { value: 0 }; return x; }; const b = M(body), d = M(dark, .42), e = new THREE.MeshStandardMaterial({ color: 0x20120a, emissive: eye, emissiveIntensity: 1.5, roughness: .1 }); e.userData.hover = { value: 0 };
  const add = (geo, m, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.rotation.set(rx, ry, rz); p.add(o); return o; }; const S = new THREE.SphereGeometry(1, 28, 20);
  add(S, b, 0, .105, 0, .072, .10, .064); add(S, d, 0, .10, .022, .052, .076, .050);
  for (let r = 0; r < 4; r++) for (let i = -2 + (r % 2) * .5; i <= 2; i++) add(S, b, i * .017, .135 - r * .022, .070 - Math.abs(i) * .006 - r * .001, .0092, .0125, .004);
  for (const s of [-1, 1]) { add(S, d, s * .068, .10, -.006, .016, .078, .044, 0, 0, s * .16); for (let k = 0; k < 3; k++) add(S, b, s * (.077 - k * .003), .115 - k * .028, -.004 - k * .006, .010, .030, .030 - k * .004, 0, 0, s * .2); for (let t = -1; t <= 1; t++) add(S, d, s * .028 + t * .009, .006, .030, .005, .007, .014); }
  const head = new THREE.Group(); head.position.set(0, .205, .004); g.add(head); add(S, b, 0, .012, 0, .062, .052, .056, 0, 0, 0, head); const eyes = [];
  for (const s of [-1, 1]) { add(new THREE.TorusGeometry(.0215, .0052, 10, 28), b, s * .0255, .016, .046, 1, 1, 1, 0, s * .22, 0, head); add(new THREE.CylinderGeometry(.021, .021, .010, 28), d, s * .0255, .016, .042, 1, 1, 1, Math.PI / 2, 0, s * -.22, head); eyes.push(add(S, e, s * .0262, .016, .047, .0125, .0125, .006, 0, s * .22, 0, head)); add(new THREE.ConeGeometry(.014, .045, 10), d, s * .040, .060, .0, 1, 1, .6, -.1, 0, -s * .45, head); }
  add(new THREE.ConeGeometry(.0085, .026, 12), M(0xe2b35c), 0, .0, .060, 1, 1, 1, Math.PI * .82, 0, 0, head); g.userData = { head, eyes, e }; return g;
}
export const mat = (color, roughness = .5, metalness = 0, extra = {}) => { const m = new THREE.MeshStandardMaterial({ color, roughness, metalness, ...extra }); m.userData.hover = { value: 0 }; return m; };
/** Join parts that share a material, so a prop costs one or two draw calls instead of dozens. Named moving bits are left alone. */
export function fuse(root) {
  const keep = new Set(Object.values(root.userData).flat().filter(x => x?.isObject3D)); const groups = []; root.traverse(o => { if (!o.isMesh) groups.push(o); });
  for (const g of groups) { const by = new Map(); for (const c of g.children) if (c.isMesh && !c.children.length && !keep.has(c) && !Array.isArray(c.material) && c.material.isMeshStandardMaterial) (by.get(c.material) ?? by.set(c.material, []).get(c.material)).push(c);
    for (const [m, L] of by) { if (L.length < 2) continue; const geo = mergeGeometries(L.map(c => { c.updateMatrix(); const q = (c.geometry.index ? c.geometry.toNonIndexed() : c.geometry.clone()).applyMatrix4(c.matrix); for (const k of Object.keys(q.attributes)) if (!['position', 'normal', 'uv'].includes(k)) q.deleteAttribute(k); return q; })); L.forEach(c => g.remove(c)); g.add(new THREE.Mesh(geo, m)); } }
  return root;
}
/** Makes home-made materials glow on hover like the imported ones. */
export function hoverable(o) { fuse(o); o.traverse(m => { if (!m.isMesh || !m.material.isMeshStandardMaterial || m.material.customProgramCacheKey() === 'dyn') return; const h = m.material.userData.hover ??= { value: 0 }; m.material.onBeforeCompile = s => { s.uniforms.uHover = h; s.fragmentShader = 'uniform float uHover;\n' + s.fragmentShader.replace('#include <opaque_fragment>', 'outgoingLight += uHover * vec3( 0.34, 0.22, 0.08 ) * ( 0.3 + 0.7 * pow( 1.0 - abs( dot( normal, normalize( vViewPosition ) ) ), 1.5 ) );\n#include <opaque_fragment>'); }; m.material.customProgramCacheKey = () => 'dyn'; }); return o; }
export function box(w, h, d, m) { return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); }
export function cyl(r, h, m, r2 = r, seg = 24) { return new THREE.Mesh(new THREE.CylinderGeometry(r2, r, h, seg), m); }
export function card(w, h, map, opt = {}) { const m = new THREE.MeshStandardMaterial({ map, roughness: .85, metalness: 0, side: THREE.DoubleSide, ...opt }); m.userData.hover = { value: 0 }; return new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); }
/** A sheet with different art on each side. */
export function twoSided(w, h, front, back, t = .0012) { const g = new THREE.Group(); const a = card(w, h, front, { side: THREE.FrontSide }), b = card(w, h, back, { side: THREE.FrontSide }); a.position.z = t / 2; b.position.z = -t / 2; b.rotation.y = Math.PI; g.add(a, b); return g; }
/** Pilar the scarlet macaw. Same bones as the owl: a head that turns, eyes that blink. */
export function macaw() {
  const g = new THREE.Group(); const M = (c, r = .55) => mat(c, r); const red = M(0xc21d14), blue = M(0x1450b8), yel = M(0xe8a912), white = M(0xf0e6d6), blk = M(0x15110f, .35), eye = mat(0x120c06, .1); const S = new THREE.SphereGeometry(1, 26, 18);
  const add = (geo, m, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.rotation.set(rx, ry, rz); p.add(o); return o; };
  add(S, red, 0, .115, 0, .056, .092, .052, .22); add(S, red, 0, .085, .012, .046, .062, .046, .2);
  for (const s of [-1, 1]) { add(S, red, s * .050, .150, -.004, .020, .038, .036, .25, 0, s * .12); add(S, yel, s * .055, .112, -.016, .0155, .034, .036, .3, 0, s * .08); add(S, blue, s * .054, .066, -.030, .0135, .056, .032, .36, 0, s * .03); for (let t = -1; t <= 1; t++) add(S, blk, s * .022 + t * .008, .010, .026, .0042, .006, .015); add(S, red, s * .022, .028, .014, .015, .024, .016); }
  for (let i = -2; i <= 2; i++) add(S, i % 2 ? blue : red, i * .009, -.075 + Math.abs(i) * .018, -.070, .0075, .115 - Math.abs(i) * .014, .0045, .30, 0, i * .045);
  const head = new THREE.Group(); head.position.set(0, .212, .016); g.add(head); add(S, red, 0, .010, 0, .045, .046, .047, 0, 0, 0, head); const eyes = [];
  for (const s of [-1, 1]) { add(S, white, s * .028, .008, .022, .018, .025, .021, 0, 0, 0, head); eyes.push(add(S, eye, s * .0415, .017, .028, .0075, .0085, .0085, 0, 0, 0, head)); add(S, yel, s * .0405, .017, .0265, .0062, .0105, .0105, 0, 0, 0, head); }
  add(new THREE.SphereGeometry(1, 20, 14, 0, Math.PI * 2, 0, Math.PI * .62), white, 0, .006, .040, .0165, .026, .034, .5, 0, 0, head); add(new THREE.ConeGeometry(.0125, .040, 14), white, 0, -.018, .064, 1, 1, 1, Math.PI * .93, 0, 0, head); add(S, blk, 0, -.022, .040, .012, .012, .018, 0, 0, 0, head);
  g.userData = { head, eyes, eyeY: .0085 }; return g;
}
/** Marks cut or painted on a surface that's already there. */
export function decal(w, h, draw, px = 512, opt = {}) { const t = canvasTex(px, Math.round(px * h / w), draw); const m = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, ...opt }); const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.renderOrder = 1; return o; }
