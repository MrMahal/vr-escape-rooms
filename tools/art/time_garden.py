"""Time Machine, section 3: a garden above the clouds at the far end of time. White marble and brass, trees in blossom, a ringed world in the sky, and the great ring that will take the Visitor home."""
from chrono import *
random.seed(223); reset(); X0, X1, W = -18.8, -11.9, W3; M = mats(); gold, cop, mar = M['gold'], M['copper'], M['marble']; XE = -11.55
slab(X0, X1, -W, W, 0, mar); tunnel_(X1, XE, M); front(X1, M); hull(-4.6, X1, M)
for z0, z1, d in ((-1.3, -.04, 2.92),): box('pd', (7.34, 2 * d, z1 - z0), (-8.24, 0, (z0 + z1) / 2), mar, bevel=.02, grain=False)
# ---- the edge of everything
B = .17; balustrade('y', W - B, X0 + 2 * B, X1, M, -1); balustrade('y', -W + B, X0 + 2 * B, X1, M, 1); [balustrade('x', X0 + B, a, b, M, 1) for a, b in ((-W + 2 * B, -2.46), (2.46, W - 2 * B))]
for x, y, l in ((X0 + B, W - B, 1), (X0 + B, -W + B, 1), (X0 + B, 2.40, 0), (X0 + B, -2.40, 0), (X1 - B - .02, W - B, 1), (X1 - B - .02, -W + B, 1)): pier(x, y, M, 1.10, bool(l))
# ---- the steps, and the great ring
box('d1', (1.90, 4.70, .20), (X0 + .95, 0, .100), mar, bevel=.012, grain=False); box('d2', (1.56, 4.20, .20), (X0 + .78, 0, .300), mar, bevel=.012, grain=False); box('n1', (.020, 4.60, .030), (X0 + 1.9005, 0, .165), gold, bevel=.003, grain=False); box('n2', (.020, 4.10, .030), (X0 + 1.5605, 0, .365), gold, bevel=.003, grain=False); box('a1', (.012, 4.50, .016), (X0 + 1.9000, 0, .060), M['aqua'], bevel=0, grain=False); box('a2', (.012, 4.00, .016), (X0 + 1.5600, 0, .260), M['aqua'], bevel=0, grain=False)
greatring(M); empty('ring', (RX, 0, GZ), (0, 0, 90)); empty('guide', (-17.72, 1.72, .40), (0, 0, 62)); empty('plaque', (-17.92, -1.72, 1.34), (0, 0, 112)); empty('steps', (-16.62, 2.44, 1.30), (0, 0, 38)); empty('spawn', (-12.7, 0, 0), (0, 0, 90))
# ---- a clock let into the floor
CX = -14.75
for r0, r1, m in ((.50, .54, 'gold'), (1.20, 1.26, 'gold'), (1.34, 1.36, 'copper')): lathe('fr', [(r0, 0), (r1, 0), (r1, .0035), (r0, .0035), (r0, 0)], (CX, 0, 0), M[m], seg=96, smooth=10)
for i in range(60):
    a = 2 * math.pi * i / 60; L = .17 if i % 15 == 0 else .12 if i % 5 == 0 else .05; box('ft', (L, .042 if i % 15 == 0 else .026 if i % 5 == 0 else .009, .0070), (CX + (1.17 - L / 2) * math.cos(a), (1.17 - L / 2) * math.sin(a), 0), M['copper' if i % 5 == 0 else 'gold'], bevel=.001, rot=(0, 0, math.degrees(a)), grain=False)
