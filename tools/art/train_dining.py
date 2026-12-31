"""Midnight Express, section 1: the dining car, warm and empty, with midnight snow outside."""
from train import *
random.seed(81); reset(); M = mats(); M['shade'] = flat('silkshade', (1, .46, .30), .7, 0, (1, .36, .16), .9); M['blue'] = flat('envblue', (.42, .54, .70), .8); M['pink'] = flat('envpink', (.74, .46, .42), .8); r = random.Random(4)
X0, X1 = -3.5, 3.5; DW, DH = .58, 2.06; WX = (-2.2, 0, 2.2); WZ = (.98, 1.86)
shell(X0, X1, M, M['cherry'], M['cherry'], M['floor'], ([(x, 1.14) for x in WX], [(x, 1.14) for x in WX]), WZ, ribs=())
end(X1, -1, M, M['cherry']); end(X0, 1, M, M['cherry'], (DW, DH)); link(-4.2, X0, DW, DH, M, M['plank'], M['cherry'])
for s in (-1, 1): panels(X0 + .06, X1 - .06, s, M); rack(-3.3, 3.3, s, M)
for x in (-1.1, 1.1):
    for s in (-1, 1): sconce(x, s, 1.98 if False else 1.995, M, 6) if False else None
for x in (-3.42, -1.1, 1.1, 3.42): rib(x, WD, SP, RS, .10, .030, M['dark'], 20, foot=SP - .05)
for x in (-2.2, 0, 2.2): dome(x, 0, M, .17, 30)
box('crw', (X1 - X0, .10, .03), (0, 0, SP + RS - .012), M['maple'], bevel=.008)
plane('runner', 7.7, 1.42, (-.35, 0, .010), picture('trainrug', f'{G}/train_rug.png', .95), rot=(-90, 0, 0), uv=(0, 0, 4, 1))
for i, (x, s) in enumerate([(x, s) for s in (1, -1) for x in WX]): empty(f'pane{i}', (x, s * (WD + .055), (WZ[0] + WZ[1]) / 2), (0, 0, 0 if s > 0 else 180))
backdrop('nightview', 26, -14.6, 17.4, 0, 360, (-9, 0, 0), picture('train_vista_night', f'{G}/train_vista_night.jpg', 1), n=80)
# east end: a dresser with silver and glasses, a clock, two framed views. No door that looks like a way out
box('bd', (.46, 1.70, .92), (X1 - .25, 0, .46), M['dark'], bevel=.012, grain=False); box('bdt', (.52, 1.80, .04), (X1 - .27, 0, .94), M['maple'], bevel=.012, grain=False)
for i in range(3): y = (i - 1) * .55; box('bdd', (.02, .50, .70), (X1 - .485, y, .46), M['cherry'], bevel=.010, grain=False); box('bdi', (.02, .38, .56), (X1 - .492, y, .46), M['maple'], bevel=.008, grain=False); sphere('bdk', .013, (X1 - .515, y + .20, .50), M['brass'], seg=12)
for z in (1.34, 1.66): box('sh', (.24, 1.60, .025), (X1 - .13, 0, z), M['dark'], bevel=.006, grain=False); cyl('shr', .006, 1.58, (X1 - .25, 0, z + .05), M['brass'], seg=8, rot=(90, 0, 0))
cg = flat('goblet', (.80, .52, .20), .16, 1.0)
for z in (1.355, 1.675):
    for i in range(9): y = -.70 + i * .175; lathe('gb', [(0, 0), (.026, 0), (.026, .004), (.005, .012), (.005, .055), (.026, .075), (.031, .12), (.029, .12), (.024, .078), (0, .066)], (X1 - .12, y, z), cg if (i + (z > 1.5)) % 3 else M['copper'], seg=16)
for y in (-.62, .60): lathe('cl', [(.15, 0), (.15, .012), (.135, .02), (.13, .06), (.09, .115), (.02, .135), (.014, .15), (.022, .165), (0, .175)], (X1 - .27, y, .962), M['silver'] if 'silver' in M else flat('silver', (.78, .79, .80), .14, 1.0), seg=30)
model('tea_set_01', (X1 - .28, -.02, .962), -90, 1.0, budget=6000)
# bays with seats: north-east, south-east, south-west
for x, s in ((2.2, 1), (2.2, -1), (-2.2, -1)): settle(x - .66, s, 1, M); settle(x + .66, s, -1, M); table(x, s, M)
silver = flat('silver', (.78, .79, .80), .14, 1.0); china = flat('china', (.86, .84, .78), .2)
for x, s in ((2.2, 1), (2.2, -1), (-2.2, -1)):
    for q in (-1, 1):
        for e in (0,): px, py = x + q * .20, s * 1.93; lathe('pl', [(0, .003), (.055, .003), (.095, .014), (.097, .012), (.056, 0), (0, 0)], (px, py, .766), china, seg=26); [box('ct', (.010, .15, .002), (px, py, .768) if False else (px + q2 * .001, py + q2 * .118, .7675), silver, bevel=0, rot=(0, 0, 90), grain=False) for q2 in (-1, 1)]
