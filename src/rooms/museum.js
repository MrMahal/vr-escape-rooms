import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { cat, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './museum/script.js';
import { buildGallery } from './museum/gallery.js';
import { buildTomb } from './museum/tomb.js';
import { buildVault } from './museum/vault.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Heist extends Theme {
  static id = 'museum'; static title = 'Museum Heist'; static guide = 'Duchess the stone cat'; static guideName = 'the stone cat';
  static blurb = "It's midnight at the museum. The famous Moonstone on show is a fake, and the real one is hidden somewhere below. You have until dawn to break in, find it and, this being a very unusual burglary, put it back. A three-thousand-year-old stone cat is running the operation.";
  async load(progress) {
    const names = ['museum_gallery', 'museum_tomb', 'museum_vault'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.6, 0); B?.key.value.set(-7.7, 2.5, 0); C?.key.value.set(-15.3, 2.8, 0);
    this.lights = [new THREE.HemisphereLight(0xffeedd, 0x403830, 1.1), new THREE.PointLight(0xfff0dc, 11, 12, 1.5), new THREE.PointLight(0xffa868, 3.5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.3, 2.6, .2), V(-2.0, 1.9, .8)], [V(-7.4, 2.5, 0), V(-9.2, 1.9, -.6)], [V(-15.2, 2.8, 0), V(-16.6, 1.9, .3)]]; this.portals = [door(-3.52, .58, 2.02), door(-11.22, .62, 2.12)];
    [buildGallery, buildTomb, buildVault].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(cat()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.55); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.9, .9), V(-7.0, 1.9, .3), V(-15.0, 1.9, .6)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    if (this.maps[2]) { this.guard(0, 'fakes', [-3.5, -2.0, -1.05, .85], 4.6); this.guard(2, 'safe', [-17.2, -15.35, -3, -1.18], 3.5); }
    this.map(); this.enter(0); progress(1);
  }
  /** Every screen that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); const v = this.sections[2]?.get('dawn'); if (v) v.visible = i > 0; this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.16); audio.music({ scale: [0, 2, 3, 5, 7, 8, 11], root: 50, beat: 1.7 });
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  speak(id) { if (/_3$/.test(id)) return audio.hush(); audio.say(`voic./museum/${id}.mp3`, this.owls[this.current]); if (LINES[id]) this.game.toast(LINES[id], 4 + LINES[id].length * .062, 'Duchess'); }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
