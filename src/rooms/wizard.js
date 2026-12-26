import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { toad, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './wizard/script.js';
import { buildCellar } from './wizard/cellar.js';
import { buildLibrary } from './wizard/library.js';
import { buildTower } from './wizard/tower.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Wizard extends Theme {
  static id = 'wizard'; static title = "The Wizard's Academy"; static guide = 'Hettie the toad'; static guideName = 'the toad';
  static blurb = "It's the last night of term and everybody has gone home, except you, a toad who used to be the deputy headmistress, and a dragon's egg at the top of the tower. It hatches at dawn. Somebody has to say the spell.";
  async load(progress) {
    const names = ['wizard_cellar', 'wizard_library', 'wizard_tower'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95))));
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 2.6, 0); B?.key.value.set(-7.8, 2.6, 0); C?.key.value.set(-15.4, 2.7, 0);
    this.lights = [new THREE.HemisphereLight(0xffe6c8, 0x2a2030, .9), new THREE.PointLight(0xffcc90, 12, 12, 1.5), new THREE.PointLight(0xffa860, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.3, 2.5, .4), V(-.4, 1.4, 1.4)], [V(-6.3, 2.4, .2), V(-9.6, 2.3, .2)], [V(-15.3, 2.7, .3), V(-14.2, 1.6, 1.3)]]; this.portals = [door(-3.55, .58, 2.32), door(-11.4, .58, 2.46)];
    [buildCellar, buildLibrary, buildTower].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(toad()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.9, .9), V(-7.0, 2.0, .9), V(-14.5, 1.9, 1.0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    if (this.maps[2]) { this.guard(1, 'runes', [-11.4, -9.8, -1.05, .85], 5); }
    this.map(); this.enter(0); progress(1);
  }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.9 ? 0 : x > -11.75 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.26); audio.music({ scale: [0, 2, 3, 5, 7, 10], root: 57, beat: 1.5 }); this.beds?.forEach(f => f());
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  speak(id) { if (/_3$/.test(id)) return audio.hush(); audio.say(`voice/wizard/${id}.mp3`, this.owls[this.current]); if (LINES[id]) this.game.toast(LINES[id], 4 + LINES[id].length * .062, 'Hettie'); }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
