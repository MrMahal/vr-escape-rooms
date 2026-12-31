"""Giant's Kitchen, section 3: the windowsill, and the window box outside."""
from giant import *
random.seed(85); reset(); X0, X1, W = -18.8, -11.9, W3; CX = (X0 + X1) / 2; M = mats(); H = 7.8; FY = -8.6
slab(X0, X1, FY, W, 0, M['sill']); cyl('edge', .30, X1 - X0, (CX, FY, -.30), M['sill'], seg=26, rot=(0, 90, 0)); wall('y', FY - .02, X0, X1, -2.4, -.30, M['plaster'], face=-1)
tiled(X0, X1, M, H); box('shf', (X1 - X0, 1.30, .16), (CX, W - .66, H + .06), M['pine'], bevel=.03); lounge(-140, 20); lid()
for x in (-17.6, -13.0): extrude('brk', [(0, 0), (-1.0, 0), (-.72, -.14), (-.22, -.42), (-.12, -.95), (0, -1.0)], .16, (x, W - .012, H - .022), M['pine'], rot=(90, 0, 90), bevel=.01)
# south: a stack of colouring pencils
cols = [('red', (.50, .040, .050)), ('blu', (.045, .14, .42)), ('grn', (.06, .30, .13)), ('yel', (.80, .50, .055)), ('pur', (.24, .07, .32)), ('orn', (.72, .22, .035)), ('pnk', (.80, .30, .40))]; r = .142; hexa = [(r * math.cos(rad(60 * k + 30)), r * math.sin(rad(60 * k + 30))) for k in range(6)]; PM = {k: flat('gikpen' + k, c, .30) for k, c in cols}
def pencil(x0, x1, y, z, c, flip=1):
    """A six-sided pencil lying along x, sharpened at one end."""
    L = x1 - x0; o = extrude('pen', hexa, L - .62, ((x0 + x1) / 2 - .31 * flip, y, z), PM[c], rot=(90, 0, 90), bevel=.004); e = x1 if flip > 0 else x0
    lathe('pcw', [(r * .90, 0), (.046, .44), (0, .44)], (e - .625 * flip, y, z), M['pine'], seg=24, rot=(0, 90 * flip, 0)); lathe('pct', [(.047, 0), (.008, .14), (0, .145)], (e - .186 * flip, y, z), PM[c], seg=18, rot=(0, 90 * flip, 0))
