import * as THREE from 'three';
import { carryOn } from './sky.js';
import * as audio from './audio.js';
import { baked, bakedFlat, dynamic, candles, flameMesh, shared } from './materials.js';

/** Small seeded random, so a saved game rebuilds with the same answers. */
export function rng(seed) { let a = seed >>> 0; const f = () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; f.int = n => Math.floor(f() * n); f.pick = a2 => a2[f.int(a2.length)]; f.shuffle = a2 => { const b = [...a2]; for (let i = b.length - 1; i > 0; i--) { const j = f.int(i + 1); [b[i], b[j]] = [b[j], b[i]]; } return b; }; return f; }
export const ease = t => t * t * (3 - 2 * t);
const Y = new THREE.Vector3(0, 1, 0), PC = new THREE.Vector3(), MC = new THREE.Vector3(), BX = new THREE.Box3(), PL = [0, 1, 2, 3].map(() => new THREE.Plane()), FR = [0, 1, 2, 3, 4].map(() => new THREE.Plane()), PV = new THREE.Matrix4();

/** A dropped download on a shaky connection is tried again before anyone is troubled with it. */
const again = async f => { for (let i = 0; ; i++) try { return await f(); } catch (e) { if (i > 2) throw e; await new Promise(r => setTimeout(r, 800 * 2 ** i)); } };
/** Views and skies. A dark sky is stored brighter than it is and turned back down here (its name ends in _dim), and a grain too fine to see hides the steps that are left. */
const skyward = (m, dim) => { const f = m.onBeforeCompile = s => { if (dim) s.fragmentShader = s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb = pow(max(diffuseColor.rgb, vec3(0.)), vec3(1.7));'); s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', 'vec3 gp = fract(vec3(gl_FragCoord.xyx) * .1031); gp += dot(gp, gp.yzx + 33.33); float gn = fract((gp.x + gp.y) * gp.z) + fract((gp.x + gp.z) * gp.y) - 1.; gl_FragColor.rgb += gn * 2.2 / 255.;'); }; m.customProgramCacheKey = () => m.onBeforeCompile === f ? 'sky' + dim : m.onBeforeCompile.toString(); };
/** Where a piece is in the world. Measured afresh if it has changed shape: a jewel swapped for another kind has a new geometry with no box yet, and one missing box used to stop the picture dead at the Palace's third doorway. */
const boxOf = m => { const g = m.geometry; if (!g.boundingBox) g.computeBoundingBox(); return BX.copy(g.boundingBox).applyMatrix4(m.matrixWorld); };
/** One baked section of a theme. */
const NP = new THREE.Plane();
export class Section {
  constructor(game, name, { glowin = false } = {}) { this.game = game; this.turn = game.turn; this.name = name; this.glowin = glowin; this.group = new THREE.Group(); this.group.visible = false; this.glow = { value: 1 }; this.tint = { value: new THREE.Vector3(1, 1, 1) }; this.key = { value: new THREE.Vector3(0, 2, 0) }; this.nodes = {}; this.flames = []; }
  async load(offset = [0, 0, 0]) {
    const g = this.game; const [gltf, lm] = await Promise.all([again(() => g.gltf.loadAsync(`a/${this.name}.glb`, g.onBytes)), again(() => g.ktx2.loadAsync(`a/${this.name}_lm.ktx2`))]); if (g.turn !== this.turn) throw new Error('not wanted any more'); // somebody picked another room meanwhile
    lm.colorSpace = THREE.NoColorSpace; lm.channel = 1; lm.anisotropy = 2; this.lm = lm; const root = gltf.scene; this.group.add(root); this.group.position.fromArray(offset); const cache = new Map();
    const conv = (m, isBaked, unlit, mover) => { const k = m.uuid + isBaked + unlit + mover; if (cache.has(k)) return cache.get(k); let r; if (m.map) m.map.anisotropy = 8; for (const t of [m.normalMap, m.roughnessMap]) if (t) t.anisotropy = 4; const glass = /glass(\.\d+)?$|lense/i.test(m.name); if (unlit) r = new THREE.MeshBasicMaterial({ map: m.map, color: m.color, side: m.side, alphaTest: m.alphaTest, vertexColors: m.vertexColors }), skyward(r, /_dim/.test(m.name)); else if (glass) { r = new THREE.MeshStandardMaterial({ color: 0x8898a0, transparent: true, opacity: .13, roughness: .05, metalness: .0, envMapIntensity: 1.6, depthWrite: false }); r.name = 'glass'; } else { const s = new THREE.MeshStandardMaterial(); THREE.MeshStandardMaterial.prototype.copy.call(s, m); s.name = m.name; if (s.normalMap) s.normalScale.copy(m.normalScale); r = isBaked ? baked(s, lm, this, mover ? .09 : 0) : dynamic(s); if (/^flame|bulb/i.test(m.name)) r.emissive.set(0xffb060); } r.userData = { ...r.userData, src: m.name, lit: isBaked && !unlit && !glass ? 'baked' : '' }; cache.set(k, r); return r; };
    root.updateMatrixWorld(true); const all = []; root.traverse(o => all.push(o));
    for (const o of all) { const ex = this.extras(o); if (o.name && !this.nodes[o.name]) this.nodes[o.name] = o; if (o.isMesh) { const b = !!ex.lm && !!o.geometry.attributes.uv1; o.material = conv(o.material, b, !!ex.unlit, ex.kind === 'move'); if (b && ex.kind === 'static') { o.matrixAutoUpdate = false; } if (o.material.name === 'glass') o.renderOrder = 3; } }
    { // a picture of the sky that's used once across, edge to edge, mustn't borrow a sliver of colour from its far side, or there's a hairline where two pieces meet
      const sky = new Map(); for (const o of all) { const m = o.isMesh && o.material.map, u = o.geometry?.attributes.uv; if (!m || !u) continue; let ok = !!this.extras(o).unlit; if (ok) for (let i = 0; i < u.count && ok; i++) { const x = u.getX(i) * m.repeat.x + m.offset.x, y = u.getY(i) * m.repeat.y + m.offset.y; ok = x > -.004 && x < 1.004 && y > -.004 && y < 1.004; } sky.set(m, ok && sky.get(m) !== false); }
      for (const [m, ok] of sky) if (ok) { m.wrapS = m.wrapT = THREE.ClampToEdgeWrapping; m.needsUpdate = true; } }
    carryOn(this); this.fuse(all);
    this.group.updateMatrixWorld(true); const fl = Object.entries(this.nodes).filter(([n]) => n.startsWith('flame_')).map(([, o], i) => ({ at: o.getWorldPosition(new THREE.Vector3()), size: this.extras(o).size ?? .05, seed: i * .37 })); fl.push(...this.wicks(all, fl.length)); if (fl.length) this.group.add(candles(fl));
    this.game.scene.add(this.group); return this;
  }
  /** Bought-in candlesticks come with a flat picture of a flame on a black square. Take those away and say where our own flames should go. */
  wicks(all, k = 0) {
    const out = [], v = new THREE.Vector3(); for (const o of all) { if (!o.isMesh || !/flame$/i.test(o.material.name ?? '') || o.name.startsWith('flame_')) continue; const p = o.geometry.attributes.position, ix = o.geometry.index, n = ix ? ix.count : p.count, T = []; for (let i = 0; i < n; i += 3) { const b = new THREE.Box3(); for (let j = 0; j < 3; j++) b.expandByPoint(v.fromBufferAttribute(p, ix ? ix.getX(i + j) : i + j).applyMatrix4(o.matrixWorld)); T.push(b); }
      const L = []; for (const b of T) { const near = L.filter(q => q.intersectsBox(b.clone().expandByScalar(.001))); const m = b.clone(); for (const q of near) { m.union(q); L.splice(L.indexOf(q), 1); } L.push(m); } o.visible = false; for (const b of L) { const h = b.max.y - b.min.y; out.push({ at: b.getCenter(new THREE.Vector3()), size: h * .62, seed: (k + out.length) * .37 }); } }
    return out;
  }
  /** Plain-coloured pieces with no texture can share one draw: colour, roughness and metal go into the vertices. */
  fuse(all) {
    const flat = m => m.isMesh && !m.children.length && m.geometry.attributes.uv1 && m.material.userData.lit === 'baked' && !m.material.map && !m.material.normalMap && !m.material.roughnessMap && !m.material.metalnessMap && !m.material.transparent && !m.material.emissiveMap && (this.glowin || m.material.emissive.getHex() === 0); const mats = {}, em = new THREE.Color();      // with `glowin`, lamps are drawn along with everything else
    for (const o of all) for (const side of [THREE.FrontSide, THREE.DoubleSide]) {
      const L = o.children.filter(c => flat(c) && c.material.side === side); if (L.length < 2) continue; let n = 0, k = 0; for (const c of L) { n += c.geometry.attributes.position.count; k += c.geometry.index.count; }
      const A = { position: new Float32Array(n * 3), normal: new Float32Array(n * 3), uv1: new Float32Array(n * 2), color: new Float32Array(n * 3), rm: new Float32Array(n * 2), ...(this.glowin && { em: new Float32Array(n * 3) }) }, I = new Uint32Array(k), v = new THREE.Vector3(), nm = new THREE.Matrix3(); let a = 0, b = 0;
      for (const c of L) { c.updateMatrix(); nm.getNormalMatrix(c.matrix); const g = c.geometry, P = g.attributes.position, N = g.attributes.normal, U = g.attributes.uv1, m = c.material; for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(c.matrix).toArray(A.position, (a + i) * 3); v.fromBufferAttribute(N, i).applyMatrix3(nm).normalize().toArray(A.normal, (a + i) * 3); A.uv1[(a + i) * 2] = U.getX(i); A.uv1[(a + i) * 2 + 1] = U.getY(i); m.color.toArray(A.color, (a + i) * 3); A.rm[(a + i) * 2] = m.roughness; A.rm[(a + i) * 2 + 1] = m.metalness; if (A.em) em.copy(m.emissive).multiplyScalar(m.emissiveIntensity).toArray(A.em, (a + i) * 3); } for (let i = 0; i < g.index.count; i++) I[b + i] = g.index.getX(i) + a; a += P.count; b += g.index.count; o.remove(c); g.dispose(); }
      const g = new THREE.BufferGeometry(); for (const [q, d] of Object.entries(A)) g.setAttribute(q, new THREE.BufferAttribute(d, d.length / n)); g.setIndex(new THREE.BufferAttribute(I, 1)); const mv = this.extras(o).kind === 'move'; const m = new THREE.Mesh(g, mats[`${mv}${side}`] ??= bakedFlat(this.lm, this, mv ? .09 : 0, side, this.glowin)); m.name = 'flat'; if (!mv) m.matrixAutoUpdate = false; o.add(m); m.updateMatrixWorld(true);
    }
  }
  extras(o) { let p = o; while (p) { if (p.userData?.kind) return p.userData; p = p.parent; } return o.userData ?? {}; }
  get(n) { const o = this.nodes[n]; if (!o) throw new Error(`${this.name}: no node "${n}"`); return o; }
  pos(n) { return this.get(n).getWorldPosition(new THREE.Vector3()); }
  /** Reflection probe, captured once from the room itself. */
  probe(at) {
    const g = this.game, r = g.renderer; const was = this.group.visible; const others = g.scene.children.filter(c => c !== this.group && c.visible && !c.isLight); others.forEach(c => c.visible = false); this.group.visible = true;
    const rt = new THREE.WebGLCubeRenderTarget(128, { type: THREE.HalfFloatType, generateMipmaps: false }); const cam = new THREE.CubeCamera(.05, 60, rt); cam.position.copy(at); g.scene.add(cam); const xr = r.xr.enabled; r.xr.enabled = false; const tm = r.toneMapping; r.toneMapping = THREE.NoToneMapping; cam.update(r, g.scene); r.toneMapping = tm; const pm = new THREE.PMREMGenerator(r); this.envRT = pm.fromCubemap(rt.texture); const env = this.envRT.texture; r.xr.enabled = xr; g.scene.remove(cam); rt.dispose(); pm.dispose(); others.forEach(c => c.visible = true); this.group.visible = was; this.env = env;
    this.group.traverse(o => { if (o.isMesh && o.material.isMeshStandardMaterial) { o.material.envMap = env; o.material.needsUpdate = true; } });
  }
  /** Cut the scenery outside another room's windows down to that room's side of the doorway x (`side` is 1 for east of it, -1 for west, 0 for all). With `gate` (its four corners) and your eye e, it's also cut to what shows through the opening, for rooms with glass walls. */
  beyond(x, side, extra, e, gate) {
    const P = this.sky ??= Array.from({ length: gate ? 4 : 1 }, () => new THREE.Plane(new THREE.Vector3(0, 1, 0), 1e4)); if (!this._skies) { this._skies = this.parts(extra).filter(m => this.far?.includes(m.name) || m.material.isMeshBasicMaterial && m.geometry.boundingBox.getSize(MC).applyMatrix3(new THREE.Matrix3().setFromMatrix4(m.matrixWorld)).length() > (gate ? 6 : 20)); this._skies.forEach(m => { m.material.clippingPlanes = P; m.material.needsUpdate = true; }); this.game.renderer.localClippingEnabled = true; }
    const off = p => p.set(MC.set(0, 1, 0), 1e4); if (side) P[0].set(MC.set(side, 0, 0), -side * x); else off(P[0]); if (P.length < 4) return; const far = side && Math.abs(x - e.x) > .4, top = gate[2].y + .08 - e.y, k = Math.abs(x - e.x); if (far && top > .02) { const l = Math.hypot(top, k); P[3].set(MC.set(side * top / l, -k / l, 0), 0); P[3].constant = -(P[3].normal.x * e.x + P[3].normal.y * e.y); } else off(P[3]); // nor over the top of it
    for (const [q, s] of [[P[1], -1], [P[2], 1]]) { if (!far) { off(q); continue; } const z = s * (Math.max(...gate.map(v => v.z)) + .08), dx = x - e.x, dz = z - e.z, l = Math.hypot(dx, dz), k = -s * Math.sign(dx); MC.set(-dz / l * k, 0, dx / l * k); q.set(MC, -(MC.x * e.x + MC.z * e.z)); }
    for (const m of this._skies) { const b = boxOf(m); m.userData.gone = P.some(({ normal: n, constant: c }) => n.x * (n.x > 0 ? b.max.x : b.min.x) + n.y * (n.y > 0 ? b.max.y : b.min.y) + n.z * (n.z > 0 ? b.max.z : b.min.z) + c < 0); }
  }
  /** Draw only what can be seen through a doorway. `quad` is its four corners; null draws everything. `aside` means the doorway itself is well out of view: then there's nothing to draw, except a door leaf that has swung out to your side of it. */
  through(eye, quad, extra, aside) {
    const P = this.parts(extra); if (!quad) { if (this.cut) { this.cut = false; P.forEach(m => { m.layers.mask = 1; }); } return; }
    this.cut = true; const c = PC.set(0, 0, 0); quad.forEach(q => c.addScaledVector(q, .25)); const back = eye.distanceTo(c) < .7;
    quad.forEach((q, i) => { const p = PL[i].setFromCoplanarPoints(eye, q, quad[(i + 1) % 4]); if (p.distanceToPoint(c) < 0) p.negate(); });
    for (const m of P) { let v = 1; if (aside) { if (m.userData.wb) { m.layers.mask = 0; continue; } const b = boxOf(m); if (aside > 0 ? b.max.x < quad[0].x + .10 : b.min.x > quad[0].x - .10) { m.layers.mask = 0; continue; } } if (!back) { const bx = m.userData.wb ?? boxOf(m); for (const p of PL) { const n = p.normal; if (n.x * (n.x > 0 ? bx.max.x : bx.min.x) + n.y * (n.y > 0 ? bx.max.y : bx.min.y) + n.z * (n.z > 0 ? bx.max.z : bx.min.z) + p.constant < -.12) { v = 0; break; } } if (v && !m.userData.wb && bx.min.distanceTo(bx.max) < .020 * bx.distanceToPoint(eye)) v = 0; } m.layers.mask = v && !m.userData.gone ? 1 : 0; }
  }
  parts(extra) { if (!this._parts) { this._parts = []; const add = o => { if (o.isMesh && !o.material.isShaderMaterial) { if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); if (this.extras(o).kind === 'static') o.userData.wb = o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld); this._parts.push(o); } }; this.group.updateMatrixWorld(true); this.group.traverse(add); extra?.traverse(add); } return this._parts; }
  applyEnv(o) { o.traverse(m => { if (m.isMesh && m.material.isMeshStandardMaterial) { m.material.envMap = this.env; m.material.needsUpdate = true; } }); }
}

