import sharp from 'sharp';
const [out, cols, ...f] = process.argv.slice(2); const w = 1000, h = 625, c = +cols; const L = await Promise.all(f.map(async (p, i) => ({ input: await sharp(p).resize(w, h).toBuffer(), left: (i % c) * w, top: Math.floor(i / c) * h })));
await sharp({ create: { width: c * w, height: Math.ceil(f.length / c) * h, channels: 3, background: '#000' } }).composite(L).jpeg({ quality: 88 }).toFile(out);
