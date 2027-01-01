"""Sky Airship, section 3: the bridge, all windows, with the wheel, the charts and a balcony over the clouds."""
from airship import *
random.seed(133); reset(); X0, X1, W, H = -18.8, -11.9, W3, 2.92; M = mats(); wood, gold, honey = M['wood'], M['gold'], M['honey']; WX = -15.55; DOW = .62; ZB, ZT = .84, 2.36
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['plaster'], up=False)
for x in (-13.75, WX, -17.35): girder(x, M, W, H)
cyl('cb', .014, X1 - X0, ((X0 + X1) / 2, 0, H - .155), gold, seg=12, rot=(0, 90, 0)); R = (.10, .92, 2.34)
# the sides: panelled at the back, glass at the front
for s in (-1, 1):
    framed('y', s * W, WX, X1, H, M, -s, posts=(WX + .055, X1 - .055), rails=R); [(box('dp', (1.62, .012, .52), (x, s * (W - .026), .50), honey, bevel=.004, grain=False), box('dq', (1.50, .012, .40), (x, s * (W - .034), .50), M['boards'], bevel=.004, grain=False)) for x in (-14.60, -12.86)]
    a, b = X0 + .14, WX - .06; wall('y', s * W, X0, WX, 0, H, M['plaster'], [(a, b, Z0, Z1)], face=-s); promenade(a, b, 3, M, s, rail=s > 0); box('db', (WX - X0, .020, Z0 - .10), ((X0 + WX) / 2, s * (W - .010), (Z0 - .10) / 2 + .02), M['boards'], bevel=0, grain=False); box('rl', (WX - X0, .050, .18), ((X0 + WX) / 2, s * (W - .025), .09), wood, bevel=.006, grain=False); box('wh', (WX - X0, .045, .09), ((X0 + WX) / 2, s * (W - .022), Z1 + .05), wood, bevel=.008, grain=False)
    for i in range(3): x = a + (b - a) * (i + .5) / 3; box('dp', (.86, .014, .50), (x, s * (W - .026), .50), honey, bevel=.004, grain=False); box('dq', (.74, .014, .38), (x, s * (W - .034), .50), M['boards'], bevel=.004, grain=False)
# the front: tall glass, and two doors to the balcony
wall('x', X0, -W, W, 0, H, M['plaster'], [(-W + .10, -DOW - .08, ZB, ZT), (DOW + .08, W - .10, ZB, ZT), (-DOW, DOW, 0, ZT)], face=1); wall('x', X0 - .10, -W, W, -.4, H + .3, M['teal'], [(-W + .10, -DOW - .08, ZB, ZT), (DOW + .08, W - .10, ZB, ZT), (-DOW, DOW, 0, ZT)], face=-1, name='wallout')
for s in (-1, 1): L = W + S3; v = [(X0 - .10, s * y, z) for y, z in ((W, Z0), (L, Z1), (L, H + .3), (W, H + .3))]; mesh('wallwing', v, [(0, 3, 2, 1) if s > 0 else (0, 1, 2, 3)], M['teal']); box('cn', (.145, .104, H), (X0 + .0725, s * (W - .052), H / 2), wood, bevel=.008, grain=False)     # outside, it leans the way the side windows do
for s in (-1, 1):
    y0, y1 = s * (DOW + .08), s * (W - .10); box('db', (.020, abs(y1 - y0), ZB - .10), (X0 + .010, (y0 + y1) / 2, (ZB - .10) / 2 + .02), M['boards'], bevel=0, grain=False); box('rl', (.050, abs(y1 - y0) + .1, .18), (X0 + .025, (y0 + y1) / 2, .09), wood, bevel=.006, grain=False); box('sil', (.20, abs(y1 - y0), .045), (X0 - .010, (y0 + y1) / 2, ZB - .015), wood, bevel=.010, grain=False)
    for i in range(2): y = y0 + (y1 - y0) * (i + .5) / 2; box('dp', (.014, .96, .46), (X0 + .026, y, .47), honey, bevel=.004, grain=False); box('dq', (.014, .84, .34), (X0 + .034, y, .47), M['boards'], bevel=.004, grain=False)
    for y, w in ((y0 - s * .040, .080), ((y0 + y1) / 2, .050), (y1 + s * .05, .10)): box('mu', (.15, w, ZT - (0 if w == .080 else ZB) + .02), (X0 - .025, y, ((0 if w == .080 else ZB) + ZT) / 2), wood, bevel=.006, grain=False); box('mug', (.012, .012, ZT - ZB), (X0 + .054, y, (ZB + ZT) / 2), gold, bevel=.002, grain=False)
    box('hz', (.060, abs(y1 - y0), .034), (X0 - .025, (y0 + y1) / 2, 1.90), wood, bevel=.004, grain=False)
    # one of the doors: glass over a wooden panel. It swings outwards
    q = s; T = .046; D = [box('dv', (T, .070, ZT - .02), (X0 - .025, q * a, (ZT - .02) / 2 + .006), wood, 'move', bevel=.005, grain=False) for a in (.040, DOW - .040)] + [box('dh', (T, DOW - .15, h), (X0 - .025, q * DOW / 2, z), wood, 'move', bevel=.005, grain=False) for z, h in ((.060, .11), (.62, .09), (1.90, .034), (ZT - .055, .09))] + [box('dn', (.024, DOW - .15, .46), (X0 - .025, q * DOW / 2, .345), honey, 'move', bevel=.004, grain=False), cyl('dk', .013, .26, (X0 + .030, q * .040, 1.10), gold, 'move', seg=12)] + [box('dkb', (.040, .018, .018), (X0 + .012, q * .040, z), gold, 'move', bevel=.003, grain=False) for z in (1.0, 1.2)]
    o = join(f'door{0 if s < 0 else 1}', D, 'move', (X0 - .025, q * (DOW - .004), 0)); o['open_rot'] = (0, 0, q * rad(100))
