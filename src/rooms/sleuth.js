import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { badger, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './sleuth/script.js';
import { buildStudy } from './sleuth/study.js';
import { buildLoft } from './sleuth/loft.js';
import { buildRoof } from './sleuth/roof.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Sleuth extends Theme {
  static id = 'sleuth'; static lines = LINES; static voice = 'Bramble'; static title = 'The Victorian Detective'; static guide = 'Sergeant Bramble, the badger'; static guideName = 'the badger'; static endsAfter = 54; static when = { first: 26.5, last: 39 };
  static blurb = "London, a foggy night in autumn. At nine o'clock every street lamp in the city went out at once, and nobody knows why. Miss Finch, the great detective of Lantern Street, has gone to look, and she's left the case to you. Sergeant Bramble of the police will help. He's a badger, he's very thorough, and he'd like you to know that he's never been wrong about a biscuit.";
  async load(progress) {
    const names = ['sleuth_study', 'sleuth_loft', 'sleuth_roof'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n, { glowin: true })); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 2.7, 0); B?.key.value.set(-7.7, 2.9, 0); C?.key.value.set(-16.5, 6.0, -3.0);
    this.lights = [new THREE.HemisphereLight(0xffe6c4, 0x4c382c, 1.15), new THREE.PointLight(0xffc98a, 8, 11, 1.5), new THREE.PointLight(0xff9a50, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xffe6c4, 0x4c382c, 0xffc98a, 0xff9a50], [0xffe2c0, 0x54404c, 0xffc890, 0xff9c5c], [0xa9bff0, 0x3a4560, 0xffc27c, 0xa9c4ff]];
    this.lightAt = [[V(.2, 2.6, 0), V(.2, 1.0, -1.5)], [V(-7.7, 2.5, 0), V(-9.6, 2.1, .4)], [V(-12.6, 2.1, 0), V(-16.4, 3.6, .4)]]; this.portals = [door(-3.85, .85, 2.20), door(-11.55, .855, 2.20)];
    [buildStudy, buildLoft, buildRoof].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(badger(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.9); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.6, .9), V(-6.9, 1.7, .4), V(-15.0, 1.9, .2)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set(0x141d33); /* the night outside, so a hairline gap could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.14); audio.music({ scale: [0, 2, 3, 7, 8], root: 50, beat: 1.25 }); this.loop('fire', V(.2, .4, -2.3), .20); this.loop('clock', V(-.8, 1.4, -2.3), .10); this.loop('hum', V(-7.7, 3.4, 0), .035); this.loop('wind', V(-16.5, 3.5, 0), .16); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i); const street = this.sections[0]?.nodes?.vista; if (street) street.visible = e.x > -12.3; // from the roof the real sky does that job, and the street's picture would stick up over the ridge
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
