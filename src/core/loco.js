import * as THREE from 'three';
import * as audio from './audio.js'; import { log } from './report.js';
/** Movement that can't make you ill: a quick blink to a new spot, and turning in steps. Joystick walking is opt-in. */
export class Loco {
  constructor(game) {
    this.game = game; this.zones = []; this.blocks = []; const s = game.scene;
    const ring = new THREE.Mesh(new THREE.RingGeometry(.17, .24, 40), new THREE.MeshBasicMaterial({ color: 0xffd58a, transparent: true, opacity: .9, depthWrite: false, toneMapped: false })); ring.rotation.x = -Math.PI / 2; const dot = new THREE.Mesh(new THREE.CircleGeometry(.05, 20), ring.material); dot.rotation.x = -Math.PI / 2; this.marker = new THREE.Group(); this.marker.add(ring, dot); this.marker.visible = false; this.marker.renderOrder = 8; s.add(this.marker);
    this.fade = new THREE.Mesh(new THREE.SphereGeometry(.12, 12, 8), new THREE.MeshBasicMaterial({ color: 0, transparent: true, opacity: 0, side: THREE.BackSide, depthTest: false, depthWrite: false })); this.fade.renderOrder = 100; this.fade.visible = false; game.camera.add(this.fade); this.f = 0; this.ft = 0;
    this.vig = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, uniforms: { k: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4( position.xy * 0.4, -0.2, 1.0 ); }', fragmentShader: 'uniform float k; varying vec2 v; void main(){ gl_FragColor = vec4( 0.0, 0.0, 0.0, k * smoothstep( 0.22, 0.42, length( v ) ) ); }' })); this.vig.frustumCulled = false; this.vig.renderOrder = 99; this.vig.visible = false; game.camera.add(this.vig);
  }
  /** Zones are [x0,x1,z0,z1]; blocks are furniture. */
  setMap(zones, blocks) { this.zones = zones; this.blocks = blocks; }
  ok(x, z) { return this.zones.some(q => (!q.open || q.open()) && x >= q[0] && x <= q[1] && z >= q[2] && z <= q[3]) && !this.blocks.some(b => (!b.off || !b.off()) && x > b[0] && x < b[1] && z > b[2] && z < b[3]); }
  /** Nearest place you may stand, or null when it's too far from where you pointed. */
  nearest(x, z, max = .75) { if (this.ok(x, z)) return [x, z]; for (let r = .06; r <= max; r += .06) for (let a = 0; a < 20; a++) { const nx = x + r * Math.cos(a * Math.PI / 10), nz = z + r * Math.sin(a * Math.PI / 10); if (this.ok(nx, nz)) return [nx, nz]; } return null; }
  aim(p) {
    p.floor = null; const d = p.ray.direction, o = p.ray.origin; if (d.y > -.06) return null; const y0 = this.floorY ?? 0; const t = (y0 - o.y) / d.y; if (t > 9) return null; const x = o.x + d.x * t, z = o.z + d.z * t; const n = this.nearest(x, z, .7); if (!n) return null; const head = this.game.eye; if (!this.clear(head.x, head.z, n[0], n[1])) return null; p.floor = { x: n[0], z: n[1], dist: t }; return p.floor;
  }
  /** Tapped a wall, a shelf or a cupboard rather than the floor: the nearest place to stand in front of it. */
  towards(p) {
    const d = p.ray.direction, o = p.ray.origin; if (d.y > .35) return null; const len = Math.hypot(d.x, d.z), y0 = this.floorY ?? 0; let x = o.x, z = o.z; const near = (x, z) => this.zones.some(q => (!q.open || q.open()) && x > q[0] - .5 && x < q[1] + .5 && z > q[2] - .5 && z < q[3] + .5);
    for (let t = .1; t < 9; t += .1) { const nx = o.x + d.x * t, nz = o.z + d.z * t; if (o.y + d.y * t < y0 || !near(nx, nz)) break; x = nx; z = nz; } if (Math.hypot(x - o.x, z - o.z) < .3 * len) return null; const n = this.nearest(x, z, 1.4); if (!n || Math.hypot(n[0] - o.x, n[1] - o.z) < .25 || !this.clear(o.x, o.z, n[0], n[1])) return null; return { x: n[0], z: n[1], dist: 1 };
  }
  /** Stops you teleporting through a wall into a room you haven't opened. */
  clear(x0, z0, x1, z1) { const s = this.nearest(x0, z0, 1.2); if (!s) return true; const n = Math.ceil(Math.hypot(x1 - s[0], z1 - s[1]) / .12); let gap = 0; for (let i = 0; i <= n; i++) { const x = s[0] + (x1 - s[0]) * i / n, z = s[1] + (z1 - s[1]) * i / n; const inside = this.zones.some(q => (!q.open || q.open()) && x >= q[0] - .1 && x <= q[1] + .1 && z >= q[2] - .1 && z <= q[3] + .1); gap = inside ? 0 : gap + 1; if (gap > 3) return false; } return true; }
  blink(fn) { if (this.job) return; this.job = fn; this.ft = 1; }
  teleport(f) { audio.play('grab', null, .35); this.blink(() => this.place(f.x, f.z)); }
  /** Put the player's head over x,z, optionally facing a yaw. */
  place(x, z, yaw) { const { rig, camera } = this.game; if (!Number.isFinite(x + z)) return log(`no such place ${x} ${z}`); if (yaw !== undefined) { if (this.game.renderer.xr.isPresenting) { const e = new THREE.Euler().setFromQuaternion(camera.getWorldQuaternion(new THREE.Quaternion()), 'YXZ'); rig.rotation.y += yaw - e.y; } else { rig.rotation.y = 0; this.game.input.yaw = yaw; this.game.input.pitch = -.08; camera.rotation.set(-.08, yaw, 0, 'YXZ'); } rig.updateMatrixWorld(true); camera.updateWorldMatrix(true, false); } const h = camera.getWorldPosition(new THREE.Vector3()); rig.position.x += x - h.x; rig.position.z += z - h.z; rig.updateMatrixWorld(true); camera.getWorldPosition(this.game.eye); /* anything put in front of you next goes in front of where you are now */ }
  turn(a) { this.blink(() => { const { rig, camera } = this.game; const h = camera.getWorldPosition(new THREE.Vector3()); rig.rotation.y += a; rig.updateMatrixWorld(true); const n = camera.getWorldPosition(new THREE.Vector3()); rig.position.x += h.x - n.x; rig.position.z += h.z - n.z; rig.updateMatrixWorld(true); }); }
  slide(x, z, dt, speed = 1.3) { const { camera, rig } = this.game; const e = new THREE.Euler().setFromQuaternion(camera.getWorldQuaternion(new THREE.Quaternion()), 'YXZ'); const s = Math.sin(e.y), c = Math.cos(e.y); const dx = (x * c + z * s) * dt * speed, dz = (-x * s + z * c) * dt * speed; const h = this.game.eye; let mx = dx, mz = dz; if (!this.ok(h.x + dx, h.z + dz)) { if (this.ok(h.x + dx, h.z)) mz = 0; else if (this.ok(h.x, h.z + dz)) mx = 0; else return; } rig.position.x += mx; rig.position.z += mz; this.moving = .25; }
  update(dt) {
    const g = this.game, set = g.settings; if (this.job && this.f >= .99) { try { this.job(); } catch (e) { g.fault('blink', e); } finally { this.job = null; } this.hold = .04; } /* whatever happens in the dark, the light comes back */ if (!this.job) { if (this.hold > 0) this.hold -= dt; else this.ft = 0; }
    // lean or step through a wall and the view goes dark until you're back, so there's never an outside to see
    if (g.renderer.xr.isPresenting && g.playing && !this.job) { const e = g.eye; const inn = this.zones.some(q => (!q.open || q.open()) && e.x > q[0] - .42 && e.x < q[1] + .42 && e.z > q[2] - .42 && e.z < q[3] + .42); this.out = !inn; if (this.out) this.ft = .94; this.away = inn || g.lost ? 0 : (this.away ?? 0) + dt; if (inn && this.ok(e.x, e.z)) this.good = [e.x, e.z];
      /* Out in the dark for a few seconds? The headset has probably moved its idea of the middle of the floor. Nothing can be seen, so bring you back to where you last stood. */ if (this.away > 2.5) { this.away = 0; const n = this.good && this.nearest(...this.good, 1.2); if (n) { log(`put back from ${e.x.toFixed(1)} ${e.z.toFixed(1)}`); this.blink(() => this.place(n[0], n[1])); } } } else this.away = 0;
    if (g.reset) this.f = this.ft = 1; const s = dt / (this.ft ? .09 : .16); this.f = this.ft ? Math.min(this.ft, this.f + s) : Math.max(0, this.f - s); this.fade.visible = this.f > .002; this.fade.material.opacity = this.f; this.moving = Math.max(0, (this.moving ?? 0) - dt); const k = this.vig.material.uniforms.k; const tgt = this.moving > 0 && g.renderer.xr.isPresenting ? .96 : 0; k.value += (tgt - k.value) * Math.min(1, dt * 12); this.vig.visible = k.value > .01;
    let mark = null; if (g.renderer.xr.isPresenting && g.playing) for (const p of g.input.pointers) {
      if (!p.active || p.held) continue; if (p.aiming && p.floor) mark = p.floor; const x = p.stick.x, y = p.stick.y;
      if (Math.abs(x) > .7 && Math.abs(y) < .6 && !(set.move === 'smooth' && p.handed === 'left')) { if (p.snapReady) { p.snapReady = false; this.turn(-Math.sign(x) * THREE.MathUtils.degToRad(set.snap)); } } else if (Math.abs(x) < .35) p.snapReady = true;
      if (set.move === 'smooth' && p.handed === 'left') { if (x || y) this.slide(x, y, dt); } else if (y < -.6) { p.stickAim = true; if (p.floor) mark = p.floor; p.lastFloor = p.floor; } else if (p.stickAim && y > -.3) { p.stickAim = false; if (p.lastFloor) this.teleport(p.lastFloor); }
    }
    this.marker.visible = !!mark; if (mark) { this.marker.position.set(mark.x, (this.floorY ?? 0) + .02, mark.z); const q = 1 + .06 * Math.sin(performance.now() * .006); this.marker.scale.setScalar(q); }
  }
}
