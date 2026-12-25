"""Midnight Museum, section 3: the vault under the museum."""
from mus import *; from mus import _finish
random.seed(63); reset(); X0, X1, W, H = -18.8, -11.9, 2.9, 3.0; CX = (X0 + X1) / 2
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 3.9, *a, **q)
import mus; mus.lamp = lamp
plate = picture('vplates', f'{G}/mus_plates.png', .42, .35); plate['tile'] = 2.0; boxes = picture('vboxes', f'{G}/mus_boxes.png', .38, .3); boxes['tile'] = 1.6; boxesm = picture('vboxesm', f'{G}/mus_boxesm.png', .38, .3); boxesm['tile'] = 1.6; floor = tex('marble_01', 1.3, tint=(.17, .19, .23), key='vaultfloor', nor=.15); inlay = flat('brassinlay', (.62, .42, .15), .3, 1.0)
steel = flat('steel', (.40, .43, .47), .30, 1.0); dark = flat('gunmetal', (.050, .056, .066), .42, .3); gold = flat('gold', (.95, .66, .22), .22, 1.0); brass = flat('brass', (.72, .48, .17), .28, 1.0); enamel = flat('enamel', (.018, .040, .036), .22); wood = tex('fine_grained_wood', 1.2, tint=(.26, .13, .07), key='vaultwood', nor=.4); crate = tex('worn_planks', 1.0, tint=(.46, .32, .19), key='vaultcrate', nor=.7); felt = flat('greenfelt', (.03, .16, .10), .95); velvet = tex('velour_velvet', .7, tint=(.05, .07, .26), key='vaultvelvet', nor=.6); stone = tex('marble_01', 1.4, tint=(.52, .50, .47), key='vaultstone', nor=.2); tubeg = flat('tubeglow', (.85, .95, 1), .5, 0, (.72, .88, 1), 5.0); redg = flat('redglow', (1, .2, .1), .5, 0, (1, .10, .04), 4.0); canvas = flat('sacking', (.42, .34, .22), .95)
DW, DH, CZ, CR = .62, 2.12, 1.28, .98
slab(X0, X1, -W, W, 0, floor); slab(X0, X1, -W, W, H, plate, up=False, name='ceil')
wall('x', X1, -W, W, 0, H, plate, [(-DW, DW, 0, DH)], face=-1)
extrude('ww', [(-W, 0), (W, 0), (W, H), (-W, H)], .02, (X0 - .01, 0, 0), plate, rot=(90, 0, 90), holes=[circle(CR + .02, 56, 0, CZ)[::-1]])
for s in (-1, 1): wall('y', s * W, X0, X1, 0, H, plate, face=-s)
# banks of deposit boxes, set a little proud of the walls
def bank(a, b, z0, z1, s):
    p = s * W; box('bk', (b - a, .10, z1 - z0), ((a + b) / 2, s * (W - .05), (z0 + z1) / 2), boxes if s > 0 else boxesm, bevel=0, grain=False)
    for q in (a - .02, b + .02): box('bt', (.05, .13, z1 - z0 + .10), (q, s * (W - .065), (z0 + z1) / 2), brass, bevel=.006, grain=False)
    for z in (z0 - .025, z1 + .025): box('bt', (b - a, .13, .05), ((a + b) / 2, s * (W - .065), z), brass, bevel=.006)
