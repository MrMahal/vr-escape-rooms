"""Clockmaker's Mansion, section 3: the clock tower."""
from parts import *
random.seed(21); reset()
G = f'{ASSETS}/gen'
X0, X1, Y0, Y1, H = -17.0, -9.1, -3.0, 3.0, 6.8
stone = tex('castle_brick_07', 2.2, tint=(.40, .37, .34), key='towerbrick', nor=.6); flag = tex('stone_brick_wall_001', 2.4, tint=(.34, .32, .30), key='flagfloor', nor=.8)
beam = tex('medieval_wood', 1.3, tint=(.30, .19, .115), key='beamwood', nor=.8); planks = tex('old_wood_floor', 1.8, nor=.8); bench = tex('fine_grained_wood', 1.3, tint=(.36, .22, .125), key='benchwood', nor=.4)
brass = flat('brass', (.72, .46, .15), .28, 1.0); copper = flat('copper', (.66, .24, .10), .30, 1.0); iron = flat('iron', (.15, .148, .152), .48, .9); steel = flat('steel', (.55, .56, .58), .3, 1.0); trim = tex('castle_brick_07', 2.4, tint=(.52, .47, .41), key='trimstone', nor=.5)
DY, DW, DH = -1.0, .55, 2.05
DZ, DR = 2.75, 1.62                                        # great dial
EX, EW, EH = -14.7, .80, 2.55                              # doors out to the balcony

slab(X0, X1, Y0, Y1, 0, flag); slab(X0, X1, Y0, Y1, H, planks, up=False)
wall('x', X1, Y0, Y1, 0, H, stone, [(DY - DW, DY + DW, 0, DH)], face=-1)
wall('y', Y0, X0, X1, 0, H, stone, face=1); wall('y', Y1, X0, X1, 0, H, stone, [(EX - EW, EX + EW, 0, EH)], face=-1)
extrude('dialwall', [(Y0 - .02, 0), (Y1 + .02, 0), (Y1 + .02, H), (Y0 - .02, H)], .24, (X0 - .12, 0, 0), stone, rot=(90, 0, 90), holes=[circle(DR, 72, 0, DZ)])
# passage from the workshop
PX = -8.80
slab(X1, PX, DY - DW, DY + DW, 0, flag); slab(X1, PX, DY - DW, DY + DW, DH, beam, up=False); wall('y', DY + DW, X1, PX, 0, DH, beam, face=-1); wall('y', DY - DW, X1, PX, 0, DH, beam, face=1)
for y in (DY - DW - .075, DY + DW + .075): box('pj', (.10, .15, DH + .06), (X1 - .05, y, (DH + .06) / 2), trim, bevel=.014, grain=False)
box('pl', (.12, 2 * DW + .34, .22), (X1 - .06, DY, DH + .11), trim, bevel=.016)

# dial surround
lathe('dring', [(DR - .02, -.01), (DR + .16, -.01), (DR + .16, .05), (DR + .10, .085), (DR + .02, .07), (DR - .02, .02)], (X0, 0, DZ), brass, seg=72, rot=(0, 90, 0))
for i in range(12):
    a = 2 * math.pi * i / 12; sphere('drv', .028, (X0 + .06, (DR + .09) * math.cos(a), DZ + (DR + .09) * math.sin(a)), brass, seg=12)
for a in range(0, 180, 45): box('mul', (.03, 2 * DR, .035), (X0 - .17, 0, DZ), iron, bevel=.004, rot=(a, 0, 0))
empty('dial', (X0 - .12, 0, DZ)); empty('dialhub', (X0 + .02, 0, DZ))

# timber: posts, braces and a gallery nobody can reach any more
for x in (X0 + .11, -13.2, X1 - .11):
    for y in (Y0 + .11, Y1 - .11):
        box('post', (.22, .22, H), (x, y, H / 2), beam, grain=False, bevel=.016); box('pbase', (.30, .30, .22), (x, y, .11), trim, bevel=.02)
for z in (4.55, 6.45):
    for y in (Y0 + .11, Y1 - .11): box('hb', (X1 - X0, .20, .22), ((X0 + X1) / 2, y, z), beam, bevel=.015)
    for x in (X0 + .11, -13.2, X1 - .11): box('hb2', (.20, Y1 - Y0, .22), (x, 0, z), beam, bevel=.015)
