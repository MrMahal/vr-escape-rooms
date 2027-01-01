import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { octopus, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './galleon/script.js';
import { buildHold } from './galleon/hold.js';
import { buildGuns } from './galleon/guns.js';
import { buildCabin } from './galleon/cabin.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Galleon extends Theme {
  static id = 'galleon'; static lines = LINES; static voice = 'Inky'; static title = 'Pirate Galleon'; static guide = 'Inky the octopus'; static guideName = 'the octopus in the jar';
  static blurb = "The Sea Magpie lies at anchor in a quiet moonlit cove, and her crew have all gone ashore. Captain Morwenna Flint has hidden her treasure somewhere on board, and promised a share of it to anyone clever enough to find it before the tide turns. A small octopus in a jar has offered to help.";
  async load(progress) {
    const names = ['galleon_hold', 'galleon_guns', 'galleon_cabin'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.2, 0); B?.key.value.set(-7.7, 2.1, 0); C?.key.value.set(-15.3, 2.2, 0);
    this.lights = [new THREE.HemisphereLight(0xffe6c4, 0x3a2c20, 1.05), new THREE.PointLight(0xffc888, 9, 11, 1.5), new THREE.PointLight(0x9db8ff, 4, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.4, 2.2, .2), V(-.4, 2.3, 0)], [V(-7.4, 2.1, 0), V(-9.4, 1.6, -1.8)], [V(-14.6, 2.3, 0), V(-17.9, 1.8, 0)]]; this.portals = [door(-4.20, .60, 2.12), door(-11.90, .60, 2.08)];
    [buildHold, buildGuns, buildCabin].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(octopus()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.35); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.userData.head.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, .4), V(-7.0, 1.7, .3), V(-14.2, 1.7, .3)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    if (this.maps[2]) this.guard(1, 'cannon', [-11.2, -10.3, -.7, .7], 1.6); this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); if (this.sky) this.sky.visible = i > 0 || this.gates[0]; this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.12); audio.music({ scale: [0, 2, 3, 5, 7, 9, 10], root: 50, beat: 1.35 }); this.loop('water', V(-20.5, .2, 0), .35);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value, o = this.owls[this.current]; this.watchYou(o, e, dt, t); o.userData.head.position.y = o.userData.y0 + .0035 * Math.sin(t * 1.3); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
