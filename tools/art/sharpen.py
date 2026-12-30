"""Twice-as-sharp colour pictures for the big tiling surfaces (walls, floors, stone, wood), without baking again.
usage: ASSETS=.. OUT=.. python sharpen.py room [room...]   ->  $OUT/hi/<picture name>.jpg, which pack.mjs then prefers"""
import glob, io, json, os, struct, sys, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
A, O = os.environ['ASSETS'] + '/tex', os.environ['OUT']; os.makedirs(O + '/hi', exist_ok=True); os.makedirs(A + '/2k', exist_ok=True)
SKIP = ('velvet', 'curtain', 'leather', 'silk', 'straw', 'rope', 'bark')   # cloth and small things don't need it

def two_k(name):
    f = f'{A}/2k/{name}.jpg'
    if not os.path.exists(f):
        ask = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'asset-fetch/1.0'}), timeout=120).read()
        d = json.loads(ask(f"https://api.polyhaven.com/files/{name.replace('castle_slatesb', 'castle_wall_slates')}")); b = ask(d['Diffuse']['2k']['jpg']['url']); open(f, 'wb').write(b)
        if name == 'castle_slatesb':      # the same pale stone painted out as in fixtex.py
            im = Image.open(f).convert('RGB'); k = im.width / 400; q = [int(v * k) for v in (38, 164, 108, 232)]; m = Image.new('L', (q[2] - q[0], q[3] - q[1]), 0); p = int(9 * k); ImageDraw.Draw(m).rounded_rectangle((p, p, m.width - p, m.height - p), int(10 * k), fill=255)
            im.paste(im.crop([int(v * k) for v in (198, 248, 268, 316)]).resize(m.size), q[:2], m.filter(ImageFilter.GaussianBlur(3.2 * k))); im.save(f, quality=95)
    return Image.open(f).convert('RGB')

for room in sys.argv[1:]:
    b = open(f'{O}/{room}.glb', 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); bs = 28 + n
    pic = lambda t: j['textures'][t['index']]['source']; name = lambda i: j['images'][i].get('name', '')
    for m in j['materials']:
        c, q = m.get('pbrMetallicRoughness', {}).get('baseColorTexture'), m.get('normalTexture')
        if not c: continue
        i = pic(c); k = name(i); out = f'{O}/hi/{k}.jpg'
        if any(s in k for s in SKIP): continue
        src = k[:-5] if k.endswith('_diff') else name(pic(q))[:-4] if q and k.startswith('_') else None
        if not src or not os.path.exists(f'{A}/{src}_diff.jpg'): continue
        try: big = two_k(src)
        except Exception as e: print('  no bigger picture', src, e); continue
        if k.startswith('_'):      # recoloured by lib.tinted(): work out the tint it used, then do the same to the big one
            v = j['bufferViews'][j['images'][i]['bufferView']]; o = bs + v.get('byteOffset', 0)
            f = lambda im: np.asarray(im, np.float32) / 255
            was = f(Image.open(io.BytesIO(b[o:o + v['byteLength']])).convert('RGB')); g = f(Image.open(f'{A}/{src}_diff.jpg').convert('RGB')).mean(2); g = (g / g.mean()) ** 1.1
            if g.shape != was.shape[:2]: print('  size differs', k); continue
            ok = (was.max(2) < .97) & (g > .3); tint = np.median(was[ok] / g[ok][:, None], 0)
            h = f(big).mean(2, keepdims=True); r = np.clip((h / h.mean()) ** 1.1 * tint, 0, 1); err = abs(np.clip(g[..., None] * tint, 0, 1) - was).mean()
            big = Image.fromarray((r * 255).astype(np.uint8))
            if err > .03: print('  poor match', k, round(float(err), 3)); continue
        big.save(out, quality=93); print(room, k, src, big.size, flush=True)
