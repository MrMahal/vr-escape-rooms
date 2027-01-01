import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section } from '../core/theme.js';
import { Thing } from '../core/interact.js';
import { robin, hoverable } from '../core/props.js';
import { shared } from '../core/materials.js';
import { LINES } from './santa/script.js';
import { buildShop } from './santa/shop.js';
import { buildPost } from './santa/post.js';
import { buildBarn } from './santa/barn.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z); const door = (x, w, h) => [V(x, 0, -w), V(x, 0, w), V(x, h, w), V(x, h, -w)];

export default class Santa extends Theme {
  static id = 'santa'; static lines = LINES; static voice = 'Nutmeg'; static title = "Santa's Workshop"; static guide = 'Nutmeg the robin'; static guideName = 'the robin'; static endsAfter = 52;
  static blurb = "It's Christmas Eve at the top of the world. The snow's stopped, the fire's lit, and the sleigh goes at midnight. There's just one snag. Somebody made the cocoa far too good, and now the whole workshop is fast asleep with nine jobs still to do. Only a robin called Nutmeg stayed awake. It weighs about as much as a biscuit, so it's rather hoping you'll do the lifting.";
  async load(progress) {
    const names = ['santa_shop', 'santa_post', 'santa_barn'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n, { glowin: true })); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95)))); this.texts = [];
    this.trim = 'tight'; this.sections.forEach((q, i) => { q.glow.value = [1.25, 1.25, 1.5][i]; }); this.gates = [false, false]; this.view = [0, 1, 2].map(() => new THREE.Group()); this.view.forEach(g => this.extra.add(g)); const [A, B, C] = this.sections; A.key.value.set(0, 2.8, 0); B?.key.value.set(-7.7, 2.9, 0); C?.key.value.set(-15.35, 3.2, 0);
    this.lights = [new THREE.HemisphereLight(0xffe8cc, 0x5a3a28, 1.25), new THREE.PointLight(0xffd08a, 9, 11, 1.5), new THREE.PointLight(0xffa860, 6, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l)); this.tone = [[0xffe8cc, 0x5a3a28, 0xffd08a, 0xff9a4a], [0xffe9d2, 0x54402f, 0xffd69a, 0xbfd6ff], [0xf4e6d6, 0x4c4038, 0xffcf8c, 0xb9ccff]];
    this.lightAt = [[V(-.4, 2.5, 0), V(2.7, .8, 0)], [V(-7.7, 2.5, 0), V(-7.7, 2.0, 2.2)], [V(-14.2, 3.0, .4), V(-17.6, 2.4, -.6)]]; this.portals = [door(-4.20, .86, 2.40), door(-11.90, .75, 2.30)];
    [buildShop, buildPost, buildBarn].forEach((f, i) => { if (this.sections[i]) { this.game.building = i; f(this, this.sections[i], this.view[i]); } });
    this.owls = this.sections.map((s, i) => { const o = hoverable(robin(), true); const n = s.get('guide'); o.position.copy(n.getWorldPosition(V())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.45); this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03, mine: true }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, 1.3), V(-7.7, 1.7, .2), V(-15.35, 1.9, 1.5)][i]); s.applyEnv(this.view[i]); }); this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  /** Every board that shows progress is drawn again after a puzzle is solved. */
  redraw() { this.texts.forEach(t => t.redraw()); }
  map() { const z = [], b = []; for (const p of this.maps) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  get maps() { return this._maps ??= []; }
  spawn() { return this.maps[this.gates[1] && this.solved.size ? 2 : this.gates[0] ? 1 : 0].spawn; }
  enter(i) { this.current = i; this.game.scene.background.set(0x14254c); /* the night sky outside, so a hairline gap could never show black */ const vis = this.joined(i); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); const t = this.tone[i]; this.lights[0].color.set(t[0]); this.lights[0].groundColor.set(t[1]); this.lights[1].color.set(t[2]); this.lights[2].color.set(t[3]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.85 ? 0 : x > -11.55 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.14); audio.music({ scale: [0, 2, 4, 7, 9], root: 55, beat: 1.2 }); this.loop('fire', V(3.0, .5, 0), .22); this.loop('wind', V(-7.7, 2, 3.2), .05); this.loop('wind', V(-19, 2, 0), .06); this.onStart?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) this.speak('intro'); }, 900);
  }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current && this.sections[i]) this.enter(i); this.peek(e, i);
    const t = shared.time.value; this.watchYou(this.owls[this.current], e, dt, t); for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
