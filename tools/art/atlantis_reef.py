"""Lost City of Atlantis, section 2: a glass corridor through the reef, with a waterfall where the next door should be."""
from atlantis import *; from atlantis import _finish
random.seed(172); reset(); X0, X1, W = -11.2, -4.2, 2.6; M = mats(); marble, gold, bronze, verd = M['marble'], M['gold'], M['bronze'], M['verd']; Z0, Z1, RZ = .78, 2.34, 1.12; AW_, AT = .86, 2.40; DW_, DT = .70, 2.34
plane('flr', X1 - X0, 2 * W, ((X0 + X1) / 2, 0, 0), M['floor_reef'], rot=(-90, 0, 0))
def endwall(x, face, w, top, d=.02):
    n = 30; A = arch(w, top); o = [(-W, 0), *[(p[0], p[1]) for p in A[::-1]], (W, 0), (W, Z1)] + [(W * math.cos(math.pi * i / n), Z1 + RZ * math.sin(math.pi * i / n)) for i in range(1, n)] + [(-W, Z1)]; extrude('ew', o, d, (x - face * d / 2, 0, 0), marble, rot=(90, 0, 90), smooth=30)
endwall(X1, -1, AW_, AT); endwall(X0, 1, DW_, DT, .12)
for q in (-1, 1):          # low walls, with the glass standing on them
    box('lw', (X1 - X0, .22, Z0 - .05), ((X0 + X1) / 2, q * (W + .11), (Z0 - .05) / 2), marble, bevel=0, grain=False); dado('y', q * W, X0, X1, M, -q, h=.50, step=.875); border('y', q * W, X0, X1, .645, .16, M, -q); box('lc', (X1 - X0, .30, .055), ((X0 + X1) / 2, q * (W + .07), Z0 - .0270), marble, bevel=.014, grain=False); box('lr', (X1 - X0, .085, .040), ((X0 + X1) / 2, q * (W - .022), Z0 + .020), verd, bevel=.008, grain=False); box('ls', (X1 - X0, .07, .085), ((X0 + X1) / 2, q * (W - .040), Z1), verd, bevel=.010, grain=False)
N_ = 7
for i in range(N_ + 1): x = X0 + .045 + (X1 - X0 - .09) * i / N_; hoop(x, W, Z0, Z1, RZ, M)
for t in (28, 59, 90, 121, 152): a = rad(t); y, z = (W - .04) * math.cos(a), Z1 + (RZ - .04) * math.sin(a); box('pu', (X1 - X0, .045, .055), ((X0 + X1) / 2, y, z), verd, bevel=.007, rot=(t - 90 if t != 90 else 0, 0, 0), grain=False)
for i in range(N_ + 1):
    for q in (-1, 1): x = X0 + .045 + (X1 - X0 - .09) * i / N_; sphere('hs', .028, (x, q * (W - .088), Z1), gold, seg=12)
for x, s, w, t in ((X1, -1, AW_, AT), (X0, 1, DW_, DT)): archtrim(x, s, w, t, marble, .15, .050); archtrim(x, s, w + .15, t + .15, gold, .020, .036); [box('pl', (.078, .19, .22), (x + s * .039, q * (w + .077), .11), marble, bevel=.008, grain=False) for q in (-1, 1)]
fan('key', (X1 - .045, 0, AT + .02), .20, gold, (0, 0, -90), 62, 9, .03, m=6)
# ---- the way on. Water pours from a bronze shell over two doors, and runs away through a grating
fan('spout', (X0 + .020, 0, 2.60), .62, M['pearl'], (0, 0, 90), 72, 11, .10, edge=gold, m=10); box('sp', (.170, 1.60, .060), (X0 + .085, 0, 2.630), bronze, bevel=.014, grain=False); box('sq', (.030, 1.66, .100), (X0 + .172, 0, 2.648), bronze, bevel=.010, grain=False); [sphere('sb', .050, (X0 + .150, q * .83, 2.640), gold, seg=16) for q in (-1, 1)]; empty('fall', (X0 + .120, 0, .010), (0, 0, 90))
box('gr', (.240, 1.64, .010), (X0 + .140, 0, .005), M['black'], bevel=0, grain=False); box('gf', (.016, 1.68, .014), (X0 + .254, 0, .007), bronze, bevel=.003, grain=False); [box('gb', (.236, .016, .0135), (X0 + .140, -.80 + k * .05, .00675), bronze, bevel=.002, grain=False) for k in range(33)]
SX = X0 - .19
for i, q in ((0, 1), (1, -1)):          # the doors: leaf0 goes to +y, leaf1 to -y
    O = [box('lf', (.050, .806, DT + .05), (SX, q * .4035, (DT + .05) / 2 + .004), verd, 'move', bevel=.006, grain=False)]; r = .60; n = 26; c = (SX + .0262, 0, 1.30)
    for rr, dd, mm in ((r + .045, .0262, gold), (r, .0284, M['canopy'])): v = [(SX + dd, q * .0035, 1.30)] + [(SX + dd, q * max(.0035, rr * math.sin(math.pi * k / n)), 1.30 + rr * math.cos(math.pi * k / n)) for k in range(n + 1)]; O.append(sheet('lm', v, [(0, k + 1, k + 2)[::-q] for k in range(n)], [(.5 + .5 * (p[1]) / rr, .5 + .5 * (p[2] - 1.30) / rr) for p in v], mm)); O[-1]['kind'] = 'move'
    O += [box('lb', (.018, .70, .05), (SX + .030, q * .42, z), gold, 'move', bevel=.005, grain=False) for z in (.20, .30, 2.20)] + [sphere('ln', .020, (SX + .034, q * (.10 + .135 * k), .25), gold, 'move', seg=10) for k in range(6)]; join(f'leaf{i}', O, 'move', (SX, q * .4, 0))
