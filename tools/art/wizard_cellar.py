"""Wizard's Academy, section 1: the potions cellar."""
from castle import *; import art2d
random.seed(21); reset(); G = f'{ASSETS}/gen'; art2d.books()
X0, X1, W, SP, RI = -3.4, 3.4, 2.9, 2.35, 1.40; PT = .25
_lamp = lamp
def lamp(k, at, col, power, *a, **q): _lamp(k, at, col, power * 2.2, *a, **q)
stone = tex('castle_slatesb', 2.6, tint=(.34, .345, .365), key='cellwall', nor=1.0); brick = tex('castle_brick_07', 1.9, tint=(.46, .36, .32), key='cellvault', nor=1.0); floor = tex('slate_floor_02', 2.3, tint=(.24, .225, .235), key='cellfloor', nor=1.0); cut = tex('rock_pitted_mossy', 1.6, tint=(.40, .385, .375), key='cellcut', nor=.7)
wood = tex('medieval_wood', 1.1, tint=(.26, .15, .085), key='cellwood', nor=.8); dark = tex('old_wood_floor', 1.2, tint=(.15, .095, .065), key='celldark', nor=.8); iron = flat('iron', (.05, .05, .055), .45, .9); brass = flat('brass', (.72, .46, .15), .28, 1.0); copper = flat('copper', (.62, .29, .16), .30, 1.0); wax = flat('wax', (.78, .70, .54), .55); cork = flat('cork', (.42, .29, .17), .9); velvet = tex('velour_velvet', .6, tint=(.24, .03, .10), key='toadvelvet', nor=.6); book = picture('books', f'{G}/books.png', .62); straw = flat('herb', (.23, .27, .12), .9); soot = flat('soot', (.015, .014, .014), .95)
gl = [flat(f'bottle{i}', c, .12) for i, c in enumerate(((.05, .20, .12), (.25, .08, .03), (.05, .10, .26), (.20, .04, .16), (.26, .19, .05)))]
DW, DH, DR = .58, 2.30, .75                                          # gargoyle's doorway
slab(X0, X1, -W, W, 0, floor); vault('vault', X0, X1, W, SP, RI, brick, pointed=PT)
WX, WZ, WW, WH = -.55, 1.24, .92, .92                               # stained glass, north wall: centre x, sill z, half width, height
wall('y', W, X0, X1, 0, SP, stone, [(WX - WW, WX + WW, WZ, WZ + WH)], face=-1); wall('y', -W, X0, X1, 0, SP, stone, face=1)
endwall('west', X0, W, SP, RI, stone, 1, holes=[gothic(DW, DH, DR)], pointed=PT); endwall('east', X1, W, SP, RI, stone, -1, pointed=PT)
for x in (-2.35, -0.0, 2.35)[::2]: rib(x, W, SP, RI, .30, .16, cut, pointed=PT, foot=0)
for x in (X0 + .06, X1 - .06): rib(x, W, SP, RI, .12, .12, cut, pointed=PT, foot=0)
for f, y in ((1, -W), (-1, W)):
    for a, b in ((X0 + .12, -2.50), (-2.20, 2.20), (2.50, X1 - .12)): box('sk', (b - a, .07, .20), ((a + b) / 2, y + f * .035, .10), cut, bevel=.02, grain=False)
# gargoyle's door
surround(X0, DW, DH, DR, .20, .16, cut, 1); P = [extrude('dd', gothic(DW - .003, DH + .0, DR), .09, (X0 - .085, 0, .004), dark, 'move', rot=(90, 0, 90))]
for z in (.42, 1.62): P.append(box('dst', (.02, 2 * DW - .10, .07), (X0 - .032, 0, z), iron, 'move', bevel=.006))
for y in (-.44, -.22, .22, .44):
    for z in (.42, 1.62): P.append(sphere('dn', .017, (X0 - .022, y, z), iron, 'move', 10))