for s in (-1, 1): box('gal', (X1 - X0, .72, .05), ((X0 + X1) / 2, s * (3.0 - .36), 4.69), planks, bevel=.004); box('grl', (X1 - X0, .06, .06), ((X0 + X1) / 2, s * 2.30, 5.55), beam, bevel=.008)
for i in range(27):
    x = X0 + .3 + i * (X1 - X0 - .6) / 26
    for s in (-1, 1): box('bal', (.035, .035, .84), (x, s * 2.30, 5.12), beam, grain=False, bevel=.004)
for s in (-1, 1):
    for x in (-13.2 - .5, -13.2 + .5): 
        d = 1 if x < -13.2 else -1; box('brace', (.13, .13, 1.0), (x, s * 2.89, 4.05), beam, grain=False, bevel=.01, rot=(0, d * -45, 0))

# the machine --------------------------------------------------------------------------
mx = -12.2; fz = .16
box('plinth', (1.30, 2.5, fz), (mx, 0, fz / 2), trim, bevel=.02)
for x in (mx - .42, mx + .42):
    for y in (-1.10, 1.10): box('mf', (.09, .10, 2.35), (x, y, fz + 1.175), iron, grain=False, bevel=.01); sphere('mk', .075, (x, y, fz + 2.42), brass, seg=18)
    for z in (.42, 1.44, 2.42): box('mb', (.07, 2.2, .09), (x, 0, z), iron, bevel=.008)
for y in (-1.10, 1.10):
    for z in (.42, 2.42): box('mc', (.84, .07, .07), (mx, y, z), iron, bevel=.008)
def big(name, t, m, th, at, mt, sp=6, ph=0):
    g = gear('g', t, m, th, at, mt, 'dyn', (90, 0, 90), sp, .026, ph); h = lathe('gh', [(.0262, -th * 1.1), (.07, -th * 1.1), (.07, th * 1.1), (.0262, th * 1.1)], at, mt, 'dyn', 24, (0, 90, 0)); return join(name, [g, h], 'dyn', at)
m = .030
G1 = (mx + .16, .30, 1.44); big('mg0', 44, m, .05, G1, brass)                       # great wheel r .66
def nxt(p, ta, tb, ang): r = (ta + tb) * m / 2; return (p[0], p[1] + r * math.cos(rad(ang)), p[2] + r * math.sin(rad(ang)))
G2 = nxt(G1, 44, 16, 214); big('mg1', 16, m, .05, G2, copper, 4)
G3 = nxt(G2, 16, 26, 100); big('mg2', 26, m, .05, (G3[0], G3[1], G3[2]), iron, 5)
G4 = (mx - .14, .30, 1.44); big('mg3', 30, m, .05, G4, iron, 5); G5 = nxt(G4, 30, 22, 60); big('mg4', 22, m, .05, G5, brass, 5)
print('MACHINE', G1, G2, G3, G4, G5)
for p, l in ((G1, 1.02), (G2, .9), (G3, 1.02), (G5, .9)): cyl('ax', .025, l, (mx, p[1], p[2]), steel, seg=16, rot=(0, 90, 0))
for p, z0_, z1_ in ((G2, .42, 1.44), (G3, 1.44, 2.42), (G5, 1.44, 2.42)):          # straps that carry the axles which miss a bar
    for s in (-1, 1): box('strap', (.05, .10, z1_ - z0_), (mx + s * .42, p[1], (z0_ + z1_) / 2), iron, grain=False, bevel=.005); lathe('bush', [(.026, -.03), (.055, -.03), (.055, .03), (.026, .03)], (mx + s * .42, p[1], p[2]), brass, seg=22, rot=(0, 90, 0))
