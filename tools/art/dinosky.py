"""The valley below the treetop lodge on Dinosaur Island, painted from 3D models: first light with mist lying in it, the sunlight that gets added when the sun comes up, and the wet jungle outside the windows.

    python dinosky.py dawn|sun|jungle|east|sune [pixels per degree] [samples]
east and sune are the same two skies for the side behind the hut.
Angles go anticlockwise from +x (east), so 180 is due west. Makes gen/dino_sky.jpg, gen/dino_sun.jpg and gen/dino_jungle.jpg."""
import sys
PART = sys.argv.pop(1) if len(sys.argv) > 1 else 'dawn'
from santasky import *
A0, A1, E0, E1 = {'jungle': (-80, 80, -40, 62), 'east': (-64, 64, -52, 60), 'sune': (-64, 64, -52, 60)}.get(PART, (64, 296, -52, 60)); PPD = float(sys.argv[1]) if len(sys.argv) > 1 else 4; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 12; W, H = round((A1 - A0) * PPD), round((E1 - E0) * PPD); SUNUP = PART in ('sun', 'sune'); BACK = PART in ('east', 'sune'); SUN = (186, 7.5); LOW = -17.0 if PART != 'jungle' else -1.3; R = random.Random(8)
SD = Vector((math.cos(rad(SUN[0])) * math.cos(rad(SUN[1])), math.sin(rad(SUN[0])) * math.cos(rad(SUN[1])), math.sin(rad(SUN[1]))))


# ---- paints
def nodes(nt):
    L, N = nt.links, nt.nodes.new
    def M(op, a, b=None, c=None):
        m = N('ShaderNodeMath'); m.operation = op
        for i, q in enumerate((a, b, c)):
            if q is not None: L.new(q, m.inputs[i]) if hasattr(q, 'links') else setattr(m.inputs[i], 'default_value', q)
        return m.outputs[0]
    return L, N, M


def air(nt, sh, far=620, top=-13.5, amt=.86):
    if PART == 'jungle': far, top, amt = 30, -1.2, .35
    """Morning air: bluer and paler with distance, and mist that lies in the low ground. In the sun it glows, most of all towards the sun."""
    L, N, M = nodes(nt); lp = N('ShaderNodeLightPath'); g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); ray = lp.outputs['Ray Length']; dist = M('SUBTRACT', 1, M('EXPONENT', M('DIVIDE', ray, -far)))
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .020; n.inputs['Detail'].default_value = 6; n.inputs['Distortion'].default_value = .8; L.new(g.outputs['Position'], n.inputs['Vector']); deep = M('MINIMUM', 1, M('MAXIMUM', 0, M('DIVIDE', M('ADD', M('MULTIPLY', M('SUBTRACT', n.outputs[0], .5), 13), M('SUBTRACT', top, s.outputs[2])), 7))); deep = M('MULTIPLY', M('MULTIPLY', deep, amt), M('MINIMUM', 1, M('DIVIDE', ray, 46)))
    f = M('SUBTRACT', 1, M('MULTIPLY', M('SUBTRACT', 1, dist), M('SUBTRACT', 1, deep))); f = M('MULTIPLY', f, lp.outputs['Is Camera Ray']); e = N('ShaderNodeEmission')
    vm = N('ShaderNodeVectorMath'); vm.operation = 'DOT_PRODUCT'; L.new(g.outputs['Incoming'], vm.inputs[0]); vm.inputs[1].default_value = (-SD.x, -SD.y, -SD.z); c = M('MAXIMUM', 0, vm.outputs['Value'])
    if PART == 'jungle': e.inputs[0].default_value = (.300, .440, .370, 1); up = M('MAXIMUM', 0, M('MINIMUM', 1, M('DIVIDE', M('ADD', s.outputs[2], 1), 9))); L.new(M('ADD', .30, M('MULTIPLY', up, 1.0)), e.inputs[1])
    elif SUNUP: e.inputs[0].default_value = (1.0, .60, .26, 1); L.new(M('ADD', .050, M('ADD', M('MULTIPLY', M('POWER', c, 5), .20), M('MULTIPLY', M('POWER', c, 40), .42))), e.inputs[1])
    else:
        r = N('ShaderNodeMix'); r.data_type = 'RGBA'; L.new(M('POWER', c, 3), r.inputs[0]); r.inputs[6].default_value = (.175, .290, .335, 1); r.inputs[7].default_value = (.470, .385, .360, 1); L.new(r.outputs[2], e.inputs[0]); L.new(M('ADD', .84, M('MULTIPLY', n.outputs[0], .32)), e.inputs[1])
    mx = N('ShaderNodeMixShader'); L.new(f, mx.inputs[0]); L.new(sh, mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])