bank(-15.53, -14.85, .50, 2.10, 1); bank(-18.62, -17.42, .50, 2.10, 1); bank(-13.98, -12.78, .50, 2.10, -1); bank(-18.62, -16.62, .50, 2.10, -1)
for ax, p, a0, a1, f, gp in (('y', W, X0, X1, -1, [(-16.99, -15.61)]), ('y', -W, X0, X1, 1, ()), ('x', X1, -W, W, -1, [(-.84, .84)]), ('x', X0, -W, W, 1, ())): run(ax, p, a0, a1, .09, .18, .06, dark, f, bevel=.01, gaps=gp); run(ax, p, a0, a1, H - .10, .20, .10, dark, f, bevel=.014); run(ax, p, a0, a1, H - .24, .04, .05, brass, f, bevel=.006)
for x in (-14.2, -16.5): box('gb', (.26, 2 * W - .22, .16), (x, 0, H - .078), dark, bevel=.012, grain=False); [box('gp', (.26, .14, H - .02), (x, s * (W - .07), H / 2), dark, bevel=.012, grain=False) for s in (-1, 1)]; [sphere('gr', .018, (x + q * .09, s * (W - .142), z), steel, seg=10, scale=(1, .5, 1)) for s in (-1, 1) for q in (-1, 1) for z in (.35, .75, 1.15, 1.55, 1.95, 2.35, 2.70)]
for y in (-1.15, 1.15): 
    for a, b in ((X0 + .4, -16.75), (-16.25, -14.45), (-13.95, X1 - .4)): c = (a + b) / 2; box('tl', (b - a - .1, .20, .05), (c, y, H - .026), dark, bevel=.008); box('tg', (b - a - .2, .10, .02), (c, y, H - .058), tubeg, bevel=0); lamp('AREA', (c, y, H - .09), (.74, .88, 1), 13, b - a - .2, (0, 0, 0), size_y=.1)
