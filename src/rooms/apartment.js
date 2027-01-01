import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { dachshund, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './apartment/script.js';
import { buildLounge } from './apartment/lounge.js';
import { buildKitchen } from './apartment/kitchen.js';
import { buildDressing } from './apartment/dressing.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Apartment extends Theme {
  static id = 'apartment'; static lines = LINES; static voice = 'Winston'; static title = 'Luxury Apartment'; static guide = 'Winston the sausage dog'; static guideName = 'the sausage dog in the bow tie';
  static blurb = "It's New Year's Eve on the fortieth floor. Coco Vandermeer never sends an ordinary invitation: her guests have to find their own way from the front room to the roof terrace before the fireworks. The only one at home is Winston, a sausage dog in a bow tie. He's been told not to help. He's not very good at that.";
  async load(progress) {
    const names = ['apartment_lounge', 'apartment_kitchen', 'apartment_dressing'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.wide = true; /* parts of the other rooms show over the walls or through the windows, so never skip them */ this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.5, 0); B?.key.value.set(-7.7, 2.4, 0); C?.key.value.set(-15.3, 2.4, 0);
    this.lights = [new THREE.HemisphereLight(0xffead0, 0x34303c, 1.10), new THREE.PointLight(0xffd09a, 9, 11, 1.5), new THREE.PointLight(0x98a8ff, 3, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(-.1, 2.3, -.2), V(.2, 1.8, 2.5)], [V(-7.5, 2.3, -.2), V(-9.3, 1.8, 2.4)], [V(-14.4, 2.3, 0), V(-17.6, 1.9, 0)]]; this.portals = [door(-4.20, .62, 2.10), door(-11.90, .62, 2.10)];
    [buildLounge, buildKitchen, buildDressing].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(dachshund()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.12); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.userData.head.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, .3), V(-7.0, 1.7, .2), V(-14.6, 1.7, .2)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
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
    audio.setReverb(.08); audio.music({ scale: [0, 2, 4, 7, 9, 11], root: 57, beat: 1.1 }); this.loop('fire', this.sections[0].pos('flames'), .28);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value, o = this.owls[this.current]; this.watchYou(o, e, dt, t); o.userData.head.position.y = o.userData.y0 + .0022 * Math.sin(t * 1.4); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
