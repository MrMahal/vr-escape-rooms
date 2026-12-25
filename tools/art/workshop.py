"""Clockmaker's Mansion, section 2: the hidden workshop."""
from parts import *
random.seed(11); reset()
G = f'{ASSETS}/gen'
X0, X1, Y0, Y1, H = -8.8, -3.3, -2.5, 2.5, 3.5
brick = tex('castle_brick_07', 1.5, nor=.6); planks = tex('old_wood_floor', 1.8, nor=.8); beam = tex('medieval_wood', 1.3, tint=(.30, .19, .115), key='beamwood', nor=.8)
bench = tex('fine_grained_wood', 1.3, tint=(.36, .22, .125), key='benchwood', nor=.4); plaster = flat('ceilplaster', (.50, .42, .33), .95)
brass = flat('brass', (.72, .46, .15), .28, 1.0); copper = flat('copper', (.66, .24, .10), .30, 1.0); iron = flat('iron', (.15, .148, .152), .48, .9); steel = flat('steel', (.55, .56, .58), .3, 1.0); dark = flat('dark', (.02, .018, .016), .9)

DY, DW, DH = -1.0, .55, 2.05                              # door to the tower: centre y, half width, height
slab(X0, X1, Y0, Y1, 0, planks); slab(X0, X1, Y0, Y1, H, plaster, up=False)
wall('y', Y1, X0, X1, 0, H, brick, face=-1); wall('y', Y0, X0, X1, 0, H, brick, face=1)
wall('x', X1, Y0, Y1, 0, H, brick, [(-.575, .575, 0, 2.3)], face=-1); wall('x', X0, Y0, Y1, 0, H, brick, [(DY - DW, DY + DW, 0, DH)], face=1)
# passage through from the study
PX = -2.995
slab(X1, PX, -.575, .575, 0, planks); slab(X1, PX, -.575, .575, 2.3, beam, up=False)
wall('y', .575, X1, PX, 0, 2.3, beam, face=-1); wall('y', -.575, X1, PX, 0, 2.3, beam, face=1)
for y in (-.635, .635): box('pj', (.07, .12, 2.36), (X1 - .035, y, 1.18), beam, bevel=.012, grain=False)
box('pl', (.09, 1.42, .16), (X1 - .045, 0, 2.38), beam, bevel=.015)
# timber frame
for x in (X0 + .08, X1 - .08):
    for y in (Y0 + .08, Y1 - .08): box('post', (.16, .16, H), (x, y, H / 2), beam, grain=False, bevel=.012)
for y in (Y0 + .08, Y1 - .08): box('postm', (.16, .16, H), (-5.62, y, H / 2), beam, grain=False, bevel=.012)
for x in (X0 + .08, -7.2, -5.62, -4.4, X1 - .08): box('joist', (.17, Y1 - Y0, .20), (x, 0, H - .10), beam, bevel=.014)
for y in (Y0 + .07, Y1 - .07): box('plate', (X1 - X0, .14, .18), ((X0 + X1) / 2, y, H - .30), beam, bevel=.014)
box('spine', (X1 - X0, .18, .15), ((X0 + X1) / 2, 0, H - .275), beam, bevel=.014)
for ax, p, a0, a1, f, gp in (('y', Y1, X0 + .16, X1 - .16, -1, [(-5.7, -5.54)]), ('y', Y0, X0 + .16, X1 - .16, 1, [(-5.7, -5.54)]), ('x', X1, Y0 + .16, Y1 - .16, -1, [(-.70, .70)])): run(ax, p, a0, a1, .09, .18, .03, beam, f, .008, gp)