for y in (-1.68, 1.68): box('sl', (.16, .06, 2.70), (SX, y, 1.30), M['black'], bevel=0, grain=False)
box('sl', (.16, 3.4, .06), (SX, 0, 2.52), M['black'], bevel=0, grain=False); wall('x', X0 - .1215, -1.66, 1.66, DT + .002, 2.50, M['black'], face=-1); [wall('x', X0 - .1215, *q, 0, DT + .002, M['black'], face=-1) for q in ((-1.66, -DW_ - .01), (DW_ + .01, 1.66))]; archwall(X0 - .26, 1, 1.66, 2.50, M['black'], DW_, DT, d=.02)
box('st', (.16, 2 * DW_ + .30, .05), (SX, 0, -.027), bronze, bevel=0, grain=False); slab(X0 - .115, X0, -DW_, DW_, 0, marble); slab(X0 - .70, X0 - .265, -DW_, DW_, 0, marble); tunnel(X0 - .70, X0 - .28, DW_, DT, marble)
# ---- the map of islands, and the oyster's stone
marbletable(-6.60, 2.05, 1.60, .92, .76, M); empty('atoll', (-6.60, 2.05, .7605)); OX, OY = -9.20, 2.36
box('os', (1.80, .15, 2.34), (OX, OY, 1.17), M['sea'], bevel=.020, grain=False); box('ot', (1.90, .21, .07), (OX, OY, 2.370), marble, bevel=.016, grain=False); box('ob', (1.94, .26, .13), (OX, OY, .065), marble, bevel=.016, grain=False); fan('oc', (OX, OY - .02, 2.400), .34, gold, (0, 0, 0), 68, 9, .05, m=7)
box('bb', (1.70, .024, 1.70), (OX, OY - .087, 1.44), marble, bevel=.006, grain=False); [box('be', (1.74, .040, .028), (OX, OY - .095, 1.44 + q * .855), gold, bevel=.007, grain=False) for q in (-1, 1)]; [box('be', (.028, .039, 1.70), (OX + q * .857, OY - .0945, 1.44), gold, bevel=.007, grain=False) for q in (-1, 1)]; empty('oysters', (OX, OY - .0995, 1.44))
# ---- the turtles' rock pool
TX, TY, TW, TD, TH = -8.10, -2.03, .88, .50, .58; RR = lambda a, b, r=.20, n=8: [(sx * (a - r) + r * math.cos(t), sy * (b - r) + r * math.sin(t)) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for t in [rad(t0 + 90 * k / n) for k in range(n + 1)]]
extrude('tb', RR(TW, TD), .05, (TX, TY, .025), marble, bevel=.008); extrude('tb', RR(TW - .04, TD - .04), TH - .10, (TX, TY, .05 + (TH - .10) / 2), M['sea'], smooth=40); extrude('tr', RR(TW + .01, TD + .01), .055, (TX, TY, TH - .0275), marble, holes=[RR(TW - .09, TD - .09, .15)], bevel=.012); O = RR(TW - .095, TD - .095, .15); backcloth('tidepool', [(TX + p, TY + q, TH - .020) for p, q in O], [tuple(range(len(O)))], [(.5 + p / 1.7, .5 + q / 1.7) for p, q in O], picture('atlwater', f'{G}/atl_water.jpg', 1))
for i, x in enumerate((.50, 0, -.50)):          # left, middle, right as you face them
    for k, (r, z) in enumerate(((.205, TH + .03), (.175, TH + .095), (.160, TH + .150))): boulder(TX + x + .008 * k, TY - .006 * k, z, r, M, seed=11 + i * 5 + k, sq=.30, n=22)
    lathe('pt', [(0, 0), (.158, 0), (.150, .016), (0, .018)], (TX + x, TY, .796), M['rock'], seg=24, smooth=50); empty(f'rock{i}', (TX + x, TY, .8145), (0, 0, 180)); branch(TX + x + .15, TY - .20, TH - .02, .17, M, ('coral', 'ochre', 'pink')[i], 20 + i, n=2, depth=2); anemone(TX + x - .20, TY - .22, TH - .03, .055, M, ('pink', 'plum', 'coral')[i], 'cream', 16, 3 + i, .07)
