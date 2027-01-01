"""Santa's Workshop, section 3: the barn, with a sleigh, eight stalls, and two great doors on the snow."""
from santa import *
random.seed(153); reset(); X0, X1, W, H, RIDGE_ = -18.8, -11.9, W3, 3.0, 4.72; M = mats(); wood, pale, gold, iron = M['wood'], M['pale'], M['gold'], M['iron']; BW, BH = .75, 2.30; DW, DH = 1.30, 2.90
SX = [-16.125 - .6575 * (i + .5) for i in range(4)]; S0, S1, SH = -16.125, -16.125 - .6575 * 4, 2.22
slab(X0 - .02, X1, -W, W, 0, M['floor']); planked('y', W, X0, X1, H, M, -1, gaps=((S1, S0, SH),), skip=((-16.1, -12.95),)); planked('y', -W, X0, X1, H, M, 1, gaps=((S1, S0, SH),), skip=((-15.75, -13.1),))
planked('x', X1, -W, W, H, M, -1, gaps=((-BW, BW, BH),)); planked('x', X0, -W, W, H, M, 1, gaps=((-DW, DW, DH),)); wall('x', X0 - .16, -W - 1.2, W + 1.2, GROUND - .1, H + .2, M['barn'], [(-DW, DW, -2, DH)], face=-1)
gable(X1, M, -1, W, H, RIDGE_, 'barn'); gable(X0, M, 1, W, H, RIDGE_, 'barn'); rafters(X0, X1, M, W, H, RIDGE_, n=8, ties=(-13.42, -15.00, -16.55, -18.10)); mesh('gbo', [(X0 - .16, -W - 1.2, H + .2), (X0 - .16, W + 1.2, H + .2), (X0 - .16, 0, RIDGE_ + .3)], [(2, 1, 0)], M['barn'])
# the stalls, four a side, with a beam over them and a post between each
for i, x in enumerate(SX): stall(x, 1, .6575 - .07, i, M, seed=i); stall(x, -1, .6575 - .07, i + 4, M, seed=i + 9)
for s in (-1, 1):
    for i in range(5): x = S0 - .6575 * i; box('pt', (.095, .125, SH), (x, s * (W - .012), SH / 2), wood, bevel=.010); [wall('y', s * (W + .002), min(x, x + e * .036), max(x, x + e * .036), 0, SH, M['barn'], face=-s) for e in (-1, 1)]
    box('lt', (S0 - S1 + .16, .14, .19), ((S0 + S1) / 2, s * (W - .020), SH + .065), wood, bevel=.012); fairy([(S0, s * (W - .11), SH + .05), ((S0 + S1) / 2, s * (W - .11), SH + .05), (S1, s * (W - .11), SH + .05)], M, sag=.09, seed=6 + s)
# west: two great doors that open on the snow
box('dl', (.30, 2 * DW + .46, .22), (X0 - .05, 0, DH + .11), wood, bevel=.014); [box('dp', (.28, .17, DH), (X0 - .05, s * (DW + .085), DH / 2), wood, bevel=.012) for s in (-1, 1)]; slab(X0 - 1.05, X0 - .01, -DW - .45, DW + .45, -.012, M['stone']); wall('x', X0 - 1.05, -DW - .45, DW + .45, GROUND - .1, -.012, M['stone'], face=-1); [wall('y', s * (DW + .45), X0 - 1.05, X0 - .16, GROUND - .1, -.012, M['stone'], face=s) for s in (-1, 1)]
for nme, s in (('doorN', 1), ('doorS', -1)):
    a, b = .006, DW - .004; D = []; n = 6; xf = X0 - .17; z0, z1 = .012, DH - .012; w = (b - a) / n; D += [box('gd', (.050, w - .004, z1 - z0), (xf, s * (a + w * (i + .5)), (z0 + z1) / 2), M['redbarn'], 'move', bevel=.005, grain=False) for i in range(n)]
    for e in (-1, 1):
        x = xf + e * .036; D += [box('gr', (.022, b - a - .01, .14), (x, s * (a + b) / 2, z), M['cream'], 'move', bevel=.005, grain=False) for z in (z0 + .09, 1.36, z1 - .09)] + [box('gr', (.022, .13, z1 - z0 - .02), (x, s * y, (z0 + z1) / 2), M['cream'], 'move', bevel=.005, grain=False) for y in (a + .07, b - .07)]
        for z_, zz in ((z0 + .16, 1.29), (1.43, z1 - .16)): D += [beam3('gx', (x, s * (a + .14), z_), (x, s * (b - .14), zz), .020, .11, M['cream'], 'move', up=(1, 0, 0), bevel=.004), beam3('gx', (x - e * .003, s * (a + .14), zz), (x - e * .003, s * (b - .14), z_), .020, .11, M['cream'], 'move', up=(1, 0, 0), bevel=.004)]
    for z in (.42, 2.48): D.append(box('gh', (.012, .62, .055), (xf + .052, s * (b - .31), z), iron, 'move', bevel=.003, grain=False)); D += [sphere('gn', .013, (xf + .059, s * (b - .07 - .17 * i), z), iron, 'move', seg=8) for i in range(4)]
    D.append(lathe('gk', [(.075 + .011 * math.cos(t), .011 * math.sin(t)) for t in [j * math.pi / 4 for j in range(9)]], (xf + .062, s * .20, 1.18), iron, 'move', seg=22, rot=(0, 90, 0))); o = join(nme, D, 'move', (xf - .025, s * DW, 0)); o['ghost'] = 1
