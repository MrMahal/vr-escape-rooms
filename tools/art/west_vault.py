"""Wild West Bank, section 3: the vault, which is half strongroom and half an old mine, with barn doors on Mustang Canyon."""
from west import *; from west import _finish
random.seed(143); reset(); X0, X1, W, H = -18.8, -11.9, W3, 3.15; M = mats(); wood, oak, gold, iron, rock, plank = M['wood'], M['oak'], M['gold'], M['iron'], M['rock'], M['plank']; BW, BH = 1.20, 2.50
slab(X0, X1, -W, W, 0, M['dirt']); slab(X0, X1, -W, W, H, M['rock'], up=False)
wall('y', W, X0, X1, 0, H, rock, face=-1); wall('y', -W, X0, X1, 0, H, rock, face=1); wall('x', X0, -W, W, 0, H, rock, [(-BW, BW, 0, BH)], face=1)
# the strongroom end: steel round the door, and deposit boxes
roundwall(X1, -1, -W, W, H, M['block']); hoop(X1 - .050, X1 + .040, MR - .002, MR + .15, M['dark']); hoop(X1 - .064, X1 - .048, MR + .010, MR + .034, gold); hoop(X1 - .064, X1 - .048, MR + .112, MR + .136, gold); slab(X1, X1 + .05, -.60, .60, 0, M['dark'])
for q in (-1, 1): y0, y1 = (1.42, 2.98) if q > 0 else (-2.98, -1.42); box('dbx', (.050, y1 - y0, 2.34), (X1 - .025, (y0 + y1) / 2, 1.28), M['dark'], bevel=.008, grain=False); w_ = 1.44; plane('dbp', w_, 2.20 * .0 + w_ / 1.2 * 1.0, (X1 - .0520, (y0 + y1) / 2, 1.66), M['boxes'], rot=(0, 0, -90)); plane('dbq', w_, w_ / 1.2 * .6, (X1 - .0520, (y0 + y1) / 2, .66), M['boxes'], rot=(0, 0, -90), uv=(0, .4, 1, 1))
# pit props, planks on the roof, and the boards behind each puzzle
for x in (-12.50, -15.63, -18.10): timber(x, W, H, M)
for i in range(7): y = -2.55 + i * .85; box('rp', (X1 - X0 - .1, .22, .035), ((X0 + X1) / 2, y, H - .018), plank, bevel=.005, rot=(0, 0, random.uniform(-.25, .25)))
board('y', W, -14.06, 1.62, 1.84, 1.24, M, -1); empty('lamp', (-14.06, W - .0625, 1.62)); board('y', W, -16.86, 1.60, 1.94, 1.48, M, -1); empty('mustangs', (-16.86, W - .0625, 1.60)); board('y', -W, -14.10, 1.56, 1.74, 1.36, M, 1); empty('bells', (-14.10, -W + .0625, 1.56), (0, 0, 180)); empty('steps', (-16.60, -W + .024, 1.68), (0, 0, 180)); box('stb', (1.02, .020, 1.22), (-16.60, -W + .010, 1.68), wood, bevel=.004, grain=False)
# gold by the door
pallet(-12.52, 2.38, 4, M, .92, .58); bars(-12.52, 2.38, .1005, 4, 1, 2, 5, M, 4); sack((-12.98, 2.16, 0), M, .44, .19, 4); pallet(-12.50, -2.34, -3, M, .92, .58); bars(-12.62, -2.34, .1005, -3, 1, 2, 3, M, 6); sack((-12.20, -2.20, .1005), M, .36, .15, 6); sack((-12.98, -2.54, 0), M, .48, .20, 5); sack((-12.94, -2.14, 0), M, .34, .16, 8)
# the old workings at the far end
minecart(-18.06, 2.34, 90, M, s=.92); [cyl('ral', .020, .01, (0, 0, -5), iron) for _ in ()]
for q in (-.24, .24): box('rl', (.045, 1.30, .050), (-18.06 + q * .92, 2.33, .045), iron, bevel=.006, grain=False)
for i in range(4): box('sl', (.92, .12, .040), (-18.06, 1.82 + i * .33, .014), plank, bevel=.006)
for m_, x, y, z, r_, t in (('picke_dirty_01', -15.28, W - .16, .36, 0, 8), ('rusted_spade_01', -15.28, -W + .14, .50, 180, -7)):
    o = model(m_, (x, y, z), r_, .95, budget=5000)
