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
/** Plain solid colours can share one material: the colour goes into the points. Only for props whose colours never change. */
function flatten(root) {
  const keep = new Set(Object.values(root.userData).flat().filter(x => x?.isObject3D)); const groups = []; root.traverse(o => { if (!o.isMesh) groups.push(o); }); const ok = m => m.isMeshStandardMaterial && !m.map && !m.normalMap && !m.transparent && m.emissive.getHex() === 0 && !m.vertexColors && m.side === THREE.FrontSide;
  for (const g of groups) for (const metal of [0, 1]) { const L = g.children.filter(c => c.isMesh && !c.children.length && !keep.has(c) && !Array.isArray(c.material) && ok(c.material) && (c.material.metalness > .5 ? 1 : 0) === metal); if (L.length < 2) continue; let r = 0; const geo = mergeGeometries(L.map(c => { r += c.material.roughness / L.length; c.updateMatrix(); const q = (c.geometry.index ? c.geometry.toNonIndexed() : c.geometry.clone()).applyMatrix4(c.matrix); for (const k of Object.keys(q.attributes)) if (!['position', 'normal', 'uv'].includes(k)) q.deleteAttribute(k); const n = q.attributes.position.count, C = new Float32Array(n * 3); for (let i = 0; i < n; i++) c.material.color.toArray(C, i * 3); q.setAttribute('color', new THREE.BufferAttribute(C, 3)); return q; })); L.forEach(c => g.remove(c)); g.add(new THREE.Mesh(geo, mat(0xffffff, Math.round(r * 10) / 10, metal, { vertexColors: true }))); }
}
export function fuse(root, colours) {
  if (colours) flatten(root);
  const keep = new Set(Object.values(root.userData).flat().filter(x => x?.isObject3D)); const groups = []; root.traverse(o => { if (!o.isMesh) groups.push(o); });
  for (const g of groups) { const by = new Map(); for (const c of g.children) if (c.isMesh && !c.children.length && !keep.has(c) && !Array.isArray(c.material) && c.material.isMeshStandardMaterial) (by.get(c.material) ?? by.set(c.material, []).get(c.material)).push(c);
    for (const [m, L] of by) { if (L.length < 2) continue; const geo = mergeGeometries(L.map(c => { c.updateMatrix(); const q = (c.geometry.index ? c.geometry.toNonIndexed() : c.geometry.clone()).applyMatrix4(c.matrix); for (const k of Object.keys(q.attributes)) if (!['position', 'normal', 'uv'].includes(k)) q.deleteAttribute(k); return q; })); L.forEach(c => g.remove(c)); g.add(new THREE.Mesh(geo, m)); } }
  return root;
}
/** Makes home-made materials glow on hover like the imported ones. */
export function hoverable(o, colours) { fuse(o, colours); o.traverse(m => { if (!m.isMesh || !m.material.isMeshStandardMaterial || m.material.customProgramCacheKey() === 'dyn') return; const h = m.material.userData.hover ??= { value: 0 }; m.material.onBeforeCompile = s => { s.uniforms.uHover = h; s.fragmentShader = 'uniform float uHover;\n' + s.fragmentShader.replace('#include <opaque_fragment>', 'outgoingLight += uHover * vec3( 0.34, 0.22, 0.08 ) * ( 0.3 + 0.7 * pow( 1.0 - abs( dot( normal, normalize( vViewPosition ) ) ), 1.5 ) );\n#include <opaque_fragment>'); }; m.material.customProgramCacheKey = () => 'dyn'; }); return o; }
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
/** Hettie, a toad of some standing. */
export function toad() {
  const g = new THREE.Group(); const skin = mat(0x6d7f3a, .62), belly = mat(0xc9bd84, .7), spot = mat(0x47562a, .7), gold = mat(0xd9a431, .25, .9), blk = mat(0x0c0a08, .15), hat = mat(0x3a1c4e, .8), band = mat(0xc9962e, .35, .9); const S = new THREE.SphereGeometry(1, 28, 20);
  const add = (geo, m, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.rotation.set(rx, ry, rz); p.add(o); return o; };
  add(S, skin, 0, .058, -.018, .088, .062, .092, -.25); add(S, belly, 0, .050, .030, .070, .050, .052, -.1); for (const s of [-1, 1]) { add(S, skin, s * .080, .034, -.030, .032, .036, .058, 0, s * .35); add(S, skin, s * .088, .010, .018, .024, .010, .040, 0, s * .5); add(S, skin, s * .054, .036, .056, .015, .036, .016, .25, 0, s * .25); add(S, skin, s * .062, .008, .076, .021, .008, .022); }
  for (const [x, y, z, r] of [[.03, .108, -.055, .012], [-.035, .104, -.062, .010], [.0, .112, -.035, .008], [.058, .092, -.045, .009], [-.062, .088, -.038, .011], [.02, .098, -.088, .009]]) add(S, spot, x, y, z, r, r * .6, r);
  const head = new THREE.Group(); head.position.set(0, .094, .030); g.add(head); add(S, skin, 0, .012, .018, .068, .040, .056, 0, 0, 0, head); add(S, belly, 0, -.008, .026, .060, .026, .050, 0, 0, 0, head); add(new THREE.TorusGeometry(.052, .0032, 6, 30, Math.PI * .92), spot, 0, .004, .030, 1, 1, .9, Math.PI / 2, 0, .12, head); const eyes = [];
  for (const s of [-1, 1]) { add(S, skin, s * .038, .044, .022, .021, .022, .021, 0, 0, 0, head); add(S, gold, s * .041, .047, .029, .0165, .0165, .0165, 0, 0, 0, head); eyes.push(add(S, blk, s * .043, .047, .0415, .0105, .0060, .0050, 0, s * .2, 0, head)); add(S, spot, s * .010, .022, .071, .003, .002, .002, 0, 0, 0, head); }
  add(new THREE.ConeGeometry(.034, .078, 24), hat, 0, .092, .000, 1, 1, 1, -.18, 0, .16, head); add(new THREE.CylinderGeometry(.056, .056, .005, 28), hat, .004, .056, .006, 1, 1, 1, -.1, 0, .12, head); add(new THREE.CylinderGeometry(.0305, .0335, .012, 24), band, .002, .065, .004, 1, 1, 1, -.15, 0, .14, head);
  g.userData = { head, eyes, eyeY: .0060 }; return g;
}
/** Marks cut or painted on a surface that's already there. */
/** Moti the clockwork elephant: silver, brass and a coloured cloth. */
export function elephant(cloth = 0xb01838) {
  const g = new THREE.Group(); const sil = mat(0xc9ced6, .30, .85), gold = mat(0xe0a23c, .28, 1), red = mat(cloth, .7), blk = mat(0x0c0a08, .15), ivory = mat(0xf4ead2, .4); const S = new THREE.SphereGeometry(1, 26, 18);
  const add = (geo, m, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0, p = g) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.rotation.set(rx, ry, rz); p.add(o); return o; };
  add(S, sil, 0, .108, -.018, .058, .056, .078); for (const x of [-1, 1]) for (const z of [-1, 1]) { add(new THREE.CylinderGeometry(.019, .023, .078, 18), sil, x * .034, .039, -.018 + z * .046); add(new THREE.CylinderGeometry(.0245, .0245, .008, 18), gold, x * .034, .004, -.018 + z * .046); add(new THREE.TorusGeometry(.0215, .0028, 8, 22), gold, x * .034, .026, -.018 + z * .046, 1, 1, 1, Math.PI / 2); }
  add(new THREE.SphereGeometry(1, 26, 14, 0, Math.PI * 2, 0, 1.25), red, 0, .110, -.020, .0615, .0585, .052); add(new THREE.TorusGeometry(1, .035, 8, 40), gold, 0, .1285, -.020, .0585, .0495, .05, Math.PI / 2); add(new THREE.CylinderGeometry(.026, .032, .014, 20), gold, 0, .171, -.022); add(S, red, 0, .182, -.022, .023, .011, .023); add(new THREE.ConeGeometry(.005, .016, 10), gold, 0, .198, -.022); add(new THREE.CylinderGeometry(.0025, .0025, .05, 6), sil, 0, .092, -.098, 1, 1, 1, .35); add(S, gold, 0, .066, -.107, .005, .009, .005);
  for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; add(S, gold, .0600 * Math.cos(a), .121, -.020 + .0510 * Math.sin(a), .0042, .0065, .0042); }
  add(new THREE.TorusGeometry(.013, .0032, 8, 20), gold, .066, .120, -.050, 1, 1, 1, 0, Math.PI / 2); add(new THREE.CylinderGeometry(.0035, .0035, .016, 8), gold, .060, .120, -.050, 1, 1, 1, 0, 0, Math.PI / 2);
  const head = new THREE.Group(); head.position.set(0, .140, .060); g.add(head); add(S, sil, 0, .006, .006, .040, .042, .038, 0, 0, 0, head); add(S, sil, 0, .030, -.002, .026, .022, .022, 0, 0, 0, head); const eyes = [];
  const tr = new THREE.CatmullRomCurve3([[0, -.004, .036], [0, -.030, .054], [0, -.058, .058], [0, -.078, .066], [0, -.082, .082], [0, -.070, .092]].map(p => new THREE.Vector3(...p))); for (let i = 0; i < 22; i++) { const p = tr.getPoint(i / 21), r = .0165 * (1 - i / 21 * .58); add(S, sil, p.x, p.y, p.z, r, r, r, 0, 0, 0, head); } add(S, red, 0, .026, .032, .017, .021, .010, -.35, 0, 0, head); add(S, gold, 0, .028, .042, .0055, .0055, .003, 0, 0, 0, head);
  for (const s of [-1, 1]) { add(S, sil, s * .053, .004, -.010, .031, .037, .0055, 0, s * .55, s * .10, head); add(S, red, s * .0545, .003, -.0045, .021, .026, .0032, 0, s * .55, s * .10, head); add(new THREE.ConeGeometry(.0060, .044, 12), ivory, s * .021, -.024, .046, 1, 1, 1, 2.0, 0, 0, head); add(new THREE.CylinderGeometry(.0068, .0068, .006, 12), gold, s * .021, -.017, .031, 1, 1, 1, 2.0, 0, 0, head); eyes.push(add(S, blk, s * .031, .012, .030, .0052, .0062, .0040, 0, s * .8, 0, head)); add(S, gold, s * .031, .012, .0285, .0085, .0095, .0038, 0, s * .8, 0, head); }
  g.userData = { head, eyes, eyeY: .0062 }; return g;
}
export function decal(w, h, draw, px = 512, opt = {}) { const t = canvasTex(px, Math.round(px * h / w), draw); const m = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, ...opt }); const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.renderOrder = 1; return o; }