for i in range(8): a = 2 * math.pi * i / 8; q = .46 if i % 2 == 0 else .30; extrude('fs', [(.07, -.027), (q, 0), (.07, .027)], .0070, (CX, 0, 0), M['gold' if i % 2 == 0 else 'copper'], rot=(0, 0, math.degrees(a)))
# ---- north: two brass posts with a sheet of glass between them, for the picture in lights
MX = -14.75; empty('mosaic', (MX, 2.52, 1.56))
for s in (-1, 1): x = MX + s * 1.245; lathe('mp', [(0, 0), (.15, 0), (.15, .025), (.07, .060), (.034, .14), (.034, 2.36), (.050, 2.38), (.034, 2.42), (0, 2.45)], (x, 2.575, 0), gold, seg=26); sphere('mq', .060, (x, 2.575, 2.49), M['aqua'], seg=18)
cyl('mr', .018, 2.49, (MX, 2.575, .34), cop, seg=14, rot=(0, 90, 0)); cyl('mr', .018, 2.49, (MX, 2.575, 2.40), cop, seg=14, rot=(0, 90, 0))
# ---- south: a long marble trough for the flowers that only open every so often, and a desk in front of it
BX, BY = -14.75, -2.50; box('tr', (2.70, .62, .56), (BX, BY, .28), mar, bevel=.014, grain=False); box('tg', (2.74, .66, .030), (BX, BY, .500), gold, bevel=.006, grain=False); box('ts', (2.56, .48, .012), (BX, BY, .5620), M['soil'], bevel=0, grain=False); box('ta', (2.40, .012, .016), (BX, BY + .3105, .09), M['aqua'], bevel=0, grain=False); empty('beds', (BX, BY, .566), (0, 0, 180)); R = random.Random(8)
for nm, c in (('lf', 'leaf'), ('lg', 'petalB')): petals(nm, [((BX + R.uniform(-1.18, 1.18), BY + R.choice((-.17, .17)) + R.uniform(-.03, .03), .575), R.uniform(.050, .085)) for _ in range(44)], M, (c,), 5, .026)
TX, TY, TT = BX, -1.80, .78; box('dt', (2.16, .50, .045), (TX, TY, TT - .0225), mar, bevel=.010, grain=False); box('dg', (2.18, .52, .018), (TX, TY, TT - .026), gold, bevel=.004, grain=False); empty('bloom', (TX, TY + .0, TT), (0, 0, 180))
for s in (-1, 1): lathe('dl', [(0, 0), (.17, 0), (.17, .025), (.08, .06), (.044, .14), (.040, .50), (.062, .66), (.12, .735), (0, .735)], (TX + s * .78, TY, 0), mar, seg=32, smooth=45); torus(.055, .011, (TX + s * .78, TY, .10), gold, seg=28, n=8); torus(.052, .010, (TX + s * .78, TY, .62), gold, seg=28, n=8)
# ---- trees in tubs
for x, y, h, sd, c, ln in ((-12.72, 2.42, 2.75, 3, ('petalA', 'petalC'), (-.10, -.02)), (-12.72, -2.42, 2.70, 7, ('petalB', 'petalC'), (-.10, .02)), (-16.55, -2.42, 2.60, 12, ('petalA', 'petalC'), (.06, .02))): tub(x, y, M); whitetree(x, y, .41, h, M, sd, c, .42, ln); petals('ug', [((x + .22 * math.cos(a), y + .22 * math.sin(a), .42), .085) for a in np.linspace(0, 5.3, 6)], M, ('leaf',), sd, .030)
# ---- light: a low sun, a cool sky, and lamps
o = lamp('SUN', (0, 0, 5), (1, .52, .36), 2.9, angle=3); aim(o, tuple(np.array((0, 0, 5)) - np.array((math.cos(rad(222)) * math.cos(rad(15)), math.sin(rad(222)) * math.cos(rad(15)), math.sin(rad(15)))))); o = lamp('SUN', (0, 0, 5), (.58, .56, 1), .85, angle=60); aim(o, tuple(np.array((0, 0, 5)) - np.array((.35, .15, .92))))
lamp('AREA', (-14.9, 0, 4.6), (.74, .66, 1), 90, 5.0, (0, 0, 0), 4.0); lamp('POINT', (RX + .55, 0, 2.95), (.40, .95, .90), 5, .2); lamp('POINT', (RX + .6, -1.5, .9), (.40, .95, .90), 2.5, .2); lamp('POINT', (RX + .6, 1.5, .9), (.40, .95, .90), 2.5, .2)
for s in (-1, 1): lamp('POINT', (X1 - .55, s * 1.86, 1.94), (1, .78, .50), 7, .15)
skies(); beach(); finish_room('time_garden', 2048, 192, far=lambda x, y, z: np.where((x > -11.6), .06, 1.0))
