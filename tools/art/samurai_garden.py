"""Samurai Castle, section 2: the garden high up under the keep, at dusk in blossom time, with a round gate."""
from samurai import *
from jungle import blocks; from mus import _finish
random.seed(92); reset(); X0, X1, W = -11.2, -4.2, W3; CX = (X0 + X1) / 2; M = mats(); wood, gold, black, cedar, plaster = M['wood'], M['gold'], M['black'], M['cedar'], M['plaster']; YS, YN = -6.4, 5.0
heavens(40, M)
# underfoot: a stone path through raked sand
slab(X0, X1, -1.02, YN, 0, M['stone'], name='path'); slab(X0, X1, YS, -1.02, .0, M['rake'], name='sand'); box('kb', (X1 - X0, .11, .07), (CX, -1.03, .020), M['wallstone'], bevel=.012)
# east: the outside of the hall
framed('x', X1, YS, YN, 3.05, M, -1, posts=(-5.9, -4.5, -3.0, -1.55, -DW - .055, DW + .055, 1.55, 3.0), rails=(.10, 1.02, 2.30), gaps=[(-DW, DW, DH)]); box('dl', (.10, 2 * DW + .22, .12), (X1 - .05, 0, DH + .06), wood, bevel=.008)
for y in (-3.75, -2.27): shoji('x', X1 - .021, y, 1.085, 1.05, 1.15, M, -1, cols=4, rows=5)
eave('x', X1, YS - .3, YN, 2.62, M, -1, out=1.0, rise=.62, back=.35); wall('x', X1 + .35, YS - .3, YN, 3.0, 4.6, plaster, face=-1); [box('up', (.06, .10, 1.6), (X1 + .32, y, 3.8), wood, bevel=.004) for y in (-5.8, -4.2, -2.6, -1.0, .6, 2.2)]; box('up', (.07, YN - YS + .3, .11), (X1 + .315, (YN + YS - .3) / 2, 3.72), wood, bevel=.004); eave('x', X1 + .35, YS - .3, YN, 4.35, M, -1, out=1.0, rise=.60, back=.30); ridge('x', X1 + .62, YS - .3, YN, 4.98, M)
# west: the keep, a storey at a time, and the round gate
roundwall(X0, 1, YS, YN, 3.4, plaster); hoop(X0 - .24, X0 + .060, MR - .004, MR + .115, black); hoop(X0 + .058, X0 + .072, MR + .030, MR + .085, gold); hoop(X0 - .70, X0 - .36, MR - .004, MR + .05, black); hoop(X0 - .37, X0 - .23, MR + .075, MR + .11, black, 'plug'); slab(X0 - .70, X0, -.68, .68, 0, M['stone'], name='slab3')
for i, (z, h) in enumerate(((0, .46), (.46, .42), (.88, .36))): blocks('ks', 'x', X0, YS, YN, z, h, .13 - .02 * i, M['wallstone'], 1, seed=21 + i, wmin=.5, wmax=1.0, bevel=.022, skip=[(-1.72, 1.72)])
for q in (-1, 1): box('gp', (.16, .17, 3.1), (X0 + .08, q * 1.60, 1.55), wood, bevel=.010); [stud('x', X0 + .16, q * 1.60, z, M, 1, .034) for z in (.4, 1.3, 2.2)]
box('gb', (.17, 3.55, .19), (X0 + .085, 0, 2.50), wood, bevel=.010); [stud('x', X0 + .17, y, 2.50, M, 1, .034) for y in (-1.2, -.6, 0, .6, 1.2)]
eave('x', X0, YS - .3, YN, 2.92, M, 1, out=1.05, rise=.78, back=.55)
def storey(x, y0, y1, z0, z1, wins):
    wall('x', x, y0, y1, z0, z1, plaster, face=1); n = round((y1 - y0) / 1.15)
    for i in range(n + 1): box('kp', (.07, .11, z1 - z0), (x + .035, y0 + .055 + (y1 - y0 - .11) * i / n, (z0 + z1) / 2), wood, bevel=.005)
    for z in (z0 + .42, z1 - .12): box('kr', (.075, y1 - y0, .12), (x + .0375, (y0 + y1) / 2, z), wood, bevel=.005)
    for y in wins: box('kw', (.012, .62, .74), (x + .012, y, (z0 + z1) / 2 + .10), M['shade'], bevel=0, grain=False); [box('kl', (.05, .040, .78), (x + .030, y + dy, (z0 + z1) / 2 + .10), black, bevel=.003, grain=False) for dy in (-.27, -.135, 0, .135, .27)]; [box('kf', (.06, .74, .05), (x + .035, y, (z0 + z1) / 2 + .10 + q * .40), black, bevel=.004, grain=False) for q in (-1, 1)]
