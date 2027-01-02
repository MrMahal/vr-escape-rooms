import * as THREE from 'three';
import * as audio from '../../core/audio.js';
import { flameMesh } from '../../core/theme.js';
import { Thing, Item, Rotary, Socket } from '../../core/interact.js';
import { canvasTex } from '../../core/ui.js';
import { mat, hoverable, card } from '../../core/props.js';
import { motes } from '../../core/materials.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const E = (x, y, z) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z));
export const plate = (w, h, text, size = 64, px = 1024) => canvasTex(px, Math.round(px * h / w), (g, W, H) => { const b = g.createLinearGradient(0, 0, W, H); b.addColorStop(0, '#c79a4d'); b.addColorStop(.5, '#dcb667'); b.addColorStop(1, '#a87f3a'); g.fillStyle = b; g.fillRect(0, 0, W, H); g.strokeStyle = '#3a2408'; g.lineWidth = 5; g.strokeRect(14, 14, W - 28, H - 28); g.fillStyle = '#2a1804'; g.textAlign = 'center'; const L = text.split('\n'); g.font = `700 ${size}px Cinzel`; while (Math.max(...L.map(t => g.measureText(t).width)) > W - 64) g.font = `700 ${--size}px Cinzel`; L.forEach((t, i) => g.fillText(t, W / 2, H / 2 + size * .35 + (i - (L.length - 1) / 2) * size * 1.25)); });
const COL = ['#e0392e', '#f2a02c', '#3fae56', '#3f7fe0', '#a35fd6'], NOTES = [67, 70, 72, 75, 79];

