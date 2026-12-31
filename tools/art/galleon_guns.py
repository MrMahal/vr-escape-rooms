"""Pirate Galleon, section 2: the gun deck, with the ports open on a moonlit cove."""
from ship import *
random.seed(72); reset(); M = mats(); r = random.Random(8)
X0, X1, W, H = -11.2, -4.2, 3.0, 2.62; DW, DH, PX = .60, 2.08, -11.9
PX3 = (-5.5, -7.7, -9.9); Z0, Z1 = .60, 1.28; hole = [(x - .40, x + .40, Z0, Z1) for x in PX3]
RB = (-4.80, -6.08, -7.12, -8.27, -9.33, -10.48)
decked(X0, X1, W, H, M, ribs=RB, ports=(hole, hole), low=M['redh'], knees=False)
for x in (-4.80, -8.27, -10.48): [knee(x, s, W, H, M['beam']) for s in (-1, 1)]
for x in PX3: [port(x, s, W, M, .80, Z0, Z1) for s in (-1, 1)]
backdrop('nightview', 26, -11.5, 18.4, 0, 360, (-9, 0, 0), picture('ship_vista_night', f'{G}/ship_vista_night.jpg', 1), n=80)      # only for pictures: the one in the game comes with the cabin and is shown from both decks
# east bulkhead with the way in, west bulkhead with the captain's door nailed shut
bulkhead(X1, W, H, -1, M['redb'], [(-DW, DW, 0, 2.12)]); bulkhead(X0, W, H, 1, M['redb'], [(-DW, DW, 0, DH)])
for x, f, h in ((X1, -1, 2.12), (X0, 1, DH)):
    for q in (-1, 1): box('dj', (.13, .15, h + .02), (x + f * .06, q * (DW + .075), h / 2 + .01), M['beam'], bevel=.016, grain=False)
    box('dl', (.15, 2 * DW + .40, .17), (x + f * .07, 0, h + .085), M['beam'], bevel=.018)
slab(PX, X0, -DW, DW, 0, M['deck']); slab(PX, X0, -DW, DW, DH, M['over'], up=False); wall('y', DW, PX, X0, 0, DH, M['up'], face=-1); wall('y', -DW, PX, X0, 0, DH, M['up'], face=1)
n = 6; w = 2 * DW / n
for i in range(n): o = box(f'plank{i}', (.045, w - .006, DH - .02), (X0 - .05, -DW + w * (i + .5), DH / 2 + .005), M['dark'], 'move', bevel=.005, grain=False); set_origin(o, (X0 - .05, -DW + w * (i + .5), DH / 2)); o['open_loc'] = (-.2, 0, -4)
for i, (z, a) in enumerate(((.55, 5), (1.12, -7), (1.66, 4))): o = join(f'cross{i}', [box('cr', (.035, 2 * DW + .34, .17), (0, 0, 0), M['spar'], 'move', bevel=.006)] + [sphere('nl', .014, (.020, q * (DW + .10) + e, b), M['iron'], 'move', 8) for q in (-1, 1) for e, b in ((0, .04), (.05, -.04))], 'move'); set_origin(o, (0, 0, 0)); o.location = (X0 + .136, 0, z); o.rotation_euler = (rad(a), 0, 0); o['open_loc'] = (-.2, 0, -4)
box('csg', (.03, .74, .24), (X0 + .017, 0, DH + .33), M['dark'], bevel=.008); empty('capsign', (X0 + .035, 0, DH + .33), (0, 0, 90))

# ---- the gun you load: in the middle of the deck, aimed at the nailed-up door
GX = -8.62; gun('bertha', (GX, 0, 0), 180, M, 'dyn'); empty('muzzle', (GX - 1.02, 0, .82), (0, 0, 90)); empty('vent', (GX + .39, 0, .985))
for q in (-1, 1): tube('tackle', [(GX - .30, q * .28, .50), (GX - .2, q * .7, .30), (GX + .5, q * .62, .05), (GX + .95, q * .55, .03)], .014, M['rope'], seg=1)
o = lathe('elev', [(0, -.012), (.020, -.012), (.020, .020), (0, .020)] if False else [(.085, -.010), (.105, -.010), (.105, .010), (.085, .010), (.085, -.010)], (0, 0, 0), M['brass'], 'dyn', 28, (90, 0, 0)); sp = [cyl('es', .008, .18, (0, 0, 0), M['brass'], 'dyn', 8, (0, a, 0)) for a in (0, 60, 120)] + [cyl('eh', .020, .05, (0, 0, 0), M['brass'], 'dyn', 14, (90, 0, 0)), cyl('ek', .012, .06, (.095, .03, 0), M['dark'], 'dyn', 10, (90, 0, 0))]
o = join('elevwheel', [o] + sp, 'dyn'); set_origin(o, (0, 0, 0)); o.location = (GX + .30, .315, .60); cyl('esh', .012, .12, (GX + .30, .27, .60), M['iron'], seg=10, rot=(90, 0, 0)); box('epl', (.34, .012, .20), (GX + .02, .252, .56), M['brass'], bevel=.003); empty('notches', (GX + .02, .260, .56), (0, 0, 180))

