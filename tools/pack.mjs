// Compress raw Blender exports into headset-friendly files.
// usage: node tools/pack.mjs <rawDir> <ktxBinary> name [name...]
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, KHRTextureBasisu, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { dedup, prune, weld, reorder, quantize, simplifyPrimitive, listTextureSlots } from '@gltf-transform/functions';
import { MeshoptEncoder, MeshoptDecoder, MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { createHash } from 'node:crypto';
const run = promisify(execFile);
const [raw, ktx, ...names] = process.argv.slice(2);
const out = 'docs/a'; await fs.mkdir(out, { recursive: true });
const tmp = await fs.mkdtemp(path.join(os.tmpdir(), 'pack-'));
await MeshoptEncoder.ready; await MeshoptDecoder.ready; await MeshoptSimplifier.ready;
// Scenery outside the windows that can be drawn with fewer triangles: what share to keep.
const THIN = { hallsea: .50, gardenn: .62, gardens: .62, gardeneastn: .62, gardeneasts: .62, gardenwestn: .62, gardenwests: .62, city: .78 }, THINNED = /^atlantis_/;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
let id = 0;
const cache = path.join(raw, '.ktxcache'); await fs.mkdir(cache, { recursive: true });
async function toKtx(buf, o) {      // encoding is slow, so identical textures are only ever done once
  const f = path.join(cache, createHash('sha1').update(buf).update(JSON.stringify(o)).digest('hex') + '.ktx2');
  try { return await fs.readFile(f); } catch { const r = await encode(buf, o); await fs.writeFile(f, r); return r; }
}
async function encode(buf, { srgb, normal, size, uastc }) {
  const base = path.join(tmp, `t${id++}`);
  let im = sharp(buf); const m = await im.metadata();
  const p2 = v => 2 ** Math.round(Math.log2(v));
  const w = Math.max(4, Math.min(size, p2(m.width))), h = Math.max(4, Math.min(size, p2(m.height)));
  im = im.resize(w, h, { fit: 'fill', kernel: 'lanczos3' }); if (!m.hasAlpha) im = im.removeAlpha();
  await im.png().toFile(base + '.png');
  const alpha = (await sharp(base + '.png').metadata()).hasAlpha;
  const fmt = alpha ? (srgb ? 'R8G8B8A8_SRGB' : 'R8G8B8A8_UNORM') : (srgb ? 'R8G8B8_SRGB' : 'R8G8B8_UNORM');
  const enc = (uastc || normal) ? ['--encode', 'uastc', '--uastc-quality', '1', '--uastc-rdo', '--uastc-rdo-l', normal ? '1.5' : '0.5', '--zstd', '18'] : ['--encode', 'basis-lz', '--clevel', '2', '--qlevel', '180'];
  await run(ktx, ['create', '--format', fmt, '--assign-tf', srgb ? 'srgb' : 'linear', '--generate-mipmap', ...enc, base + '.png', base + '.ktx2']);
  return fs.readFile(base + '.ktx2');
}
async function pool(items, n, fn) { const q = [...items]; await Promise.all(Array.from({ length: n }, async () => { while (q.length) await fn(q.shift()); })); }
for (const name of names) {
  const doc = await io.read(path.join(raw, name + '.glb'));
  doc.createExtension(KHRTextureBasisu).setRequired(true);
  const painted = new Set(doc.getRoot().listNodes().filter(n => n.getExtras().tinted).map(n => n.getMesh())); // scenery that's shaded by colours painted on its corners
  for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) for (const a of p.listSemantics()) if (/TANGENT|TEXCOORD_[2-9]/.test(a) || painted.has(m) && /NORMAL|TEXCOORD_1/.test(a) /* its light is already in the colours */ || /COLOR/.test(a) && !(painted.has(m) && a === 'COLOR_0')) p.setAttribute(a, null);
  // Quantising moves a mesh node's origin, which would break hinges and pivots. Give moving parts a child to carry the mesh.
  for (const n of doc.getRoot().listNodes()) if (n.getMesh() && n.getExtras().kind !== 'static') { const c = doc.createNode(n.getName() + '_m').setMesh(n.getMesh()); n.setMesh(null).addChild(c); }
  await doc.transform(dedup(), prune({ keepAttributes: true, keepLeaves: true, keepExtras: true }), weld());
  if (THINNED.test(name)) for (const n of doc.getRoot().listNodes()) { const k = THIN[n.getName().replace(/_m$/, '')]; if (!k || !n.getMesh()) continue; for (const p of n.getMesh().listPrimitives()) { const a = p.getIndices().getCount() / 3; simplifyPrimitive(p, { simplifier: MeshoptSimplifier, ratio: k, error: .002 }); console.log('thinned', n.getName(), a, '->', p.getIndices().getCount() / 3); } }
  await pool(doc.getRoot().listTextures(), 4, async t => {
    const slots = listTextureSlots(t); const normal = slots.includes('normalTexture'); const srgb = slots.some(s => /baseColor|emissive/.test(s));
    const n = (t.getName() + t.getURI()).toLowerCase(); const big = /night|damask|parquet|rug|books|face|wall|floor|brick|stone|sky|chart|1024/.test(n);
    const hi = srgb && await fs.readFile(path.join(raw, 'hi', t.getName() + '.jpg')).catch(() => null); // see tools/art/sharpen.py
    if (hi) { t.setImage(await toKtx(hi, { srgb, normal, size: 2048 })).setMimeType('image/ktx2'); return; }
    // Pictures drawn for this game keep their size: views, gold screens and labels are looked at from close up. So do the 2k props, which are only used where everything is giant.
    const nm = t.getName(), wide = (await sharp(t.getImage()).metadata()).width, own = srgb && /^(pen|air|sam|gik|pha|mus|ship|train|west|vik|atl|santa|candy|slu|dino|thea|chr)_/.test(nm), prop = /_2k$/.test(nm);
    if (own || prop) { t.setImage(await toKtx(t.getImage(), { srgb, normal, size: own ? (wide >= 4096 ? 4096 : 2048) : srgb ? 2048 : 512 })).setMimeType('image/ktx2'); return; }
    t.setImage(await toKtx(t.getImage(), { srgb, normal, size: /lake|garden|jungle|sunset|dawn|vista|saturn|earth/.test(n) ? 4096 : srgb ? (big ? 2048 : 1024) : (big ? 1024 : 512) })).setMimeType('image/ktx2');
  });
  await doc.transform(reorder({ encoder: MeshoptEncoder }), quantize({ quantizePosition: 16, quantizeTexcoord: 14, quantizeNormal: 10 }));
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
  await io.write(path.join(out, name + '.glb'), doc);
  await fs.writeFile(path.join(out, name + '_lm.ktx2'), await toKtx(await fs.readFile(path.join(raw, name + '_lm.png')), { srgb: false, size: 2048, uastc: true }));
  for (const f of [name + '.glb', name + '_lm.ktx2']) console.log(f, ((await fs.stat(path.join(out, f))).size / 1e6).toFixed(2), 'MB');
}
await fs.rm(tmp, { recursive: true });