storey(X0 - .55, YS - .3, YN, 3.6, 5.35, (-4.6, -2.3, 0, 2.3)); eave('x', X0 - .55, YS - .3, YN, 5.05, M, 1, out=1.0, rise=.78, back=.60)
storey(X0 - 1.15, -3.6, 3.6, 5.75, 7.3, (-1.72, 0, 1.72)); eave('x', X0 - 1.15, -4.3, 4.3, 7.0, M, 1, out=1.0, rise=.95, back=.9); ridge('x', X0 - 2.0, -4.3, 4.3, 8.0, M)
for q in (-1, 1): extrude('fish', [(q * a, b) for a, b in ((0, 0), (.22, .02), (.30, .22), (.22, .44), (.30, .74), (.12, .60), (.02, .72), (.06, .44), (-.04, .22))][::q], .07, (X0 - 2.0, q * 3.95, 8.26), gold, rot=(90, 0, 90), bevel=.014)
# the gate's two leaves, gold with a black rim, which part and slide into the wall
gx = X0 - .30; A = [(y, z) for y, z in arc(48)]; RR = MR + .045
for i, q in enumerate((-1, 1)):
    pts = [(y * RR / MR, max(.004, MZ + (z - MZ) * RR / MR)) for y, z in A if y * q > 1e-6]; pts = pts if q > 0 else pts[::-1]; top, low = pts[0], pts[-1]; O = [(q * .002, low[1])] + ([(q * .002, MZ + RR)] + pts if q > 0 else [(q * .002, MZ + RR)] + pts)
    O = O if q < 0 else O; I = [(p[0] * .905 + q * .055, max(.10, MZ + (p[1] - MZ) * .905)) for p in O[2:]]; IN = [(q * .058, .10), (q * .058, MZ + RR * .905)] + I
    s = 1 if q > 0 else -1; D = [extrude('lf', O[::-1] if s > 0 else O, .050, (gx, 0, 0), black, 'move', rot=(90, 0, 90), bevel=.004), extrude('lg', IN[::-1] if s > 0 else IN, .062, (gx, 0, 0), M['leaf'], 'move', rot=(90, 0, 90), bevel=0)]
    for a, b in ((.42, 60), (.42, -60)): pass
    H_ = [(q * .30 * math.sin(math.pi * k / 24), 1.04 + .30 * math.cos(math.pi * k / 24)) for k in range(25)]; H2 = [(q * .235 * math.sin(math.pi * k / 24), 1.04 + .235 * math.cos(math.pi * k / 24)) for k in range(24, -1, -1)]; HO = [(max(p[0], .001) if q > 0 else min(p[0], -.001), p[1]) for p in H_ + H2]; D.append(extrude('lh', HO[::-1] if s > 0 else HO, .080, (gx, 0, 0), M['red'], 'move', rot=(90, 0, 90), bevel=.003))
    D += [sphere('lk', .022, (gx + .034, q * .115, 1.04 + dz), gold, 'move', seg=10) for dz in (-.10, 0, .10)]
    o = join(f'moon{i}', D, 'move', (gx, q * .5, 0)); o['open_loc'] = (0, q * 1.26, 0)
