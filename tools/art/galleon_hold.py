"""Pirate Galleon, section 1: the cargo hold."""
from ship import *
random.seed(71); reset(); M = mats(); r = random.Random(7)
X0, X1, W, H = -3.5, 3.5, 2.9, 2.75; DW, DH, PX = .60, 2.12, -4.2          # hidden door: half width, height, end of the passage
HOLE = (-1.15, .35, -.66, .66)                                             # cargo hatch
decked(X0, X1, W, H, M, ribs=(-3.38, -2.42, -.02 - .33, .62, 1.0 + .72, 2.72, 3.40)[0:1] + (-2.42, .52, 1.62, 2.66), hole=HOLE, beams=(-3.36, -2.42, -1.36, .52, 1.62, 2.66), knees=False)
for x in (-2.42, 1.62): [knee(x, s, W, H, M['beam']) for s in (-1, 1)]
grating(*HOLE, H, M)
o = slab(-10, 9, -9, 9, 9.0, flat('moonskyc', (.010, .022, .070), 1), up=False, name='moonsky'); o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1      # night above the hatch
s = plane('sky', 9, 9, (-.4, 0, H + 3.4), picture('shipup', f'{G}/ship_up.png', 1), 'dyn', rot=(90, 0, 0)); s['unlit'] = 1; s['nobake'] = 1; s.visible_shadow = s.visible_diffuse = False
# west bulkhead with the way through hidden in its planking
bulkhead(X0, W, H, 1, M['up'], [(-DW, DW, 0, DH)]); bulkhead(X1, W, H, -1, M['up'])
D = [wall('x', X0 - .004, -DW, DW, 0, DH, M['up'], kind='move', face=1), box('hdb', (.05, 2 * DW + .06, DH + .02), (X0 - .034, 0, DH / 2 + .01), M['dark'], 'move', bevel=0, grain=False)]
o = join('hiddendoor', D, 'move', (X0 - .03, 0, 0)); o['open_loc'] = (0, 0, -30)      # out of sight while the light behind it is worked out, or the moon would mark it blue and give it away
slab(PX, X0, -DW, DW, 0, M['deck']); slab(PX, X0 - .16, -DW, DW, DH, M['over'], up=False); wall('y', DW, PX, X0, 0, DH, M['up'], face=-1); wall('y', -DW, PX, X0, 0, DH, M['up'], face=1)
for z in (.42, 1.55): [box('bw', (.05, W - DW - .22, .14), (X0 + .025, s * (DW + (W - DW) / 2 - .02), z), M['beam'], bevel=.012) for s in (-1, 1)]     # wales either side; the hidden part has none, if you look
for s in (-1, 1): box('bp', (.14, .16, H - .2), (X0 + .07, s * (DW + .22), (H - .2) / 2), M['beam'], bevel=.016, grain=False)

# ---- cannonball chute, south side: a slotted board in a frame, a shelf of buckets under it
CX, CY, CZ, CW, CH = -1.36, -W + .30, 1.36, 1.56, 1.40
box('cbk', (CW, .05, CH), (CX, CY - .03, CZ), M['pale'], bevel=.006)
for q in (-1, 1): box('cfr', (.09, .15, CH + .74), (CX + q * (CW / 2 + .04), CY + .02, CZ - .37 + .06), M['beam'], bevel=.014, grain=False)
box('cft', (CW + .26, .17, .10), (CX, CY + .02, CZ + CH / 2 + .05), M['beam'], bevel=.016); box('csh', (CW + .16, .36, .05), (CX, CY + .10, .36), M['beam'], bevel=.012); empty('chute', (CX, CY - .003, CZ), (0, 0, 180)); empty('buckets', (CX, CY + .12, .386), (0, 0, 180))
for q in (-1, 1): box('cfoot', (.09, .34, .34), (CX + q * (CW / 2 + .02), CY + .09, .17), M['beam'], bevel=.012, grain=False)

# ---- sea chest and the board of keys
KX = 1.12; chest('chest', (KX, -W + .50, 0), 0, M, open_rot=68); box('kb', (1.10, .035, .60), (KX, -W + .20, 1.56), M['dark'], bevel=.010); box('kbt', (1.18, .06, .05), (KX, -W + .21, 1.885), M['beam'], bevel=.010); box('kbb', (1.18, .06, .05), (KX, -W + .21, 1.235), M['beam'], bevel=.010)
for i in range(9): x, z = KX + ((i - 2) * .20 if i < 5 else (i - 6.5) * .20 * 1.12), 1.80 if i < 5 else 1.50; cyl('hk', .006, .045, (x, -W + .235, z), M['brass'], seg=8, rot=(90, 0, 0)); sphere('hkt', .010, (x, -W + .258, z), M['brass'], seg=8); empty(f'key{i}', (x, -W + .245, z - .004), (0, 0, 180))

