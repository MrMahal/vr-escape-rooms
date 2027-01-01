// Change a picture inside a raw Blender export without baking the room again. Pack the room afterwards.
// usage: node tools/reskin.mjs <raw.glb> <picture name>=<new.jpg or .png> ...
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer'; import fs from 'node:fs/promises';
await MeshoptEncoder.ready; await MeshoptDecoder.ready; const [f, ...pairs] = process.argv.slice(2); const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(f), T = doc.getRoot().listTextures(); if (!pairs.length) console.log(T.map(t => t.getName()).join('\n'));
for (const p of pairs) { const [n, file] = p.split('='); const t = T.filter(t => t.getName() === n); if (!t.length) throw new Error(`no picture called ${n} in ${f}`); const im = await fs.readFile(file); t.forEach(t => t.setImage(im).setMimeType(/png$/i.test(file) ? 'image/png' : 'image/jpeg')); console.log('changed', n); }
if (pairs.length) await fs.writeFile(f, await io.writeBinary(doc));
