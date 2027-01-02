"""Maharaja's Palace, section 3: the lake pavilion at night, with the peacock throne."""
from palace import *; from palace import _finish
random.seed(43); reset()
X0, X1, W, H = -18.7, -11.9, 3.3, 3.55; CX = (X0 + X1) / 2
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 3.4, *a, **q)
marble = tex('marble_01', 1.5, tint=(.78, .75, .72), key='palmarble3', nor=.3); floor = picture('pal_floor', f'{G}/pal_floor.png', .30); floor['tile'] = 1.75; pink = picture('pal_pink', f'{G}/pal_pink.png', .85); pink['tile'] = 1.10; gold = flat('gold', (.86, .58, .20), .26, 1.0); mirror = tex('pal_mirror', 1.5, key='mirrormosaic', nor=1.0); wood = tex('lacquered_cherry_wood', 1.0, tint=(.26, .10, .05), key='palwood', nor=.3); glow = flat('lampglow', (1, .62, .25), .5, 0, (1, .50, .16), 5.0); teal = flat('teal', (.03, .17, .19), .35); blue = flat('palblue', (.03, .07, .30), .3); green = flat('palgreen', (.03, .24, .13), .35); red = flat('palred', (.33, .035, .05), .45); silk = tex('velour_velvet', .8, tint=(.40, .05, .12), key='palsilk', nor=.5); black = flat('inlay', (.05, .045, .05), .3)
DW, DS, DR = .58, 1.62, .70
slab(X0 - .75, X1, -W - .75, W + .75, 0, floor)
# the terrace edge drops to the water
for a in (0,): wall('y', W + .75, X0 - .75, X1, -.75, 0, marble, face=1); wall('y', -W - .75, X0 - .75, X1, -.75, 0, marble, face=-1); wall('x', X0 - .75, -W - .75, W + .75, -.75, 0, marble, face=-1)
# east wall with the way in; it runs on past the arcade as the side of the building
panel('ew', 'x', X1 + .02, [(-W - 6, -.75), (-W - 6, 5.2), (W + 6, 5.2), (W + 6, -.75), (DW + .04, -.75), (DW + .04, 0)] + cusp(DW + .04, DS, DR + .04)[1:-1] + [(-DW - .04, 0), (-DW - .04, -.75)], .02, pink, -1); archway('x', X1, 0, DW, DS, DR, .20, .09, marble, -1); band('x', X1, -DW - .24, DW + .24, DS + DR + .16, .045, .12, gold, -1)
wall('x', X1 - .001, -DW - .04, DW + .04, -.75, 0, marble, face=-1)
for g0, g1 in ((-W, -DW - .20), (DW + .20, W)):
    band('x', X1, g0, g1, 0, .14, .05, marble, -1); band('x', X1, g0, g1, .14, .72, .022, marble, -1); band('x', X1, g0, g1, .86, .05, .05, marble, -1); [band('x', X1, g0, g1, z, .016, .026, black, -1) for z in (.24, .74)]
for s in (-1, 1):
    for c in (1.25, 1.95, 2.65):
        for k in range(8): panel('fl', 'x', X1 - .022, palart.petal(s * c, .49, .025, .125, k * math.pi / 4, .032, 6), .006 if k % 2 else .0082, red if k % 2 else teal, -1)
        panel('fc', 'x', X1 - .022, circle(.026, 14, s * c, .49), .009, gold, -1)
    band('x', X1, *sorted((s * 1.02, s * 2.98)), 1.06, 1.75, .02, marble, -1); [band('x', X1, *sorted((s * (1.09 + .60 * i), s * (1.09 + .60 * i + .50))), 1.13, 1.61, .026, (teal, silk, teal)[i], -1) for i in range(3)]
    for i in range(3):
        for z in (1.50, 1.93, 2.36): [panel('pf', 'x', X1 - .026, palart.petal(s * (1.34 + .60 * i), z, .02, .15, k * math.pi / 4 + .39 * (z == 1.93), .036, 6), .006, gold, -1) for k in range(8)]
