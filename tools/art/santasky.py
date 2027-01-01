"""The snowy village below Santa's workshop on Christmas Eve, from north round by the west to east. Makes gen/santa_sky.jpg.

    python santasky.py [pixels per degree] [samples]
Angles go anticlockwise from +x (east), so 180 is due west. The moon itself is put in by the game, at about 175 degrees and 10 up."""
import westsky as W_
from westsky import *
A0, A1, E0, E1 = W_.A0, W_.A1, W_.E0, W_.E1; W, H, PPD, SPP = W_.W, W_.H, W_.PPD, W_.SPP; MOON = (175.4, 10.6)
LOW = -15.0


def haze(nt, b, col=(.105, .185, .400), dist=1500, amt=.9):
    """The further away, the more night air in front of it."""
    L = nt.links; lp = nt.nodes.new('ShaderNodeLightPath'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'DIVIDE'; mu.inputs[1].default_value = -dist; L.new(lp.outputs['Ray Length'], mu.inputs[0]); ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; L.new(mu.outputs[0], ex.inputs[0]); iv = nt.nodes.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L.new(ex.outputs[0], iv.inputs[1]); cm = nt.nodes.new('ShaderNodeMath'); cm.operation = 'MULTIPLY'; L.new(iv.outputs[0], cm.inputs[0]); L.new(lp.outputs['Is Camera Ray'], cm.inputs[1]); c2 = nt.nodes.new('ShaderNodeMath'); c2.operation = 'MULTIPLY'; c2.inputs[1].default_value = amt; L.new(cm.outputs[0], c2.inputs[0])
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = 1; mx = nt.nodes.new('ShaderNodeMixShader'); L.new(c2.outputs[0], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])


def mat(name, build):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .9; build(nt, b); haze(nt, b, dist=5200 if name == 'crag' else 1500); return m


def plain(c, glow=0):
    def f(nt, b):
        b.inputs['Base Color'].default_value = (*c, 1)
        if glow: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = glow
    return f


def snow(nt, b):
    L = nt.links; g = nt.nodes.new('ShaderNodeNewGeometry'); hs = None
    for k, (sc, d) in enumerate(((.35, .22), (2.6, .035), (.06, .9))):
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc; n.inputs['Detail'].default_value = 6; L.new(g.outputs['Position'], n.inputs['Vector']); m = nt.nodes.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; m.inputs[1].default_value = d; L.new(n.outputs[0], m.inputs[0])
        if hs: a = nt.nodes.new('ShaderNodeMath'); a.operation = 'ADD'; L.new(hs.outputs[0], a.inputs[0]); L.new(m.outputs[0], a.inputs[1]); hs = a
        else: hs = m
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = 1.0; L.new(hs.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); b.inputs['Base Color'].default_value = (.86, .90, .97, 1); b.inputs['Roughness'].default_value = .62


def crag(nt, b):
    """Snow on everything flat enough to hold it, and dark rock where it's steep."""
    L = nt.links; g = nt.nodes.new('ShaderNodeNewGeometry'); n = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], n.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .018; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .65; L.new(g.outputs['Position'], nz.inputs['Vector']); a = nt.nodes.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .42; L.new(nz.outputs[0], a.inputs[0]); L.new(n.outputs[2], a.inputs[2]); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .74; r.color_ramp.elements[0].color = (.055, .065, .09, 1); r.color_ramp.elements[1].position = .86; r.color_ramp.elements[1].color = (.84, .89, .97, 1); L.new(a.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])


class Heap:
    """Lots of little faces, kept together by what they're made of."""
    def __init__(s): s.v, s.f = {}, {}
    def put(s, k, V, F): v, f = s.v.setdefault(k, []), s.f.setdefault(k, []); n = len(v); v += V; f += [tuple(i + n for i in q) for q in F]
    def box(s, k, M, x0, x1, y0, y1, z0, z1): s.put(k, [M(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)])
    def quad(s, k, *P): s.put(k, list(P), [(0, 1, 2, 3)])
    def done(s, mats): [add('h_' + k, s.v[k], s.f[k], mats[k], False) for k in s.v]