o = join('door', P, 'move', (X0 - .085, -DW, 0)); o['open_loc'] = (0, 0, -2.40); empty('gargoyle', (X0 + .01, -1.22, 1.42), (0, 0, 90)); box('gb', (.10, .56, .66), (X0 + .04, -1.22, 1.40), cut, bevel=.03, grain=False)
for q in (-1, 1): wall('y', q * DW, X0 - .70, X0, 0, DH - DR, cut, face=-q)
mesh('dvault', [(x, y, z) for x in (X0 - .70, X0) for y, z in arc(DW, DH - DR, DR, 16, .8)], [(i, 17 + i, 17 + i + 1, i + 1) for i in range(16)], cut); slab(X0 - .70, X0, -DW, DW, 0, floor)
# the way you came in: shut and barred
surround(X1, .62, 2.25, .75, .20, .14, cut, -1); extrude('ed', gothic(.62, 2.25, .75), .05, (X1 - .035, 0, 0), dark, rot=(90, 0, 90))
for z in (.5, 1.5): box('es', (.02, 1.10, .08), (X1 - .068, 0, z), iron, bevel=.006)
box('ebar', (.07, 1.62, .13), (X1 - .12, 0, 1.02), wood, bevel=.012)
for q in (-1, 1): box('ebk', (.12, .07, .20), (X1 - .10, q * .72, 1.0), iron, bevel=.008)
# stained glass over the mixing bench
for q in (-1, 1): box('wj', (.13, .16, WH + .13), (WX + q * (WW + .055), W - .04, WZ + WH / 2 + .055), cut, bevel=.02, grain=False)
box('wl', (2 * WW + .30, .18, .14), (WX, W - .045, WZ + WH + .06), cut, bevel=.022)
for i in (-1, 0, 1): box('wm', (.055, .10, WH), (WX + i * WW / 2, W - .01, WZ + WH / 2), cut, bevel=.012, grain=False)
box('sill', (2 * WW + .34, .30, .09), (WX, W - .10, WZ - .045), cut, bevel=.018)
empty('window', (WX, W - .015, WZ)); 
# bench, with a rack for four flasks and three dropper bottles
BX, BY = WX, W - .42; box('bt', (2.30, .62, .07), (BX, BY, .90), wood, bevel=.014)
for q in (-1, 1):
    for r in (-1, 1): box('bl', (.09, .09, .865), (BX + q * 1.02, BY + r * .22, .4325), dark, bevel=.012)
box('bs', (2.10, .50, .04), (BX, BY, .28), dark, bevel=.008); box('rack', (1.36, .17, .05), (BX, BY + .12, .96), dark, bevel=.010); 
for i in range(4): empty(f'flask{i}', (BX - .48 + i * .32, BY + .12, .985)); lathe('rr', [(.056, 0), (.070, 0), (.070, .010), (.056, .010)], (BX - .48 + i * .32, BY + .12, .985), brass, seg=28)
for i in range(3): empty(f'drop{i}', (BX - .34 + i * .34, BY - .16, .935))
for i in range(9): bottle((BX - .92 + i * .23 + random.uniform(-.03, .03), BY + random.uniform(-.1, .1), .30), random.uniform(.16, .30), gl[i % 5], cork, i % 4)
candle('b0', (BX + 1.02, BY + .14, .935), .16, wax); candle('b1', (BX - 1.02, BY + .10, .935), .11, wax)
# ingredient shelves, south wall
SX = .30
for z in (1.02, 1.46, 1.90): box('sh', (2.96, .28, .045), (SX, -W + .14, z), wood, bevel=.010)
for q in (-1.42, -.47, .47, 1.42):
    for z in (1.02, 1.46, 1.90): box('br', (.05, .22, .05), (SX + q, -W + .12, z - .045), iron, bevel=.006); box('br2', (.05, .02, .16), (SX + q, -W + .012, z - .10), iron, bevel=.004)
for i in range(10): empty(f'jar{i}', (SX - 1.20 + (i % 5) * .60, -W + .15, 1.0425 if i > 4 else 1.4825))
r = random.Random(6)
for i in range(13): bottle((SX - 1.36 + i * .225 + r.uniform(-.03, .03), -W + .14 + r.uniform(-.03, .03), 1.9225), r.uniform(.13, .19), gl[r.randrange(5)], cork, r.randrange(4))
barrel((-1.75, -W + .42, 0), .30, .82, wood, iron); barrel((-2.62, -W + .52, 0), .0001 + .27, .74, wood, iron) if 0 else None; barrel((2.05, -W + .40, 0), .29, .80, wood, iron)
cluster('br', (-1.75, -W + .42, .795), wax, 5, 3)
KX, KY = .10, -W + .34  # an open crate of rolled-up spells
box('crate', (.50, .40, .02), (KX, KY, .03), wood, bevel=.003)
for sx in (-1, 1):
    for sy in (-1, 1): box('crate', (.035, .035, .34), (KX + sx * .2275, KY + sy * .1775, .17), dark, bevel=.003)