# arcades on the three open sides
BX = [X0 + (i + .5) * (X1 - X0) / 3 for i in range(3)]; BY = [-W + (i + .5) * 2 * W / 3 for i in range(3)]; hw = {'y': (X1 - X0) / 6, 'x': W / 3}; SPR, RIS = 1.95, .80
def arch(axis, pos, c, face):
    w = hw[axis]; A = pol2(cusp(w - .16, SPR, RIS, 9, foot=SPR - .10, dip=.085), c); k = len(A) // 2; T = H + .012
    for O in ([(c + w, SPR - .10), (c + w, T), (c, T), A[k]] + A[:k][::-1], [(c - w, T), (c - w, SPR - .10)] + A[k + 1:][::-1] + [A[k], (c, T)]): extrude('ar', O, .16, (pos, 0, 0) if axis == 'x' else (0, pos, 0), marble, rot=rot_for(axis))
    v = []
    for a, z in A: v += [((pos - .08, a, z) if axis == 'x' else (a, pos - .08, z)), ((pos + .08, a, z) if axis == 'x' else (a, pos + .08, z))]
    for q in (-1, 1):
        for j in (-1, 1): panel('sfl', axis, pos + q * .08, circle(.085, 20, c + j * (w - .30), 2.98), .010, teal, q); [panel('sfg', axis, pos + q * .09, palart.petal(c + j * (w - .30), 2.98, .01, .075, i * math.pi / 3, .018, 5), .006, gold, q) for i in range(6)]
def rail(axis, pos, c):
    w = hw[axis] - .12; jali('jl', axis, pos - .025, c - w, c + w, .10, .78, marble, 1, cell=.125, d=.05, rim=.06); s = (.13, 2 * w, .07) if axis == 'x' else (2 * w, .13, .07); at = (lambda z: (pos, c, z) if axis == 'x' else (c, pos, z)); box('rt', s, at(.815), marble, bevel=.015); box('rk', s[:2] + (.10,) if axis == 'y' else (.13, 2 * w, .10), at(.05), marble, bevel=.012)
for s in (-1, 1):
    for c in BX: arch('y', s * W, c, -s); rail('y', s * W, c)
for c in BY: arch('x', X0, c, 1); rail('x', X0, c)
for x in [X0 + i * (X1 - X0) / 3 for i in range(4)]:
    for s in (-1, 1): column(x if x < X1 - .1 else X1 - .13, s * W, SPR - .08, marble, gold, .11, seg=16)
for y in (-W / 3, W / 3): column(X0, y, SPR - .08, marble, gold, .11, seg=16)
# ceiling: flat round the edge, a mirrored dome in the middle, eaves outside
RD = 2.25; extrude('ce', [(X0 - .07, -W - .07), (X1, -W - .07), (X1, W + .07), (X0 - .07, W + .07)], .02, (0, 0, H + .01), pink if 0 else teal, holes=[circle(RD, 72, CX, 0)[::-1]])
n = 14; pr = [(RD * math.cos(i * math.pi / 2 / n), H + 1.05 * math.sin(i * math.pi / 2 / n)) for i in range(n + 1)]; pr[-1] = (0, H + 1.05); o = lathe('dome', pr, (CX, 0, 0), mirror, seg=64, smooth=80); o.data.flip_normals() if o.data.polygons[4].normal.z > 0 else None
lathe('dr', [(RD - .06, H - .03), (RD - .06, H + .06), (RD + .02, H + .08)], (CX, 0, 0), gold, seg=72); o = lathe('dr2', [(RD - .06, H - .03), (RD + .10, H - .03), (RD + .12, H + .0)], (CX, 0, 0), gold, seg=72)
for i in range(32): a = 2 * math.pi * i / 32; sphere('ds', .028, (CX + (RD + .20) * math.cos(a), (RD + .20) * math.sin(a), H - .008), gold, seg=10, scale=(1, 1, .5))
for s in (-1, 1):
    for sx in (-1, 1):
        x, y = CX + sx * 2.65, s * 2.55; [extrude('cp', palart.petal(x, y, .03, .42, k * math.pi / 5, .075, 7), .010, (0, 0, H - .004 - .003 * (k % 2)), gold if k % 2 else red) for k in range(10)]
