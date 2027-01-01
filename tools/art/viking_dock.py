"""Viking Ice Hall, section 3: the boathouse, with the longship lying at the quay and great doors on the fjord."""
from viking import *; from viking import _finish
random.seed(153); reset(); X0, X1, YN, YS, H = -18.8, -11.9, 3.0, -4.70, 2.95; M = mats(); wood, pale, gold, iron = M['wood'], M['pale'], M['gold'], M['iron']; BW, BH = 1.12, 2.28; QY = -1.25; YM = (YN + YS) / 2; HW = (YN - YS) / 2; RD = 5.15
G0, G1, GH = -4.45, 1.35, 3.18        # the great doors
slab(X0, X1, QY, YN, 0, M['floor']); wall('y', QY, X0, X1, SEA - .3, 0, M['stave'], face=-1); box('qe', (X1 - X0, .20, .17), ((X0 + X1) / 2, QY + .03, -.060), wood, bevel=.014)
for x in (-12.1, -13.9, -15.7, -17.5, -18.6): cyl('qp', .11, 1.32, (x, QY - .09, -.66), M['bark'], seg=14)
slab(X0 - .1, X1, YS, QY, SEA, flat('vikwater', (.010, .030, .040), .06))
staves('y', YN, X0, X1, H, M, -1); wall('y', YS, X0, X1, SEA - .2, H, M['stave'], face=1); frieze('y', YS, X0, X1, H - .16, .24, M, 1); wall('x', X1, YS, YN, SEA - .2, H, M['stave'], [(-BW, BW, 0, BH)], face=-1); frieze('x', X1, YS, YN, H - .16, .24, M, -1)
for y in np.arange(YS + .3, YN, .30): box('bt', (.016, .035, H - .30 - (0 if y > QY else SEA)), (X1 - .008, y, ((0 if y > QY else SEA) + H - .30) / 2), M['stave'], bevel=.003, grain=False) if abs(y) > BW + .24 else None
for x in np.arange(X0 + .3, X1, .30): box('bt', (.035, .016, H - .30 - SEA), (x, YS + .008, (SEA + H - .30) / 2), M['stave'], bevel=.003, grain=False)
wall('x', X0, YS, YN, SEA - .3, H, M['stave'], [(G0, G1, SEA - .3, H)], face=1); frieze('x', X0, G1 + .2, YN, H - .16, .24, M, 1)
# gables and roof, all shifted over to the middle of the building
before = set(bpy.data.objects); gable(X1, M, -1, HW, H, RD); gable(X0, M, 1, HW, H, RD); rafters(X0, X1, M, HW, H, RD, n=7, ties=(-12.55, -14.05, -16.55, -18.15))
for o in set(bpy.data.objects) - before: o.location.y += YM
box('dlt', (.22, G1 - G0 + .50, H - GH + .30), (X0 + .02, (G0 + G1) / 2, GH + (H - GH + .30) / 2 - .0), wood, bevel=.014) if H > GH else box('dlt', (.22, G1 - G0 + .44, .26), (X0 + .04, (G0 + G1) / 2, H - .02), wood, bevel=.014)
for y in (G0 - .09, G1 + .10): box('dps', (.22, .20, H - SEA + .2), (X0 + .04, y, (H + SEA - .2) / 2), wood, bevel=.014)
wall('x', X0 - .10, YS, YN, SEA - .3, RD, M['stave'], [(G0, G1, SEA - .3, H - .13)], face=-1)
# the great doors: two leaves of heavy boards on iron straps, with a painted plait across
for k, (a, b) in enumerate(((G0, (G0 + G1) / 2 - .003), ((G0 + G1) / 2 + .003, G1))):
    w = b - a; n = 9; z0, z1 = SEA + .03, H - .16; D = [box('gd', (.060, w / n - .004, z1 - z0), (X0 - .055, a + w * (i + .5) / n, (z0 + z1) / 2), pale, 'move', bevel=.005, grain=False) for i in range(n)]
    for z in (-.55, .72, 2.34): D.append(box('gs', (.016, w - .16, .085), (X0 - .018, (a + b) / 2, z), iron, 'move', bevel=.003, grain=False)); D += [sphere('gn', .019, (X0 - .008, a + .18 + (w - .36) * i / 7, z), iron, 'move', seg=8) for i in range(8)]
    D += [plane('gk', w - .10, .46, (X0 - .0235, (a + b) / 2, 1.50), M['knot'], 'move', rot=(0, 0, 90), uv=(0, 0, (w - .10) / 1.84, 1)), box('gr', (.012, w - .06, .035), (X0 - .019, (a + b) / 2, 1.755), gold, 'move', bevel=.003, grain=False), box('gr', (.012, w - .06, .035), (X0 - .019, (a + b) / 2, 1.245), gold, 'move', bevel=.003, grain=False)]; e = a + .25 if k else b - .25
    D.append(lathe('gh', [(.085 + .013 * math.cos(t), .013 * math.sin(t)) for t in [j * math.pi / 4 for j in range(9)]], (X0 + .012, e, .98), iron, 'move', seg=22, rot=(0, 90, 0))); join(f'gate{k}', D, 'move', (X0 - .055, a if k == 0 else b, 0))
