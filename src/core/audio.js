import * as THREE from 'three';
/** Every sound is synthesised here, so there's nothing to license and nothing to download. */
let ctx, master, wet, noiseBuf, musicGain, voiceGain; const _p = new THREE.Vector3(), _f = new THREE.Vector3(), _u = new THREE.Vector3();
export const volumes = { music: .5, sfx: 1, voice: 1 }; /** For the tests: what's being said, if anything. */ export const speaking = () => talking;
export function unlock() {
  if (ctx) { if (ctx.state === 'suspended') ctx.resume(); return; }
  const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
  ctx = new AC({ latencyHint: 'interactive' });
  const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; comp.connect(ctx.destination);
  master = ctx.createGain(); master.gain.value = .8; master.connect(comp);
  noiseBuf = ctx.createBuffer(1, ctx.sampleRate * 3, ctx.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  const ir = ctx.createBuffer(2, ctx.sampleRate * 1.7, ctx.sampleRate);
  for (let c = 0; c < 2; c++) { const b = ir.getChannelData(c); for (let i = 0; i < b.length; i++) b[i] = (Math.random() * 2 - 1) * Math.exp(-i / ctx.sampleRate * 4.2) * (i < 300 ? i / 300 : 1); }
  const rv = ctx.createConvolver(); rv.buffer = ir; wet = ctx.createGain(); wet.gain.value = .22; wet.connect(rv).connect(master);
  musicGain = ctx.createGain(); musicGain.gain.value = volumes.music; musicGain.connect(master); musicGain.connect(wet);
  voiceGain = ctx.createGain(); { const c = ctx.createDynamicsCompressor(); c.threshold.value = -8; c.ratio.value = 3; c.attack.value = .004; c.release.value = .18; voiceGain.connect(c).connect(ctx.destination); } // only there to stop a loud word from breaking up
}
export const suspend = () => ctx?.suspend(); export const resume = () => ctx?.resume();
export function setReverb(v) { if (ctx) wet.gain.setTargetAtTime(v, ctx.currentTime, .3); }
export function listener(cam) {
  if (!ctx) return; const l = ctx.listener; cam.getWorldPosition(_p); cam.getWorldDirection(_f); _u.set(0, 1, 0).applyQuaternion(cam.getWorldQuaternion(new THREE.Quaternion()));
  if (l.positionX) { const t = ctx.currentTime + .02; const s = (a, v) => a.linearRampToValueAtTime(v, t); s(l.positionX, _p.x); s(l.positionY, _p.y); s(l.positionZ, _p.z); s(l.forwardX, _f.x); s(l.forwardY, _f.y); s(l.forwardZ, _f.z); s(l.upX, _u.x); s(l.upY, _u.y); s(l.upZ, _u.z); }
  else { l.setPosition(_p.x, _p.y, _p.z); l.setOrientation(_f.x, _f.y, _f.z, _u.x, _u.y, _u.z); }
}
function out(at, vol = 1, ref = 1.2) {
  const g = ctx.createGain(); g.gain.value = vol * volumes.sfx;
  if (at) { const p = ctx.createPanner(); p.panningModel = 'HRTF'; p.refDistance = ref; p.rolloffFactor = .9; const v = at.isObject3D ? at.getWorldPosition(new THREE.Vector3()) : at; p.positionX.value = v.x; p.positionY.value = v.y; p.positionZ.value = v.z; g.connect(p); p.connect(master); p.connect(wet); }
  else { g.connect(master); g.connect(wet); }
  return g;
}
function tone(o, f, t, a, d, { type = 'sine', at = .004, to } = {}) { const os = ctx.createOscillator(), g = ctx.createGain(); os.type = type; os.frequency.setValueAtTime(f, t); if (to) os.frequency.exponentialRampToValueAtTime(to, t + d); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(a, t + at); g.gain.exponentialRampToValueAtTime(.0001, t + at + d); os.connect(g).connect(o); os.start(t); os.stop(t + at + d + .05); }
function hiss(o, t, a, d, { type = 'bandpass', f = 1000, q = 1, to, at = .004 } = {}) { const s = ctx.createBufferSource(); s.buffer = noiseBuf; s.loop = true; const b = ctx.createBiquadFilter(); b.type = type; b.frequency.setValueAtTime(f, t); if (to) b.frequency.exponentialRampToValueAtTime(to, t + d); b.Q.value = q; const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(a, t + at); g.gain.exponentialRampToValueAtTime(.0001, t + at + d); s.connect(b).connect(g).connect(o); s.start(t, Math.random() * 2); s.stop(t + at + d + .05); }
const bellP = [[.5, .35, 1.3], [1, 1, 1], [1.19, .5, .8], [1.5, .35, .6], [2, .55, .55], [2.52, .25, .4], [3.01, .22, .3], [4.1, .14, .2]];
export const NOTE = n => 440 * 2 ** ((n - 69) / 12);
const S = {
  click: (o, t) => { hiss(o, t, .5, .02, { f: 3200, q: 2 }); tone(o, 1400, t, .16, .025, { type: 'triangle' }); },
  tick: (o, t) => { hiss(o, t, .22, .012, { f: 4200, q: 4 }); tone(o, 2100, t, .05, .02); },
  tock: (o, t) => { hiss(o, t, .22, .014, { f: 2600, q: 4 }); tone(o, 1500, t, .05, .02); },
  ratchet: (o, t) => { hiss(o, t, .6, .018, { f: 2200, q: 3 }); hiss(o, t + .02, .35, .03, { f: 900, q: 2 }); },
  grab: (o, t) => { hiss(o, t, .16, .06, { f: 700, q: .8, type: 'lowpass' }); tone(o, 220, t, .10, .05); },
  drop: (o, t) => { tone(o, 150, t, .4, .09, { to: 80 }); hiss(o, t, .25, .05, { f: 900, q: .7 }); },
  place: (o, t) => { tone(o, 330, t, .25, .1, { type: 'triangle', to: 220 }); hiss(o, t, .5, .03, { f: 2400, q: 2 }); tone(o, 990, t + .02, .12, .25); },
  paper: (o, t) => { for (let i = 0; i < 4; i++) hiss(o, t + i * .04 * Math.random() + i * .03, .10, .07, { f: 3500 + Math.random() * 2500, q: .7 }); },
  wood: (o, t) => { hiss(o, t, .5, .55, { f: 320, q: 1.4, to: 200, at: .06 }); for (let i = 0; i < 5; i++) tone(o, 95 + Math.random() * 60, t + i * .09, .12, .07, { type: 'sawtooth' }); tone(o, 90, t + .55, .55, .12, { to: 60 }); },
  bigdoor: (o, t) => { hiss(o, t, .7, 2.6, { type: 'lowpass', f: 260, q: .8, to: 130, at: .3 }); for (let i = 0; i < 22; i++) { hiss(o, t + i * .115, .3, .03, { f: 1500 + 300 * Math.sin(i), q: 3 }); tone(o, 70 + 8 * Math.sin(i * 2), t + i * .115, .18, .1, { type: 'triangle' }); } tone(o, 62, t + 2.6, .9, .5, { to: 38 }); },
  stone: (o, t) => { hiss(o, t, 1, 2.8, { type: 'lowpass', f: 180, q: 1, to: 95, at: .3 }); hiss(o, t, .22, 2.6, { f: 700, q: .7, to: 420, at: .4 }); tone(o, 50, t + 2.7, 1, .7, { to: 30 }); hiss(o, t + 2.7, .5, .4, { type: 'lowpass', f: 300 }); },
  unlock: (o, t) => { S.ratchet(o, t); S.ratchet(o, t + .09); tone(o, 180, t + .2, .4, .12, { type: 'triangle', to: 110 }); hiss(o, t + .2, .6, .04, { f: 1600, q: 2 }); },
  wrong: (o, t) => { tone(o, 130, t, .4, .22, { type: 'triangle', to: 92 }); tone(o, 98, t + .16, .4, .3, { type: 'triangle', to: 70 }); },
  success: (o, t) => { [72, 76, 79, 84, 88].forEach((n, i) => { tone(o, NOTE(n), t + i * .085, .17, .9, { type: 'sine' }); tone(o, NOTE(n) * 2, t + i * .085, .05, .5); }); },
  steam: (o, t) => { hiss(o, t, .4, .9, { type: 'highpass', f: 2600, to: 5200, at: .04 }); },
  glass: (o, t) => { [2200, 3170, 4480].forEach((f, i) => tone(o, f, t + i * .01, .12, .5)); },
  zap: (o, t) => { tone(o, 900, t, .16, .25, { type: 'sawtooth', to: 140 }); hiss(o, t, .3, .18, { f: 3000, q: 1 }); },
  beep: (o, t) => { tone(o, 1180, t, .14, .07, { type: 'square' }); }, beepok: (o, t) => { tone(o, 880, t, .13, .09, { type: 'square' }); tone(o, 1320, t + .1, .13, .16, { type: 'square' }); },
  magic: (o, t) => { for (let i = 0; i < 9; i++) tone(o, NOTE(74 + [0, 2, 4, 7, 9, 12, 14, 16, 19][i]), t + i * .05, .08, .7); hiss(o, t, .10, .9, { f: 6000, q: 1, at: .2 }); },
  slab: (o, t) => { hiss(o, t, .8, .34, { type: 'lowpass', f: 420, q: 1, to: 170, at: .03 }); hiss(o, t, .16, .28, { f: 1100, q: .8, to: 600, at: .03 }); tone(o, 74, t + .30, .7, .14, { to: 44 }); hiss(o, t + .30, .4, .05, { f: 900, q: 1 }); },
  /** A second of clapping from a big room full of people. Play it over and over for a long ovation. */
  clap: (o, t) => { for (let i = 0; i < 34; i++) hiss(o, t + Math.random() * 1.1, .10 + Math.random() * .16, .030 + Math.random() * .02, { f: 950 + Math.random() * 1100, q: 1.1 }); hiss(o, t, .10, 1.2, { f: 1500, q: .6, at: .3 }); },
  whoosh: (o, t) => { hiss(o, t, .55, .5, { f: 380, q: .8, to: 1500, at: .08 }); hiss(o, t + .1, .25, .5, { type: 'lowpass', f: 700, to: 200 }); },
  /** A big gun heard through cotton wool: it swells instead of cracking, so nobody jumps. */
  boom: (o, t) => { hiss(o, t, .9, 1.6, { type: 'lowpass', f: 210, q: .8, to: 60, at: .07 }); tone(o, 78, t, .9, 1.1, { to: 34, at: .06 }); hiss(o, t + .1, .16, 1.4, { type: 'lowpass', f: 900, to: 160, at: .12 }); }, fizz: (o, t) => { hiss(o, t, .16, 1.5, { type: 'highpass', f: 3800, to: 5600, at: .12 }); },
  splash: (o, t) => { hiss(o, t, .5, .5, { type: 'lowpass', f: 1400, to: 300 }); for (let i = 0; i < 5; i++) tone(o, 500 + Math.random() * 700, t + .1 + i * .07, .08, .06, { to: 1500 }); },
  /** One soft footstep: the heel, then the sole. */
  step: (o, t) => { tone(o, 108, t, .42, .09, { to: 58 }); hiss(o, t, .30, .06, { type: 'lowpass', f: 620, q: .7, to: 240 }); hiss(o, t + .055, .12, .07, { f: 1500, q: .8, to: 800, at: .012 }); },
  drip: (o, t) => { tone(o, 760, t, .26, .07, { to: 1550 }); tone(o, 1180, t + .09, .09, .09, { to: 1900 }); },
  /** A short pour. */
  water: (o, t) => { hiss(o, t, .22, .5, { type: 'lowpass', f: 900, q: .8, to: 1500, at: .08 }); for (let i = 0; i < 7; i++) tone(o, 420 + i * 55 + Math.random() * 160, t + .05 + i * .06, .07, .05, { to: 900 + i * 60 }); },
  /** A wet brush across wood. */
  brush: (o, t) => { hiss(o, t, .30, .17, { f: 1500, q: .7, to: 2600, at: .05 }); hiss(o, t + .13, .20, .15, { f: 2300, q: .7, to: 1100, at: .04 }); },
  /** The engine's whistle, one short and one long: a soft chord with steam in it, heard from inside the cab. */
  toot: (o, t) => whistle(o, t, .26), tooot: (o, t) => whistle(o, t, .95),
  morseS: (o, t) => { S.tock(o, t); tone(o, 640, t, .16, .10, { at: .01 }); }, morseL: (o, t) => { S.tock(o, t); for (let i = 0; i < 5; i++) tone(o, 640, t + i * .13, .15, .16, { at: .02 }); },
  chuff: (o, t) => { hiss(o, t, .5, .32, { type: 'lowpass', f: 900, q: .6, to: 260, at: .03 }); hiss(o, t, .16, .4, { type: 'highpass', f: 2400, to: 3600, at: .05 }); }, clunk: (o, t) => { tone(o, 210, t, .5, .10, { type: 'triangle', to: 96 }); hiss(o, t, .7, .03, { f: 1500, q: 1.5 }); tone(o, 640, t + .012, .12, .3); tone(o, 96, t + .05, .45, .16, { to: 58 }); },
};
function whistle(o, t, d) { for (const [f, a, w] of [[466, .20, 'triangle'], [587, .15, 'sine'], [698, .13, 'sine'], [932, .05, 'sine']]) { const s = ctx.createOscillator(), g = ctx.createGain(); s.type = w; s.frequency.setValueAtTime(f * .955, t); s.frequency.exponentialRampToValueAtTime(f, t + .10); s.frequency.setValueAtTime(f, t + d); s.frequency.exponentialRampToValueAtTime(f * .93, t + d + .22); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(a, t + .07); g.gain.setValueAtTime(a, t + d); g.gain.linearRampToValueAtTime(0, t + d + .22); s.connect(g).connect(o); s.start(t); s.stop(t + d + .3); } hiss(o, t, .12, d + .25, { type: 'highpass', f: 2200, at: .05 }); }
export function play(name, at, vol = 1, delay = 0) { if (!ctx || ctx.state !== 'running') return; (S[name] ?? S.tick)(out(at, vol), ctx.currentTime + .005 + delay); }
export function bell(note, at, vol = 1, dur = 2.2, delay = 0) { if (!ctx) return; const o = out(at, vol, 2.5), t = ctx.currentTime + .005 + delay, f = NOTE(note); for (const [r, a, d] of bellP) tone(o, f * r, t, a * .2, dur * d, { at: .002 }); hiss(o, t, .25, .02, { f: 5000, q: 1 }); }
export function pluck(note, at, vol = 1, delay = 0) { if (!ctx) return; const o = out(at, vol, 1.5), t = ctx.currentTime + .005 + delay, f = NOTE(note); tone(o, f, t, .3, 1.1); tone(o, f * 3.98, t, .09, .35); tone(o, f * 2, t, .08, .7); hiss(o, t, .12, .01, { f: 7000 }); }
/** One long note from a whale a good way off: it slides up into the note, wavers, and lets go. */
export function whale(note, at, vol = 1, dur = .8, delay = 0) { if (!ctx) return; const o = out(at, vol, 4), t = ctx.currentTime + .005 + delay, f = NOTE(note); for (const [r, a, w] of [[1, .34, 'sine'], [2.005, .10, 'sine'], [3.01, .035, 'triangle']]) { const s = ctx.createOscillator(), g = ctx.createGain(), l = ctx.createOscillator(), k = ctx.createGain(); s.type = w; s.frequency.setValueAtTime(f * r * .86, t); s.frequency.exponentialRampToValueAtTime(f * r, t + .16); s.frequency.setValueAtTime(f * r, t + dur * .75); s.frequency.exponentialRampToValueAtTime(f * r * .94, t + dur + .15); l.frequency.value = 5.2; k.gain.value = f * r * .008; l.connect(k).connect(s.frequency); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(a, t + .10); g.gain.setValueAtTime(a, t + dur * .6); g.gain.exponentialRampToValueAtTime(.0001, t + dur + .3); s.connect(g).connect(o); s.start(t); l.start(t); s.stop(t + dur + .35); l.stop(t + dur + .35); } hiss(o, t, .03, dur, { type: 'lowpass', f: 500, at: .1 }); }
/** A dull old bell off a cow: two notes that don't quite agree, and a short clank. */
export function cowbell(note, at, vol = 1, delay = 0) { if (!ctx) return; const o = out(at, vol, 2), t = ctx.currentTime + .005 + delay, f = NOTE(note); tone(o, f, t, .34, .85, { at: .002 }); tone(o, f * 1.503, t, .17, .42, { at: .002, type: 'triangle' }); tone(o, f * 2.71, t, .09, .20, { at: .002 }); tone(o, f * 4.07, t, .05, .11, { at: .002 }); hiss(o, t, .20, .018, { f: 3600, q: 1.2 }); }
/** Looping beds. Returns { stop, gain }. */
export function loop(kind, at, vol = 1) {
  if (!ctx) return { stop() {}, set() {} }; const o = out(at, 0, 1.4); const nodes = []; let timer;
  const bed = (type, f, q, a, lfo) => { const s = ctx.createBufferSource(); s.buffer = noiseBuf; s.loop = true; const b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; const g = ctx.createGain(); g.gain.value = a; s.connect(b).connect(g).connect(o); s.start(0, Math.random() * 2); nodes.push(s); if (lfo) { const l = ctx.createOscillator(), k = ctx.createGain(); l.frequency.value = lfo; k.gain.value = a * .5; l.connect(k).connect(g.gain); l.start(); nodes.push(l); } };
  const hum = (f, a, type = 'sine') => { const s = ctx.createOscillator(); s.type = type; s.frequency.value = f; const g = ctx.createGain(); g.gain.value = a; s.connect(g).connect(o); s.start(); nodes.push(s); };
  if (kind === 'fire') { bed('lowpass', 420, .4, .22, .31); timer = setInterval(() => { if (Math.random() < .55) hiss(o, ctx.currentTime, .10 + Math.random() * .35, .008 + Math.random() * .03, { f: 1200 + Math.random() * 3500, q: 1.5 }); }, 130); }
  if (kind === 'wind') { bed('bandpass', 330, 1.6, .20, .07); bed('bandpass', 620, 3, .06, .13); }
  if (kind === 'hooves') { bed('lowpass', 110, .8, .22, .9); timer = setInterval(() => { const t = ctx.currentTime + .02; for (const d of [0, .09, .20]) hiss(o, t + d + Math.random() * .03, .16 + .10 * Math.random(), .05, { type: 'lowpass', f: 170 + 90 * Math.random(), q: 1.4 }); }, 380); }
  if (kind === 'clock') { let k = 0; timer = setInterval(() => S[k++ % 2 ? 'tock' : 'tick'](o, ctx.currentTime + .01), 1000); }
  if (kind === 'machine') { bed('lowpass', 150, .7, .35, .5); let k = 0; timer = setInterval(() => { (k++ % 2 ? S.tock : S.ratchet)(o, ctx.currentTime + .01); }, 500); }
  if (kind === 'water') { bed('lowpass', 700, .5, .16, .21); bed('bandpass', 1900, 1, .03, .33); }
  if (kind === 'drip') timer = setInterval(() => { if (Math.random() < .35) { const t = ctx.currentTime, f = 700 + Math.random() * 900; tone(o, f, t, .22, .07, { to: f * 1.9 }); } }, 900);
  if (kind === 'birds') { bed('bandpass', 4300, 6, .012, .4); bed('lowpass', 500, .4, .03, .09); timer = setInterval(() => { if (Math.random() > .16) return; const t = ctx.currentTime + .02, f = 1500 + Math.random() * 2200, n = 2 + Math.floor(Math.random() * 4), up = Math.random() < .5 ? 1.35 : .75; for (let i = 0; i < n; i++) tone(o, f * (1 + .06 * i), t + i * .13, .06, .08, { to: f * up }); }, 420); }
  if (kind === 'hum') { hum(55, .14); hum(110.4, .06); hum(165.8, .025, 'triangle'); bed('lowpass', 240, .5, .10); }
  if (kind === 'magic') { hum(220, .015); hum(330.6, .012); hum(441, .010); bed('bandpass', 5200, 4, .010, .2); }
  o.gain.setTargetAtTime(vol * volumes.sfx, ctx.currentTime, .6);
  return { set: v => o.gain.setTargetAtTime(v * volumes.sfx, ctx.currentTime, .4), stop() { clearInterval(timer); o.gain.setTargetAtTime(0, ctx.currentTime, .2); setTimeout(() => { nodes.forEach(n => { try { n.stop(); } catch { /* already stopped */ } }); o.disconnect(); }, 900); } };
}
/** Sparse generative score. A theme gives a scale and a tempo. */
let score;
export function music(theme) {
  clearInterval(score); if (!theme || !ctx) return; let i = 0; const { scale, root = 57, beat = 1.5, voice = 'celesta' } = theme;
  const pad = () => { const t = ctx.currentTime; const r = root - 12 + scale[[0, 3, 4, 2][Math.floor(i / 8) % 4] % scale.length]; [0, 7, 12].forEach((k, j) => { const os = ctx.createOscillator(), g = ctx.createGain(), f = ctx.createBiquadFilter(); os.type = 'triangle'; os.frequency.value = NOTE(r + k) * (1 + j * .0015); f.type = 'lowpass'; f.frequency.value = 520; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.035, t + 3.5); g.gain.linearRampToValueAtTime(0, t + beat * 8 + 1.5); os.connect(f).connect(g).connect(musicGain); os.start(t); os.stop(t + beat * 8 + 2); }); };
  const step = () => { if (ctx.state !== 'running') return; duck(!!talking); if (i % 8 === 0) pad(); if (Math.random() < .48) { const n = root + 12 + scale[Math.floor(Math.random() * scale.length)] + (Math.random() < .25 ? 12 : 0); const t = ctx.currentTime + Math.random() * .04; tone(musicGain, NOTE(n), t, .055, voice === 'celesta' ? 2.2 : 1.4); tone(musicGain, NOTE(n) * (voice === 'sitar' ? 2.01 : 4), t, voice === 'sitar' ? .03 : .012, .6, { type: voice === 'sitar' ? 'sawtooth' : 'sine' }); } i++; };
  step(); score = setInterval(step, beat * 1000);
}
const cache = new Map(); let talking, turn = 0;
/** The music steps back while somebody's talking. */
const duck = on => musicGain.gain.setTargetAtTime(volumes.music * (on ? .38 : 1), ctx.currentTime, on ? .12 : .5);
export function hush() { turn++; const k = talking; talking = null; if (!k) return; try { const t = ctx.currentTime; k.g.gain.setValueAtTime(k.g.gain.value, t); k.g.gain.linearRampToValueAtTime(0, t + .05); k.s.stop(t + .06); } catch { /* finished */ } duck(false); }
/** The guide talks. Mostly it's just there, plain and clear, with enough coming from where they're sitting that you know where to look. It never goes through the effects or the squashing that the other sounds get: that made it swell and dip with every tick of a clock. */
export async function say(url, at, done) {
  hush(); if (!ctx) { return done?.(); } const mine = turn;
  try {
    if (!cache.has(url)) cache.set(url, fetch(url).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(b => ctx.decodeAudioData(b)));
    const buf = await cache.get(url); if (mine !== turn) return; const s = ctx.createBufferSource(), g = ctx.createGain(), p = ctx.createPanner(), dry = ctx.createGain(), side = ctx.createGain(); s.buffer = buf; p.panningModel = 'equalpower'; p.refDistance = 3; p.rolloffFactor = .3; const v = at.getWorldPosition(new THREE.Vector3()); p.positionX.value = v.x; p.positionY.value = v.y; p.positionZ.value = v.z; dry.gain.value = .62; side.gain.value = .42; s.connect(g); g.connect(dry).connect(voiceGain); g.connect(p).connect(side).connect(voiceGain);
    voiceGain.gain.value = volumes.voice; const k = talking = { s, g }; s.onended = () => { if (talking === k) { talking = null; duck(false); } done?.(); }; duck(true); s.start(); return buf.duration;
  } catch { cache.delete(url); done?.(); }
}