for s in (-1, 1): box('ev', (X1 - X0 + .95, .85, .06), (CX - .47, s * (W + .50), H + .06), marble, bevel=.01, rot=(-s * 12, 0, 0))
box('ev', (.85, 2 * W + 1.6, .06), (X0 - .50, 0, H + .06), marble, bevel=.01, rot=(0, -12, 0))
# lake and sky
backdrop('sky', 34, -11.75, 41.65, 0, 360, (CX, 0, 0), picture('pal_lakep', f'{G}/pal_lake.png', 1), n=72); lk = extrude('lake', circle(33.8, 72, CX, 0), .02, (0, 0, -.75), flat('lakew', (.012, .02, .06), .1), 'dyn'); lk['unlit'] = 1; lk['nobake'] = 1
# the peacock throne
TX = X0 + 1.02; box('tb', (1.30, 1.70, .14), (TX, 0, .07), marble, bevel=.02); box('tb2', (1.02, 1.34, .12), (TX - .08, 0, .20), marble, bevel=.02); box('tbg', (1.04, 1.36, .02), (TX - .08, 0, .148), gold, bevel=.004)
box('ts', (.66, .98, .30), (TX - .14, 0, .41), gold, bevel=.03); box('tc', (.62, .90, .12), (TX - .10, 0, .61), silk, bevel=.045); [sphere('tf', .07, (TX + .15, s * .44, .30), gold, seg=16) for s in (-1, 1)]; [cyl('tbo', .095, .86, (TX - .30, 0, .755), silk, seg=20, rot=(90, 0, 0), bevel=.03)]
for s in (-1, 1):
    box('ta', (.60, .09, .07), (TX - .12, s * .50, .86), gold, bevel=.02); cyl('tap', .035, .28, (TX + .12, s * .50, .70), gold, seg=14); sphere('tak', .060, (TX + .19, s * .50, .87), gold, seg=16)
BKX = TX - .50; BZ = .86; box('tk', (.10, .80, .46), (TX - .465, 0, .50), gold, bevel=.012)
for ring, (R, num, w) in enumerate(((1.06, 13, .115), (.88, 11, .110), (.70, 9, .10))):
    for k in range(num):
        a = math.pi / 2 + (k - (num - 1) / 2) * (2.75 / (num - 1)); dd = .010 * ring + .0016 * (k % 3); at = lambda r: (r * math.cos(a), BZ + r * math.sin(a)); y, z = at(R)
        panel('fe', 'x', BKX + dd, palart.petal(0, BZ, .10, R + .06, a, w * .62, 9), .012, gold if ring % 2 == 0 else green, 1)
        for q, m, u in ((w * .84, green, .012), (w * .62, gold, .016), (w * .46, blue, .020)): lathe('ey', [(q, 0), (q * .92, .008), (0, .010)], (BKX + dd + u, y, z), m, seg=18, rot=(0, 90, 0))
for i in range(5):
    a = math.pi / 2 - (i - 2) * .56; r = .47; y, z = r * math.cos(a), BZ + .10 + r * math.sin(a); lathe('gs', [(.092, 0), (.092, .012), (.075, .022), (.062, .014), (0, .014)], (BKX + .048, y, z), gold, seg=28, rot=(0, 90, 0)); [sphere('gsk', .012, (BKX + .062, y + .083 * math.cos(k * math.pi / 5), z + .083 * math.sin(k * math.pi / 5)), gold, seg=8) for k in range(10)]; empty(f'jewel{i}', (BKX + .064, y, z), (0, 0, 90))
