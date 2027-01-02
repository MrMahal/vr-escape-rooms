import * as THREE from 'three';
/** Everything written in the game is semi-bold or heavier: thin strokes shimmer and vanish in a headset. Asking for a lighter weight gives the lightest one named here. */
export const FONTS = [['Cinzel', 'Cinzel.ttf', '600 900'], ['Fell', 'Lora.woff2', '600 700'], ['FellItalic', 'Lora-Italic.woff2', '600 700'], ['Script', 'PinyonScript-Regular.ttf'], ['Chakra', 'ChakraPetch-Bold.woff2'], ['Rye', 'Rye.woff2'], ['Norse', 'Norse.woff2']];
export const loadFonts = () => Promise.all(FONTS.map(([n, f, weight = 'normal']) => new FontFace(n, `url(fonts/${f})`, { weight }).load().then(x => document.fonts.add(x)).catch(() => {})));

/** Canvas texture helper: draw(ctx, w, h). Call .redraw() after state changes. `k` makes it that many times finer without changing what draw() sees. */
/** The reading font is a fine old book face. A hair more ink keeps it dark from across a room. */
const pale = f => { if (typeof f !== 'string') return false; const v = f[0] === '#' ? [1, 3, 5].map(i => parseInt(f.slice(i, i + 2), 16)) : f.match(/[\d.]+/g).slice(0, 3).map(Number); return v[0] * .3 + v[1] * .59 + v[2] * .11 > 140; }; // light letters on a dark sign already look fat enough
function inkier(g) { const f = g.fillText; g.fillText = function (t, x, y, ...m) { const s = /(\d+(?:\.\d+)?)px "?Fell/.exec(this.font); if (s) { const [a, b, j] = [this.strokeStyle, this.lineWidth, this.lineJoin]; this.strokeStyle = this.fillStyle; this.lineWidth = +s[1] * (pale(this.fillStyle) ? .010 : .030); this.lineJoin = 'round'; this.strokeText(t, x, y, ...m); this.strokeStyle = a; this.lineWidth = b; this.lineJoin = j; } f.call(this, t, x, y, ...m); }; }
export function canvasTex(w, h, draw, { mip = true, k = 1 } = {}) {
  const c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k); const g = c.getContext('2d'); inkier(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = mip; if (!mip) t.minFilter = THREE.LinearFilter;
  t.redraw = () => { g.save(); g.scale(c.width / w, c.height / h); g.clearRect(0, 0, w, h); draw(g, w, h); g.restore(); t.needsUpdate = true; }; t.redraw(); return t;
}
export function wrap(g, text, x, y, max, lh) { let n = 0; for (const para of String(text).split('\n')) { let line = ''; for (const w of para.split(' ')) { const t = line ? line + ' ' + w : w; if (g.measureText(t).width > max && line) { g.fillText(line, x, y + n++ * lh); line = w; } else line = t; } g.fillText(line, x, y + n++ * lh); } return n; }
/** The biggest writing, up to `size`, that fits the space. `f` is the font with {} for the size. Returns how many lines it took. */
export function wrapFit(g, text, x, y, max, tall, size, f = '{}px Fell', lh = 1.24) {
  const lines = s => { g.font = f.replace('{}', s); let n = 0; for (const p of String(text).split('\n')) { let l = ''; n++; for (const w of p.split(' ')) { const t = l ? l + ' ' + w : w; if (g.measureText(w).width > max) return 99; if (g.measureText(t).width > max && l) { n++; l = w; } else l = t; } } return n; }; let s = size; while (s > 12 && lines(s) * s * lh > tall) s--; lines(s); return wrap(g, text, x, y + s * .8, max, s * lh);
}
/** One line, made smaller only if it has to be. */
export function line(g, text, x, y, size, max, f = '700 {}px Cinzel') { let s = size; do g.font = f.replace('{}', s--); while (g.measureText(text).width > max && s > 12); g.fillText(text, x, y); }
export function paper(g, w, h, tone = [232, 216, 180]) {
  g.fillStyle = `rgb(${tone})`; g.fillRect(0, 0, w, h); const r = Math.max(w, h);
  for (let i = 0; i < 60; i++) { const x = Math.random() * w, y = Math.random() * h, q = r * (.03 + Math.random() * .16); const gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, `rgba(${Math.random() < .5 ? '255,244,214' : '150,112,62'},.07)`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }
  const e = g.createRadialGradient(w / 2, h / 2, r * .28, w / 2, h / 2, r * .78); e.addColorStop(0, 'rgba(120,78,30,0)'); e.addColorStop(1, 'rgba(92,54,18,.5)'); g.fillStyle = e; g.fillRect(0, 0, w, h);
}
/** Size of the reading text on panels, and the space between its lines. */
const TXT = '40px Fell', LH = 52;
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.roundRect(x, y, w, h, r); };

/** A row of buttons: plain, with a second line under each name, or with a third as well. */
const tallness = r => !r.tall ? 80 : r.buttons.some(b => b.mark) ? 154 : 114;
/** How many lines a sentence takes. */
const lines = (g, s, max) => { let l = '', n = 1; for (const w of s.split(' ')) { const t = l ? l + ' ' + w : w; if (l && g.measureText(t).width > max) { n++; l = w; } else l = t; } return n; };
/** Flat floating panel with buttons. rows: strings, {title}, {buttons:[{label,on,act}]} */
export class Panel extends THREE.Group {
  constructor(width = 1.0, px = 1024) { super(); this.w = width; this.px = px; this.rects = []; this.hot = -1; this.mesh = null; this.visible = false; this.rows = []; this.renderOrder = 50; }
  set(rows, { accent = '#e8c478' } = {}) {
    this.rows = rows; this.accent = accent; const m = document.createElement('canvas').getContext('2d'); let h = 40;
    for (const r of rows) { if (typeof r === 'string') { m.font = TXT; let n = 0; for (const p of r.split('\n')) { let line = ''; n++; for (const w of p.split(' ')) { const t = line ? line + ' ' + w : w; if (m.measureText(t).width > this.px - 110 && line) { n++; line = w; } else line = t; } } h += n * LH + 20; } else if (r.title) h += 84; else if (r.big) h += 120; else if (r.label !== undefined) h += 48; else if (r.table) h += r.table.length * 62 + (r.head ? 50 : 0) + 14; else if (r.pairs) { m.font = TXT; h += 12; for (const [, s] of r.pairs) h += Math.max(1, lines(m, s, this.px - 390)) * LH + 16; } else if (r.buttons) h += tallness(r) + 16; }
    h += 24; const H = Math.ceil(h / 4) * 4; if (this.mesh) { this.remove(this.mesh); this.mesh.material.map.dispose(); this.mesh.geometry.dispose(); this.mesh.material.dispose(); }
    this.H = H; this.ph = this.w * H / this.px; this.tex = canvasTex(this.px, H, g => this.draw(g), { k: Math.min(1.5, 2048 / H) });
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(this.w, this.ph), new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, toneMapped: false, depthTest: false, depthWrite: false, fog: false })); this.mesh.renderOrder = 60; this.add(this.mesh); return this;
  }
  draw(g) {
    const W = this.px, H = this.H; g.fillStyle = 'rgba(15,10,7,.97)'; rr(g, 4, 4, W - 8, H - 8, 34); g.fill(); g.lineWidth = 3; g.strokeStyle = this.accent; rr(g, 14, 14, W - 28, H - 28, 26); g.stroke(); g.globalAlpha = .4; g.lineWidth = 1.5; rr(g, 23, 23, W - 46, H - 46, 20); g.stroke(); g.globalAlpha = 1;
    let y = 40; const old = this.hot; this.rects = []; g.textBaseline = 'alphabetic';
    for (const r of this.rows) {
      if (typeof r === 'string') { g.font = TXT; g.fillStyle = '#fff6e2'; g.textAlign = 'center'; const n = wrap(g, r, W / 2, y + 42, W - 110, LH); y += n * LH + 20; }
      else if (r.title) { g.font = '700 50px Cinzel'; g.fillStyle = this.accent; g.textAlign = 'center'; { let fs = 50; while (g.measureText(r.title).width > W - 90 && fs > 24) g.font = `700 ${--fs}px Cinzel`; } g.fillText(r.title, W / 2, y + 54); y += 84; }
      else if (r.big) { g.font = '600 88px Cinzel'; g.fillStyle = '#fff1cf'; g.textAlign = 'center'; g.fillText(r.big, W / 2, y + 88); y += 120; }
      else if (r.label !== undefined) { g.font = '600 32px Cinzel'; g.fillStyle = '#ecd098'; g.textAlign = 'left'; g.fillText(r.label, 54, y + 34); y += 48; }
      else if (r.table) { // columns start at the places given in `at`; a row can be picked out with `on`
        const X = i => r.at[i], wide = i => (X(i + 1) ?? W - 44) - X(i) - 18; g.textAlign = 'left'; y += 6; if (r.head) { g.fillStyle = this.accent; r.head.forEach((t, i) => line(g, t, X(i), y + 32, 28, wide(i), '700 {}px Cinzel')); y += 50; }
        r.table.forEach((c, k) => { if (k === r.on) { g.fillStyle = 'rgba(232,196,120,.22)'; rr(g, 40, y + 1, W - 80, 58, 12); g.fill(); } g.fillStyle = k === r.on ? '#fff' : '#fff6e2'; c.forEach((t, i) => line(g, String(t), X(i), y + 42, 36, wide(i), '600 {}px Fell')); y += 62; }); y += 8; }
      else if (r.pairs) { y += 6; for (const [k, s] of r.pairs) { g.textAlign = 'left'; g.fillStyle = this.accent; g.font = '700 34px Cinzel'; g.fillText(k, 54, y + 40); g.fillStyle = '#fff6e2'; g.font = TXT; const n = wrap(g, s, 330, y + 42, this.px - 390, LH); y += n * LH + 16; } y += 6; }
      else if (r.buttons) { const bh = tallness(r); const n = r.buttons.length, gap = 14, bw = (W - 100 - gap * (n - 1)) / n; r.buttons.forEach((b, i) => { const x = 50 + i * (bw + gap), k = this.rects.length; this.rects.push([x, y + 4, bw, bh, b]); const hot = old === k; g.fillStyle = b.on ? this.accent : hot ? 'rgba(232,196,120,.34)' : 'rgba(232,196,120,.12)'; rr(g, x, y + 4, bw, bh, 16); g.fill(); g.lineWidth = hot ? 4 : 2; g.strokeStyle = this.accent; rr(g, x, y + 4, bw, bh, 16); g.stroke(); let fs = 36; g.font = `600 ${fs}px Cinzel`; while (g.measureText(b.label).width > bw - 20 && fs > 16) g.font = `600 ${--fs}px Cinzel`; g.fillStyle = b.on ? '#1a100a' : '#fff0cf'; g.textAlign = 'center'; g.fillText(b.label, x + bw / 2, y + 4 + (b.sub ? 40 : bh / 2) + fs * .34); if (b.sub) { let q = 32; g.font = `${q}px Fell`; while (g.measureText(b.sub).width > bw - 24 && q > 16) g.font = `${--q}px Fell`; g.fillStyle = b.on ? '#3a2412' : '#e2cfa4'; g.fillText(b.sub, x + bw / 2, y + 4 + 90); } if (b.mark) { g.fillStyle = b.on ? '#5a2f06' : '#f3c96b'; line(g, b.mark, x + bw / 2, y + 4 + 131, 32, bw - 24, '700 {}px Fell'); } }); y += bh + 16; }
    }
  }
  /** ray in world space -> { dist, index }. A panel marked `thru` is only something to read: you point and press straight through it. */
  hit(ray, any) {
    if (!this.visible || !this.mesh || (this.thru && !any)) return null; this.updateWorldMatrix(true, true); const inv = this.matrixWorld.clone().invert(); const o = ray.origin.clone().applyMatrix4(inv), d = ray.direction.clone().transformDirection(inv); if (Math.abs(d.z) < 1e-4) return null; const t = -o.z / d.z; if (t < 0) return null; const x = o.x + d.x * t, y = o.y + d.y * t; if (Math.abs(x) > this.w / 2 || Math.abs(y) > this.ph / 2) return null;
    const px = (x / this.w + .5) * this.px, py = (.5 - y / this.ph) * this.H; const i = this.rects.findIndex(r => px > r[0] && px < r[0] + r[2] && py > r[1] && py < r[1] + r[3]); return { dist: t * this.matrixWorld.getMaxScaleOnAxis(), index: i };
  }
  hover(i) { if (i !== this.hot) { this.hot = i; this.tex?.redraw(); } }
  press(i) { this.rects[i]?.[4].act?.(); }
}