# brass line in the floor leading to the stand
for r in (.92, 1.06): lathe('fl', [(r - .018, 0), (r - .018, .003), (r + .018, .003), (r + .018, 0)], (-17.15 + .45, 0, 0), inlay, seg=64)
for q in (-1, 1): box('fl', (3.55, .030, .003), (-13.82, q * .62, .0015), inlay, bevel=0)
# way in
for q in (-1, 1): box('dj', (.18, .22, DH + .02), (X1 - .09, q * (DW + .11), DH / 2 + .01), dark, bevel=.012, grain=False); box('djb', (.19, .03, DH), (X1 - .095, q * (DW + .02), DH / 2), brass, bevel=.004, grain=False)
box('dl', (.20, 2 * DW + .48, .24), (X1 - .10, 0, DH + .13), dark, bevel=.012); box('dlb', (.21, 2 * DW + .02, .03), (X1 - .105, 0, DH + .015), brass, bevel=.004)
# the great round door and the morning behind it
v = []; seg = 72; TX = X0 - .42
for i in range(seg): a = 2 * math.pi * i / seg; v += [(X0, (CR + .02) * math.cos(a), CZ + (CR + .02) * math.sin(a)), (TX, (CR + .02) * math.cos(a), CZ + (CR + .02) * math.sin(a))]
o = mesh('tun', v, [(i * 2, i * 2 + 1, (i * 2 + 3) % (2 * seg), (i * 2 + 2) % (2 * seg)) for i in range(seg)], steel, smooth=40); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); f0 = o.data.polygons[0]
if f0.normal.y * f0.center.y + f0.normal.z * (f0.center.z - CZ) > 0: o.data.flip_normals()
lathe('dr', [(CR + .005, -.01), (CR + .005, .06), (CR + .05, .09), (CR + .17, .09), (CR + .20, .06), (CR + .20, -.005)], (X0, 0, CZ), steel, seg=72, rot=(0, 90, 0)); lathe('dr2', [(CR + .085, .085), (CR + .085, .10), (CR + .135, .10), (CR + .135, .085)], (X0, 0, CZ), brass, seg=72, rot=(0, 90, 0))
for k in range(16): a = k * math.pi / 8 + .196; sphere('dn', .022, (X0 + .102, (CR + .11) * math.sin(a), CZ + (CR + .11) * math.cos(a)), steel, seg=12, scale=(.6, 1, 1))
dx = X0 - .20; D = [lathe('vd', [(0, 0), (CR - .012, 0), (CR - .012, -.20), (CR - .05, -.24), (0, -.24)], (dx, 0, CZ), steel, 'move', 72, (0, 90, 0)), lathe('vd2', [(0, .035), (.60, .035), (.64, 0)], (dx, 0, CZ), dark, 'move', 60, (0, 90, 0)), lathe('vd3', [(.70, .0), (.70, .02), (.78, .02), (.78, .0)], (dx, 0, CZ), brass, 'move', 72, (0, 90, 0)), lathe('vh', [(0, .14), (.075, .135), (.085, .10), (.085, .03)], (dx, 0, CZ), brass, 'move', 32, (0, 90, 0)), lathe('vw', [(.40, .085), (.425, .11), (.45, .085), (.425, .06), (.40, .085)], (dx, 0, CZ), brass, 'move', 56, (0, 90, 0), 80)]
for k in range(5): a = k * 2 * math.pi / 5; D.append(cyl('vs', .015, .36, (dx + .085, .235 * math.sin(a), CZ + .235 * math.cos(a)), brass, 'move', 12, rot=(-math.degrees(a), 0, 0))); D.append(sphere('vk', .034, (dx + .085, .475 * math.sin(a), CZ + .475 * math.cos(a)), brass, 'move', 14))
for k in range(12): a = k * math.pi / 6 + .26; D.append(cyl('vb', .038, .20, (dx + .035, .84 * math.sin(a), CZ + .84 * math.cos(a)), steel, 'move', 18, rot=(-math.degrees(a), 0, 0), bevel=.006)); D.append(box('vbc', (.03, .11, .07), (dx + .015, .80 * math.sin(a), CZ + .80 * math.cos(a)), dark, 'move', bevel=.006, rot=(-math.degrees(a), 0, 0), grain=False))
o = join('vaultdoor', D, 'move', (dx - .12, CR + .10, CZ)); o['ghost'] = 1; empty('dawnpos', (X0, 0, CZ), (0, 0, 90))
slab(X0 - 7.0, TX, -5, 5, .16, stone, name='quay'); wall('x', TX, -5, 5, -.2, 5, stone, [(-CR - .02, CR + .02, CZ - CR - .02, CZ + CR + .02)], face=-1) if 0 else None
for y in [k * .9 - 3.6 for k in range(9)]: lathe('ql', [(0, 0), (.10, 0), (.10, .04), (.05, .10), (.045, .62), (.09, .68), (0, .74)], (X0 - 5.6, y, .16), stone, seg=18)
box('qr', (.22, 8.2, .10), (X0 - 5.6, 0, .93), stone, bevel=.012)
backdrop('dawn', 26, -11.5, 17, 118, 242, (X0, 0, CZ), picture('mus_dawnp', f'{G}/mus_dawn.png', 1), n=48)
# laser board, north
LX = -13.98 + .02; box('lb', (.10, .10, .10), (0, 0, -9), dark) if 0 else None; LX = -14.0
LX = -13.02; box('lb', (1.62, .07, 1.30), (LX, W - .035, 1.56), dark, bevel=.014, grain=False); [box('lbt', (1.66, .085, .03), (LX, W - .0425, 1.56 + q * .655), brass, bevel=.005) for q in (-1, 1)]; [box('lbt', (.03, .085, 1.28), (LX + q * .815, W - .0425, 1.56), brass, bevel=.005, grain=False) for q in (-1, 1)]; empty('lasers', (LX, W - .0715, 1.56))
# the old safe, north, behind a grille
SX, SY = -16.30, W - .42; bw, bd, bh = .98, .70, 1.42; z0 = .10
for q in (-1, 1): box('sf', (.09, bd, bh), (SX + q * (bw / 2 - .045), SY, z0 + bh / 2), enamel, bevel=.012, grain=False)
box('sf', (bw - .18, bd, .10), (SX, SY, z0 + .05), enamel, bevel=.006); box('sf', (bw - .18, bd, .12), (SX, SY, z0 + bh - .06), enamel, bevel=.006); box('sfb', (bw - .18, .06, bh - .20), (SX, SY + bd / 2 - .105, z0 + bh / 2 - .01), dark, bevel=0); box('sft', (bw + .06, bd + .05, .05), (SX, SY, z0 + bh + .025), enamel, bevel=.012); box('sfg', (bw + .02, bd + .01, .016), (SX, SY, z0 + bh - .012), gold, bevel=.003)
for q in (-1, 1): 
    for r in (-1, 1): lathe('sl', [(0, 0), (.05, 0), (.06, .03), (.045, .06), (.05, .10), (0, .10)], (SX + q * .40, SY + r * .26, 0), brass, seg=18)
