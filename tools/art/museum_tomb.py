"""Midnight Museum, section 2: the painted tomb."""
from mus import *; from mus import _finish
random.seed(62); reset(); X0, X1, W, H = -11.2, -4.2, 2.9, 3.3; CX = (X0 + X1) / 2
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 2.7, *a, **q)
import mus; mus.lamp = lamp
wallm = tex('sandstone_blocks_05', 2.2, tint=(.62, .47, .30), key='tombwall', nor=1.0); floor = tex('slab_tiles', 2.0, tint=(.48, .36, .22), key='tombfloor', nor=.8); plain = tex('rock_pitted_mossy', 1.6, tint=(.60, .45, .28), key='tombplain', nor=.7); sky = picture('tombsky', f'{G}/mus_sky.png', .85); sky['tile'] = 1.9; signs = picture('tombsigns', f'{G}/mus_signs.png', .85); signs['tile'] = 1.05; fr = picture('tombfrieze', f'{G}/mus_frieze.png', .85)
gold = flat('gold', (.95, .66, .22), .25, 1.0); blue = flat('lapis', (.02, .07, .24), .45); teal = flat('tealpaint', (.02, .24, .22), .6); redp = flat('redpaint', (.40, .07, .03), .75); cream = flat('creampaint', (.76, .66, .46), .8); black = flat('blackstone', (.030, .032, .036), .28); bronze = flat('bronze', (.34, .20, .08), .4, 1.0); coal = flat('coal', (.02, .018, .016), .95)
EW, EH, DW, DH = .58, 2.02, .62, 2.12
slab(X0, X1, -W, W, 0, floor); slab(X0, X1, -W, W, H, sky, up=False, name='ceil')
wall('x', X1, -W, W, 0, H, wallm, [(-EW, EW, 0, EH)], face=-1); wall('x', X0, -W, W, 0, H, wallm, [(-DW, DW, 0, DH)], face=1); wall('y', W, X0, X1, 0, H, wallm, face=-1); wall('y', -W, X0, X1, 0, H, wallm, face=1)
# painted procession right round the room
Z0, Z1 = 1.02, 2.42; P = (Z1 - Z0) * 4
mural('y', W, X0, X1, Z0, Z1, fr, -1, P, 0); mural('y', -W, X0, X1, Z0, Z1, fr, 1, P, .25)
for x, f, w in ((X1, -1, .78), (X0, 1, .98)): [mural('x', x, a, b, Z0, Z1, fr, f, P, .1 * k) for k, (a, b) in enumerate(((-W, -w), (w, W)))]
for ax, p, a0, a1, f, gp in (('y', W, X0, X1, -1, ()), ('y', -W, X0, X1, 1, ()), ('x', X1, -W, W, -1, [(-.77, .77)]), ('x', X0, -W, W, 1, [(-.97, .97)])):
    run(ax, p, a0, a1, Z0 - .035, .09, .035, plain, f, bevel=.008, gaps=gp); run(ax, p, a0, a1, Z1 + .035, .09, .035, plain, f, bevel=.008, gaps=gp); run(ax, p, a0, a1, .10, .20, .05, plain, f, bevel=.012, gaps=gp)
    run(ax, p, a0, a1, H - .12, .24, .11, plain, f, bevel=.02); run(ax, p, a0, a1, H - .28, .07, .07, redp, f, bevel=.012)
# signs on the beams, painted columns
for x in (-6.55, -8.85): box('bm', (.36, 2 * W - .02, .20), (x, 0, H - .098), signs, bevel=0, grain=False)
for x in (-6.55, -8.85):
    for q in (-1, 1):
        y = q * (W - .34); lathe('cb', [(0, 0), (.262, 0), (.262, .10), (.24, .13), (0, .13)], (x, y, 0), plain, seg=36); shaft(x, y, .13, 2.42, .205, .180, signs, 1.05, bulge=.012)
        for z, m in ((2.40, gold), (2.44, blue), (2.48, redp), (.13, blue), (.17, gold)): ring(.225 if z < 1 else .200, .05, z, (x, y, 0), m, h=.036)
        lathe('cap', [(.175, 2.51), (.19, 2.60), (.25, 2.74), (.33, 2.84), (.335, 2.88), (0, 2.88)], (x, y, 0), teal, seg=36); lathe('capr', [(.325, 2.835), (.345, 2.845), (.345, 2.885), (.325, 2.89)], (x, y, 0), gold, seg=36); box('cab', (.36, .36, .225), (x, y, 2.99), plain, bevel=.012, grain=False)
        for k in range(12): a = k * math.pi / 6; extrude('lf', [(-.030, 0), (.030, 0), (.018, .13), (0, .19), (-.018, .13)], .006, (x + .238 * math.cos(a), y + .238 * math.sin(a), 2.60), gold, rot=(90 - 22, 0, 90 + math.degrees(a))) if 0 else None
