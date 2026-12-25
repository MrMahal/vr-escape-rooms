import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { macaw, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './temple/script.js';
import { buildCourt } from './temple/court.js';
import { buildSun } from './temple/sun.js';
import { buildSanctum } from './temple/sanctum.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Temple extends Theme {
  static id = 'temple'; static title = 'The Lost Temple'; static guide = 'Pilar the macaw'; static guideName = 'the parrot';
  static blurb = 'Professor Ibarra found the Temple of the Sleeping Sun, went inside, and the way in fell down behind her. You came looking and it did the same to you. Wake the sun, and the temple will let you both out.';
  async load(progress) {
    const names = ['temple_court', 'temple_sun', 'temple_sanctum'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95))));
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 5, 0); B?.key.value.set(-7.8, 4.6, 0); C?.key.value.set(-15.3, 4.4, 0);
    this.lights = [new THREE.HemisphereLight(0xfff0d0, 0x3a2c1a, 1.0), new THREE.PointLight(0xffd9a0, 14, 12, 1.5), new THREE.PointLight(0xffa860, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.2, 3.9, 0), V(-1.5, 2.2, 1.0)], [V(-7.6, 3.9, .1), V(-7.8, 1.3, .9)], [V(-15.3, 3.7, 0), V(-17, 2.4, 0)]]; this.portals = [door(-3.5, .62, 2.25), door(-11.2, .62, 2.25)];
    [buildCourt, buildSun, buildSanctum].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(macaw()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.2); o.position.y -= .012; this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03 }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.8, 0), V(-7.8, 2.2, .3), V(-15.3, 2.0, .1)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = [0, 1, 2].map(k => k === i || (k === i + 1 && this.gates[i]) || (k === i - 1 && this.gates[k])); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.30); audio.music({ scale: [0, 2, 3, 7, 9], root: 55, beat: 1.4 }); this.loop('birds', V(.2, 5, 0), .55); this.loop('wind', V(3.6, 1.8, -.1), .35); this.beds?.forEach(f => f());
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  speak(id) { if (/_3$/.test(id)) return audio.hush(); audio.say(`voice/temple/${id}.mp3`, this.owls[this.current]); if (LINES[id]) this.game.toast(LINES[id], 4 + LINES[id].length * .062, 'Pilar'); }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.sections.forEach((s, k) => { if (s.group.visible) s.through(e, k === i ? null : this.portals[Math.min(i, k)], this.view[k]); });
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