def leaf(name, a, b, thin=.45, far=620):
    """Two greens, a different mix on every plant, and some light coming through."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L, N, M = nodes(nt); d = nt.nodes['Principled BSDF']; o = N('ShaderNodeObjectInfo'); r = N('ShaderNodeMix'); r.data_type = 'RGBA'; L.new(o.outputs['Random'], r.inputs[0]); r.inputs[6].default_value = (*a, 1); r.inputs[7].default_value = (*b, 1)
    d.inputs['Roughness'].default_value = .46; L.new(r.outputs[2], d.inputs['Base Color']); t = N('ShaderNodeBsdfTranslucent'); sc = N('ShaderNodeVectorMath'); sc.operation = 'MULTIPLY'; L.new(r.outputs[2], sc.inputs[0]); sc.inputs[1].default_value = (1.9, 1.7, .7); L.new(sc.outputs[0], t.inputs[0]); mx = N('ShaderNodeMixShader'); mx.inputs[0].default_value = thin; L.new(d.outputs[0], mx.inputs[1]); L.new(t.outputs[0], mx.inputs[2]); air(nt, mx.outputs[0], far); return m


def solid(name, c, tex_=None, size=4, rough=.9, var=.3, glow=0, noise=.25, far=620, spec=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L, N, M = nodes(nt); d = nt.nodes['Principled BSDF']; d.inputs['Roughness'].default_value = rough; g = N('ShaderNodeNewGeometry'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise; n.inputs['Detail'].default_value = 8; L.new(g.outputs['Position'], n.inputs['Vector']); k = M('ADD', 1 - var, M('MULTIPLY', n.outputs[0], var * 2)); s = N('ShaderNodeVectorMath'); s.operation = 'SCALE'; s.inputs[0].default_value = c; L.new(k, s.inputs[3]); out = s.outputs[0]
    if tex_: im = tri(nt, tex_, size); mu = N('ShaderNodeVectorMath'); mu.operation = 'MULTIPLY'; L.new(out, mu.inputs[0]); L.new(im.outputs[0], mu.inputs[1]); out = mu.outputs[0]; bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .7; bp.inputs['Distance'].default_value = .06; L.new(im.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], d.inputs['Normal'])
    L.new(out, d.inputs['Base Color'])
    if glow: d.inputs['Emission Color'].default_value = (*c, 1); d.inputs['Emission Strength'].default_value = glow
    air(nt, d.outputs[0], far); return m


def ground(name):
    """Short grass and moss on the flat, wet sand by the water, rock where it's steep."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L, N, M = nodes(nt); d = nt.nodes['Principled BSDF']; d.inputs['Roughness'].default_value = .9; g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); q = N('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], q.inputs[0])
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .11; n.inputs['Detail'].default_value = 9; L.new(g.outputs['Position'], n.inputs['Vector']); n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 2.2; n2.inputs['Detail'].default_value = 7; L.new(g.outputs['Position'], n2.inputs['Vector'])
    def mix(f, a, b):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0])
        for i, v in ((6, a), (7, b)): L.new(v, x.inputs[i]) if hasattr(v, 'links') else setattr(x.inputs[i], 'default_value', (*v, 1))
        return x.outputs[2]
    grass = mix(M('MULTIPLY', M('SUBTRACT', n.outputs[0], .35), 3.2), (.060, .135, .030), (.150, .215, .050)); grass = mix(M('MULTIPLY', M('SUBTRACT', n2.outputs[0], .30), 1.6), (.030, .070, .020), grass); shore = M('MINIMUM', 1, M('MAXIMUM', 0, M('DIVIDE', M('ADD', M('SUBTRACT', LOW + .25, s.outputs[2]), M('MULTIPLY', M('SUBTRACT', n.outputs[0], .5), .9)), .5))); c = mix(shore, grass, (.215, .170, .105)); steep = M('MINIMUM', 1, M('MAXIMUM', 0, M('MULTIPLY', M('SUBTRACT', .74, q.outputs[2]), 7))); rk = tri(nt, 'rock_wall_10_diff.jpg', 22); c = mix(steep, c, rk.outputs[0])
    L.new(c, d.inputs['Base Color']); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .35; L.new(n2.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], d.inputs['Normal']); air(nt, d.outputs[0]); return m


