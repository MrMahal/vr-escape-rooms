"""Midnight Express, section 3: the engine's cab. The boiler end is to the west, the coal is behind you."""
from train import *
random.seed(83); reset(); M = mats(); M['shade'] = M['glow']; r = random.Random(8)
X0, X1 = -18.8, -11.9; DW, DH = .58, 2.06; WZ = (1.10, 1.92); WN, WS = [(-16.95, 1.30)], [(-16.95, 1.30)]
eng = flat('cabgreen', (.040, .175, .120), .30); cab = flat('cabcream', (.74, .67, .50), .34); shell(X0, X1, M, eng, cab, M['plank'], (WN, WS), WZ, cab, rail=.98)
end(X1, -1, M, cab, (DW, DH)); box('tread', (1.30, 3.4, .010), (-17.55, 0, .005), M['steelp'], bevel=.003, grain=False)
def seam(x, s, z0, z1, m):
    """Where two painted plates meet: a flat strip with a row of rivets."""
    box('sm', (.055, .012, z1 - z0), (x, s * (WD - .005), (z0 + z1) / 2), m, bevel=.003, grain=False); n = round((z1 - z0) / .085)
    for i in range(n): sphere('smr', .0075, (x, s * (WD - .012), z0 + (i + .5) * (z1 - z0) / n), m, seg=7, scale=(1, .6, 1))
for s in (-1, 1):
    for x in (-13.05, -15.02, -16.0 if False else -17.95): seam(x, s, .16, .94, eng)
    run('y', s * WD, X0, X1, .20, .05, .012, eng, -s, bevel=.003); [sphere('hr', .0075, (X0 + .06 + i * .12, s * (WD - .013), .20), eng, seg=7, scale=(1, .6, 1)) for i in range(57)]
for y in (-2.0, -1.28, 1.28, 2.0): box('smw', (.012, .055, .90), (X0 + .006, y, .55), eng, bevel=.003, grain=False); [sphere('smr', .0075, (X0 + .013, y, .16 + i * .09), eng, seg=7, scale=(.6, 1, 1)) for i in range(9)]
box('lowg', (.008, 2 * WD, .98), (X0 + .003, 0, .49), eng, bevel=0, grain=False); box('lowt', (.03, 2 * WD, .05), (X0 + .014, 0, .98), M['dark'], bevel=.008, grain=False)
for s in (-1, 1): box('lowe', (.008, WD - DW - .10, .98), (X1 - .003, s * (WD + DW + .10) / 2, .49), eng, bevel=0, grain=False); box('lowt', (.03, WD - DW - .10, .05), (X1 - .014, s * (WD + DW + .10) / 2, .98), M['dark'], bevel=.008, grain=False)
for x in (-12.0, -14.44, -15.95, -18.70):
    rib(x, WD, SP, RS, .10, .05, M['black'], 20, foot=.02)
    for s in (-1, 1): [sphere('rv', .012, (x, s * (WD - .052), .16 + i * .20), M['brass'], seg=8, scale=(1, .6, 1)) for i in range(10)]
# west wall with two look-out windows either side of the boiler
FZ = (1.22, 1.98); FY = [(1.42, 2.12), (-2.12, -1.42)]; endwall('front', X0, WD, SP, RS, cab, 1, holes=[[(a, FZ[0]), (b, FZ[0]), (b, FZ[1]), (a, FZ[1])][::-1] for a, b in FY], n=28)
for a, b in FY:
    yc, w, zc, h = (a + b) / 2, b - a, (FZ[0] + FZ[1]) / 2, FZ[1] - FZ[0]
    for q in (-1, 1): box('fw', (.17, .03, h), (X0 - .06, yc + q * (w / 2 + .010), zc), M['black'], bevel=.004, grain=False); box('fwb', (.03, .055, h + .11), (X0 + .012, yc + q * (w / 2 + .025), zc), M['brass'], bevel=.008, grain=False); box('fwh', (.17, w + .05, .03), (X0 - .06, yc, zc + q * (h / 2 + .010)), M['black'], bevel=.004, grain=False); box('fwbh', (.03, w + .11, .055), (X0 + .012, yc, zc + q * (h / 2 + .025)), M['brass'], bevel=.008, grain=False)