# the clock-face door ------------------------------------------------------------
art2d.clockface(f'{G}/doorface.png', 1024)
dc = (X0 + .11, DY, 1.10); R = 1.27
P = [cyl('dd', R, .07, dc, bench, 'move', 72, (0, 90, 0), bevel=.01), lathe('dr', [(R - .11, .030), (R - .10, .052), (R - .05, .060), (R - .005, .050), (R + .004, .02), (R + .004, -.03), (R - .02, -.036)], dc, brass, 'move', 72, (0, 90, 0))]
P += [lathe('dr2', [(.30, .034), (.31, .050), (.34, .052), (.36, .034)], dc, brass, 'move', 48, (0, 90, 0)), lathe('dh', [(0, .075), (.05, .072), (.09, .058), (.11, .034)], dc, brass, 'move', 32, (0, 90, 0))]
bm = bmesh.new(); vs = [bm.verts.new((.0365, 1.15 * math.cos(a), 1.15 * math.sin(a))) for a in [2 * math.pi * i / 72 for i in range(72)]]; bm.faces.new(vs); me = bpy.data.meshes.new('df'); 
bm.to_mesh(me); bm.free(); l = me.uv_layers.new(name='UV0')
for lp in me.loops: v = me.vertices[lp.vertex_index].co; l.data[lp.index].uv = (.5 + v.y / 2.30, .5 + v.z / 2.30)
df = obj('df', me); df.location = dc; df.data.materials.append(picture('doorface', f'{G}/doorface.png', .55)); df['kind'] = 'move'; P.append(df)
for i in range(16):
    a = 2 * math.pi * i / 16; P.append(sphere('rv', .018, (dc[0] + .055, dc[1] + (R - .055) * math.cos(a), dc[2] + (R - .055) * math.sin(a)), brass, 'move', 10))
o = join('great_door', P, 'move', dc); o['open_loc'] = (0, 1.95, 0); o['open_rot'] = (-88, 0, 0)
for dx in (-.062, .062): box('rail', (.022, 4.6, .016), (dc[0] + dx, 0, .008), brass, bevel=.003)
for i, y in enumerate((DY - .30, DY + .30)):
    lathe('lampb', [(0, 0), (.125, 0), (.125, .03), (.10, .055), (.085, .03), (0, .03)], (X0, y, 2.72), brass, seg=32, rot=(0, 90, 0)); empty(('lampSun', 'lampMoon')[i], (X0 + .045, y, 2.72))
box('plaque', (.02, .62, .13), (X0 + .01, DY, 2.93), brass, bevel=.005); empty('plaque', (X0 + .0215, DY, 2.93))

# boiler, pipes, valves, gauges (south wall) ----------------------------------------
bx, by = -8.12, Y0 + .46
lathe('boil', [(0, .12), (.30, .12), (.33, .16), (.33, 1.62), (.30, 1.74), (.20, 1.86), (.09, 1.92), (.08, 2.02), (0, 2.02)], (bx, by, 0), copper, seg=44)
for z in (.34, .80, 1.26, 1.60): lathe('band', [(.332, -.022), (.345, -.018), (.345, .018), (.332, .022)], (bx, by, z), brass, seg=44)
for a in range(4): box('bleg', (.05, .05, .16), (bx + .24 * math.cos(a * 1.57 + .78), by + .24 * math.sin(a * 1.57 + .78), .08), iron)
cyl('flue', .075, H - 2.0, (bx, by, 2.0 + (H - 2.0) / 2), iron, seg=20); lathe('flc', [(.076, -.03), (.10, -.03), (.10, .03), (.076, .03)], (bx, by, 2.5), brass, seg=20)
fd = [box('fdoor', (.03, .26, .22), (0, 0, 0), iron, bevel=.012)]
fd[0].location = (bx + .336, by, .52); empty('boilerfire', (bx + .355, by, .52))
glow = flat('fireglow', (.03, .012, .004), 1, 0, (1, .30, .06), 1.8)
for k in range(3): box('fslot', (.006, .16, .022), (bx + .3525, by, .47 + k * .05), glow, bevel=0)
PXS = (-7.10, -6.55, -6.00); py = Y0 + .11
cyl('hdr', .045, 2.25, (-6.93, py, .34), copper, seg=20, rot=(0, 90, 0)); sphere('hdrc', .055, (-5.80, py, .34), brass, seg=18)
for i, x in enumerate(PXS):
    cyl('pipe', .034, 2.55, (x, py, .34 + 1.275), copper, seg=18); cyl('pipe2', .034, .30, (x, py - .08, 2.89), copper, seg=18, rot=(90, 0, 0)); sphere('elb', .040, (x, py, 2.89), copper, seg=16)
    for z in (.42, 1.02, 1.30, 2.2): lathe('fl', [(.035, -.016), (.055, -.016), (.055, .016), (.035, .016)], (x, py, z), brass, seg=18)
    sphere('vb', .062, (x, py, 1.16), brass, seg=20); cyl('vst', .013, .12, (x, py + .09, 1.16), steel, seg=12, rot=(90, 0, 0))
    cyl('gst', .014, .08, (x, py + .06, 1.74), brass, seg=12, rot=(90, 0, 0)); lathe('gau', [(0, 0), (.128, 0), (.132, .012), (.132, .040), (.120, .046), (.116, .034), (0, .034)], (x, py + .085, 1.74), brass, seg=40, rot=(-90, 0, 0)); empty(f'gauge{i}', (x, py + .1205, 1.74))
    w = [lathe('w', [(.098 + .012 * math.cos(t), .012 * math.sin(t)) for t in [2 * math.pi * k / 12 for k in range(13)]], (x, py + .155, 1.16), flat('valvered', (.42, .045, .03), .35, .1), 'dyn', 36, (90, 0, 0))]
    for k in range(5): a = 2 * math.pi * k / 5; w.append(cyl('sp', .0065, .098, (x + .049 * math.sin(a), py + .155, 1.16 + .049 * math.cos(a)), flat('valvered', (.42, .045, .03)), 'dyn', 10, (0, math.degrees(a), 0)))
    w += [lathe('hb', [(0, -.016), (.020, -.016), (.022, 0), (.016, .016), (0, .018)], (x, py + .155, 1.16), brass, 'dyn', 18, (-90, 0, 0)), sphere('mk', .011, (x, py + .168, 1.16 + .098), brass, 'dyn', 12)]
    join(f'valve{i}', w, 'dyn', (x, py + .155, 1.16))
