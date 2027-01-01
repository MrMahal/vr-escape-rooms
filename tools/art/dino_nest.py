"""Dinosaur Island, section 3: the lodge at the top of the trees, with the whole valley in front of it and one egg that can't wait."""
from dino import *
random.seed(203); reset(); X0, X1, W = -18.8, -11.9, W3; M = mats(); LH, LT = .85, 2.30; XE = -11.55; R = random.Random(11); CX = (X0 + X1) / 2; EAVE, RIDGE = 2.62, 4.70
valley()
# the deck, and what it stands on
XD, YD = X0 - .22, W + .16; slab(XD, X1, -YD, YD, 0, M['plank']); [box('de', (X1 - XD, .07, .22), ((X1 + XD) / 2, s * (YD + .035), -.105), M['wood'], bevel=.008) for s in (-1, 1)]; box('de', (.07, 2 * YD + .14, .22), (XD - .035, 0, -.105), M['wood'], bevel=.008)
through(X1, XE, LH, LT, M, -1, 'plank')
# east: the side of the hut, all the way up into the roof
canewall('x', X1, -W - .16, W + .16, EAVE - .02, M, -1, [(-LH, LH, -1, LT)]); HO = W + .55; zr = lambda y: EAVE + (RIDGE - EAVE) * (1 - abs(y) / HO)
g = bpy.data.meshes.new('gable'); g.from_pydata([(X1, y, z) for y, z in ((-W - .16, EAVE - .02), (W + .16, EAVE - .02), (W + .16, zr(W + .16) + .06), (0, RIDGE + .06), (-W - .16, zr(W + .16) + .06))], [], [(0, 1, 2, 3, 4)][::1]); go = obj('gable', g); bm = bmesh.new(); bm.from_mesh(g); bm.faces.ensure_lookup_table(); (bm.faces[0].normal.x > 0 or True) and [f.normal_flip() for f in bm.faces if f.normal.x > 0]; bm.to_mesh(g); bm.free(); from lib import _finish; _finish(go, M['bamboo'], 'static', 0, 'box')
for s in (-1, 1): cane(X1 - .085, s * (LH + .085), 0, LT + .24, .080, M, 'gp', ph=.6); lash(X1 - .085, s * (LH + .085), LT + .11, .080, M, n=5)
log('gt', (X1 - .085, -LH - .40, LT + .11), (X1 - .085, LH + .40, LT + .11), .085, M['cane'], 18)
# the roof, and the trunks it's tied to
thatchroof(X0 - .75, X1 + .020, W, EAVE, RIDGE, M, .55); PX = (X1 - .11, CX - .05, X0 - .02)
for x in PX:
    for s in (-1, 1): cane(x, s * (W + .02), -.10, EAVE + .18, .085, M, 'pp', seg=18, ph=x + s); lash(x, s * (W + .02), EAVE + .10, .085, M, n=5)
    log('tb', (x, -W - .05, EAVE + .11), (x, W + .05, EAVE + .11), .075, M['cane'], 16)
for s in (-1, 1): log('ep', (X1 - .01, s * (W + .02), EAVE + .20), (X0 - .70, s * (W + .02), EAVE + .20), .075, M['cane'], 16)
cane(CX - .05, 0, EAVE + .18, RIDGE - .10, .060, M, 'kp'); cane(X0 - .02, 0, EAVE + .18, RIDGE - .10, .060, M, 'kp')
N_ = [(X1 - .11, W + .02), (CX - .05, W + .02), (X0 - .02, W + .02), (X0 - .02, -W - .02), (CX - .05, -W - .02), (X1 - .11, -W - .02)]; rails(N_, M)
tree(-15.9, 4.35, -17.5, 9, .78, M, 2); tree(-12.9, -4.55, -17.5, 9, .70, M, 5); tree(-20.6, -5.6, -17.5, 10, .85, M, 8)
for x, y, z, s in ((-15.9, 3.52, 1.3, .8), (-15.5, 3.66, 2.1, .6), (-12.9, -3.80, 1.0, .8), (-20.2, -4.85, .6, 1.0), (-13.3, -3.95, 2.0, .6)): piece('fern_02', 'abcd'[int(x * 7) % 4], (x, y, z), R.uniform(0, 360), s, 1000)
# the nest, and everything to do with it
lathe('np', [(0, .16), (.88, .16), (.90, .14), (.90, 0), (.86, 0)][::-1], (-17.72, 0, 0), M['wood'], seg=40); [log('nl', (-17.72 + .86 * math.cos(a), .86 * math.sin(a), .0), (-17.72 + .86 * math.cos(a), .86 * math.sin(a), .20), .045, M['cane'], 12) for a in np.arange(0, 2 * math.pi, math.pi / 10)]
nest(-17.72, 0, .161, .84, M, 520, 5, h=.24, hole=.42); empty('egg', (-17.72, 0, .405))
def half(name, r, top, mat='egg'):
    """Half a shell with a broken edge. Both halves share the same zigzag."""
    Rz = random.Random(6); n = 44; zz = [(.16 + .11 * (1 if i % 2 else -1) * Rz.uniform(.5, 1.1)) * r for i in range(n)]; P = eggshape(r, 40); v, f, uv = [], [], []; m = 12
    def at(z): return max(0.0, float(np.interp(z, [b for _, b in P], [a for a, _ in P])))
    for side in (0, 1):
        k = 1 - .05 * side
        for j in range(m + 1):
            for i in range(n + 1): a = 2 * math.pi * i / n; e = zz[i % n]; lim = (1.30 if top else -1.30) * r; z = e + (lim - e) * (j / m) ** .9; q = at(z) * k; v.append((q * math.cos(a), q * math.sin(a), z * (k if j == m else 1))); uv.append((i / n, .5 + math.asin(max(-1, min(1, z / (r * 1.3)))) / math.pi))
        b = side * (m + 1) * (n + 1)
        for j in range(m):
            for i in range(n): p = b + j * (n + 1) + i; c = (p, p + 1, p + n + 2, p + n + 1); f.append(c if top != bool(side) else c[::-1])
    w = (m + 1) * (n + 1); f += [((i, w + i, w + i + 1, i + 1) if top else (i, i + 1, w + i + 1, w + i)) for i in range(n)]; me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update(); o = obj(name, me); l = me.uv_layers.new(name='UVMap'); [setattr(l.data[q.index], 'uv', uv[q.vertex_index]) for q in me.loops]; me.materials.append(M[mat]); [setattr(p, 'use_smooth', True) for p in me.polygons]; o['kind'] = 'dyn'; return o