def lake():
    m = bpy.data.materials.new('lake'); m.use_nodes = True; nt = m.node_tree; L, N, M = nodes(nt); d = nt.nodes['Principled BSDF']; d.inputs['Base Color'].default_value = (.010, .040, .040, 1); d.inputs['Roughness'].default_value = .06; g = N('ShaderNodeNewGeometry'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], n.inputs['Vector']); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .22; bp.inputs['Distance'].default_value = .25; L.new(n.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], d.inputs['Normal']); air(nt, d.outputs[0], amt=.55); return m


# ---- plants, all from little leaves with no see-through pictures, so they paint fast
class Bush:
    def __init__(s): s.v, s.f, s.k = [], [], []
    def put(s, V, F, k): n = len(s.v); s.v += V; s.f += [tuple(i + n for i in q) for q in F]; s.k += [k] * len(F)
    def done(s, name, mats):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, q)) for q in s.v], [], s.f); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', s.k); me.update(); return me
def trunk(B, P, r, k=0, n=7):
    """A round stem through the points P, with a radius at each."""
    V = []
    for i, p in enumerate(P): d = (Vector(P[min(i + 1, len(P) - 1)]) - Vector(P[max(i - 1, 0)])).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); V += [tuple(Vector(p) + (u * math.cos(2 * math.pi * j / n) + w * math.sin(2 * math.pi * j / n)) * r[i]) for j in range(n)]
    B.put(V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)], k)
def frond(B, at, yaw, up, L, droop, wide, n=20, k=1, fat=.055):
    """One long feather of a leaf. It starts off at `up` degrees and bends over as it goes."""
    c, s = math.cos(yaw), math.sin(yaw); p = Vector(at); e = rad(up); st = L / n; P = [p.copy()]; D = []
    for i in range(n): d = Vector((math.cos(e) * c, math.cos(e) * s, math.sin(e))); D.append(d); p = p + d * st; P.append(p.copy()); e -= rad(droop) / n * (.5 + 1.1 * i / n)
    D.append(D[-1]); side = Vector((-s, c, 0)); V, F = [], []
    for i in range(1, n + 1):
        t = i / n; l = wide * math.sin(math.pi * (.10 + .86 * t)) ** .7; nrm = side.cross(D[i]).normalized()
        for q in (-1, 1): d = (side * q * .86 + D[i] * .48 - nrm * .0 - Vector((0, 0, 1)) * .24).normalized(); w = D[i] * (fat * L * .5); b = P[i]; m = b + d * l * .45; j = len(V); V += [tuple(b), tuple(m + w), tuple(b + d * l), tuple(m - w * .7)]; F.append((j, j + 1, j + 2, j + 3))
    j = len(V); w = L * .008
    for i, q in enumerate(P): V += [tuple(q + side * w * (1 - .7 * i / n)), tuple(q - side * w * (1 - .7 * i / n))]
    F += [(j + 2 * i, j + 2 * i + 1, j + 2 * i + 3, j + 2 * i + 2) for i in range(n)]; B.put(V, F, k)
def treefern(rd, h, L, n=17):
    B = Bush(); lean = rd.uniform(-.12, .12) * h; P = [(lean * (i / 5) ** 2, 0, h * i / 5) for i in range(6)]; trunk(B, P, [.20 * (1 - .35 * i / 5) * (1 + h * .02) for i in range(6)]); top = P[-1]; g = 2.399
    for i in range(n): frond(B, top, i * g + rd.uniform(-.15, .15), 74 - 62 * (i / n) + rd.uniform(-5, 5), L * rd.uniform(.85, 1.1), 72 + 30 * i / n, L * .24, 20)
    for i in range(5): frond(B, top, i * 1.26 + .4, -28, L * .6, 55, L * .12, 10, 2)
    return B
def palm(rd, h, L):
    B = Bush(); lean = rd.uniform(.05, .22) * h; P = [(lean * (i / 7) ** 1.7, 0, h * i / 7) for i in range(8)]; trunk(B, P, [.17 + .13 * (1 - i / 7) ** 3 for i in range(8)]); g = 2.399
    for i in range(20): frond(B, P[-1], i * g, 80 - 86 * (i / 20) + rd.uniform(-6, 6), L * rd.uniform(.85, 1.1), 80 + 22 * i / 20, L * .20, 22, 1, .050)
    return B
