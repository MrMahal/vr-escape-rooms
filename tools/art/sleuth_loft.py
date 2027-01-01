"""The Victorian Detective, section 2: the lamplighters' loft, hung from end to end with coloured lanterns."""
from sleuth import *
from viking import gable, rafters
random.seed(192); reset(); X0, X1, W, EAVE, RIDGE = -11.2, -4.2, 2.9, 2.62, 4.10; M = mats(); wood, oak, gold, iron, beam = M['wood'], M['oak'], M['gold'], M['iron'], M['beam']; R = random.Random(9); HF, TOP = .85, 2.20; XE, XW = -3.85, -11.55; M['roof'] = M['boards']; M['stave'] = M['plank']
MR = dict(M, wood=beam); slab(X0, X1, -W, W, 0, M['boards']); rafters(X0, X1, MR, W=W, z0=EAVE, z1=RIDGE, n=6)
for s in (-1, 1): wall('y', s * W, X0, X1, 0, EAVE, M['brick'], face=-s)
wall('x', X0, -W, W, 0, EAVE, M['brick'], [(-HF, HF, -1, TOP)], face=1); wall('x', X1, -W, W, 0, EAVE, M['brick'], [(-HF, HF, -1, TOP)], face=-1); gable(X0, M, 1, W=W, z0=EAVE, z1=RIDGE, mat='plank'); gable(X1, M, -1, W=W, z0=EAVE, z1=RIDGE, mat='plank')
# timber frame, skirting and wall plates
for s in (-1, 1):
    beam3('pl', (X0, s * (W - .06), EAVE - .07), (X1, s * (W - .06), EAVE - .07), .12, .14, beam, bevel=.008); box('sk', (X1 - X0, .028, .16), ((X0 + X1) / 2, s * (W - .014), .08), wood, bevel=.005, grain=False)
    for x in ((-11.12, -7.90, -4.28) if s > 0 else (-11.12, -9.25, -6.15, -4.28)): box('ps', (.15, .085, EAVE - .14), (x, s * (W - .0425), (EAVE - .14) / 2), beam, bevel=.008, grain=False)
for x, f in ((X0, 1), (X1, -1)):
    box('te', (.12, 2 * W - .24, .14), (x + f * .06, 0, EAVE - .0701), beam, bevel=.008, grain=False)
    for s in (-1, 1): a = (HF + .11, W); box('sk', (.028, a[1] - a[0], .16), (x + f * .014, s * (a[0] + a[1]) / 2, .08), wood, bevel=.005, grain=False)