dy = 2 * r * math.cos(rad(30))
for i, (a, b, c, fl) in enumerate(((-18.66, -12.15, 'red', 1), (-18.60, -12.25, 'blu', -1), (-18.66, -12.10, 'grn', 1), (-18.50, -12.30, 'yel', -1))): pencil(a, b, -W - .16 - .012 * (i % 2), r + i * (dy + .003), c, fl)
for i, (a, b, c, fl) in enumerate(((-18.64, -12.2, 'pur', -1), (-18.62, -12.2, 'orn', 1), (-18.66, -12.2, 'pnk', -1))): pencil(a, b, -W - .16 - dy - .02, r + i * (dy + .003), c, fl)
for x in (-18.05, -12.85): box('band', (.12, .012, 4 * dy + .06), (x, -W - .030, 2 * dy + .02), M['green'], bevel=.003, grain=False)
# east: the back of the bread bin, with the crusts round the way through
bw, bh, bx = 2.965, 4.9, X1 - .02; extrude('bin', [(-bw, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (bw, 0), (bw, bh - .7)] + [(bw - .7 + .7 * math.cos(a), bh - .7 + .7 * math.sin(a)) for a in [math.pi / 2 * k / 10 for k in range(1, 11)]] + [(-bw + .7 - .7 * math.sin(a), bh - .7 + .7 * math.cos(a)) for a in [math.pi / 2 * k / 10 for k in range(0, 10)]] + [(-bw, bh - .7)], .20, (bx + .10, 0, 0), M['cream'], rot=(90, 0, 90), bevel=.03)
R = slice_of_toast(DW + .22, DH + .26); extrude('cru', [(-DW - .20, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (DW + .20, 0)] + R[2:], .13, (bx - .060, 0, 0), M['crust'], rot=(90, 0, 90), bevel=.02); run('x', bx - .03, -bw + .06, bw - .06, 4.05, .07, .022, M['red'], -1, .006); run('x', bx - .03, -bw + .06, bw - .06, .13, .07, .022, M['red'], -1, .006, [(-DW - .34, DW + .34)])
wall('x', X1 + .16, FY + 2.0, W, 0, H, M['dark'], [(-bw + .1, bw - .1, 0, bh - .8)], face=-1)
# west: the window wall and its two sashes; the lower one slides up behind the upper
OY, OZ, MID = 2.62, 6.3, 3.20; wall('x', X0, FY - 4.6, W, 0, H, M['plaster'], [(-OY, OY, 0, OZ)], face=1); T = .16
for y in (-OY - .11, OY + .11): box('arc', (.10, .34, OZ + .34), (X0 + .05, y, (OZ + .34) / 2), M['white'], bevel=.02, grain=False)
box('arc', (.10, 2 * OY - .13, .34), (X0 + .05, 0, OZ + .17), M['white'], bevel=.02, grain=False)
for y in (-1, 1): wall('y', y * OY, X0 - .62, X0, 0, OZ, M['white'], face=-y)
slab(X0 - .62, X0, -OY, OY, OZ, M['white'], up=False); slab(X0 - .62, X0, -OY, OY, 0, M['sill'])
def sash(x, z0, z1, kind, nm, low):
    """One half of the window: a frame, two bars and three panes."""
    w = OY - .03; h = z1 - z0; k = kind; P = [box('sf', (.12, .16, h), (x, q * (w - .08), z0 + h / 2), M['white'], k, bevel=.012, grain=False) for q in (-1, 1)] + [box('sf', (.12, 2 * w - .33, .16 if t else (.22 if low else .16)), (x, 0, z1 - .08 if t else z0 + (.11 if low else .08)), M['white'], k, bevel=.012, grain=False) for t in (0, 1)]
    b = z0 + (.22 if low else .16); P += [box('sb', (.07, .07, z1 - .16 - b), (x, q * .84, (z1 - .16 + b) / 2), M['white'], k, bevel=.01, grain=False) for q in (-1, 1)]
    g = plane('pane', 2 * w - .32, z1 - .16 - b, (x, 0, (z1 - .16 + b) / 2), flat('gikglass', (.8, .9, .9), .02), k, rot=(0, 0, 90)); P.append(g); return join(nm, P, k, (x, 0, z0)) if nm else P
sash(X0 - .42, MID - .16, OZ - .01, 'static', None, 0); o = sash(X0 - .26, .012, MID, 'move', 'gate3', 1); o['open_loc'] = (0, 0, OZ - MID - .30)
# a curtain tied back at the far side
cloth('x', (X0 + .22, -6.45, H - .2), 6.4, H - .5, M['red'], 1, folds=17, amp=.11); fw = wall('x', X0 + .03, -26, -8.4, -12, 24, flat('gikfarwall', (.62, .54, .42), 1), face=1, kind='dyn', name='farwall'); cyl('rail', .07, 12.4, (X0 + .22, -3.8, H - .16), M['brass'], seg=18, rot=(90, 0, 0)); sphere('rk', .16, (X0 + .22, 2.40, H - .16), M['brass'], seg=20)
# outside: a window box you can walk out on, daisies as tall as trees, and the garden
BX0, BY = X0 - 4.0, 2.05; slab(BX0, X0 - .62, -BY, BY, -.10, M['soil']); box('plk', (3.42, 2.10, .10), (X0 - .62 - 1.71, 0, -.05), M['pine'], bevel=.012)
for q in (-1, 1): box('bxs', (3.60, .16, 1.0), (X0 - .62 - 1.80, q * (BY + .08), .20), M['terra'], bevel=.03, grain=False); box('bxr', (3.68, .26, .16), (X0 - .62 - 1.84, q * (BY + .09), .74), M['terra'], bevel=.04, grain=False)
box('bxe', (.16, 2 * BY + .32, 1.0), (BX0 - .08, 0, .20), M['terra'], bevel=.03, grain=False); box('bxr', (.26, 2 * BY + .44, .16), (BX0 - .09, 0, .741), M['terra'], bevel=.04, grain=False)
def daisy(x, y, h, s, tilt, face, mats, seed=0):
    """A daisy with a bent stalk, its face turned to `face` degrees."""
    rr = random.Random(seed); a = rad(face); top = (x + math.cos(a) * h * .10, y + math.sin(a) * h * .10, h); tube('stk', [(x, y, -.12), (x + math.cos(a) * h * .01, y + math.sin(a) * h * .01, h * .45), (x + math.cos(a) * h * .05, y + math.sin(a) * h * .05, h * .82), top], .035 * s + .012, M['leaf'], 8); P = []
    n = 15; v = []; f = []
    for ring_, (L, z) in enumerate(((1.0, .02), (.86, .055))):
        for k in range(n):
            t = 2 * math.pi * (k + .5 * ring_) / n; w = .155 * L; b = len(v); c, d = math.cos(t), math.sin(t)
            for u, ww, zz in ((.20, .35, 0), (.50, .85, .05), (.82, 1.0, .035), (1.0, .45, -.03)): v += [(c * u * L * s - d * w * ww * s, d * u * L * s + c * w * ww * s, (z + zz) * s), (c * u * L * s + d * w * ww * s, d * u * L * s - c * w * ww * s, (z + zz) * s)]
            f += [(b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2, b + 2 * j) for j in range(3)]
    v2 = v + [(p[0], p[1], p[2] - .012) for p in v]; f2 = f + [tuple(i + len(v) for i in q[::-1]) for q in f]; o = mesh('ptl', v2, f2, mats[0], smooth=60); o.location = top; o.rotation_euler = (0, rad(tilt), a)
    e = sphere('eye', .25 * s, top, mats[1], seg=22, scale=(1, 1, .45)); e.rotation_euler = (0, rad(tilt), a)
    for k in range(3): t = a + rr.uniform(1.4, 4.9); L = rr.uniform(.45, .80) * s + .2; w = .13 * s + .05; p0 = Vector((x, y, h * (.10 + .17 * k))); d = Vector((math.cos(t), math.sin(t), .75)); e_ = Vector((-math.sin(t), math.cos(t), 0)); Q = []; [Q.extend([tuple(p0 + d * L * u - Vector((0, 0, L * u * u * .7)) + e_ * w * ww), tuple(p0 + d * L * u - Vector((0, 0, L * u * u * .7)) - e_ * w * ww)]) for u, ww in ((0, .15), (.3, .8), (.65, 1), (1, .08))]; n_ = len(Q); mesh('lf', Q + [(a_, b_, c_ - .010) for a_, b_, c_ in Q], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(3)] + [(n_ + 2 * j, n_ + 2 * j + 2, n_ + 2 * j + 3, n_ + 2 * j + 1) for j in range(3)], M['leaf2'], smooth=60)
wh, ye, pk = (M['white'], M['yellow']), M['yellow'], (M['pink'], M['yellow'])
for i, (x, y, h, s, t, fc, m) in enumerate(((-19.9, 1.72, 2.3, .62, 58, -62, wh), (-20.7, 1.62, 3.1, .74, 52, -40, pk), (-21.6, 1.74, 2.2, .56, 60, -50, wh), (-22.4, 1.60, 3.4, .70, 48, -30, wh), (-22.5, .95, 1.7, .46, 60, -14, pk), (-19.8, -1.74, 2.6, .66, 56, 66, pk), (-20.6, -1.60, 1.9, .54, 62, 48, wh), (-21.4, -1.72, 3.2, .76, 50, 44, wh), (-22.3, -1.62, 2.4, .60, 56, 34, pk), (-22.5, -.90, 1.5, .44, 62, 16, wh))): daisy(x, y, h, s, t, fc, m, i)
for i in range(40): x, q = random.uniform(-22.5, -19.7), random.choice((-1, 1)); y = q * random.uniform(1.22, 1.9); sphere('peb', random.uniform(.03, .08), (x, y, -.09), M['soil'] if i % 3 else M['card'], seg=8, scale=(1, 1.2, .7))
gd = dome('garden', (X0, 0, 1.6), 26, 90.6, 269.4, -62, 88, picture('gikgarden', f'{G}/gik_garden.jpg', 1), n=56, m=22, shift=1.0)
bm_ = picture('gikbrick', f'{ASSETS}/tex/brick_wall_04_diff.jpg', .9); bm_['tile'] = 16; ow = wall('x', X0 - .625, -20, 20, -10, 20, bm_, [(-OY, OY, 0, OZ)], face=-1, kind='dyn', name='outer')
hw_ = wall('x', X0 + .03, -8.4, W + 14, H + .001, 24, flat('gikfarwall', (.62, .54, .42), 1), face=1, kind='dyn', name='highwall')
for o in (ow, fw, hw_):
    o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = False
# north: honeycomb in its wooden frame, and a rack for the sweets
HX = -13.75; hw, hh = 2.30, 2.06; hz = 1.52
for q in (-1, 1): box('hf', (.13, .16, hh), (HX + q * (hw / 2 - .065), W - .17, hz), M['pine'], bevel=.014); box('hf', (hw + (.34 if q > 0 else .05), .16, .13), (HX, W - .169, hz + q * (hh / 2 - .065)), M['pine'], bevel=.014)
box('hb', (hw - .2, .03, hh - .2), (HX, W - .14, hz), flat('gikwax', (.52, .27, .055), .5), bevel=0, grain=False); box('hs', (hw - .1, .36, .50), (HX, W - .20, .25), M['cork'], bevel=.03, grain=False); empty('honey', (HX, W - .1565, hz))
SX = -16.95; box('rk', (3.10, .86, .10), (SX, W - .60, .71), M['pine'], bevel=.02)
for q in (-1, 1): box('rl', (.20, .74, .66), (SX + q * 1.30, W - .60, .33), M['pine'], bevel=.02)
box('rkb', (3.10, .06, .46), (SX, W - .20, .98), M['pine'], bevel=.014); empty('sweets', (SX, W - .60, .7605)); empty('sweetsign', (SX, W - .02, 2.36))
# south: a big round cake tin for a table
KX = -15.35; box('kt', (3.05, 1.30, .74), (KX, -W + .78, .37), M['pink'], bevel=.10, grain=False); box('ktl', (3.12, 1.37, .16), (KX, -W + .78, .70), M['cream'], bevel=.05, grain=False); empty('cake', (KX, -W + .78, .7805), (0, 0, 180))
for x in (KX - 1.1, KX, KX + 1.1): sphere('kd', .16, (x, -W + 1.43, .32), M['cream'], seg=20, scale=(1, .06, 1))
# cakes beyond, and a pot plant
model('strawberry_chocolate_cake_2k', (-14.3, -6.0, .006), 20, 14, budget=7000); model('carrot_cake_2k', (-17.1, -5.6, 0), 0, 10, budget=5000)
pegcard(-18.05, -2.10, 62, M); GX, GY = -12.72, -2.28; lathe('ck', [(0, 0), (.27, 0), (.29, .03), (.33, .86), (.31, .90), (0, .90)], (GX, GY, 0), M['cork'], seg=40); empty('guide', (GX, GY, .901), (0, 0, 240)); empty('spawn', (-12.6, 0, 0)); empty('perch', (X0 - 2.0, -.95, .0), (0, 0, 70))
lamp('AREA', (X0 - .9, 0, 3.6), (1, .97, .90), 330, 4.6, (0, -90, 0), 5.4); lamp('AREA', (CX, -7.6, 5.4), (1, .93, .80), 330, 6.4, (62, 0, 0), 3.0); lamp('AREA', (X0 - 2.9, 0, 9.0), (1, .97, .88), 250, 4, (0, 0, 0)); lamp('AREA', (CX, -.4, 7.4), (1, .90, .72), 90, 3, (0, 0, 0))
finish_room('giant_sill', 2048, 224)
