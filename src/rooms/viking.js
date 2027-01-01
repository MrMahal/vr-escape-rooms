import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { puffin, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './viking/script.js';
import { buildHall } from './viking/hall.js';
import { buildCave } from './viking/cave.js';
import { buildDock } from './viking/dock.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Viking extends Theme {
  static id = 'viking'; static lines = LINES; static voice = 'Sten'; static title = 'The Viking Ice Hall'; static guide = 'Sten the puffin'; static guideName = 'the puffin';
  static blurb = "It's midwinter in the far north, on the longest night of the year. The fire's lit, there's stew in the pot, and the old jarl's longship is frozen fast at the quay when she should be on her way to the Winter Feast. Everybody clever went on ahead by sledge. That leaves you, a tunnel through the glacier that nobody has walked for years, and a puffin called Sten, whose helmet is much too big for him.";
  async load(progress) {
    const names = ['viking_hall', 'viking_cave', 'viking_dock'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = true; this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(-.3, 2.6, 0); B?.key.value.set(-8.15, 4.2, 0); C?.key.value.set(-19.5, 2.6, 1.2);
    this.lights = [new THREE.HemisphereLight(0xffe0bc, 0x4a3020, 1.2), new THREE.PointLight(0xffc888, 9, 11, 1.5), new THREE.PointLight(0xffa050, 6, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xffe0bc, 0x4a3020, 0xffc888, 0xffa050], [0xd4f0ff, 0x2a4a5c, 0xd8f4ff, 0x9fe8ff], [0xffe4c6, 0x38362e, 0xffcc90, 0x8fe8cf]];
    this.lightAt = [[V(.2, 2.4, 0), V(-.3, 1.0, 0)], [V(-7.6, 2.5, 0), V(-8.6, 2.4, -.6)], [V(-15.0, 2.4, -.4), V(-18.0, 1.6, .6)]]; this.portals = [door(-3.80, 1.10, 2.40), door(-11.55, 1.12, 2.28)];
    [buildHall, buildCave, buildDock].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(puffin(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.position.y; return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.6, 1.0), V(-7.7, 1.6, 0), V(-15.2, 1.6, 0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.16); audio.music({ scale: [0, 2, 3, 7, 10], root: 45, beat: 1.35 }); this.loop('fire', V(-.3, .4, 0), .22); this.loop('wind', V(-8.1, 4.5, 0), .10); this.loop('wind', V(-20, 2, 1.5), .12);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