def cycad(rd, L):
    B = Bush(); trunk(B, [(0, 0, -.1), (0, 0, .35 * L)], [.16 * L, .13 * L]); g = 2.399
    for i in range(15): frond(B, (0, 0, .33 * L), i * g, 76 - 66 * (i / 15), L * rd.uniform(.85, 1.1), 62, L * .17, 16)
    return B
def monkey(rd, h):
    """A monkey puzzle: a bare pole of a trunk with an umbrella of branches, each ending in a tuft."""
    B = Bush(); trunk(B, [(0, 0, h * i / 6) for i in range(7)], [.55 - .065 * i for i in range(7)], 0, 8); z = h * rd.uniform(.60, .68)
    while z < h:
        t = (z - h * .6) / (h * .4); r = h * .27 * (1 - t * .72) * rd.uniform(.85, 1.1)
        for i in range(8):
            a = i * math.pi / 4 + z * 3 + rd.uniform(-.2, .2); up = .05 + .24 * t; P = [(r * u * math.cos(a), r * u * math.sin(a), z + r * (up * u + .26 * (u - .35) ** 2 * (1 if u > .35 else 0) - .10 * math.sin(math.pi * u))) for u in (0, .35, .7, 1)]; trunk(B, P, [.13, .09, .07, .04], 0, 5)
            for u in (.55, .8, 1):
                c = Vector(P[1]).lerp(Vector(P[3]), (u - .35) / .65); V, F = [], []
                for j in range(26): d = Vector((rd.gauss(0, 1), rd.gauss(0, 1), rd.gauss(.5, .8))).normalized(); w = d.orthogonal().normalized() * .17; q = h * .045 * rd.uniform(.7, 1.2) * (.7 + .5 * u); k = len(V); V += [tuple(c + d * .05 + w), tuple(c + d * q), tuple(c + d * .05 - w)]; F.append((k, k + 1, k + 2))
                B.put(V, F, 1)
        z += h * .052
    return B
def broad(rd, h, leaves=230, size=.62):
    """A spreading tree. Its crown is a heap of leafy balls."""
    B = Bush(); trunk(B, [(0, 0, 0), (rd.uniform(-.4, .4), rd.uniform(-.4, .4), h * .45), (0, 0, h * .72)], [.5, .34, .2]); w = h * .42
    for b in range(9):
        a = b * 2.399; q = w * .62 * math.sqrt(b / 9); c = Vector((q * math.cos(a), q * math.sin(a), h * (.80 - .22 * (q / w) ** 2) + rd.uniform(-.04, .04) * h)); r = w * rd.uniform(.34, .50); V, F = [], []
        for j in range(leaves):
            d = Vector((rd.gauss(0, 1), rd.gauss(0, 1), rd.gauss(.35, .9))).normalized(); p = c + Vector((d.x * r, d.y * r, d.z * r * .72)) * rd.uniform(.72, 1.04); n = (d + Vector((rd.uniform(-.6, .6), rd.uniform(-.6, .6), rd.uniform(-.2, .8)))).normalized(); u = n.orthogonal().normalized(); u = (u * math.cos(j) + n.cross(u) * math.sin(j)); x = n.cross(u); s = size * rd.uniform(.7, 1.3); k = len(V); V += [tuple(p - u * s), tuple(p + x * s * .42), tuple(p + u * s), tuple(p - x * s * .42)]; F.append((k, k + 1, k + 2, k + 3))
        B.put(V, F, 1)
    return B
def lump(seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); o = bpy.context.object; me = o.data; rg = np.random.default_rng(seed); co = np.array([v.co[:] for v in me.vertices]); C = rg.normal(size=(26, 3)); C /= np.linalg.norm(C, axis=1)[:, None]; d = np.max(co @ C.T, axis=1); co *= (.70 + .42 * np.clip((d - .78) / .22, 0, 1) ** .6)[:, None]; co[:, 2] *= .78; me.vertices.foreach_set('co', co.ravel()); bpy.data.objects.remove(o); return me