# ---- the other guns, run out through their ports
for i, (x, s) in enumerate(((-5.5, -1), (-9.9, -1), (-9.9, 1))):
    gun(f'gun{i}', (x, s * 2.02, 0), s * 90, M)
    for q in (-1, 1): tube('tk', [(x + q * .24, s * 2.0, .52), (x + q * .55, s * 2.45, .55), (x + q * .52, s * (W - .02), .62)], .013, M['rope'], seg=1)

# ---- gunner's shelf, north side, with the rules over it, and the range board opposite
SX, SW = -8.80, .92; box('sh', (SW, .34, .045), (SX, W - .20, .96), M['pale'], bevel=.010, grain=False)
for q in (-1, 1): box('sb', (.05, .26, .05), (SX + q * .38, W - .15, .92), M['iron'], bevel=.006); box('sb2', (.05, .03, .20), (SX + q * .38, W - .03, .84), M['iron'], bevel=.004)
for i in range(5): empty(f'load{i}', (SX + (i - 2) * .185, W - .20, .985), (0, 0, 0))
box('rul', (.98, .035, .60), (SX, W - .215, 1.60), M['dark'], bevel=.010, rot=(0, 0, 0)); empty('rules', (SX, W - .235, 1.60)); [box('hng', (.03, .19, .03), (SX + q * .36, W - .11, 1.42), M['iron'], bevel=.004) for q in (-1, 1)]; box('rng', (.98, .035, .66), (SX, -W + .205, 1.52), M['dark'], bevel=.010); [box('hng', (.03, .18, .03), (SX + q * .36, -W + .10, 1.36), M['iron'], bevel=.004) for q in (-1, 1)]; empty('range', (SX, -W + .225, 1.52), (0, 0, 180))
lathe('tub', [(0, .02), (.15, .02), (.15, 0), (.165, 0), (.19, .30), (.175, .30), (.155, .10), (0, .10)], (-7.52, .98, 0), M['pale'], seg=22)
for z in (.05, .25): lathe('tbh', [(.165 + z * .08, z - .015), (.175 + z * .08, z - .015), (.177 + z * .08, z + .015), (.166 + z * .08, z + .015)], (-7.52, .98, 0), M['iron'], seg=22)
lathe('tbs', [(0, .22), (.170, .22)], (-7.52, .98, 0), flat('drysand', (.52, .42, .28), .95), seg=22); empty('match', (-7.52, .98, .24)); 

# ---- chart on the south side, log book on a keg beside it
CX, CZ = -6.60, 1.50; box('chb', (.98, .04, .98), (CX, -W + .215, CZ), M['dark'], bevel=.010); [box('hng', (.03, .19, .03), (CX + q * .36, -W + .11, 1.22), M['iron'], bevel=.004) for q in (-1, 1)]; empty('chart', (CX, -W + .238, CZ), (0, 0, 180))
cask((-7.56, -W + .62, 0), M, .25, .72); empty('log', (-7.56, -W + .64, .735), (0, 0, 180 + 12))

# ---- map table under the north-east port
TX, TY = -5.95, 1.62; box('mt', (1.70, .92, .06), (TX, TY, .80), M['pale'], bevel=.014, grain=False); box('mta', (1.56, .78, .10), (TX, TY, .73), M['dark'], bevel=.008)
for q in (-1, 1): [box('ml', (.09, .09, .77), (TX + q * .74, TY + e * .36, .385), M['beam'], bevel=.012, grain=False) for e in (-1, 1)]; box('mr', (.06, .70, .08), (TX + q * .74, TY, .20), M['beam'], bevel=.01, grain=False)
box('mfr', (.98, .70, .010), (TX - .20, TY - .02, .834), M['dark'], bevel=.003); empty('map', (TX - .20, TY - .02, .841), (0, 0, 0)); empty('guide', (TX + .66, TY + .18, .83), (0, 0, 20)); lamp6((TX - .76, TY + .36, .83), M, .26)
model('wooden_stool_01', (-6.72, .78, 0), 30, 1.0, budget=2000)