for k in range(3):
    for sy in (-1, 1): box('crate', (.52, .016, .086), (KX, KY + sy * .203, .055 + k * .108), wood, bevel=.003)
    for sx in (-1, 1): box('crate', (.016, .39, .086), (KX + sx * .252, KY, .055 + k * .108), wood, bevel=.003)
for k, (px, py, ln, tx, ty) in enumerate([(-.15, .06, .46, 6, -5), (-.05, -.07, .52, -7, 4), (.05, .08, .43, 5, 6), (.14, -.05, .50, -4, -7), (.02, .0, .40, 9, 0)]): lathe('scr', [(0, 0), (.030, 0), (.030, ln), (.022, ln), (.020, ln - .02), (0, ln - .02)], (KX + px, KY + py, .042), wax, seg=14, rot=(tx, ty, 0))
model('wine_barrel_01', (.95, -W + .42, 0), 20, .62, budget=3500) if os.path.exists(f'{ASSETS}/models/wine_barrel_01') else None
books_obj('bstk', [(-.45 + .02 * k, -W + .30, .012 + k * .047, 90, 90, .045, .25 + .02 * (k % 2), .19, (k * 7) % 63, 2 + k % 5) for k in range(0)], book) if 0 else None
# cauldron on its hearth
CX, CY = -.35, 0; lathe('hearth', [(0, 0), (.80, 0), (.80, .10), (.76, .13), (.52, .13), (.50, .05), (0, .05)], (CX, CY, 0), cut, seg=12, smooth=20)
for i in range(3): a = i * 2.094 + .5; cyl('leg', .026, .34, (CX + .30 * math.cos(a), CY + .30 * math.sin(a), .20), iron, seg=10)
lathe('caul', [(0, .30), (.20, .31), (.36, .40), (.43, .56), (.42, .72), (.36, .83), (.37, .86), (.42, .88), (.42, .91), (.35, .91), (.33, .84), (.385, .72), (.39, .58), (.33, .44), (.18, .36), (0, .35)], (CX, CY, 0), iron, seg=44); empty('brew', (CX, CY, .775)); empty('fire', (CX, CY, .08))
r = random.Random(9)
for i in range(7): a = i * .9; cyl('log', .036, .46, (CX + .10 * math.cos(a), CY + .10 * math.sin(a), .10 + .03 * (i % 2)), dark, seg=9, rot=(90 + r.uniform(-8, 8), 0, math.degrees(a)))
for q in (-1, 1): lathe('ring', [(.045 + .010 * math.cos(t), .010 * math.sin(t)) for t in [k * math.pi / 4 for k in range(9)]], (CX, CY + q * .455, .68), brass, seg=18, rot=(0, 90, 0))
# lectern with the recipe, by the way in
LX, LY = .95, 1.15; box('lp', (.42, .42, .06), (LX, LY, .03), dark, bevel=.012); cyl('lc', .045, .92, (LX, LY, .50), dark, seg=12); box('lt', (.62, .46, .035), (LX, LY, 1.04), wood, bevel=.010, rot=(26, 0, -35)); empty('recipe', (LX, LY, 1.04), (26, 0, -35))
for q in (-1, 1): a = rad(-35); candle(f'l{q + 1}', (LX + q * .40 * math.cos(a), LY + q * .40 * math.sin(a), 1.10), .12, wax); cyl('ls', .012, .30, (LX + q * .34 * math.cos(a), LY + q * .34 * math.sin(a), 1.0), brass, seg=8) if 0 else None; lathe('lcup', [(0, 0), (.035, .004), (.040, .022), (.034, .022), (.0, .012)], (LX + q * .40 * math.cos(a), LY + q * .40 * math.sin(a), 1.086), brass, seg=16); box('larm', (.12, .02, .014), (LX + q * .345 * math.cos(a), LY + q * .345 * math.sin(a), 1.075), brass, rot=(0, 0, -35), bevel=.002)
# corners: cabinet, desk, stool with the toad, herbs overhead
model('GothicCabinet_01', (2.78, W - .36, 0), 0, .92, budget=5000); model('SchoolDesk_01', (1.85, 2.15, 0), 200, 1.0, budget=2500)
for i, (x, y) in enumerate(((-2.95, 2.35), (-3.0, -2.35))): bottle((x, y, 0), .52 if i else .44, gl[2 * i], cork, 1)
TX, TY = -1.95, 1.55; model('wooden_stool_01', (TX, TY, 0), 20, 1.0, budget=2000); 
hs = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' and 'stool' in o.name.lower() for c in o.bound_box); lathe('cush', [(0, 0), (.15, .004), (.18, .03), (.165, .058), (.09, .07), (0, .062)], (TX, TY, hs - .002), velvet, seg=28); empty('guide', (TX, TY, hs + .060), (0, 0, 52)); print('stool top', hs)
for k, (x, y) in enumerate(((1.1, -1.5), (1.45, -1.25), (-1.3, -1.7), (1.5, 1.35), (-1.4, 1.75), (.6, -1.75))):
    z = SP + RI * ((1 - PT) * math.sqrt(1 - (y / W) ** 2) + PT * ((1 - abs(y) / W) ** .62 * .55 + math.sqrt(1 - (y / W) ** 2) * .45)); L = z - 2.32; cyl('str', .004, L + .05, (x, y, z - L / 2), iron, seg=6); rr = random.Random(k)
    for j in range(9): a = j * .7; cyl('hb', .010, .30, (x + .035 * math.cos(a), y + .035 * math.sin(a), 2.20), straw, seg=5, rot=(rr.uniform(-14, 14), rr.uniform(-14, 14), 0), r2=.022)