cyl('shaft', .028, X0 * -1 + mx - .40, ((X0 + .0 + mx - .40) / 2, 0, DZ), steel, seg=16, rot=(0, 90, 0)); box('shb', (.10, .30, .12), (mx - .42, 0, 2.52), iron, bevel=.008)
cyl('shd', .10, .10, (mx - .55, 0, DZ), brass, seg=24, rot=(0, 90, 0)); box('shs', (.07, .07, .30), (mx - .42, 0, DZ - .15), iron, grain=False, bevel=.005)
lathe('shc', [(.03, -.05), (.07, -.05), (.07, .05), (.03, .05)], (-15.7, 0, DZ), brass, seg=24, rot=(0, 90, 0))
# where the escapement goes: a lit bracket at chest height on the near side
ez = 1.30; ey = -.62; ex = mx + .50
box('ebr', (.05, .26, .30), (ex - .03, ey, ez), brass, bevel=.012); lathe('eb', [(.006, 0), (.075, 0), (.080, .010), (.070, .014), (.006, .012)], (ex - .005, ey, ez), iron, seg=36, rot=(0, 90, 0)); cyl('eax', .0055, .05, (ex + .015, ey, ez), steel, seg=14, rot=(0, 90, 0)); empty('escslot', (ex + .020, ey, ez))
pend = [cyl('pr', .012, 1.02, (ex + .02, .02, 1.60), steel, 'dyn', 12), lathe('pb', [(0, -.035), (.12, -.028), (.15, 0), (.12, .028), (0, .035)], (ex + .02, .02, 1.05), brass, 'dyn', 36, (0, 90, 0))]
join('pendulum', pend, 'dyn', (ex + .02, .02, 2.10)); box('pbk', (.08, .10, .06), (ex + .0, .02, 2.13), iron, bevel=.006)

# weight tray on its chain (south side of the machine)
wx, wy = mx, -1.72
cyl('drum', .13, .40, (mx, -1.36, 2.42), bench, seg=28, rot=(90, 0, 0)); box('darm', (.10, .74, .10), (mx - .3, -1.42, 2.60), iron, bevel=.008); box('darm2', (.10, .74, .10), (mx + .3, -1.42, 2.60), iron, bevel=.008); box('dcr', (.70, .10, .10), (mx, wy, 2.60), iron, bevel=.008); sphere('pul', .06, (mx, wy, 2.52), brass, seg=18)
tray = [cyl('ch', .010, 1.02, (wx, wy, 1.90), steel, 'dyn', 10), sphere('chk', .032, (wx, wy, 1.40), brass, 'dyn', 14), lathe('try', [(0, 0), (.25, 0), (.26, .012), (.26, .035), (.245, .035), (.24, .016), (0, .016)], (wx, wy, .95), iron, 'dyn', 44)]
for i in range(3): a = 2 * math.pi * i / 3 + math.pi / 2 + math.pi / 3 * 0; q = Vector((wx + .235 * math.cos(a), wy + .235 * math.sin(a), .97)); t = Vector((wx, wy, 1.39)); c = (q + t) / 2; o = cyl('tc', .005, (t - q).length, c, steel, 'dyn', 8); o.rotation_euler = (t - q).to_track_quat('Z', 'Y').to_euler(); tray.append(o)
join('tray', tray, 'dyn', (wx, wy, .966))
box('scp', (.05, .06, 1.35), (wx + .42, wy, .675), bench, grain=False, bevel=.006); box('scb', (.16, .16, .05), (wx + .42, wy, .025), iron, bevel=.008); box('scf', (.012, .13, .46), (wx + .45, wy, 1.12), brass, bevel=.004); empty('scale', (wx + .4575, wy, 1.12)); empty('traysign', (wx + .4575, wy, 1.46)); box('tsg', (.012, .40, .17), (wx + .45, wy, 1.46), brass, bevel=.004)

# bench with the balance and the weights (north east)
bx, by = -10.55, 2.42; box('btop', (2.0, .74, .06), (bx, by, .85), bench, bevel=.012)
for sx in (-.90, .90):
    for sy in (-.28, .28): box('bl', (.09, .09, .82), (bx + sx, by + sy, .41), bench, grain=False, bevel=.008)
box('brl', (1.8, .05, .10), (bx, by + .28, .30), bench, bevel=.006); empty('balance', (bx - .38, by, .88)); empty('weights', (bx + .52, by - .08, .88)); box('wtr', (.74, .30, .025), (bx + .52, by - .08, .8925), beam, bevel=.006)
model('Lantern_01', (bx + .05, by + .20, .88), 20, 1.25, budget=7000)

