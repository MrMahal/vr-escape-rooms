"""Midnight Express, section 2: the mail van, with its telegraph, its racks and a model railway that somebody has unpacked."""
from train import *
random.seed(82); reset(); M = mats(); M['shade'] = flat('greenshade', (.03, .20, .11), .3, 0, (.05, .5, .25), .5); M['blue'] = flat('envblue', (.42, .54, .70), .8); M['pink'] = flat('envpink', (.74, .46, .42), .8); r = random.Random(6)
X0, X1 = -11.2, -4.2; DW, DH, PX = .58, 2.06, -11.9; WZ = (1.12, 1.84); WN, WS = [(-5.35, .92)], [(-5.35, .92), (-10.10, .92)]
shell(X0, X1, M, M['mail'], M['mailc'], M['plank'], (WN, WS), WZ, M['mailc'], rail=.98)
end(X1, -1, M, M['mailc'], (DW, DH)); end(X0, 1, M, M['mailc'], (DW, DH)); link(PX, X0, DW, DH, M, M['steelp'], M['black'])
for x in (-4.28, -6.02, -8.95, -11.10): rib(x, WD, SP, RS, .09, .05, M['mail'], 20, foot=.02)
for s, W in ((1, WN), (-1, WS)):
    for c, w in W: [cyl('br', .009, WZ[1] - WZ[0], (c + (i - 1.5) * .20, s * (WD + .03), (WZ[0] + WZ[1]) / 2), M['brass'], seg=8) for i in range(4)]
for i, (c, s) in enumerate(((-5.35, 1), (-5.35, -1), (-10.10, -1))): empty(f'pane{i}', (c, s * (WD + .055), (WZ[0] + WZ[1]) / 2), (0, 0, 0 if s > 0 else 180))
for x in (-5.4, -7.7, -10.0):          # caged lamps down the middle
    z = SP + RS; lathe('cl', [(.10, 0), (.10, -.03), (.05, -.05), (0, -.05)], (x, 0, z), M['iron'], seg=20); sphere('clg', .062, (x, 0, z - .115), M['glow'], seg=18); [tube('clc', [(x + .055 * math.cos(a), .055 * math.sin(a), z - .04), (x + .085 * math.cos(a), .085 * math.sin(a), z - .12), (x, 0, z - .205)], .004, M['iron'], seg=1) for a in [k * math.pi / 3 for k in range(6)]]; lamp('POINT', (x, 0, z - .27), (1, .80, .54), 40, .08)