fy = SY - bd / 2; box('ssh', (bw - .19, bd - .10, .02), (SX, SY + .02, .92), steel, bevel=.003); box('stray', (.72, .30, .03), (SX, SY - .12, .945), velvet, bevel=.008); empty('tray', (SX, SY - .12, .961), (0, 0, 0)); box('sin', (bw - .19, bd - .10, .02), (SX, SY + .02, .50), steel, bevel=.003)
for i in range(3): box('bar', (.19, .075, .045), (SX - .22 + i * .22, SY + .02, .5325), gold, bevel=.010)
for i in range(2): box('bar', (.19, .075, .045), (SX - .11 + i * .22, SY + .02, .5775), gold, bevel=.010)
dw, dh = bw - .19, bh - .235; dz = z0 + .105 + dh / 2; D = [box('sd', (dw, .075, dh), (SX, fy + .035, dz), enamel, 'move', bevel=.010, grain=False)]
for q in (-1, 1): D.append(box('sdg', (.010, .006, dh - .12), (SX + q * (dw / 2 - .05), fy - .004, dz), gold, 'move', bevel=0, grain=False)); D.append(box('sdg', (dw - .11, .006, .010), (SX, fy - .004, dz + q * (dh / 2 - .055)), gold, 'move', bevel=0)); D.append(cyl('hg', .018, .13, (SX - dw / 2 - .012, fy - .012, dz + q * .36), brass, 'move', 14))
D += [lathe('sde', [(.140, 0), (.140, .012), (.165, .012), (.165, 0)], (SX, fy - .001, 1.12), gold, 'move', 48, (90, 0, 0)), cyl('shh', .030, .05, (SX + .22, fy - .024, .78), brass, 'move', 20, rot=(90, 0, 0)), box('shb', (.022, .020, .24), (SX + .22, fy - .055, .73), brass, 'move', bevel=.006, grain=False), sphere('shk', .022, (SX + .22, fy - .055, .61), brass, 'move', 14)]
o = join('safedoor', D, 'move', (SX - dw / 2 - .012, fy - .012, dz)); o['ghost'] = 1; _lamp('POINT', (SX, SY + .02, 1.32), (1, .86, .62), 2.2, .05); _lamp('POINT', (SX, SY + .02, .80), (1, .82, .55), 1.0, .05); empty('safedial', (SX, fy - .004, 1.12), (0, 0, 0)); empty('safegauge', (SX, fy - .004, 1.42 - .02), (0, 0, 0))
gy = fy - .14; D = [box('gt', (1.30, .05, .06), (SX, gy, z), brass, 'move', bevel=.008) for z in (.06, .86, 1.70)] + [cyl('gb', .014, 1.66, (SX - .60 + i * .12, gy, .88), steel, 'move', 12) for i in range(11)]; o = join('grille', D, 'move', (SX, gy, 0)); o['open_loc'] = (0, 0, -1.80)
for q in (-1, 1): box('gj', (.07, .11, 1.84), (SX + q * .685, gy, .92), dark, bevel=.010, grain=False)
box('gjt', (1.44, .11, .09), (SX, gy, 1.885), dark, bevel=.010); 
for q in (-1, 1): box('gjs', (.07, W - gy - .05, .07), (SX + q * .685, (gy + W) / 2 + .025, 1.885), dark, bevel=.008, grain=False)
# testing bench, south
TX2 = -15.22; ty = -W + .42; box('tb', (2.10, .66, .06), (TX2, ty, .86), wood, bevel=.014); box('tf', (2.04, .60, .006), (TX2, ty, .892), felt, bevel=0)
for q in (-1, 1): box('tc', (.50, .56, .74), (TX2 + q * .76, ty, .46), wood, bevel=.010, grain=False); [box('td', (.42, .02, .20), (TX2 + q * .76, ty + .286, z), wood, bevel=.008) for z in (.24, .48, .71)]; [sphere('tk', .016, (TX2 + q * .76, ty + .306, z), brass, seg=12) for z in (.24, .48, .71)]; box('tkick', (.46, .50, .09), (TX2 + q * .76, ty, .045), dark, bevel=0)
for n, x in (('lampt', -.66), ('scale', 0), ('frost', .66)): empty(n, (TX2 + x, ty - .02, .8955), (0, 0, 180))
box('cb', (1.10, .05, .74), (TX2, -W + .025, 1.62), wood, bevel=.012); empty('card', (TX2, -W + .0515, 1.62), (0, 0, 180)); piclight('y', -W, TX2, 2.08, 1, brass, 6, .5)
# the stand for the real stone
px = -17.15 + .45; plinth(px, 0, .96, .50, stone, gold); lathe('cu', [(0, .97), (.15, .97), (.155, 1.00), (.12, 1.03), (.04, 1.02), (0, 1.015)], (px, 0, -.012), velvet, seg=36); empty('stand', (px, 0, 1.012), (0, 0, 90))
# what the museum keeps down here
for i, (x, y, n, a) in enumerate(((-18.25, -2.30, 4, 0), )):
    box('pal', (.86, .62, .10), (x, y, .05), crate, bevel=.006)
    for l in range(4):
        k = 4 - l
        for j in range(k):
            for m in range(2): box('bar', (.19, .26, .055), (x + (j - (k - 1) / 2) * .205, y + (m - .5) * .275, .1285 + l * .0565), gold, bevel=.010, grain=False)
