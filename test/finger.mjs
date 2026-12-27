// FINGER=1 : the robot player uses a finger on a pretend upright Android phone. It taps with real touches and WALKS, by tapping, with things in its hand.
// (The mouse robot is put straight where it needs to be. That's how a key that flew home when you walked got past it.)
import { PHONE } from './lib.mjs';
export const FINGER = !!process.env.FINGER && !process.env.VR, SIZE = [412, 839], ctx = FINGER ? { ctx: PHONE } : {}; export let walks = 0;
export function finger(pg, fail) {
  const wait = ms => pg.waitForTimeout(ms), ev = (f, a) => pg.evaluate(f, a), tapAt = async (x, y) => { await wait(60); await pg.touchscreen.tap(x, y); await wait(50); };
  const letGo = async () => { if (!await ev(() => !!bot.held())) return; await wait(200); const b = await pg.$('#bdrop'); if (!await b.isVisible()) return fail('no Put back button'); await b.tap(); await wait(60); if (await ev(() => !!bot.held())) fail('Put back did nothing'); };
  /** Walk to within reach of a place by tapping the floor in front of it, or the furniture under it, still holding what we hold. */
  const carry = async (sel, name) => {
    for (let i = 0; i < 7; i++) {
      const r = await ev(([s, i]) => { const w = eval(s).world(new THREE.Vector3()), e = game.camera.getWorldPosition(new THREE.Vector3()), d = Math.hypot(w.x - e.x, w.z - e.z); if (d < 1.7) return { d }; const step = Math.max(.6, Math.min(d - .7, 2.6 - .3 * i)), a = [0, .35, -.35, .7, -.7, 1.1, -1.1][i], dx = (w.x - e.x) / d, dz = (w.z - e.z) / d, c = Math.cos(a), q = Math.sin(a); const f = new THREE.Vector3(e.x + (dx * c - dz * q) * step, 0, e.z + (dx * q + dz * c) * step); game.toast = game.toast; bot.look(f); const m = game.input.mouse; (game.input.ndc ??= new THREE.Vector2()).set(0, 0); game.input.updateMouse(); const k = bot.held(); return { d, k: k?.nid, onto: game.interact.target(m), thing: game.interact.pick(m).thing?.nid, x: e.x, z: e.z }; }, [sel, i]);
      if (!r.k && r.d >= 1.7) return fail('nothing in hand on the way to', name ?? sel); if (r.d < 1.7) return true; if (r.onto || r.thing) continue; await tapAt(SIZE[0] / 2, SIZE[1] / 2); await wait(380); await pg.waitForFunction(() => !game.loco.job, null, { timeout: 8000 }).catch(() => {}); walks++;
      const k = await ev(() => bot.held()?.nid); if (k !== r.k) return fail('it left the hand while walking to', name ?? sel);
    }
    const d = await ev(s => { const w = eval(s).world(new THREE.Vector3()), e = game.camera.getWorldPosition(new THREE.Vector3()); return Math.hypot(w.x - e.x, w.z - e.z); }, sel); if (d > 3.2) console.log('  (still', d.toFixed(1), 'm from', name ?? sel, 'after walking)'); return true;
  };
  return { click: () => tapAt(SIZE[0] / 2, SIZE[1] / 2), letGo, carry, walks: () => walks };
}
