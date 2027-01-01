import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { crab, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './atlantis/script.js';
import { buildHall } from './atlantis/hall.js';
import { buildReef } from './atlantis/reef.js';
import { buildDome } from './atlantis/dome.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Atlantis extends Theme {
  static id = 'atlantis'; static lines = LINES; static voice = 'Hector'; static title = 'The Lost City of Atlantis'; static guide = 'Hector the hermit crab'; static guideName = 'the hermit crab'; static endsAfter = 46;
  static blurb = "A very long way down, where the blue goes dark, there's a city under glass. It's been asleep for a hundred years, every lamp out and every street empty. Once in a century, somebody has to come and wake it up. This time it's you. The only one still awake is a hermit crab called Hector, who lives in a diver's brass helmet and has been looking forward to some company.";
  async load(progress) {
    const names = ['atlantis_hall', 'atlantis_reef', 'atlantis_dome'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(-.4, 3.0, 0); if (B) B.glow.value = .86; B?.key.value.set(-7.7, 3.6, 0); C?.key.value.set(-15.35, 3.8, 0);
    this.lights = [new THREE.HemisphereLight(0xd8f6ff, 0x2a5a6a, 1.3), new THREE.PointLight(0xfff0d0, 8, 11, 1.5), new THREE.PointLight(0x7fe8ff, 6, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xd8f6ff, 0x2a5a6a, 0xffecc8, 0x7fe8ff], [0xd4fbff, 0x2e6a70, 0xe4fff6, 0x8ff0ff], [0xbfd8ff, 0x22385c, 0xffe2b8, 0x8fb8ff]];
    this.lightAt = [[V(.2, 2.6, 0), V(-.4, .8, 0)], [V(-7.7, 2.6, 0), V(-9.6, 2.2, .6)], [V(-15.35, 2.8, .4), V(-17.0, 2.2, -.6)]]; this.portals = [door(-3.85, 1.00, 2.40), door(-11.55, .86, 2.40)];
    [buildHall, buildReef, buildDome].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(crab(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.30); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, 1.2), V(-7.7, 1.7, .4), V(-15.35, 1.7, 1.4)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set([0x2f9fc0, 0x5fc0d4, 0x2f6fb0][i]); /* so a hairline gap in all that water could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.26); audio.music({ scale: [0, 2, 4, 7, 11], root: 48, beat: 1.5 }); this.loop('water', V(-.4, .1, 0), .10); this.loop('drip', V(1.5, 1.5, -2), .12); this.loop('wind', V(-15, 3, 0), .07); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
