"""Maharaja's Palace, section 1: the peacock court at dusk."""
from palace import *; from palace import _finish
random.seed(41); reset(); 
X0, X1, W, H = -3.5, 3.5, 3.1, 3.9; PT = .24
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 2.2, *a, **q)
marble = tex('marble_01', 1.5, tint=(.78, .74, .68), key='palmarble', nor=.3); floor = picture('pal_floor', f'{G}/pal_floor.png', .30); floor['tile'] = 1.75; pink = picture('pal_pink', f'{G}/pal_pink.png', .85); pink['tile'] = 1.10; gold = flat('gold', (.86, .58, .20), .26, 1.0); teal = flat('teal', (.03, .17, .19), .35); red = flat('palred', (.33, .035, .05), .45); black = flat('inlay', (.05, .045, .05), .3); wood = tex('lacquered_cherry_wood', 1.0, tint=(.26, .10, .05), key='palwood', nor=.3); glow = flat('lampglow', (1, .62, .25), .5, 0, (1, .50, .16), 5.0); silk = tex('velour_velvet', .8, tint=(.50, .06, .16), key='palsilk', nor=.5); dark = flat('darkhole', (.012, .010, .014), 1); leafg = flat('leafg', (.05, .16, .07), .7)
DW, DS, DR = .58, 1.62, .70                                         # gate: half width, spring, rise
AW, AS, AR, SILL = .74, 1.78, .72, .62                              # garden arches
AC = (-2.10, 0.0, 2.10)
slab(X0, X1, -W, W, 0, floor)
# walls: gate to the west, a blind wall with the great door east, screens north, garden arches south
panel('ww', 'x', X0 - .02, [(-W, 0), (-DW - .04, 0)] + cusp(DW + .04, DS, DR + .04)[::-1][1:-1] + [(DW + .04, 0), (W, 0), (W, H), (-W, H)], .02, pink, 1, holes=[[(-2.17, 1.90), (-1.63, 1.90), (-1.63, 1.19), (-2.17, 1.19)]])
wall('x', X1, -W, W, 0, H, pink, face=-1); wall('y', W, X0, X1, 0, H, pink, [(-1.02, 1.02, 1.02, 2.10)], face=-1)
panel('sw', 'y', -W - .02, [(X0, 0), (X1, 0), (X1, H), (X0, H)], .02, pink, 1, holes=[pol2(cuspcut(AW + .04, AS, AR + .04, foot=SILL - .02), c) for c in AC])
q = plane('ceil', X1 - X0, 2 * W, (0, 0, H), picture('pal_ceil', f'{G}/pal_ceil.png', .8), rot=(90, 0, 0))
# dado: marble with a dark inlaid line, broken at the openings
D = 1.0; gw = [(-DW - .20, DW + .20)]
for ax, p, a0, a1, f, g in (('x', X0, -W, W, 1, gw), ('x', X1, -W, W, -1, [(-1.02, 1.02)]), ('y', W, X0, X1, -1, ()), ('y', -W, X0, X1, 1, [(c - AW - .15, c + AW + .15) for c in AC])):
    band(ax, p, a0, a1, .0, .14, .05, marble, f, g); band(ax, p, a0, a1, .14, D - .14, .022, marble, f, g if ax == 'x' else [(c - AW - .15, c + AW + .15) for c in AC] if p < 0 else ()); band(ax, p, a0, a1, D, .045, .05, marble, f, g if p != W else [(-1.16, 1.16)])
    for z in (.24, .86): band(ax, p, a0, a1, z, .016, .026, black, f, g if p != W else [(-1.16, 1.16)])
    band(ax, p, a0, a1, H - .34, .058, .05, gold, f); band(ax, p, a0, a1, H - .28, .28, .09, marble, f); petals(ax, p, a0 + .10, a1 - .10, H - .34, .17, marble, f)
