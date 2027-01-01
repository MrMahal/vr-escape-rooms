import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { tortoise, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './dino/script.js';
import { buildHall } from './dino/hall.js';
import { buildLab } from './dino/lab.js';
import { buildNest } from './dino/nest.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Dino extends Theme {
  static id = 'dino'; static lines = LINES; static voice = 'Mabel'; static title = 'Dinosaur Island'; static guide = 'Mabel, the giant tortoise'; static guideName = 'the tortoise'; static endsAfter = 51; static when = { sky: .5, herd: 3.2, stir: 12, crack: 13.4, out: 20.6, look: 29.4, mum: 32, thanks: 42.8 };
  static blurb = "Fernhollow Island, an hour before the sun comes up. There's been a storm, and everybody who looks after the dinosaurs is stuck on the mainland. That would be fine, only the last egg of the season has picked tonight to hatch. It's up in a nest at the top of the trees, and its mother is lost in the forest. Mabel will help. She's a giant tortoise, she's a hundred and eighty one, and she says there's no need to rush.";
  async load(progress) {
    const names = ['dino_hall', 'dino_lab', 'dino_nest'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n, { glowin: true })); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 3.0, 0); B?.key.value.set(-7.7, 2.7, 0); C?.key.value.set(-20.0, 6.0, 0);
    this.lights = [new THREE.HemisphereLight(0xffeed2, 0x4a3c2c, 1.25), new THREE.PointLight(0xffd29a, 8, 11, 1.5), new THREE.PointLight(0xa8e0c0, 4, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xffeed2, 0x4a3c2c, 0xffd29a, 0xa8e0c0], [0xffe9c0, 0x5a4a30, 0xffcf90, 0xffb070], [0xcfe0ee, 0x54503c, 0xffd69a, 0xb4d0ff]];
    this.lightAt = [[V(.2, 2.9, 0), V(0, 1.8, 2.2)], [V(-7.7, 2.5, 0), V(-7.7, 1.8, 1.4)], [V(-14.0, 2.3, 0), V(-17.0, 3.2, 0)]]; this.portals = [door(-3.85, .95, 2.46), door(-11.55, .855, 2.30)];
    [buildHall, buildLab, buildNest].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(tortoise(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.6, .2), V(-7.0, 1.7, -.4), V(-14.9, 1.9, .2)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set(0x2b3a44); /* the grey before dawn, so a hairline gap could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.14); audio.music({ scale: [0, 2, 4, 7, 9], root: 48, beat: 1.35 }); this.loop('drip', V(0, 1.6, 3.2), .05); this.loop('clock', V(0, 2.0, 2.9), .07); this.loop('hum', V(-7.7, 2.4, 1.6), .05); this.loop('birds', V(-19, 3.0, 0), .16); this.loop('wind', V(-17.5, 3.5, 0), .10); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