# the way in from the cave
for q in (-1, 1): box('jp', (.20, .20, BH + .02), (X1 - .06, q * (BW + .10), BH / 2), wood, bevel=.018); beast('jb', X1 - .17, q * (BW + .12), BH + .23, 90 * q, .44, M); wall('y', q * BW, X1, X1 + .02, 0, BH, pale, face=-q)
box('jl', (.34, 2 * BW + .62, .24), (X1 - .11, 0, BH + .12), wood, bevel=.020)
# puzzles along the north wall
board('y', YN, -13.24, 1.50, 1.78, 1.76, M, -1); empty('paint', (-13.24, YN - .0625, 1.50)); board('y', YN, -17.22, 1.50, 1.86, 1.76, M, -1); empty('channel', (-17.22, YN - .0625, 1.50))
TX, TY, TZ = -15.24, 2.34, .78; trestle(TX, TY, 0, 1.86, .96, TZ, M); empty('oars', (TX, TY, TZ + .0005)); roundel('sd', 5, (TX, YN - .035, 2.14), (0, 0, 0), .33, M); [roundel('sd', i, (TX + x, YN - .035, 1.92), (0, 0, 0), .235, M) for i, x in ((0, -.64), (6, .64))]
box('stb', (.020, 1.02, 1.22), (X1 - .010, 2.16, 1.60), wood, bevel=.004, grain=False); empty('steps', (X1 - .024, 2.16, 1.60), (0, 0, -90))
# the ship at the quay
CY = -2.86; sec, gz = longship(-12.75, -18.05, CY, M); sailrig(-15.05, CY, M)
for a, b in (((-15.05, CY, 3.72), (-17.95, CY, .55)), ((-15.05, CY, 3.72), (-12.95, CY, .62)), ((-15.05, CY, 3.60), (-14.35, CY + .93, -.18)), ((-15.05, CY, 3.60), (-15.75, CY + .93, -.18)), ((-15.05, CY, 3.60), (-14.35, CY - .93, -.18)), ((-15.05, CY, 3.60), (-15.75, CY - .93, -.18))): line(a, b, M, .009, .03)
for x in (-12.75, -17.62): bollard(x, -1.02, M); line((x, -1.10, .20), (x + (.35 if x < -15 else -.35), CY + .74, .02), M, .014, .10)
gx = -13.62; B_ = [box('gp', (.13, 1.06, .030), (gx + (i - 1) * .135, -1.62, -.005), pale, bevel=.005, rot=(5.5, 0, 0)) for i in range(3)]; [box('gc', (.40, .040, .022), (gx, -1.30 - i * .22, .035 - i * .0215), wood, bevel=.004, rot=(5.5, 0, 0)) for i in range(4)]
r = random.Random(8)
for _ in range(26):      # broken ice floating round her
    a, b = r.uniform(X0 + .1, X1 - .3), r.choice((r.uniform(-1.72, -1.42), r.uniform(YS + .12, -3.98))); k = r.uniform(.10, .26); n = r.randint(5, 7); P = [(k * r.uniform(.7, 1.1) * math.cos(6.283 * i / n), k * r.uniform(.7, 1.1) * math.sin(6.283 * i / n)) for i in range(n)]; extrude('fl', P, .07, (a, b, SEA + .012), M['icy'], rot=(r.uniform(-3, 3), r.uniform(-3, 3), 0), bevel=.008)
