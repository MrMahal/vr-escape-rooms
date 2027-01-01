"""Viking Ice Hall, section 1: the feasting hall, with a long fire, the loom, king's table and the carved ash tree that hides the way on."""
from viking import *; from viking import _finish
random.seed(151); reset(); X0, X1, W, H = -3.5, 3.5, W3, EAVE; M = mats(); wood, pale, gold, iron = M['wood'], M['pale'], M['gold'], M['iron']; PW, PH = 1.10, 2.40; DW, DH = .62, 2.06
slab(X0, X1, -W, W, 0, M['floor']); P_ = (3.28, .34, -3.22)
staves('y', W, X0, X1, H, M, -1, posts=P_); staves('y', -W, X0, X1, H, M, 1, posts=P_); staves('x', X1, -W, W, H, M, -1, gaps=[(-DW, DW, DH)]); staves('x', X0, -W, W, H, M, 1, gaps=[(-PW, PW, PH)], top=.24); gable(X1, M, -1); gable(X0, M, 1)
HOLE = (-1.15, .55, .24); rafters(X0, X1, M, n=7, ties=(-2.36, -.33, 1.50), hole=HOLE)
# the night through the smoke hole
backcloth('stars', [(-2.6, -1.7, 6.0), (2.0, -1.7, 6.0), (2.0, 1.7, 6.0), (-2.6, 1.7, 6.0)], [(3, 2, 1, 0)], [(.24, .58), (.70, .58), (.70, .98), (.24, .98)], picture('vikglimpse', f'{G}/vik_sky.jpg', 1))
for x in P_[:2]:
    for q in (-1, 1): pillar(x, q * (W - .145), H, M, look=-50 * q if x < 2 else -130 * q)
for q in (-1, 1): pillar(P_[2], q * (W - .145), H, M, look=-45 if q > 0 else 45)
# the way in: a heavy door, barred, with a dark board behind it so that nothing shows between its planks
box('drb', (.020, 2 * DW + .08, DH + .05), (X1 + .0590, 0, DH / 2), M['black'], bevel=0, grain=False)
for i in range(5): y = -DW + .062 + i * (2 * DW - .008) / 5 + .062; box('dr', (.055, (2 * DW) / 5 - .004, DH - .01), (X1 + .020, y, DH / 2), pale, bevel=.005, grain=False)
for z in (.42, 1.62): box('di', (.012, 2 * DW - .10, .065), (X1 - .0135, 0, z), iron, bevel=.003, grain=False); [sphere('dn', .014, (X1 - .020, -DW + .14 + i * .195, z), iron, seg=8) for i in range(6)]
lathe('dh', [(.070 + .010 * math.cos(t), .010 * math.sin(t)) for t in [k * math.pi / 4 for k in range(9)]], (X1 - .040, .30, 1.04), iron, seg=22, rot=(0, 90, 0)); box('db', (.085, 2 * DW + .44, .12), (X1 - .095, 0, 1.24), wood, bevel=.012); [box('dk', (.10, .07, .20), (X1 - .050, q * (DW + .13), 1.22), iron, bevel=.006, grain=False) for q in (-1, 1)]
for q in (-1, 1): box('dp', (.15, .17, DH + .01), (X1 - .070, q * (DW + .085), DH / 2), wood, bevel=.014)
box('dl', (.19, 2 * DW + .56, .20), (X1 - .085, 0, DH + .10), wood, bevel=.016); roundel('ds', 1, (X1 - .030, 0, 3.10), (0, 0, -90), .36, M); [roundel('ds', i, (X1 - .030, y, 2.94), (0, 0, -90), .26, M) for i, y in ((6, .78), (2, -.78))]
hang('feast', 'x', X1, -1.94, 1.55, 1.98, .66, M, -1); empty('steps', (X1 - .024, 1.70, 1.60), (0, 0, -90)); box('stb', (.020, 1.02, 1.22), (X1 - .010, 1.70, 1.60), wood, bevel=.004, grain=False)
# the carved ash tree: nine planks. Every other one goes up, the rest go down
n = 9; pw = 2 * PW / n
for i in range(n):
    a = -PW + i * pw; D = [box('tb', (.034, pw - .0016, PH - .006), (X0 - .023, a + pw / 2, PH / 2), wood, 'move', bevel=.0012, grain=False), plane('tp', pw - .0022, PH - .008, (X0 - .0055, a + pw / 2, PH / 2), M['tree'], 'move', rot=(0, 0, 90), uv=(i / n + .0005, 0, (i + 1) / n - .0005, 1))]; join(f'plank{i}', D, 'move', (X0 - .02, a + pw / 2, 0))