# ---- the cook's counter, north side: cask with a tap, drain, two jugs, scale
GX0, GX1, GY = -2.72, .46, W - .46; box('gt', (GX1 - GX0, .74, .06), ((GX0 + GX1) / 2, GY, .90), M['pale'], bevel=.012, grain=False); box('gf', (GX1 - GX0 - .10, .03, .16), ((GX0 + GX1) / 2, GY - .342, .79), M['dark'], bevel=.006)
for x in (GX0 + .07, (GX0 + GX1) / 2, GX1 - .07): [box('gl', (.09, .09, .87), (x, GY + q * .30, .435), M['beam'], bevel=.012, grain=False) for q in (-1, 1)]
box('gsh', (GX1 - GX0 - .1, .62, .04), ((GX0 + GX1) / 2, GY, .30), M['dark'], bevel=.008)
TX = GX0 + .50; cask((TX, GY + .30, 1.34), M, .27, .54, (90, 0, 0)); [box('gcr', (.08, .44, .16), (TX + q * .17, GY + .05, 1.0), M['beam'], bevel=.012, grain=False) for q in (-1, 1)]
ty = GY + .30 - .54; cyl('tap', .015, .15, (TX, ty - .06, 1.20), M['brass'], seg=12, rot=(90, 0, 0)); cyl('tap2', .012, .07, (TX, ty - .125, 1.175), M['brass'], seg=12); sphere('tap4', .020, (TX, ty - .125, 1.205), M['brass'], seg=12); box('tap3', (.085, .014, .014), (TX, ty - .125, 1.231), M['brass'], bevel=.004); empty('tap', (TX, ty - .125, 1.14))
lathe('drn', [(0, .004), (.17, .004), (.19, .035), (.205, .036), (.205, 0), (0, 0)], (TX + .62, GY - .06, .932), M['iron'], seg=28); [box('drg', (.012, .32 * math.sqrt(1 - (q / 4) ** 2), .012), (TX + .62 + q * .042, GY - .06, .946), M['brass'], bevel=.002, grain=False) for q in (-3, -2, -1, 0, 1, 2, 3)]; empty('drain', (TX + .62, GY - .06, .95))
for i, x in enumerate((TX + 1.16, TX + 1.56)): lathe('mat', [(0, .010), (.12, .010), (.125, 0)], (x, GY - .06, .93), M['dark'], seg=24); empty(f'jug{i}', (x, GY - .06, .941))
SX = GX1 - .44; box('scb', (.34, .30, .05), (SX, GY + .02, .955), M['beam'], bevel=.012); cyl('scp', .016, .10, (SX, GY - .02, 1.02), M['brass'], seg=12); lathe('scd', [(0, 0), (.14, 0), (.155, .012), (.155, .022), (.13, .014), (0, .014)], (SX, GY - .02, 1.06), M['brass'], seg=32); box('scv', (.05, .05, .50), (SX, GY + .15, 1.22), M['beam'], bevel=.008, grain=False); empty('scale', (SX, GY - .02, 1.076)); lathe('scf', [(0, 0), (.135, 0), (.135, .03), (.12, .034), (0, .034)], (SX, GY + .125, 1.56), M['brass'], seg=36, rot=(90, 0, 0)); empty('dial', (SX, GY + .088, 1.56), (0, 0, 0))
box('gsn', (.86, .03, .34), (TX + 1.10, W - .19, 1.62), M['dark'], bevel=.008); empty('grogsign', (TX + 1.10, W - .207, 1.62), (0, 0, 0)); 
for i, (x, h) in enumerate(((GX0 + .22, .3), (-1.0, .34), (-.40, .28), (.12, .3))): cask((x, GY + .02, .32), M, .17 + .02 * (i % 2), .40)
sack((-1.62, GY, .32), M, .38, .19, 3); model('wooden_bucket_01', (TX + .62, GY - .02, .32), 40, .80, budget=2200)

