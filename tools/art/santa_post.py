"""Santa's Workshop, section 2: the post room, where every letter in the world ends up, with a great round-topped window on the village."""
from santa import *
random.seed(152); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.20; M = mats(); wood, pale, gold = M['wood'], M['pale'], M['gold']; PW, PH = DOOR + .055, DTOP + .045; BW, BH = .75, 2.30
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['roof'], up=False)
for x in (-5.45, -6.95, -8.45, -9.95): box('bm', (.15, 2 * W, .17), (x, 0, H - .085), wood, bevel=.014)
# south: the window, the village, and the desk for cutting snowflakes at
CX = -7.7; arched(CX, -W, 1.0, 1.22, 2.0, M, 1, H, X0, X1); heavens('post', 188, 353, -24, 46, px=3584, n=44, m=16); slab(CX - 1.7, CX + 1.7, -4.4, -W - .10, 1.1925, M['fluff']); [sphere('dr', .22, (CX + a, -W - .34, 1.155), M['fluff'], seg=16, scale=(1.4, .8, .5)) for a in (-.75, -.2, .62)]
empty('bigflake', (CX, -2.80, 2.01), (0, 0, 180)); empty('snips', (CX, -2.50, 1.05), (0, 0, 180)); t = .62; n_ = (math.cos(t), math.sin(t)); u_ = (-math.sin(t), math.cos(t)); P = lambda a, b: (-2.50 + u_[0] * a + n_[0] * b, 1.05 + u_[1] * a + n_[1] * b)      # a runs up the slope, b sticks out of it
pr = [(-2.88, 0), (P(-.53, -.045)[0] - .03, 0), (P(-.53, -.045)[0] - .03, P(-.53, -.045)[1] - .03), P(-.53, -.045), P(.53, -.045), (-2.88, P(.53, -.045)[1])]; extrude('dk', pr, 2.02, (CX, 0, 0), wood, rot=(90, 0, 90), bevel=.008, smooth=30)
for s in (-1, 1): a, b = P(-.55, -.02), P(.55, -.02); beam3('de', (CX + s * 1.03, *a), (CX + s * 1.03, *b), .065, .075, pale, up=(1, 0, 0), bevel=.010)
a = P(-.545, .000); box('dl', (2.14, .050, .11), (CX, *a), pale, bevel=.010, rot=(-math.degrees(t), 0, 0), grain=False); a = P(.545, -.02); box('dl', (2.14, .050, .075), (CX, *a), pale, bevel=.010, rot=(-math.degrees(t), 0, 0), grain=False); yf = P(-.53, -.045)[0] - .03
for i in range(3): x = CX + (i - 1) * .655; box('dr', (.60, .020, .165), (x, yf + .010, .46), pale, bevel=.008, grain=False); sphere('dh', .018, (x, yf + .032, .46), gold, seg=12); box('dr', (.60, .020, .24), (x, yf + .010, .235), pale, bevel=.008, grain=False); sphere('dh', .018, (x, yf + .032, .235), gold, seg=12)
box('dp', (2.05, .030, .085), (CX, yf + .008, .0425), wood, bevel=.006, grain=False)
# north: the wall of pigeonholes, the letters board and the jobs
papered('y', W, X0, X1, H, M, -1, bare=((-11.2, -9.775),), paper='paper2'); PX0, PX1 = -11.10, -9.80; pigeonholes(PX0, PX1, W, .96, 2.46, 7, 9, M, d=.27, seed=6, mark=((3, 4), (1, 3), (5, 5), (2, 6), (5, 2)))
box('pc', (PX1 - PX0 + .05, .40, .86), ((PX0 + PX1) / 2, W - .20, .43), wood, bevel=.008); box('pc', (PX1 - PX0 + .12, .46, .045), ((PX0 + PX1) / 2, W - .23, .8825), pale, bevel=.010)
for i in range(2): x = PX0 + (PX1 - PX0) * (i + .5) / 2; box('pd', (.58, .020, .66), (x, W - .41, .47), pale, bevel=.008, grain=False); box('pe', (.44, .018, .50), (x, W - .422, .47), wood, bevel=.010, grain=False); sphere('ph', .017, (x + (.24 if i == 0 else -.24), W - .436, .50), gold, seg=12)
board('y', W, -7.85, 1.55, 2.80, 1.26, M, -1); empty('letters', (-7.85, W - .0625, 1.55)); empty('steps', (-5.35, W - .030, 1.58)); garland([(-9.25, W - .09, 2.46), (-7.85, W - .09, 2.46), (-6.45, W - .09, 2.46)], M, .078, sag=.11, seed=18, step=.060)
# brass tubes that whisk the letters about
for z, y0, x1 in ((2.82, .11, -4.85), (2.68, .11, -5.95)): tube('pt', [(-10.10 + (2.82 - z) * 2.5, W - y0, 2.50), (-10.10 + (2.82 - z) * 2.5, W - y0, z - .16), (-9.96 + (2.82 - z) * 2.5, W - y0, z), (x1 - .16, W - y0, z), (x1, W - y0, z + .14), (x1, W - y0, H)], .034, gold, seg=4); [lathe('pu', [(.034, -.012), (.042, -.012), (.042, .012), (.034, .012)], (x, W - y0, z), wood, seg=16, rot=(0, 90, 0)) for x in np.arange(-9.3, x1 - .3, .9)]
# west: the door that the great calendar hangs in front of, the loose number, and a pillar box
papered('x', X0, -W, W, H, M, 1, gaps=((-BW, BW, BH),), paper='paper2')
for s in (-1, 1): box('ja', (.045, .11, BH + .02), (X0 + .0225, s * (BW + .055), (BH + .02) / 2), wood, bevel=.008)
box('ja', (.055, 2 * BW + .30, .13), (X0 + .0275, 0, BH + .065), wood, bevel=.010); cyl('ro', .050, 1.94, (X0 + .175, 0, 2.66), pale, seg=24, rot=(90, 0, 0)); [(sphere('rk', .062, (X0 + .175, s * 1.00, 2.66), gold, seg=18), box('rb', (.175, .05, .05), (X0 + .0875, s * .955, 2.66), M['iron'], bevel=.006, grain=False), box('rp', (.012, .09, .20), (X0 + .006, s * .955, 2.66), M['iron'], bevel=.003, grain=False)) for s in (-1, 1)]; empty('advent', (X0 + .235, 0, 2.66), (0, 0, 90))
board('x', X0, -1.56, 1.50, .88, 1.04, M, 1); empty('daycard', (X0 + .0625, -1.56, 1.50), (0, 0, 90)); pillarbox(-10.82, -2.66, 135, M); empty('guide', (-10.82, -2.66, 1.424), (0, 0, 138)); framed_print('x', X0, 1.72, 1.86, 2, M, 1)
# the way on
wall('y', BW, X0 - .70, X0 + .002, 0, BH, M['barn'], face=-1); wall('y', -BW, X0 - .70, X0 + .002, 0, BH, M['barn'], face=1); slab(X0 - .70, X0 + .03, -BW, BW, 0, M['floor']); slab(X0 - .70, X0 + .002, -BW, BW, BH, M['roof'], up=False)
# east: the doll's house from behind, the long list, and somebody asleep on the sacks
papered('x', X1, -W, W, H, M, -1, gaps=((-PW, PW, PH),), paper='paper2')
for s in (-1, 1): box('ja', (.045, .11, PH + .02), (X1 - .0225, s * (PW + .055), (PH + .02) / 2), wood, bevel=.008)
box('ja', (.055, 2 * PW + .30, .13), (X1 - .0275, 0, PH + .065), wood, bevel=.010)
LY = 1.86; plane('li', .62, 2.26, (X1 - .034, LY, 1.69), M['list'], rot=(0, 0, -90), uv=(0, .135, 1, 1)); box('lb', (.006, .62, 2.26), (X1 - .030, LY, 1.69), M['cream'], bevel=0, grain=False); [(cyl('lr', .024, .74, (X1 - .034, LY, z), wood, seg=16, rot=(90, 0, 0)), [sphere('lk', .032, (X1 - .034, LY + s * .38, z), gold, seg=14) for s in (-1, 1)]) for z in (2.83, .55)]
plane('lc', .60, .50, (X1 - .30, LY, .0115), M['list'], rot=(-90, 0, -96), uv=(0, 0, 1, .20)); cyl('lo', .045, .62, (X1 - .58, LY + .02, .047), M['cream'], seg=20, rot=(90, 0, 6))
mailsack(-4.66, -2.62, M, .74, .30, 3, 12); mailsack(-5.34, -2.68, M, .60, .25, 5, 9); mailsack(-4.62, -1.72, M, .52, .24, 7, 8); k = mailsack(-5.06, -2.20, M, .62, .27, 9, lie=True)
elf(-4.98, -2.24, .385, -62, M, lean=30, coat='red', legs=('green', 'white'), nod=(10, -26), mug=False, s=.98, name='postelf')
for i, (x, y, r) in enumerate(((-5.62, -2.10, 20), (-5.52, -1.78, -40), (-5.86, -2.46, 70), (-5.00, -1.42, 10))): box('fl', (.15, .10, .004), (x, y, .0032 + .0045 * (i % 2)), M[('white', 'cloth', 'ice', 'muzzle')[i]], bevel=0, rot=(0, 0, r), grain=False)
# a round plaited rug, a stack of parcels to go, and lights
for i, c in enumerate(('red', 'cream', 'green', 'cream', 'red', 'gold', 'green', 'cream', 'red', 'cream', 'green', 'deep')): r0 = .085 * i; lathe('rr', [(r0 + .0005, 0), (r0 + .012, .011), (r0 + .043, .0145), (r0 + .073, .011), (r0 + .0845, 0)] if i else [(.0845, 0), (.073, .011), (.043, .0145), (0, .0145)][::-1][::1], (-7.5, -.02, .0005), M['wool_' + c] if 'wool_' + c in M else flat('sanwool' + c, {'red': (.40, .035, .035), 'cream': (.80, .70, .52), 'green': (.055, .20, .10), 'gold': (.66, .40, .12), 'deep': (.20, .020, .025)}[c], .98), seg=48, smooth=60)
for x, y, z, w, d, h, r, k, rb in ((-4.62, 2.66, 0, .58, .46, .36, 0, 3, 'red'), (-4.64, 2.67, .3605, .40, .36, .28, 9, 1, 'green'), (-4.60, 2.64, .641, .26, .24, .18, -12, 0, 'gold')): present(x, y, z, w, d, h, r, k, M, rb)
fairy([(X0 + .05, W - .05, H - .20), (-9.95, W - .05, H - .20), (-8.45, W - .05, H - .20), (-6.95, W - .05, H - .20), (-5.45, W - .05, H - .20), (X1 - .05, W - .05, H - .20)], M, seed=3, sag=.11); fairy([(X1 - .05, W - .1, H - .20), (X1 - .05, 1.0, H - .20), (X1 - .05, -1.0, H - .20), (X1 - .05, -W + .1, H - .20)], M, seed=4)
lantern(-6.2, 0, H, M, .48, 54); lantern(-9.2, 0, H, M, .48, 54)
lamp('AREA', (CX, 1.75, H - .25), (1, .84, .62), 32, .7, (-30, 0, 0), .5); lamp('AREA', (CX, -1.5, H - .25), (1, .84, .62), 30, .7, (34, 0, 0), .5); lamp('AREA', (CX, -W - .5, 2.1), (.45, .60, 1), 18, 1.8, (78, 0, 180), 1.5); lamp('POINT', (-4.9, -1.5, 2.1), (1, .80, .52), 12, .15); lamp('POINT', (-10.3, -1.4, 2.2), (1, .80, .52), 13, .15); lamp('POINT', (-10.3, 1.7, 2.2), (1, .80, .52), 13, .15); lamp('AREA', (X0 - .35, 0, BH - .05), (1, .80, .55), 7, .4, (0, 0, 0), 1.0)
finish_room('santa_post', 2048, 192)