for i, (x, y, rz) in enumerate(((-16.95, WD + .055, 0), (-16.95, -WD - .055, 180), (X0 - .07, 1.77, 90), (X0 - .07, -1.77, 90))): empty(f'pane{i}', (x, y, (WZ[0] + WZ[1]) / 2 if i < 2 else (FZ[0] + FZ[1]) / 2), (0, 0, rz))
backdrop('nightview', 26, -14.6, 17.4, 0, 360, (-9, 0, 0), picture('train_vista_night', f'{G}/train_vista_night.jpg', 1), n=80); backdrop('dawnview', 25.8, -14.5, 17.3, 0, 360, (-9, 0, 0), picture('train_vista_dawn', f'{G}/train_vista_dawn.jpg', 1), n=80)
# ---- the boiler end
BX = X0 + .02; back = lathe('bh', [(0, .30), (.90, .30), (1.02, .26), (1.10, .16), (1.12, 0)], (BX, 0, 1.36), M['black'], seg=56, rot=(0, 90, 0)); box('bhl', (.30, 1.50, .92), (BX + .13, 0, .46), M['black'], bevel=.03, grain=False)
lathe('bhr', [(1.10, -.01), (1.16, -.01), (1.16, .10), (1.10, .10)], (BX, 0, 1.36), M['copper'], seg=56, rot=(0, 90, 0)); F = BX + .31
for k in range(20): a = k * math.pi / 10; sphere('bv', .018, (BX + .29, 1.00 * math.sin(a), 1.36 + 1.00 * math.cos(a)), M['brass'], seg=8, scale=(.6, 1, 1)) if .40 < 1.36 + 1.00 * math.cos(a) else None
def gauge(n, y, z, rr, face=True): lathe('gg', [(rr + .012, -.02), (rr + .020, .02), (rr + .012, .045), (rr - .004, .045), (rr - .004, .030)], (F, y, z), M['brass'], seg=36, rot=(0, 90, 0)); empty(n, (F + .034, y, z), (0, 0, 90))
gauge('steam', 0, 1.98, .165); gauge('gauge1', -.46, 1.80, .095); gauge('gauge2', .46, 1.80, .095); box('npb', (.02, .66, .22), (F + .012, 0, 1.60), M['brass'], bevel=.006, grain=False); empty('number', (F + .025, 0, 1.60), (0, 0, 90))
# firehole with a sliding pair of doors
lathe('fh', [(.255, -.02), (.32, -.02), (.32, .05), (.29, .07), (.255, .05)], (F, 0, .92), M['iron'], seg=40, rot=(0, 90, 0)); lathe('fhi', [(0, -.012), (.26, -.012)], (F, 0, .92), flat('firebed', (.02, .008, .004), .9), seg=30, rot=(0, 90, 0)); empty('fire', (F + .005, 0, .92), (0, 0, 90))
for q in (-1, 1):
    D = [(0, -.27), (0, .27)] + [(q * .28 * math.sin(math.pi * k / 14), .28 * math.cos(math.pi * k / 14)) for k in range(1, 14)]; D = D if q < 0 else D[::-1]; o = join(f'firedoor{(q + 1) // 2}', [extrude('fd', D, .026, (0, 0, 0), M['iron'], 'move', rot=(90, 0, 90), bevel=.004), sphere('fdk', .022, (.036, q * .05, 0), M['brass'], 'move', 14)], 'move'); set_origin(o, (0, 0, 0)); o.location = (F + .072, 0, .92); o['open_loc'] = (0, q * .30, 0)
