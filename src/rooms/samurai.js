import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { paperCrane, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './samurai/script.js';
import { buildHall } from './samurai/hall.js';
import { buildGarden } from './samurai/garden.js';
import { buildTower } from './samurai/tower.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Samurai extends Theme {
  static id = 'samurai'; static lines = LINES; static voice = 'Suzu'; static title = 'The Samurai Castle'; static guide = 'Suzu the paper crane'; static guideName = 'the paper crane';
  static blurb = "White Heron Castle, at blossom time. At the very top of the tower, Lady Hotaru is pouring tea, and there's a place set for you. She never sends a map. A guest who can find their own way up, she says, is always better company. There's a hall with gold screens, a garden under a cherry tree, and a paper crane called Suzu who used to be a letter and still has plenty to say.";
  async load(progress) {
    const names = ['samurai_hall', 'samurai_garden', 'samurai_tower'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.9, 0); B?.key.value.set(-9.5, 6.0, 5.0); C?.key.value.set(-15.2, 2.9, 0);
    this.lights = [new THREE.HemisphereLight(0xffe9cf, 0x4a3426, 1.25), new THREE.PointLight(0xffd9a0, 9, 11, 1.5), new THREE.PointLight(0xffb98a, 4, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(0, 2.5, 0), V(-2.0, 2.0, 1.0)], [V(-7.7, 3.2, 1.6), V(-8.6, 2.2, -2.0)], [V(-14.6, 2.5, 0), V(-17.6, 2.0, 0)]]; this.portals = [door(-4.20, .66, 2.14), door(-11.90, 1.18, 2.14)];
    [buildHall, buildGarden, buildTower].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(paperCrane()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.30); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(0, 1.7, 0), V(-7.6, 1.9, 0), V(-15.2, 1.7, 0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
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
    audio.setReverb(.12); audio.music({ scale: [0, 2, 5, 7, 9], root: 57, beat: 1.25 }); this.loop('birds', V(-7.5, 4, 3), .16); this.loop('water', V(-6.0, .6, 1.8), .10); this.loop('wind', V(-21, 2, 0), .05);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value, o = this.owls[this.current]; this.watchYou(o, e, dt, t); o.userData.wings.forEach((w, k) => { w.rotation.z = (k ? 1 : -1) * (.05 + .09 * Math.sin(t * 1.5)); }); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