# inlaid flowers along the dado
for ax, p, f, cs in (('x', X0, 1, (-2.55, -1.95, -1.35, 1.35, 1.95, 2.55)), ('x', X1, -1, (-2.6, -1.95, -1.35, 1.35, 1.95, 2.6)), ('y', W, -1, (-2.9, -2.2, -1.55, 1.55, 2.2, 2.9))):
    for c in cs:
        for k in range(8): a = k * math.pi / 4; O = palart.petal(c, .55, .025, .125, a, .032, 6); panel('fl', ax, p + f * .022, O, .006 if k % 2 else .0082, red if k % 2 else teal, f)
        panel('fc', ax, p + f * .022, circle(.026, 14, c, .55), .009, gold, f)
# columns in the corners and between the arches
for x in (X0 + .16, X1 - .16):
    for y in (-W + .16, W - .16): column(x, y, H - .28, marble, gold, .11)
for x in (-1.05, 1.05): column(x, -W + .12, H - .28, marble, gold, .085)
# the gate: marble arch, passage, two painted leaves that swing back against its sides
archway('x', X0, 0, DW, DS, DR, .20, .09, marble, 1); reveal('x', X0, 0, DW, DS, DR, .72, marble, 1); slab(X0 - .72, X0, -DW, DW, 0, floor)
for z0, z1 in ((DS + DR + .16, DS + DR + .205),): band('x', X0, -DW - .24, DW + .24, z0, z1 - z0, .12, gold, 1)
A = cusp(DW - .006, DS, DR, foot=.004); m = len(A) // 2; gate = picture('pal_gate', f'{G}/pal_gate.png', .55); HH = DS + DR
for s in (-1, 1):
    P = [(0, .004)] + (A[:m + 1] if s > 0 else A[m:][::-1]); P[-1] = (0, P[-1][1]); P = P if s > 0 else P[::-1]; o = extrude('leaf', P, .045, (X0 - .10, 0, 0), wood, 'move', rot=(90, 0, 90)); v = []; f = []; uvs = []
    fm = bpy.data.meshes.new('face'); N = len(P); fm.from_pydata([(X0 - .0765, y, z) for y, z in P], [], [tuple(range(N))]); lay = fm.uv_layers.new(name='UV0')
    for i, l in enumerate(fm.loops): y, z = P[l.vertex_index]; lay.data[i].uv = ((-y if 0 else y) / (2 * DW) + .5, z / HH)
    if fm.polygons[0].normal.x < 0: fm.flip_normals()
    fo = obj('face', fm); _finish(fo, gate, 'move', 0, None); kn = sphere('kn', .030, (X0 - .055, s * .07, 1.02), gold, 'move', 14); hb = []
    o = join('gateL' if s < 0 else 'gateR', [o, fo, kn] + hb, 'move', (X0 - .10, s * (DW - .006), 0)); o['open_rot'] = (0, 0, s * 88); o['ghost'] = 1
# the great door you came in by, shut
archway('x', X1, 0, .80, 1.75, .80, .20, .10, marble, -1); A = cusp(.80, 1.75, .80, foot=0); panel('gd', 'x', X1 - .001, A, .03, wood, -1); 
for s in (-1, 1):
    for i in range(6):
        for j in range(3): sphere('st', .022, (X1 - .036, s * (.14 + j * .22), .30 + i * .28), gold, seg=10, scale=(.7, 1, 1))