# ---- the lie of the land
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
LAKE = (-136, -4, 78, 56); FALL = 146
def land(x, y):
    x, y = np.asarray(x, 'f8'), np.asarray(y, 'f8'); r = np.hypot(x, y); az = np.degrees(np.arctan2(y, x)) % 360; f = fbm(x / 210 + 40, y / 210 + 40, 5, 6); g = fbm(x / 46 + 9, y / 46 + 9, 6, 4); away = np.abs((az - 186 + 180) % 360 - 180)
    rise = smooth(120, 520, r) * (34 + 150 * smooth(18, 75, away)) * np.clip((f - .30) * 2.4, .05, 1.6); z = LOW + .55 + rise + (g - .5) * 2.0 * smooth(20, 90, r)
    # a shelf of cliff for the waterfall, off to the right of the lake
    c = math.cos(rad(FALL)), math.sin(rad(FALL)); along = x * c[0] + y * c[1]; across = -x * c[1] + y * c[0]; z = z * smooth(0, 1, np.where((np.abs(across) < 34) & (along < 204), 0, 1)) + np.where((np.abs(across) < 34) & (along < 204), np.minimum(z, LOW + 2), 0) if False else z; z += 74 * smooth(196, 203, along + 5 * np.sin(across / 23) + 12 * (g - .5)) * smooth(170, 70, np.abs(across)); q = np.hypot((x - LAKE[0]) / LAKE[2], (y - LAKE[1]) / LAKE[3]) + (g - .5) * .22; z = np.where(q < 1.3, np.minimum(z, LOW - 1.1 + 2.6 * smooth(.86, 1.3, q)), z); return z
def spot(x, y): return float(land(np.array([x]), np.array([y]))[0])


def valley():
    n = 620; g = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.1 * 2600; X, Y = np.meshgrid(g, g); Z = land(X, Y); add('land', list(zip(X.ravel(), Y.ravel(), Z.ravel())), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], ground('ground')); th = np.linspace(0, 2 * np.pi, 90, endpoint=False); add('water', [(LAKE[0] + LAKE[2] * 1.16 * math.cos(t), LAKE[1] + LAKE[3] * 1.16 * math.sin(t), LOW - .05) for t in th], [tuple(range(90))], lake())
    # the old volcano, fast asleep, and two far ridges
    def cone(az, d, r, h, seed, m, mouth=.10):
        cx, cy = d * math.cos(rad(az)), d * math.sin(rad(az)); K, N_ = 70, 360; v = []; w = wave(N_, 40, seed) * .5 + wave(N_, 90, seed + 1) * .3
        for k in range(K): t = k / (K - 1); q = (1 - t) ** 1.55 * (1 - mouth) + mouth; z = h * t * (1 if t < 1 else .97); v += [(cx + r * q * (1 + .10 * w[i] * (1 - t)) * math.cos(2 * math.pi * i / N_), cy + r * q * (1 + .10 * w[i] * (1 - t)) * math.sin(2 * math.pi * i / N_), LOW + z - h * .05 * (1 - t) * abs(w[i]) + (h * .02 * w[i] if k == K - 1 else 0)) for i in range(N_)]
        add('cone', v, [(k * N_ + i, k * N_ + (i + 1) % N_, (k + 1) * N_ + (i + 1) % N_, (k + 1) * N_ + i) for k in range(K - 1) for i in range(N_)], m)
    far = solid('farhill', (.060, .105, .045), None, var=.4, noise=.012, far=1500); cone(214, 1750, 900, 560, 3, far); cone(158, 2100, 800, 300, 9, far, .3); cone(122, 1700, 800, 340, 12, far, .3); cone(252, 1500, 700, 300, 15, far, .3)
    # the waterfall: a few ribbons, one behind another
    fall = solid('fall', (.78, .88, .92), None, rough=.5, var=.35, glow=0 if SUNUP else .10, noise=.6); c, s = math.cos(rad(FALL)), math.sin(rad(FALL)); rg = random.Random(4)
    for k in range(26):
        a = rg.uniform(-9.5, 9.5) * (1 if k > 7 else .5); w = rg.uniform(.5, 2.4); V = []; top = 72
        for i in range(24): t = i / 23; d = 199 - 3.5 * t ** .5 - rg.uniform(0, .3) - k * .25; z = LOW + top * (1 - t) + 1; b = a + .5 * math.sin(i * .5 + k); V += [(d * c - (b - w) * s, d * s + (b - w) * c, z), (d * c - (b + w) * s, d * s + (b + w) * c, z)]
        add('fall', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(23)], fall)
    spray = bpy.data.materials.new('spray'); spray.use_nodes = True; nt = spray.node_tree; L, N, M = nodes(nt); e = N('ShaderNodeEmission'); e.inputs[0].default_value = (.62, .74, .78, 1) if not SUNUP else (.30, .19, .09, 1); tr = N('ShaderNodeBsdfTransparent'); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mx = N('ShaderNodeMixShader'); L.new(M('MULTIPLY', M('POWER', M('SUBTRACT', 1, lw.outputs['Facing']), 2.2), .30), mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])
    for k in range(12): q = rg.uniform(3.5, 9); bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=q, location=(191 * c - rg.uniform(-11, 11) * s - rg.uniform(0, 6) * c, 191 * s + rg.uniform(-9, 9) * c, LOW + q * .35)); o = bpy.context.object; bpy.ops.object.shade_smooth(); o.scale[2] = .7; o.data.materials.append(spray); o.visible_shadow = o.visible_diffuse = False
    forest()


