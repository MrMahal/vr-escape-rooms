"""Painted things for the Luxury Apartment: a big city all the way round at night, the same city at midnight with fireworks, three modern paintings and a rug."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art2d import noise
G = f"{os.environ['ASSETS']}/gen"; W, H = 6144, 1536; HZ = .60          # where the horizon sits, from the top


def blur(a, r): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)
def wrapblur(a, r): k = int(r * 3) + 1; return blur(np.concatenate([a[:, -k:], a, a[:, :k]], 1), r)[:, k:-k]


def sky(top, mid, low, warm):
    """Night over a city: deep blue going to a warm glow along the skyline."""
    y = np.arange(H)[:, None] / (H * HZ); t = np.clip(y, 0, 1); a = np.zeros((H, W, 3), np.float32); u = np.arange(W)[None] / W * 2 * np.pi
    glow = np.exp(-((1 - t) / .20)) * (1 + .22 * np.sin(u * 2 + .7) + .12 * np.sin(u * 5 + 2)); t = t ** 1.3
    for c in range(3): a[..., c] = top[c] * (1 - t) ** 1.4 + mid[c] * (4 * t * (1 - t)) ** .9 * .8 + low[c] * t ** 3 + warm[c] * glow
    n = noise(W, H, (6, 14, 30, 64), 11).astype(np.float32); cl = np.clip((n - .55) * 3.2, 0, 1) * np.clip(1 - np.abs(t - .62) * 2.4, 0, 1); return a + cl[..., None] * np.array(warm) * .34


def starfield(a, n, seed):
    q = np.random.default_rng(seed); x = q.integers(0, W, n); y = (q.random(n) ** 1.5 * H * HZ * .72).astype(int); v = q.random(n) ** 3 * 150 + 30; a[y, x] += v[:, None] * np.array([.9, .95, 1.0]); return a


def tower(a, x, w, y0, y1, q, near, haze, glow, style, occ):
    """One building: face, shaded side, lit windows. near is 0 far to 1 close; everything further off fades into the haze."""
    x0, x1 = int(x - w / 2), int(x + w / 2); y0, y1 = int(y0), int(min(H, y1)); 
    if y1 <= y0 + 2 or x1 <= x0 + 2: return
    h, wd = y1 - y0, x1 - x0; base = np.array([[17, 21, 34], [24, 22, 32], [14, 24, 34], [28, 26, 34]][style % 4], np.float32) * q.uniform(.7, 1.3); yy = np.arange(h)[:, None]; xx = np.arange(wd)[None]
    f = base[None, None] * (1 + .5 * (yy / h))[..., None] * np.ones((h, wd, 1)); side = xx > wd * q.uniform(.60, .82) if q.random() < .7 else xx > wd * 2; f *= np.where(side, .55, 1)[..., None]
    fh = max(3.0, 4 + 11 * near ** 1.3) * q.uniform(.9, 1.15); fw = fh * q.choice([.55, .8, 1.5, 2.6]); ry = (yy + 2) / fh; rx = (xx + 1) / fw; iy, ix = np.floor(ry).astype(int), np.floor(rx).astype(int); L = q.random((iy.max() + 1, ix.max() + 1)); on = L < occ * q.uniform(.5, 1.5); rows = q.random(iy.max() + 1) < .05; on |= rows[:, None]
    tone = q.random(L.shape); col = np.where((tone < .62)[..., None], [255, 196, 116], np.where((tone < .86)[..., None], [255, 232, 190], [178, 208, 255])).astype(np.float32) * (.35 + .65 * q.random(L.shape))[..., None]
    pad = .18 if near > .15 else .1; m = (ry - iy > pad) & (ry - iy < 1 - pad * 1.5) & (rx - ix > pad * .8) & (rx - ix < 1 - pad * .8); lit = on[iy, ix] & m; dim = (~on[iy, ix]) & m
    f = np.where(dim[..., None], f * 1.22 + [2, 4, 8], f); f = np.where(lit[..., None], col[iy, ix] * np.where(side, .62, 1)[..., None] * (.62 + .38 * near), f)
    f[:max(1, int(fh * .5))] = base * 1.7 + 8; t = haze * (1 - .35 * yy / h); f = f * (1 - t)[..., None] + np.array(glow)[None, None] * t[..., None]
    for k in range(-1, 2):
        s0, s1 = max(0, x0 + k * W), min(W, x1 + k * W)
        if s1 > s0: a[max(0, y0):y1, s0:s1] = f[max(0, -y0):, s0 - x0 - k * W:s1 - x0 - k * W]
    return x0, x1, y0


def spire(d, x, y, h, w, c, lamp):
    d.polygon([(x - w, y + 2), (x, y - h), (x + w, y + 2)], fill=c); d.ellipse([x - 3, y - h - 3, x + 3, y - h + 3], fill=lamp)


def city(seed=5):
    q = np.random.default_rng(seed); a = starfield(sky((5, 8, 26), (12, 18, 54), (44, 40, 74), (122, 74, 62)), 900, 4); hy = H * HZ
    # the moon, low over the river
    mx, my = W * .235, H * .20; yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot(xx - mx, yy - my); a += (np.exp(-r / 34) * 46 + np.exp(-r / 130) * 20)[..., None] * np.array([.8, .9, 1.0]); m = np.clip(47 - r, 0, 1); n = noise(W, H, (120, 260), 9).astype(np.float32); a = a * (1 - m[..., None]) + (np.array([238, 236, 222]) * (.80 + .26 * n)[..., None]) * m[..., None]
    river = (np.abs(((np.arange(W) / W - .235 + .5) % 1) - .5) < .055)
    # ground: streets of light, thinner and closer together near the horizon
    dep = np.clip((np.arange(H)[:, None] - hy) / (H - hy), 0, 1); g = noise(W, H, (40, 90, 200, 420), 21).astype(np.float32); ground = np.array([10, 12, 24])[None, None] + (np.exp(-dep * 9) * 70)[..., None] * np.array([1, .72, .52]) + (np.clip(g - .52, 0, 1) * 120)[..., None] * np.array([1, .66, .34]) * (1 - dep)[..., None]; a = np.where((np.arange(H) > hy)[:, None, None], ground, a)
    wat = np.array([12, 20, 44])[None, None] + (np.exp(-dep * 5) * 46)[..., None] * np.array([1, .8, .7]); gl = np.exp(-(((np.arange(W) - mx) / (30 + 130 * dep)) ** 2)) * (.35 + .65 * (noise(W, H, (300, 700), 31) > .52)); wat = wat + (gl * 90 * np.exp(-dep * 1.2))[..., None] * np.array([.86, .92, 1]); a = np.where((np.arange(H) > hy)[:, None, None] & river[None, :, None], wat, a)
    glow = (96, 66, 74); rows = [(0.00, .012, 34, 26, .74, 420, .30), (.010, .05, 62, 40, .56, 260, .34), (.030, .12, 100, 62, .38, 170, .34), (.075, .26, 160, 96, .20, 110, .32), (.17, .55, 230, 150, .07, 70, .27), (.36, .95, 330, 230, .0, 44, .22)]
    for dy, near, tall, wid, haze, cnt, occ in rows:
        base = hy + dy * (H - hy) + 60 * near + 26
        for i in q.permutation(cnt):
            x = (i + q.uniform(-.35, .35)) * W / cnt; off = abs(((x / W - .235 + .5) % 1) - .5)
            if off < .058 + .012 * (near < .1): continue
            up = tall * (.35 + .65 * q.random() ** 2.0) * (1 + .5 * math.sin(x / W * 12.6 + 1) ** 2); w = wid * q.uniform(.55, 1.15)
            if near > .5 and base - up < hy - 10 and q.random() < .8: up = max(20, base - hy + 14 - 40 * q.random())       # we're on the fortieth floor: only a few towers stand over us
            tower(a, x, w, base - up, base + 200 + 300 * near, q, near, haze, glow, int(q.integers(4)), occ)
    # a handful of landmarks on the skyline
    for u, w, up, st in ((.05, 120, 420, 0), (.135, 84, 330, 2), (.36, 150, 380, 1), (.47, 96, 520, 2), (.60, 130, 350, 3), (.70, 88, 470, 0), (.82, 140, 400, 2), (.93, 100, 340, 1)):
        tower(a, u * W, w, hy - up, hy + 160, q, .5, .12, glow, st, .42); tower(a, u * W, w * .62, hy - up - 46, hy - up + 6, q, .5, .12, glow, st, .5)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for u, up in ((.05, 466), (.47, 566), (.70, 516), (.135, 376)): spire(d, u * W, hy - up, 74, 7, (40, 44, 66), (255, 96, 80))
    # the bridge over the river
    bx0, bx1, by = W * .172, W * .298, hy + 40
    d.rectangle([bx0, by, bx1, by + 7], fill=(58, 52, 66))
    for t in (.3, .7):
        x = bx0 + (bx1 - bx0) * t; d.rectangle([x - 6, by - 118, x + 6, by + 46], fill=(74, 66, 80)); d.rectangle([x - 11, by - 122, x + 11, by - 112], fill=(96, 84, 96))
    P = [(bx0 + (bx1 - bx0) * i / 80, by - 114 * abs(2 * (((i / 80 - .3) / .4) % 1) - 1) ** 2 - 4) for i in range(81)]; d.line(P, fill=(120, 104, 110), width=3)
    for x, y in P[::2]: d.line([(x, y), (x, by)], fill=(70, 62, 78), width=1); d.ellipse([x - 2.4, y - 2.4, x + 2.4, y + 2.4], fill=(255, 224, 170))
    for i in range(54): x = bx0 + (bx1 - bx0) * i / 53; d.ellipse([x - 2, by + 1, x + 2, by + 5], fill=(255, 190, 110))
    b = np.asarray(im, np.float32); hot = np.clip(b - 120, 0, 255); return b + wrapblur(hot * 1.5, 5) * .55 + wrapblur(hot * 1.2, 22) * .5


def burst(a, u, v, r, col, seed, n=64, droop=.22):
    """One firework, frozen as it opens."""
    q = np.random.default_rng(seed); im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); cx, cy = u * W, v * H
    for ring in (1.0, .62):
        for i in range(int(n * ring)):
            t = i / int(n * ring) * 2 * np.pi + q.uniform(-.04, .04); rr = r * ring * q.uniform(.86, 1.06); P = [(cx + math.cos(t) * rr * s, cy + math.sin(t) * rr * s + droop * rr * s * s) for s in np.linspace(.16, 1, 14)]
            for j in range(13): k = (j / 13) ** 1.4; d.line([P[j], P[j + 1]], fill=tuple(int(c * k) for c in col), width=3 if j > 8 else 2)
            x, y = P[-1]; d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=tuple(int(c + (255 - c) * .6) for c in col))
    b = np.asarray(im, np.float32); return a + b * 1.05 + wrapblur(b * 1.6, 9) * .9 + wrapblur(b * 1.6, 46) * .8


def painting(k):
    """Three big calm modern canvases."""
    q = random.Random(k); w, h = ((1024, 768), (768, 1024), (1024, 768))[k]; im = Image.new('RGB', (w * 2, h * 2), ((236, 228, 212), (226, 214, 196), (24, 40, 58))[k]); d = ImageDraw.Draw(im); w *= 2; h *= 2
    if k == 0:
        for i, c in enumerate(((206, 92, 60), (232, 168, 84), (52, 86, 98), (26, 46, 62))): y = h * (.34 + .15 * i); d.polygon([(0, h)] + [(x, y + h * .06 * math.sin(x / w * 5 + i * 1.7) + h * .02 * math.sin(x / w * 13 + i)) for x in range(0, w + 20, 20)] + [(w, h)], fill=c)
        d.ellipse([w * .60, h * .10, w * .60 + h * .26, h * .36], fill=(222, 74, 50))
    elif k == 1:
        for x, y, r, c in ((.42, .30, .24, (196, 82, 58)), (.60, .50, .28, (32, 62, 76)), (.36, .66, .22, (228, 172, 88)), (.62, .82, .13, (118, 142, 126))): d.ellipse([w * x - w * r, h * y - w * r, w * x + w * r, h * y + w * r], fill=c)
        d.line([(w * .14, h * .92), (w * .84, h * .10)], fill=(30, 28, 30), width=16)
    else:
        for i in range(9): r = h * (.46 - .05 * i); d.ellipse([w * .5 - r * 1.35, h * .5 - r, w * .5 + r * 1.35, h * .5 + r], outline=((214, 172, 92), (232, 206, 150), (180, 128, 62))[i % 3], width=14)
        d.ellipse([w * .5 - 60, h * .5 - 60, w * .5 + 60, h * .5 + 60], fill=(214, 172, 92))
    a = np.asarray(im.resize((w // 2, h // 2), Image.LANCZOS), np.float32); n = noise(w // 2, h // 2, (30, 90, 260, 500), k + 60).astype(np.float32); return Image.fromarray(np.clip(a * (.86 + .28 * n[..., None]), 0, 255).astype(np.uint8))


def rug():
    w, h = 1536, 1024; im = Image.new('RGB', (w * 2, h * 2), (214, 204, 186)); d = ImageDraw.Draw(im); w *= 2; h *= 2; ink, gold, teal = (38, 46, 60), (188, 150, 88), (62, 104, 108)
    for m, c, t in ((40, ink, 26), (92, gold, 10), (124, ink, 6)): d.rectangle([m, m, w - m, h - m], outline=c, width=t)
    for cx in (w * .5,):
        for i in range(11, 0, -1): r = i * h * .040; d.pieslice([cx - r * 1.5, h / 2 - r, cx + r * 1.5, h / 2 + r], 0, 360, fill=(teal, (214, 204, 186), ink, (214, 204, 186), gold, (214, 204, 186))[i % 6])
    for sx in (-1, 1):
        for sy in (-1, 1):
            for i in range(7, 0, -1): r = i * h * .045; x, y = w / 2 + sx * (w / 2 - 150), h / 2 + sy * (h / 2 - 150); d.pieslice([x - r, y - r, x + r, y + r], *{(1, 1): (180, 270), (-1, 1): (270, 360), (-1, -1): (0, 90), (1, -1): (90, 180)}[(sx, sy)], fill=(ink, (214, 204, 186), gold, (214, 204, 186))[i % 4])
    a = np.asarray(im.resize((w // 2, h // 2), Image.LANCZOS), np.float32); n = noise(w // 2, h // 2, (60, 200, 420, 700), 77).astype(np.float32); return Image.fromarray(np.clip(a * (.80 + .36 * n[..., None]), 0, 255).astype(np.uint8))


def marble():
    """A polished slab with long soft veins, no joints, that repeats without a seam."""
    n = 1024; t = np.arange(n) / n * 2 * np.pi; x, y = np.meshgrid(t, t); q = np.random.default_rng(8); a = np.zeros((n, n), np.float32)
    def warp(k, amp, s): r = np.random.default_rng(s); w = np.zeros((n, n)); [w.__iadd__(amp / (i + 1) * np.sin(r.integers(1, k + i * 2) * x * r.choice([-1, 1]) + r.integers(1, k + i * 2) * y + r.uniform(0, 6.28))) for i in range(7)]; return w
    for i, (kx, ky, wd, st) in enumerate(((1, 2, .030, .55), (2, -1, .020, .42), (3, 2, .012, .34), (1, -3, .012, .30), (4, 1, .007, .26), (5, -4, .006, .22))): v = np.abs(np.sin((kx * x + ky * y + warp(3 + i, 1.15, i + 20)) / 2)); a += st * np.exp(-v / wd) * np.clip(.55 + .6 * warp(3, .7, i + 60), 0, 1) + st * .30 * np.exp(-v / (wd * 7))
    cloud = np.clip(.5 + .22 * warp(4, .9, 90), 0, 1); c = np.array([236, 233, 228])[None, None] - (cloud * 20)[..., None] * np.array([.8, .9, 1.0]) - np.clip(a, 0, 1)[..., None] * np.array([112, 104, 92]); return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))


def make(force=False):
    """Paint whatever isn't there yet."""
    os.makedirs(G, exist_ok=True); p = lambda n: f'{G}/{n}'
    if force or not os.path.exists(p('pen_party.jpg')):
        a = city(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p('pen_city.jpg'), quality=93); b = a * 1.04
        for i, (u, v, r, c) in enumerate(((.500, .20, 190, (255, 190, 90)), (.545, .34, 130, (255, 96, 110)), (.585, .17, 170, (130, 200, 255)), (.455, .35, 110, (170, 255, 170)), (.625, .30, 140, (236, 150, 255)), (.415, .19, 150, (255, 224, 170)), (.195, .33, 120, (255, 170, 100)), (.300, .20, 140, (150, 190, 255)), (.670, .22, 130, (255, 210, 120)))): b = burst(b, u, v, r, c, i + 3)
        Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).save(p('pen_party.jpg'), quality=93)
    T = f"{os.environ['ASSETS']}/tex/genmarble"
    if force or not os.path.exists(T + '_diff.jpg'): marble().save(T + '_diff.jpg', quality=94); Image.new('RGB', (64, 64), (128, 128, 255)).save(T + '_nor.jpg'); Image.new('RGB', (64, 64), (255, 34, 0)).save(T + '_arm.jpg'); Image.new('L', (64, 64), 34).save(T + '_rough.jpg')
    for k in range(3):
        if force or not os.path.exists(p(f'pen_art{k}.png')): painting(k).save(p(f'pen_art{k}.png'))
    if force or not os.path.exists(p('pen_rug.png')): rug().save(p('pen_rug.png'))


if __name__ == '__main__': make(True)
