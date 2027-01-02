import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { elephant, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './palace/script.js';
import { buildCourt } from './palace/court.js';
import { buildTreasury } from './palace/treasury.js';
import { buildPavilion } from './palace/pavilion.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Palace extends Theme {
  static id = 'palace'; static lines = LINES; static voice = 'Moti'; static title = "The Maharaja's Palace"; static guide = 'Moti the elephant'; static guideName = 'the elephant';
  static blurb = "It's the night of the festival of lamps, and the city is waiting for its fireworks. They can't begin until the peacock throne is dressed in its jewels, and the old Maharaja hid the way there behind his favourite puzzles. The palace's clockwork elephant will keep you company.";
  async load(progress) {
    const names = ['palace_court', 'palace_treasury', 'palace_pavilion'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95))));
    this.trim = 'tight'; /* the night behind the throne shows through both doors, and nowhere else */ this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(.2, 2.8, 0); B?.key.value.set(-7.7, 2.7, 0); C?.key.value.set(-15.3, 2.7, 0);
    this.lights = [new THREE.HemisphereLight(0xffe8d0, 0x3a2838, 1.0), new THREE.PointLight(0xffcc98, 12, 12, 1.5), new THREE.PointLight(0xffa868, 5, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.3, 2.8, .4), V(-1.9, 1.9, 1.2)], [V(-7.0, 2.5, .2), V(-9.2, 2.1, -.4)], [V(-15.0, 2.7, .2), V(-16.4, 1.9, .3)]]; this.portals = [door(-4.20, .58, 2.32), door(-11.90, .58, 2.32)];
    // what the throne will ask about, decided once so every room agrees
    const R = this.rand, K = ['ruby', 'emerald', 'sapphire', 'pearl', 'topaz', 'amethyst']; this.facts = { heart: R.pick(K), cloth: R.pick(K), perfume: R.pick(['ruby', 'emerald', 'topaz', 'amethyst']) };
    [buildCourt, buildTreasury, buildPavilion].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(elephant()); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.45); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.9, .9), V(-7.0, 2.0, 0), V(-15.0, 1.9, .6)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    if (this.maps[2]) { this.guard(0, 'procession', [-3.4, -2.75, -.8, .8], 4.2); }
    this.map(); this.enter(0); progress(1);
  }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.sections[0].get('garden').visible = i < 2; if (this.sections[2]) { this.sections[2].get('lake').visible = i > 0; this.sections[2].get('sky').visible = vis[2]; } /* with both doors open you can see right through to the throne, and the night behind it */ this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.9 ? 0 : x > -11.75 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.24); audio.music({ scale: [0, 1, 4, 5, 7, 8, 11], root: 57, beat: 1.4 });
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); this.runTicks(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
