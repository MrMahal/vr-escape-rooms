"""Sky Airship, section 1: the saloon, with slanting windows over the clouds and a map of the world that's really a door."""
from airship import *
random.seed(131); reset(); X0, X1, W, H = -3.5, 3.5, W3, 2.95; M = mats(); wood, gold, honey = M['wood'], M['gold'], M['honey']; OW, OH = .66, 2.16
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['plaster'], up=False)
box('cp', (4.50, 3.0, .010), (-.10, 0, .005), M['coral'], bevel=.004, grain=False); plane('cpt', 2.98, 4.47, (-.10, 0, .0108), M['carpet'], rot=(-90, 0, 90))
for x in (-2.33, 0, 2.33): girder(x, M, W, H)
for y in (-1.55, 1.55): box('cr', (X1 - X0, .050, .040), (0, y, H - .13), wood, bevel=.006, grain=False)
cyl('cb', .014, X1 - X0, (0, 0, H - .155), gold, seg=12, rot=(0, 90, 0))
R = (.10, .92, 2.34)
# north: panelled, with the signalman, the poster and the rigging board
framed('y', W, X0, X1, H, M, -1, posts=(X0 + .055, -2.33, -.48, .60, 2.33, X1 - .055), rails=R)
for a, b in ((-3.36, -2.40), (-2.26, -.55), (-.41, .53), (.67, 2.26), (2.40, 3.36)): box('dp', (b - a - .16, .012, .52), ((a + b) / 2, W - .026, .50), honey, bevel=.004, grain=False); box('dq', (b - a - .28, .012, .40), ((a + b) / 2, W - .034, .50), M['boards'], bevel=.004, grain=False)
board('y', W, -1.40, 1.60, 1.40, 1.40, M, -1); empty('rigging', (-1.40, W - .0625, 1.60))
board('y', W, 1.46, 1.90, 1.40, .78, M, -1, d=.035); empty('chart', (1.46, W - .0355, 1.90))
box('pf', (.72, .030, .98), (.06, W - .015, 1.68), wood, bevel=.008, grain=False); plane('pp', .63, .882, (.06, W - .0305, 1.68), M['poster'], rot=(0, 0, 0)); [box('pe', (.66, .010, .010), (.06, W - .032, 1.68 + q * .448), gold, bevel=0, grain=False) for q in (-1, 1)]; [box('pe', (.010, .010, .905), (.06 + q * .322, W - .032, 1.68), gold, bevel=0, grain=False) for q in (-1, 1)]
# the signalman's cabinet
CX, CY, CH = 1.46, W - .34, .78; box('cab', (1.50, .56, CH - .05), (CX, CY, (CH - .05) / 2), wood, bevel=.010); box('cat', (1.58, .62, .045), (CX, CY - .01, CH - .0225), honey, bevel=.010); [box('cad', (.44, .014, .52), (CX + i * .49, CY - .286, .37), honey, bevel=.006, grain=False) for i in (-1, 0, 1)]; [sphere('cak', .018, (CX + i * .49 + .17, CY - .302, .40), gold, seg=12) for i in (-1, 0, 1)]; empty('flags', (CX, CY - .02, CH + .0005))
# south: the promenade windows
wall('y', -W, X0, X1, 0, H, M['plaster'], [(-3.14, 3.14, Z0, Z1)], face=1); promenade(-3.14, 3.14, 5, M)
box('db', (X1 - X0, .020, Z0 - .10), (0, -W + .010, (Z0 - .10) / 2 + .02), M['boards'], bevel=0, grain=False); box('rl', (X1 - X0, .050, .18), (0, -W + .025, .09), wood, bevel=.006, grain=False)
for i in range(5): x = -3.14 + 6.28 * (i + .5) / 5; box('dp', (1.10, .014, .50), (x, -W + .026, .50), honey, bevel=.004, grain=False); box('dq', (.98, .014, .38), (x, -W + .034, .50), M['boards'], bevel=.004, grain=False)
for s in (-1, 1): box('wp', (.36 - .02, .050, H), (s * 3.33, -W + .025, H / 2), wood, bevel=.008, grain=False)
box('wh', (6.28, .045, .09), (0, -W + .022, Z1 + .05), wood, bevel=.008, grain=False)
# west: the world, on two sliding leaves. Behind them, the way to the engine room
framed('x', X0, -W, W, H, M, 1, posts=(-W + .055, -2.15, 2.15, W - .055), rails=R, gaps=[(-OW, OW, OH)]); PX = X0 - .70
for q in (-1, 1): wall('y', q * OW, PX, X0, 0, OH, honey, face=-q); box('ja', (.72, .012, .10), (X0 - .35, q * (OW - .006), .10), wood, bevel=0, grain=False)
slab(PX, X0, -OW, OW, OH, M['plaster'], up=False); slab(PX, X0, -OW, OW, 0, M['floor'])
for k, q in ((0, -1), (1, 1)):
    x = X0 + .076; LH, LW = 2.30, 1.360; D = [box('lf', (.036, LW - .003, LH - .012), (x + .018, q * LW / 2, LH / 2 + .004), wood, 'move', bevel=.003, grain=False), plane('lm', LW - .070, 1.86, (x + .0368, q * LW / 2, 1.30), M[f'map{1 - k}' if False else ('map1' if q > 0 else 'map0')], 'move', rot=(0, 0, 90))]
    D += [box('ld', (.010, LW - .13, .24), (x + .040, q * LW / 2, .195), honey, 'move', bevel=.003, grain=False)] + [box('lg', (.012, LW - .055, .014), (x + .040, q * LW / 2, z), gold, 'move', bevel=.002, grain=False) for z in (.362, 2.238)] + [box('lg', (.012, .014, 1.89), (x + .040, q * a, 1.30), gold, 'move', bevel=.002, grain=False) for a in (.030, LW - .030)] + [cyl('lr', .038, .020, (x + .018, q * (LW / 2 + i * .46), LH + .046), gold, 'move', seg=22, rot=(0, 90, 0)) for i in (-1, 1)] + [box('lh', (.020, .040, .070), (x + .018, q * (LW / 2 + i * .46), LH + .015), gold, 'move', bevel=.003, grain=False) for i in (-1, 1)]
    o = join(f'leaf{k}', D, 'move', (x, q * LW / 2, 0)); o['open_loc'] = (0, q * .70, 0)
