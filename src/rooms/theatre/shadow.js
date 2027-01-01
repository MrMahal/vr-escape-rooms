import * as THREE from 'three';
// The paper screen. Four shadows are kept as "how far inside am I" pictures, so one can melt into the next: a rabbit, a man in a hat, the same man with his arms up, and a pair of ears.
const N = 256;
/** How far each dot is from the edge of the shape, more than .5 inside. */
function inside(draw) {
  const c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d', { willReadFrequently: true }); g.scale(N / 200, N / 200); g.fillStyle = g.strokeStyle = '#fff'; g.lineCap = g.lineJoin = 'round'; draw(g); const a = g.getImageData(0, 0, N, N).data, far = 1e9;
  const edt = on => { const d = new Float64Array(N * N), v = new Int32Array(N), z = new Float64Array(N + 1), f = new Float64Array(N); for (let i = 0; i < N * N; i++) d[i] = (a[i * 4 + 3] > 127) === on ? far : 0; const run = (at, step) => { for (let q = 0; q < N; q++) f[q] = d[at + q * step]; let k = 0; v[0] = 0; z[0] = -far; z[1] = far; for (let q = 1; q < N; q++) { let s; do { const p = v[k]; s = (f[q] + q * q - f[p] - p * p) / (2 * q - 2 * p); } while (s <= z[k] && --k > -1); k++; v[k] = q; z[k] = s; z[k + 1] = far; } k = 0; for (let q = 0; q < N; q++) { while (z[k + 1] < q) k++; d[at + q * step] = (q - v[k]) ** 2 + f[v[k]]; } }; for (let x = 0; x < N; x++) run(x, N); for (let y = 0; y < N; y++) run(y * N, 1); return d; };
  const I = edt(true), O = edt(false), out = new Uint8Array(N * N); for (let i = 0; i < N * N; i++) out[i] = Math.max(0, Math.min(255, 128 + (Math.sqrt(I[i]) - Math.sqrt(O[i])) * 2.6)); return out;
}
// a box 200 by 200, feet on the line at 196
const O = (g, x, y, a, b, r = 0) => { g.beginPath(); g.ellipse(x, y, a, b, r, 0, 7); g.fill(); };
const rabbit = g => { O(g, 100, 150, 40, 46); O(g, 100, 98, 27, 25); O(g, 84, 52, 9.5, 35, -.16); O(g, 117, 54, 9.5, 34, .22); O(g, 76, 190, 22, 8); O(g, 124, 190, 22, 8); O(g, 139, 166, 12, 12); O(g, 82, 128, 9, 15, .3); O(g, 118, 128, 9, 15, -.3); };
const head = g => { O(g, 100, 62, 12.5, 15.5); g.fillRect(76, 44.5, 48, 5.5); g.beginPath(); g.moveTo(84, 46); g.lineTo(82, 15); g.quadraticCurveTo(100, 11, 118, 15); g.lineTo(116, 46); g.fill(); g.fillRect(94, 72, 12, 12); O(g, 88, 69, 7, 2.2, -.35); O(g, 112, 69, 7, 2.2, .35); };
const legs = g => { g.beginPath(); g.moveTo(84, 120); g.lineTo(116, 120); g.lineTo(119, 192); g.lineTo(104, 192); g.lineTo(100, 140); g.lineTo(96, 192); g.lineTo(81, 192); g.fill(); O(g, 86, 193, 11, 4); O(g, 114, 193, 11, 4); g.beginPath(); g.moveTo(78, 86); g.quadraticCurveTo(100, 76, 122, 86); g.lineTo(117, 126); g.lineTo(83, 126); g.fill(); };
const man = g => { head(g); legs(g); g.beginPath(); g.moveTo(78, 84); g.quadraticCurveTo(62, 120, 56, 176); g.quadraticCurveTo(70, 168, 82, 174); g.lineTo(88, 92); g.fill(); g.beginPath(); g.moveTo(122, 84); g.quadraticCurveTo(138, 120, 144, 176); g.quadraticCurveTo(130, 168, 118, 174); g.lineTo(112, 92); g.fill(); };
const tada = g => { head(g); legs(g); g.lineWidth = 11; g.beginPath(); g.moveTo(82, 92); g.lineTo(56, 74); g.lineTo(36, 40); g.moveTo(118, 92); g.lineTo(144, 74); g.lineTo(164, 40); g.stroke(); O(g, 33, 34, 7.5, 8.5); O(g, 167, 34, 7.5, 8.5); g.lineWidth = 3.6; for (const s of [-1, 1]) for (const d of [-.5, 0, .5]) { g.beginPath(); g.moveTo(100 + s * 67, 32); g.lineTo(100 + s * (68 + 13 * Math.sin(d + .4)), 32 - 14 * Math.cos(d + .4)); g.stroke(); } g.beginPath(); g.moveTo(84, 86); g.lineTo(46, 62); g.quadraticCurveTo(44, 120, 52, 168); g.quadraticCurveTo(68, 158, 84, 166); g.fill(); g.beginPath(); g.moveTo(116, 86); g.lineTo(154, 62); g.quadraticCurveTo(156, 120, 148, 168); g.quadraticCurveTo(132, 158, 116, 166); g.fill(); };
const ears = g => { O(g, 72, 26, 7.5, 27, -.34); O(g, 128, 26, 7.5, 27, .34); };
/** Shadows on paper, w by h metres. `u` holds everything that can be changed. */
export function paperScreen(w, h) {
  const L = [rabbit, man, tada, ears].map(inside), D = new Uint8Array(N * N * 4); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = (N - 1 - y) * N + x, j = y * N + x; L.forEach((q, k) => { D[j * 4 + k] = q[i]; }); } const t = new THREE.DataTexture(D, N, N, THREE.RGBAFormat); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true;
  const V = v => ({ value: v }), u = { map: V(t), lit: V(.42), show: V(0), size: V(.3), morph: V(0), arms: V(0), ears: V(0), bow: V(0), sway: V(0), asp: V(w / h) };
  const m = new THREE.ShaderMaterial({ uniforms: u, side: THREE.DoubleSide, vertexShader: 'varying vec2 q; void main() { q = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }', fragmentShader: `uniform sampler2D map; uniform float lit, show, size, morph, arms, ears, bow, sway, asp; varying vec2 q;
    void main() {
      vec2 p = vec2( ( q.x - .5 ) * asp, q.y - .035 ) / max( size, .05 ); p.x += sway * p.y; float hip = .40; if ( p.y > hip ) p.y = hip + ( p.y - hip ) / ( 1.0 - .46 * bow ); p.x += .02 * bow * ( p.y - hip );
      vec2 k = vec2( p.x + .5, p.y + .02 ); vec4 a = texture2D( map, clamp( k, 0.0, 1.0 ) ); float out_ = step( 0.0, k.x ) * step( k.x, 1.0 ) * step( k.y, 1.0 ); float d = mix( a.r, mix( a.g, a.b, arms ), morph ); float mid = sin( morph * 3.14159 ); d += .045 * mid;
      vec2 e = vec2( k.x, .76 + ( k.y - .76 ) / max( ears, .02 ) ); float er = texture2D( map, clamp( e, 0.0, 1.0 ) ).a; if ( k.y > .76 && ears > .03 && e.y < 1.0 ) d = max( d, er );
      float soft = mix( .040, .026, size ) + .085 * mid, s = smoothstep( .5 - soft, .5 + soft, d ) * show * out_ * step( -.02, p.y );
      float r = length( ( q - vec2( .5, .52 ) ) * vec2( asp, 1.0 ) ), g = exp( -r * r * 2.6 ), f = .96 + .04 * sin( q.y * 260.0 ) * sin( q.x * 190.0 ); vec3 c = mix( vec3( .62, .50, .34 ), vec3( 1.0, .80, .48 ) * ( .55 + .62 * g ), clamp( lit, 0.0, 1.0 ) ) * f * ( .45 + .55 * lit ); gl_FragColor = vec4( mix( c, c * vec3( .075, .045, .045 ), s ), 1.0 );
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` });
  const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); o.u = u; return o;
}