extrude('tm', [(-.36, .62), (.36, .62), (.36, 1.0), (.24, 1.18), (0, 1.26), (-.24, 1.18), (-.36, 1.0)], .05, (BKX + .024, 0, 0), silk, rot=(90, 0, 90), bevel=.006)
extrude('tp', [(-.30, 0), (.30, 0), (.30, .34), (-.30, .34)], .03, (TX + .58 - .02, 0, .14), marble, rot=(90 - 24, 0, 90)) if 0 else None
# the riddle plaque on its own stand beside the throne
PX, PY = X0 + 1.55, 1.75; box('pp', (.10, .10, .92), (PX, PY, .46), gold, bevel=.01, grain=False); box('ppb', (.34, .34, .05), (PX, PY, .025), marble, bevel=.01); box('ppt', (.05, 1.04, .74), (PX - .02, PY, 1.20), wood, bevel=.012, rot=(0, -14, -24)); empty('riddle', (PX, PY, 1.20), (0, 0, 66), tilt=14)
# the kite-maker's frame, north side
KX, KY = -13.55, W - .62; [box('kf', (.07, .07, 2.14), (KX + q * .92, KY, 1.07), wood, bevel=.01, grain=False) for q in (-1, 1)]; [box('kfb', (1.90, .06, .07), (KX, KY, z), wood, bevel=.01) for z in (.62, 2.06)]; box('kbk', (1.78, .012, 1.40), (KX, KY + .022, 1.34), blue, bevel=0); [box('kft', (.09, .56, .06), (KX + q * .92, KY, .03), wood, bevel=.01) for q in (-1, 1)]; [sphere('kk', .05, (KX + q * .92, KY, 2.17), gold, seg=14) for q in (-1, 1)]; empty('kites', (KX, KY + .014, 1.34), (0, 0, 0))
# the lamp steps, south side
LX, LY = -13.60, -W + .92; box('l0', (1.36, 1.36, .30), (LX, LY, .15), marble, bevel=.02); box('l1', (1.24, 1.24, .32), (LX, LY, .46), marble, bevel=.02); box('l2', (1.34, 1.34, .08), (LX, LY, .66), marble, bevel=.02); box('l3', (1.18, 1.18, .012), (LX, LY, .705), blue, bevel=.003); [box('lg', (1.26, 1.26, .02), (LX, LY, z), gold, bevel=.004) for z in (.315,)]; empty('lamps', (LX, LY, .712), (0, 0, 180))
# rug, guide, lamps, plants, floating lights
box('rug', (2.6, 1.30, .012), (CX + .35, 0, .006), red, bevel=.003); box('rug2', (2.42, 1.12, .004), (CX + .35, 0, .013), silk, bevel=0)
sx, sy = -12.75, 1.15; lathe('gs2', [(0, 0), (.17, 0), (.17, .04), (.10, .09), (.07, .16), (.07, .72), (.10, .80), (.15, .84), (.15, .88), (0, .88)], (sx, sy, 0), marble, seg=28); empty('guide', (sx, sy, .882), (0, 0, 145))
model('brass_vase_01', (X0 + .42, -W + .42, 0), 0, 1.5, budget=3000); model('brass_vase_03', (X0 + .45, W - .45, 0), 0, 1.5, budget=2500); model('brass_diya_lantern', (X0 + .62, -1.35, 0), 0, 1.3, budget=3000); potplant(X1 - .60, -W + .58, 80, blue, gold, flat('potsoil', (.05, .035, .025), 1))
hang((CX, 0, H + 1.04), 1.62, gold, glow, 1.5); lamp('POINT', (CX, 0, H - 1.05), (1, .62, .30), 44, .16)
for sx2 in (-1, 1):
    for s in (-1, 1): hang((CX + sx2 * 2.65, s * 2.55, H), .75, gold, glow, .9); lamp('POINT', (CX + sx2 * 2.65, s * 2.55, H - .98), (1, .62, .30), 13, .12)
lamp('POINT', (TX + 1.1, 0, 1.9), (1, .78, .50), 12, .25); lamp('AREA', (CX, 0, 2.9), (.50, .60, 1), 16, 5.0, (0, 0, 0)); lamp('POINT', (CX, 0, 1.5), (1, .74, .5), 10, .3)
for s in (-1, 1): lamp('AREA', (CX, s * (W + 1.8), 2.2), (.40, .48, 1), 30, 5.0, (s * 90, 0, 0), size_y=2)
empty('spawn', (X1 - .65, 0, 0), (0, 0, 90))
finish_room('palace_pavilion', 2048, 224)