box('gdm', (.012, .012, 2.42), (X1 - .034, 0, 1.22), dark, bevel=0); 
for s in (-1, 1): lathe('ring', [(.055, -.007), (.069, -.007), (.069, .007), (.055, .007), (.055, -.007)], (X1 - .05, s * .10, 1.05), gold, seg=24, rot=(0, 90, 0))
# garden arches: frames, sills, low pierced screens, curtains, the garden itself
for c in AC:
    H0 = AS + AR + .14; A = pol2(cusp(AW, AS, AR, foot=SILL), c); k = len(A) // 2; R = [(c + AW + .15, SILL), (c + AW + .15, H0), (c, H0), A[k]] + A[:k][::-1]; L = [(c - AW - .15, H0), (c - AW - .15, SILL)] + A[k + 1:][::-1] + [A[k], (c, H0)]
    for P in (R, L): panel('gf', 'y', -W, P, .07, marble, 1)
    reveal('y', -W, c, AW, AS, AR, .42, marble, 1, foot=SILL); box('sill', (2 * AW + .36, .62, .07), (c, -W - .14, SILL - .034), marble, bevel=.012); band('y', -W, c - AW - .15, c + AW + .15, .0, SILL - .07, .06, marble, 1)
    for i in range(3): panel('sp', 'y', -W + .06, [(c - .66 + i * .45, .12), (c - .24 + i * .45, .12), (c - .24 + i * .45, .48), (c - .66 + i * .45, .48)], .010, teal, 1); [panel('sf', 'y', -W + .07, palart.petal(c - .45 + i * .45, .30, .02, .13, j * math.pi / 4, .030, 6), .008, gold, 1) for j in range(8)]
    jali('rj', 'y', -W - .34, c - AW + .01, c + AW - .01, SILL, SILL + .40, marble, 1, cell=.118, d=.035); box('rjt', (2 * AW - .02, .07, .045), (c, -W - .322, SILL + .42), marble, bevel=.01)
backdrop('garden', 13, -2.6, 7.4, 187, 353, (0, -W + 1.2, 0), picture('pal_gardenp', f'{G}/pal_garden.png', 1), u=(15 / 196, 181 / 196))      # any further round and it stands in the pavilion, two rooms away
# north wall: the frame for the moonlight screens. The game draws what shines through.
box('bx', (2.30, .02, 1.34), (0, W + .16, 1.56), dark, bevel=0)
for s in (-1, 1): box('fj', (.13, .30, 1.08), (s * 1.085, W + .02, 1.56), marble, bevel=.012, grain=False); box('fh', (2.30, .30, .13), (0, W + .02, 1.56 + s * .605), marble, bevel=.012)
for s in (-1, 1): box('rail', (2.04, .05, .020), (0, W - .075, 1.56 + s * .528), gold, bevel=.004)
empty('screens', (0, W - .075, 1.56), (0, 0, 0)); archway('y', W, 0, 1.18, 2.36, .62, .12, .06, marble, -1, lobes=11, foot=2.24, top=.10)
A = cusp(1.18, 2.36, .62, 11, foot=2.24); panel('tym', 'y', W, A, .012, teal, -1)
for j in range(-2, 3): [panel('tf', 'y', W - .012, palart.petal(j * .36, 2.52 + .10 * (2 - abs(j)), .015, .11, i * math.pi / 4, .026, 6), .006, gold, -1) for i in range(8)]
# the rangoli stand in the middle of the floor
RX, RY = .55, .15; n = 16; lathe('pl', [(0, 0), (1.02, 0), (1.02, .07), (.94, .11), (.90, .16), (.90, .44), (.97, .50), (1.00, .54), (1.00, .60), (0, .60)], (RX, RY, 0), marble, seg=48, smooth=30); lathe('plg', [(.905, .25), (.915, .26), (.915, .34), (.905, .35)], (RX, RY, 0), gold, seg=48); empty('rangoli', (RX, RY, .602), (0, 0, 90))
# a cupboard in the west wall with a two-dial lock
CX, CZ = -1.90, 1.52; panel('cbf', 'x', X0, [(CX - .36, CZ - .40), (CX + .36, CZ - .40), (CX + .36, CZ + .46), (CX - .36, CZ + .46)], .07, marble, 1, holes=[pol2([(y, z + CZ - .32) for y, z in cuspcut(.25, .34, .24, 5, foot=0, dip=.03)], CX)])
box('cbb', (.02, .62, .78), (X0 - .200, CX, 1.545), teal, bevel=0); box('cbs', (.25, .58, .03), (X0 - .070, CX, 1.177), marble, bevel=0, grain=False); box('cbt', (.21, .58, .03), (X0 - .100, CX, 1.913), teal, bevel=0); [box('cbw', (.21, .03, .76), (X0 - .100, CX + q * .283, 1.545), teal, bevel=0) for q in (-1, 1)]; lamp('POINT', (X0 - .05, CX, 1.80), (1, .75, .45), .5, .03)
A = cusp(.247, .34, .24, 5, foot=0, dip=.03); o = panel('cdoor', 'x', X0 + .042, pol2([(y, z + CZ - .318) for y, z in A], CX), .016, red, 1, kind='move')
Q = [o] + [panel('cdf', 'x', X0 + .058, palart.petal(CX, CZ + .06, .02, .085, i * math.pi / 4, .022, 6), .004, gold, 1, kind='move') for i in range(8)]; o = join('cupdoor', Q, 'move', (X0 + .05, CX - .247, CZ)); o['open_rot'] = (0, 0, 105); empty('cuphome', (X0 - .085, CX, 1.193), (0, 0, 90)); empty('dials', (X0 + .058, CX, CZ - .165), (0, 0, 90))
# the procession table, south-west, under the peacock's eye
TX, TY = -2.02, -1.60; box('tt', (.98, .98, .05), (TX, TY, .80), wood, bevel=.01); 
for i in (-1, 1):
    for j in (-1, 1): lathe('tl', [(0, 0), (.040, 0), (.045, .03), (.026, .08), (.040, .30), (.028, .52), (.045, .70), (.050, .775), (0, .775)], (TX + i * .40, TY + j * .40, 0), wood, seg=14)