# hand wheels and the almanac, in front of the dial
hx = -15.02
box('con', (.34, 1.30, .92), (hx, 0, .46), bench, bevel=.014, grain=False); box('cont', (.44, 1.42, .05), (hx, 0, .945), bench, bevel=.012); box('conb', (.40, 1.36, .10), (hx, 0, .05), bench, bevel=.01)
box('conp', (.05, 1.26, .46), (hx + .02, 0, 1.19), brass, bevel=.008)
for s in (-1, 1): box('cons', (.10, .06, .50), (hx + .02, s * .64, 1.20), bench, bevel=.008, grain=False)
for n, y, r in (('whour', -.34, .135), ('wmin', .34, .135)):
    at = (hx + .13, y, 1.20); cyl('wst', .018, .10, (hx + .07, y, 1.20), steel, seg=14, rot=(0, 90, 0))
    w = [lathe('w', [(r + .014 * math.cos(t), .014 * math.sin(t)) for t in [2 * math.pi * k / 12 for k in range(13)]], at, brass, 'dyn', 40, (0, 90, 0)), lathe('wh', [(0, -.02), (.032, -.02), (.034, 0), (.024, .022), (0, .026)], at, brass, 'dyn', 22, (0, 90, 0))]
    for k in range(6): a = 2 * math.pi * k / 6; w.append(cyl('sp', .0085, r, (at[0], y + r / 2 * math.sin(a), 1.20 + r / 2 * math.cos(a)), brass, 'dyn', 10, (-math.degrees(a), 0, 0)))
    w.append(cyl('wk', .013, .06, (at[0] + .035, y, 1.20 + r), bench, 'dyn', 14, (0, 90, 0))); join(n, w, 'dyn', at); empty(n + '_label', (hx + .0465, y, 1.385))
empty('almanac', (hx + .0475, 0, 1.20)); empty('engraving', (hx + .0475, 0, 1.0))

# bell rope and bell
rx, ry = -14.15, -1.75
lathe('bigbell', [(0, 0), (.10, -.01), (.20, -.08), (.27, -.30), (.32, -.55), (.42, -.74), (.46, -.80), (.42, -.80), (.38, -.74), (.27, -.52), (.22, -.28), (.15, -.12), (0, -.08)], (rx, ry + .55, 6.30), brass, 'static', 56); box('bcr', (.30, .16, .16), (rx, ry + .55, 6.36), beam, bevel=.01); box('bcr2', (.16, 1.9, .18), (rx, -2.1, 6.45), beam, bevel=.01)
rope = tex('medieval_wood', .2, tint=(.52, .40, .24), key='rope'); red = tex('velour_velvet', .4, tint=(.42, .05, .05), key='ropered') if os.path.exists(f'{ASSETS}/tex/velour_velvet_diff.jpg') else flat('ropered', (.42, .05, .05), .8)
join('rope', [cyl('rp', .014, 5.0, (rx, ry, 3.75), rope, 'dyn', 12), cyl('rg', .026, .42, (rx, ry, 1.45), red, 'dyn', 18), sphere('rk', .036, (rx, ry, 1.23), rope, 'dyn', 16), sphere('rk2', .030, (rx, ry, 1.67), rope, 'dyn', 14)], 'dyn', (rx, ry, 1.45))

# doors out --------------------------------------------------------------------------------
for s in (-1, 1): box('ej', (.18, .16, EH + .04), (EX + s * (EW + .09), Y1 - .08, (EH + .04) / 2), trim, bevel=.016, grain=False)
box('el', (2 * EW + .52, .20, .26), (EX, Y1 - .10, EH + .13), trim, bevel=.02)
for s, n in ((-1, 'exitL'), (1, 'exitR')):
    P = [box('d', (EW - .004, .06, EH - .01), (EX + s * EW / 2, Y1 + .03, EH / 2), bench, 'move', bevel=.006, grain=False)]
    for z in (.45, 1.28, 2.12): P.append(box('ds', (EW - .06, .024, .09), (EX + s * EW / 2, Y1 - .006, z), iron, 'move', bevel=.006))
    for k in range(1, 4): P.append(box('dv', (.012, .010, EH - .06), (EX + s * EW * k / 4, Y1 - .002, EH / 2), beam, 'move', bevel=0, grain=False))
    if s > 0: P.append(box('da', (.07, .022, EH - .02), (EX, Y1 - .018, EH / 2), bench, 'move', bevel=.006, grain=False))
    P.append(lathe('dr', [(.055 + .010 * math.cos(t), .010 * math.sin(t)) for t in [2 * math.pi * k / 10 for k in range(11)]], (EX + s * .13, Y1 - .035, 1.08), iron, 'move', 26, (90, 0, 0)))
    o = join(n, P, 'move', (EX + s * EW, Y1 + .06, 0)); o['open_rot'] = (0, 0, -s * 100)