for x in (-9.25, -6.15): beam3('ti', (x, -W + .02, EAVE + .02), (x, W - .02, EAVE + .02), .11, .15, beam, bevel=.008)
# the way in from behind the coats
for s in (-1, 1): wall('y', s * HF, X1, XE, 0, TOP, M['brick'], face=-s); box('jb', (.050, .115, TOP + .115), (X1 - .010, s * (HF + .0575), (TOP + .115) / 2), beam, bevel=.006, grain=False)
box('jh', (.050, 2 * HF, .115), (X1 - .010, 0, TOP + .0575), beam, bevel=.006, grain=False); slab(X1, XE, -HF, HF, TOP, wood, up=False); slab(X1, XE, -HF, HF, 0, M['boards'])
# the way out, behind two pairs of shelves
DP = .300; XB = -11.235; box('kh', (.026, 2 * HF + .24, .10), (X0 - .002, 0, TOP + .050), beam, bevel=.004, grain=False); slab(XW, X0, -HF - .02, HF + .02, TOP, wood, up=False); slab(XW, X0, -1.80, 1.80, 0, M['boards'])
for s in (-1, 1): box('kj', (.045, .120, TOP), (X0 - .0125, s * (HF + .060), TOP / 2), beam, bevel=.003, grain=False); [q.__setitem__('nobake', 1) for q in (wall('x', XB - DP - .006, *sorted((s * HF, s * 1.80)), 0, TOP + .03, M['black'], face=1), wall('y', s * 1.80, XB - DP - .006, XB + .004, 0, TOP + .03, M['black'], face=-s), slab(XB - DP - .006, XB + .004, *sorted((s * HF, s * 1.80)), TOP + .029, M['black'], up=False))]
rack(.0005, .930, X0 + .0215, M, 1, .285, TOP + .09, 5, 3, name='shelfN', kind='move'); rack(-.930, -.0005, X0 + .0215, M, 1, .285, TOP + .09, 5, 4, name='shelfS', kind='move')
for n, a, b, sd in (('backN', .0205, .880, 5), ('backS', -.880, .0195, 6)): rack(a, b, XB - DP, M, 1, DP - .004, TOP - .006, 5, sd, name=n, kind='move', z0=.002)
box('rl', (.05, 3.72, .030), (X0 + .340, 0, .0155), gold, bevel=.006, grain=False)      # the rail they run on
box('sb', (.030, 2.50, .40), (X0 + .016, 0, 3.00), wood, bevel=.006, grain=False); plane('sg', 2.42, 2.42 * 320 / 2048 * .98, (X0 + .0330, 0, 3.00), M['signs'], rot=(0, 0, 90), uv=(.001, .502, .999, .998)); roundel(X0 + .016, 0, 3.58, .25, M, 1, 'dead'); roundel(X1 - .016, 0, 3.35, .34, M, -1, 'dead'); box('sb', (.030, 1.50, .26), (X1 - .016, 0, 2.80), wood, bevel=.006, grain=False); plane('sg', 1.44, 1.44 * 320 / 2048, (X1 - .0330, 0, 2.80), M['signs'], rot=(0, 0, -90), uv=(.001, .002, .999, .498))
# shelves that stay put, in the corners and high on the walls
for q in (-1, 1): rack(*sorted((q * 1.90, q * 2.795)), X0, M, 1, .30, 2.30, 5, 20 + q)
def high(x0, x1, y, z, seed, per=.165, face=-1):
    """A board on brackets with a row of lanterns on it, along a side wall."""
    q = random.Random(seed); box('hs', (x1 - x0, .22, .028), ((x0 + x1) / 2, y + face * .11, z - .014), oak, bevel=.004); n = int((x1 - x0) / per)
    for x in (x0 + .12, x1 - .12): extrude('hb', [(0, 0), (.19, 0), (.17, -.025), (.05, -.06), (.02, -.14), (0, -.15)], .026, (x, y, z - .0285), wood, rot=(90, 0, -90 if face < 0 else 90), bevel=.003)
    for i in range(n): lantern(x0 + (x1 - x0) * (i + .5) / n, y + face * (.115 + q.uniform(-.015, .015)), z + .0006, M, q.randrange(6), q.uniform(.92, 1.08), q.uniform(0, 60))
high(-10.30, -8.10, W, 1.62, 31); high(-10.30, -8.10, W, 2.06, 32); high(-5.98, -4.50, -W, 1.66, 33, face=1); high(-5.98, -4.50, -W, 2.10, 34, face=1); high(-10.16, -9.42, -W, 1.66, 35, face=1); high(-10.16, -9.42, -W, 2.10, 36, face=1)
# hundreds more hung in the roof, well over anybody's head
sl = (RIDGE - EAVE) / W; n = 0; q = random.Random(77)
for y in (-2.05, -1.38, -.70, 0, .70, 1.38, 2.05):
    top = RIDGE - abs(y) * sl; ln = max(top - .20, 0); cyl('ln', .006, X1 - X0, ((X0 + X1) / 2, y, ln), iron, seg=6, rot=(0, 90, 0)); m = 24
    for i in range(m):
        x = X0 + .28 + (X1 - X0 - .56) * (i + .5 * (n % 2)) / (m - .5) + q.uniform(-.03, .03); s = q.uniform(.95, 1.35); lo = 2.34; hang = max(.03, min(q.choice((.04, .10, .18, .30, .46, .62, .80)), ln - lo - .30 * s)); z = ln - hang - .290 * s
        if any(abs(x - b) < .17 for b in (-9.25, -6.15)) and z < EAVE + .13: continue
        if x < X0 + .55 and abs(y) < 1.4 and z < 3.9: continue
        if x > X1 - .55 and abs(y) < .9 and z < 3.75: continue
        lantern(x, y, z, M, q.randrange(6), s, q.uniform(0, 60), hang=hang)
    n += 1
