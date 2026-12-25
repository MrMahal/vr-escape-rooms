import * as THREE from 'three';
import { Game } from './core/game.js'; import { loadFonts } from './core/ui.js'; import * as audio from './core/audio.js'; import { log, report } from './core/report.js'; import { ROOMS } from './rooms/index.js';
const $ = id => document.getElementById(id); const q = new URLSearchParams(location.search); const touch = matchMedia('(pointer: coarse)').matches;
const game = new Game($('c')); let room, ready = false, xrOK = false; if (q.has('test')) { window.game = game; window.THREE = THREE; }
const note = t => { $('note').textContent = t; };
const buttons = () => { $('vr').disabled = !ready || !xrOK; $('flat').disabled = !ready; };
async function choose(id, fresh) {
  ready = false; buttons(); room = ROOMS.find(r => r.id === id); [...$('rooms').children].forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id)); $('bar').hidden = false; $('bar').firstElementChild.style.width = '3%'; note('Opening ' + room.title + '...');
  try { const T = (await room.load()).default; await game.load(T, { resume: !fresh, seed: q.has('seed') ? +q.get('seed') : undefined, progress: f => { $('bar').firstElementChild.style.width = Math.round(4 + f * 96) + '%'; } }); ready = true; localStorage.setItem('ver.room', id); $('bar').hidden = true; note(xrOK ? 'Ready. Put your headset on and press Enter VR.' : 'Ready. Open this same address in your Quest browser for VR.'); }
  catch (e) { log('load failed ' + e.message); console.error(e); note('That room didn\'t load. Check your connection, then tap it again.'); } buttons();
}
for (const r of ROOMS) { const b = document.createElement('button'); b.className = 'room'; b.dataset.id = r.id; b.innerHTML = `${r.title}<small>${r.sub}</small>`; b.onclick = () => choose(r.id); $('rooms').append(b); }
const show = on => { $('start').style.display = on ? 'none' : ''; $('hud').style.display = on && !game.renderer.xr.isPresenting ? 'flex' : 'none'; };
$('vr').onclick = async () => { audio.unlock(); try { const s = await navigator.xr.requestSession('immersive-vr', { optionalFeatures: ['local-floor', 'bounded-floor', 'hand-tracking', 'layers'] }); await game.renderer.xr.setSession(s); show(true); $('hud').style.display = 'none'; } catch (e) { log('enter vr ' + e.message); note('Your headset said no to VR: ' + e.message); } };
let tipT; const tip = (t, s = 9) => { $('tip').textContent = t; $('tip').style.display = 'block'; clearTimeout(tipT); tipT = setTimeout(() => { $('tip').style.display = 'none'; }, s * 1000); };
$('flat').onclick = () => { audio.unlock(); show(true); if (q.has('auto') || game.resumed) game.begin(); else game.showLobby(); tip(touch ? 'Drag to look. Tap the floor to move, tap things to use them. Tap again to let go.' : 'Drag to look, click the floor or use WASD to move. Click things to use them, click again to let go. F turns over what you hold.', 12); };
game.onExitXR = () => { if (game.lobby) show(false); else { show(true); $('hud').style.display = 'flex'; } }; game.onClock = (t, low) => { $('clock').textContent = t; $('clock').className = low ? 'low' : ''; };
$('bflip').onclick = () => { const h = game.input.mouse.held; if (h) h.spinTo = (h.spinTo ?? 0) + Math.PI; }; $('bdrop').onclick = () => { const p = game.input.mouse; if (p.held) { p.dropNext = 'home'; game.interact.release(p); } };
setInterval(() => { $('hold').style.display = game.input.mouse.held && !game.renderer.xr.isPresenting ? 'flex' : 'none'; }, 150); $('bmenu').onclick = () => game.toggleMenu(); $('bhint').onclick = () => game.hint();
if (q.has('report')) { const p = document.createElement('textarea'); p.readOnly = true; p.style.cssText = 'width:100%;height:50vh'; p.value = report(); $('card').append(p); }
(async () => { xrOK = !!(await navigator.xr?.isSessionSupported?.('immersive-vr').catch(() => false)); navigator.xr?.addEventListener?.('devicechange', async () => { xrOK = await navigator.xr.isSessionSupported('immersive-vr').catch(() => false); buttons(); }); await loadFonts(); const last = q.get('room') ?? localStorage.getItem('ver.room'); await choose(ROOMS.find(r => r.id === last)?.id ?? ROOMS[0].id, q.has('fresh')); if (q.has('auto')) $('flat').onclick(); })();