# north: a little tea house, open at the front
TX0, TX1, TY, TB, TF = -10.35, -4.9, 2.62, 4.75, .34; slab(TX0, TX1, TY, TB, TF, cedar, name='tf'); tatami([(TX0 + .10 + 1.75 * k, TX0 + .10 + 1.75 * (k + 1), TB - .92 * (j + 1), TB - .92 * j) for k in range(3) for j in range(2)], M, TF)
box('ver', (TX1 - TX0 + .2, .62, .07), ((TX0 + TX1) / 2, TY - .20, TF - .036), M['floor'], bevel=.008); [box('vp', (.10, .10, TF - .07), (x, TY - .40, (TF - .07) / 2), wood, bevel=.006) for x in (TX0, TX0 + 1.8, TX1 - 1.8, TX1)]; wall('y', TY - .12, TX0, TX1, 0, TF - .07, M['boards'], face=-1); box('stp', (.95, .40, .18), (-9.0, TY - .72, .09), M['wallstone'], bevel=.035)
wall('y', TB, TX0, TX1, TF, 2.75, plaster, face=-1); [wall('x', x, TY, TB, TF, 2.75, plaster, face=f) for x, f in ((TX0, 1), (TX1, -1))]; slab(TX0 - .2, TX1 + .2, TY - .1, TB, 2.70, cedar, up=False)
for x in (TX0 + .06, TX0 + 1.80, TX1 - 1.80, TX1 - .06): box('hp', (.12, .12, 2.42), (x, TY, TF + 1.18), wood, bevel=.010)
box('hb', (TX1 - TX0 + .3, .13, .16), ((TX0 + TX1) / 2, TY, 2.44), wood, bevel=.010); [box('hbk', (TX1 - TX0, .05, .10), ((TX0 + TX1) / 2, TB - .025, z), wood, bevel=.005) for z in (TF + .05, 2.25)]
for i in range(4): shoji('y', TB - .03, TX0 + .16 + .66 + 1.30 * i + .05, TF + .10, 1.27, 1.78, M, -1, cols=4, rows=6, foot=.30)
eave('y', TY, TX0 - .45, TX1 + .45, 2.36, M, -1, out=1.05, rise=1.62, back=2.4)
box('ttb', (.92, .56, .05), (-7.6, 3.55, TF + .34), M['red'], bevel=.012, grain=False); [box('ttl', (.05, .46, .30), (-7.6 + q * .36, 3.55, TF + .18), M['red'], bevel=.008, grain=False) for q in (-1, 1)]; model('tea_set_01', (-7.6 - .153 * 1.35, 3.55 + .048 * 1.35, TF + .365), 0, 1.35, budget=4200, drop=('sugar',)); [lathe('zb', [(0, 0), (.24, 0), (.27, .035), (.24, .075), (0, .085)], (-7.6 + q * .86, 3.5, TF + .031), M[k], seg=28) for q, k in ((-1, 'navy'), (1, 'red'))]
chochin(-9.1, TY - .62, 2.58, M, .16, .40, 'rose', .24, 8); chochin(-5.6, TY - .62, 2.58, M, .16, .40, 'rose', .24, 8); andon(-5.4, 3.9, M, .72, .26, 9, TF)
# the sloping desk for the mats
desk('tatami', -7.25, 1.22, 1.62, 1.02, .82, 36, M, cedar)
# south: the carp basin, and a tray garden of raked sand
KX, KY = -5.98, -1.82; box('kbs', (2.02, 1.20, .16), (KX, KY, .08), M['wallstone'], bevel=.025); box('kbb', (1.84, 1.02, .56), (KX, KY, .42), M['wallstone'], bevel=.030); box('kbt', (2.06, 1.24, .12), (KX, KY, .72), M['stone'], bevel=.022); empty('koi', (KX, KY, .7808), (0, 0, 180))
SX, SY = -8.95, -1.86; table(SX - .82, SX + .82, SY - .76, SY + .76, .76, M, 'black'); [box('sf', (1.64 if a else .05, .05 if a else 1.42, .06), (SX + (0 if a else q * .795), SY + (q * .735 if a else 0), .785), cedar, bevel=.006) for a in (0, 1) for q in (-1, 1)]; empty('stones', (SX, SY, .7608), (0, 0, 180))
# the garden wall, bamboo, boulders on moss, stone lanterns
wall('y', YS, X0, X1, 0, 2.05, plaster, face=1); box('gwb', (X1 - X0, .05, .36), (CX, YS + .025, .18), M['wallstone'], bevel=.01); [box('gwp', (.10, .06, 1.75), (x, YS + .03, 1.18), wood, bevel=.005) for x in (-10.4, -8.8, -7.2, -5.6)]; box('gwr', (X1 - X0, .07, .10), (CX, YS + .035, 1.98), wood, bevel=.005); coping('y', YS, X0, X1, 2.06, M)
def isle(x, y, a, b, h=.12, rot=0): n = 40; o = lathe('mo', [(0, h), (.45, h * .92), (.80, h * .55), (.96, h * .16), (1, 0)][::-1], (0, 0, 0), M['moss'], seg=n, smooth=80); o.data.transform(Matrix.Translation((x, y, .001)) @ Euler((0, 0, rad(rot))).to_matrix().to_4x4() @ Matrix.Diagonal((a, b, 1, 1))); [uv.data.foreach_set('uv', [c * 1.0 for l in uv.data for c in l.uv]) for uv in o.data.uv_layers]
isle(-7.45, -4.15, 1.45, .95, .15, 8); isle(-10.05, -4.75, .95, 1.10, .13, 20); isle(-5.15, -4.85, .85, 1.05, .13, -14)
def rock(x, y, z, sx, sy, sz, seed): 
    r = random.Random(seed); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1, location=(0, 0, 0)); o = bpy.context.object; o.name = 'rk'; D = [(Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(), r.uniform(.62, .90)) for _ in range(12)]
    for v in o.data.vertices:
        p = v.co.normalized(); k = 1.0
        for d, c in D: t = p.dot(d); k = min(k, c / t) if t > 1e-3 else k
        v.co = p * k * (1 + .015 * math.sin(p.x * 23 + seed) * math.sin(p.y * 19) * math.sin(p.z * 21))
    o.data.transform(Matrix.Translation((x, y, z)) @ Euler((0, 0, r.uniform(0, 6))).to_matrix().to_4x4() @ Matrix.Diagonal((sx, sy, sz, 1))); _finish(o, M['rock'], 'static', 0, 'box', 38); return o