heavens('barn', 92, 268, -34, 56, px=4096, n=52, m=22); apron(); woods(((-27.5, 5.6, 3.3), (-29.5, -6.4, 3.9), (-25.6, 8.6, 2.7), (-26.2, -8.8, 3.1), (-30.6, 3.6, 2.5), (-31.0, -3.9, 2.7), (-29.0, 9.8, 4.2), (-23.6, -10.6, 3.5), (-22.8, 10.8, 3.6))); empty('yard', (-21.4, 0, GROUND), (0, 0, 0))
# the sleigh
sleigh(-16.75, M); empty('seat', (-16.75 + .02, 0, .768), (0, 0, 0))
# north: the clocks. south: the quilt, over a low bench of boots and brushes
board('y', W, -14.52, 1.60, 3.00, 1.38, M, -1); empty('clocks', (-14.52, W - .0625, 1.60)); empty('quilt', (-14.42, -W + .060, 1.52), (0, 0, 180))
box('qb', (2.36, .30, .050), (-14.42, -W + .15, .44), pale, bevel=.010); [box('ql', (.055, .26, .415), (-14.42 + a, -W + .15, .2075), wood, bevel=.006) for a in (-1.06, 0, 1.06)]
def boots(x, y, z, M, rot, s=1.0):
    O = []
    for q in (-1, 1): O += [taper('bo', [(q * .062, 0, .02), (q * .062, 0, .12), (q * .062, .006, .27)], [(.044, .050), (.042, .046), (.052, .056)], M['black'], seg=14), taper('bf', [(q * .062, .035, .035), (q * .064, -.05, .034), (q * .068, -.13, .030)], [(.044, .034), (.046, .034), (.030, .020)], M['black'], seg=14), lathe('bt', [(.048, .25), (.066, .254), (.066, .292), (.048, .296)], (q * .062, .004, 0), M['fluff'], seg=18), box('bs', (.092, .22, .016), (q * .064, -.040, .008), M['leather'], bevel=.005, grain=False)]
    return place('boots', O, x, y, z, rot, s)