# south middle: the ticket table, green baize top, the cancelling press at one end
box('tk', (1.24, .82, .04), (0, -1.98, .80), M['dark'], bevel=.012, grain=False); box('tkb', (1.12, .70, .006), (0, -1.98, .823), M['green'], bevel=.002, grain=False); [box('tkl', (.07, .07, .78), (q * .54, -1.98 + e * .33, .39), M['cherry'], bevel=.010, grain=False) for q in (-1, 1) for e in (-1, 1)]; box('tka', (1.10, .68, .09), (0, -1.98, .735), M['cherry'], bevel=.006)
for i in range(6): empty(f'ticket{i}', (-.40 + (i % 3) * .245 - .02, -1.80 - (i // 3) * .28, .828), (0, 0, 180))
px, py = .42, -1.98; box('prb', (.22, .30, .05), (px, py, .851), M['iron'], bevel=.010, grain=False); [cyl('prp', .014, .26, (px + q * .075, py - .08, .99), M['brass'], seg=14) for q in (-1, 1)]; box('prh', (.21, .12, .05), (px, py - .08, 1.12), M['iron'], bevel=.012, grain=False); cyl('prs', .018, .13, (px, py - .08, 1.05), M['brass'], seg=16); cyl('prt', .035, .018, (px, py - .08, .985), M['brass'], seg=22); empty('press', (px, py + .02, .878), (0, 0, 180))
o = join('presslever', [cyl('pl1', .010, .22, (0, .10, .02), M['iron'], 'move', 12, (90, 0, 0)), sphere('pl2', .024, (0, .22, .02), M['red'], 'move', 16)], 'move'); set_origin(o, (0, 0, 0)); o.location = (px, py - .06, 1.145)
# boards on the piers
def board(n, x, s, w, h, z): box('bo', (w + .07, .03, h + .07), (x, s * (WD - .015), z), M['dark'], bevel=.010, grain=False); box('bo2', (w + .03, .036, h + .03), (x, s * (WD - .018), z), M['brass'], bevel=.004, grain=False); empty(n, (x, s * (WD - .038), z), (0, 0, 0 if s > 0 else 180))
board('rules', 1.1, -1, .82, .92, 1.46); board('route', -1.1, -1, .82, .92, 1.46)
# north, east pier: the conductor's cabinet with its row of wheels
cx, cz = 1.1, 1.42; [box('cb', (.03, .22, .80), (cx + q * .40, WD - .11, cz), M['dark'], bevel=.006, grain=False) for q in (-1, 1)]; [box('cb', (.83, .22, .03), (cx, WD - .11, cz + q * .40), M['dark'], bevel=.006) for q in (-1, 1)]; box('cbb', (.78, .01, .78), (cx, WD - .006, cz), M['green'], bevel=0, grain=False); box('cbs', (.77, .19, .018), (cx, WD - .10, cz - .06), M['maple'], bevel=.004)
o = join('cabdoor', [box('cd', (.77, .03, .77), (0, 0, 0), M['cherry'], 'move', bevel=.008, grain=False), box('cdi', (.69, .012, .69), (0, -.018, 0), M['maple'], 'move', bevel=.006, grain=False)], 'move'); set_origin(o, (-.385, .015, 0)); o.location = (cx - .385, WD - .215, cz); o['open_rot'] = (0, 0, -105); o['ghost'] = 1; empty('lock', (cx, WD - .242, cz), (0, 0, 0)); empty('wallet', (cx, WD - .12, cz - .045), (0, 0, 0))
# north middle: sugar table with two little screens
box('sg', (.98, .92, .04), (0, 1.93, .78), M['dark'], bevel=.012, grain=False); box('sgb', (.90, .84, .006), (0, 1.93, .803), M['maple'], bevel=.002, grain=False); lathe('sgl', [(0, 0), (.24, 0), (.24, .025), (.08, .07), (.05, .16), (.05, .62), (.12, .74), (0, .74)], (0, 1.93, 0), M['brass'], seg=26); empty('sugar', (.02, 1.86, .807), (0, 0, 0)); empty('guide', (.38, 1.64, .806), (0, 0, 0))
# north-west: the stove corner, with the teapot
stove(-2.35, 2.02, M, -90); empty('stovetop', (-2.35, 2.02, .672)); box('hr', (1.0, .74, .012), (-2.35, 1.90, .006), M['black'], bevel=.004, grain=False); model('wicker_basket_01', (-2.98, 1.98, 0), 20, .9, budget=4000)
for i in range(7): a = r.uniform(-20, 20); lathe('lg', [(0, -.17), (.032, -.17), (.034, .17), (0, .17)], (-2.98 + r.uniform(-.09, .09), 1.98 + (i % 3 - 1) * .065, .13 + .055 * (i // 3)), M['plank'], seg=10, rot=(90, 0, 90 + a))
# west end: a great marquetry panel that is really a door
box('mpl', (.02, .01, .01), (X0 + .02, 0, 3.5), M['dark'], bevel=0) if False else None
P = [box('hd', (.05, 2 * DW + .06, DH + .02), (0, 0, 0), M['dark'], 'move', bevel=.008, grain=False), box('hdb', (.012, 2 * DW - .06, DH - .12), (.028, 0, 0), M['brass'], 'move', bevel=.003, grain=False)]; o = join('hiddendoor', P, 'move'); set_origin(o, (0, 0, 0)); o.location = (X0 - .03, 0, DH / 2 + .005); o['open_loc'] = (-.05, 1.28, 0); o['ghost'] = 1; empty('mural', (X0 + .006, 0, DH / 2 + .005), (0, 0, 90))
for s in (-1, 1): box('wp', (.02, .86, 1.60), (X0 + .008, s * 1.42, 1.12), M['maple'], bevel=.008, grain=False); box('wpi', (.014, .70, 1.44), (X0 + .020, s * 1.42, 1.12), M['cherry'], bevel=.006, grain=False)
sconceat = [(X0, 1.42), (X0, -1.42)]
for x, y in sconceat: lathe('sc', [(0, 0), (.06, 0), (.05, .015), (.018, .025), (0, .035)], (x + .028, y, 1.52), M['brass'], seg=20, rot=(0, 90, 0)); tube('sca', [(x + .04, y, 1.52), (x + .12, y, 1.47), (x + .14, y, 1.53)], .008, M['brass'], seg=2); lathe('scg', [(.014, 0), (.034, .02), (.042, .06), (.060, .10)], (x + .14, y, 1.53), M['glow'], seg=18, smooth=70); lamp('POINT', (x + .22, y, 1.66), (1, .74, .44), 7, .06)
# things on the racks
for i, (x, s) in enumerate(((2.6, 1), (.9, 1), (-1.0, 1), (2.4, -1), (.5, -1), (-2.3, -1))): model('vintage_suitcase', (x, s * (WD - .22), 2.03), 90 * s + r.uniform(-4, 4), .62 + .08 * (i % 3), budget=2200) if i % 2 == 0 else parcel((x, s * (WD - .22), 2.03), (.34, .26, .17), M, r.uniform(-6, 6))
for y in (-.55, .55): model('brass_vase_01', (X1 - .28, y * 1.42, .962), 0, .55, budget=1500) if False else None
empty('spawn', (1.75, 0, 0), (0, 0, 90))
# moonlight from the north, station lamps to the south
for x in WX: lamp('AREA', (x, WD + .42, 1.45), (.50, .64, 1), 26, .95, (90, 0, 0), .8); lamp('AREA', (x, -WD - .42, 1.45), (.62, .66, .9), 9, .95, (-90, 0, 0), .8)
lamp('AREA', (0, 0, 2.6), (1, .80, .58), 26, 5.6, (0, 0, 0), 2.2); lamp('POINT', (-3.85, 0, 1.7), (1, .7, .42), 4, .1); lamp('POINT', (0, 1.6, 1.75), (1, .76, .5), 5, .15); lamp('POINT', (0, -1.6, 1.9), (1, .76, .5), 6, .15)
finish_room(bpy.data.objects.remove(bpy.data.objects['nightview']) or 'train_dining', 2048, 224)