FX, FY = TX - .50 - .105, TY - .105; cyl('fp', .008, .46, (FX, FY, 1.03), gold, seg=10); sphere('fn', .018, (FX, FY, 1.265), gold, seg=12); v = [(FX + .008 + .26 * k / 8, FY + .016 * math.sin(k * .9) * k / 8, z) for z in (1.08, 1.245) for k in range(9)]; v = [(FX - (p[0] - FX), p[1], p[2]) for p in v]; F = grid(8, 1); mesh('fl', v, F + [q[::-1] for q in F], M['coral'])
SGX = TX; [cyl('sg', .022, 1.20, (SGX + q * .50, TY - .46, 1.00), verd, seg=14) for q in (-1, 1)]; [sphere('sn', .036, (SGX + q * .50, TY - .46, 1.615), gold, seg=14) for q in (-1, 1)]; box('sb', (1.10, .022, .50), (SGX, TY - .446, 1.33), marble, bevel=.005, grain=False); empty('turtlesign', (SGX, TY - .4345, 1.33), (0, 0, 180))
# ---- the crab's rock, the notice, and things left lying about
GX, GY = -10.48, -1.98; boulder(GX, GY, .12, .32, M, seed=31, sq=1.1); boulder(GX + .03, GY, .50, .25, M, seed=33, sq=.8); lathe('gp', [(0, 0), (.20, 0), (.185, .018), (0, .02)], (GX, GY, .688), M['rock'], seg=24, smooth=50); empty('guide', (GX, GY, .709), (0, 0, 50)); anemone(GX + .22, GY - .28, .0, .10, M, 'pink', 'cream', 26, 5); branch(GX - .24, GY - .26, 0, .48, M, 'coral', 41); starfish(GX + .20, GY + .22, .004, .10, M, 'ochre', 14)
box('stb', (.020, 1.04, 1.24), (X0 + .010, 1.66, 1.56), marble, bevel=.005, grain=False); empty('steps', (X0 + .0205, 1.66, 1.56), (0, 0, 90))
clam(-5.30, -2.12, .01, .42, M, rot=150); jar(-4.62, 2.20, .78, M, 250); jar(-4.60, -2.24, .60, M, 100); jar(-6.20, -2.30, .44, M, 30); clam(-10.72, 2.14, .0, .26, M, rot=20, gape=40); model('treasure_chest', (-6.72, -2.22, 0), 184, .62, budget=7000); starfish(-5.78, -1.88, .004, .085, M, 'coral', 33)
# ---- the reef outside, in three pieces: between the two buildings, and past each of them
facade(X1 + .012, -1, M); facade(X0 - .012, 1, M); far = lambda x, y: math.hypot(max(0, abs(x + 7.7) - 3.5), max(0, abs(y) - W)); rise = lambda x, y: -.06 + .016 * max(0, abs(y) - 4) ** 1.5 + .010 * max(0, abs(x + 7.7) - 6) ** 1.4
def bed(x0, x1, s, n):
    from mathutils import noise as nz; ny = 40; v = []
    for j in range(ny + 1):
        y = s * (W + .18 + 21.5 * (j / ny) ** 1.7)
        for i in range(n + 1): x = x0 + (x1 - x0) * i / n; c = min(1, (abs(y) - W) / 2.0); v.append((x, y, rise(x, y) + c * (.24 * nz.noise(Vector((x * .5, y * .5, 4.0 + s))) + .10 * nz.noise(Vector((x * 1.7, y * 1.7, 2.0))) + .028 * math.sin(x * 5 + y * 2.2 + 3 * nz.noise(Vector((x * .8, y * .8, s)))))))
    return _finish(mesh('bed', v, grid(n, ny, s < 0), M['sand']), M['sand'], 'static', 0, 'box', 75)
