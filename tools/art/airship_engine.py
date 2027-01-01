"""Sky Airship, section 2: the engine room, under the gas bags, with a door like the shutter of a camera."""
from airship import *
from ship import sack as _sack
random.seed(132); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.30; M = mats(); CX = (X0 + X1) / 2; gold, alu, deck = M['gold'], M['alu'], M['deck']; E = dict(M, wood=alu, boards=M['teal'], plaster=M['canvas']); OW, OH = .66, 2.16
slab(X0, X1, -W, W, 0, deck); slab(X0, X1, -W, W, H + .02, M['canvas'], up=False)
for x in np.arange(X0 + .5, X1, 1.0): box('fs', (.030, 2 * W, .006), (x, 0, .003), alu, bevel=0, grain=False)
box('fm', (6.2, 1.16, .014), (CX, 0, .007), M['black'], bevel=.004, grain=False); [box('fme', (6.2, .030, .018), (CX, q * .575, .009), gold, bevel=.003, grain=False) for q in (-1, 1)]; [box('fmr', (.020, 1.10, .004), (CX - 3.0 + .15 * i, 0, .016), M['iron'], bevel=0, grain=False) for i in range(41)]
RX = [X0 + 1.75 * i for i in range(1, 4)]; [girder(x, M, W, H, 2.50, 'alu', .060, 1.10, .12) for x in RX]; [girder(x, M, W, H, 2.50, 'alu', .060, 1.10, .12) for x in (X0 + .035, X1 - .035)]; cells(X0, X1, W, H + .01, M, 4, 2, .34)
R = (.10, .92, 2.50); PH = ((-10.18, 1.55), (-5.22, 1.55))
# south: the drive belts between two portholes
wall('y', -W, X0, X1, 0, H, M['canvas'], [(x - .46, x + .46, z - .46, z + .46) for x, z in PH], face=1); box('db', (X1 - X0, .020, .84), (CX, -W + .010, .44), M['teal'], bevel=0, grain=False)
for z, h in ((.10, .20), (.92, .11), (2.50, .11), (H - .05, .10)): box('rl', (X1 - X0, .052, h), (CX, -W + .026, z), alu, bevel=.006, grain=False)
for x in (X0 + .055, *RX, X1 - .055):
    for a, b in (((0, .865), (2.435, H)) if x == RX[1] else ((0, H),)): box('pt', (.105, .080, b - a), (x, -W + .040, (a + b) / 2), alu, bevel=.008, grain=False)     # the middle one stops for the board
    [stud('y', -W + .080, x, z, M, 1) for z in ((2.50,) if x == RX[1] else (.92, 2.50))]
for x, z in PH: extrude('pp', [(-.62, -.56), (.62, -.56), (.62, .56), (-.62, .56)], .024, (x, -W + .024, z), alu, rot=(90, 0, 0), holes=[circle(.42, 40)], smooth=30); lathe('pr', [(.405, -.05), (.405, .040), (.425, .052), (.50, .040), (.505, .030)], (x, -W + .036, z), gold, seg=44, rot=(-90, 0, 0)); [sphere('pb', .015, (x + .462 * math.sin(rad(30 * i)), -W + .080, z + .462 * math.cos(rad(30 * i))), gold, seg=8) for i in range(12)]; lathe('pi', [(.42, -.16), (.42, .02)], (x, -W + .01, z), alu, seg=40, rot=(-90, 0, 0))
board('y', -W, CX, 1.66, 2.34, 1.40, M, 1, mat='teal'); empty('belts', (CX, -W + .0625, 1.66), (0, 0, 180)); pod(-10.9, -7.2, 1.75, M, turn=14); pod(-6.1, -7.0, 1.65, M, turn=44)
# north: the engine
framed('y', W, X0, X1, H, E, -1, posts=(X0 + .055, *RX, X1 - .055), rails=R)
GX, GW, GY, GT = -8.65, 2.50, 2.26, 2.14; box('en', (GW, W - GY - .06, GT - .16), (GX, (W - .06 + GY) / 2, .16 + (GT - .16) / 2), M['teal'], bevel=.030); box('enf', (GW + .12, W - GY, .16), (GX, (W + GY) / 2 - .04, .08), M['iron'], bevel=.012, grain=False)
for q in (-1, 1): box('ene', (.050, .030, GT - .22), (GX + q * (GW / 2 - .045), GY - .010, GT / 2 + .08), gold, bevel=.006, grain=False); box('ene', (GW - .04, .030, .050), (GX, GY - .010, .16 + (GT - .16) / 2 + q * ((GT - .16) / 2 - .045)), gold, bevel=.006, grain=False)
for i in range(5):
    x = GX - 1.0 + .50 * i; lathe('ey', [(.175, 0), (.175, .10), (.150, .13), (.150, .17), (.172, .18), (.172, .20), (.150, .21), (.150, .25), (.172, .26), (.172, .28), (.150, .29), (.140, .36), (.09, .42), (0, .44)], (x, 2.66, GT), M['copper'], seg=26); tube('ep', [(x, 2.66, GT + .42), (x, 2.68, GT + .60), (x, 2.86, GT + .74), (x, 2.93, GT + .98)], .032, M['copper'], 10); lathe('ev', [(0, 0), (.030, 0), (.030, .05), (.016, .06), (.016, .09), (0, .09)], (x + .10, 2.54, GT + .30), gold, seg=12)