for q in (-1, 1): box('fr', (.03, 1.20, .025), (F + .072, 0, .92 + q * .30), M['iron'], bevel=.004, grain=False)
# pipes, taps, the regulator and the brake: for looking at
for y0, z0, y1, z1, m, rr in ((-.72, .30, -.72, 1.62, 'copper', .020), (.72, .30, .72, 1.62, 'copper', .020), (-.60, .22, -.60, 1.30, 'brass', .013), (.62, .22, .62, 1.24, 'brass', .013)): tube('pp', [(F + .06, y0, z0), (F + .06, y0, (z0 + z1) / 2), (F + .06, y1, z1), (F + .03, y1 * .82, z1 + .16), (F - .02, y1 * .74, z1 + .17)], rr, M[m], seg=3)
for y, z in ((-.72, .78), (.72, .78), (-.60, 1.12), (.62, 1.06)): lathe('hw', [(.045 + .008 * math.cos(t), .008 * math.sin(t)) for t in [k * math.pi / 3 for k in range(7)]], (F + .135, y, z), M['red'], seg=18, rot=(0, 90, 0)); cyl('hws', .008, .08, (F + .10, y, z), M['brass'], seg=8, rot=(0, 90, 0)); [cyl('hwp', .005, .085, (F + .135, y, z), M['red'], seg=6, rot=(a, 0, 0)) for a in (0, 60, 120)]
for y in (-.30, .30): cyl('wg', .016, .32, (F + .075, y, 1.38), flat('waterglow', (.5, .75, .9), .1, 0, (.2, .5, .7), .35), seg=14); [cyl('wgc', .024, .04, (F + .06, y, 1.38 + q * .17), M['brass'], seg=14) for q in (-1, 1)]
extrude('reg', [(-.022, 0), (.022, 0), (.014, .52), (-.014, .52)], .016, (F + .10, .02, 1.26), M['iron'], rot=(90, 0, 90), bevel=.004).rotation_euler.x += rad(-68); sphere('regk', .030, (F + .105, .52, 1.455), M['red'], seg=16); cyl('regh', .034, .06, (F + .09, .02, 1.26), M['brass'], seg=20, rot=(0, 90, 0))
box('foot', (.50, 1.9, .05), (BX + .52, 0, .025), M['dark'], bevel=.012, grain=False)
# whistle cords from the roof
for i, y in enumerate((-.34, .34)): tube('cord', [(-17.35, y, SP + RS * .98), (-17.35, y + .004, 2.3), (-17.35, y, 1.86)], .006, M['sack'], seg=1); empty(f'cord{i}', (-17.35, y, 1.86), (0, 0, 90))
box('crd', (.10, .90, .035), (-17.35, 0, SP + RS * .985), M['brass'], bevel=.006, grain=False)
def board(n, x, s, w, h, z, m='black'): box('bo', (w + .07, .03, h + .07), (x, s * (WD - .015), z), M[m], bevel=.010, grain=False); box('bo2', (w + .03, .036, h + .03), (x, s * (WD - .018), z), M['brass'], bevel=.004, grain=False); empty(n, (x, s * (WD - .038), z), (0, 0, 0 if s > 0 else 180))
# ---- stoker's game: a steel shelf along the north side behind you, heaped with coal
CX, CY = -13.05, WD - .40; box('cs', (1.72, .74, .05), (CX, CY, .80), M['iron'], bevel=.010, grain=False); [box('csl', (.06, .06, .78), (CX + a * .78, CY + b * .30, .39), M['iron'], bevel=.006, grain=False) for a in (-1, 1) for b in (-1, 1)]; box('csr', (1.72, .02, .10), (CX, CY + .35, .86), M['iron'], bevel=.004); [box('csr', (.02, .72, .07), (CX + q * .85, CY, .85), M['iron'], bevel=.004, grain=False) for q in (-1, 1)]; empty('coal', (CX, CY, .826), (0, 0, 0)); board('coalrules', CX, 1, 1.30, .62, 1.58)
def heap(x0, x1, y0, y1, h, seed, n=170):
    q = random.Random(seed); P = []
    for i in range(n): u, v = q.uniform(-1, 1), q.uniform(-1, 1); z = h * (1 - .55 * abs(u) ** 2.2) * (1 - .35 * (v + 1) / 2) * q.uniform(.4, 1); s = q.uniform(.045, .085); o = sphere('ch', s, ((x0 + x1) / 2 + u * (x1 - x0) / 2, (y0 + y1) / 2 + v * (y1 - y0) / 2, z), M['coal'], seg=6, scale=(q.uniform(.7, 1.3), q.uniform(.7, 1.3), q.uniform(.6, 1))); o.rotation_euler = (q.uniform(0, 3), q.uniform(0, 3), 0); P.append(o)
    for p in P:
        for f in p.data.polygons: f.use_smooth = False
    join('heap', P, 'static')
