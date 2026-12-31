import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { canvasTex } from '../../core/ui.js';
import { mat, hoverable, fuse, cyl, box } from '../../core/props.js';
import { enamel as deco, NUM, ORD, lit, cin, fell } from '../train/kit.js';
export { V, E, placer, list, force, glowSprite, sparks, tap, lit, cin, fell, seg, canvasTex, line, wrap, wrapFit, NUM, ORD, drum } from '../train/kit.js'; export { mat, hoverable, fuse, cyl, box, mergeGeometries };
export const GOLD = '#ecc878', NAVY = '#101a34', CREAM = '#f7f0df', INK = '#1a1a26', RED = '#b3283c', TEAL = '#1f6f74', GREEN = '#7fe0a0';
export const range = n => [...Array(n).keys()], big = s => s[0].toUpperCase() + s.slice(1), and = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a.at(-1);
/** Midnight blue with a gold line, for everything Coco has printed. */
export const navy = (g, w, h, tone = NAVY) => deco(g, w, h, tone, GOLD);
/** One of Coco's cream cards. */
export function creamy(g, w, h) { g.fillStyle = CREAM; g.fillRect(0, 0, w, h); const k = Math.min(w, h); g.strokeStyle = '#b98a3a'; g.lineWidth = Math.max(4, k * .016); g.strokeRect(k * .03, k * .03, w - k * .06, h - k * .06); g.lineWidth = Math.max(2, k * .005); g.strokeRect(k * .055, k * .055, w - k * .11, h - k * .11); }
/** A sign in a thin gold frame, w by h metres, drawn at `px` dots across. */
export function sign(w, h, px, draw, k = .95) { const t = canvasTex(px, Math.round(px * h / w), draw), m = lit(w, h, t, k), b = box(w + .014, h + .014, .010, mat(0xc9973f, .3, 1)); b.position.z = -.0062; m.add(b); m.tex = t; return m; }
/** The steps still to do in a room, each ticked off as it's done. */
export function steps(T, w, h, px, title, L) { const m = sign(w, h, px, (c, a, b) => { navy(c, a, b); cin(c, title, a / 2, b * .20, b * .115, GOLD, a * .84); L.forEach(([id, s], i) => { const y = b * (.40 + i * .195), done = T.solved.has(id), k = b * .105; c.strokeStyle = GOLD; c.lineWidth = k * .10; c.strokeRect(a * .10, y - k * .80, k, k); if (done) { c.strokeStyle = GREEN; c.lineWidth = k * .20; c.beginPath(); c.moveTo(a * .10 + k * .18, y - k * .34); c.lineTo(a * .10 + k * .42, y - k * .02); c.lineTo(a * .10 + k * 1.05, y - k * .92); c.stroke(); } c.fillStyle = done ? GREEN : CREAM; c.textAlign = 'left'; let q = b * .115; do c.font = `${q--}px Fell`; while (c.measureText(s).width > a * .83 - k * 1.5); c.fillText(s, a * .10 + k * 1.5, y); }); }); T.texts.push(m.tex); return m; }