# way in, and the way on: a stone slab with a winged sun that sinks into the floor
for q in (-1, 1): box('ej', (.16, .20, EH + .02), (X1 - .08, q * (EW + .10), EH / 2 + .01), plain, bevel=.016, grain=False)
box('el', (.22, 2 * EW + .56, .26), (X1 - .11, 0, EH + .15), signs, bevel=0); box('el2', (.27, 2 * EW + .70, .07), (X1 - .135, 0, EH + .315), plain, bevel=.016)
for q in (-1, 1): box('dj', (.20, .32, DH + .02), (X0 + .10, q * (DW + .16), DH / 2 + .01), signs, bevel=0, grain=False)
box('dl', (.24, 2 * DW + .64, .30), (X0 + .12, 0, DH + .17), signs, bevel=0); extrude('dc', [(0, 0), (.24, 0), (.27, .10), (.36, .19), (.36, .24), (0, .24)], 2 * DW + .74, (X0, 0, DH + .32), plain, rot=(90, 0, 0), smooth=40)
PX = X0 - .70
for q in (-1, 1): wall('y', q * DW, PX, X0, 0, DH, plain, face=-q)
slab(PX, X0, -DW, DW, DH, plain, up=False); slab(PX, X0, -DW, DW, 0, floor); dx = X0 - .10; fx = dx + .06
D = [box('sd', (.12, 2 * DW - .008, DH - .006), (dx, 0, DH / 2), plain, 'move', bevel=.004, grain=False), lathe('sun', [(0, 0), (.19, 0), (.19, .030), (.15, .040), (0, .042)], (fx, 0, 1.42), gold, 'move', 40, (0, 90, 0)), lathe('sunr', [(.215, 0), (.24, 0), (.24, .02), (.215, .02)], (fx, 0, 1.42), redp, 'move', 40, (0, 90, 0))]
for q in (-1, 1):
    for r, (n, m) in enumerate(((9, gold), (7, blue), (5, teal))):
        for k in range(n): t = k / 9; L = .15 - .03 * r; y0 = q * (.25 + t * .33); z0 = 1.46 + .10 * t - r * .055; D.append(box('fe', (.010, .030, L), (fx + .005 + .004 * (2 - r), y0, z0 - L / 2 + .03), m, 'move', bevel=.003, rot=(-q * (8 + 16 * t), 0, 0), grain=False))
