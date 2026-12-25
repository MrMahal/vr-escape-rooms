import * as THREE from 'three';
import * as audio from '../core/audio.js';
import { Theme, Section, flameMesh } from '../core/theme.js';
import { Thing, Item, Rotary, Socket, localBounds } from '../core/interact.js';
import { canvasTex, wrap, paper } from '../core/ui.js';
import { owl, mat, hoverable, box, cyl, card, twoSided } from '../core/props.js';
import { ink, motes, shaft, shared } from '../core/materials.js';
import { LINES } from './mansion/script.js';
import { buildStudy } from './mansion/study.js';
import { buildWorkshop } from './mansion/workshop.js';
import { buildTower } from './mansion/tower.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);

export default class Mansion extends Theme {
  static id = 'mansion'; static title = "Clockmaker's Mansion"; static guide = 'Minerva the owl';
  static blurb = 'Ambrose Vane, clockmaker, has vanished. At the stroke of nothing every clock in his house stopped and the doors locked themselves. Find his workshop, wake the great clock, and let the morning in.';
  async load(progress) {
    const names = ['mansion_study', 'mansion_workshop', 'mansion_tower'].slice(0, +new URLSearchParams(location.search).get('only') || 3); let done = 0;
    this.sections = names.map(n => new Section(this.game, n)); await Promise.all(this.sections.map(s => s.load().then(() => progress(++done / names.length * .95))));
    this.gates = [false, false]; this.view = [new THREE.Group(), new THREE.Group(), new THREE.Group()]; this.view.forEach(g => this.extra.add(g));
    const [A, B, C] = this.sections; const n3 = names.length; A.key.value.set(1.2, 2.3, .1); B?.key.value.set(-6, 2.6, 0); C?.key.value.set(-13, 4, 0);
    // live lights only touch the things you hold or turn
    this.lights = [new THREE.HemisphereLight(0xffe2b8, 0x2a1c14, .55), new THREE.PointLight(0xffb673, 7, 9, 1.6), new THREE.PointLight(0x88a8ff, 3, 9, 1.6)]; this.lights.forEach(l => this.game.scene.add(l));
    this.lightAt = [[V(.2, 2.3, -.9), V(2.6, 2, .2), 0x88a8ff], [V(-6, 2.3, -.4), V(-8, 2, -1), 0xffc48a], [V(-12, 3.2, .5), V(-15.4, 3.6, 0), 0x88a8ff]];
    this.portals = [[V(-3.3, 0, -.6), V(-3.3, 0, .6), V(-3.3, 2.32, .6), V(-3.3, 2.32, -.6)], [V(-8.95, 0, .42), V(-8.95, 0, 1.58), V(-8.95, 2.08, 1.58), V(-8.95, 2.08, .42)]];
    this.game.building = 0; buildStudy(this, A, this.view[0]); if (B) { this.game.building = 1; buildWorkshop(this, B, this.view[1]); } if (C) { this.game.building = 2; buildTower(this, C, this.view[2]); } this.game.building = 0;
    this.owls = this.sections.map((s, i) => { const o = hoverable(owl()); const n = s.get('owl'); o.position.copy(n.getWorldPosition(new THREE.Vector3())); o.quaternion.copy(n.getWorldQuaternion(new THREE.Quaternion())); o.scale.setScalar(1.15); o.position.y -= .046; this.view[i].add(o); this.game.building = i; new Thing(this.game, o, { onPress: () => this.game.hint(), pad: .03 }); return o; }); this.game.building = 0;
    this.sections.forEach((s, i) => { s.probe([V(.2, 1.7, -.2), V(-6, 1.7, .2), V(-12.4, 2.2, .3)][i]); s.applyEnv(this.view[i]); });
    this.game.interact.things.forEach(t => { const s = this.sections[t.section] ?? A; if (t.kind === 'item') s.applyEnv(t.o); });
    this.map(); this.enter(0); progress(1);
  }
  zones() { return []; }
  map() { const z = [], b = []; for (const p of [this.studyMap, this.workshopMap, this.towerMap]) if (p) { z.push(...p.zones); b.push(...p.blocks); } this.game.loco.setMap(z, b); }
  spawn() { const at = this.gates[1] && this.solved.size ? this.towerMap.spawn : this.gates[0] ? this.workshopMap.spawn : this.studyMap.spawn; return at; }
  /** Only the room you're in and any open neighbour gets drawn. */
  enter(i) { this.current = i; const vis = [0, 1, 2].map(k => k === i || (k === i + 1 && this.gates[i]) || (k === i - 1 && this.gates[k])); this.sections.forEach((s, k) => { s.group.visible = vis[k]; this.view[k].visible = vis[k]; }); this.game.liveSections = new Set([i, ...(this.gates[i] ? [i + 1] : [])]); this.lights[1].position.copy(this.lightAt[i][0]); this.lights[2].position.copy(this.lightAt[i][1]); this.lights[2].color.set(this.lightAt[i][2]); }
  openGate(i) { this.gates[i] = true; this.enter(this.current); }
  sectionAt(x) { return x > -3.15 ? 0 : x > -8.95 ? 1 : 2; }
  start(resumed) {
    audio.setReverb(.22); audio.music({ scale: [0, 2, 3, 5, 7, 8, 11], root: 57, beat: 1.6 }); this.loop('fire', this.sections[0].pos('fire_snd'), .9); this.loop('wind', V(3.6, 1.8, .2), .5); this.beds?.();
    if (!resumed) setTimeout(() => { if (this.game.theme === this) { this.speak('intro'); } }, 900);
  }
  speak(id) { if (/_3$/.test(id)) return audio.hush(); audio.say(`voice/mansion/${id}.mp3`, this.owls[this.current]); if (LINES[id]) this.game.toast(LINES[id], 4 + LINES[id].length * .062, 'Minerva'); }
  update(dt) {
    const e = this.game.eye, i = this.sectionAt(e.x); if (i !== this.current) this.enter(i); this.sections.forEach((s, k) => { if (s.group.visible) s.through(e, k === i ? null : this.portals[Math.min(i, k)], this.view[k]); });
    const t = shared.time.value; this.sections[0].glow.value = 1 + .035 * Math.sin(t * 7.1) * Math.sin(t * 3.3);
    const o = this.owls[this.current]; const h = o.userData.head; const d = o.worldToLocal(e.clone()); const yaw = THREE.MathUtils.clamp(Math.atan2(d.x, d.z), -1.2, 1.2); h.rotation.y += (yaw - h.rotation.y) * Math.min(1, dt * 3); h.rotation.z = .08 * Math.sin(t * .7); const bl = (t % 5.3) < .12 ? .1 : 1; o.userData.eyes.forEach(q => { q.scale.y = .0125 * bl; });
    for (const f of this.ticks ?? []) f(dt, t);
  }
  onTick(f) { (this.ticks ??= []).push(f); }
}
