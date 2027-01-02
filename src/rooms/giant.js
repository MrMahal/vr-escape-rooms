import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { ladybird, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './giant/script.js';
import { buildWorktop } from './giant/worktop.js';
import { buildTable } from './giant/table.js';
import { buildSill } from './giant/sill.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Giant extends Theme {
  static id = 'giant'; static lines = LINES; static voice = 'Dot'; static title = "The Giant's Kitchen"; static guide = 'Dot the ladybird'; static guideName = 'the ladybird';
  static blurb = "One nibble of the wrong biscuit, and now you're the size of a thumb. The kitchen worktop goes on for miles, the cookbooks are as tall as houses, and there's a gingerbread house you could really live in. Dot the ladybird knows the way to the windowsill, where there's a birthday cake that will make you big again. It's a long walk when you've got short legs.";
  async load(progress) {
    const names = ['giant_worktop', 'giant_table', 'giant_sill'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.wide = true; /* parts of the other rooms show over the walls or through the windows, so never skip them */ this.trim = 'tight'; /* but the garden and the kitchen beyond belong to the part you're in: another part's only show through its doorway */ this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 4.6, -2.5); B?.key.value.set(-7.7, 4.6, -2.5); C?.key.value.set(-16.8, 4.2, 0);
    this.lights = [new THREE.HemisphereLight(0xfff4e2, 0xa88a68, 1.55), new THREE.PointLight(0xfff0d8, 14, 13, 1.4), new THREE.PointLight(0xffe2b8, 5, 10, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(0, 3.4, .8), V(2.6, 2.4, -1.2)], [V(-7.7, 3.4, .8), V(-10.0, 2.4, -1.2)], [V(-15.4, 3.4, .8), V(-17.9, 2.6, 0)]]; this.portals = [door(-4.20, .62, 2.10), door(-11.90, .62, 2.10)];
    [buildWorktop, buildTable, buildSill].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(ladybird()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.25); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.userData.head.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(0, 2.2, -.4), V(-7.6, 2.2, -.4), V(-15.2, 2.2, -.4)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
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
    audio.setReverb(.10); audio.music({ scale: [0, 2, 4, 5, 7, 9, 11], root: 60, beat: .85 }); this.loop('clock', V(4, 5, -14), .10); this.loop('birds', V(-24, 4, 0), .10);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value, o = this.owls[this.current]; this.watchYou(o, e, dt, t); o.userData.head.position.y = o.userData.y0 + .0018 * Math.sin(t * 1.6); this.runTicks(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