slab(EX - 1.5, EX + 1.5, Y1, Y1 + 1.5, -.005, flag)
box('bra', (3.0, .10, .08), (EX, Y1 + 1.45, 1.02), trim, bevel=.012)
for i in range(13): lathe('balu', [(.05, 0), (.05, .06), (.03, .10), (.055, .34), (.03, .60), (.028, .82), (.05, .92), (.05, .98)], (EX - 1.44 + i * .24, Y1 + 1.45, 0), trim, seg=14)
art2d.dawnsky(f'{G}/dawn.png'); d = plane('dawn', 11, 5.5, (EX, Y1 + 6.0, 1.9), picture('dawnsky', f'{G}/dawn.png', 1), 'dyn', rot=(0, 0, 0)); d['unlit'] = 1; d['nobake'] = 1

# dressing ---------------------------------------------------------------------------------------
model('wooden_crate_02', (X1 - .45, -2.55, 0), 10, .8); model('wooden_crate_01', (-10.35, -2.62, 0), -8, .9); model('spinning_wheel_01', (-11.3, -2.5, 0), 60, .85, budget=9000) if 0 else None
model('wooden_lantern_01', (-10.35, -2.62, .32), 30, 1.1, budget=5000)
for t, mm, p, mt, sp in ((46, .024, (-10.4, Y1 - .03, 2.35), iron, 6), (24, .024, (-11.17, Y1 - .035, 2.02), brass, 5), (52, .024, (-15.9, Y0 + .03, 1.9), iron, 7), (20, .024, (-15.18, Y0 + .035, 2.38), copper, 4)): gear('wg', t, mm, .035, p, mt, 'static', (90, 0, 0), sp, .03)
model('treasure_chest', (-15.9, -2.55, 0), 180, .8, budget=8000) if 0 else model('vintage_suitcase', (-9.42, 1.0, 0), 90, .55, budget=4000)
ox, oy = -10.35, .72; empty('owl', (ox, oy, 1.28), (0, 0, 75)); cyl('perch', .016, 1.2, (ox, oy, .62), brass, seg=14); lathe('pbase', [(0, 0), (.16, 0), (.16, .02), (.05, .05), (.02, .10), (0, .1)], (ox, oy, 0), brass, seg=28); cyl('pbar', .012, .24, (ox, oy, 1.22), brass, seg=12, rot=(0, 90, 75))
for i, (x, y) in enumerate(((-10.6, 0), (-13.9, 1.2))): model('lantern_chandelier_01', (x, y, 4.35), 0, .95, budget=5000); cyl('lch', .008, H - 4.35, (x, y, 4.35 + (H - 4.35) / 2), iron, seg=8); empty(f'flame_l{i}', (x, y, 3.86), size=.07)
empty('spawn', (-9.75, -1.0, 0), (0, 0, 90))

# light: moon through the dial, lanterns, a little fill
a = lamp('AREA', (X0 + .10, 0, DZ), (.60, .72, 1), 420, 3.0, (0, -90, 0), 3.0)
for x, y in ((-10.6, 0), (-13.9, 1.2)): lamp('POINT', (x, y, 3.35), (1, .70, .40), 150, .15)
lamp('POINT', (bx + .05, by - .25, 1.75), (1, .72, .42), 30, .1); lamp('POINT', (wx + .8, wy - .6, 1.9), (1, .72, .42), 34, .2); lamp('POINT', (-14.2, 0, 2.0), (1, .78, .52), 26, .4); lamp('POINT', (-10.2, -2.1, 1.3), (1, .7, .4), 14, .1); lamp('POINT', (-13, 0, 5.8), (.7, .78, 1), 60, .6); lamp('POINT', (EX, Y1 - 1.2, 2.3), (1, .76, .5), 26, .2)
finish_room('mansion_tower', 2048, 224)