box('lin', (.16, 2 * W - .10, .10), (X0 - .025, 0, ZT + .04), wood, bevel=.008, grain=False); slab(X0 - .10, X0, -DOW, DOW, .002, M['wood'], name='step')
# the balcony
BX, BY = X0 - 1.75, 1.42; slab(BX, X0 - .10, -BY, BY, 0, M['deck'], name='balcony'); box('bf', (1.65, 2 * BY + .06, .10), ((BX + X0 - .10) / 2, 0, -.056), M['alu'], bevel=.006, grain=False)
P = [(X0 - .16, BY), (BX + .45, BY), (BX, BY - .45), (BX, -BY + .45), (BX + .45, -BY), (X0 - .16, -BY)]
# the rail is bolted to the wall at both ends, and each big post stands in a cup on the deck
for q in (-1, 1): [(tube('bre', [(X0 - .102, q * BY, z), (X0 - .16, q * BY, z)], r, gold, 10), cyl('brf', r * 2.1, .012, (X0 - .108, q * BY, z), gold, seg=16, rot=(0, 90, 0))) for z, r in ((1.04, .020), (.10, .012))]
for x, y in P: lathe('brc', [(.018, .13), (.026, .11), (.030, .02), (.046, .012), (.046, 0), (0, 0)][::-1], (x, y, 0), gold, seg=18)
for (a, b), (c, d) in zip(P, P[1:]):
    n = max(2, round(math.hypot(c - a, d - b) / .22)); tube('br', [(a, b, 1.04), (c, d, 1.04)], .020, gold, 12); tube('br2', [(a, b, .10), (c, d, .10)], .012, gold, 8)
    for i in range(n): x, y = a + (c - a) * i / n, b + (d - b) * i / n; big = i == 0; cyl('bp', .018 if big else .007, .94 if big else .92, (x, y, .57 if big else .56), gold, seg=10); (sphere('bpk', .032, (x, y, 1.07), gold, seg=12) if big else None)