def board(n, x, s, w, h, z, m='dark'): box('bo', (w + .07, .03, h + .07), (x, s * (WD - .015), z), M[m], bevel=.010, grain=False); box('bo2', (w + .03, .036, h + .03), (x, s * (WD - .018), z), M['brass'], bevel=.004, grain=False); empty(n, (x, s * (WD - .038), z), (0, 0, 0 if s > 0 else 180))
# ---- telegraph desk, north, under the window
TX = -5.72; TY = WD - .36; box('td', (1.40, .68, .045), (TX, TY, .80), M['cherry'], bevel=.012, grain=False); box('tdb', (1.22, .50, .005), (TX, TY - .02, .8245), M['green'], bevel=.001, grain=False)
for q in (-1, 1): box('tp', (.36, .60, .76), (TX + q * .49, TY, .39), M['dark'], bevel=.010, grain=False); [box('tpd', (.31, .02, .20), (TX + q * .49, TY - .305, .16 + i * .235), M['maple'], bevel=.008, grain=False) for i in range(3)]; [sphere('tpk', .013, (TX + q * .49, TY - .322, .16 + i * .235), M['brass'], seg=12) for i in range(3)]
box('kb', (.24, .15, .022), (TX - .10, TY - .10, .838), M['dark'], bevel=.006, grain=False); [cyl('kp', .013, .03, (TX - .10 + a, TY - .10 + b, .862), M['brass'], seg=14) for a, b in ((-.08, .04), (-.08, -.04), (.03, 0))]; empty('key', (TX - .10, TY - .10, .850), (0, 0, 0))
box('sb', (.20, .13, .022), (TX + .24, TY + .10, .838), M['dark'], bevel=.006, grain=False); [cyl('sc', .026, .075, (TX + .20 + i * .07, TY + .10, .888), M['copper'], seg=20) for i in range(2)]; box('sa', (.17, .025, .012), (TX + .235, TY + .10, .934), M['brass'], bevel=.003)
cyl('lpp', .010, .30, (TX + .02, TY + .22, .97), M['brass'], seg=12); lathe('lpb', [(0, 0), (.055, 0), (.05, .012), (.012, .02), (0, .02)], (TX + .02, TY + .22, .823), M['brass'], seg=20); lathe('lph', [(.050, -.01), (.062, .0), (.062, .012), (.02, .055), (0, .06)], (TX + .02, TY + .22, 1.20), M['brass'], seg=20); empty('bulb', (TX + .02, TY + .22, 1.155), (0, 0, 0)); empty('guide', (TX + .50, TY + .02, .823), (0, 0, -18))
tube('wire', [(TX - .02, TY - .10, .83), (TX + .06, TY + .02, .828), (TX + .14, TY + .10, .83)], .004, M['copper'], seg=1); tube('wire2', [(TX + .30, TY + .12, .83), (TX + .42, TY + .26, .83), (TX + .52, WD - .02, .95), (TX + .54, WD - .02, SP)], .005, M['black'], seg=1)
model('wooden_stool_01', (TX - .05, 1.25, 0), 20, .92, budget=2000) if False else None
board('code', -7.06, 1, .86, 1.00, 1.50); board('halts', -8.28, 1, 1.24, .84, 1.50); board('fold', -9.92, 1, 1.56, .98, 1.46)
box('lg', (1.66, .13, .03), (-9.92, WD - .07, .90), M['maple'], bevel=.006, grain=False)
# ---- the model railway, south
MX, MY, ML, MD, MZ = -7.72, -1.76, 2.10, 1.14, .82; box('mt', (ML, MD, .05), (MX, MY, MZ - .028), M['dark'], bevel=.012, grain=False); box('mtr', (ML - .06, MD - .06, .10), (MX, MY, MZ - .10), M['cherry'], bevel=.008, grain=False); [box('ml', (.08, .08, MZ - .06), (MX + a * (ML / 2 - .10), MY + b * (MD / 2 - .10), (MZ - .06) / 2), M['cherry'], bevel=.010, grain=False) for a in (-1, 1) for b in (-1, 1)]
for q in (-1, 1): box('me', (ML, .025, .05), (MX, MY + q * (MD / 2 - .012), MZ + .012), M['cherry'], bevel=.006); box('me', (.025, MD - .05, .05), (MX + q * (ML / 2 - .012), MY, MZ + .012), M['cherry'], bevel=.006, grain=False)
n, m = 44, 24; v = []; f = []; q = random.Random(9); pk = [(-.92, .46, .17, .20), (-.62, .50, .10, .16), (.94, .48, .15, .22), (.60, .52, .08, .15), (-.98, -.46, .06, .12)]     # snowy ground with hills in the corners
for i in range(n + 1):
    for j in range(m + 1): x, y = (i / n - .5) * (ML - .05), (j / m - .5) * (MD - .05); h = sum(a * math.exp(-((x - px) ** 2 + (y + py) ** 2) / (2 * (w * .55) ** 2)) for px, py, a, w in pk) + .0025 * q.random(); v.append((MX + x, MY + y, MZ + .002 + h))
f = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]; mesh('ground', v, f, M['snow'], smooth=70); empty('railway', (MX, MY, MZ + .004), (0, 0, 180))
fir = flat('modelfir', (.03, .13, .07), .8)
for i in range(22):
    px, py, a, w = pk[i % 4]; x, y = px + q.uniform(-.13, .13), py + q.uniform(-.10, .04); x = max(-1.0, min(1.0, x)); y = max(-.52, min(.52, y)); h = q.uniform(.07, .13); z = MZ + sum(a2 * math.exp(-((x - p2) ** 2 + (y - 0 - q2) ** 2) / (2 * (w2 * .55) ** 2)) for p2, q2, a2, w2 in pk); lathe('fir', [(h * .30, 0), (h * .16, h * .34), (h * .24, h * .34), (h * .11, h * .66), (h * .17, h * .66), (0, h)], (MX + x, MY - y, z), fir, seg=9, smooth=20); lathe('firs', [(h * .13, h * .72), (0, h * 1.015)], (MX + x, MY - y, z + .002), M['snow'], seg=9, smooth=20)