box('gplate', (1.55, .02, .11), (-6.55, py + .066, 2.36), brass, bevel=.004); empty('gplate', (-6.55, py + .0775, 2.36))
model('wooden_crate_02', (-4.95, Y0 + .32, 0), 90, .78); model('wooden_crate_01', (-4.98, Y0 + .33, .36), 8, .72); model('small_oil_can_01', (-5.1, Y0 + .35, .61), 30, .9, budget=4000)

# bench and gear board (north wall) ---------------------------------------------------
BX = -6.95; model('WoodenTable_03', (BX - .42, Y1 - .33, 0), 0, 1.0)
box('btop', (2.1, .64, .05), (BX, Y1 - .34, .865), bench, bevel=.01)
for x in (BX + .92,):
    for y in (Y1 - .58, Y1 - .10): box('bl', (.08, .08, .84), (x, y, .42), bench, grain=False, bevel=.006)
box('bsh', (.92, .50, .03), (BX + .52, Y1 - .34, .22), bench, bevel=.004)
model('metal_tool_chest', (BX + .52, Y1 - .34, .235), 0, .72, budget=5000)
bz = 1.70; box('gb', (1.56, .04, .96), (BX, Y1 - .02, bz), bench, bevel=.006)
for s in (-1, 1): box('gbs', (.06, .062, 1.04), (BX + s * .79, Y1 - .031, bz), beam, bevel=.008, grain=False); box('gbt', (1.64, .062, .06), (BX, Y1 - .031, bz + s * .49), beam, bevel=.008)
M = .018; TEETH = dict(D=14, A=22, B=12, C=18, O=16)
pos = {'D': (-.50, -.05)}; prev = 'D'
for k, ang in (('A', 38), ('B', -48), ('C', 34), ('O', -30)):
    r = (TEETH[prev] + TEETH[k]) * M / 2; pos[k] = (pos[prev][0] + r * math.cos(rad(ang)), pos[prev][1] + r * math.sin(rad(ang))); prev = k
gy = Y1 - .075
def ggear(n, mat, at, kind, spokes=5):
    g = gear('g', TEETH[n], M, .024, at, mat, kind, (90, 0, 0), spokes, .011); hub = lathe('gh', [(.0112, -.016), (.030, -.016), (.030, .016), (.0112, .016)], at, mat, kind, 20, (90, 0, 0)); return join('gear' + n, [g, hub], kind, at)