for a in ((-10.25, -4.85, .22, .46, .34, .78, 1), (-9.72, -4.45, .12, .30, .26, .36, 2), (-10.1, -5.45, .10, .34, .24, .30, 5), (-5.05, -5.1, .18, .40, .32, .56, 3), (-5.45, -4.5, .10, .26, .22, .28, 4), (-6.55, -4.35, .12, .28, .22, .30, 6), (-8.5, -3.85, .10, .24, .20, .24, 7)): rock(*a)
stonelamp(-10.2, -2.75, M, 1.0, 12, 0); stonelamp(-4.95, -3.55, M, .92, 10, 0)
B = []; rb = random.Random(6); BV = ([], []); BF = ([], [])
def pole(k, a, b, r0, r1, seg=8):
    v, f = BV[k], BF[k]; n = len(v); [v.append((p[0] + r * math.cos(2 * math.pi * i / seg), p[1] + r * math.sin(2 * math.pi * i / seg), p[2])) for p, r in ((a, r0), (b, r1)) for i in range(seg)]; f += [(n + i, n + (i + 1) % seg, n + seg + (i + 1) % seg, n + seg + i) for i in range(seg)]
for i in range(34):
    x = X0 + .2 + (X1 - X0 - .4) * (i + rb.uniform(-.3, .3)) / 33; y = YS + rb.uniform(.18, .52); h = rb.uniform(3.4, 5.2); lx = rb.uniform(-.25, .25); r = rb.uniform(.024, .038); at_ = lambda t: (x + lx * t, y, h * t); pole(0, at_(0), at_(1), r, r * .7)
    for k in range(1, int(h / .42)): t = k * .42 / h; q = r * (1.10 - .3 * t); pole(1, at_(t), at_(t + .014 / h), q, q)
    for _ in range(6): t = rb.uniform(.45, 1.0); B.append((x + lx * t + rb.uniform(-.2, .2), y + rb.uniform(-.1, .25), h * t - .1))