for i in (-1, 1): box('ta', (.90, .03, .10), (TX, TY + i * .43, .725), wood, bevel=.004); box('ta', (.03, .90, .10), (TX + i * .43, TY, .725), wood, bevel=.004)
empty('board', (TX, TY, .826), (0, 0, 0))
# furniture, lamps, plants
sx, sy = 1.72, 1.98; lathe('gs', [(0, 0), (.17, 0), (.17, .04), (.10, .09), (.07, .16), (.07, .72), (.10, .80), (.15, .84), (.15, .88), (0, .88)], (sx, sy, 0), marble, seg=28); lathe('gsg', [(.072, .44), (.090, .46), (.072, .48)], (sx, sy, 0), gold, seg=24); empty('guide', (sx, sy, .882), (0, 0, 120))
model('planter_pot_clay', (3.05, -2.55, 0), 0, 1.0, budget=2500) if os.path.isdir(f'{ASSETS}/models/planter_pot_clay') else None
potplant(-2.94, 2.54, 40, teal, gold, flat('potsoil', (.05, .035, .025), 1)); model('brass_vase_01', (2.95, 2.55, 0), 0, 1.5, budget=3000); model('brass_vase_03', (2.62, 2.72, 0), 60, 1.2, budget=2500); model('carved_wooden_elephant', (2.98, -1.62, 0), 250, 2.2, budget=7000); model('brass_diya_lantern', (-1.05, -2.72, 0), 0, 1.0, budget=3000)
for i, (x, y) in enumerate(((-2.35, 1.35), (2.35, 1.35), (-2.35, -1.05), (2.35, -1.05))): hang((x, y, H), 1.05, gold, glow, 1.0); lamp('POINT', (x, y, H - 1.30), (1, .60, .28), 20, .12)
for c in AC: lamp('AREA', (c, -W - .95, 2.0), (1, .52, .44), 9, 1.2, (90, 0, 0), size_y=1.3)
lamp('POINT', (0, 0, 3.2), (1, .80, .60), 34, .5); lamp('POINT', (.5, 0, 1.6), (1, .74, .52), 8, .3); lamp('AREA', (0, W - .35, 2.3), (.62, .70, 1), 8, 1.4, (35, 0, 0)); lamp('POINT', (X0 + .9, 0, 2.6), (1, .74, .48), 7, .2)
empty('spawn', (2.6, 0, 0), (0, 0, 90))
finish_room('palace_court', 2048, 224)