for k, (x, z) in pos.items():
    at = (BX + x, gy, bz + z); empty('peg' + k, at); cyl('peg', .0105, .062, (at[0], Y1 - .068, at[2]), steel, seg=14, rot=(90, 0, 0)); lathe('pegb', [(.011, 0), (.026, 0), (.022, .012), (.011, .012)], (at[0], Y1 - .04, at[2]), brass, seg=18, rot=(90, 0, 0))
    ggear(k, {'D': iron, 'O': iron, 'A': brass, 'B': copper, 'C': steel}[k], at, 'dyn', 0 if k == 'B' else 5)
print('GEARPOS', pos)
for i, (x, y) in enumerate(((BX - .62, Y1 - .40), (BX - .12, Y1 - .42), (BX + .36, Y1 - .40))): empty(f'loose{i}', (x, y, .903))
v = model('bench_vice_01', (BX + .80, Y1 - .36, .89 + .11), 90, .11); model('cross_pein_hammer', (BX - .92, Y1 - .52, .905), 30, .9, tilt=(90, 0)); model('screwdrivers_02', (BX + .10, Y1 - .13, .90), 80, .9)
box('shelf', (1.7, .20, .03), (BX, Y1 - .12, 2.52), bench, bevel=.004)
for s in (-.7, .7): box('shb', (.03, .16, .14), (BX + s, Y1 - .09, 2.435), iron, bevel=.004)
model('brass_vase_01', (BX - .6, Y1 - .12, 2.535), 0, .42, budget=3000); model('vintage_hand_drill', (BX - .25, Y1 - .13, 2.60), 0, .9, tilt=(0, 90), budget=3500); model('small_oil_can_01', (BX + .15, Y1 - .12, 2.535), 200, .9, budget=4000); model('Lantern_01', (BX + .58, Y1 - .12, 2.535), 0, 1.2, budget=6000)

# star chart (north wall) and owl
cx = -4.55; empty('chart', (cx, Y1 - .032, 1.66)); box('cb', (1.10, .022, 1.02), (cx, Y1 - .018, 1.66), flat('slate', (.035, .05, .045), .8), bevel=.002)
for s in (-1, 1): box('cbs', (.06, .045, 1.14), (cx + s * .565, Y1 - .0225, 1.66), beam, bevel=.008, grain=False); box('cbt', (1.19, .045, .06), (cx, Y1 - .0225, 1.66 + s * .54), beam, bevel=.008)
box('cbl', (1.10, .08, .02), (cx, Y1 - .06, 1.08), beam, bevel=.004)
for i in range(3): cyl('chalk', .006, .07, (cx - .3 + i * .22, Y1 - .07, 1.0965), flat('chalk' + str(i), ((.9, .9, .86), (.85, .55, .45), (.5, .65, .85))[i], .9), seg=10, rot=(0, 90, 12 * i))
model('wooden_stool_01', (cx + .1, Y1 - .42, 0), 20, 1.0, budget=5000)
ox, oy = -5.40, 1.98; empty('owl', (ox, oy, 1.28), (0, 0, -12)); cyl('perch', .016, 1.2, (ox, oy, .62), brass, seg=14); lathe('pbase', [(0, 0), (.16, 0), (.16, .02), (.05, .05), (.02, .10), (0, .1)], (ox, oy, 0), brass, seg=28); cyl('pbar', .012, .24, (ox, oy, 1.22), brass, seg=12, rot=(0, 90, -12))

# orrery -----------------------------------------------------------------------------
qx, qy = -6.05, .10; zt = .90
lathe('opd', [(0, 0), (.34, 0), (.34, .05), (.27, .08), (.12, .14), (.075, .30), (.10, .48), (.075, .60), (.11, .74), (.30, .82), (.50, .845), (.52, .86), (.52, .895), (.50, zt), (0, zt)], (qx, qy, 0), bench, seg=56)
lathe('oring', [(.43, 0), (.43, .010), (.50, .010), (.50, 0)], (qx, qy, zt), brass, seg=56); lathe('ohub', [(0, .0), (.10, 0), (.10, .015), (.05, .04), (.028, .10), (.024, .235), (0, .235)], (qx, qy, zt), brass, seg=32)
for i in range(8):
    a = math.pi - i * math.pi / 4; x, y = qx + .465 * math.cos(a), qy + .465 * math.sin(a)
    if i: sphere('om', .0095, (x, y, zt + .011), steel, seg=12)