# ---- the way you came down, the mast, and the cargo
ladder(X1 - .10, 1.25, 1.95, H + .02, M, .75); box('lhc', (.80, .86, .038), (X1 - .42, 1.60, H - .023), M['dark'], bevel=.008)
cyl('mast', .235, H + .02, (2.42, 0, H / 2), M['spar'], seg=28, r2=.215)
for z in (.30, 1.05, 2.05): lathe('mb', [(.225, -.03), (.246, -.03), (.246, .03), (.225, .03)], (2.42, 0, z), M['iron'], seg=28)
lathe('mc', [(.23, 0), (.36, 0), (.34, .10), (.23, .12)], (2.42, 0, 0), M['beam'], seg=10, smooth=10); hank((2.42 - .245, .02, 1.62), M, face=(-1, 0)); cyl('mp', .012, .14, (2.42 - .27, .02, 1.63), M['brass'], seg=8, rot=(0, 90, 0))
model('wine_barrel_01', (3.02, -2.18, 0), 30, 1.0, budget=3200); model('wine_barrel_01', (2.18, -2.36, 0), 140, .92, budget=3200); cask((2.62, -2.30, .87), M, .22, .50); model('wooden_crate_01', (3.02, -1.22, 0), 8, 1.0, budget=2600); sack((2.98, -.70, 0), M, .50, .21, 4); sack((2.92, -1.20, .42) if False else (3.12, -.36, 0), M, .44, .19, 5)
model('wooden_crate_02', (2.32, 2.30, 0), -6, 1.0, budget=2600); model('wine_barrel_01', (1.50, 2.36, 0), 75, .95, budget=3200); cask((1.50, 2.36, .83), M, .20, .42); sack((1.02, 2.42, 0), M, .52, .22, 6); coil((.92, 1.86, 0), .22, M, 4, 2, .018, (1.35, 1.72))
model('wine_barrel_01', (-3.02, -2.28, 0), 10, .98, budget=3200); coil((-2.92, -1.52, 0), .24, M, 5, 3, .019, (-2.5, -1.3)); model('wine_barrel_01', (.02, -2.42, 0), 200, .86, budget=3200); empty('guide', (.02, -2.40, .722), (0, 0, 180)); sack((-3.12, 1.72, 0), M, .46, .19, 9); sack((-3.10, 2.18, 0), M, .5, .20, 10)
for x, z in ((-2.42, 1.86), (2.66, 1.86)): hank((x, -W + .24, z), M, .36, .10, 4, (0, 1)); cyl('pn', .011, .10, (x, -W + .22, z + .01), M['brass'], seg=8, rot=(90, 0, 0))
# lanterns
LN = ((-2.42, .55, 2.02), (1.62, -.62, 2.02), (-.05, 2.32, 1.95), (1.62, 1.45, 2.05), (-2.42, -1.2, 2.02))
for i, (x, y, z) in enumerate(LN[:2] + LN[3:]): lamp6((x, y, z), M, .32, H - .20)
lamp6((GX1 - .10, GY + .16, .93), M, .30); lamp6((-3.02, -2.28, .820), M, .30)
empty('spawn', (1.55, .10, 0), (0, 0, 90))
# light: moon down the hatch, warm lanterns, a breath of sea light so the corners aren't black
lamp('AREA', (-.4, 0, H + 1.5), (.52, .66, 1), 210, 1.7, (0, 0, 0), 1.6); m = lamp('SUN', (0, 0, 9), (.60, .72, 1), 2.4, angle=1.5); m.rotation_euler = Vector((-.30, -.22, -1)).to_track_quat('-Z', 'Y').to_euler()
for x, y, z in LN[:2] + LN[3:]: lamp('POINT', (x, y, z - .06), (1, .66, .34), 46, .10)
lamp('POINT', (GX1 - .10, GY - .06, 1.16), (1, .64, .32), 14, .06); lamp('POINT', (-3.0, -2.10, 1.18), (1, .64, .32), 14, .06); lamp('AREA', (0, 0, 2.3), (1, .78, .55), 26, 3.0, (0, 0, 0)); lamp('POINT', (CX, -1.7, 2.1), (1, .74, .46), 17, .2); lamp('POINT', (KX, -1.7, 2.1), (1, .74, .46), 17, .2); lamp('POINT', (KX - .1, -1.15, 1.05), (1, .74, .46), 11, .2); lamp('POINT', (X0 - .4, 0, 1.6), (1, .7, .42), 4, .1)
finish_room('galleon_hold', 2048, 224)