# the three jobs
empty('dancers', (-6.30, W - .0250, 1.655), (0, 0, 0)); empty('lamps', (-7.70, -W + .0250, 1.655), (0, 0, 180)); empty('steps', (X1 - .0250, 1.95, 1.62), (0, 0, -90))
tx, ty, tz = -9.20, 2.385, .74; box('tt', (1.64, .94, .040), (tx, ty, tz - .020), oak, bevel=.010); box('ta', (1.48, .80, .085), (tx, ty, tz - .0825), wood, bevel=.005, grain=False); [box('tl', (.075, .075, tz - .04), (tx + a * .72, ty + b * .38, (tz - .04) / 2), wood, bevel=.006, grain=False) for a in (-1, 1) for b in (-1, 1)]; [box('ts', (1.36, .04, .05), (tx, ty + b * .38, .16), wood, bevel=.004, grain=False) for b in (-1, 1)]; empty('cab', (tx, ty, tz + .0004), (0, 0, 0))
# south-east: a workbench, half a street lamp, and the sergeant
bx, by, bz = -4.80, -2.20, .80; box('bt', (1.02, 1.16, .055), (bx + .07, by - .08, bz - .0275), oak, bevel=.008); [box('bl', (.085, .085, bz - .055), (bx + .07 + a * .43, by - .08 + b * .50, (bz - .055) / 2), wood, bevel=.006, grain=False) for a in (-1, 1) for b in (-1, 1)]; box('bs', (.90, 1.04, .030), (bx + .07, by - .08, .24), oak, bevel=.004)
gaslamp(-4.52, -2.44, bz + .0004, M, 'milk', .92, rot=12); oilcan(-4.50, -1.82, bz + .0004, M, 130, .95); oilcan(-4.92, -2.55, bz + .0004, M, 20, .75, 'red'); empty('guide', (-5.00, -1.98, bz + .0006), (0, 0, -42)); [lantern(-5.02 + .20 * i, -2.60 - .0 * i, .2553, M, i * 2 + 1, 1.15, 10 * i) for i in range(4)]; [lantern(-5.00 + .24 * i, -2.05, .2553, M, i * 3, 1.25, 22 * i) for i in range(3)]
# south-west: poles, and the long ladder
ladder((-10.50, -2.20, 0), (-10.78, -2.20, 2.96), M, .44, 12)
bk = (-10.52, -1.78); lathe('bk', [(0, .012), (.165, .012), (.175, 0), (.185, .02), (.200, .46), (.212, .48), (.204, .49), (.190, .46), (.172, .05), (0, .05)], (*bk, 0), M['teal'], seg=28); [lathe('bh', [(.1795 + .0225 * t, z), (.1840 + .0225 * t, z + .002), (.1862 + .0225 * t, z + .026), (.1815 + .0225 * t, z + .028)], (*bk, 0), gold, seg=28) for z, t in ((.12, .22), (.36, .74))]
for i in range(7): a = i * .9 + .3; pole((bk[0] + .07 * math.cos(a), bk[1] + .07 * math.sin(a), .051), (bk[0] + .165 * math.cos(a) - .05, bk[1] + .165 * math.sin(a), 1.92 + .12 * (i % 3)), M)
# a few crates, a coil of rope, and the bell that says it's time to go out
for x, y, z, r, s in ((-8.62, -2.58, 0, 4, .48), (-8.06, -2.60, 0, -6, .42), (-7.40, 2.58, 0, 5, .46), (-6.84, 2.60, 0, -8, .40)):
    w, d, h = s * 1.05, s * .92, s * .74; O = [box('cr', (w, d, .018), (0, 0, .010), M['plank'], bevel=0, grain=False)]
    for k in range(4):
        zz = h / 4 * (k + .5); O += [box('cr', (w, .018, h / 4 - .010), (0, b * (d / 2 - .009), zz), M['plank'], bevel=.003, grain=False) for b in (-1, 1)] + [box('cr', (.018, d - .038, h / 4 - .010), (b * (w / 2 - .009), 0, zz), M['plank'], bevel=.003, grain=False) for b in (-1, 1)]
    O += [box('cp', (.030, .030, h), (a * (w / 2 - .034), b * (d / 2 - .034), h / 2), M['oak'], bevel=.003, grain=False) for a in (-1, 1) for b in (-1, 1)]
    nx, ny = max(2, int((w - .10) / .165)), max(2, int((d - .10) / .165)); [O.extend(lantern((i - (nx - 1) / 2) * (w - .10) / nx, (j - (ny - 1) / 2) * (d - .10) / ny, h - .17, M, (i * 2 + j * 3 + int(s * 100)) % 6, .92, 25 * i)) for i in range(nx) for j in range(ny)]; O.append(box('cf', (w - .05, d - .05, .012), (0, 0, h - .178), M['rope'], bevel=0, grain=False)); place('crate', O, x, y, z, r)