z = SP + RI; cyl('lch', .010, z - 2.72, (CX, CY, z - (z - 2.72) / 2), iron, seg=8); lathe('hoop', [(.52, 0), (.545, 0), (.545, .05), (.52, .05)], (CX, CY, 2.42), iron, seg=36)
for i in range(3): a = i * 2.094; b = Vector((CX + .53 * math.cos(a), CY + .53 * math.sin(a), 2.46)); t = Vector((CX, CY, 2.73)); d = t - b; c = cyl('lsp', .006, d.length, tuple((b + t) / 2), iron, seg=6); c.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
for i in range(8): a = i * math.pi / 4 + .2; p = (CX + .533 * math.cos(a), CY + .533 * math.sin(a), 2.47); lathe('hc', [(0, 0), (.036, .002), (.040, .016), (0, .010)], p, iron, seg=14); candle(f'h{i}', (p[0], p[1], p[2] + .008), .085, wax, .017)
cluster('f', (2.95, -2.30, 0), wax, 6, 8, .13, (.08, .34)); cluster('g', (-2.72, 1.72, 0), wax, 4, 4, .10, (.08, .26))
empty('spawn', (2.55, 0, 0), (0, 0, 90))
# light: warm candles, cold moon through the glass, a green breath from the pot
lamp('POINT', (CX, CY, 2.62), (1, .66, .34), 74, .30); lamp('POINT', (LX, LY, 1.40), (1, .62, .30), 13, .10); lamp('POINT', (BX + .95, BY, 1.22), (1, .62, .30), 13, .06); lamp('POINT', (BX - .95, BY, 1.18), (1, .62, .30), 11, .06); lamp('POINT', (-1.75, -W + .48, 1.15), (1, .62, .30), 16, .10); lamp('POINT', (2.85, -2.2, .5), (1, .60, .28), 20, .12); lamp('POINT', (-2.65, 1.75, .45), (1, .60, .28), 14, .10); lamp('POINT', (CX, CY, .22), (1, .42, .14), 22, .12); lamp('POINT', (CX, CY, 1.05), (.30, 1, .55), 15, .22)
lamp('AREA', (SX, -1.2, 2.9), (1, .74, .48), 32, 1.2, (-28, 0, 0)); lamp('AREA', (WX, W - .25, WZ + .75), (.45, .55, 1), 34, 1.0, (-90, 0, 0), 1.3); lamp('POINT', (X0 - .5, 0, 1.9), (1, .7, .4), 3, .1); lamp('POINT', (X0 + .9, .9, 2.4), (1, .68, .38), 15, .2)
finish_room('wizard_cellar', 2048, 224)
