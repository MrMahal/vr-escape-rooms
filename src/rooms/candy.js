import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { bumblebee, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './candy/script.js';
import { buildShop } from './candy/shop.js';
import { buildWorks } from './candy/works.js';
import { buildGarden } from './candy/garden.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Candy extends Theme {
  static id = 'candy'; static lines = LINES; static voice = 'Humbug'; static title = 'The Sweet Factory'; static guide = 'Humbug the bumblebee'; static guideName = 'the bumblebee'; static endsAfter = 47; static when = { flowers: 5, lamps: 13.5, house: 21.5 };
  static blurb = "Butterworth's has been shut for thirty years. The jars are still full and the kettles still shine, and Miss Butterworth, who's ninety-three, would like to hand over the keys. There's one condition: you've got to get the chocolate running again. A stripy bumblebee called Humbug will show you round. It's the chief taster, and it takes the job very seriously.";
  async load(progress) {
    const names = ['candy_shop', 'candy_works', 'candy_garden'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n, { glowin: true })); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.9, 0); B?.key.value.set(-7.7, 3.0, 0); C?.key.value.set(-15.35, 3.6, 0);
    this.lights = [new THREE.HemisphereLight(0xfff0e0, 0x7a5a4c, 1.45), new THREE.PointLight(0xffe0b0, 8, 11, 1.5), new THREE.PointLight(0xffc890, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xfff0e0, 0x7a5a4c, 0xffe0b0, 0xffc890], [0xfff4e6, 0x6e6a60, 0xffe6bc, 0xffcf9a], [0xfff2e2, 0x6a7a5c, 0xffe2b0, 0xffb888]];
    this.lightAt = [[V(-.4, 2.7, 0), V(1.3, 1.9, 2.0)], [V(-7.7, 2.7, 0), V(-9.4, 2.2, 1.6)], [V(-14.0, 3.0, .6), V(-17.6, 2.4, -.8)]]; this.portals = [door(-4.20, .95, 2.46), door(-11.90, .80, 2.32)];
    [buildShop, buildWorks, buildGarden].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(bumblebee(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.5); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, 1.3), V(-5.9, 1.75, 1.0), V(-14.4, 1.9, 1.6)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set(0xf6c79a); /* the evening sky outside, so a hairline gap could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.12); audio.music({ scale: [0, 2, 4, 7, 9], root: 57, beat: .95 }); this.loop('clock', V(3.3, 2.2, -1.8), .12); this.loop('hum', V(-9.4, 1, 2.2), .05); this.loop('birds', V(-15.3, 3, -3.5), .16); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