# odds and ends along the quay
cask((-18.28, 1.96, 0), M, .28, .78); cask((-12.36, 2.62, 0), M, .26, .72); coil((-16.55, -.86, 0), .24, M, 6, 3, .020); sack((-18.22, 2.58, 0), M, .46, .20, 3); cyl('pst', .10, 1.00, (-16.02, -1.06, .50), wood, seg=16); lathe('psc', [(0, 0), (.14, 0), (.15, .03), (.12, .06), (0, .06)], (-16.02, -1.06, .99), wood, seg=18); empty('guide', (-16.02, -1.06, 1.046), (0, 0, 180))
for i, c in enumerate(('red', 'gold', 'teal')): x = -13.66 + i * .30; wooden = lathe('pt', [(0, 0), (.070, 0), (.085, .11), (.075, .11), (.066, .03), (0, .03)], (x, YN - .24, .42), pale, seg=20); cyl('pp', .074, .004, (x, YN - .24, .42 + .090), M[c], seg=20)
box('ps', (1.18, .26, .035), (-13.36, YN - .22, .402), pale, bevel=.006); [box('pl', (.05, .22, .385), (-13.36 + q * .50, YN - .22, .1925), wood, bevel=.005) for q in (-1, 1)]; cyl('br', .010, .26, (-12.98, YN - .24, .445), pale, seg=8, rot=(0, 78, 30)); sphere('bh', .018, (-13.10, YN - .31, .434), M['red'], seg=8, scale=(1.6, 1, 1))
for i in range(4): beam3('oa', (-18.62 + i * .025, 1.52 + i * .07, .01), (-18.755 + i * .004, 1.58 + i * .07, 2.50), .034, .034, pale, bevel=.012); box('ob', (.016, .060, .60), (-18.752 + i * .004, 1.578 + i * .07, 2.28), pale, bevel=.006, rot=(0, -2, 0), grain=False)
for x in (-12.55, -14.05, -16.55, -18.15): model('Lantern_01', (x, -.35, H - .47), 30, .95, budget=5000); cyl('lk', .004, .10, (x, -.35, H - .05), iron, seg=6); sphere('lf', .018, (x, -.35, H - .47 + .085), M['glow'], seg=10, scale=(1, 1, 1.5)); lamp('POINT', (x, -.35, H - .52), (1, .76, .48), 34, .08)
torch('y', YN, -14.33, 1.86, M, -1, 26, .20); torch('y', YN, -16.13, 1.86, M, -1, 26, .20); torch('x', X1, 1.50, 1.92, M, -1, 24, .22); torch('x', X1, -1.50, 1.92, M, -1, 24, .22); torch('y', YS, -14.0, 1.70, M, 1, 30, .22); torch('y', YS, -16.9, 1.70, M, 1, 30, .22)
heavens('west', 94, 266, -36, 62, 60.0, (-19.5, 0, 1.6), 4096, 56, 22); floes(M)
lamp('AREA', (X0 + .25, (G0 + G1) / 2, 1.2), (.42, .95, .85), 60, 4.6, (0, -90, 0), 3.2)
for x, w, p in ((-13.24, 1.6, 34), (-17.22, 1.6, 34), (TX, 1.5, 24)): lamp('AREA', (x, YN - 1.25, 2.72), (1, .86, .66), p, w, (-36, 0, 0), .2)
lamp('AREA', (X1 - 1.1, 2.16, 2.6), (1, .86, .66), 14, .9, (0, 36, 0), .2); lamp('AREA', (-15.2, -1.5, 3.3), (1, .84, .62), 60, 4.0, (28, 0, 0), .4)
empty('spawn', (-12.8, 0, 0)); finish_room('viking_dock', 2048, 192)