box('rlb', (.018, 4.24, .026), (X0 + .094, 0, 2.30 + .100), gold, bevel=.004, grain=False); [sphere('rle', .024, (X0 + .094, q * 2.13, 2.40), gold, seg=12) for q in (-1, 1)]; [box('rlk', (.09, .030, .030), (X0 + .050, a, 2.40), gold, bevel=.003, grain=False) for a in (-1.9, -.7, .7, 1.9)]
# east: the gangway door she came in by, tied up to the mast
framed('x', X1, -W, W, H, M, -1, posts=(-W + .055, -.70, .70, W - .055), rails=R); box('gd', (.060, 1.12, 2.10), (X1 - .080, 0, 1.05), honey, bevel=.010); box('gt', (.075, 1.32, .12), (X1 - .078, 0, 2.17), wood, bevel=.010)
for z, h in ((.52, .70),): [box('gp', (.020, .42, h), (X1 - .116, q * .25, z), M['boards'], bevel=.008, grain=False) for q in (-1, 1)]
lathe('gw', [(.155, 0), (.215, 0), (.215, .022), (.175, .034), (.155, .022)], (X1 - .110, 0, 1.52), gold, seg=34, rot=(0, -90, 0)); lathe('gg', [(0, 0), (.160, 0)], (X1 - .118, 0, 1.52), M['dusk'], seg=30, rot=(0, -90, 0)); [sphere('gb', .013, (X1 - .134, .186 * math.sin(rad(45 * i)), 1.52 + .186 * math.cos(rad(45 * i))), gold, seg=8) for i in range(8)]
lathe('gh', [(0, 0), (.036, 0), (.030, .014), (.014, .020), (.014, .05), (.036, .062), (.038, .082), (0, .092)], (X1 - .110, -.44, 1.04), gold, seg=20, rot=(0, -90, 0)); box('npb', (.030, .86, .24), (X1 - .060, 0, 2.38), wood, bevel=.006, grain=False); plane('np', .80, .20, (X1 - .0755, 0, 2.38), M['plate'], rot=(0, 0, -90))
# trunks by the door
trunk((2.86, 2.38, 0), (.92, .54, .56), 6, M, 0); trunk((2.90, 2.42, .56), (.70, .44, .30), -8, M, 1, mat='hide'); trunk((3.02, -2.42, 0), (.62, .46, .74), -78, M, 3); trunk((3.02, -2.40, .74), (.52, .34, .20), -96, M, 2, mat='hide'); trunk((3.10, 1.62, 0), (.60, .42, .40), -84, M, 2)
# the balloon maker's table
table(-.30, 1.50, -2.44, -1.74, .80, M, 'honey', 'gold'); empty('gores', (.60, -2.09, .8005), (0, 0, 180))
# somewhere to sit and watch the clouds
tub(-2.86, -1.32, 78, M); tub(-1.52, -2.30, 16, M); TX, TY = -2.50, -2.22; lathe('tt', [(0, .02), (.20, .02), (.21, .035), (.06, .06), (.034, .12), (.030, .50), (.05, .57), (.12, .590), (0, .59)], (TX, TY, 0), wood, seg=28); lathe('tp', [(0, .59), (.335, .59), (.345, .60), (.345, .618), (.335, .625), (0, .625)], (TX, TY, 0), honey, seg=44); ring(.349, .010, .598, (TX, TY, 0), gold, h=.020, seg=44)
model('tea_set_01', (TX - .10, TY - .08, .6255), 30, .92, budget=9000, drop=('plate_large_square', 'plate_large_circular'))
empty('guide', (TX + .13, TY + .15, .6258), (0, 0, 150))
for x in (-1.17, 1.17): opal(x, 0, H - .16, M, .13, 22)
for x in (-.48, .60): bracket('y', W - .080, x, 2.06, -1, M, .058, 3)
empty('steps', (2.86, W - .0525, 1.72)); empty('spawn', (2.5, 0, 0))
heavens('south', 180, 360, r=34.0); envelope(M)
sunlight(); lamp('AREA', (0, -W - .30, 1.7), (.80, .86, 1.0), 70, 5.8, (74, 0, 0), 1.2); lamp('AREA', (-1.40, W - 1.0, 2.76), (1, .82, .58), 14, 1.6, (-30, 0, 0), .15); lamp('AREA', (1.46, W - 1.0, 2.76), (1, .82, .58), 15, 1.6, (-30, 0, 0), .15); lamp('AREA', (X0 + 1.1, 0, 2.70), (1, .82, .58), 16, .15, (0, 32, 0), 2.6)
finish_room('airship_saloon', 2048, 192)
