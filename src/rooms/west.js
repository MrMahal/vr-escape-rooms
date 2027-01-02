import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { armadillo, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './west/script.js';
import { buildBank } from './west/bank.js';
import { buildOffice } from './west/office.js';
import { buildVault } from './west/vault.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class West extends Theme {
  static id = 'west'; static lines = LINES; static voice = 'Biscuit'; static title = 'The Wild West Bank'; static guide = 'Biscuit the armadillo'; static guideName = 'the armadillo';
  static blurb = "Copper Creek, a long way west of anywhere. At sundown a man called Silas Crabtree means to fence off Mustang Canyon and every wild horse in it. The paper that stops him is at the back of Miss Clementine Hart's bank, and she's stuck out on the road with a broken wagon wheel. So it's up to you. There's a card game somebody left half finished, a round steel door as tall as you are, and an armadillo called Biscuit who's in charge of the doormat.";
  async load(progress) {
    const names = ['west_bank', 'west_office', 'west_vault'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; if (this.sections[2]) this.sections[2].far = ['cliff_m']; /* or it stands outside the bank's window too */ this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(2.2, 2.3, -4.4); B?.key.value.set(-7.6, 2.6, -3.8); C?.key.value.set(-20.5, 2.4, .6);
    this.lights = [new THREE.HemisphereLight(0xffe4c0, 0x5a3a26, 1.25), new THREE.PointLight(0xffcf90, 9, 11, 1.5), new THREE.PointLight(0xffa860, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(0, 2.5, 0), V(1.2, 1.9, -2.2)], [V(-7.7, 2.5, 0), V(-7.6, 2.0, -2.2)], [V(-14.8, 2.5, 0), V(-18.0, 2.0, .4)]]; this.portals = [door(-4.20, .50, 2.20), door(-11.90, 1.02, 2.20)];
    [buildBank, buildOffice, buildVault].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(armadillo(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); o.userData.y0 = o.position.y; return o; }); this.game.building = 0;
    if (B) B.glow.value = 1.35;
    this.sections.forEach((s, i) => { s.probe([V(0, 1.6, 0), V(-7.7, 1.6, 0), V(-15.2, 1.6, 0)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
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
    audio.setReverb(.12); audio.music({ scale: [0, 3, 5, 7, 10], root: 50, beat: 1.25 }); this.loop('wind', V(0, 1.5, -7), .10); this.loop('fire', V(-10.6, .6, 2.3), .12); this.loop('wind', V(-22, 2, 0), .08);
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); this.runTicks(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