cask((-18.12, -2.34, 0), M, .32, .90); empty('guide', (-18.12, -2.33, .8805), (0, 0, 120)); box('cr', (.52, .44, .40), (-17.98, -2.72 + .02, .20), oak, bevel=.010, rot=(0, 0, 6)) if False else None; coil((-18.46, -1.98, 0), .19, M, 5, 3, .018)
r = random.Random(11)
for i in range(26):      # loose stones along the foot of the walls
    x = r.uniform(X0 + .2, X1 - .5); q = r.choice((-1, 1)); s = r.uniform(.05, .13); y = q * (W - r.uniform(.02, .16)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=s, location=(x, y, s * .35), rotation=(r.random() * 6, r.random() * 6, 0)); o = bpy.context.object; o.scale = (1.3, 1, .8); _finish(o, rock, 'static', 0, 'box', 50)
for x, y in ((-13.2, 0), (-16.9, 0)):      # miners' lanterns on hooks
    cyl('lk', .004, .36, (x, y, H - .18), iron, seg=6); model('Lantern_01', (x, y, H - .36 - .31), 20, 1.05, budget=6000); sphere('lf', .020, (x, y, H - .575), M['glow'], seg=10, scale=(1, 1, 1.5)); lamp('POINT', (x, y, H - .80), (1, .80, .56), 92, .09)
# the barn doors: red boards on long iron hinges, with daylight round the edges
for k, q in ((0, 1), (1, -1)):
    D = []; n = 6; w_ = BW / n
    for i in range(n): y = q * (w_ * (i + .5)); D.append(box('bp', (.034, w_ - .003, BH - .012), (X0 - .020, y, BH / 2 + .002), M['barn'], 'move', bevel=.003, grain=False))
    for z in (.24, BH / 2, BH - .24): D.append(box('bh', (.030, BW - .05, .15), (X0 + .012, q * BW / 2, z), M['barn'], 'move', bevel=.005, grain=False))
    for z0, z1, s in ((.31, BH / 2 - .07, 1), (BH / 2 + .07, BH - .31, 1)): L = math.hypot(BW - .16, z1 - z0); D.append(box('bd', (.026, L, .12), (X0 + .010, q * BW / 2, (z0 + z1) / 2), M['barn'], 'move', bevel=.005, rot=(q * math.degrees(math.atan2(z1 - z0, BW - .16)), 0, 0), grain=False))
    for z in (.24, BH - .24): D.append(box('bi', (.010, .72, .055), (X0 + .032, q * (BW - .38), z), iron, 'move', bevel=.003, grain=False)); D += [sphere('bn', .014, (X0 + .037, q * (BW - .12 - i * .25), z), iron, 'move', seg=10) for i in range(3)]; D.append(cyl('bo', .020, .14, (X0 + .018, q * (BW - .012), z), iron, 'move', seg=12))
    D.append(tube('ba', [(X0 + .030, q * .10, 1.02), (X0 + .075, q * .10, 1.06), (X0 + .075, q * .10, 1.20), (X0 + .030, q * .10, 1.24)], .010, iron, 'move', seg=2)); o = join(f'barn{k}', D, 'move', (X0, q * BW, 0))