for n_, t in (('eggbot', False), ('eggtop', True)): o = half(n_, .185, t); o.location = (-17.72, 0, .405)
b, l = face('baby', BABY, M, 1.75, (.128, .050, .206, .0135), (.126, .030, .176, .174, .1715, .0013), (.163, .012, .186, .0024), .0042, 4200); b.location = (-17.72, 0, .30); l.location += Vector((-17.72, 0, .30))
m, l = face('mother', MUM, M, 1.12, (.50, .50, .34, .118), (.52, .40, -.10, 1.52, -.215, .016), (1.33, .15, .10, .030), .042, 7000); m.location = (-23.6, 0, 1.9); l.location += Vector((-23.6, 0, 1.9))
creature('herd', 'long', M, (-60, 0, -17), 2.3, 0, 6500, form='dyn')
for k, s in (('long', .0135), ('horn', .0185), ('plate', .0170), ('duck', .0180)): creature('mini_' + k, k, M, (-15, {'long': -1, 'horn': -.5, 'plate': .5, 'duck': 1}[k], -3), s, 0, 1100, extra=True)
# three tables, each with a model of a bit of the island on it
TH = .80
for x, y, w, d in ((-13.55, 2.28, 1.24, 1.02), (-13.60, -2.28, 1.34, 1.02), (-16.35, -2.28, 1.34, 1.02)):
    for a in (-1, 1):
        for b_ in (-1, 1): cane(x + a * (w / 2 - .08), y + b_ * (d / 2 - .08), 0, TH - .05, .046, M, ph=x + a * 2 + b_)
        log('tl', (x + a * (w / 2 - .08), y - d / 2 + .09, .24), (x + a * (w / 2 - .08), y + d / 2 - .09, .24), .028, M['cane'])
    box('tt', (w, d, .05), (x, y, TH - .025), M['wood'], bevel=.010)
empty('paddock', (-13.55, 2.28, TH + .0005)); empty('planks', (-13.60, -2.28, TH + .0005), (0, 0, 180)); empty('ferns', (-16.35, -2.28, TH + .0005), (0, 0, 180))
empty('steps', (X1 - .100, 2.02, 1.62), (0, 0, -90)); empty('guide', (-16.55, 2.20, 0), (0, 0, -118)); notice('x', X1 - .094, -1.98, 1.72, 4, M, -1, .84)
# bits and pieces
crate(-15.20, 2.62, .50, .46, .40, M, 4); sackful(-17.55, 2.50, 30, M, .95); bucket(-14.72 if 0 else -12.36, 2.62, 0, M, 'teal', .95); bucket(-15.02, -2.70, 0, M, 'yellow', .9); crate(-12.40, -2.62, .50, .46, .40, M, 92) if 0 else None
lantern(CX + .02 if 0 else -13.5, 0, 2.30, M, EAVE + .10 - 2.36 if 0 else .36, 1.1, 30); [lantern(x, s * 1.55, 2.28, M, EAVE + .11 - 2.34, 1.0, 16) for x in (PX[1], PX[2] + 0) for s in (-1, 1)]
for a, p in ((180, 90), (215, 50), (145, 50)): lamp('AREA', (CX + 11 * math.cos(rad(a)), 11 * math.sin(rad(a)), 3.2), (.70, .84, 1.0), p * 9, 7, (90, 0, a - 90 + 180), 5)
finish_room('dino_nest', 2048, 192)