for k in range(4): tube('rp', [(-5.62 + (.20 - .012 * k) * math.cos(t), 2.52 + (.20 - .012 * k) * math.sin(t), .019 + .034 * k) for t in np.linspace(0, 2 * math.pi, 29)[:-1]], .0175, M['rope'], seg=1, cyclic=True)
lathe('bl', [(0, .30), (.030, .298), (.060, .275), (.082, .20), (.095, .10), (.140, .020), (.150, 0), (.138, 0), (.085, .10), (.070, .20), (0, .262)], (-4.62, .0 + 2.62, 1.0 + 1.06), gold, seg=34); box('bm', (.40, .05, .06), (X1 - .20, 2.62, 2.40), beam, bevel=.005, grain=False); cyl('bn', .010, .030, (-4.62, 2.62, 2.363), iron, seg=10); cyl('bo', .006, .72, (-4.62, 2.62, 1.72), M['rope'], seg=6); sphere('bp', .022, (-4.62, 2.62, 1.36), M['red'], seg=12)
empty('spawn', (-4.9, 0, 0), (0, 0, 90))
# light: a warm pool in the middle, and every colour there is round the edges
C = dict(r=(1, .24, .15), a=(1, .58, .20), g=(.35, 1, .45), b=(.30, .48, 1), p=(.72, .34, 1), w=(1, .78, .50))
for x, y, z, c, p in ((-10.1, .9, 3.0, 'a', 15), (-10.1, -.9, 3.0, 'b', 13), (-7.7, 1.2, 3.1, 'w', 17), (-7.7, -1.2, 3.1, 'w', 17), (-5.2, .9, 3.0, 'r', 12), (-5.2, -.9, 3.0, 'a', 15), (-8.9, 0, 3.4, 'p', 10), (-6.5, 0, 3.4, 'g', 7), (-10.6, .5, 1.3, 'a', 6), (-10.6, -.5, 1.3, 'r', 5), (-9.2, 2.35, 1.85, 'a', 4), (-5.2, -2.35, 1.9, 'a', 4), (-4.7, 2.2, 2.2, 'w', 4), (-10.5, 2.3, 1.5, 'b', 4), (-10.3, -2.5, 1.5, 'g', 3)): lamp('POINT', (x, y, z), C[c], p, .16)
for x, y in ((-6.3, 1.25), (-7.7, -1.25)): lamp('AREA', (x, y, 2.50), (1, .84, .62), 16, 1.5, (-34 if y > 0 else 34, 0, 0), .4)
lamp('POINT', (-4.02, 0, 1.7), (1, .72, .42), 1.5, .1); lamp('POINT', (-9.2, 1.7, 2.2), (1, .84, .62), 7, .12)
finish_room('sleuth_loft', 2048, 192)