heap(CX - .80, CX + .80, CY - .26, CY + .30, .36, 4, 150); box('hb', (1.70, .03, .36), (CX, CY - .30, .18), M['iron'], bevel=.004)
tub = (CX + 1.0 - .02, CY - .62); empty('mousebin', (CX + .62, CY - .10, .83), (0, 0, 0)); empty('guide', (CX + .68, CY + .16, .826), (0, 0, 14))
# ---- the signal levers, south side
LX, LY = -13.40, -WD + .52; box('lf', (1.80, .46, .16), (LX, LY, .08), M['iron'], bevel=.012, grain=False); box('lft', (1.72, .38, .03), (LX, LY, .175), M['brass'], bevel=.004, grain=False); [box('lsl', (.045, .30, .012), (LX + (i - 2) * .32, LY + .02, .192), M['black'], bevel=0, grain=False) for i in range(5)]
for i in range(5): empty(f'lever{i}', (LX + (i - 2) * .32, LY, .16), (0, 0, 180))
board('leverboard', LX, -1, 1.72, .66, 1.72)
# ---- a workbench by the south wall with the fireman's things, and a shelf over it
wx, wy = -15.18, -WD + .30; box('wbt', (1.26, .52, .05), (wx, wy, .84), M['dark'], bevel=.008, grain=False); [box('wbl', (.06, .06, .82), (wx + a * .56, wy + b * .20, .41), M['iron'], bevel=.006, grain=False) for a in (-1, 1) for b in (-1, 1)]; box('wbs', (1.16, .42, .03), (wx, wy, .26), M['dark'], bevel=.006); box('wsh', (1.16, .22, .03), (wx, -WD + .11, 1.40), M['dark'], bevel=.006); [box('wsb', (.03, .16, .16), (wx + q * .46, -WD + .09, 1.31), M['iron'], bevel=.004, grain=False) for q in (-1, 1)]
model('metal_toolbox', (wx - .26, wy + .02, .865), 8, 1.0, budget=3000); model('small_oil_can_01', (wx + .30, wy + .02, .865), 40, 1.0, budget=2500); model('Lantern_01', (wx + .34, -WD + .12, 1.415), 20, 1.0, budget=2500); model('metal_jug', (wx - .08, -WD + .12, 1.415), -30, 1.0, budget=2000); parcel((wx - .30, wy, .275), (.40, .28, .22), M, 7); sack((wx + .28, wy, .275), M, .34, .15, 7) if 'sack' in globals() and False else None
# ---- rule book for the whistle, on a sloping stand by the north window, and the pulls so far
BXX, BY = -15.02, WD - .34; o = box('rb', (.96, .035, .80), (BXX, BY, 1.36), M['dark'], bevel=.010, grain=False, rot=(-22, 0, 0)); a = rad(22); empty('book', (BXX, BY - .020 * math.cos(a), 1.36 + .020 * math.sin(a) - .0), (-22, 0, 0)); [box('rbl', (.05, .05, 1.10), (BXX + q * .36, BY + .10, .55), M['iron'], bevel=.006, grain=False) for q in (-1, 1)]; box('rbs', (.96, .10, .03), (BXX, BY - .10 - .10, .965), M['dark'], bevel=.006)
box('pl', (.03, .92, .24), (-17.35, 0, 2.18 if False else 2.36), M['dark'], bevel=.008, grain=False); empty('pulls', (-17.33, 0, 2.36), (0, 0, 90))
# ---- outside: a signal post to the north-west, a marker post to the south-west, both standing in the snow
def mound(x, y, rr, h, z): lathe('md', [(rr, 0), (rr * .6, h * .5), (rr * .25, h * .9), (0, h)], (x, y, z), M['snow'], seg=24, smooth=80)
SX, SY, GZ = -20.4, 5.2, -.75; box('sp', (.16, .16, 5.2), (SX, SY, GZ + 2.4), flat('postwhite', (.70, .74, .82), .6), bevel=.01, grain=False); mound(SX, SY, 1.1, .5, GZ - .05); [box('spb', (.18, .18, .30), (SX, SY, GZ + .75 + i * .95), M['black'], bevel=.004, grain=False) for i in range(1)]
for i in range(4): z = 1.05 + i * .46; box('sl', (.20, .20, .26), (SX + .16, SY - .16, z), M['black'], bevel=.02, grain=False, rot=(0, 0, -45)); empty(f'siglamp{i}', (SX + .16 + .085, SY - .16 - .085, z), (0, 0, 45))
empty('flag', (SX + .10, SY - .10, 3.02), (0, 0, 45)); box('sc', (.26, .26, .05), (SX, SY, GZ + 5.02), M['snow'], bevel=.015, grain=False)
NX, NY = -19.6, -4.4; box('mp', (.30, .10, 2.7), (NX, NY, GZ + 1.35), flat('postwhite', (.70, .74, .82), .6), bevel=.008, grain=False, rot=(0, 0, 40)); empty('marker', (NX + .055 * math.sin(rad(40)) * 1.0, NY + .055 * math.cos(rad(40)) * 1.0, GZ), (0, 0, 220))
empty('spawn', (-12.55, 0, 0), (0, 0, 90))
# light: a caged lamp over the footplate and one over the coal, firelight once it's lit is added in the game
for x, y in ((-13.3, 0), (-16.1, 0)): z = SP + RS; lathe('cl', [(.10, 0), (.10, -.03), (.05, -.05), (0, -.05)], (x, y, z), M['brass'], seg=20); sphere('clg', .066, (x, y, z - .115), M['glow'], seg=18); [tube('clc', [(x + .06 * math.cos(a), y + .06 * math.sin(a), z - .04), (x + .09 * math.cos(a), y + .09 * math.sin(a), z - .12), (x, y, z - .21)], .004, M['brass'], seg=1) for a in [k * math.pi / 3 for k in range(6)]]; lamp('POINT', (x, y, z - .28), (1, .80, .54), 62, .08)
for s, p, c in ((1, 28, (.50, .64, 1)), (-1, 12, (.60, .66, .92))): lamp('AREA', (-16.95, s * (WD + .42), 1.5), c, p, 1.1, (90 * s, 0, 0), .75)
lamp('AREA', (X0 - .5, 0, 1.6), (.5, .62, 1), 20, 4.0, (0, -90, 0), .8); lamp('SUN', (0, 0, 12), (.55, .68, 1), .9, angle=.2).rotation_euler = Vector((-.25, -.75, -.62)).to_track_quat('-Z', 'Y').to_euler()
lamp('POINT', (CX, 1.35, 1.95), (1, .80, .54), 9, .15); lamp('POINT', (LX, -1.35, 2.0), (1, .80, .54), 9, .15); lamp('POINT', (BXX, 1.3, 1.9), (1, .80, .54), 9, .15); lamp('POINT', (-17.6, 0, 1.75), (1, .74, .46), 13, .2); lamp('AREA', (-15.3, 0, 2.55), (1, .84, .62), 34, 5.4, (0, 0, 0), 2.0)
finish_room('train_cab', 2048, 224)