P = [box('orm', (.085, .012, .012), (qx - .465, qy, zt + .016), iron, bevel=.002)]
for s in (-1, 1): P.append(box('orm2', (.050, .012, .012), (qx - .490, qy + s * .016, zt + .016), iron, bevel=.002, rot=(0, 0, s * -42)))
gold = flat('sungold', (.95, .66, .22), .25, 1.0); sun = [sphere('sn', .058, (qx, qy, zt + .275), gold, 'dyn', 28)]
for i in range(12): a = 2 * math.pi * i / 12; sun.append(cyl('ray', .009, .04, (qx + .075 * math.cos(a), qy + .075 * math.sin(a), zt + .275), gold, 'dyn', 8, (0, 90, math.degrees(a)), r2=.001))
join('orr_sun', sun, 'dyn', (qx, qy, zt + .235))
pl = [(.17, .024, flat('pblue', (.10, .30, .62), .3, .2), .075), (.275, .037, flat('pred', (.60, .12, .05), .35, .1), .115), (.385, .031, flat('pgreen', (.12, .42, .26), .3, .2), .155)]
for i, (r, s, m, h) in enumerate(pl):
    z = zt + .235 - h; A = [cyl('ar', .0055, r - .02, (qx - .02 - (r - .02) / 2, qy, z), brass, 'dyn', 10, (0, 90, 0)), lathe('ac', [(.0245, -.010), (.036, -.010), (.036, .010), (.0245, .010)], (qx, qy, z), brass, 'dyn', 24), cyl('ap', .005, .05, (qx - r, qy, z + .025), brass, 'dyn', 10), sphere('pn', s, (qx - r, qy, z + .05 + s * .9), m, 'dyn', 24)]
    if i == 0: A += [cyl('mn', .002, .05, (qx - r - .03, qy, z + .075), brass, 'dyn', 6, (0, 90, 0)), sphere('mo', .009, (qx - r - .055, qy, z + .075), steel, 'dyn', 12)]
    if i == 2: A.append(lathe('rg', [(s * 1.35, -.0015), (s * 2.0, -.0015), (s * 2.0, .0015), (s * 1.35, .0015), (s * 1.35, -.0015)], (qx - r, qy, z + .05 + s * .9), gold, 'dyn', 36, (18, 0, 0)))
    join(f'arm{i}', A, 'dyn', (qx, qy, z))
esc = gear('esc', 24, .0052, .007, (0, 0, 0), gold, 'dyn', (0, 0, 0), 6, .006); jw = [esc, lathe('ej', [(.006, -.008), (.016, -.008), (.016, .008), (.006, .008)], (0, 0, 0), gold, 'dyn', 20)]
for i in range(6): a = 2 * math.pi * (i + .5) / 6; jw.append(sphere('ru', .0052, (.043 * math.cos(a), .043 * math.sin(a), .0036), flat('ruby', (.55, .01, .04), .08, .1), 'dyn', 12))
e = join('escapement', jw, 'dyn', (0, 0, 0)); e.location = (qx, qy, zt + .262)

# bells and music box (east wall) ----------------------------------------------------------
tx, ty = -3.70, 1.55; model('wooden_table_02', (tx, ty, 0), 90, 1.0); tz = .797
for s in (-1, 1): box('bp', (.05, .05, .50), (tx + .16, ty + s * .52, tz + .25), bench, grain=False, bevel=.006); box('bpf', (.20, .07, .03), (tx + .16, ty + s * .52, tz + .015), bench, bevel=.006)
cyl('bbar', .014, 1.10, (tx + .16, ty, tz + .47), brass, seg=14, rot=(90, 0, 0))
cols = ((.55, .06, .05), (.75, .42, .05), (.10, .42, .16), (.08, .24, .62), (.40, .12, .52))
for i in range(5):
    k = 1.12 - i * .10; y = ty + .40 - i * .20; at = (tx + .16, y, tz + .455)
    B = [lathe('bl', [(0, -.040 * k), (.018 * k, -.041 * k), (.034 * k, -.055 * k), (.044 * k, -.095 * k), (.052 * k, -.135 * k), (.072 * k, -.165 * k), (.074 * k, -.172 * k), (.066 * k, -.170 * k), (.046 * k, -.130 * k), (.038 * k, -.09 * k), (0, -.055 * k)], at, brass, 'dyn', 36),
         lathe('be', [(.0445 * k, -.096 * k), (.0475 * k, -.099 * k), (.0535 * k, -.130 * k), (.0522 * k, -.134 * k)], at, flat(f'enamel{i}', cols[i], .25, .15), 'dyn', 36), lathe('bh', [(.010, -.045 * k), (.010, .012), (.0, .014)], at, brass, 'dyn', 12), sphere('bc', .012 * k, (at[0], at[1], at[2] - .165 * k), iron, 'dyn', 12)]
    join(f'bell{i}', B, 'dyn', at)