for q in (-1, 1):
    box('tj', (.17, .20, PH + .01), (X0 + .080, q * (PW + .10), PH / 2), wood, bevel=.016); plane('tk', PH - .30, .135, (X0 + .1670, q * (PW + .10), PH / 2 + .04), M['knot'], rot=(0, 90 * q, 90), uv=(0, 0, 4, 1)); beast('th', X0 + .10, q * (PW + .10), PH + .17, 90 * q, .50, M); wall('y', q * PW, X0 - .70, X0 - .045, 0, PH, M['stave'], face=-q)
box('tl', (.19, 2 * PW + .40, .17), (X0 + .090, 0, PH + .085), wood, bevel=.016); slab(X0 - .70, X0 - .045, -PW, PW, PH, M['roof'], up=False); slab(X0 - .70, X0 - .045, -PW, PW, 0, M['floor']); slab(X0 - .045, X0, -PW, PW, -.30, M['black'])
# the slot they slide in is boxed all the way round, so nobody can see past the wall
for q in (-1, 1): box('tc', (.045, .03, PH + .30), (X0 - .0275, q * (PW + .016), PH / 2 - .15), wood, bevel=0, grain=False); box('tcu', (.045, .03, .44), (X0 - .0275, q * (PW + .016), PH + .22), M['black'], bevel=0, grain=False)
box('tcb', (.02, 2 * PW + .06, .44), (X0 - .056, 0, PH + .221), M['black'], bevel=0, grain=False); box('tcf', (.003, 2 * PW + .06, .28), (X0 - .0030, 0, PH + .30), M['black'], bevel=0, grain=False); box('tct', (.08, 2 * PW + .06, .02), (X0 - .030, 0, PH + .45), M['black'], bevel=0, grain=False)
for x in (X0 - .056, X0 + .011): box('tcd', (.02, 2 * PW + .06, .30), (x, 0, -.152), M['black'], bevel=0, grain=False)
lamp('AREA', (X0 - .36, 0, PH - .06), (1, .80, .56), 9, .5, (0, 0, 0), 1.4)
# puzzle boards: the shield wall, and a loom standing against the wall
board('y', W, 1.84, 1.52, 1.90, 1.56, M, -1); empty('shields', (1.84, W - .0625, 1.52))
LX = -1.46; board('y', W, LX, 1.42, 1.62, 1.34, M, -1, edge='wood'); empty('loom', (LX, W - .0625, 1.42))
for q in (-1, 1): box('lp', (.095, .11, 2.24), (LX + q * .90, W - .10, 1.12), pale, bevel=.012); box('lf', (.14, .26, .10), (LX + q * .90, W - .14, .05), wood, bevel=.012); beam3('lc', (LX + q * .90, W - .14, 2.10), (LX + q * .90, W - .34, 2.22), .05, .05, pale, bevel=.008)
cyl('lb', .055, 2.02, (LX, W - .225, 2.19), pale, seg=18, rot=(0, 90, 0)); cyl('lw', .078, 1.34, (LX, W - .225, 2.19), M['wool'], seg=24, rot=(0, 90, 0)); [cyl('ls', .0795, .05, (LX + x, W - .225, 2.19), M['linen' if i % 2 else 'blue'], seg=24, rot=(0, 90, 0)) for i, x in enumerate((-.52, -.36, -.08, .08, .36, .52))]; box('lr', (1.72, .05, .06), (LX, W - .075, .66), pale, bevel=.008)
r = random.Random(4)
for i in range(13): x = LX - .72 + i * .12; z = .36 + r.uniform(-.03, .03); cyl('lt', .003, .63 - z, (x, W - .078, z + (.63 - z) / 2), M['linen'], seg=5); lathe('lo', [(.016, -.030), (.046, -.022), (.052, 0), (.046, .022), (.016, .030)], (x, W - .078, z), M['clay'], seg=16, rot=(90, 0, 0), smooth=60)
# king's table
TX, TY, TZ = 1.62, -2.30, .78; trestle(TX, TY, 0, 2.16, .92, TZ, M); empty('tafl', (TX, TY, TZ + .0005), (0, 0, 180)); bench(TX + .95, -1.42, 84, .80, M, seed=5); horn(TX - .90, TY - .18, TZ, 20, M); candle(TX - .86, TY + .24, TZ, M, .15); candle(TX - .74, TY + .32, TZ, M, .09, light=0); loaf(TX + .90, TY - .20, TZ, M); model('wooden_bowl_01', (TX + .90, TY + .20, TZ), 0, 1.0, budget=3000); [sphere('ap', .034, (TX + .90 + a, TY + .20 + b, TZ + .046 + c), M['red'], seg=12) for a, b, c in ((-.035, 0, 0), (.035, .012, 0), (0, -.038, .008), (.004, .030, .030))]; hang('ships', 'y', -W, TX, 1.98, 2.10, .58, M, 1)
# the jarl's chair, with shields over it
highseat(-1.46, -W + .30, 180, M); roundel('js', 0, (-1.46, -W + .035, 2.035), (0, 0, 180), .30, M); [roundel('js', i, (-1.46 + x, -W + .035, 1.86), (0, 0, 180), .235, M) for i, x in ((3, -.66), (7, .66))]; pelt(-1.46, -1.72, .004, 8, 1.30, .92, M, seed=12)
b = cask((-2.62, -2.36, 0), M, .30, .84); empty('guide', (-2.62, -2.36, .822), (0, 0, 140)); firewood(-.42, -2.66, 90, M); firewood(-2.92, -1.62, 0, M, (4, 3, 2), .50, .050, 6)
# by the loom and in the corners
model('spinning_wheel_01', (-2.94, 2.14, 0), 62, 1.0, budget=9000) if os.path.exists(f'{ASSETS}/models/spinning_wheel_01') else None
for i, (x, y, c) in enumerate(((-2.34, 2.66, 'wool'), (-2.20, 2.52, 'blue'), (-2.44, 2.48, 'linen'))): sphere('yn', .078 - i * .006, (x, y, .076 - i * .006), M[c], seg=16)
for i, (y, t) in enumerate(((2.74, 3), (2.62, 6), (2.50, 9))): beam3('sp', (3.14 - i * .02, y - .02, .01), (3.40, y + .06, 2.06 - i * .05), .026, .026, pale, bevel=.010); d = Vector((.26 + i * .02, .08, 2.05 - i * .05)).normalized(); p = Vector((3.40, y + .06, 2.06 - i * .05)); mesh('sh', [tuple(p + d * k + Vector((0, o, 0))) for k, o in ((0, -.012), (0, .012), (.07, .034), (.26, 0), (.07, -.034))] + [tuple(p + d * .08 + Vector((-.012, 0, 0)))], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5), (4, 3, 2, 1, 0)], M['steel'])
# the long fire, with a pot of stew on a chain from the beam
hearth(-1.28, .62, 0, .46, M); cauldron(-.33, 0, 1.02, EAVE + .03, M)
torch('y', W, .34 - .02, 1.60, M, -1, d=.40); torch('y', -W, .34 - .02, 1.60, M, 1, d=.40); torch('x', X0, 2.10, 1.66, M, 1); torch('x', X0, -2.10, 1.66, M, 1); torch('x', X1, .98, 1.80, M, -1, 26, .22); torch('x', X1, -.90, 1.80, M, -1, 26, .22)
lamp('AREA', (-.30, 0, 5.2), (.50, .74, 1), 120, 1.6, (0, 0, 0), .46)
for x, y, w, p in ((1.84, W - 1.0, 1.7, 34), (LX, W - 1.0, 1.5, 30)): lamp('AREA', (x, y, 2.50), (1, .84, .64), p, w, (-38, 0, 0), .2)
lamp('AREA', (TX, -W + 1.35, 2.50), (1, .84, .64), 34, 1.6, (26, 0, 0), .2); lamp('AREA', (X1 - 1.0, 1.70, 2.50), (1, .84, .64), 16, .9, (0, 38, 0), .2); lamp('AREA', (X0 + 1.25, 0, 2.52), (1, .82, .60), 46, .2, (0, -40, 0), 2.0)
empty('spawn', (2.55, 0, 0)); finish_room('viking_hall', 2048, 192)
