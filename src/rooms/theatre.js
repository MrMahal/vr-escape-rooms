import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { rabbit, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './theatre/script.js';
import { buildDressing } from './theatre/dressing.js';
import { buildWings } from './theatre/wings.js';
import { buildStage } from './theatre/stage.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Theatre extends Theme {
  static id = 'theatre'; static lines = LINES; static voice = 'The Rabbit'; static title = "The Magician's Theatre"; static guide = 'The Rabbit'; static guideName = 'the rabbit'; static endsAfter = 60; static when = { paper: 19.9, three: 23.6, two: 24.3, one: 25.0, arms: 28.2, lights: 32.6, doves: 33.8, great: 36.6, roses: 37.2, ears: 38.3, bow: 53.8 };
  static blurb = "Five o'clock in the afternoon, at the prettiest theatre in town. The Great Orlando stepped into his vanishing cabinet at rehearsal, and he didn't step out again. The doors open at eight. Put every trick in the show back in working order, from the dressing room to the stage, and he might just reappear. There's a rabbit who'll help. He says he's only the rabbit. He's very sure about that.";
  async load(progress) {
    const names = ['theatre_dressing', 'theatre_wings', 'theatre_stage'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n, { glowin: true })); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 2.9, 0); B?.key.value.set(-7.7, 3.1, 0); C?.key.value.set(-17.6, 5.4, 0);
    this.lights = [new THREE.HemisphereLight(0xffecd6, 0x4a3028, 1.25), new THREE.PointLight(0xffd29a, 8, 11, 1.5), new THREE.PointLight(0xffb890, 4, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xffecd6, 0x4a3028, 0xffd29a, 0xffb890], [0xffe6c8, 0x40302a, 0xffcf90, 0xff9a80], [0xfff0d8, 0x6a4630, 0xffdcaa, 0xffc890]];
    this.lightAt = [[V(.2, 2.8, 0), V(0, 1.8, 2.0)], [V(-7.7, 2.8, 0), V(-7.7, 1.8, 1.4)], [V(-15.2, 3.4, 0), V(-18.4, 2.2, 0)]]; this.portals = [door(-3.85, .96, 2.32), door(-11.55, 1.15, 2.50)];
    [buildDressing, buildWings, buildStage].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(rabbit(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.6, .2), V(-7.0, 1.7, -.4), V(-14.9, 1.9, .2)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set(0x2a1216); /* dark red, so a hairline gap could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.20); audio.music({ scale: [0, 2, 4, 5, 7, 9, 11], root: 53, beat: 1.15 }); this.loop('clock', V(-1.0, 1.8, 2.7), .06); this.loop('hum', V(-7.7, 3.4, 0), .05); this.loop('wind', V(-26, 4, 0), .05); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