# ---- where the torn pieces hide
hammock((-4.62, .82, 1.92), (-4.62, 2.74, 1.86), .52, M); empty('spot0', (-4.62, 1.72, 1.18), (0, 0, 90))
b = model('wooden_bucket_01', (-10.62, -1.42, 0), 30, .92, budget=2400); empty('spot1', (-10.62, -1.42, .20))
model('wine_barrel_01', (-4.68, -2.42, 0), 15, .96, budget=3200); empty('spot2', (-4.70, -2.36, .808)); model('brass_goblets', (-4.62, -2.52, .803), 40, .42, budget=2400)
coil((-7.02, -1.62, 0), .23, M, 5, 3, .019, (-7.4, -1.8)); empty('spot3', (-7.02, -1.62, .075))
empty('spot4', (-5.5, -1.60, .985)); empty('spot5', (-10.48, .72, 2.04)); lamp6((-10.48, .95, 1.88), M, .30, H - .20)
model('wooden_crate_01', (-10.72, 1.02, 0), 84, 1.0, budget=2600); empty('spot6', (-10.70, 1.04, .42)); boot((-4.52, -1.62, 0), 200, M); boot((-4.70, -1.55, 0), 170, M); empty('spot7', (-4.70, -1.55, .36))

# cargo and clutter
model('wine_barrel_01', (-10.78, 2.42, 0), 80, .96, budget=3200); cask((-10.80, -2.44, 0), M, .28, .76); sack((-10.70, -1.94, 0), M, .46, .2, 3)
for x in (-6.08, -9.33): hank((x, W - .24, 1.92), M, .34, .10, 4, (0, -1)); cyl('pn', .011, .10, (x, W - .20, 1.93), M['brass'], seg=8, rot=(90, 0, 0))
for i in range(4):      # shot racks: round shot in a plank with holes
    pass
for (x, y, a) in ((-8.80, -W + .30, 0), (-6.60, -W + .24, 0)): box('rk', (.92, .17, .07), (x, y, .32), M['dark'], bevel=.01); [sphere('sht', .060, (x + (i - 3) * .128, y, .372), M['iron'], seg=14) for i in range(7)]; [box('rkf', (.05, .15, .29), (x + q * .40, y, .145), M['beam'], bevel=.006, grain=False) for q in (-1, 1)]
LN = ((-6.08, -.35, 1.98), (-9.33, .55, 1.98), (-9.33, -1.35, 1.98), (-7.12, 1.35, 2.0))
for x, y, z in LN: lamp6((x, y, z), M, .32, H - .20)
empty('spawn', (-4.7, 0, 0), (0, 0, 90))
# light: the moon is to the north, fires ashore to the south
for x in PX3: lamp('AREA', (x, W + .55, 1.05), (.50, .66, 1), 46, .8, (90, 0, 0), .66); lamp('AREA', (x, -W - .55, 1.05), (.55, .62, .95), 20, .8, (-90, 0, 0), .66)
for x, y, z in LN: lamp('POINT', (x, y, z - .06), (1, .66, .34), 44, .10)
lamp('POINT', (-10.48, .95, 1.80), (1, .66, .34), 20, .08); lamp('POINT', (TX - .70, TY + .20, 1.12), (1, .66, .34), 12, .06); lamp('AREA', (-7.7, 0, 2.3), (1, .78, .55), 28, 4.0, (0, 0, 0), 2.5); lamp('POINT', (CX, -1.8, 2.0), (1, .76, .5), 14, .2); lamp('POINT', (SX, 1.9, 2.0), (1, .76, .5), 14, .2); lamp('POINT', (SX, -1.9, 2.0), (1, .76, .5), 11, .2); lamp('POINT', (PX + .3, 0, 1.6), (1, .7, .42), 4, .1)
finish_room(bpy.data.objects.remove(bpy.data.objects['nightview']) or 'galleon_guns', 2048, 224)