board('order', -7.20, -1, .90, .66, 1.60); board('shuntrules', -8.32, -1, .90, .66, 1.60)
# ---- west end: letter racks, the middle one a door
o = pigeon('hiddendoor', -DW + .012, DW - .012, .03, DH - .02, 6, 9, M, (X0 + .05, 0, 0), .26, 5, 'move', .8); o['open_loc'] = (-.24, 1.30, 0); o['ghost'] = 1
B = box('hdb', (.03, 2 * DW - .024, DH - .01), (X0 - .205, 0, DH / 2 + .004), M['dark'], 'move', bevel=.004, grain=False); o2 = join('hiddendoor', [bpy.data.objects['hiddendoor'], B], 'move'); set_origin(o2, (X0, 0, 0)); o2['open_loc'] = (-.24, 1.30, 0); o2['ghost'] = 1
for s in (-1, 1): y0, y1 = (s * .66, s * 2.28) if s > 0 else (s * 2.28, s * .66); pigeon('rackw', y0, y1, .06, 1.98, 8, 9, M, (X0 + .28, 0, 0), .26, 11 + s, 'static', .72); box('rkt', (.30, 1.68, .05), (X0 + .15, s * 1.47, 2.02), M['cherry'], bevel=.010, grain=False)
box('rkh', (.30, 1.34, .05), (X0 + .15, 0, DH + .03), M['cherry'], bevel=.010, grain=False)
# ---- sacks, trunks, skis, a birdcage
def sack(at, h, rr, seed, lie=False):
    q = random.Random(seed); o = lathe('sack', [(0, 0), (rr * .80, 0), (rr, h * .14), (rr * 1.02, h * .42), (rr * .78, h * .72), (rr * .26, h * .86), (rr * .20, h * .90), (rr * .36, h * .99), (rr * .30, h), (0, h * .97)], (0, 0, 0), M['sack'], seg=20, smooth=80)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .07 * math.sin(3 * a + seed) + .05 * math.sin(5 * a + v.co.z * 14 + seed); v.co.x *= k; v.co.y *= k * (1 + .06 * q.uniform(-1, 1))
    t = tube('stie', [(rr * .24 * math.cos(a), rr * .24 * math.sin(a), h * .885) for a in [k * math.pi / 4 for k in range(8)]], .010, M['red'], seg=1, cyclic=True); o = join('sack', [o, t], 'static'); o.location = at; o.rotation_euler = (rad(82) if lie else 0, 0, q.uniform(0, 6.28))
for i, (x, y, h, rr) in enumerate(((-4.62, -2.02, .74, .26), (-5.12, -2.10, .66, .24), (-4.66, -1.52, .60, .23), (-10.72, -1.98, .76, .27), (-10.20, -2.08, .64, .24), (-9.70, -2.12, .58, .22))): sack((x, y, 0), h, rr, i + 3)
model('vintage_suitcase', (-4.62, 1.96, 0), 88, .95, budget=2600); parcel((-4.62, 1.96, .22 * .95 + .02), (.42, .34, .22), M, 12); parcel((-4.60, 1.98, .47), (.26, .22, .14), M, -20)
parcel((-9.55, WD - .30, 0), (.50, .40, .34), M, 5); parcel((-10.08, WD - .28, 0), (.42, .36, .44), M, -4); parcel((-9.58, WD - .30, .345), (.34, .28, .20), M, -12); model('wooden_crate_01', (-10.70, WD - .36, 0), 90, .92, budget=2400); parcel((-10.70, WD - .36, .40), (.36, .30, .20), M, 9)
for q in (-1, 1): o = extrude('ski', [(-.045, 0), (.045, 0), (.045, 1.60), (.02, 1.78), (-.02, 1.78), (-.045, 1.60)], .014, (-8.90 + q * .055, -WD + .155, .004), M['maple'], rot=(90, 0, 0), bevel=.003); o.rotation_euler.x += rad(3)
for x in (-7.5,): rackn = [cyl('rk', .007, 5.0, (x, 1 * (WD - .05 - .085 * i), 2.02 + .0), M['brass'], seg=8, rot=(0, 90, 0)) for i in range(5)] if False else None
empty('spawn', (-4.9, 0, 0), (0, 0, 90))
for c, s, p, col in ((-5.35, 1, 22, (.50, .64, 1)), (-5.35, -1, 9, (.62, .66, .9)), (-10.10, -1, 9, (.62, .66, .9))): lamp('AREA', (c, s * (WD + .42), 1.5), col, p, .8, (90 * s, 0, 0), .7)
lamp('AREA', (-7.7, 0, 2.6), (1, .84, .62), 34, 5.6, (0, 0, 0), 2.2); lamp('POINT', (MX, -1.5, 1.85), (1, .80, .54), 9, .15); lamp('POINT', (-8.3, 1.6, 1.9), (1, .80, .54), 8, .15); lamp('POINT', (-9.9, 1.6, 1.8), (1, .80, .54), 6, .15); lamp('POINT', (PX + .3, 0, 1.6), (1, .7, .42), 4, .1)
finish_room('train_mail', 2048, 224)
