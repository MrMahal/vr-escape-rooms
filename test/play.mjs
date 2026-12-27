// Plays the whole mansion with real mouse clicks, reading the answers the way a player would act on them.
// node test/play.mjs <level> <seed> [part: all|study|workshop|tower] [shots prefix]
// VR=1 plays it on a pretend Quest 3 with controllers instead of a mouse.
// A part starts with the earlier rooms already solved, so the three can run side by side.
import { serve, launch, open, openVR, tick } from './lib.mjs'; import fs from 'node:fs'; import { FINGER, SIZE, ctx, finger } from './finger.mjs';
const VR = !!process.env.VR; const [level = 'medium', seed = '5', part = 'all', shots] = process.argv.slice(2); const srv = await serve(), b = await launch(); const W = FINGER ? SIZE[0] : shots ? 900 : 420, H = FINGER ? SIZE[1] : shots ? 600 : 280, t0 = Date.now(); let fails = 0; const say = (...a) => console.log(`[${level} ${seed} ${part}]`, ...a);
const init = `localStorage.setItem('ver.settings', JSON.stringify({ level: '${level}', music: 0 }))`; const pg = VR ? await openVR(b, srv.url, `fresh&seed=${seed}`, { init, w: H, h: H }) : await open(b, srv.url, `fresh&auto&seed=${seed}`, { w: W, h: H, init, ...ctx }); if (!VR) await pg.addScriptTag({ content: fs.readFileSync(new URL('./hand.js', import.meta.url), 'utf8') });
await pg.evaluate(() => { const t = game.toast.bind(game); game.said = []; game.toast = (x, s, w) => { game.said.push(x); t(x, s, w); game.speech.visible = false; }; });
const cx = W / 2, cy = H / 2; const wait = ms => pg.waitForTimeout(ms); const ev = (f, a) => pg.evaluate(f, a); let n = 0;
/** Wait for doors, drawers and gliding objects to finish moving. */
const settle = () => pg.waitForFunction(() => !game.theme.anims.length && !game.interact.things.some(t => t.fly), null, { timeout: process.env.DUO ? 150000 : 90000 }).catch(() => { fails++; say('FAIL something never stopped moving'); });
const F = FINGER && finger(pg, (...a) => { fails++; say('FAIL', ...a); });
const click = F ? F.click : VR ? async () => { await tick(pg); await ev(() => Q.point(bot.target)); await tick(pg); const had = await ev(() => { const h = !!bot.held(); Q.btn('trigger', h ? 0 : 1); return h; }); await tick(pg); if (!had && !(await ev(() => !!bot.held()))) { await ev(() => Q.btn('trigger', 0)); await tick(pg); } } : async () => { await pg.mouse.move(cx, cy); await wait(60); await pg.mouse.down(); await wait(30); await pg.mouse.up(); await wait(40); };
const letGo = F ? F.letGo : () => ev(v => { if (v) return Q.btn('trigger', 0); game.input.mouse.dropNext = true; game.interact.release(game.input.mouse); }, VR);
/** Stand somewhere allowed, look at the thing, click it. `sel` is code giving the Thing. */
const use = async (sel, name) => { const r = await ev(s => { const t = eval(s); const x = t && bot.goto(t); return x && { ...x, on: t.enabled }; }, sel); if (!r) { fails++; say('FAIL cannot reach', name ?? sel); return false; } await click(); return r; };
const putAt = async (sel, name) => { if (F && !await F.carry(sel, name)) return; const r = await ev(s => { const k = eval(s); const p = k.world(new THREE.Vector3()); return bot.goto(null, { held: true, at: p }); }, sel); if (!r) { fails++; say('FAIL cannot reach socket', name ?? sel); return; } await wait(260); await click(); await wait(60); await settle(); };
const turn = async (sel, value, name) => { for (let i = 0; i < 14; i++) { const v = await ev(s => eval(s).value, sel); if (v === value) return; if (!await use(`bot.thing(${sel}.o)`, name)) return; await wait(30); } fails++; say('FAIL dial never reached', name, value); };
const solved = async (id, ms = 15000) => { if (pg.errors.length) { say('FAIL page error before', id, pg.errors[0]); process.exit(1); } try { await pg.waitForFunction(i => game.theme.solved.has(i), id, { timeout: ms }); say('solved', id, Math.round((Date.now() - t0) / 1000) + 's'); } catch { fails++; say('FAIL not solved', id, JSON.stringify(await ev(() => ({ s: bot.state(), said: game.said.slice(-3) })))); await ev(i => game.theme.solve(i), id); } if (shots) { await wait(300); await pg.screenshot({ path: `${shots}_${++n}_${id}.png` }); } };
const st = 'game.theme.study', sh = 'game.theme.shop', tw = 'game.theme.tower';
const R1 = ['clock', 'drawer', 'casket', 'volume', 'books'], R2 = ['valves', 'gears', 'orrery', 'bells']; const skip = { workshop: R1, tower: [...R1, ...R2] }[part] ?? []; await ev(a => a.forEach(i => game.theme.solve(i, true)), skip); const doing = r => part === 'all' || part === r;
// ---- study
if (doing('study')) {
await use(`bot.thing(${st}.photo.o)`, 'photo'); await wait(250); if (!(await ev(() => !!bot.held()))) { fails++; say('FAIL photo not picked up'); } if (shots && !VR) { await pg.keyboard.press('KeyF'); await wait(900); await pg.screenshot({ path: `${shots}_0_photo.png` }); } await letGo(); await settle();
const [h, m] = await ev(() => game.theme.study.time); await turn(st + '.min', m / 5, 'minute hand'); await turn(st + '.hour', h, 'hour hand'); await solved('clock'); await settle();
await use(`${st}.key`, 'key'); await wait(200); await putAt(`game.interact.sockets.find(s => s.accepts(${st}.key))`, 'keyhole'); await solved('drawer'); await settle();
const w = await ev(() => game.theme.study.drums.map((q, i) => q.o.userData.L.indexOf(game.theme.study.word[i]))); for (let i = 0; i < 4; i++) await turn(`${st}.drums[${i}]`, w[i], 'letter wheel ' + i); await solved('casket'); await settle();
await use(`${st}.missing`, 'red book'); await wait(200); await putAt(`game.interact.sockets.find(s => s.accepts(${st}.missing))`, 'gap in shelf'); await solved('volume'); await settle();
await use(`${st}.lens`, 'lens'); await wait(300); await ev(() => { const o = game.theme.study.books[game.theme.study.seq[0]].o; bot.goto(null, { held: true, at: o.localToWorld(new THREE.Vector3(.11, .165, 0)) }); }); await settle(); if (shots) await pg.screenshot({ path: `${shots}_4b_lens.png` }); await letGo(); await settle();
for (const i of await ev(() => game.theme.study.seq)) { await use(`${st}.books[${i}].thing`, 'red volume ' + i); await settle(); } await solved('books'); await settle();
}
// ---- workshop: solve the three valves from the gauges alone
if (doing('workshop')) {
await turn(sh + '.valves[0]', await ev(() => +game.theme.puzzles.find(p => p.id === 'valves').hints[2].match(/right wheel (\d)/)[1]), 'valve 0'); await turn(sh + '.valves[1]', await ev(() => +game.theme.puzzles.find(p => p.id === 'valves').hints[2].match(/middle wheel (\d)/)[1]), 'valve 1'); await turn(sh + '.valves[2]', await ev(() => +game.theme.puzzles.find(p => p.id === 'valves').hints[2].match(/left wheel (\d)/)[1]), 'valve 2'); await solved('valves'); await wait(300);
for (const k of 'ABC') { await use(`${sh}.gears.${k}`, 'gear ' + k); await wait(200); await putAt(`${sh}.pegs.${k}`, 'peg ' + k); } await solved('gears');
const orb = await ev(() => { const c = ['straight at the door', 'ahead and to the right', 'to the right', 'back and to the right', 'straight back', 'back and to the left', 'to the left', 'ahead and to the left']; const t = game.theme.puzzles.find(p => p.id === 'orrery').hints[2]; return ['moon', 'giant', 'ringed planet'].map(n => c.indexOf(t.match(new RegExp(n + ' ([a-z ]+?)\\.'))[1])); }); for (let i = 0; i < 3; i++) await turn(`${sh}.arms[${i}]`, orb[i], 'planet ' + i); await solved('orrery'); await settle();
await use(`${sh}.crank`, 'music box'); await settle(); for (const i of await ev(() => game.theme.shop.tune)) { await use(`${sh}.bells[${i}]`, 'bell ' + i); await wait(120); } await solved('bells'); await settle();
}
// ---- tower
if (doing('tower')) {
await use(`${sh}.esc`, 'escapement'); await wait(250); await putAt(`game.interact.sockets.find(s => s.accepts(${sh}.esc))`, 'spindle'); await solved('escapement');
const need = await ev(() => game.theme.tower.need); for (let k = 0; k < need.length; k++) { await use(`${tw}.w.find(w => w.weight === ${need[k]})`, 'weight ' + need[k]); await wait(200); await putAt(`game.interact.sockets.filter(s => s.accepts(${tw}.w[0]) && s.attach === game.theme.sections[2].get('tray') && !s.item)[0]`, 'tray'); } await solved('weights'); await wait(300);
const [hh, mm] = await ev(() => game.theme.tower.time); await turn(tw + '.wh', (12 - hh % 12) % 12, 'hour wheel'); await turn(tw + '.wm', (12 - mm / 5) % 12, 'minute wheel'); await settle(); if (shots) { await ev(() => { game.loco.place(-14.0, .3, Math.PI / 2); game.input.pitch = .2; }); await wait(300); await pg.screenshot({ path: `${shots}_9b_dial.png` }); }
await use(`${tw}.rope`, 'bell rope'); await solved('dawn'); try { await pg.waitForFunction(() => !game.playing && game.menu.visible, null, { timeout: process.env.DUO ? 240000 : 60000 }); say('ending shown'); } catch { fails++; say('FAIL no ending'); } if (shots) { await wait(300); await pg.screenshot({ path: `${shots}_end.png` }); }
}
if (pg.errors.length) { fails += pg.errors.length; pg.errors.slice(0, 8).forEach(e => say('PAGE', e)); } say(fails ? `FAILED ${fails}` : 'PASSED', Math.round((Date.now() - t0) / 1000) + 's'); await b.close(); await srv.close(); process.exit(fails ? 1 : 0);