def kit():
    bark = solid('bark', (.155, .110, .075), None, var=.4, noise=1.5); dry = leaf('dry', (.20, .13, .05), (.28, .19, .07), .3); G_ = [leaf('g0', (.085, .190, .030), (.190, .310, .050)), leaf('g1', (.050, .150, .045), (.120, .240, .060)), leaf('g2', (.140, .225, .035), (.270, .330, .070))]; rd = random.Random(11)
    return dict(fern=[treefern(rd, h, 3.1).done('tf', [bark, G_[i % 3], dry]) for i, h in enumerate((3.2, 5.0, 7.0, 4.1))], palm=[palm(rd, h, 4.2).done('pm', [bark, G_[(i + 1) % 3]]) for i, h in enumerate((11, 15, 8))], cycad=[cycad(rd, 1.7).done('cy', [bark, G_[i]]) for i in range(3)], monkey=[monkey(rd, h).done('mk', [bark, G_[1]]) for h in (30, 37)], broad=[broad(rd, h).done('bd', [bark, G_[i % 3]]) for i, h in enumerate((13, 16, 19, 14))], lump=None, greens=G_, bark=bark, dry=dry)


def put(me, x, y, z, s=1, rot=None, tilt=0):
    o = bpy.data.objects.new('p', me); o.location = (x, y, z); o.scale = (s,) * 3 if not isinstance(s, tuple) else s; o.rotation_euler = (tilt, 0, R.uniform(0, 6.3) if rot is None else rot); bpy.context.collection.objects.link(o); return o


def forest():
    K = kit(); L_ = [lump(i) for i in range(5)]; G_ = K['greens']; lum = [d.copy() for d in L_ for _ in range(3)]; [d.materials.append(G_[i % 3]) for i, d in enumerate(lum)]; pts = []
    def wet(x, y, k=1.10): return math.hypot((x - LAKE[0]) / LAKE[2], (y - LAKE[1]) / LAKE[3]) < k
    def clear(x, y):      # the meadow where the long necks graze, and the view down the lake
        d, a = math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360; al, ac = x * math.cos(rad(FALL)) + y * math.sin(rad(FALL)), -x * math.sin(rad(FALL)) + y * math.cos(rad(FALL)); return d < 26 or (132 < a < 232 and d < 72 + 9 * math.sin(a * .21)) or wet(x, y) or (abs(ac) < 12 + al * .05 and 0 < al < 222)
    for i in range(5200):
        a, d = R.uniform(48, 312), 24 + 330 * R.random() ** 1.25; x, y = d * math.cos(rad(a)), d * math.sin(rad(a))
        if clear(x, y): continue
        shore = wet(x, y, 1.5); q = R.random(); big = d > 46
        k = 'monkey' if q < .035 and big else 'palm' if q < (.42 if shore else .24) else 'fern' if q < (.72 if d < 150 else .46) else 'broad'; z = spot(x, y); 
        if z > LOW + 30 and R.random() < .2: continue
        put(R.choice(K[k]), x, y, z - .15, R.uniform(.75, 1.25) * (1.0 if k != 'fern' else R.uniform(.9, 1.5)))
    for i in range(26000):      # further off, just the tops of the trees
        a, d = R.uniform(40, 320), 210 + 1300 * R.random() ** 1.5; x, y = d * math.cos(rad(a)), d * math.sin(rad(a))
        if clear(x, y) or (abs(spot(x + 4 * math.cos(rad(a)), y + 4 * math.sin(rad(a))) - spot(x, y)) > 7): continue
        s = R.uniform(3.6, 7.6) * (1 + d / 1400); put(R.choice(lum), x, y, spot(x, y) + s * .62, (s, s, s * R.uniform(.9, 1.3)))
    for i in range(1500):      # low ferns and bushes in the meadow and round the water's edge
        a, d = R.uniform(70, 290), 18 + 100 * R.random() ** 1.1; x, y = d * math.cos(rad(a)), d * math.sin(rad(a))
        if wet(x, y, 1.02) or (d < 58 and R.random() < .55 and clear(x, y)): continue
        put(R.choice(K['cycad']), x, y, spot(x, y) - .05, R.uniform(.35, 1.0))
    for i in range(70):
        a, d = R.uniform(70, 290), R.uniform(26, 130); x, y = d * math.cos(rad(a)), d * math.sin(rad(a)); b = bpy.data.objects.get('rock'); m = b.data if b else None
        if m is None: m = lump(77).copy(); m.materials.append(solid('rock', (.55, .55, .50), 'mossy_rock_diff.jpg', 2.5, var=.2)); q = bpy.data.objects.new('rock', m); bpy.context.collection.objects.link(q); q.location = (0, 0, -60)
        s = R.uniform(.5, 2.0); put(m, x, y, spot(x, y), (s * 1.3, s, s * .7))

    if BACK:      # the same wood carries on round behind the hut. It comes last, so that everything in the big picture stays where it was
        for i in range(1900):
            a, d = R.uniform(-48, 48), 24 + 330 * R.random() ** 1.25; x, y = d * math.cos(rad(a)), d * math.sin(rad(a)); q = R.random(); k = 'monkey' if q < .035 and d > 46 else 'palm' if q < .24 else 'fern' if q < (.72 if d < 150 else .46) else 'broad'; z = spot(x, y)
            if z > LOW + 30 and R.random() < .2: continue
            put(R.choice(K[k]), x, y, z - .15, R.uniform(.75, 1.25) * (1.0 if k != 'fern' else R.uniform(.9, 1.5)))
        for i in range(7400):
            a, d = R.uniform(-40, 40), 210 + 1300 * R.random() ** 1.5; x, y = d * math.cos(rad(a)), d * math.sin(rad(a))
            if abs(spot(x + 4 * math.cos(rad(a)), y + 4 * math.sin(rad(a))) - spot(x, y)) > 7: continue
            s = R.uniform(3.6, 7.6) * (1 + d / 1400); put(R.choice(lum), x, y, spot(x, y) + s * .62, (s, s, s * R.uniform(.9, 1.3)))


