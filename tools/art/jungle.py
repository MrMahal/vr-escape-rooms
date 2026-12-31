"""Ruins and greenery shared by the Lost Temple's three rooms."""
from parts import *
from lib import _name_uv, _finish
_LIB = {}
def _load(name, budget):
    """Bring in a Poly Haven set once; each member is parked out of sight and copied when needed."""
    if name in _LIB: return _LIB[name]
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{ASSETS}/models/{name}/{name}.gltf'); new = [o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
    L = {}
    for o in [o for o in new if o.type == 'MESH']:
        M = o.matrix_world.copy(); o.parent = None; o.data.transform(M); o.matrix_world = Matrix(); me = o.data
        while len(me.uv_layers) > 1: me.uv_layers.remove(me.uv_layers[-1])
        if budget and tris(o) > budget: md = o.modifiers.new('d', 'DECIMATE'); md.ratio = budget / tris(o); select([o]); bpy.ops.object.modifier_apply(modifier='d'); me = o.data
        v = [p.co for p in me.vertices]; lo = [min(p[i] for p in v) for i in range(3)]; hi = [max(p[i] for p in v) for i in range(3)]
        me.transform(Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]))); L[o.name.split('.')[0].replace('_LOD0', '')] = me
    for o in new: bpy.data.objects.remove(o)
    _LIB[name] = L; return L
def piece(name, sub, at, rot=(0, 0, 0), scale=1.0, budget=2500, kind='static', sink=0.0):
    """One member of a set, standing on its base at `at`. rot is a z angle or three angles."""
    L = _load(name, budget); me = next((m for k, m in L.items() if k.endswith(sub)), None)
    if me is None: raise KeyError(f'{name}: {sub} not in {list(L)}')
    o = obj(name + sub, me.copy()); o.location = (at[0], at[1], at[2] - sink); r = (0, 0, rot) if not isinstance(rot, tuple) else rot; o.rotation_euler = [rad(v) for v in r]; o.scale = (scale,) * 3 if not isinstance(scale, tuple) else scale
    bpy.context.view_layer.update(); o.data.transform(o.matrix_world); o.matrix_world = Matrix(); _name_uv(o); o['ph'] = 1; o['kind'] = kind; return o
def plants(spots, seed=1):
    """spots: (kind, x, y, size). A few different members each time so nothing looks stamped out."""
    r = random.Random(seed)
    for kind, x, y, s, *z in spots:
        z = z[0] if z else 0; a = r.uniform(0, 360)
        if kind == 'fern':
            for k in range(3): piece('fern_02', 'abcd'[r.randrange(4)], (x + r.uniform(-.12, .12) * s, y + r.uniform(-.12, .12) * s, z), a + k * 120, s * r.uniform(.8, 1.1), 1100, sink=.02)
        elif kind == 'anth': piece('anthurium_botany_01', r.choice(('01_a', '01_b', '01_c')), (x, y, z), a, s, 2600, sink=.02)
        elif kind == 'cala':
            for k in range(2): piece('calathea_orbifolia_01', r.choice(('01_a', '01_b', '01_c')), (x + r.uniform(-.1, .1), y + r.uniform(-.1, .1), z), a + k * 150, s * r.uniform(.9, 1.2), 1500, sink=.02)
        elif kind == 'weed':
            for k in range(3): piece('weed_plant_02', r.choice(('02_a', '02_b', '02_c')), (x + r.uniform(-.15, .15), y + r.uniform(-.15, .15), z), a + k * 100, s * r.uniform(.8, 1.3), 500, sink=.005)
def blocks(name, axis, pos, a0, a1, z, h, d, mat, face, seed=1, wmin=.45, wmax=.85, gap=.006, bevel=.016, skip=(), corner=False):
    """A course of separate cut stones standing proud of a wall, no two quite alike."""
    if corner and axis == 'x': a0 += d * .82; a1 -= d * .82; z += .004; h -= .008      # tuck in under the other two walls' stones, never flush with them
    r = random.Random(seed); a = a0
    while a < a1 - .02:
        w = min(r.uniform(wmin, wmax), a1 - a); w = a1 - a if a1 - a - w < wmin * .5 else w; c = a + w / 2; dd = d * r.uniform(.86, 1.08)
        if not any(s0 < c < s1 for s0, s1 in skip):
            s = (w - gap, dd, h) if axis == 'y' else (dd, w - gap, h); p = (c, pos + face * dd / 2, z + h / 2) if axis == 'y' else (pos + face * dd / 2, c, z + h / 2); box(name, s, p, mat, bevel=bevel, grain=False)
        a += w
def vine(pts, r0, mat, seed=1, wob=.05, taper=.65):
    """A woody creeper following a rough line."""
    rd = random.Random(seed); cu = bpy.data.curves.new('vine', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 2; cu.resolution_u = 5; s = cu.splines.new('NURBS'); P = []
    for a, b in zip(pts, pts[1:]):
        n = max(2, int((Vector(b) - Vector(a)).length / .22))
        for i in range(n): t = i / n; P.append(Vector(a).lerp(Vector(b), t) + Vector([rd.uniform(-wob, wob) for _ in range(3)]))
    P.append(Vector(pts[-1])); s.points.add(len(P) - 1); s.use_endpoint_u = True; s.order_u = 3
    for i, (p, q) in enumerate(zip(s.points, P)): p.co = (*q, 1); p.radius = r0 * (1 - taper * i / len(P)) * rd.uniform(.85, 1.15)
    t = obj('vine_c', cu); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); o = obj('vine', me); return _finish(o, mat, 'static', 0, 'box', 60)
def brazier(name, x, y, stone, iron, coal, h=.82):
    """Stone foot, bronze bowl, coals. The game adds the fire."""
    lathe('bf', [(0, 0), (.20, 0), (.20, .07), (.13, .12), (.10, .30), (.10, h - .24), (.15, h - .16), (.15, h - .12), (0, h - .12)], (x, y, 0), stone, seg=8, smooth=20)
    lathe('bb', [(0, h - .12), (.10, h - .115), (.21, h - .04), (.255, h + .05), (.27, h + .06), (.27, h + .075), (.245, h + .075), (.20, h - .01), (0, h - .02)], (x, y, 0), iron, seg=32); r = random.Random(hash(name) % 99)
    for i in range(11): a = r.uniform(0, 6.28); q = r.uniform(0, .15); o = sphere('co', r.uniform(.035, .055), (x + q * math.cos(a), y + q * math.sin(a), h + .012), coal, seg=8, scale=(1, 1, .7))
    empty(name, (x, y, h + .02))
