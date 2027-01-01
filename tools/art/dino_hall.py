"""Dinosaur Island, section 1: the fossil hall, with something that used to swim hung from the beams and the jungle at the windows."""
from dino import *
random.seed(201); reset(); X0, X1, W, H = -3.5, 3.5, W3, 4.0; M = mats(); HF, TOP = .95, 2.46; X12 = -3.85; R = random.Random(5)
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['boards'], up=False)
WN = ((-2.45, -.75), (.75, 2.45)); WZ = (.62, 3.10)
boarded('y', W, X0, X1, H, M, -1); boarded('y', -W, X0, X1, H, M, 1, [(a, b, *WZ) for a, b in WN]); boarded('x', X1, -W, W, H, M, -1, [(-.62, .62, -1, 2.24)]); boarded('x', X0, -W, W, H, M, 1, [(-HF, HF, -1, TOP)])
for a, b in WN: tallwindow(a, b, *WZ, -W, M, 1)
outside('vista', f'{G}/dino_jungle.jpg', 0, -3.0, 270, M, r=9.0)
for x in (-2.55, 0, 2.55): box('bm', (.20, 2 * W - .02, .24), (x, 0, H - .12), M['wood'], bevel=.016)
box('bm', (2 * X1 - .02, .16, .15), (0, 0, H - .315), M['wood'], bevel=.014)
for x in (-2.55, 2.55):
    for s in (-1, 1): box('kn', (.12, .11, .95), (x, s * (W - .30), H - .56), M['wood'], bevel=.012, rot=(s * 42, 0, 0))
for x in (X0 + .08, X1 - .08):
    for y in (-W + .08, W - .08): post(x, y, H - .01, M, .15)
# the swimmer
swimmer(M, [(3.02, .55, 3.05), (2.50, .42, 3.08), (1.90, .10, 3.16), (1.15, -.16, 3.26), (.35, -.10, 3.30), (-.40, .14, 3.24), (-1.05, .30, 3.16), (-1.42, .08, 3.18), (-1.66, -.42, 3.22), (-1.74, -.96, 3.16), (-1.78, -1.40, 2.98)], (.10, .36, .55, .80), H - .24)
# west: the ribs, the sign, and a case either side
through(X0, X12, HF, TOP, M, 1, 'floor'); doorcase(X0, HF, TOP, M, 1); [ribdoor(-3.62, s, HF, TOP, M) for s in (-1, 1)]
box('sg', (.045, 2.56, .47), (X0 + .0225, 0, 3.02), M['brass'], bevel=.010, grain=False); plane('sp', 2.50, .469 * .9, (X0 + .0465, 0, 3.02), M['sign'], rot=(0, 0, 90)); cabinet(X0 + .001, 1.20, 2.62, M, 1, 2.14, .34, 2); empty('steps', (X0 + .030, -1.92, 1.58), (0, 0, 90)); empty('guide', (-2.72, -1.96, 0), (0, 0, 52))
# north: a slice of cliff with the layers board on it, and the board for names
box('cf', (2.96, .07, 2.74), (-1.52, W - .0355, 1.66), M['wood'], bevel=.014); plane('cl', 2.80, 2.58, (-1.52, W - .0725, 1.66), M['cliff'], rot=(0, 0, 0)); box('cs', (3.02, .22, .10), (-1.52, W - .11, .30), M['wood'], bevel=.016); empty('strata', (-1.52, W - .100, 1.56)); empty('names', (1.72, W - .030, 1.84))
for i, (x, r, k, a) in enumerate(((-2.78, .145, 'bone', 20), (-.30, .175, 'red', 200), (-.68, .11, 'bone', 80))): ammonite(x, W - .135, .352 + r * 1.0, r, M, (84, 0, a * .05), k)
# south: a tray of mud under the windows, with a clock and a barometer between them
TX, TY, TH = 0, -1.60, .80; box('tt', (1.62, 1.16, .07), (TX, TY, TH - .035), M['wood'], bevel=.012); box('ta', (1.50, 1.04, .14), (TX, TY, TH - .14), M['wood'], bevel=.010)
for a in (-1, 1):
    for b in (-1, 1): box('tl', (.10, .10, TH - .07), (TX + a * .69, TY + b * .46, (TH - .07) / 2), M['wood'], bevel=.014)
    box('ts', (1.34, .06, .06), (TX, TY + a * .47, .20), M['wood'], bevel=.008)
