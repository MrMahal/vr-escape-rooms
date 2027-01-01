import * as THREE from 'three';

/** Pick a slightly finer copy of every picture than the graphics chip would choose by itself. A headset draws more dots than it shows, so this sharpens writing and stone without making them shimmer. */
THREE.ShaderChunk.map_fragment = THREE.ShaderChunk.map_fragment.replace('texture2D( map, vMapUv )', 'texture2D( map, vMapUv, - 0.5 )');

export const LM_MAX = 6.0;
export const shared = {
  time: { value: 0 },
  lensPos: { value: new THREE.Vector3(0, -99, 0) },
  lensDir: { value: new THREE.Vector3(0, 0, 1) },
  lensR: { value: 0 },
  reveal: { value: 0 },
};

/** Baked surfaces: light comes from the lightmap, sparkle from the reflection probe. Costs no real lights. */
export function baked(src, lightMap, room, floor = 0) {
  const m = src.clone();
  m.lightMap = lightMap; lightMap.channel = 1;
  m.lightMapIntensity = 1; m.envMapIntensity = 1;
  const own = { uHover: { value: 0 } };
  m.userData.hover = own.uHover;
  m.onBeforeCompile = s => {
    s.uniforms.uGlow = room.glow; s.uniforms.uTint = room.tint; s.uniforms.uHover = own.uHover; s.uniforms.uKey = room.key; s.uniforms.uFloor = { value: floor };
    s.fragmentShader = 'uniform float uGlow; uniform vec3 uTint; uniform float uHover; uniform vec3 uKey; uniform float uFloor;\n' + s.fragmentShader
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
        metalnessFactor *= 0.72;`)
      .replace('#include <lights_fragment_begin>', `
        vec3 geometryPosition = - vViewPosition; vec3 geometryNormal = normal;
        vec3 geometryViewDir = normalize( vViewPosition ); vec3 geometryClearcoatNormal = vec3( 0.0 );
        vec3 iblIrradiance = vec3( 0.0 ); vec3 irradiance = vec3( 0.0 ); vec3 radiance = vec3( 0.0 ); vec3 clearcoatRadiance = vec3( 0.0 );`)
      .replace('#include <lights_fragment_maps>', `
        vec3 lm = texture2D( lightMap, vLightMapUv ).rgb; lm *= lm * ${LM_MAX.toFixed(1)}; lm = max( lm, vec3( 1.0, 0.72, 0.5 ) * uFloor );
        #if defined( USE_NORMALMAP_TANGENTSPACE )
          vec3 kd = normalize( ( viewMatrix * vec4( uKey, 1.0 ) ).xyz + vViewPosition );
          lm *= clamp( 1.0 + 0.85 * ( dot( normal, kd ) - dot( nonPerturbedNormal, kd ) ), 0.35, 1.8 );
        #endif
        lm *= uGlow * uTint;
        irradiance += lm * PI;
        float lmL = dot( lm, vec3( 0.3, 0.6, 0.1 ) );
        #ifdef USE_ENVMAP
          radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness ) * clamp( lmL * 3.5, 0.10, 1.25 );
        #endif`)
      .replace('#include <opaque_fragment>', `outgoingLight += uHover * vec3( 0.32, 0.20, 0.07 ) * ( 0.35 + 0.65 * pow( 1.0 - abs( dot( normal, normalize( vViewPosition ) ) ), 1.5 ) );
        #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'baked';
  return m;
}

/** The same, for several plain colours drawn at once. Each vertex carries its own colour, roughness and metal. */
export function bakedFlat(lightMap, room, floor, side, glowin) {
  const m = baked(new THREE.MeshStandardMaterial({ vertexColors: true, side }), lightMap, room, floor), was = m.onBeforeCompile;
  m.onBeforeCompile = s => { was(s); s.vertexShader = 'attribute vec2 rm; varying vec2 vRM;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vRM = rm;'); s.fragmentShader = 'varying vec2 vRM;\n' + s.fragmentShader.replace('#include <roughnessmap_fragment>', 'float roughnessFactor = vRM.x;').replace('metalnessFactor *= 0.72;', 'metalnessFactor = 0.72 * vRM.y;'); if (glowin) { s.vertexShader = 'attribute vec3 em; varying vec3 vEm;\n' + s.vertexShader.replace('vRM = rm;', 'vRM = rm; vEm = em;'); s.fragmentShader = 'varying vec3 vEm;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance += vEm;'); } };
  m.customProgramCacheKey = () => glowin ? 'bakedflatglow' : 'bakedflat'; return m;
}

/** Held or turning things: lit live by a few cheap lights plus the probe. */
export function dynamic(src) {
  const m = src.clone(); const h = { value: 0 }; m.userData.hover = h;
  m.onBeforeCompile = s => {
    s.uniforms.uHover = h;
    s.fragmentShader = 'uniform float uHover;\n' + s.fragmentShader.replace('#include <opaque_fragment>',
      `outgoingLight += uHover * vec3( 0.34, 0.22, 0.08 ) * ( 0.3 + 0.7 * pow( 1.0 - abs( dot( normal, normalize( vViewPosition ) ) ), 1.5 ) );
       #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'dyn';
  return m;
}

/** Violet ink that only shows where you look through the lens. */
export function ink(map, color = 0xb58cff) {
  return new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    uniforms: { map: { value: map }, color: { value: new THREE.Color(color) }, time: shared.time, lp: shared.lensPos, ld: shared.lensDir, lr: shared.lensR, rv: shared.reveal },
    vertexShader: `varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4( position, 1.0 ); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map; uniform vec3 color, lp, ld; uniform float lr, rv, time; varying vec2 vUv; varying vec3 vW;
      void main(){
        vec3 d = vW - cameraPosition; float dn = dot( d, ld ); float t = dot( lp - cameraPosition, ld ) / ( abs( dn ) < 1e-5 ? 1e-5 : dn );
        float r = length( cameraPosition + d * t - lp );
        float inside = ( t > 0.0 && t < 1.0 ) ? 1.0 - smoothstep( lr * 0.86, lr * 0.98, r ) : 0.0;
        float a = texture2D( map, vUv ).a * max( inside, rv );
        if ( a < 0.01 ) discard;
        gl_FragColor = vec4( color * ( 1.5 + 0.3 * sin( time * 2.3 + vW.y * 9.0 ) ), a );
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  });
}

const fireNoise = `
  float h2( vec2 p ){ p = fract( p * vec2( 123.34, 345.45 ) ); p += dot( p, p + 34.345 ); return fract( p.x * p.y ); }
  float n2( vec2 p ){ vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3.0 - 2.0 * f );
    return mix( mix( h2( i ), h2( i + vec2( 1, 0 ) ), f.x ), mix( h2( i + vec2( 0, 1 ) ), h2( i + vec2( 1, 1 ) ), f.x ), f.y ); }
  float fbm( vec2 p ){ return n2( p ) * 0.55 + n2( p * 2.1 + 7.0 ) * 0.3 + n2( p * 4.3 + 3.0 ) * 0.15; }`;

/** Camera-facing flame, for hearths and torches. */
export function flameMesh(w, h, seed = 0, hue = [1, .42, .09]) {
  const g = new THREE.PlaneGeometry(w, h); g.translate(0, h / 2, 0);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { time: shared.time, seed: { value: seed }, hue: { value: new THREE.Vector3(...hue) } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv; vec3 c = ( modelMatrix * vec4( 0, 0, 0, 1 ) ).xyz; vec3 f = cameraPosition - c; f.y = 0.0; f = normalize( f );
      vec3 r = vec3( f.z, 0, -f.x ); vec2 s = vec2( length( modelMatrix[0].xyz ), length( modelMatrix[1].xyz ) ); vec3 p = c + r * position.x * s.x + vec3( 0, position.y * s.y, 0 ); gl_Position = projectionMatrix * viewMatrix * vec4( p, 1.0 ); }`,
    fragmentShader: `uniform float time, seed; uniform vec3 hue; varying vec2 vUv; ${fireNoise}
      void main(){ vec2 p = vUv; float t = time * 1.15 + seed * 17.0; float n = fbm( vec2( p.x * 4.0 + seed * 9.0, p.y * 3.0 - t * 1.6 ) );
        float x = ( p.x - 0.5 ) * 2.0 + ( n - 0.5 ) * 0.9 * p.y; float body = 1.0 - smoothstep( 0.0, 1.0, abs( x ) / ( 0.92 * pow( 1.0 - p.y, 0.62 ) + 0.001 ) );
        float f = body * smoothstep( 0.0, 0.07, p.y ) * ( 0.45 + n ) * ( 1.0 - p.y * 0.55 ); f = smoothstep( 0.12, 0.95, f );
        vec3 c = hue * f * 2.1 + vec3( 1.0, 0.75, 0.35 ) * pow( f, 3.0 ) * 1.7; gl_FragColor = vec4( c, 1.0 );
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
  });
  const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 5; return o;
}

/** Tiny teardrop candle flame with a soft halo. */
export function candle(size = .05, seed = 0) {
  const g = new THREE.PlaneGeometry(size * 5, size * 5);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { time: shared.time, seed: { value: seed } },
    vertexShader: `varying vec2 vUv; void main(){ vUv = uv * 2.0 - 1.0; vec4 c = viewMatrix * modelMatrix * vec4( 0, 0, 0, 1 ); c.xy += position.xy; gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform float time, seed; varying vec2 vUv; void main(){ vec2 p = vUv * 2.5; float w = 0.06 * sin( time * 3.1 + seed * 40.0 ) + 0.04 * sin( time * 7.3 + seed * 11.0 ); p.x += w * max( 0.0, p.y + 0.3 );
      float y = ( p.y + 0.55 ) / 1.25; float r = 0.30 * sqrt( max( 0.0, y ) ) * ( 1.0 - y ) * 2.2; float c = ( y > 0.0 && y < 1.0 ) ? 1.0 - smoothstep( r * 0.55, r + 0.02, abs( p.x ) ) : 0.0;
      float halo = exp( - dot( vUv, vUv ) * 6.0 ) * ( 0.24 + 0.02 * sin( time * 5.0 + seed * 9.0 ) ); halo *= smoothstep( 1.0, 0.6, length( vUv ) );
      gl_FragColor = vec4( mix( vec3( 1.0, 0.42, 0.10 ), vec3( 1.0, 0.86, 0.55 ), smoothstep( 0.1, 0.5, y ) ) * c * 1.9 + vec3( 1.0, 0.52, 0.18 ) * halo, 1.0 );
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`,
  });
  const o = new THREE.Mesh(g, m); o.renderOrder = 6; return o;
}
/** Many flames that never move, as one draw. */
export function candles(list) {
  const n = list.length, P = new Float32Array(n * 12), C = new Float32Array(n * 12), U = new Float32Array(n * 8), S = new Float32Array(n * 4), I = []; const q = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
  list.forEach(({ at, size, seed }, i) => { q.forEach(([x, y], j) => { const k = i * 4 + j; P.set([x * size * 2.5, y * size * 2.5, 0], k * 3); C.set([at.x, at.y, at.z], k * 3); U.set([(x + 1) / 2, (y + 1) / 2], k * 2); S[k] = seed; }); I.push(i * 4, i * 4 + 1, i * 4 + 2, i * 4, i * 4 + 2, i * 4 + 3); });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('at', new THREE.BufferAttribute(C, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('sd', new THREE.BufferAttribute(S, 1)); g.setIndex(I);
  const m = candle().material; m.vertexShader = 'attribute vec3 at; attribute float sd; varying float seed; varying vec2 vUv; void main(){ seed = sd; vUv = uv * 2.0 - 1.0; vec4 c = viewMatrix * vec4( at, 1.0 ); c.xy += position.xy; gl_Position = projectionMatrix * c; }'; m.fragmentShader = m.fragmentShader.replace('uniform float time, seed;', 'uniform float time; varying float seed;');
  const o = new THREE.Mesh(g, m); o.renderOrder = 6; o.frustumCulled = false; return o;
}

/** Slow drifting dust or snow, drawn as one cheap point cloud. */
export function motes(n, box, { size = 6, color = 0xffd9a0, speed = .05, fall = 0, opacity = .5 } = {}) {
  const g = new THREE.BufferGeometry(); const p = new Float32Array(n * 3), s = new Float32Array(n); const d = box.getSize(new THREE.Vector3());
  for (let i = 0; i < n; i++) { p[i * 3] = box.min.x + Math.random() * d.x; p[i * 3 + 1] = box.min.y + Math.random() * d.y; p[i * 3 + 2] = box.min.z + Math.random() * d.z; s[i] = Math.random(); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('s', new THREE.BufferAttribute(s, 1));
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { time: shared.time, c: { value: new THREE.Color(color) }, lo: { value: box.min }, dm: { value: d }, sz: { value: size }, sp: { value: speed }, fl: { value: fall }, op: { value: opacity } },
    vertexShader: `attribute float s; uniform float time, sz, sp, fl; uniform vec3 lo, dm; varying float a; void main(){ vec3 p = position; p.x += sin( time * sp * 3.0 + s * 40.0 ) * 0.25; p.z += cos( time * sp * 2.3 + s * 70.0 ) * 0.25;
      p.y = lo.y + mod( p.y - lo.y - time * fl * ( 0.6 + s ) + sin( time * sp + s * 20.0 ) * 0.2, dm.y ); vec4 v = modelViewMatrix * vec4( p, 1.0 ); gl_Position = projectionMatrix * v; gl_PointSize = sz * ( 0.5 + s ) / max( 0.4, -v.z ); a = ( 0.4 + 0.6 * sin( time * 0.7 + s * 50.0 ) ) * smoothstep( 0.25, 0.8, -v.z ); }`,
    fragmentShader: `uniform vec3 c; uniform float op; varying float a; void main(){ float r = length( gl_PointCoord - 0.5 ); gl_FragColor = vec4( c * smoothstep( 0.5, 0.0, r ) * a * op, 1.0 ); }`,
  });
  const o = new THREE.Points(g, m); o.frustumCulled = false; o.renderOrder = 7; return o;
}

/** Soft slab of light, for moonbeams through windows. */
export function shaft(w, h, len, color = 0x8fb0ff, opacity = .10) {
  const g = new THREE.BoxGeometry(w, h, len, 1, 1, 1); g.translate(0, 0, len / 2);
  const m = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.BackSide,
    uniforms: { c: { value: new THREE.Color(color) }, o: { value: opacity }, L: { value: len }, half_: { value: new THREE.Vector2(w / 2, h / 2) }, inv: { value: new THREE.Matrix4() } },
    vertexShader: `varying vec3 vL; void main(){ vL = position; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }`,
    fragmentShader: `uniform vec3 c; uniform float o, L; uniform vec2 half_; uniform mat4 inv; varying vec3 vL; void main(){ vec3 e = ( inv * vec4( cameraPosition, 1.0 ) ).xyz; vec3 d = vL - e; vec3 lo = vec3( -half_, 0.0 ), hi = vec3( half_, L );
      vec3 t0 = ( lo - e ) / d, t1 = ( hi - e ) / d; vec3 a = min( t0, t1 ), b = max( t0, t1 ); float n = max( max( a.x, a.y ), max( a.z, 0.0 ) ), f = min( min( b.x, b.y ), min( b.z, 1.0 ) );
      float k = 0.0; vec3 st = d * ( f - n ) / 5.0; for( int i = 0; i < 5; i ++ ){ vec3 p = e + d * n + st * ( float( i ) + 0.5 ); vec2 q = 1.0 - abs( p.xy ) / half_; k += smoothstep( 0.0, 0.35, min( q.x, q.y ) ) * ( 1.0 - p.z / L ) * smoothstep( 0.0, 0.12, p.z / L ); }
      gl_FragColor = vec4( c * o * k / 5.0 * length( st ) * 5.0, 1.0 ); }`,
  });
  const o = new THREE.Mesh(g, m); o.renderOrder = 4; o.onBeforeRender = () => m.uniforms.inv.value.copy(o.matrixWorld).invert(); return o;
}