box('esh', (2.24, .24, .030), (GX, GY - .12, .82), M['wood'], bevel=.006); box('esl', (2.24, .014, .050), (GX, GY - .238, .838), gold, bevel=.003, grain=False); [box('esb', (.030, .20, .10), (GX + q * .95, GY - .10, .755), gold, bevel=.004, grain=False) for q in (-1, 1)]; empty('sparks', (GX, GY - .0005, 1.43)); empty('plugs', (GX, GY - .125, .8355))
for q, r in ((-1, .30),): lathe('fw', [(.0, 0), (.05, 0), (.05, .05), (r - .06, .04), (r - .06, .0), (r, .0), (r, .09), (r - .06, .09), (r - .06, .055), (.06, .07), (.06, .12), (0, .12)], (GX + q * (GW / 2 + .02), 2.60, .78), M['coral'], seg=40, rot=(0, 90 * q, 0))
for i, (z, r) in enumerate(((1.30, .045), (1.62, .032))): tube('gp', [(GX + GW / 2, 2.62, z), (GX + GW / 2 + .22, 2.62, z), (GX + GW / 2 + .30, 2.72, z), (GX + GW / 2 + .30, 2.90, z + .1), (GX + GW / 2 + .30, 2.92, 2.44)], r, M['copper'], 10)
# the tray that tips: a brass stand with a shelf of sandbags in front
BX, BY = -5.32, 1.98; lathe('bs', [(0, 0), (.27, 0), (.27, .03), (.10, .07), (.050, .14), (.042, .60), (.060, .66), (.060, .72), (.024, .76), (.018, .875), (0, .885)], (BX, BY, 0), gold, seg=32); empty('ballast', (BX, BY, .8855))
box('bh', (1.40, .26, .030), (BX, 1.33, .76), M['wood'], bevel=.006); box('bhl', (1.40, .014, .055), (BX, 1.197, .780), gold, bevel=.003, grain=False); [box('bhg', (.040, .20, .745), (BX + q * .66, 1.33, .3725), M['alu'], bevel=.006, grain=False) for q in (-1, 1)]; box('bhs', (1.30, .20, .024), (BX, 1.33, .22), M['wood'], bevel=.004); empty('bags', (BX, 1.335, .7755)); empty('ballastsign', (BX, W - .0535, 1.78))
_sack((-5.62, 1.33, .232), M, .26, .11, 3); _sack((-5.32, 1.35, .232), M, .24, .11, 4); _sack((-5.03, 1.33, .232), M, .27, .11, 5)
# odds and ends
trunk((-10.62, -2.40, 0), (.86, .52, .62), 176, M, 3, mat='hide'); empty('guide', (-10.52, -2.36, .6205), (0, 0, 60)); [lathe('gc', [(0, .02), (.13, .02), (.14, .05), (.14, .95), (.11, 1.07), (.035, 1.12), (.035, 1.20), (.05, 1.20), (.05, 1.25), (0, 1.25)], (x, y, 0), M[m], seg=24) for x, y, m in ((-4.50, -2.66, 'coral'), (-4.50, -2.34, 'teal'), (-4.80, -2.70, 'steel'))]; coil((-4.86, -1.98, 0), .24, M, 5, 2, .018)
_sack((-10.72, 2.55, 0), M, .42, .20, 7); _sack((-10.66, 2.10, 0), M, .40, .19, 8); _sack((-10.36, 2.62, 0), M, .36, .17, 9)
# east: back to the saloon
framed('x', X1, -W, W, H, E, -1, posts=(-W + .055, -OW - .055, OW + .055, W - .055), rails=R, gaps=[(-OW, OW, OH)]); box('dl', (.080, 2 * OW + .32, .12), (X1 - .040, 0, OH + .05), alu, bevel=.008, grain=False)
# west: the shutter
roundwall(X0, 1, -W, W, H, M['teal']); hoop(X0 - .24, X0 + .075, MR - .004, MR + .13, gold); hoop(X0 + .072, X0 + .086, MR + .035, MR + .095, alu); hoop(X0 - .70, X0 - .345, MR - .004, MR + .05, alu); hoop(X0 - .35, X0 - .235, MR + .09, MR + .12, M['black'], 'plug'); slab(X0 - .70, X0, -.68, .68, 0, deck, name='slab3')
for i in range(16): a = rad(22.5 * i + 11.25); z = MZ + (MR + .066) * math.cos(a); (sphere('hb', .022, (X0 + .088, (MR + .066) * math.sin(a), z), gold, seg=10, scale=(.6, 1, 1)) if z > .06 else None)
for y in (-W + .055, W - .055): box('pt', (.080, .105, H), (X0 + .040, y, H / 2), alu, bevel=.008, grain=False)
for z in (2.50, H - .05): box('rl', (.052, 2 * W, .11), (X0 + .026, 0, z), alu, bevel=.006, grain=False)
N, RR = 8, MR + .060; sw = rad(52); BLX = X0 - .292
for i in range(N):
    a0 = 2 * math.pi * i / N; E1 = [(RR * t / 12, a0 + sw * (t / 12) ** .8) for t in range(13)]; E2 = [(r, a + 2 * math.pi / N) for r, a in E1]; P = lambda r, a: (r * math.sin(a), r * math.cos(a)); A0, A1 = E1[-1][1], E2[-1][1]; O = [P(*q) for q in E1] + [P(RR, A0 + (A1 - A0) * j / 8) for j in range(1, 8)] + [P(*q) for q in E2[:0:-1]]; cy, cz = sum(q[0] for q in O) / len(O), sum(q[1] for q in O) / len(O); x = BLX + (.0045 if i % 2 else -.0045)
    D = [extrude('bl', O, .012, (x, 0, MZ), M['steel'] if i % 2 else gold, 'move', rot=(90, 0, 90), smooth=30), tube('bt', [(x + .008, *(np.array(P(*q)) * .985 + np.array((0, MZ)))) for q in E1[1:]], .0060, M['copper'], 8, 'move')]
    o = join(f'blade{i}', D, 'move', (x, cy, MZ + cz)); o['out'] = (cy, cz)
empty('steps', (X0 + .0125, -2.13, 1.72), (0, 0, 90))
for x, y in ((X0 + 2.62, 0), (X0 + 4.38, 0), (X0 + .875, 0), (X1 - .875, 0)): opal(x, y, H - .34, M, .11, 30, .14)
heavens('south', 180, 360, r=34.4); envelope(M, -30.1, 14.1)
sunlight(4.4); [lamp('AREA', (x, -W - .30, z), (.80, .86, 1.0), 30, .9, (84, 0, 0), .9) for x, z in PH]; lamp('AREA', (CX, -W + 1.0, 2.85), (1, .86, .66), 46, 2.4, (32, 0, 0), .15); lamp('AREA', (GX, 1.25, 2.85), (1, .86, .66), 46, 2.4, (-40, 0, 0), .15); lamp('AREA', (BX, 1.30, 2.85), (1, .86, .66), 24, 1.2, (-20, 0, 0), .15); lamp('AREA', (X0 + 1.1, 0, 2.80), (1, .86, .66), 30, .15, (0, 38, 0), 3.0)
finish_room('airship_engine', 2048, 192)