boots(-15.20, -W + .17, .4655, M, 172, 1.0); mug(-14.62, -W + .14, .4655, M, 'green', 60); sleighbells([(-13.72, -W + .28, .40), (-13.36, -W + .28, .40)], M, 7, .09); cyl('pl', .11, .012, (-14.30, -W + .15, .471), M['white'], seg=28); [carrot(-14.36 + .05 * i, -W + .10 + .010 * i, .497, M, 190 + i * 9, 88, .9) for i in range(3)]; present(-13.62, -W + .15, .4655, .22, .18, .14, 12, 1, M, 'red')
# the middle: the map table
TX = -13.90; box('tt', (1.22, 1.96, .050), (TX, 0, .715), pale, bevel=.012); box('ta', (1.06, 1.80, .10), (TX, 0, .64), wood, bevel=.004); [box('tl', (.085, .085, .69), (TX + a * .48, b * .85, .345), wood, bevel=.010) for a in (-1, 1) for b in (-1, 1)]; [box('ts', (.045, 1.62, .06), (TX + a * .48, 0, .20), wood, bevel=.006) for a in (-1, 1)]; empty('round', (TX, 0, .7405), (0, 0, 90))
# east: the way in, the jobs, a hay loft with a ladder up to it, bales, and a little table with a present on it
for s in (-1, 1): box('ja', (.045, .11, BH + .02), (X1 - .0225, s * (BW + .055), (BH + .02) / 2), wood, bevel=.008)
box('ja', (.055, 2 * BW + .30, .14), (X1 - .0275, 0, BH + .07), wood, bevel=.010); empty('steps', (X1 - .030, 1.56, 1.55), (0, 0, -90)); wreath('x', X1, -1.50, 1.86, .24, M, -1)
LZ = 2.60; box('lf', (1.42, 2 * W - .02, .055), (X1 - .71, 0, LZ), M['plank'], bevel=.004); box('lb', (.12, 2 * W - .02, .17), (X1 - 1.38, 0, LZ - .095), wood, bevel=.010); [box('lj', (1.28, .09, .10), (X1 - .68, y, LZ - .077), wood, bevel=.006) for y in (-1.95, -1.12, 1.12, 1.95)]
for i, (x, y, z, r) in enumerate(((-12.42, -2.05, 0, 4), (-12.40, -1.02, 0, -6), (-12.44, .10, 0, 92), (-12.40, 1.05, 0, 3), (-12.42, 2.10, 0, -5), (-12.36, -1.55, .381, 12), (-12.38, .62, .381, -9), (-12.34, 1.70, .381, 5))): bale(x, y, LZ + .028 + z, r, M, seed=i)
q_ = random.Random(6)
for i in range(70): y = q_.uniform(-2.8, 2.8); cyl('hs', .0032, q_.uniform(.14, .30), (X1 - 1.45 + q_.uniform(-.012, .02), y, LZ + .02 - q_.uniform(0, .09)), M['straw'], seg=4, rot=(q_.uniform(-35, 35), q_.uniform(-25, 25), 0))
LX = -12.94
for e in (-1, 1): box('ls', (.045, .065, 3.06), (LX + e * .19, -W + .115, 1.53), pale, bevel=.007)
for i in range(10): cyl('lr', .0165, .37, (LX, -W + .115, .26 + i * .285), wood, seg=12, rot=(0, 90, 0))
for e in (-1, 1): box('lk', (.045, .085, .05), (LX + e * .19, -W + .0425, 2.05), iron, bevel=.004, grain=False)
GX, GY = -12.33, -2.56; cyl('gt', .23, .030, (GX, GY, .735), pale, seg=34, bevel=.006); lathe('gp', [(0, 0), (.19, 0), (.17, .025), (.045, .055), (.034, .14), (.055, .30), (.034, .46), (.045, .66), (.12, .715), (0, .715)], (GX, GY, 0), wood, seg=24); empty('gift', (GX + .03, GY + .01, .7505), (0, 0, 20)); empty('giftcard', (GX - .01, GY + .175, .815), (0, 0, 180 - 62))
bale(-12.40, 2.52, 0, -4, M, seed=11); bale(-12.44, 2.55, .381, 7, M, .86, seed=12); empty('guide', (-12.44, 2.50, .763), (0, 0, 32))
# odds and ends: carrots, a bucket, sacks, harness on the posts, scattered straw
b_ = model('wooden_bucket_01', (-15.86, -2.68, 0), 20, 1.0, budget=2600); [carrot(-15.86 + .07 * math.cos(a), -2.68 + .07 * math.sin(a), .25, M, a * 57 + 90, 155, 1.0) for a in (0, 1.3, 2.5, 3.8, 5.0)]; mailsack(-15.94, 2.66, M, .56, .23, 21, 0)
for s in (-1, 1): sleighbells([(S0 + .0, s * (W - .15), 1.92), (S0 - .0, s * (W - .15), 1.52)], M, 6, .0); sphere('sk', .018, (S0, s * (W - .10), 1.93), iron, seg=10, scale=(1, 1.8, 1))
O = [cyl('st', .0026, q_.uniform(.10, .22), (q_.uniform(X0 + .2, X1 - .5), q_.choice((-1, 1)) * q_.uniform(.95, 2.7), .0042), M['straw'], seg=4, rot=(90, 0, q_.uniform(0, 180))) for _ in range(150)]; join('strewn', O, 'static')
fairy([(X1 - .06, W - .10, H - .10), (-13.42, W - .10, H - .10), (-15.0, W - .10, H - .10), (S0, W - .10, H - .10)], M, seed=11, sag=.12); fairy([(-13.42, -W + .10, H - .10), (-15.0, -W + .10, H - .10), (S0, -W + .10, H - .10)], M, seed=12, sag=.12); garland([(X0 + .10, -DW - .06, DH + .12), (X0 + .10, 0, DH + .12), (X0 + .10, DW + .06, DH + .12)], M, .085, sag=.16, seed=31, step=.056)
for x, y in ((-13.42, 0), (-15.0, 1.55), (-16.55, -1.55), (-18.10, 1.62)): lantern(x, y, H + .01, M, .42, 42 if y == 0 else 26)
lamp('AREA', (-14.5, 1.55, H - .12), (1, .82, .58), 32, .7, (-32, 0, 0), .5); lamp('AREA', (-14.4, -1.55, H - .12), (1, .82, .58), 32, .7, (32, 0, 0), .5); lamp('POINT', (-12.5, 1.6, 2.15), (1, .80, .52), 11, .15); lamp('POINT', (-12.5, -1.6, 2.15), (1, .80, .52), 11, .15); [lamp('POINT', (x, s * (W + .45), 2.05), (1, .76, .44), 2.4, .06) for x in SX for s in (-1, 1)]; lamp('AREA', (-17.5, 0, 4.2), (.55, .68, 1), 9, 1.2); lamp('AREA', (-13.6, 0, 4.3), (1, .80, .55), 14, 1.2)
finish_room('santa_barn', 2048, 192)
