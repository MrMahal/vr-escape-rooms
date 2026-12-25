// Runs in the page, before anything else: a pretend Quest 3 with two controllers.
(() => {
  delete window.XRWebGLBinding; const d = window.quest = new IWER.XRDevice(IWER.metaQuest3); d.installRuntime({ forceInstall: true }); d.position.set(0, 1.62, 0); d.stereoEnabled = false;
  const q = window.Q = {
    hand(s = 'right') { return d.controllers[s]; },
    /** Hold a controller at a world position, pointing at a world target. */
    aim(target, from, s = 'right', roll = 0) { const inv = game.rig.matrixWorld.clone().invert(); const a = from.clone().applyMatrix4(inv), b = target.clone().applyMatrix4(inv); const m = new THREE.Matrix4().lookAt(a, b, new THREE.Vector3(0, 1, 0)); const r = new THREE.Quaternion().setFromRotationMatrix(m).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), roll)); const c = q.hand(s); c.position.set(a.x, a.y, a.z); c.quaternion.set(r.x, r.y, r.z, r.w); },
    /** Point from just in front of the face, the way people do when they sight along their hand. */
    point(target, s = 'right') { const e = game.camera.getWorldPosition(new THREE.Vector3()); const dir = target.clone().sub(e); const L = dir.length(); q.aim(target, e.addScaledVector(dir.normalize(), Math.min(.2, L * .5)), s); },
    btn(id, v, s = 'right') { q.hand(s).updateButtonValue(id, v); }, stick(x, y, s = 'right') { q.hand(s).updateAxes('thumbstick', x, y); },
    /** Middle of a button on a floating panel, in world space. */
    button(panel, label) { const r = panel.rects.find(k => k[4].label === label); return r && panel.localToWorld(new THREE.Vector3(((r[0] + r[2] / 2) / panel.px - .5) * panel.w, (.5 - (r[1] + r[3] / 2) / panel.H) * panel.ph, 0)); },
    /** Watch every frame: if the view ever shifts while you can see it, that's a comfort fault. */
    watch() { const w = q.log = { jumps: [], frames: 0, max: 0 }; let last = null; const f = game.renderer.render.bind(game.renderer); game.renderer.render = (s, c) => { f(s, c); if (s !== game.scene || c !== game.camera) return; const p = game.rig.position, r = game.rig.rotation.y; w.frames++; if (last) { const m = Math.hypot(p.x - last.x, p.z - last.z, p.y - last.y), t = Math.abs(r - last.r); if ((m > .0005 || t > .0005) && game.loco.f < .9 && !w.free) w.jumps.push([+m.toFixed(3), +t.toFixed(3), +game.loco.f.toFixed(2)]); } last = { x: p.x, y: p.y, z: p.z, r }; }; },
  };
})();
