import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { hippo, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './pharaoh/script.js';
import { buildRiver } from './pharaoh/river.js';
import { buildStars } from './pharaoh/stars.js';
import { buildKing } from './pharaoh/king.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Pharaoh extends Theme {
  static id = 'pharaoh'; static lines = LINES; static voice = 'Hetty'; static title = "Pharaoh's Pyramid"; static guide = 'Hetty the blue hippo'; static guideName = 'the little blue hippo';
  static blurb = "Deep inside a pyramid the paint is still bright and the lamps are still lit. Nobody has been this way for four thousand years, except for Hetty, a small blue pottery hippo who has been waiting all that time for somebody to talk to. At the very top there's a door that opens on the sunrise. She would so like to see one again.";
  async load(progress) {
    const names = ['pharaoh_river', 'pharaoh_stars', 'pharaoh_king'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.9, 0); B?.key.value.set(-7.7, 3.0, 0); C?.key.value.set(-15.3, 3.0, 0);
    this.lights = [new THREE.HemisphereLight(0xffe6c0, 0x4a3420, 1.10), new THREE.PointLight(0xffc884, 9, 11, 1.5), new THREE.PointLight(0xffa860, 3, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(0, 2.6, 0), V(3.0, 1.7, 0)], [V(-7.5, 2.7, 0), V(-10.2, 1.8, 0)], [V(-15.0, 2.7, 0), V(-17.9, 1.8, 0)]]; this.portals = [door(-4.20, .62, 2.10), door(-11.90, .66, 2.06)];
    [buildRiver, buildStars, buildKing].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(hippo()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.userData.head.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(0, 1.8, 0), V(-7.6, 1.8, 0), V(-14.8, 1.8, 0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.22); audio.music({ scale: [0, 1, 4, 5, 7, 8, 10], root: 50, beat: 1.25 }); this.loop('fire', V(3.12, 1.1, -1.12), .16); this.loop('fire', V(3.12, 1.1, 1.12), .16);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value, o = this.owls[this.current]; this.watchYou(o, e, dt, t); o.userData.head.position.y = o.userData.y0 + .0018 * Math.sin(t * 1.2); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