def undergrowth():
    """Just outside the windows: a wet path of moss, big wet leaves close to, trunks and mist behind."""
    n = 120; g = np.linspace(-60, 60, n); X, Y = np.meshgrid(g, g); Z = LOW + (fbm(X / 6 + 9, Y / 6 + 9, 3, 4) - .5) * .9; add('floor', list(zip(X.ravel(), Y.ravel(), Z.ravel())), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], ground('ground')); K = kit()
    for i in range(520):
        a, d = R.uniform(-88, 88), 3.4 + 40 * R.random() ** 1.3; x, y = d * math.cos(rad(a)), d * math.sin(rad(a)); q = R.random(); k = 'cycad' if d < 5.5 else 'fern' if q < .48 else 'broad' if q < .74 and d > 9 else 'palm' if q < .84 and d > 7 else 'cycad'; put(R.choice(K[k]), x, y, LOW - .05, R.uniform(.5, .95) if k == 'cycad' else R.uniform(.62, 1.15))
    for i in range(70): a, d = R.uniform(-88, 88), 7 + 30 * R.random(); B = Bush(); r = R.uniform(.16, .55); trunk(B, [(0, 0, -.3), (R.uniform(-.2, .2), 0, 1.2), (R.uniform(-.6, .6), R.uniform(-.4, .4), 9), (0, 0, 22)], [r * 1.7, r, r * .85, r * .6], 0, 10); put(B.done('tk', [K['bark']]), d * math.cos(rad(a)), d * math.sin(rad(a)), LOW)


# ---- the sky
def heaven_():
    xx = np.linspace(A1, A0, W)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); return sky(xx, yy, SUNUP)