model('treasure_chest', (-18.22, 2.20, 0), 215, .92, budget=5500); model('kite_shield', (-14.32 + .10, -W + .16, .78), 180, 1.0, budget=4500) if 0 else None
for x, y, w, d, h, a in ((-12.36, -2.40, .62, .50, .52, 6), (-12.40, -2.42, .44, .38, .36, -14)): z = .26 if h > .4 else .52 + .18; box('cr', (w, d, h), (x, y, z), crate, bevel=.008, rot=(0, 0, a)); [box('crb', (w + .02, .05, h + .01), (x - .0, y, z), crate, bevel=.004, rot=(0, 0, a)) for _ in ()]
model('horse_statue_01', (-12.40, -2.42, .881), 30, 1.4, budget=5000); model('bronze_whale_statue', (-12.55, -2.05 - .1, 0), 60, .55, budget=3800) if 0 else None
for x, y, r in ((X1 - .12, 2.55, 0), (X0 + .10, -2.55, 0)): model('security_camera_02', (x, y, 2.58), 215 if x > -15 else 35, .9, budget=3000) if 0 else None
box('al', (.16, .08, .10), (X1 - .05, 0, 2.52), dark, bevel=.008); sphere('alr', .045, (X1 - .10, 0, 2.52), redg, seg=20) if 0 else None
GX, GY = -13.05, -1.45; plinth(GX, GY, .98, .42, stone, gold); empty('guide', (GX, GY, .981), (0, 0, 140))
box('lsb', (1.34, .06, 1.24), (LX + .0, W - .20, 1.55), dark, bevel=.014, grain=False) if 0 else None
lamp('POINT', (px, 0, 2.5), (1, .84, .60), 9, .1); lamp('POINT', (SX, gy - .7, 2.1), (1, .80, .52), 8, .1); lamp('AREA', (X0 + .8, 0, 2.7), (1, .86, .66), 9, 1.4, (0, -40, 0), .1); lamp('POINT', (TX2, -W + 1.0, 1.9), (1, .82, .55), 7, .1); lamp('POINT', (-13.2, 0, 2.3), (1, .84, .62), 5, .1)
_lamp('AREA', (X0 - 2.6, 0, 4.2), (1, .74, .46), 150, 4.0, (0, 28, 0), 5.0)
finish_room('museum_vault', 2048, 224)