/** Common machinery for every escape room. */
export class Theme {
  constructor(game, { seed, level }) { this.game = game; this.seed = seed; this.level = this.built = level; this.shared = {}; this.rand = rng(seed); this.sections = []; this.puzzles = []; this.solved = new Set(); this.anims = []; this.loops = []; this.extra = new THREE.Group(); game.scene.add(this.extra); this.current = 0; this.opened = 0; }
  /** Which rooms can be seen from room i: everything joined to it by open doors. */
  joined(i) { return this.sections.map((_, k) => { for (let a = Math.min(i, k); a < Math.max(i, k); a++) if (!this.gates[a]) return false; return true; }); }
  /** Cut each other room down to what shows through its doorway. A room two doors away only shows if the doors line up. */
  peek(e, i) {
    const cam = this.game.camera; cam.updateWorldMatrix(true, false); const m = PV.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse).elements;
    FR.forEach((p, j) => { if (j > 3) return p.setFromNormalAndCoplanarPoint(cam.getWorldDirection(MC), e); const a = j >> 1, s = j & 1 ? -1 : 1; p.setComponents(m[3] + s * m[a], m[7] + s * m[4 + a], m[11] + s * m[8 + a], m[15] + s * m[12 + a]).normalize(); });
    const off = P => P.length && FR.some((p, j) => P.every(q => p.distanceToPoint(q) < (j > 3 ? -.04 : -.22) * e.distanceTo(q)));      // a doorway behind you, or 13 degrees or more outside the picture
    this.sections.forEach((s, k) => {
      if (!s.group.visible) return; if (this.trim) { const G = this.portals[k < i ? i - 1 : Math.min(i, this.portals.length - 1)]; s.beyond(k === i ? 0 : G[0].x, Math.sign(i - k), this.view[k], e, this.trim === 'tight' && G); } if (k === i) return s.through(e, null, this.view[k]); const G = this.portals[k < i ? i - 1 : i]; const past = (e.x - G[0].x) * Math.sign(k - i) < .15; /* stood in the doorway, or beyond it */ if (past && Math.abs(k - i) === 1) { s.aside = 0; return s.through(e, null, this.view[k]); } const far = this.portals[k < i ? k : k - 1], aside = s.aside = !this.wide && !past && off(G) ? Math.sign(i - k) : 0; if (Math.abs(k - i) === 1) return s.through(e, far, this.view[k], aside);
      const near = this.portals[k < i ? i - 1 : i], c = near.reduce((a, q) => a.addScaledVector(q, .25), new THREE.Vector3()); let see = true; if (!past) near.forEach((q, j) => { const p = NP.setFromCoplanarPoints(e, q, near[(j + 1) % 4]); if (p.distanceToPoint(c) < 0) p.negate(); if (far.every(f => p.distanceToPoint(f) < -.02)) see = false; }); if (see && !aside) s.through(e, far, this.view[k]); else { s.cut = true; for (const m of s.parts(this.view[k])) m.layers.mask = 0; }
    }); this.tidy(e, i);
  }
  /** Things you can pick up aren't part of a room, so hide the ones that are in another room and either not in line with its doorway or too small to matter. */
  tidy(e, i) {
    const n = (this._tick = (this._tick ?? 0) + 1); const L = this._loose ??= new Map(); if (n % 30 === 1 || !L.size) { const now = new Set(); for (const t of this.game.interact.things) if (t.kind === 'item') { now.add(t.o); if (!L.has(t.o)) L.set(t.o, { r: 0, on: true, t }); } for (const o of L.keys()) if (!now.has(o)) L.delete(o); }
    for (const [o, q] of L) { if (!o.visible) continue; if (!q.r || (n + q.at) % 240 === 0) { q.at ??= L.size * 7 % 240; BX.setFromObject(o); q.r = BX.isEmpty() ? .05 : Math.min(9, BX.min.distanceTo(BX.max)); BX.getCenter(q.c ??= new THREE.Vector3()); o.worldToLocal(q.c); }
      const c = PC.copy(q.c).applyMatrix4(o.matrixWorld), k = this.sectionAt(c.x), d = c.distanceTo(e); let on = true;
      if (q.r < 3 && k !== i && !q.t.by) { if (q.r < .020 * d) on = false; else { const g = this.portals[k < i ? k : k - 1]; if (g) { const m = MC.set(0, 0, 0); g.forEach(v => m.addScaledVector(v, .25)); if (e.distanceTo(m) > .7 && (e.x - g[0].x) * Math.sign(k - i) > .15) g.forEach((v, j) => { const p = NP.setFromCoplanarPoints(e, v, g[(j + 1) % 4]); if (p.distanceToPoint(m) < 0) p.negate(); if (p.distanceToPoint(c) < -q.r / 2 - .05) on = false; }); } } }
      if (on !== q.on) { q.on = on; o.traverse(m => { m.layers.mask = on ? 1 : 0; }); }
    }
  }
  /** Keep the floor in front of a swinging door off limits until it has swung, so it never passes through you. */
  guard(i, id, q, sec) { q.off = () => q.clear; (this.guards ??= []).push({ id, q, sec }); this.maps[i].blocks.push(q); }
  easy() { return this.level === 'easy'; } hard() { return this.level === 'hard'; }
  puzzle(id, section, needs, hints, onSolve) { this.puzzles.push({ id, section, needs, hints, onSolve }); }
  /** For things that happen because of where someone stands or what they wave about, not because they pressed something: do it here and on every other player's screen. */
  share(name, id, fn) { this.shared[name] = { id, fn }; return (...a) => { this.game.net.act('c', null, null, name, a); return fn(...a); }; }
  /** Runs now, and again if the difficulty is changed before starting. */
  onLevel(fn) { (this.levelFns ??= []).push(fn); fn(); }
  relevel() { this.levelFns?.forEach(f => f()); }
  open(id) { return !this.solved.has(id); }
  ready(id) { const p = this.puzzles.find(q => q.id === id); return !!p && !this.solved.has(id) && p.needs.every(n => this.solved.has(n)); }
  get next() { return this.puzzles.filter(p => this.ready(p.id)); }
  /** The guide speaks. Hints (`puzzle_1`) are only sound, their words are already on show; the last hint of each puzzle has no recording. */
  speak(id) { if (/_3$/.test(id)) return audio.hush(); const T = this.constructor, say = () => audio.say(`voice/${this.id}/${id}.mp3`, this.owls[this.current]); say(); if (T.lines[id]) this.game.tell({ title: T.voice, text: T.lines[id], say, end: id === 'ending' }); }
  solve(id, instant = false) { if (this.solved.has(id)) return; const g = this.game; if (g.net.replaying) instant = true; g.interact.landAll(); if (this.solved.has(id)) return; const quiet = g.quiet; if (!instant) { g.net.solved(id); g.quiet = false; } const p = this.puzzles.find(q => q.id === id); this.solved.add(id); if (!instant) { audio.play('success', null, .7); this.game.onSolved(p); } const on = g.interact.things.filter(t => t.enabled); p.onSolve?.(instant); for (const t of on) if (!t.enabled) t.done = true; /* finished with, so what was done to it needn't be kept */ for (const w of this.guards ?? []) if (w.id === id) { if (instant) w.q.clear = true; else this.anim(w.sec, () => {}, () => { w.q.clear = true; }); } if (!instant) this.game.save(); this.after?.(id, instant); g.quiet = quiet; }
  /** Tween helper. fn gets 0..1 eased. `end` is when it's due to finish by the clock, so that in a shared game a slow screen can tell it has fallen behind. */
  anim(d, fn, done, delay = 0) { this.anims.push({ t: -delay, d, fn, done, fresh: true, end: this.game.net.clock() + (delay + d) * 1000 }); }
  to(o, { p, q, r, s }, d, instant, done, delay = 0) { const p0 = o.position.clone(), q0 = o.quaternion.clone(), s0 = o.scale.clone(); const q1 = q ?? (r ? q0.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(...r))) : null); const f = k => { if (p) o.position.lerpVectors(p0, p, k); if (q1) o.quaternion.slerpQuaternions(q0, q1, k); if (s) o.scale.lerpVectors(s0, s, k); }; if (instant) { f(1); done?.(); } else this.anim(d, f, done, delay); }
  /** A guide's body faces the part of the room where people stand. One on a perch only ever turns half round, so its feet stay on the bar. */
  greet(o) {
    const k = this.owls.indexOf(o), M = (this.maps?.[k]?.zones ? this.maps : [this.studyMap, this.workshopMap, this.towerMap])[k]; if (!M) return; o.userData.greeted = true; const v = o.getWorldPosition(new THREE.Vector3()), f = new THREE.Vector3(0, 0, 1).applyQuaternion(o.getWorldQuaternion(new THREE.Quaternion())); let sx = 0, sz = 0;
    for (const q of M.zones) for (let x = q[0]; x <= q[1]; x += .2) for (let z = q[2]; z <= q[3]; z += .2) { const dx = x - v.x, dz = z - v.z, d = Math.hypot(dx, dz); if (d < .4 || d > 4.5 || M.blocks.some(b => x > b[0] && x < b[1] && z > b[2] && z < b[3])) continue; sx += dx / d; sz += dz / d; }
    let a = Math.atan2(sx, sz) - Math.atan2(f.x, f.z); a -= Math.round(a / (2 * Math.PI)) * 2 * Math.PI; if (Math.abs(a) < .7) return; if (o.userData.perch) a = Math.abs(a) > Math.PI / 2 ? Math.PI : 0; o.quaternion.premultiply(new THREE.Quaternion().setFromAxisAngle(o.up, a));
  }
  /** The guide turns its head to watch you, and blinks. */
  watchYou(o, e, dt, t) { if (!o.userData.greeted) this.greet(o); for (const q of this.owls) q.visible = q === o; const h = o.userData.head, d = o.worldToLocal(PC.copy(e)); const yaw = Math.max(-1.2, Math.min(1.2, Math.atan2(d.x, d.z))); h.rotation.y += (yaw - h.rotation.y) * Math.min(1, dt * 3); h.rotation.z = .08 * Math.sin(t * .7); const bl = (t % 5.3) < .12 ? .1 : 1; o.userData.eyes.forEach(q => { q.scale.y = (o.userData.eyeY ?? .0125) * bl; }); }
  loop(kind, at, vol) { this.loops.push(audio.loop(kind, at, vol)); }
  /** Each piece of clockwork runs on its own, so one that trips can't stop the rest. */
  tick(dt) { const g = this.game; g.safe('tweens', () => this.step(dt)); g.safe('room', () => this.update?.(dt)); }
  runTicks(dt, t) { const g = this.game, L = this.ticks ?? []; for (let i = 0; i < L.length; i++) try { L[i](dt, t); } catch (e) { g.fault('clockwork ' + i, e); } }
  /** Get to the end of one tween now, and do what comes after it. */
  finish(a) { const net = this.game.net, i = this.anims.indexOf(a); if (i < 0) return; this.anims.splice(i, 1); try { a.fn(1); } catch (e) { this.game.fault('tween', e); } if (a.done) try { net.at(Math.min(a.end, net.clock()), a.done); } catch (e) { this.game.fault('after a tween', e); } }
  /** Move every tween on. One that has only just begun waits for the next frame, so none can finish early by the clock. */
  step(dt) { const net = this.game.net; for (const a of [...this.anims]) { if (a.fresh) { a.fresh = false; continue; } a.t += dt; if (a.t < 0) continue; let k = Math.min(1, a.t / a.d); try { a.fn(ease(k)); } catch (e) { this.game.fault('tween', e); k = 1; /* give up on the movement, but still do what comes after it */ } if (k >= 1) { this.anims.splice(this.anims.indexOf(a), 1); if (a.done) try { net.at(Math.min(a.end, net.clock()), a.done); } catch (e) { this.game.fault('after a tween', e); } } } }
  dispose() {
    this.loops.forEach(l => l.stop()); audio.music(null); const g = this.game;
    const bin = r => { if (!r) return; r.parent?.remove(r); r.traverse(o => { if (!o.geometry) return; o.geometry.dispose(); for (const m of [].concat(o.material ?? [])) { for (const k of ['map', 'normalMap', 'bumpMap', 'roughnessMap', 'metalnessMap', 'alphaMap', 'emissiveMap']) if (m[k]?.isTexture) m[k].dispose(); if (m.uniforms) for (const u of Object.values(m.uniforms)) if (u.value?.isTexture) u.value.dispose(); m.dispose?.(); } }); };
    for (const t of g.interact.things) if (t.kind === 'item') bin(t.o); this.sections.forEach(s => { bin(s.group); s.lm?.dispose(); s.envRT?.dispose(); }); bin(this.extra); this.lights?.forEach(l => g.scene.remove(l)); g.interact.clear();
  }
}
export { flameMesh, shared, Y };