def sky(xx, yy, sunup):
    a = np.zeros(xx.shape + (3,), 'f4'); ca = np.sin(np.radians(yy)) * math.sin(rad(SUN[1])) + np.cos(np.radians(yy)) * math.cos(rad(SUN[1])) * np.cos(np.radians(xx - SUN[0])); an = np.degrees(np.arccos(np.clip(ca, -1, 1)))
    hi = np.radians(np.clip(yy, 1.5, 90)); Q = np.minimum(1 / np.tan(hi), 14); U, V_ = Q * np.cos(np.radians(xx)), Q * np.sin(np.radians(xx)); near = np.exp(-(an / 52) ** 1.5)
    if sunup:
        for c, k in enumerate((1.0, .66, .30)): a[..., c] = k * (.30 * np.exp(-(an / 40) ** 1.3) + .40 * np.exp(-(an / 13) ** 1.2) + .05)
        disc = np.clip((1.5 - an) / .25, 0, 1)[..., None]; a = a * (1 - disc) + disc * np.array((1.0, .95, .74))
    else:
        stops = [(-60, (.50, .60, .62)), (0, (.70, .70, .68)), (6, (.66, .71, .72)), (14, (.53, .67, .73)), (28, (.36, .55, .67)), (45, (.235, .420, .580)), (70, (.155, .300, .480))]
        for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
        a += (np.exp(-(((xx - SUN[0] + 180) % 360 - 180) / 62) ** 2) * np.exp(-((yy - 2) / 13) ** 2))[..., None] * np.array((.28, .10, .02))
    for seed, fx, fy, cut, amt, lo, top in ((3, .5, 1.5, .52, .85, 3, 44), (11, .9, 3.0, .56, .7, 14, 75)):
        c, s_ = math.cos(.9 + seed), math.sin(.9 + seed); n = fbm((U * c - V_ * s_) * fx + 30, (U * s_ + V_ * c) * fy + 30, seed); d = np.clip((n - cut) * 6, 0, 1) * np.clip((yy - lo) / 7, 0, 1) * np.clip((top - yy) / 20, 0, 1); d = (d * d * (3 - 2 * d) * amt)[..., None]; thick = np.clip((n - cut) * 4.5, 0, 1)
        if sunup: a = a * (1 - d * .5) + d * (np.clip(1 - thick, 0, 1) * (.10 + .75 * near))[..., None] * np.array((1, .56, .26))
        else: k = np.clip(1 - thick + .3 * near, 0, 1)[..., None]; a = a * (1 - d) + d * (np.array((.42, .50, .58)) * (1 - k) + np.array((.86, .74, .70)) * k)
    return np.clip(a, 0, 1.1)


def light():
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; b = nt.nodes['Background']
    if SUNUP:
        b.inputs[1].default_value = 0; s = bpy.data.lights.new('sun', 'SUN'); s.energy = 3.4; s.color = (1, .60, .28); s.angle = rad(1.2); so = bpy.data.objects.new('sun', s); bpy.context.collection.objects.link(so); so.rotation_euler = SD.to_track_quat('Z', 'Y').to_euler(); return
    h, w_ = 256, 512; xx = (180 - (np.arange(w_) + .5) / w_ * 360)[None, :].repeat(h, 0); yy = (90 - (np.arange(h) + .5) / h * 180)[:, None].repeat(w_, 1); a = sky(xx % 360, yy, False); a = np.where(yy[..., None] < 0, a * .25, a); im = bpy.data.images.new('env', w_, h, float_buffer=True); px = np.ones((h, w_, 4), 'f4'); px[..., :3] = (a ** 2.2)[::-1]; im.pixels.foreach_set(px.ravel()); im.update(); t = nt.nodes.new('ShaderNodeTexEnvironment'); t.image = im; nt.links.new(t.outputs[0], b.inputs[0]); b.inputs[1].default_value = 1.25 if PART in ('dawn', 'east') else 4.2


def shoot(path):
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6 if PART != 'jungle' else 0); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 9000; cy = c if hasattr(c, 'panorama_type') else c.cycles; cy.panorama_type = 'EQUIRECTANGULAR'; mid = (A0 + A1) / 2; co.rotation_euler = (rad(90), 0, rad(mid - 90)); half = (A1 - A0) / 2; cy.longitude_min, cy.longitude_max = -rad(half), rad(half); cy.latitude_min, cy.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.cycles.sample_clamp_indirect = 2; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = path; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', 3)); bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    print(PART, W, H, flush=True); bpy.ops.wm.read_factory_settings(use_empty=True); undergrowth() if PART == 'jungle' else valley(); light(); print('built', len(bpy.data.objects), flush=True); p = f'{G}/_dino_{PART}.png'; shoot(p); L = np.asarray(Image.open(p).convert('RGBA'), 'f4') / 255; al = L[..., 3:]; out = heaven_() * (1 - al) + L[..., :3] * al
    Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/dino_{dict(dawn="sky", sun="sun", jungle="jungle", east="east", sune="sune")[PART]}.jpg', quality=95); print(PART, 'done', flush=True)