def house(Q, x, y, z, rot, w, d, h, wall, R, lamps):
    """A half-timbered house with a deep snowy roof, lit windows and a chimney."""
    c, s = math.cos(rot), math.sin(rot); M = lambda p, q, r: (x + p * c - q * s, y + p * s + q * c, z + r); rise = w * R.uniform(.52, .72); o = .42; t = .42
    Q.put(wall, [M(p, q, r) for q in (-d / 2, d / 2) for p, r in ((-w / 2, -2), (w / 2, -2), (w / 2, h), (0, h + rise), (-w / 2, h))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (5, 0, 4, 9)])
    for q in (-1, 1):
        e = o * rise / (w / 2); P = [(q * (w / 2 + o), h - e), (0, h + rise), (0, h + rise + t), (q * (w / 2 + o), h - e + t * .8)]; Q.put('snow', [M(p, yy, r) for yy in (-d / 2 - o, d / 2 + o) for p, r in P], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    for q in (-1, 1):       # beams and windows on the two gables, then on the long sides
        Y = q * d / 2; B = lambda a, b, r0, r1: Q.box('wood', M, a, b, *sorted((Y, Y + q * .07)), r0, r1); [B(p - .09, p + .09, -1, h + (rise * (1 - abs(p) / (w / 2)) if abs(p) < w / 2 - .1 else 0)) for p in (-w / 2 + .09, -w / 6, w / 6, w / 2 - .09)]; B(-w / 2, w / 2, h - .1, h + .1); B(-w / 2, w / 2, h * .46, h * .46 + .15)
        for p, r in ((-w / 3, h * .68), (0, h * .68), (w / 3, h * .68), (0, h + rise * .36), (w / 3, h * .20), (-w / 3, h * .20)):
            if R.random() < .84: k = .30 if r < h else .26; Q.quad('glow' if R.random() < .86 else 'dark', *[M(p + a * k, Y + q * .05, r + b * .42) for a, b in (((-1, -1), (1, -1), (1, 1), (-1, 1))[::1 if q < 0 else -1])]); Q.box('wood', M, p - .025, p + .025, *sorted((Y, Y + q * .075)), r - .42, r + .42); Q.box('wood', M, p - k, p + k, *sorted((Y, Y + q * .075)), r - .025, r + .025); Q.box('snow', M, p - k - .1, p + k + .1, *sorted((Y, Y + q * .17)), r - .50, r - .42)
        X = q * w / 2; n = max(2, int(d / 1.9))
        for i in range(n + 1): yy = -d / 2 + d * i / n; Q.box('wood', M, *sorted((X, X + q * .06)), yy - .08, yy + .08, -1, h)
        for i in range(n):
            yy = -d / 2 + d * (i + .5) / n; r = h * .60
            if R.random() < .8: Q.quad('glow' if R.random() < .84 else 'dark', *[M(X + q * .04, yy + a * .34, r + b * .46) for a, b in (((-1, -1), (1, -1), (1, 1), (-1, 1))[::q])]); Q.box('wood', M, *sorted((X, X + q * .07)), yy - .025, yy + .025, r - .46, r + .46)
    Q.box('brick', M, w * .16, w * .16 + .62, d * .18, d * .18 + .62, h, h + rise + .95); Q.box('snow', M, w * .16 - .08, w * .16 + .70, d * .18 - .08, d * .18 + .70, h + rise + .95, h + rise + 1.16)
    if R.random() < .55: lamps.append((*M(0, -d / 2 - 1.4, 1.5), 60))


def fir(kind, seed):
    """Two meshes for one tree: dark green underneath and snow lying on top of each skirt."""
    R = np.random.default_rng(seed); v, f, w, g = [], [], [], []; n = 13
    for L in range(6):
        t = L / 6; z0 = .10 + .145 * L; r = .30 * (1 - t) ** .86 + .03; h = .28 - .02 * L; k = len(v); zig = R.uniform(.78, 1.12, n) * np.where(np.arange(n) % 2, 1, .82)
        for i in range(n): a = 2 * math.pi * i / n + L * .4; q = r * zig[i]; v.append((q * math.cos(a), q * math.sin(a), z0 - .035 * zig[i])); w.append((q * .93 * math.cos(a), q * .93 * math.sin(a), z0 + .004))
        v.append((0, 0, z0 + h)); w.append((0, 0, z0 + h + .012)); [f.append((k + i, k + (i + 1) % n, k + n)) for i in range(n)]; [g.append((k + i, k + (i + 1) % n, k + n)) for i in range(n) if R.random() < .72]
    return (v, f), (w, g)


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); S = mat('snow', snow); rock = mat('crag', crag); warm = (1, .60, .22)
    M = dict(snow=S, wood=mat('wood', plain((.085, .050, .030))), glow=mat('glow', plain(warm, 5.0)), dark=mat('dark', plain((.03, .04, .07))), brick=mat('brick', plain((.28, .10, .07))), cream=mat('cream', plain((.62, .52, .38))), rose=mat('rose', plain((.48, .18, .12))), blue=mat('blue', plain((.20, .30, .42))), ochre=mat('ochre', plain((.56, .34, .12))), stone=mat('stone', plain((.34, .33, .34))), green=mat('green', plain((.022, .060, .042))), lamp=mat('lamp', plain((1, .74, .40), 26)), slate=mat('slate', plain((.10, .13, .20))), gold=mat('gold', plain((.9, .6, .2), 1.5)))
    # a shelf of snow round the workshop, then a long slope down to the village, and hills behind
    n = 340; g = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.5 * 4200; X, Y = np.meshgrid(g, g); D = np.hypot(X, Y); rng = np.random.default_rng(8); Z = np.zeros_like(X)
    for k in range(34): a = rng.uniform(0, 6.28); q = rng.uniform(.004, .05); Z += np.sin((X * math.cos(a) + Y * math.sin(a)) * q + rng.uniform(0, 6.28)) * .030 / q / 3
    step = lambda d, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((d - a) / (b - a), 0, 1)); AN = np.degrees(np.arctan2(Y, X)) % 360; gapw = np.exp(-((AN - 184) / 26) ** 2); up = np.clip((D - 330) / 900, 0, 1) ** 1.25 * (150 - 112 * gapw); ZZ = -.14 - 3.4 * step(D, 16, 46) + 36 * step(D, 60, 330) ** 1.1 + Z * (.10 * step(D, 8, 40) + .9 * step(D, 60, 300)) * .8 + up
    add('ground', list(zip(X.ravel(), Y.ravel(), ZZ.ravel())), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], S)
    gi = lambda v: np.clip(np.interp(v, g, np.arange(n)), 0, n - 1.001)
    def zat(x, y): i, j = gi(x), gi(y); a, b = int(i), int(j); f, q = i - a, j - b; return float((ZZ[b, a] * (1 - f) + ZZ[b, a + 1] * f) * (1 - q) + (ZZ[b + 1, a] * (1 - f) + ZZ[b + 1, a + 1] * f) * q)
    # mountains all round, lower behind the moon: sharp ridges made from folded noise
    N, K = 2600, 260; th = np.linspace(0, 2 * np.pi, N, endpoint=False); rr = 1250 * (4600 / 1250) ** np.linspace(0, 1, K); TT, RR = np.meshgrid(th, rr); MX, MY = RR * np.cos(TT), RR * np.sin(TT); ht = np.zeros_like(MX); amp, tot, w_ = 1.0, 0, 1
    for k in range(7): f_ = 2 ** k / 1150; c_, s_ = math.cos(k * 1.1), math.sin(k * 1.1); q = 1 - np.abs(2 * fbm((MX * c_ - MY * s_) * f_ + 40 + 9 * k, (MX * s_ + MY * c_) * f_ + 80 - 7 * k, 30 + k, 2) - 1) * 2.0; q = np.clip(q, 0, 1) ** 1.35; ht += amp * q * w_; w_ = np.clip(q * 1.6, 0, 1); tot += amp; amp *= .50
    env = np.clip((RR - 1250) / 1500, 0, 1) ** .8 * (1 - .66 * np.exp(-((np.degrees(TT) - 179) / 23) ** 2)); ht = 30 + ht / tot * 1500 * env
    add('range', list(zip(MX.ravel(), MY.ravel(), ht.ravel())), [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(K - 1) for i in range(N)], rock, True)
    # the village: one long street that winds away to the west, and a few lanes off it
    R = random.Random(21); Q = Heap(); lamps = []; sites = []; WALLS_ = ('cream', 'rose', 'blue', 'ochre', 'cream', 'stone')
    street = lambda d: 186 + 13 * math.sin(d / 46.0) * min(1, d / 120); pol = lambda a, d: (d * math.cos(rad(a)), d * math.sin(rad(a)))
    def site(a, d, w=None, turn=None):
        x, y = pol(a, d)
        if any(math.hypot(x - p, y - q) < 12.5 for p, q in sites): return
        sites.append((x, y)); W2 = w or R.uniform(5.4, 7.6); house(Q, x, y, zat(x, y) - .2, rad(a + 90 + (turn if turn is not None else R.uniform(-35, 35))) + (math.pi / 2 if R.random() < .5 else 0), W2, W2 * R.uniform(1.1, 1.6), R.uniform(3.6, 5.6), R.choice(WALLS_), R, lamps)
    for d in range(62, 300, 13): q = math.degrees(11.5 / d); [site(street(d) + s * q * R.uniform(.9, 1.3), d + R.uniform(-3, 3)) for s in (-1, 1)]
    for a, d in ((147, 96), (152, 128), (141, 132), (158, 168), (134, 168), (205, 82), (214, 110), (222, 90), (226, 128), (236, 108), (244, 140), (252, 104), (258, 134), (266, 110), (274, 132), (283, 108), (291, 128), (301, 112), (312, 136), (322, 118), (214, 158), (232, 176), (248, 186), (264, 172), (279, 182), (296, 170), (166, 236), (199, 228), (208, 262), (174, 300), (195, 318), (335, 140)): site(a, d)
    # the church, with a tall snowy spire and a lit clock
    cx, cy = pol(201, 118); z = zat(cx, cy) - .3; Mx = lambda p, q, r: (cx + p * math.cos(.5) - q * math.sin(.5), cy + p * math.sin(.5) + q * math.cos(.5), z + r); house(Q, *Mx(0, 9, 0)[:2], z, .5, 9, 17, 7.5, 'stone', R, lamps); Q.box('stone', Mx, -2.9, 2.9, -4.6, 1.2, -2, 15.5); Q.box('snow', Mx, -3.2, 3.2, -4.9, 1.5, 15.5, 15.95); top = Mx(0, -1.7, 31); P = [Mx(a * 2.9, -1.7 + b * 2.9, 15.9) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; Q.put('slate', P + [top], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]); P2 = [Mx(a * 1.9, -1.7 + b * 1.9, 21.2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; Q.put('snow', P2 + [Mx(0, -1.7, 31.4)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for s, yy in ((-1, -4.68), (1, 1.28)): C = [Mx(1.35 * math.cos(t) * -s, yy, 12.2 + 1.35 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)]; Q.put('glow', C, [tuple(range(24))])
    for s in (-1, 1): C = [Mx(s * 2.98, -1.7 + s * 1.35 * math.cos(t), 12.2 + 1.35 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False)]; Q.put('glow', C, [tuple(range(24))])
    # street lamps, and the path down from the workshop
    for d in range(26, 300, 13): a = street(max(d, 50)) if d > 50 else 181 + 5 * (d / 50); s = 1 if (d // 13) % 2 else -1; x, y = pol(a + s * math.degrees((2.6 if d < 70 else 4.2) / d), d); z = zat(x, y); I = lambda p, q, r: (x + p, y + q, z + r); Q.box('wood', I, -.07, .07, -.07, .07, -.5, 2.9); Q.box('lamp', I, -.17, .17, -.17, .17, 2.9, 3.35); Q.box('snow', I, -.26, .26, -.26, .26, 3.35, 3.55); lamps.append((x, y, z + 2.9, 130 if d < 80 else 90))
    Q.done(M)
    # a great tree in the square, all lit up
    tx, ty = pol(190.5, 74); tz = zat(tx, ty)
    # fir woods
    kinds = [fir(0, s) for s in range(4)]; me = []
    for (v, f), (w, q) in kinds: a, b = bpy.data.meshes.new('t'), bpy.data.meshes.new('s'); a.from_pydata(v, [], f); b.from_pydata(w, [], q); a.materials.append(M['green']); b.materials.append(S); me.append((a, b))
    def tree(x, y, s, k): 
        for d in me[k]: o = bpy.data.objects.new('f', d); o.location = (x, y, zat(x, y) - .05 * s); o.scale = (s, s, s * R.uniform(.95, 1.2)); o.rotation_euler[2] = R.uniform(0, 6.3); bpy.context.collection.objects.link(o)
    tree(tx, ty, 13.5, 0); b = Heap(); I0 = lambda x, y, z: (lambda p, q, r: (x + p, y + q, z + r))
    for i in range(150): t = (i + .5) / 150; a = i * 2.4; r = 13.5 * (.31 * (1 - t) ** .9 + .01); b.box(('glow', 'lamp', 'gold')[i % 3], I0(tx + r * math.cos(a), ty + r * math.sin(a), tz + 1.3 + 13.6 * t * .98), -.13, .13, -.13, .13, -.13, .13)
    b.box('lamp', I0(tx, ty, tz + 15.0), -.4, .4, -.4, .4, -.4, .4); b.done(M); lamps.append((tx - 5, ty + 4, tz + 4, 500)); lamps.append((tx + 5, ty - 3, tz + 4, 500))
    for i in range(8600):
        a = R.uniform(84, 366); d = 30 + 1150 * R.random() ** 1.8; x, y = pol(a, d); thick = .5 + .5 * math.sin(x * .031 + 1.3) * math.cos(y * .027 - .6) + .25 * math.sin(x * .11 + y * .07)
        if d < 330 and (any(math.hypot(x - p, y - q) < 9.5 for p, q in sites) or math.hypot(x - tx, y - ty) < 20 or math.hypot(x - cx, y - cy) < 22 or abs(((a - street(d) + 180) % 360) - 180) < math.degrees(7.5 / d)): continue
        if thick < (.50 if d < 300 else .34) or d < 130 and 205 < a < 325 and R.random() < .86 or d < 64 and (abs(a - 184) < 30 or R.random() < .55): continue
        tree(x, y, R.uniform(4.2, 9.5) * (1 if d > 60 else .8), R.randrange(4))
    for x, y, z, e in lamps: l = bpy.data.lights.new('l', 'POINT'); l.energy = e * 2.6; l.color = (1, .58, .25); l.shadow_soft_size = .25; o = bpy.data.objects.new('l', l); o.location = (x, y, z); bpy.context.collection.objects.link(o)
    s = bpy.data.lights.new('moon', 'SUN'); s.energy = 1.75; s.color = (.56, .72, 1); s.angle = rad(1.0); so = bpy.data.objects.new('moon', s); bpy.context.collection.objects.link(so); d = Vector((math.cos(rad(146)) * math.cos(rad(21)), math.sin(rad(146)) * math.cos(rad(21)), math.sin(rad(21)))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.20, .33, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .24
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 9000
    cy_ = c if hasattr(c, 'panorama_type') else c.cycles; cy_.panorama_type = 'EQUIRECTANGULAR'; mid = (A0 + A1) / 2; co.rotation_euler = (rad(90), 0, rad(mid - 90)); half = (A1 - A0) / 2; cy_.longitude_min, cy_.longitude_max = -rad(half), rad(half); cy_.latitude_min, cy_.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = f'{G}/_santa_land.png'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; bpy.ops.render.render(write_still=True)


def heaven():
    """A clear night, deep blue overhead and paler near the hills, with stars and a few thin clouds by the moon."""
    xx = np.linspace(A1, A0, W)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); a = np.zeros((H, W, 3), 'f4'); stops = [(-40, (.24, .36, .64)), (0, (.27, .40, .69)), (6, (.22, .35, .65)), (16, (.14, .25, .55)), (32, (.085, .165, .42)), (60, (.05, .10, .30))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    ca = np.sin(np.radians(yy)) * math.sin(rad(MOON[1])) + np.cos(np.radians(yy)) * math.cos(rad(MOON[1])) * np.cos(np.radians(xx - MOON[0])); an = np.degrees(np.arccos(np.clip(ca, -1, 1))); a += (np.exp(-(an / 15) ** 1.1) * .34)[..., None] * np.array((.80, .86, 1.0)) + (np.exp(-(an / 5.5) ** 1.3) * .20)[..., None] * np.array((1, .95, .80))
    hi = np.radians(np.clip(yy, 1.5, 90)); rr = np.minimum(1 / np.tan(hi), 14); U, V_ = rr * np.cos(np.radians(xx)), rr * np.sin(np.radians(xx)); n = fbm((U * .9 - V_ * .5) * .7, (U * .5 + V_ * .9) * 2.3, 5); d = np.clip((n - .52) * 5, 0, 1) * np.clip((yy - 3) / 6, 0, 1); d = d * d * (3 - 2 * d) * .62; near = np.exp(-(an / 30) ** 1.4)[..., None]; col = np.array((.20, .30, .55)) * (1 - near) + np.array((.72, .76, .88)) * near; a = a * (1 - d[..., None]) + col * d[..., None]
    R = np.random.default_rng(4); pp = W / (A1 - A0); ymax = np.cos(np.radians(yy))
    for _ in range(2600):
        x, e = R.uniform(0, W), math.degrees(math.asin(R.uniform(0, math.sin(rad(E1))))); y = (E1 - e) * pp; m = R.random() ** 3.2; s = (.055 + .05 * m) * pp; r_ = int(s * 3) + 2; i, j = int(y), int(x)
        if i < r_ or i >= H - r_ or j < r_ or j >= W - r_: continue
        g, h = np.mgrid[i - r_:i + r_ + 1, j - r_:j + r_ + 1]; k = np.exp(-((g - y) ** 2 + (h - x) ** 2) / (2 * (s * .62) ** 2)) * (.22 + .78 * m) * (1 - .75 * d[i, j]) * (1 - .8 * float(np.exp(-(an[i, j] / 12) ** 1.5))) * min(1, e / 10 + .25); a[i - r_:i + r_ + 1, j - r_:j + r_ + 1] += k[..., None] * np.array(((1, .92, .80), (.86, .93, 1), (1, 1, 1))[R.integers(3)])
    return np.clip(a, 0, 1.1)


if __name__ == '__main__':
    print('sky', W, H, flush=True); scene(); L = np.asarray(Image.open(f'{G}/_santa_land.png').convert('RGBA'), 'f4') / 255; al = L[..., 3:]; s = heaven(); out = s * (1 - al) + L[..., :3] * al; Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/santa_sky.jpg', quality=95); print('sky done', flush=True)
