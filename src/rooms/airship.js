import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { hedgehog, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './airship/script.js';
import { buildSaloon } from './airship/saloon.js';
import { buildEngine } from './airship/engine.js';
import { buildBridge } from './airship/bridge.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Airship extends Theme {
  static id = 'airship'; static lines = LINES; static voice = 'Wilbur'; static title = 'The Sky Airship'; static guide = 'Wilbur the hedgehog'; static guideName = 'the hedgehog';
  static blurb = "The airship Marigold is tied up to a mountain top, above the clouds. Captain Gale has gone ahead in a balloon to start the festival, and she's locked the ship up behind her, one room at a time. It's nearly sunset. There's a saloon with windows you can look straight down through, an engine room that smells of warm oil, and a hedgehog called Wilbur who wears goggles and has never once been allowed to steer.";
  async load(progress) {
    const names = ['airship_saloon', 'airship_engine', 'airship_bridge'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.wide = true; /* parts of the other rooms show over the walls or through the windows, so never skip them */ this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(-2.5, 2.3, 4.6); B?.key.value.set(-9.0, 2.9, 1.5); C?.key.value.set(-21.5, 2.6, 2.0);
    this.lights = [new THREE.HemisphereLight(0xffead0, 0x4a3a30, 1.25), new THREE.PointLight(0xffd9a0, 9, 11, 1.5), new THREE.PointLight(0xffb477, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(0, 2.4, 0), V(-1.2, 1.9, 2.6)], [V(-7.7, 2.6, 0), V(-8.6, 2.2, -1.4)], [V(-14.6, 2.4, 0), V(-18.0, 2.0, .8)]]; this.portals = [door(-4.20, .66, 2.16), door(-11.90, 1.0, 2.14)];
    [buildSaloon, buildEngine, buildBridge].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(hedgehog(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(0, 1.6, 0), V(-7.7, 1.7, 0), V(-15.2, 1.6, 0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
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
    audio.setReverb(.10); audio.music({ scale: [0, 2, 4, 7, 9], root: 55, beat: 1.1 }); this.loop('wind', V(-8, 1.5, 7), .10); this.loop('wind', V(-22, 2, 0), .06);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