cyl('bp', .018, .94, (*P[-1], .57), gold, seg=10); sphere('bpk', .032, (*P[-1], 1.07), gold, seg=12)
# boards on the walls
board('y', W, -13.72, 1.60, 1.96, 1.38, M, -1); empty('winds', (-13.72, W - .0625, 1.60)); board('y', -W, -13.72, 1.58, 1.42, 1.42, M, 1, mat='teal'); empty('cells', (-13.72, -W + .0625, 1.58), (0, 0, 180))
roundwall(X1, -1, -W, W, H, M['boards']); hoop(X1 - .075, X1 + .02, MR - .004, MR + .13, gold); [box('pt', (.080, .105, H), (X1 - .040, y, H / 2), wood, bevel=.008, grain=False) for y in (-W + .055, W - .055)]; [box('rl', (.052, 2 * W, .11), (X1 - .026, 0, z), wood, bevel=.006, grain=False) for z in (2.42, H - .05)]
board('x', X1, 2.14, 1.62, 1.36, 1.30, M, -1); empty('bearings', (X1 - .0625, 2.14, 1.62), (0, 0, -90)); empty('steps', (X1 - .0125, -2.10, 1.70), (0, 0, -90))
# the wheel, the sight, and the engine telegraph
HX, HY = -17.72, 1.72; lathe('hb', [(0, 0), (.20, 0), (.20, .04), (.13, .07), (.10, .14), (.09, .80), (.12, .88), (.10, .92), (0, .93)], (HX, HY, 0), wood, seg=28); [ring(r, .012, z, (HX, HY, 0), gold, h=.02, seg=28) for r, z in ((.205, .010), (.126, .872))]; box('hbk', (.15, .10, .30), (HX, HY, 1.02), wood, bevel=.012, grain=False); cyl('hax', .024, .22, (HX - .06, HY, 1.08), gold, seg=16, rot=(0, 90, 0)); w = shipwheel('wheel', (HX - .13, HY, 1.08), 90, M, .40, 'static')
SX, SY = -17.30, -1.30; lathe('sb', [(0, 0), (.21, 0), (.21, .03), (.08, .07), (.045, .14), (.038, .92), (.06, .97), (.12, .985), (.12, 1.0), (0, 1.0)], (SX, SY, 0), gold, seg=30); empty('sight', (SX, SY, 1.0005), (0, 0, 90))
TX, TY = -17.95, 2.56; lathe('eb', [(0, 0), (.17, 0), (.17, .03), (.07, .06), (.055, .12), (.050, .86), (.08, .90), (0, .90)], (TX, TY, 0), gold, seg=26); lathe('ed', [(0, -.07), (.17, -.07), (.185, -.05), (.185, .05), (.17, .07), (0, .07)], (TX, TY, 1.06), gold, seg=34, rot=(0, 90, 0)); lathe('edf', [(0, .072), (.150, .072), (.150, .074), (0, .074)], (TX, TY, 1.06), M['white'], seg=34, rot=(0, 90, 0)); [box('edt', (.004, .008, .034), (TX + .077, TY + .125 * math.sin(rad(a)), 1.06 + .125 * math.cos(rad(a))), M['black'], bevel=0, rot=(-a, 0, 0), grain=False) for a in range(-120, 121, 30)]; box('edh', (.020, .022, .24), (TX + .095, TY + .045, 1.15), M['coral'], bevel=.006, rot=(-22, 0, 0), grain=False)
# a chart chest with rolls on top, and somewhere for the guide
box('cc', (.52, 1.02, .70), (X1 - .32, 2.20, .35) if False else (-12.24, -2.12, .35), wood, bevel=.010); box('cct', (.56, 1.06, .036), (-12.24, -2.12, .716), honey, bevel=.008)
for i in range(4): box('cd', (.014, .92, .130), (-12.506, -2.12, .115 + .155 * i), honey, bevel=.004, grain=False); [lathe('cdk', [(0, 0), (.020, 0), (.012, .010), (.022, .026), (0, .030)], (-12.514, -2.12 + q * .28, .115 + .155 * i), gold, seg=12, rot=(0, -90, 0)) for q in (-1, 1)]
for i, (y, r, L) in enumerate(((-2.40, .034, .46), (-2.32, .028, .42), (-2.36, .030, .44))): cyl('cr', r, L, (-12.22, y, .735 + (r if i < 2 else .078)), M['white'], seg=18, rot=(0, 90, 6 * i - 4)); cyl('crb', r + .002, .03, (-12.22, y, .735 + (r if i < 2 else .078)), M['coral'], seg=18, rot=(0, 90, 6 * i - 4))
empty('guide', (-12.30, -1.80, .7345), (0, 0, -60))
tub(-14.95, -2.28, 196, M); tub(-12.62, .0, 0, M) if False else None
for x in (-12.85, -14.65, -16.45, -18.05): opal(x, 0, H - .16, M, .11, 14 if x > -16 else 9, .12)
for i, nme in enumerate(('light', 'mill', 'castle')):
    o = plane(f'mark{i}', 7.2, 7.2, (-30 - i, (i - 1) * 9, 1), picture('airmark' + nme, f'{G}/air_{nme}.png', 1), 'dyn'); o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
heavens('west', 82, 278, r=34.8); heavens('port', 54, 82, r=34.8, px=1024, n=8); heavens('star', 278, 306, r=34.8, px=1024, n=8); envelope(M, -30.2, 14.2)
sunlight(); lamp('AREA', (X0 - .45, 0, 1.7), (.86, .86, 1.0), 60, 5.6, (0, -86, 0), 1.4); [lamp('AREA', ((X0 + WX) / 2, s * (W + .30), 1.7), (.80, .86, 1.0), 26, 3.0, (-74 * s, 0, 0), 1.2) for s in (-1, 1)]; [lamp('AREA', (-13.72, s * (W - 1.0), 2.74), (1, .82, .58), 16, 1.8, (-32 * s, 0, 0), .15) for s in (-1, 1)]; [lamp('AREA', (X1 - 1.0, y, 2.74), (1, .82, .58), 10, .15, (0, -32, 0), 1.3) for y in (-2.1, 2.1)]
finish_room('airship_bridge', 2048, 192)
