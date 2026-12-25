import * as THREE from 'three';
import * as audio from '../../core/audio.js';
import { flameMesh } from '../../core/theme.js';
import { Thing, Item, Rotary, Socket, localBounds } from '../../core/interact.js';
import { canvasTex, wrap, paper } from '../../core/ui.js';
import { mat, hoverable, cyl, card, twoSided } from '../../core/props.js';
import { ink, motes, shaft, shared } from '../../core/materials.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const E = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z));
const NUM = ['twelve', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven'];
const RIDDLES = [
  ['TIME', 'You can spend me, waste me or keep me, but never buy me back.'],
  ['MOON', 'I grow thin and fat again without a bite to eat, and every bit of light I give is borrowed.'],
  ['BELL', 'I have one tongue and no words. Strike me and I sing.'],
  ['SAND', 'A desert, a castle and an hour can all be made of me.'],
  ['ECHO', 'I answer every voice in the valley and never start a conversation.'],
  ['DUST', 'I settle down in any house, and the maid chases me out each morning.'],
];
export const words = (h, m) => m === 0 ? `${NUM[h]} o'clock` : m === 15 ? `quarter past ${NUM[h]}` : m === 30 ? `half past ${NUM[h]}` : m === 45 ? `quarter to ${NUM[(h + 1) % 12]}` : m < 30 ? `${{ 5: 'five', 10: 'ten', 20: 'twenty', 25: 'twenty-five' }[m]} past ${NUM[h]}` : `${{ 35: 'twenty-five', 40: 'twenty', 50: 'ten', 55: 'five' }[m]} to ${NUM[(h + 1) % 12]}`;

export function letterTex(w, h, title, body, sign, size = 30) { return canvasTex(w, h, g => { paper(g, w, h); g.fillStyle = '#33200f'; g.textAlign = 'left'; g.font = `${size * 1.25}px Script`; g.fillText(title, w * .09, h * .11); g.font = `${size}px FellItalic`; const n = wrap(g, body, w * .09, h * .11 + size * 2, w * .82, size * 1.28); if (sign) { g.font = `${size * 1.8}px Script`; g.textAlign = 'right'; g.fillText(sign, w * .88, Math.min(h * .95, h * .11 + size * 2 + n * size * 1.28 + size * 1.2)); } }); }
/** A brass key, built from simple parts. Length runs along X, tip at +X. */
export function brassKey(m = mat(0xc99542, .3, 1)) { const g = new THREE.Group(); const add = (o, x, y, z) => { o.position.set(x, y, z); g.add(o); return o; }; add(cyl(.0042, .062, m), .012, 0, 0).rotation.z = Math.PI / 2; for (const [x, y] of [[-.031, .010], [-.031, -.010], [-.042, 0]]) add(new THREE.Mesh(new THREE.TorusGeometry(.0085, .0028, 10, 22), m), x, y, 0); add(cyl(.0062, .005, m), -.018, 0, 0).rotation.z = Math.PI / 2; add(cyl(.006, .004, m), -.006, 0, 0).rotation.z = Math.PI / 2; add(new THREE.Mesh(new THREE.BoxGeometry(.006, .018, .003), m), .038, -.009, 0); add(new THREE.Mesh(new THREE.BoxGeometry(.005, .013, .003), m), .029, -.007, 0); add(new THREE.Mesh(new THREE.BoxGeometry(.012, .004, .003), m), .034, -.017, 0); return hoverable(g); }

export function buildStudy(T, S, view) {
  const g = T.game, R = T.rand; const st = T.study = {};
  T.studyMap = { spawn: { x: .15, z: .45, yaw: 0 }, zones: [[-2.42, 2.75, -2.25, 2.25], [-3.75, -2.3, -.33, .36]], blocks: [[1.72, 2.9, -.78, 1.18], [-1.05, 1.05, -2.6, -1.62], [-2.7, -1.28, -2.6, -1.72], [1.30, 2.12, -2.6, -1.86], [-1.50, -.48, -1.52, -.56], [-.66, .06, -.94, -.30], [-2.8, -1.98, 1.4, 2.6], [.72, 1.98, 1.62, 2.6], [2.1, 2.9, 1.6, 2.6], [.86, 1.2, -1.8, -1.46], [-2.75, -1.15, .30, .80]] };
  T.studyMap.blocks.at(-1).off = () => !T.gates[0]; T.studyMap.zones[1].open = () => T.gates[0];
  // hearth, sky, dust
  const f = S.pos('fire'); for (let i = 0; i < 3; i++) { const m = flameMesh(.42 - i * .06, .50 - i * .09, i * .31); m.position.set(f.x + [0, -.15, .16][i], f.y - .05, f.z + [0, .05, .03][i]); view.add(m); }
  view.add(motes(70, new THREE.Box3(V(-2.6, .4, -2.2), V(2.8, 2.9, 2.2)), { size: 5, opacity: .35 })); const beam = shaft(1.5, 1.7, 3.3, 0x7f9fff, .055); beam.position.set(3.0, 1.85, .2); beam.lookAt(V(3.0 - 3, 1.85 - 1.9, .2 - 1.0)); view.add(beam);
  for (const n of ['lampA', 'lampB']) { const o = S.nodes[n + '_glass']; if (o) o.renderOrder = 4; }

  // ---- 1. the photograph and the grandfather clock
  const hr = 1 + R.int(11), mn = [5, 10, 20, 25, 35, 40, 50, 55][R.int(8)]; st.time = [hr, mn];
  const put = (o, node, yaw, y = 0) => { const p = S.pos(node); o.position.set(p.x, p.y + y, p.z); o.quaternion.copy(E(-Math.PI / 2, 0, 0)).premultiply(E(0, yaw, 0)); view.add(o); o.updateMatrixWorld(true); return o; };
  const letter = put(card(.20, .28, letterTex(800, 1120, 'To whoever finds this,', "The house has locked itself, just as I taught it to. If you're reading my desk, then I'm not at it, and you'll need to find your own way through.\n\nBegin with Eleanor. I met her at a minute I've never let go of, and the tall clock by the fire still keeps it for me. Set its hands to that minute and it will give you something.\n\nShe always did keep her secrets behind her.", 'A. Vane', 39)), 'letter', -Math.PI / 2 + .10);
  new Item(g, hoverable(letter), { sound: 'paper', view: [.0, -.02, -.36], offset: [0, .03, -.12] });
  const front = canvasTex(640, 800, (c, w, h) => { paper(c, w, h, [214, 196, 160]); c.save(); c.beginPath(); c.roundRect(48, 48, w - 96, h - 150, 10); c.clip(); const b = c.createLinearGradient(0, 0, 0, h); b.addColorStop(0, '#6d5637'); b.addColorStop(1, '#2e2114'); c.fillStyle = b; c.fillRect(0, 0, w, h); const gl = c.createRadialGradient(330, 290, 40, 330, 320, 330); gl.addColorStop(0, 'rgba(226,196,146,.8)'); gl.addColorStop(1, 'rgba(226,196,146,0)'); c.fillStyle = gl; c.fillRect(0, 0, w, h); c.fillStyle = '#24170d'; c.beginPath(); c.moveTo(120, 710); c.bezierCurveTo(130, 520, 230, 480, 285, 462); c.lineTo(290, 400); c.bezierCurveTo(215, 360, 215, 215, 320, 205); c.bezierCurveTo(395, 200, 425, 260, 418, 300); c.lineTo(440, 335); c.lineTo(418, 345); c.bezierCurveTo(418, 385, 405, 402, 372, 400); c.lineTo(374, 462); c.bezierCurveTo(440, 480, 520, 530, 530, 710); c.fill(); c.beginPath(); c.ellipse(262, 262, 62, 70, -.3, 0, 7); c.fill(); c.beginPath(); c.arc(214, 232, 36, 0, 7); c.fill(); c.strokeStyle = '#e8d2a4'; c.lineWidth = 5; c.beginPath(); c.ellipse(330, 476, 52, 13, 0, 0, Math.PI); c.stroke(); c.fillStyle = '#f2e2bd'; c.beginPath(); c.arc(330, 494, 9, 0, 7); c.fill(); c.restore(); c.strokeStyle = '#a5844e'; c.lineWidth = 3; c.strokeRect(44, 44, w - 88, h - 142); c.fillStyle = '#3a2513'; c.font = '56px Script'; c.textAlign = 'center'; c.fillText('Eleanor', w / 2, h - 36); });
  const backText = T.hard() ? `We met on the bridge. Another ${{ 5: 55, 10: 50, 20: 40, 25: 35, 35: 25, 40: 20, 50: 10, 55: 5 }[mn]} minutes and the bells would have rung ${NUM[(hr + 1) % 12]}.` : `We met on the bridge at ${words(hr, mn)}. I have never been on time since.`;
  const back = canvasTex(640, 800, (c, w, h) => { paper(c, w, h, [222, 206, 172]); c.fillStyle = '#3a2513'; c.textAlign = 'center'; c.font = '62px FellItalic'; wrap(c, backText, w / 2, h * .28, w * .78, 80); });
  const photo = put(hoverable(twoSided(.115, .144, front, back)), 'photo', -Math.PI / 2 - .22, .002); st.photo = new Item(g, photo, { sound: 'paper', view: [.0, -.01, -.27], offset: [0, .02, -.10] });

  const hand = (name, steps, sock) => { const o = S.get(name); const wq = o.getWorldQuaternion(new THREE.Quaternion()), ax = V(0, 0, 1).applyQuaternion(wq.clone().invert()); let far = null, fd = 0; const c = o.getWorldPosition(V()), v = V(); o.traverse(m => { if (!m.isMesh) return; const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m.matrixWorld).sub(c); const d = Math.hypot(v.x, v.y); if (d > fd) { fd = d; far = v.clone(); } } }); const rest = Math.atan2(-far.x, far.y); const base = o.quaternion.clone().multiply(new THREE.Quaternion().setFromAxisAngle(ax, -rest)); o.quaternion.copy(base); o.updateMatrixWorld(true); return new Rotary(g, o, { axis: ax, baseQ: base, steps, value: 0, dir: -1, pad: .016, sound: 'tick', len: fd, ...sock }); };
  const check = () => { if (T.ready('clock') && st.hour.value === hr && st.min.value * 5 === mn) T.solve('clock'); };
  st.min = hand('gclock_MinuteHand', 12, { onChange: v => { st.hour && (st.hour.extra = v / 12); }, onRelease: check }); st.hour = hand('gclock_HourHand', 12, { onRelease: check }); st.hour.extra = 0;
  const drawer = S.get('clock_drawer'), key = brassKey(); key.position.copy(S.pos('key')); key.rotation.set(-Math.PI / 2, 0, .5); view.add(key); key.updateMatrixWorld(true); st.key = new Item(g, key, { sound: 'glass', view: [.08, -.08, -.30], offset: [0, .01, -.06], hold: [0, 0, 0] }); st.key.enabled = false; key.visible = false;
  T.puzzle('clock', 0, [], ["The letter talks about Eleanor. Her photograph is on the desk too. Pick it up.", "She keeps her secrets behind her. Turn the photograph over and read the back.", `Set the tall clock's hands to ${words(hr, mn)}. Point at a hand and drag it round, or tap it to click it on.`], inst => {
    st.min.to(mn / 5, null, true); st.hour.to(hr, null, true); st.hour.extra = mn / 60; st.min.enabled = st.hour.enabled = false; key.visible = true; const z0 = drawer.position.z, kz = key.position.z; if (!inst) { audio.bell(64, S.pos('gclock_HourHand'), .8); audio.bell(60, S.pos('gclock_HourHand'), .8, 2.5, .6); audio.play('wood', drawer, .8, .5); }
    const mv = k => { drawer.position.z = z0 + .19 * k; if (!st.key.by && !st.key.socket) { key.position.z = kz + .19 * k; } }; const end = () => { st.key.setHome(V(S.pos('key').x, S.pos('key').y, kz + .19), key.quaternion.clone()); st.key.enabled = true; }; if (inst) { mv(1); end(); } else T.anim(1.1, mv, end, .6);
  });

  // ---- 2. the locked drawer and the violet lens
  const dr = S.get('commode_door01'); const db = localBounds(dr); const fz = db.max.z; const lock = new Socket(g, dr, V(0, (db.min.y + db.max.y) / 2 + .0, fz + .012), { radius: .20, accepts: i => i === st.key, quat: E(0, Math.PI / 2, 0), sound: 'ratchet', onPut: (it, inst) => { it.enabled = false; if (!inst) T.solve('drawer'); } });
  const esc = new THREE.Group(); { const m = mat(0xb98238, .35, 1), d = mat(0x070504, .9, 0); const p = cyl(.017, .004, m); p.rotation.x = Math.PI / 2; const h1 = cyl(.0045, .0045, d); h1.rotation.x = Math.PI / 2; h1.position.set(0, .003, .001); const h2 = new THREE.Mesh(new THREE.BoxGeometry(.004, .011, .0045), d); h2.position.set(0, -.003, .001); esc.add(p, h1, h2); } hoverable(esc); esc.position.set(0, (db.min.y + db.max.y) / 2, fz + .001); dr.add(esc); st.lockThing = new Thing(g, esc, { pad: .04, onPress: () => { audio.play('ratchet', esc, .7); g.toast('Locked. The keyhole is small and made of brass.', 4); } });
  const lens = S.get('lens'); st.lensNode = lens;
  const lb = localBounds(lens); const ls = lb.getSize(V()); st.lens = null;
  T.puzzle('drawer', 0, ['clock'], ["The clock gave you a small brass key. Something in this room has a brass keyhole.", "Try the top drawer of the dark chest to the left of the fire.", "Hold the key and point it at the keyhole in the top drawer, then let go."], inst => {
    if (st.key.by) { st.key.by.held = null; st.key.by = null; } st.key.enabled = false; key.visible = true; if (!st.key.socket || !lock.item) { lock.item = null; lock.put(st.key, true); } dr.attach(key); st.lockThing.enabled = false; lens.visible = true; const z0 = dr.position.z; const go = k => { dr.position.z = z0 + .20 * k; }; dr.attach(lens);
    if (!inst) { audio.play('unlock', dr); audio.play('wood', dr, .8, .45); const kq = key.quaternion.clone(); T.anim(.4, k => { key.quaternion.copy(E(0, 0, -Math.PI / 2 * k)).multiply(kq); }); }
    const end = () => { st.lens.setHome(lens.getWorldPosition(V()), lens.getWorldQuaternion(new THREE.Quaternion())); g.scene.attach(lens); st.lens.enabled = true; }; if (inst) { go(1); dr.updateMatrixWorld(true); end(); } else T.anim(1, go, end, .5);
  });
  buildLens(T, S, st, dr, db);

  // ---- 3. the riddle casket
  const cq = S.get('casket'); const letters = 'ABCDEFGHIKLMNOPRSTUVWY'; const rid = R.pick(RIDDLES); st.word = rid[0]; st.drums = [];
  const pool = [0, 1, 2, 3].map(i => { const s = new Set([rid[0][i]]); while (s.size < 8) s.add(letters[R.int(letters.length)]); return R.shuffle([...s]); });
  const brass = mat(0xc99542, .3, 1);
  pool.forEach((L, i) => { let start = R.int(8); if (L[start] === rid[0][i]) start = (start + 1) % 8; const t = canvasTex(1024, 128, (c, w, h) => { c.fillStyle = '#c39a52'; c.fillRect(0, 0, w, h); for (let k = 0; k < 8; k++) { c.fillStyle = k % 2 ? '#c9a35d' : '#bd9249'; c.fillRect(k * 128, 0, 128, h); c.fillStyle = '#1c0f05'; c.font = '700 92px Cinzel'; c.textAlign = 'center'; c.save(); c.translate(k * 128 + 64, 64); c.rotate(Math.PI / 2); c.fillText(L[k], 0, 32); c.restore(); c.fillStyle = 'rgba(60,34,8,.6)'; c.fillRect(k * 128 - 2, 0, 4, h); } }); const m = new THREE.MeshStandardMaterial({ map: t, roughness: .38, metalness: .55 }); m.userData.hover = { value: 0 }; const d = new THREE.Group(); const c = new THREE.Mesh(new THREE.CylinderGeometry(.031, .031, .040, 40, 1), [m, brass, brass]); c.rotation.z = Math.PI / 2; d.add(c); d.position.set((i - 1.5) * .050, .068, .121); cq.add(d); hoverable(d);
    // face k sits at angle (k+.5)/8 round the drum; turn it to face the player
    const off = u => { const a = (u + .5) / 8 * 2 * Math.PI; return a; }; d.userData.L = L; const r = new Rotary(g, d, { axis: V(1, 0, 0), steps: 8, value: start, mode: 'drum', radius: .031, dir: DRUM_DIR, baseQ: E(DRUM_OFF, 0, 0), pad: .004, sound: 'click', onRelease: () => { if (T.ready('casket') && st.drums.every((q, j) => q.o.userData.L[q.value] === rid[0][j])) T.solve('casket'); } }); st.drums.push(r); });
  const tag = card(.17, .12, canvasTex(1020, 720, (c, w, h) => { paper(c, w, h); c.fillStyle = '#33200f'; c.textAlign = 'center'; c.font = '66px FellItalic'; const n = wrap(c, rid[1], w / 2, 190, w * .84, 82); c.font = '46px Cinzel'; c.fillText('FOUR LETTERS', w / 2, 230 + n * 82); })); tag.position.set(0, .004 - .005, .235); cq.add(tag); tag.updateMatrixWorld(true); view.attach(tag); tag.quaternion.copy(cq.getWorldQuaternion(new THREE.Quaternion()).multiply(E(-Math.PI / 2, 0, 0))); tag.position.y = cq.getWorldPosition(V()).y + .012; tag.updateMatrixWorld(true); new Item(g, hoverable(tag), { sound: 'paper', view: [0, 0, -.26] });
  const lid = S.get('casket_lid'); const books = S; st.books = [];
  T.puzzle('casket', 0, [], ["The little chest on the round table has letters on its lock, and a card beside it.", "Read the card. The answer is a word of four letters.", `Turn the four letter wheels until they read ${rid[0]}.`], inst => {
    st.drums.forEach((q, j) => { q.to(q.o.userData.L.indexOf(rid[0][j]), null, true); q.enabled = false; }); const q0 = lid.quaternion.clone(); const go = k => lid.quaternion.copy(q0).multiply(E(LID_SIGN * 1.75 * k, 0, 0)); st.missing.o.visible = true; const end = () => { st.missing.enabled = true; }; if (inst) { go(1); end(); } else { audio.play('unlock', lid); audio.play('wood', lid, .4, .3); T.anim(.9, go, end, .3); }
  });

  // ---- 4. the red volumes
  const idx = R.shuffle([0, 1, 2, 3, 4, 5, 6]); const seq = idx.slice(0, 4); st.seq = seq; const miss = seq[R.int(4)]; st.missI = miss; const roman = ['I', 'II', 'III', 'IV']; st.pulled = [];
  for (let i = 0; i < 7; i++) {
    const o = S.get(`redbook_${i}`); const home = o.position.clone(); const b = { i, o, home, out: 0 }; st.books.push(b); const k = seq.indexOf(i);
    const it = canvasTex(256, 384, (c, w, h) => { c.strokeStyle = c.fillStyle = '#fff'; c.textAlign = 'center'; if (k >= 0) { c.font = '700 150px Cinzel'; c.fillText(roman[k], w / 2, h * .62); c.lineWidth = 8; c.beginPath(); c.moveTo(40, 70); c.lineTo(w - 40, 70); c.moveTo(40, h - 70); c.lineTo(w - 40, h - 70); c.stroke(); } else { c.lineWidth = 12; c.beginPath(); c.arc(w / 2, h / 2, 44, 0, 7); c.stroke(); c.beginPath(); c.arc(w / 2, h / 2, 10, 0, 7); c.fill(); } });
    const p = new THREE.Mesh(new THREE.PlaneGeometry(.044, .066), ink(it)); p.position.set(.1025 + .0085, .165, 0); p.rotation.y = Math.PI / 2; p.renderOrder = 9; o.add(p);
    if (i === miss) { st.gap = { p: home.clone(), q: o.quaternion.clone() }; continue; }
    b.thing = new Thing(g, o, { pad: .006, onPress: () => pull(b) });
  }
  const mb = st.books[miss]; { const o = mb.o; const w = cq.localToWorld(V(-.02, .034, .0)); const parent = o.parent; o.position.copy(parent.worldToLocal(w)); o.quaternion.copy(cq.getWorldQuaternion(new THREE.Quaternion())).multiply(E(0, 0, Math.PI / 2)).multiply(E(Math.PI / 2, 0, 0)); o.scale.setScalar(.86); o.position.copy(parent.worldToLocal(cq.localToWorld(V(.123, .040, .0)))); o.updateMatrixWorld(true); }
  st.missing = new Item(g, mb.o, { hold: [0, -Math.PI / 2, 0], view: [.05, -.12, -.42], offset: [0, -.08, -.10] }); st.missing.enabled = false; mb.o.visible = false;
  const parentCase = S.group; const slot = new Socket(g, parentCase, st.gap.p.clone(), { radius: .30, quat: st.gap.q, accepts: i => i === st.missing, sound: 'wood', onPut: (it, inst) => { mb.o.scale.setScalar(1); it.enabled = false; mb.thing ??= new Thing(g, mb.o, { pad: .006, onPress: () => pull(mb) }); mb.thing.enabled = true; if (!inst) T.solve('volume'); } });
  function pull(b) { if (b.busy) return; if (!T.solved.has('volume')) { audio.play('wood', b.o, .4); const x0 = b.home.x; b.busy = true; T.anim(.35, k => { b.o.position.x = x0 + .05 * Math.sin(Math.PI * k); }, () => { b.busy = false; }); g.toast('It tips and drops back. The red set has a gap in it.', 4); return; }
    b.busy = true; b.out = 1; audio.play('ratchet', b.o); T.anim(.3, k => { b.o.position.x = b.home.x + .075 * k; }, () => { b.busy = false; if (seq[st.pulled.length] === b.i) { st.pulled.push(b.i); if (st.pulled.length === 4) T.solve('books'); } else { audio.play('wrong', b.o, .7); const back = st.books.filter(q => q.out); st.pulled = []; back.forEach(q => { q.out = 0; q.busy = true; const x = q.o.position.x; T.anim(.35, k => { q.o.position.x = x + (q.home.x - x) * k; }, () => { q.busy = false; }, .25); }); } }); }
  T.puzzle('volume', 0, ['casket'], ["That red book has brothers. There's a gap where it belongs.", "Look along the bookshelves on the far wall for the red spines, and for a space the same size.", "Hold the red book, point it at the empty space on the shelf and let go."], inst => { if (st.missing.by) { st.missing.by.held = null; st.missing.by = null; } mb.o.visible = true; if (!slot.item) slot.put(st.missing, inst || true); });
  const sc = S.get('secret_case'); st.books.forEach(b => { b.inCase = b.o.userData.case === 'M'; });
  T.puzzle('books', 0, ['drawer', 'volume'], ["The lens from the drawer sees a colour you can't. Try looking at the red books through it.", "Four red books carry a number in violet ink. Pull them in order.", 'Hold the lens up to the red spines. Pull the one marked I, then II, III and IV.'], inst => {
    st.books.forEach(b => { if (b.thing) b.thing.enabled = false; if (b.inCase) sc.attach(b.o); }); const q0 = sc.quaternion.clone(); const go = k => sc.quaternion.copy(q0).multiply(E(0, CASE_SIGN * 1.60 * k, 0)); const fin = () => T.openGate(0); if (inst) { go(1); fin(); } else { T.sections[1].group.visible = T.view[1].visible = true; audio.play('bigdoor', sc); T.anim(3.2, go, () => { fin(); T.speak('workshop'); }, .5); }
  });
  T.onTick(() => { if (st.hour.extra !== st.hour.was) { st.hour.was = st.hour.extra; } });
}
const DRUM_DIR = 1, DRUM_OFF = 0, LID_SIGN = -1, CASE_SIGN = -1;

function buildLens(T, S, st, dr, db) {
  const g = T.game, lens = st.lensNode; const b = localBounds(lens), s = b.getSize(V()); st.lensInfo = { min: b.min.toArray(), max: b.max.toArray() };
  st.lens = new Item(g, lens, { sound: 'glass' }); st.lens.enabled = false; lens.visible = false;
}
