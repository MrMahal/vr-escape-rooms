import * as THREE from 'three';
import { shared } from '../../core/materials.js';
export { V, E, placer, list } from '../temple/kit.js';
/** Something simmering: slow swirls and bubbles that swell and pop. */
export function simmer(color, glow = .5) {
  return new THREE.ShaderMaterial({ uniforms: { time: shared.time, c: { value: new THREE.Color(color) }, g: { value: glow } }, vertexShader: 'varying vec2 q; void main(){ q = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }',
    fragmentShader: `uniform float time, g; uniform vec3 c; varying vec2 q; float h( vec2 p ){ p = fract( p * vec2( 123.34, 345.45 ) ); p += dot( p, p + 34.3 ); return fract( p.x * p.y ); } float v( vec2 p ){ vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3.0 - 2.0 * f ); return mix( mix( h( i ), h( i + vec2( 1, 0 ) ), f.x ), mix( h( i + vec2( 0, 1 ) ), h( i + vec2( 1, 1 ) ), f.x ), f.y ); }
      void main(){ float r = length( q ), a = atan( q.y, q.x ) + 1.6 * ( 1.0 - r ) + time * 0.12; vec2 p = r * vec2( cos( a ), sin( a ) ); float n = v( p * 3.0 + time * 0.10 ) * 0.6 + v( p * 7.0 - time * 0.16 ) * 0.4; float b = 0.0; for ( int i = 0; i < 7; i++ ) { float k = float( i ), t = time * ( 0.35 + 0.06 * k ) + k * 1.7, s = fract( t ); vec2 o = ( vec2( h( vec2( k, floor( t ) ) ), h( vec2( floor( t ), k + 3.0 ) ) ) * 2.0 - 1.0 ) * 0.62; float R = 0.05 + 0.10 * s, d = length( q - o ); b += ( smoothstep( R, R * 0.86, d ) * ( 0.25 + 0.75 * smoothstep( R * 0.55, R, d ) ) ) * ( 1.0 - smoothstep( 0.86, 1.0, s ) ); }
        vec3 col = c * ( 0.28 + g * n * 1.35 ) + c * b * 0.55 + vec3( 1.0 ) * pow( n, 6.0 ) * 0.5; col *= mix( 1.0, 0.45, smoothstep( 0.82, 1.0, r ) ); gl_FragColor = vec4( col, 1.0 );
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
}
const L2 = (g, P, close) => { g.beginPath(); P.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); if (close) g.closePath(); };
/** Six signs of magic, drawn in a 100 x 100 box. */
export const SIGNS = {
  sun: g => { g.beginPath(); g.arc(50, 50, 18, 0, 7); g.fill(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; L2(g, [[50 + 27 * Math.cos(a), 50 + 27 * Math.sin(a)], [50 + 42 * Math.cos(a), 50 + 42 * Math.sin(a)]]); g.stroke(); } },
  moon: g => { g.beginPath(); g.arc(46, 50, 36, .75, 5.53); g.arc(62, 50, 27, 5.2, 1.08, true); g.closePath(); g.fill(); },
  star: g => { const P = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 17 : 42; P.push([50 + r * Math.cos(a), 52 + r * Math.sin(a)]); } L2(g, P, 1); g.fill(); },
  flame: g => { g.beginPath(); g.moveTo(50, 8); g.bezierCurveTo(56, 30, 80, 42, 78, 66); g.bezierCurveTo(76, 86, 60, 93, 50, 93); g.bezierCurveTo(38, 93, 22, 84, 22, 64); g.bezierCurveTo(22, 48, 34, 44, 36, 28); g.bezierCurveTo(46, 34, 50, 22, 50, 8); g.fill(); g.globalCompositeOperation = 'destination-out'; g.beginPath(); g.ellipse(50, 74, 10, 15, 0, 0, 7); g.fill(); g.globalCompositeOperation = 'source-over'; },
  leaf: g => { g.beginPath(); g.moveTo(16, 84); g.bezierCurveTo(8, 34, 44, 12, 88, 12); g.bezierCurveTo(88, 56, 66, 90, 16, 84); g.fill(); g.globalCompositeOperation = 'destination-out'; L2(g, [[16, 84], [72, 28]]); g.lineWidth = 5; g.stroke(); g.globalCompositeOperation = 'source-over'; },
  drop: g => { g.beginPath(); g.moveTo(50, 8); g.bezierCurveTo(60, 34, 80, 46, 80, 66); g.arc(50, 66, 30, 0, Math.PI); g.bezierCurveTo(20, 46, 40, 34, 50, 8); g.fill(); },
};
export const sign = (g, n, x, y, s, col = '#2a1608') => { const c = document.createElement('canvas'), k = Math.max(16, Math.ceil(s)); c.width = c.height = k; const q = c.getContext('2d'); q.scale(k / 100, k / 100); q.fillStyle = q.strokeStyle = col; q.lineWidth = 7; q.lineCap = q.lineJoin = 'round'; SIGNS[n](q); g.drawImage(c, x, y, s, s); };
/** A soft round glow that always faces you. */
const dot = () => { const c = document.createElement('canvas'); c.width = c.height = 128; const q = c.getContext('2d'), r = q.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.18, 'rgba(255,255,255,.55)'); r.addColorStop(.5, 'rgba(255,255,255,.12)'); r.addColorStop(1, 'rgba(255,255,255,0)'); q.fillStyle = r; q.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); }; let dt;
export const glowSprite = (color, size, op = .8) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dt ??= dot(), color, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(size); s.renderOrder = 5; return s; };
/** A puff of sparks, once. */
export function sparks(T, view, at, color = 0xffd27a, n = 36, spread = .5) { const P = new Float32Array(n * 3), D = []; for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, e = Math.random() * 1.4 - .3, r = spread * (.4 + Math.random() * .6); D.push([Math.cos(a) * Math.cos(e) * r, Math.sin(e) * r + .1, Math.sin(a) * Math.cos(e) * r]); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); const m = new THREE.PointsMaterial({ color, map: glowSprite(color, .1).material.map, size: .045, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }); const o = new THREE.Points(g, m); o.position.copy(at); o.frustumCulled = false; view.add(o); T.anim(1.3, k => { const e = 1 - (1 - k) ** 3; D.forEach((d, i) => { P[i * 3] = d[0] * e; P[i * 3 + 1] = d[1] * e - .25 * k * k; P[i * 3 + 2] = d[2] * e; }); g.attributes.position.needsUpdate = true; m.opacity = 1 - k; }, () => { view.remove(o); g.dispose(); m.dispose(); }); }