empty('tracks', (TX, TY, TH + .0005), (0, 0, 180))
notice('y', -W, 0, 2.62, 1, M, 1, .78); cyl('ba', .17, .05, (0, -W + .026, 2.06), M['brass'], seg=40, rot=(90, 0, 0), bevel=.008); cyl('bb', .145, .012, (0, -W + .056, 2.06), M['cream'], seg=40, rot=(90, 0, 0)); [box('bt', (.006, .003, .022), (.118 * math.sin(a), -W + .0632, 2.06 + .118 * math.cos(a)), M['black'], bevel=0, rot=(0, math.degrees(a), 0), grain=False) for a in np.linspace(-2.3, 2.3, 13)]; box('bn', (.008, .004, .105), (.030, -W + .0645, 2.095), M['red'], bevel=0, rot=(0, 40, 0), grain=False); sphere('bp', .012, (0, -W + .065, 2.06), M['brass'], seg=12)
for x in (-2.95, 2.95): bx = x; lathe('tb', [(0, 0), (.20, 0), (.24, .03), (.27, .40), (.285, .41), (.285, .44), (.25, .44), (.24, .40), (0, .39)], (bx, -2.52, 0), M['teal'], seg=32)
plants([('cala', -2.95, -2.52, 1.15, .385), ('fern', -2.95, -2.52, 1.0, .385), ('fern', 2.95, -2.52, 1.25, .385), ('anth', 2.97, -2.50, .9, .385)], 3)
# east: the front door, the map, macs and boots
box('fd', (.06, 1.34, 2.32), (X1 + .034, 0, 1.16), M['green'], bevel=.006, grain=False); doorcase(X1, .58, 2.20, M, -1, .13)
for z, h in ((.58, .80), (1.62, .98)):
    for s in (-1, 1): box('fp', (.022, .42, h), (X1 - .001, s * .265, z), M['green'], bevel=.012, grain=False)
sphere('fk', .036, (X1 - .075, .49, 1.04), M['brass'], seg=18); cyl('fk', .016, .07, (X1 - .035, .49, 1.04), M['brass'], seg=14, rot=(0, 90, 0)); cyl('fe', .034, .012, (X1 - .008, .49, 1.04), M['brass'], seg=20, rot=(0, 90, 0), bevel=.003); box('mt', (.62, 1.02, .016), (X1 - .36, 0, .008), M['sack'], bevel=.004, grain=False)
framedpic('x', X1, 1.86, 1.84, 1.66, 1.1066, M, 'map', -1, t=.06); crate(3.10, 2.52, .66, .58, .52, M, 2); crate(3.12, 2.54, .50, .44, .36, M, -7, .521, True); crate(2.42, 2.66, .52, .44, .40, M, 4)
box('rl', (.030, 1.66, .11), (X1 - .016, -1.76, 1.86), M['wood'], bevel=.008)
for i, (y, c) in enumerate(((-1.12, 'yellow'), (-1.55, 'teal'), (-1.98, 'yellow'), (-2.40, 'red'))): hook(y, 1.86, X1 - .016, M); mac(y, 1.80, X1 - .016, M, -1, c, (.98, .88, 1.0, .60)[i], i)
for i, (y, c) in enumerate(((-1.14, 'green'), (-1.56, 'yellow'), (-1.97, 'green'))): boots(3.30, y, M, 180, c)
poster('x', X1, -1.76, 2.52, 0, M, -1, .80) if 0 else notice('x', X1, -1.76, 2.22, 2, M, -1, .66)
plane('rg', 2.60, 2.60, (.35, .35, .006), M['rug'], rot=(-90, 0, 0)) if 0 else lathe('rg', [(0, .0055), (1.28, .0055), (1.30, .001)][::-1] if 0 else [(1.30, .0005), (1.292, .0060), (0, .0062)], (.35, .55, 0), M['rug'], seg=64)
rg = bpy.data.objects[-1] if 0 else [o for o in bpy.data.objects if o.name.startswith('rg')][-1]
for l in rg.data.loops: c = rg.data.vertices[l.vertex_index].co; rg.data.uv_layers[0].data[l.index].uv = (.5 + c.x / 2.62, .5 + c.y / 2.62)
# light: storm lamps on the beams, and a green morning coming in
for x, y in ((-2.55, 1.55), (-2.55, -1.55), (0, 1.75), (2.55, 1.55), (2.55, -1.55)): lantern(x, y, 2.90, M, H - .24 - 2.96, 1.1, 27)
for a, b in WN: lamp('AREA', ((a + b) / 2, -W - .30, 1.95), (.55, .84, .80), 60, b - a - .1, (-90, 0, 0), 2.3)
lamp('AREA', (0, .3, H - .45), (1, .86, .66), 34, 2.2, (0, 0, 0), 3.0)
finish_room('dino_hall', 2048, 192)