for z in (.34, .40, 1.86, 1.92): D.append(box('sb', (.012, 2 * DW - .16, .026), (fx + .006, 0, z), (redp, blue, blue, redp)[(.34, .40, 1.86, 1.92).index(z)], 'move', bevel=.003))
o = join('slabdoor', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 0, -DH - .02)
# cats that guard it
for q in (-1, 1): box('cp', (.62, .62, .62), (X0 + .52, q * 1.62, .31), signs, bevel=0, grain=False); box('cpt', (.68, .68, .07), (X0 + .52, q * 1.62, .655), plain, bevel=.012); model('concrete_cat_statue', (X0 + .50, q * 1.62, .69), 90 , 3.3, budget=7000)
# the stone alphabet, north wall
AX_, AZ = -5.38 - .35, 1.60; box('al', (1.36, .12, 1.52), (AX_, W - .06, AZ), plain, bevel=.02, grain=False); empty('letters', (AX_, W - .1215, AZ)); 
# maze, north wall
MX = -9.95 + .25; MX = -10.02 + .22; box('mz', (1.36, .12, 1.36), (-9.86, W - .06, 1.52), plain, bevel=.02, grain=False); empty('maze', (-9.86, W - .1215, 1.52))
# three stands for the pyramid, south wall
TX = -7.70; box('tb', (1.72, .62, .60), (TX, -W + .48, .30), wallm, bevel=.012); box('tt', (1.84, .72, .10), (TX, -W + .48, .65), plain, bevel=.016); empty('pyramid', (TX, -W + .50, .701), (0, 0, 180))
# the sleeping king's painted case
KX, KY = -9.95, -W + .66; box('kb', (1.96, .82, .16), (KX, KY, .08), plain, bevel=.012); box('ks', (1.80, .68, .42), (KX, KY, .37), signs, bevel=0); box('kt', (1.90, .76, .05), (KX, KY, .605), gold, bevel=.010)
def lid(cx, cy, z):
    prof = [(-.84, .14), (-.80, .20), (-.70, .21), (-.62, .17), (-.55, .21), (-.44, .30), (-.20, .285), (.20, .22), (.55, .17), (.72, .165), (.80, .185), (.86, .17)]; v = []; f = []; n = 14; hs = [.10, .15, .17, .15, .15, .20, .20, .17, .14, .15, .20, .17]
    for (x, w), h in zip(prof, hs):
        for k in range(n + 1): a = math.pi * k / n; v.append((cx + x, cy + w * math.cos(a), z + h * math.sin(a)))
    for i in range(len(prof) - 1):
        for k in range(n): q = i * (n + 1) + k; f.append((q, q + n + 1, q + n + 2, q + 1))
    m = len(v); v += [(cx + prof[0][0] - .012, cy, z + .05), (cx + prof[-1][0] + .012, cy, z + .07)]; f += [(m, k, k + 1) for k in range(n)]; e = (len(prof) - 1) * (n + 1); f += [(m + 1, e + k + 1, e + k) for k in range(n)]
    o = mesh('lid', v, f, blue, smooth=60); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    # gold bands follow the shape
    for x, w, h in ((-.20, .290, .205), (-.02, .258, .192), (.16, .232, .180), (.34, .206, .164), (.52, .180, .150), (.68, .172, .152)):
        vv = []; ff = []
        for s in (-.022, .022):
            for k in range(n + 1): a = math.pi * k / n; vv.append((cx + x + s, cy + w * math.cos(a), z + h * math.sin(a) + .003))
        ff = [(k, n + 1 + k, n + 2 + k, k + 1) for k in range(n)]; b = mesh('bd', vv, ff, gold, smooth=60); b.data.flip_normals() if b.data.polygons[n // 2].normal.z < 0 else None
    fx, fz = cx - .66, z + .165; sphere('kf', .105, (fx, cy, fz), gold, seg=26, scale=(1.18, .92, .72)); [sphere('ke', .017, (fx - .01, cy + q * .038, fz + .068), black, seg=12, scale=(.7, 1.2, .5)) for q in (-1, 1)]; sphere('kn', .016, (fx + .028, cy, fz + .078), gold, seg=12, scale=(1.5, .8, .9)); box('kbd', (.13, .034, .034), (fx + .155, cy, fz + .045), blue, bevel=.008, rot=(0, 14, 0))
    for q in (-1, 1):
        for i in range(5): box('nm', (.036, .020, .030), (fx - .10 + i * .062, cy + q * (.115 + .018 * (i > 2)), fz + .012), (gold, blue)[i % 2], bevel=.005) if 0 else None
        box('arm', (.30, .052, .040), (cx - .36, cy + q * .035, z + .218), gold, bevel=.012, rot=(0, 0, q * 32)); cyl('crk', .012, .34, (cx - .40, cy - q * .10, z + .232), (redp, teal)[q > 0], seg=10, rot=(0, 90, -q * 12))
    lathe('col', [(.16, 0), (.27, .0), (.27, .012), (.16, .014)], (cx - .47, cy, z + .20), teal, seg=30) if 0 else None
lid(KX, KY, .628)
# treasure for the journey
model('brass_vase_01', (-5.02, -W + .32, 0), 0, 1.15, budget=5000); model('brass_vase_03', (-5.30, -W + .26, 0), 0, 2.4, budget=2600); model('ceramic_vase_02', (-4.62, -W + .40, 0), 40, 1.7, budget=4000); model('treasure_chest', (-5.32, -W + .30, 0), 180, .9, budget=5500) if 0 else None
model('ceramic_vase_02', (-7.75, W - .30, 0), 90, 1.35, budget=4000); model('antique_ceramic_vase_01', (-7.35, W - .28, 0), 0, 1.15, budget=4000); model('brass_vase_03', (-8.10, W - .24, 0), 30, 1.9, budget=2600)
# fire bowls: gold dishes on tall stands
for i, (x, y) in enumerate(((-4.62, 2.42), (-10.72, 2.52), (-4.72 - .0, -1.42 - .0), (-8.32 - .33, -0) )):
    if i == 3: continue
    lathe('fb', [(0, 0), (.17, 0), (.17, .03), (.06, .07), (.028, .14), (.028, .92), (.05, .96), (.028, 1.0), (.05, 1.03), (.16, 1.09), (.21, 1.17), (.195, 1.17), (.14, 1.11), (0, 1.09)], (x, y, 0), bronze, seg=28); lathe('fc', [(0, 1.155), (.10, 1.150), (.185, 1.135)], (x, y, 0), coal, seg=22)
    for k in range(3): a = k * 2.1 + i; empty(f'flame_b{i}{k}', (x + .055 * math.cos(a), y + .055 * math.sin(a), 1.165), size=.15 - .02 * k)
    lamp('POINT', (x, y, 1.62), (1, .60, .26), 26, .10)
GX, GY = -5.15, 1.30 - 2.62; GX, GY = -5.62, -1.55; plinth(GX, GY, .98, .42, plain, gold); empty('guide', (GX, GY, .981), (0, 0, 130))
for x in (-5.4, -7.7, -10.0): lamp('POINT', (x, 0, H - .45), (1, .74, .44), 11, .15)
lamp('AREA', (AX_, W - .85, 2.75), (1, .78, .5), 9, 1.2, (-38, 0, 0), .1); lamp('AREA', (-9.86, W - .85, 2.75), (1, .78, .5), 9, 1.2, (-38, 0, 0), .1); lamp('POINT', (TX, -W + 1.1, 1.75), (1, .76, .48), 9, .1); lamp('POINT', (KX, KY + .3, 1.7), (1, .74, .44), 8, .1)
finish_room('museum_tomb', 2048, 224)