for k, m in enumerate((M['bamboo'], M['bamboo2'])): mesh('bb', BV[k], BF[k], m, smooth=60)
cards('bamboo', B, M, 5, (.50, .85), lambda p, r: 3)
# the cherry tree, leaning out over the path
sakura(-7.45, -4.15, M, [[(0, 0, 0), (.05, .06, .7), (-.12, .22, 1.35), (.02, .42, 2.0), (.20, .85, 2.7), (.42, 1.5, 3.2), (.55, 2.4, 3.45)], [(-.10, .22, 1.35), (-.62, .20, 1.95), (-1.25, .45, 2.55), (-1.85, 1.0, 3.0), (-2.3, 1.7, 3.2)], [(.02, .42, 2.0), (.75, .20, 2.45), (1.45, .35, 2.95), (2.1, .85, 3.25)], [(.20, .85, 2.7), (-.35, 1.35, 3.3), (-.9, 2.3, 3.6), (-1.2, 3.1, 3.65)], [(.02, .42, 2.0), (-.1, -.2, 2.7), (.2, -.9, 3.3), (.1, -1.4, 3.7)]], .19, 3, 820)
# a notice by the gate, and a stone for the guide
for q in (-1, 1): box('np', (.075, .075, 2.34), (X0 + .26, 2.10 + q * .53, 1.17), wood, bevel=.006)
box('nb', (.035, 1.02, 1.22), (X0 + .26, 2.10, 1.62), cedar, bevel=.005); [box('nr', (.42, 1.34, .035), (X0 + .26 + s_ * .17, 2.10, 2.40), M['tile'], bevel=.005, rot=(0, s_ * 24, 0), grain=False) for s_ in (-1, 1)]; empty('steps', (X0 + .2790, 2.10, 1.62), (0, 0, 90))
lathe('gs', [(0, 0), (.20, 0), (.20, .10), (.13, .15), (.115, .78), (.17, .86), (.17, .93), (0, .93)], (-9.25, 1.42, 0), M['stone'], seg=8, rot=(0, 0, 22.5), smooth=20); empty('guide', (-9.25, 1.42, .9305), (0, 0, 60)); empty('spawn', (-4.9, 0, 0))
# late sun over the wall, and the wide evening sky
s = lamp('SUN', (0, 0, 0), (1, .62, .36), 5.2, angle=2.5); s.location = Vector((-7.7, 0, 0)) + 20 * Vector((math.cos(rad(246)) * math.cos(rad(33)), math.sin(rad(246)) * math.cos(rad(33)), math.sin(rad(33)))); aim(s, (-7.7, 0, 0))
lamp('AREA', (-7.7, -1.2, 9.5), (.84, .74, 1.0), 820, 11); lamp('AREA', (-7.6, TB - .4, 1.6), (1, .80, .54), 22, 4.6, (-90, 0, 0), 1.6)
for y in (-1.8, 1.8): lamp('POINT', (X0 + .7, y, 2.55), (1, .68, .38), 9, .1)
finish_room('samurai_garden', 2048, 192)