R = random.Random(9); KW = ('kelp', 'olive'); CO = ('coral', 'ochre', 'pink', 'plum', 'teal', 'cream')
def grow(seed, pts, rocks, weed):
    for i, (x, y, s) in enumerate(pts): clump(x, y, rise(x, y) - .03, M, seed + i, s)
    for i, (x, y, s) in enumerate(rocks): z = rise(x, y) - .05; q = 1 if y < 0 else -1; boulder(x, y, z, s, M, seed=seed + 50 + i); braincoral(x + s * .3, y + .25 * s * q, z + s * .45, .32 * s, M, seed=i); branch(x - s * .3, y + .1 * s * q, z + s * .50, .75 * s, M, CO[(i + seed) % 6], seed + 60 + i, n=4); anemone(x + s * .05, y + .62 * s * q, z + s * .32, .16 * s, M, CO[(i + 2) % 6], 'cream', 22, i)
    for i, (x, y, h) in enumerate(weed): kelp(x, y, rise(x, y) - .05, h, M, KW[i % 3 == 0], seed + 80 + i, .15)
m0 = mark(); [bed(X0, X1, s, 30) for s in (-1, 1)]
grow(30, [(-5.1, 3.55, 1.0), (-6.6, 3.95, 1.25), (-8.1, 3.55, 1.0), (-9.6, 4.00, 1.3), (-10.7, 3.5, .9), (-5.6, 5.8, 1.7), (-8.6, 6.0, 1.8), (-4.9, -3.6, 1.1), (-6.3, -3.9, 1.25), (-7.8, -3.55, 1.0), (-9.3, -3.95, 1.3), (-10.6, -3.6, 1.0), (-6.9, -6.0, 1.7), (-9.9, -6.2, 1.8)],
    [(-7.3, 4.9, .8), (-10.3, 5.6, 1.1), (-5.0, 8.0, 1.4), (-7.6, 9.4, 1.7), (-10.2, 9.0, 1.6), (-5.4, -4.9, .8), (-8.6, -5.1, .9), (-5.2, -8.0, 1.5), (-8.2, -8.8, 1.7), (-10.8, -7.8, 1.2)], [(R.uniform(X0 + .3, X1 - .3), (1 if i % 2 else -1) * R.uniform(5.0, 11.0), R.uniform(2.8, 5.6)) for i in range(20)]); garden('garden', m0, far, halves=True)
for nm, a, b, cx in (('gardeneast', X1, 15.0, 1), ('gardenwest', -30.4, X0, -1)):
    m0 = mark(); [bed(a, b, s, 36) for s in (-1, 1)]; e = X1 if cx > 0 else X0; P = lambda lo, hi, u0, u1: [(e + cx * R.uniform(u0, u1), s * R.uniform(lo, hi)) for s in (-1, 1) for _ in range(3)]
    grow(70 + cx, [(x, y, R.uniform(1.3, 2.0)) for x, y in P(5.2, 9.0, .6, 7)], [(x, y, R.uniform(1.2, 2.4)) for x, y in P(6.0, 13, 1, 11)], [(x, y, R.uniform(3.2, 6.5)) for k in range(3) for x, y in P(5.5, 14, .6, 11)]); garden(nm, m0, far, halves=True)
panorama('reefsea', 'reefview', -7.7, 0, 27.0, 0, 360, -7.5, 18.5, 96)
n = 48; backcloth('seatop', [(-7.7 + 27.5 * math.cos(2 * math.pi * i / n), 27.5 * math.sin(2 * math.pi * i / n), 18.3) for i in range(n)], [tuple(range(n))[::-1]], [(.5 + .5 * math.cos(2 * math.pi * i / n), .5 + .5 * math.sin(2 * math.pi * i / n)) for i in range(n)], picture('atlsurface', f'{G}/atl_surface.jpg', 1))
# ---- light: bright and blue-green from above, warm little lamps inside
o = lamp('SUN', (0, 0, 9), (.66, .98, 1), 3.4, angle=5); aim(o, (.8, 1.2, 0)); lamp('AREA', (-7.7, 0, 8.6), (.56, .93, 1), 900, 7, (0, 0, 0), 20)
for x, s in ((-5.95, .8), (-9.45, .8)): jelly(x, 0, Z1 + RZ - .03, 2.78, M, s, 22)
lamp('AREA', (OX, OY - 1.25, 2.55), (1, .93, .82), 26, 1.5, (-38, 0, 0), .2); lamp('AREA', (-6.60, 1.0, 2.60), (1, .93, .82), 22, 1.4, (-26, 0, 0), .2); lamp('AREA', (TX, -1.0, 2.60), (1, .93, .82), 22, 1.5, (28, 0, 0), .2); lamp('AREA', (X0 + 1.2, 0, 2.62), (.86, .97, 1), 22, .2, (0, 42, 0), 2.0); lamp('AREA', (X0 - .50, 0, 2.20), (.66, .86, 1), 5, .8, (0, 0, 0), .3)
finish_room('atlantis_reef', 2048, 192)