for q in (-1, 1): box('bj', (.17, .17, BH + .01), (X0 + .020, q * (BW + .085), BH / 2), plank, bevel=.012)
box('bl', (.19, 2 * BW + .62, .22), (X0 + .020, 0, BH + .11), plank, bevel=.014); box('bt', (.24, 2 * BW, .020), (X0 - .02, 0, .004), plank, bevel=.004)
shoe = [(.055 * math.sin(t), -.062 * math.cos(t) * 1.1) for t in np.linspace(rad(38), rad(322), 19)]; shoe += [(.034 * math.sin(t), -.040 * math.cos(t) * 1.1) for t in np.linspace(rad(318), rad(42), 19)]; extrude('hs', [(a * 1.5, -b * 1.5) for a, b in shoe], .014, (X0 + .124, 0, BH + .115), M['steel'], rot=(90, 0, 90))
# the porch: boards, a rail, and a lamp, with the whole canyon past it
XP = -20.95; slab(XP, X0, -2.6, 2.6, -.004, plank); [box('pe', s, p, plank, bevel=.006) for s, p in (((.06, 5.24, .26), (XP - .03, 0, -.135)), ((X0 - XP, .06, .26), ((X0 + XP) / 2, 2.63, -.135)), ((X0 - XP, .06, .26), ((X0 + XP) / 2, -2.63, -.135)))]
for y in (-2.56, -1.28, 0, 1.28, 2.56): box('pp', (.11, .11, 1.02 if abs(y) < 2 else 3.0), (XP + .06, y, .50 if abs(y) < 2 else 1.49), plank, bevel=.010)
for z in (.52, .98): box('pr', (.060, 5.1, .10), (XP + .06, 0, z), plank, bevel=.010); [box('pr', (X0 - XP - .1, .060, .10), ((X0 + XP) / 2, q * 2.56, z), plank, bevel=.010) for q in (-1, 1)]
box('pb', (.16, 5.5, .18), (XP + .06, 0, 3.06), plank, bevel=.012); [box('pq', (.08, .62, .08), (XP + .06, q * 2.32, 2.78), plank, bevel=.008, rot=(q * 45, 0, 0), grain=False) for q in (-1, 1)]; slab(XP - .30, X0, -2.95, 2.95, 3.16, M['pine'], up=False); slab(XP - .30, X0, -2.95, 2.95, 3.22, M['pine']); [box('pf', s, p, plank, bevel=.006) for s, p in (((.05, 5.96, .12), (XP - .32, 0, 3.17)),)]; [box('pj', (X0 - XP + .25, .07, .11), ((X0 + XP) / 2 - .12, y, 3.11), plank, bevel=.006) for y in (-2.0, -1.0, 0, 1.0, 2.0)]
wall('x', X0 - .06, -2.95, 2.95, -.26, 3.2, M['barn'], [(-BW - .10, BW + .10, -.3, BH + .12)], face=-1); [box('pw', (.07, .14, BH + .10), (X0 - .055, q * (BW + .070), BH / 2), plank, bevel=.008) for q in (-1, 1)]; box('pw', (.07, 2 * BW + .28, .14), (X0 - .055, 0, BH + .07), plank, bevel=.008); chair(-19.35, 2.10, 62, M, 'plank'); cactus(-20.55, -2.20, 0, M, .95)
empty('spawn', (-12.9, 0, 0))
heavens('west', 88, 272, -21, 56, 60.0, (-19.5, 0, 1.6), 4096, 56, 20); apron(M); cliff(M); brush(M); sundown(6.5, 1.2); lamp('AREA', (-23.0, 0, 4.6), (.84, .88, 1), 190, 5.0, (0, -52, 0), 5.0); lamp('AREA', (X0 - .30, 0, 1.3), (1, .62, .42), 60, 2.3, (0, -90, 0), 2.2)
lamp('AREA', (-14.06, W - .95, 2.86), (1, .86, .64), 28, 1.6, (-32, 0, 0), .15); lamp('AREA', (-16.86, W - .95, 2.86), (1, .86, .64), 28, 1.6, (-32, 0, 0), .15); lamp('AREA', (-14.10, -W + .95, 2.86), (1, .86, .64), 28, 1.5, (32, 0, 0), .15); lamp('AREA', (-16.60, -W + .95, 2.86), (1, .86, .64), 14, .9, (32, 0, 0), .15)
lamp('AREA', (-12.95, 0, 2.95), (1, .86, .64), 36, .15, (0, -28, 0), 4.6)
finish_room('west_vault', 2048, 192)