mx = tx - .17; P = [box('mb', (.17, .34, .10), (mx, ty, tz + .055), bench, bevel=.006), box('mbt', (.18, .35, .012), (mx, ty, tz + .108), brass, bevel=.003), box('mbb', (.185, .355, .012), (mx, ty, tz + .006), brass, bevel=.003)]
cyl('mcyl', .024, .22, (mx + .02, ty, tz + .125), brass, seg=28, rot=(90, 0, 0))
for i in range(5): empty(f'pin{i}', (mx - .055, ty + .11 - i * .055, tz + .1145))
cr = [cyl('c1', .006, .035, (mx - .1025, ty, tz + .06), brass, 'dyn', 12, (0, 90, 0)), box('c2', (.008, .014, .07), (mx - .117, ty, tz + .085), brass, 'dyn', bevel=.002), cyl('c3', .010, .035, (mx - .137, ty, tz + .115), bench, 'dyn', 14, (0, 90, 0))]
join('crank', cr, 'dyn', (mx - .1025, ty, tz + .06))

# dressing ------------------------------------------------------------------------------------
model('drawer_cabinet', (X1 - .27, -1.62, 0), -90, 1.0, budget=9000)
gt = [gear('wg', t, m, .03, p, mt, 'static', (90, 0, 0) if ax == 'y' else (0, 90, 0), sp, .02) for t, m, p, mt, ax, sp in ((40, .022, (-8.15, Y1 - .03, 2.05), brass, 'y', 6), (22, .022, (-8.32, Y1 - .035, 1.37), iron, 'y', 5), (30, .02, (X1 - .03, 1.45, 2.25), iron, 'x', 5), (18, .02, (X1 - .035, 1.87, 1.97), brass, 'x', 4), (34, .02, (-4.35, Y0 + .03, 2.2), brass, 'y', 6), (20, .02, (-4.82, Y0 + .035, 1.91), copper, 'y', 5))]
model('old_drill_press', (-4.30, Y0 + .36, .50), 180, .95, budget=8000); box('dps', (.70, .58, .06), (-4.30, Y0 + .34, .47), bench, bevel=.006)
for sx in (-1, 1):
    for sy in (-1, 1): box('dpl', (.06, .06, .44), (-4.30 + sx * .30, Y0 + .34 + sy * .23, .22), bench, grain=False, bevel=.005)
model('barrel_stove', (-8.30, Y1 - .42, 0), 0, .9, budget=5000)
for i, (x, y) in enumerate(((-7.3, -.9), (-4.7, .55))):
    model('caged_hanging_light', (x, y, H - .2), 90 * i, .9, budget=9000)
for i, p in enumerate(((-6.95, Y1 - .10, 3.0),)): pass
empty('spawn', (-3.95, 0, 0), (0, 0, 90))

# light
for x, y in ((-7.3, -.9), (-4.7, .55)): lamp('POINT', (x, y, 2.55), (1, .72, .42), 120, .10)
lamp('POINT', (-6.05, .10, 2.4), (.62, .74, 1), 60, .5)
lamp('AREA', (bx + .5, by, .52), (1, .42, .12), 16, .3, (0, 90, 0), .3)
lamp('POINT', (BX, Y1 - .75, 2.35), (1, .76, .46), 34, .08); lamp('POINT', (-4.5, Y1 - .8, 2.4), (1, .80, .55), 24, .08); lamp('POINT', (-6.55, Y0 + .75, 2.3), (1, .74, .46), 26, .08); lamp('POINT', (tx - .45, ty, 2.1), (1, .76, .48), 20, .08); lamp('POINT', (X0 + .9, DY, 2.5), (1, .74, .46), 26, .1)
finish_room('mansion_workshop', 2048, 224)