export function buildWorkshop(T, S, view) {
  const g = T.game, R = T.rand, st = T.shop = {}; const at = (o, n, yaw = 0) => { o.position.copy(S.pos(n)); o.quaternion.copy(E(0, yaw, 0)); view.add(o); o.updateMatrixWorld(true); return o; };
  T.workshopMap = { spawn: { x: -4.25, z: 0, yaw: Math.PI / 2 }, zones: [[-8.45, -3.65, -2.15, 2.15], [-9.8, -8.4, .72, 1.28]], blocks: [[-8.8, -7.6, 1.62, 2.6], [-7.4, -5.6, 1.98, 2.6], [-5.5, -4.45, 1.85, 2.6], [-4.8, -3.75, 1.7, 2.6], [-3.95, -3.2, .95, 2.4], [-4.2, -3.2, -2.3, -.9], [-8.2, -5.75, -2.6, -1.70], [-8.8, -7.8, -2.6, -1.6], [-4.8, -4.1, -2.6, -1.74], [-5.62, -5.18, -2.3, -1.76], [-6.65, -5.45, -.70, .50]] };
  T.workshopMap.zones[1].open = () => T.gates[1];
  view.add(motes(60, new THREE.Box3(V(-8.5, .3, -2.2), V(-3.6, 3, 2.2)), { size: 5, opacity: .3 })); S.glow.value = .55; st.power = .55;

  // ---- 5. steam
  const sol = [0, 1, 2].map(() => 1 + R.int(4)), start = sol.map(v => { let s = R.int(5); if (Math.abs(s - v) < 2) s = v > 2 ? 0 : 4; return s; }); const mix = v => [v[0] + v[1], v[1] + v[2], v[0] + v[2]]; const goal = mix(sol); const ang = v => (.75 - v / 8 * 1.5) * Math.PI; st.valves = []; st.needles = [];
  for (let i = 0; i < 3; i++) {
    const face = canvasTex(512, 512, c => { c.fillStyle = '#efe3c4'; c.beginPath(); c.arc(256, 256, 256, 0, 7); c.fill(); c.lineCap = 'butt'; c.lineWidth = 46; c.strokeStyle = '#c24a3a'; const A = v => -ang(v); c.beginPath(); c.arc(256, 256, 178, A(0) - .06, A(8) + .06); c.stroke(); c.strokeStyle = '#2f9a4c'; c.beginPath(); c.arc(256, 256, 178, A(goal[i] - .46), A(goal[i] + .46)); c.stroke(); c.strokeStyle = '#24170c'; c.lineWidth = 7; for (let k = 0; k <= 8; k++) { const a = A(k); c.beginPath(); c.moveTo(256 + 150 * Math.cos(a), 256 + 150 * Math.sin(a)); c.lineTo(256 + 206 * Math.cos(a), 256 + 206 * Math.sin(a)); c.stroke(); } c.fillStyle = '#24170c'; c.font = '600 44px Cinzel'; c.textAlign = 'center'; c.fillText('STEAM', 256, 400); });
    const f = at(new THREE.Mesh(new THREE.CircleGeometry(.116, 40), new THREE.MeshStandardMaterial({ map: face, roughness: .5 })), `gauge${i}`, Math.PI); f.position.z -= .001; const n = new THREE.Group(); const nm = mat(0x140c06, .4, .3); const bar = new THREE.Mesh(new THREE.BoxGeometry(.082, .0055, .002), nm); bar.position.x = .030; const hub = new THREE.Mesh(new THREE.CircleGeometry(.011, 18), nm); hub.position.z = .002; n.add(bar, hub); n.position.z = .004; f.add(n); st.needles.push({ n, v: 0 });
    const w = S.get(`valve${i}`); st.valves.push(new Rotary(g, w, { axis: V(0, 0, -1), steps: 8, limits: [0, 4], value: start[i], dir: -1, pad: .02, sound: 'ratchet', onChange: () => audio.play('steam', w, .35), onRelease: () => { if (T.ready('valves') && mix(st.valves.map(q => q.value)).every((v, k) => v === goal[k])) T.solve('valves'); } }));
  }
  at(card(1.50, .095, plate(1.5, .095, 'KEEP ALL THREE IN THE GREEN', 60, 1600), { roughness: .4, metalness: .5 }), 'gplate', Math.PI);
  T.puzzle('valves', 1, [], ["The workshop's asleep because the boiler isn't steady. Look at the three gauges above the red wheels.", 'Each wheel moves two of the gauges. Turn one a little and watch which needles follow.', `Every wheel has five settings. From fully closed, open them ${sol[0]}, ${sol[1]} and ${sol[2]} notches from left to right as you face them.`], inst => {
    st.valves.forEach((q, i) => { q.to(sol[i], null, true); q.enabled = false; }); st.power = 1; if (!inst) { audio.play('steam', S.pos('gauge1')); T.speak('gears'); } trainCheck();
  });
  const order = [2, 1, 0]; T.puzzles.at(-1).hints[2] = `Every wheel has five settings. Facing them, from fully closed, open the left wheel ${sol[order[0]]}, the middle wheel ${sol[order[1]]} and the right wheel ${sol[order[2]]}.`;

  // ---- 6. gears
  const N = { D: 14, A: 22, B: 12, C: 18, O: 16 }, seq = ['D', 'A', 'B', 'C', 'O']; const spots = R.shuffle([0, 1, 2]); st.gears = {}; st.pegs = {}; st.theta = 0; const node = k => S.get('gear' + k);
  ['A', 'B', 'C'].forEach((k, i) => { const o = node(k); o.position.copy(S.pos(`loose${spots[i]}`)).add(V(0, .016, 0)); o.quaternion.copy(E(-Math.PI / 2, 0, 0)); o.updateMatrixWorld(true); const it = st.gears[k] = new Item(g, o, { sound: 'glass', view: [.05, -.06, -.46], offset: [0, .02, -.16] }); it.k = k; });
  ['A', 'B', 'C'].forEach(k => { st.pegs[k] = new Socket(g, view, S.pos('peg' + k), { radius: .13, accepts: i => !!i.k && 'ABC'.includes(i.k), sound: 'ratchet', onPut: (it, inst) => { if (it.k !== k) { audio.play('wrong', it.o, .7); g.toast(N[it.k] > N[k] ? "Too big. Its teeth jam against its neighbours." : "Too small. Its teeth don't reach.", 4); T.anim(.65, () => {}, () => { if (st.pegs[k].item === it && !it.by) { st.pegs[k].item = null; it.socket = null; it.goHome(.6); } }); return; } it.locked = true; it.enabled = false; if (!inst) trainCheck(); } }); });
  function trainCheck() { if (T.ready('gears') && ['A', 'B', 'C'].every(k => st.pegs[k].item?.k === k)) T.solve('gears'); }
  T.puzzle('gears', 1, ['valves'], ["The engine's turning now, but its power goes nowhere. Look at the board above the bench.", 'Three gears are lying on the bench and three pegs are empty. Match the size of each gear to the space round a peg.', 'From left to right: the largest gear, then the smallest, then the middle one.'], inst => {
    ['A', 'B', 'C'].forEach(k => { const it = st.gears[k]; if (it.by) { it.by.held = null; it.by = null; } if (st.pegs[k].item !== it) { if (it.socket) it.socket.item = null; if (st.pegs[k].item) { const w = st.pegs[k].item; w.socket = null; w.goHome(); } st.pegs[k].item = null; it.enabled = true; st.pegs[k].put(it, true); } it.enabled = false; }); st.arms.forEach(a => { a.enabled = true; }); if (!inst) { audio.play('ratchet', S.pos('pegB')); T.speak('orrery'); }
  });
  const pegP = Object.fromEntries(seq.map(k => [k, S.pos('peg' + k)]));
  T.onTick(dt => {
    const target = st.power; S.glow.value += (target - S.glow.value) * Math.min(1, dt * 1.6); const v = mix(st.valves.map(q => (q.shown / q.step))); st.needles.forEach((q, i) => { q.v += (v[i] - q.v) * Math.min(1, dt * 5); q.n.rotation.z = ang(q.v) + .012 * Math.sin(performance.now() * .013 + i * 2); });
    if (T.solved.has('valves')) st.theta += dt * .55; let th = st.theta, prev = null; for (const k of seq) { const o = node(k); if (prev) { const p = pegP[prev], c = pegP[k], phi = Math.atan2(c.y - p.y, c.x - p.x); const u = (phi - th) * N[prev] / (2 * Math.PI); th = phi + Math.PI - (.5 - u) * 2 * Math.PI / N[k]; } if (k !== 'D' && k !== 'O' && !st.gears[k].locked) { break; } if (k !== 'D' && k !== 'O' && st.gears[k].fly) break; o.rotation.set(0, 0, th); prev = k; }
    if (T.solved.has('gears') && !T.solved.has('orrery')) { const s = S.get('orr_sun'); s.rotation.y += dt * .5; }
  });

  // ---- 7. the orrery and the chalk sky
  const pos = R.shuffle([0, 1, 2, 3, 4, 5, 6, 7]).slice(0, 3); const names = ['blue planet with its moon', 'red giant', 'green ringed planet']; const clock = ['straight at the door', 'ahead and to the right', 'to the right', 'back and to the right', 'straight back', 'back and to the left', 'to the left', 'ahead and to the left'];
  const board = canvasTex(1100, 1020, (c, W, H) => {
    c.fillStyle = '#2b3a34'; c.fillRect(0, 0, W, H); for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(235,240,230,${Math.random() * .02})`; c.save(); c.translate(Math.random() * W, Math.random() * H); c.rotate(Math.random() * 3); c.fillRect(-160, -26, 320, 52); c.restore(); }
    const cx = W / 2, cy = H / 2 + 46, rad = [140, 235, 335]; const chalk = (col, w, f) => { for (let k = 0; k < 3; k++) { c.strokeStyle = col; c.globalAlpha = .45; c.lineWidth = w * (.6 + Math.random() * .6); c.save(); c.translate((Math.random() - .5) * 2.4, (Math.random() - .5) * 2.4); c.beginPath(); f(); c.stroke(); c.restore(); } c.globalAlpha = 1; }; const W1 = '#eef0e4';
    rad.forEach(r => { c.setLineDash([14, 10]); chalk(W1, 3, () => c.arc(cx, cy, r, 0, 7)); c.setLineDash([]); }); c.fillStyle = 'rgba(250,214,110,.85)'; c.beginPath(); c.arc(cx, cy, 36, 0, 7); c.fill(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; chalk('#fad66e', 5, () => { c.moveTo(cx + 46 * Math.cos(a), cy + 46 * Math.sin(a)); c.lineTo(cx + 64 * Math.cos(a), cy + 64 * Math.sin(a)); }); }
    chalk(W1, 8, () => { c.moveTo(cx, cy - 372); c.lineTo(cx, cy - 436); c.moveTo(cx - 24, cy - 408); c.lineTo(cx, cy - 438); c.lineTo(cx + 24, cy - 408); }); c.fillStyle = W1; c.font = '40px FellItalic'; c.textAlign = 'center'; c.fillText('towards the great door', cx, cy - 462);
    pos.forEach((k, i) => { const a = -Math.PI / 2 + k * Math.PI / 4, x = cx + rad[i] * Math.cos(a), y = cy + rad[i] * Math.sin(a), s = [30, 46, 38][i]; c.fillStyle = '#2b3a34'; c.beginPath(); c.arc(x, y, s + 12, 0, 7); c.fill(); c.fillStyle = ['rgba(120,170,235,.9)', 'rgba(230,110,84,.9)', 'rgba(120,205,140,.9)'][i]; c.beginPath(); c.arc(x, y, s, 0, 7); c.fill(); chalk(W1, 4, () => c.arc(x, y, s, 0, 7)); if (i === 0) { c.fillStyle = W1; c.beginPath(); c.arc(x + 48, y - 20, 11, 0, 7); c.fill(); } if (i === 2) chalk('#fad66e', 6, () => c.ellipse(x, y, s * 1.8, s * .5, -.3, 0, 7)); });
    c.fillStyle = W1; c.font = '38px FellItalic'; c.textAlign = 'left'; c.fillText('the sky on the night we met', 46, H - 34);
  });
  at(new THREE.Mesh(new THREE.PlaneGeometry(1.08, 1.0), new THREE.MeshStandardMaterial({ map: board, roughness: .95 })), 'chart');
  const arc = () => T.ready('orrery') && st.arms.every((a, i) => a.value === pos[i]) && T.solve('orrery');
  st.arms = [0, 1, 2].map(i => { let s = R.int(8); if (s === pos[i]) s = (s + 3) % 8; const a = new Rotary(g, S.get(`arm${i}`), { axis: V(0, 1, 0), steps: 8, value: s, dir: -1, pad: .012, sound: 'tick', twist: false, onRelease: arc }); a.enabled = false; return a; });
  const stuck = new Thing(g, S.get('orr_sun'), { pad: .03, onPress: () => { if (!T.solved.has('gears')) { audio.play('ratchet', S.pos('owl'), .5); g.toast("The planets won't budge. Nothing's driving them yet.", 4); } } });
  const esc = S.get('escapement'); esc.visible = false; st.esc = new Item(g, esc, { hold: [Math.PI / 2, 0, 0], view: [.03, -.05, -.30], offset: [0, .02, -.10], sound: 'glass' }); st.esc.enabled = false; st.esc.isEsc = true;
  T.puzzle('orrery', 1, ['gears'], ['The orrery is awake: its planets will move now. Somewhere in this room is a drawing of the sky it\'s looking for.', 'Copy the chalkboard. The arrow on the board and the arrow on the rim of the table both point at the great door.', `Stand with the great door ahead of you. ${names.map((n, i) => `Point the ${n} ${clock[pos[i]]}`).join('. ')}.`], inst => {
    st.arms.forEach((a, i) => { let t = pos[i]; a.to(t, null, true); a.enabled = false; }); stuck.enabled = false; esc.visible = true; const sun = S.get('orr_sun'), y0 = sun.position.y; const end = () => { st.esc.enabled = true; }; if (inst) { sun.position.y = y0 + .17; end(); } else { audio.play('magic', sun); audio.play('wood', sun, .4, .3); T.anim(1.4, k => { sun.position.y = y0 + .17 * k; }, end, .4); T.speak('escapement'); } lamps(inst);
  });

  // ---- 8. the music box and the bells
  let len = 5; const all = []; while (all.length < 6) { const n = R.int(5); if (n !== all.at(-1)) all.push(n); } let tune = all; T.onLevel(() => { len = T.easy() ? 4 : T.hard() ? 6 : 5; tune = all.slice(0, len); st.tune = tune; }); st.heard = [];
  const pins = [0, 1, 2, 3, 4].map(i => { const m = new THREE.MeshStandardMaterial({ color: COL[i], emissive: COL[i], emissiveIntensity: .12, roughness: .2 }); const o = new THREE.Mesh(new THREE.SphereGeometry(.014, 18, 12), m); return at(o, `pin${i}`); }); const flash = i => { pins[i].material.emissiveIntensity = 3.2; T.anim(.42, k => { pins[i].material.emissiveIntensity = 3.2 - 3.08 * k; }); };
  const crank = S.get('crank'); const cq0 = crank.quaternion.clone(); st.playing = false;
  st.play = () => { if (st.playing) return; st.playing = true; const step = .62; T.anim(step * len + .2, k => { crank.quaternion.copy(cq0).multiply(E(k * Math.PI * 2 * 3, 0, 0)); }, () => { st.playing = false; }); tune.forEach((n, i) => T.anim(.01, () => {}, () => { flash(n); audio.pluck(NOTES[n] + 12, pins[n], 1); }, i * step + .15)); };
  st.crank = new Thing(g, crank, { pad: .045, onPress: st.play });
  st.bells = [0, 1, 2, 3, 4].map(i => { const o = S.get(`bell${i}`); const q0 = o.quaternion.clone(); let sw = 0; return new Thing(g, o, { pad: .012, onPress: () => { audio.bell(NOTES[i], o, .9); sw++; const me = sw; T.anim(1.3, k => { if (me === sw) o.quaternion.copy(q0).multiply(E(0, 0, .22 * Math.sin(k * 20) * (1 - k))); }); if (!T.ready('bells')) return; st.heard.push(i); if (st.heard.length > len) st.heard.shift(); if (st.heard.length === len && st.heard.every((v, k) => v === tune[k])) T.anim(.01, () => {}, () => T.solve('bells'), .7); } }); });
  const cn = ['red', 'amber', 'green', 'blue', 'violet'];
  T.puzzle('bells', 1, [], ['The little box on the table by the way in has a crank. Give it a turn.', 'Each note lights a coloured stud, and the five bells wear the same colours. Play the tune back.', ''], inst => { if (!inst) tune.forEach((n, i) => audio.bell(NOTES[n], st.bells[n].o, .4, 1.4, i * .16)); lamps(inst); });
  const bellP = T.puzzles.at(-1); T.onLevel(() => { bellP.hints[2] = `Ring the bells in this order: ${tune.map(n => cn[n]).join(', ')}.`; });

  // ---- the clock-face door
  const lamp = (n, sun) => { const t = canvasTex(256, 256, c => { c.fillStyle = '#0d0805'; c.beginPath(); c.arc(128, 128, 126, 0, 7); c.fill(); c.fillStyle = '#fff'; if (sun) { c.beginPath(); c.arc(128, 128, 48, 0, 7); c.fill(); c.lineWidth = 13; c.strokeStyle = '#fff'; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; c.beginPath(); c.moveTo(128 + 62 * Math.cos(a), 128 + 62 * Math.sin(a)); c.lineTo(128 + 92 * Math.cos(a), 128 + 92 * Math.sin(a)); c.stroke(); } } else { c.beginPath(); c.moveTo(128, 214); c.quadraticCurveTo(60, 200, 66, 170); c.bezierCurveTo(80, 160, 74, 60, 128, 52); c.bezierCurveTo(182, 60, 176, 160, 190, 170); c.quadraticCurveTo(196, 200, 128, 214); c.fill(); } }); const o = at(new THREE.Mesh(new THREE.CircleGeometry(.082, 32), new THREE.MeshBasicMaterial({ map: t, color: 0x3a2a18, toneMapped: false })), n, Math.PI / 2); return o; };
  st.lamps = [lamp('lampSun', true), lamp('lampMoon', false)]; at(card(.60, .115, plate(.6, .115, 'WHEN HEAVEN TURNS\nAND THE BELLS AGREE', 72, 1024), { roughness: .4, metalness: .5 }), 'plaque', Math.PI / 2);
  const door = S.get('great_door'); new Thing(g, door, { pad: 0, onPress: () => { if (!T.gates[1]) { audio.play('drop', door, .8); g.toast('No handle and no keyhole. Two lamps above it are waiting for something.', 5); } } }); const dt0 = g.interact.things.at(-1);
  function lamps(inst) {
    const s = T.solved.has('orrery'), b = T.solved.has('bells'); if (s) st.lamps[0].material.color.set(0xffd27a); if (b) st.lamps[1].material.color.set(0xffd27a); if (!(s && b) || st.opened) return; st.opened = true; dt0.enabled = false; const p0 = door.position.clone(), q0 = door.quaternion.clone(); const go = k => { door.position.z = p0.z - 1.95 * k; door.quaternion.copy(E(-1.95 / 1.27 * k, 0, 0)).multiply(q0); };
    if (inst) { go(1); T.openGate(1); } else { T.sections[2].group.visible = T.view[2].visible = true; audio.play('bigdoor', door, 1, 1.0); T.anim(3.4, go, () => { T.openGate(1); T.speak('tower'); }, 1.2); }
  }
  T.beds = () => { T.loop('machine', S.pos('gauge1'), .35); T.loop('fire', S.pos('boilerfire'), .4); T.towerBeds?.(); };
}
