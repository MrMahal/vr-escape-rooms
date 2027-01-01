"""Shared Blender helpers: geometry, materials, lightmap baking and GLB export.

Blender units are metres, Z is up. Exported GLBs are Y up (three.js).
Every object is one of:
  static  - merged into one mesh, lightmapped
  move    - keeps its own node (doors, drawers), lightmapped where it starts
  dyn     - keeps its own node, lit at runtime (things you hold or turn)
"""
import bpy, bmesh, math, os, random
import numpy as np
from mathutils import Vector, Matrix, Euler

ASSETS = os.environ['ASSETS']
OUT = os.environ['OUT']
FAST = os.environ.get('FAST') == '1'
rad = math.radians
MATS = {}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    w = bpy.data.worlds.new('w'); s.world = w
    return s


def select(objs, active=None):
    for o in [q for q in bpy.context.view_layer.objects.selected if q]: o.select_set(False)      # much quicker than the operator once a room is full
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[0]


# ------------------------------------------------------------- materials
def img(path, data=False):
    i = bpy.data.images.load(path, check_existing=True)
    if data:
        i.colorspace_settings.name = 'Non-Color'
    return i


def _principled(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    return m, nt, b


def tex(name, tile=1.0, tint=None, key=None, rough=None, nor=1.0):
    """Tiling Poly Haven texture. `tile` is metres covered by one repeat."""
    key = key or name + ('' if tint is None else '_t%02x%02x%02x' % tuple(int(c * 255) for c in tint))
    if key in MATS:
        return MATS[key]
    m, nt, b = _principled(key)
    p = f'{ASSETS}/tex/{name}'
    L = nt.links
    d = nt.nodes.new('ShaderNodeTexImage')
    if tint is None:
        d.image = img(p + '_diff.jpg')
    else:
        d.image = tinted(p + '_diff.jpg', tint, key)
    L.new(d.outputs[0], b.inputs['Base Color'])
    if os.path.exists(p + '_arm.jpg') and rough is None:
        a = nt.nodes.new('ShaderNodeTexImage'); a.image = img(p + '_arm.jpg', True)
        s = nt.nodes.new('ShaderNodeSeparateColor'); L.new(a.outputs[0], s.inputs[0])
        L.new(s.outputs[1], b.inputs['Roughness']); L.new(s.outputs[2], b.inputs['Metallic'])
    else:
        b.inputs['Roughness'].default_value = 0.6 if rough is None else rough
    if os.path.exists(p + '_nor.jpg') and nor:
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = img(p + '_nor.jpg', True)
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = nor
        L.new(n.outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal'])
    m['tile'] = tile
    MATS[key] = m
    return m


UNEVEN = ('old_wooden_floor_02', 'dark_planks')


def tinted(path, tint, key):
    """Recolour a texture: keep its light and dark detail, replace its hue."""
    from PIL import Image
    out = f'{ASSETS}/tex/_{key}.jpg'
    a = np.asarray(Image.open(path).convert('RGB'), np.float32) / 255
    g = a.mean(2, keepdims=True); g = g / max(g.mean(), 1e-3)
    if any(q in path for q in UNEVEN):  # darker at one end than the other, so you'd see a line wherever it starts again
        y = np.linspace(-1, 1, g.shape[0]); g = g / np.polyval(np.polyfit(y, g.mean((1, 2)), 1), y)[:, None, None]
    r = np.clip(g ** 1.1 * np.array(tint, np.float32), 0, 1)
    Image.fromarray((r * 255).astype(np.uint8)).save(out, quality=92)
    return img(out)


def flat(name, color, rough=0.5, metal=0.0, emit=None, strength=1.0):
    if name in MATS:
        return MATS[name]
    m, nt, b = _principled(name)
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = strength
    MATS[name] = m
    return m


def picture(name, path, rough=0.7, metal=0.0, emit=0.0):
    """Non-tiling image material, used with 0..1 UVs."""
    if name in MATS:
        return MATS[name]
    m, nt, b = _principled(name)
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img(path)
    nt.links.new(t.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        nt.links.new(t.outputs[0], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = emit
    m['tile'] = 0
    MATS[name] = m
    return m


# -------------------------------------------------------------- geometry
def _finish(o, mat, kind, bevel=0, uv='box', smooth=None):
    if mat:
        o.data.materials.clear(); o.data.materials.append(mat)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
        select([o]); bpy.ops.object.modifier_apply(modifier='b')
        smooth = 35 if smooth is None else smooth
    if smooth is not None:
        o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=rad(smooth))
    o['kind'] = kind
    if uv == 'box':
        box_uv(o)
    return o


def _name_uv(o):
    if not o.data.uv_layers:
        o.data.uv_layers.new(name='UV0')
    o.data.uv_layers[0].name = 'UV0'
    return o.data.uv_layers[0]


def box_uv(o, tile=None):
    """Project world-size UVs along each face's main axis."""
    if o.parent: bpy.context.view_layer.update()      # slow in a full room, and only needed for parts hung on something else
    me = o.data; uv = _name_uv(o); mw = o.matrix_world if o.parent else o.matrix_basis
    if tile is None:
        tile = (o.material_slots[0].material.get('tile', 1) if o.material_slots and o.material_slots[0].material else 1) or 1
    off = random.random() if o.get('jitter') else 0
    swap = o.get('grain')
    nm = mw.to_3x3()
    for p in me.polygons:
        n = nm @ p.normal; a = max(range(3), key=lambda i: abs(n[i]))
        for li in p.loop_indices:
            c = mw @ me.vertices[me.loops[li].vertex_index].co
            u, v = ((c.y, c.z), (c.x, c.z), (c.x, c.y))[a]
            if swap:
                u, v = v, u
            uv.data[li].uv = (u / tile + off, v / tile + off)


def obj(name, me):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    return o


def box(name, size, at, mat, kind='static', bevel=0.004, rot=(0, 0, 0), grain=None, uv='box'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = obj(name, me); o.location = at; o.rotation_euler = [rad(r) for r in rot]
    if grain is None:
        grain = size[2] < max(size[0], size[1])
    o['grain'] = 0 if not grain else 1; o['jitter'] = 1
    return _finish(o, mat, kind, bevel, uv)


def cyl(name, r, h, at, mat, kind='static', seg=24, rot=(0, 0, 0), r2=None, bevel=0, smooth=40):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = obj(name, me); o.location = at; o.rotation_euler = [rad(x) for x in rot]
    return _finish(o, mat, kind, bevel, 'box', smooth)


def lathe(name, prof, at, mat, kind='static', seg=32, rot=(0, 0, 0), smooth=40):
    """Spin a list of (radius, height) points around Z."""
    bm = bmesh.new(); rings = []
    for r, z in prof:
        if r < 1e-5:
            rings.append([bm.verts.new((0, 0, z))] * seg)
        else:
            rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            f = []
            for v in (a[i], a[j], b[j], b[i]):
                if v not in f:
                    f.append(v)
            if len(f) > 2:
                bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = obj(name, me); o.location = at; o.rotation_euler = [rad(x) for x in rot]
    return _finish(o, mat, kind, 0, 'box', smooth)


def sphere(name, r, at, mat, kind='static', seg=24, scale=(1, 1, 1)):
    n = seg // 2
    o = lathe(name, [(r * math.sin(math.pi * i / n), -r * math.cos(math.pi * i / n)) for i in range(n + 1)], at, mat, kind, seg, smooth=80)
    o.scale = scale
    return o


def extrude(name, outline, depth, at, mat, kind='static', rot=(0, 0, 0), holes=(), bevel=0, smooth=30):
    """Extrude a 2D outline (with holes) along Z, centred on z=0."""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'
    cu.extrude = depth / 2; cu.bevel_depth = bevel; cu.bevel_resolution = 1
    for pts in (outline, *holes):
        s = cu.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, pts):
            p.co = (q[0], q[1], 0, 1)
    t = obj(name + '_c', cu); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(t)
    bm = bmesh.new(); bm.from_mesh(me)           # holes are bridged with zero-width faces; drop them or they show as hairlines
    bad = [f for f in bm.faces if f.calc_area() / max(e.calc_length() for e in f.edges) < 5e-5]
    bmesh.ops.delete(bm, geom=bad, context='FACES_ONLY'); bm.to_mesh(me); bm.free()
    o = obj(name, me); o.location = at; o.rotation_euler = [rad(x) for x in rot]
    return _finish(o, mat, kind, 0, 'box', smooth)


def circle(r, n=32, cx=0, cy=0, a0=0):
    return [(cx + r * math.cos(a0 + 2 * math.pi * i / n), cy + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]


def gear(name, teeth, module, thick, at, mat, kind='dyn', rot=(0, 0, 0), spokes=5, bore=0.012, phase=0.0):
    """Meshing spur gear. Pitch radius = teeth * module / 2."""
    rp = teeth * module / 2; ro = rp + module * 0.9; ri = rp - module * 1.1
    pts = []
    for i in range(teeth):
        a = 2 * math.pi * (i + phase) / teeth; w = 2 * math.pi / teeth
        for r, t in ((ri, -.30), (ro, -.14), (ro, .14), (ri, .30)):
            pts.append((r * math.cos(a + w * t), r * math.sin(a + w * t)))
    holes = [circle(bore, 16)]
    rim = ri * 0.80; hub = max(bore * 2.4, ri * 0.24)
    if spokes and rim - hub > 0.012:
        for s in range(spokes):
            a0 = 2 * math.pi * s / spokes; gap = 0.20
            sw = 2 * math.pi / spokes
            n = 8; h = []
            for k in range(n + 1):
                a = a0 + sw * (gap / 2 + (1 - gap) * k / n); h.append((rim * math.cos(a), rim * math.sin(a)))
            for k in range(n, -1, -1):
                g2 = min(0.75, gap * rim / hub * 0.62)
                a = a0 + sw * (g2 / 2 + (1 - g2) * k / n); h.append((hub * math.cos(a), hub * math.sin(a)))
            holes.append(h)
    return extrude(name, pts, thick, at, mat, kind, rot, holes, bevel=min(0.0012, module * .12))


def plane(name, w, h, at, mat, kind='static', rot=(0, 0, 0), uv=(0, 0, 1, 1)):
    """Rectangle in local XZ facing -Y, with picture UVs."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    l = me.uv_layers.new(name='UV0')
    for i, c in enumerate(((uv[0], uv[1]), (uv[2], uv[1]), (uv[2], uv[3]), (uv[0], uv[3]))):
        l.data[i].uv = c
    o = obj(name, me); o.location = at; o.rotation_euler = [rad(x) for x in rot]
    return _finish(o, mat, kind, 0, None)


def join(name, objs, kind=None, origin=None):
    objs = [o for o in objs if o]
    k = kind or objs[0]['kind']
    for o in objs:
        _name_uv(o)
    select(objs); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    if len(objs) > 1:
        bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    if o.name != name:
        claim(name)
    o.name = name; o['kind'] = k
    if origin is not None:
        set_origin(o, origin)
    bpy.context.view_layer.update(); return o


def set_origin(o, p):
    bpy.context.view_layer.update()
    d = o.matrix_world.inverted() @ Vector(p)
    o.data.transform(Matrix.Translation(-d)); o.location = p


def tris(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)


def model(name, at=(0, 0, 0), rot=0, scale=1.0, kind='static', budget=None, parts=None, drop=(), prefix=None, tilt=(0, 0)):
    """Import a Poly Haven model. `parts` maps a substring of an object's name
    to a node kind; matched parts stay separate, everything else is joined."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f'{ASSETS}/models/{name}/{name}.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    M = Matrix.Translation(at) @ Euler((rad(tilt[0]), rad(tilt[1]), rad(rot))).to_matrix().to_4x4() @ Matrix.Scale(scale, 4)
    bpy.context.view_layer.update()
    ms = [o for o in new if o.type == 'MESH']
    world = {o: M @ o.matrix_world for o in ms}
    for o in ms:
        o.parent = None; o.matrix_world = world[o]
    for o in new:
        if o.type != 'MESH':
            bpy.data.objects.remove(o)
    keep = []
    for o in ms:
        if any(d in o.name for d in drop):
            bpy.data.objects.remove(o); continue
        while len(o.data.uv_layers) > 1:
            o.data.uv_layers.remove(o.data.uv_layers[-1])
        if o.data.shape_keys:
            o.shape_key_clear()
        _name_uv(o); o['ph'] = 1; keep.append(o)
    total = sum(tris(o) for o in keep)
    if budget and total > budget:
        for o in keep:
            if tris(o) < 60:
                continue
            md = o.modifiers.new('d', 'DECIMATE'); md.ratio = budget / total
            select([o]); bpy.ops.object.modifier_apply(modifier='d')
    out = {}; rest = []
    for o in keep:
        hit = next((k for k in (parts or {}) if k in o.name), None)
        if hit:
            o['kind'] = parts[hit]; o.name = (prefix or name) + '_' + hit; out[hit] = o
        else:
            rest.append(o)
    if rest:
        for o in rest:
            o['kind'] = kind
        r = join(prefix or name, rest, kind); r['ph'] = 1; out['main'] = r
    return out


def art_frame(o, path, name, match=('artwork', 'glass', 'canvas')):
    """Swap whatever sits inside a picture frame for our own art, fitted to the same opening."""
    bpy.context.view_layer.update(); me = o.data; ids = [i for i, s in enumerate(o.material_slots) if s.material and any(m in s.material.name for m in match)]
    vs = [o.matrix_world @ me.vertices[v].co for p in me.polygons if p.material_index in ids for v in p.vertices]
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in ids], context='FACES'); bm.to_mesh(me); bm.free()
    lo = Vector([min(v[i] for v in vs) for i in range(3)]); hi = Vector([max(v[i] for v in vs) for i in range(3)]); c = (lo + hi) / 2
    n = 1 if c.y < 0 else -1                 # which way the picture faces
    p = plane('art_' + name, hi.x - lo.x, hi.z - lo.z, (c.x, c.y + n * .002, c.z), picture('art_' + name, path, .8), rot=(0, 0, 180 if n > 0 else 0)); print('art', name, tuple(lo), tuple(hi)); return p


# --------------------------------------------------------------- lights
def lamp(kind, at, color, power, size=0.1, rot=(0, 0, 0), size_y=None, angle=None):
    l = bpy.data.lights.new('l', kind); l.color = color; l.energy = power
    if kind == 'AREA':
        l.size = size
        if size_y:
            l.shape = 'RECTANGLE'; l.size_y = size_y
    elif kind == 'SUN':
        l.angle = rad(angle or 1)
    else:
        l.shadow_soft_size = size
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o)
    o.location = at; o.rotation_euler = [rad(r) for r in rot]
    return o


def aim(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()
    return o


# ---------------------------------------------------------------- baking
def inside_out(objs):
    """Names of closed shapes whose faces point inwards. They look fine in Blender but bake black and vanish from the front in the game."""
    bad = {}
    for o in objs:
        me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles)
        if not n: continue
        co = np.empty(len(me.vertices) * 3, np.float64); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); t = np.empty(n * 3, np.int64); me.loop_triangles.foreach_get('vertices', t)
        _, ix = np.unique(np.round(co, 5), axis=0, return_inverse=True); ix = ix.reshape(-1); t3 = t.reshape(-1, 3); w = ix[t3]; ok = (w[:, 0] != w[:, 1]) & (w[:, 1] != w[:, 2]) & (w[:, 0] != w[:, 2]); w = w[ok]; c = co[t3[ok]]
        if not len(w): continue
        m = int(ix.max()) + 1; lab = np.arange(m)
        while True:                          # which bits hang together
            lo = lab[w].min(1); new = lab.copy(); np.minimum.at(new, w.ravel(), np.repeat(lo, 3)); new = new[new]
            if (new == lab).all(): break
            lab = new
        comp = lab[w[:, 0]]; e = np.concatenate([w[:, (0, 1)], w[:, (1, 2)], w[:, (2, 0)]]); ec = np.tile(comp, 3); key = e.min(1) * m + e.max(1); sign = np.where(e[:, 0] < e[:, 1], 1, -1)
        u, inv, cnt = np.unique(key, return_inverse=True, return_counts=True); inv = inv.reshape(-1); tot = np.bincount(inv, sign); open_ = (cnt != 2) | (tot != 0); leaky = np.zeros(m, bool); leaky[ec[open_[inv]]] = True
        mid = np.zeros((m, 3)); num = np.bincount(comp, minlength=m).astype(float); [np.add.at(mid[:, k], comp, c[:, :, k].mean(1)) for k in range(3)]; mid /= np.maximum(num, 1)[:, None]; d = c - mid[comp][:, None]
        vol = np.bincount(comp, np.einsum('ij,ij->i', d[:, 0], np.cross(d[:, 1], d[:, 2])) / 6, minlength=m); neg = (vol < -1e-9) & ~leaky & (num > 0)
        if o.matrix_world.determinant() < 0: neg = (vol > 1e-9) & ~leaky & (num > 0)
        if neg.any(): k = o.name.split('.')[0]; bad[k] = bad.get(k, 0) + int(neg.sum())
    return bad


def finish_room(name, res=2048, samples=192, lm_max=6.0, density=None, far=None):
    """Merge statics, unwrap, bake, denoise, then write <name>.glb and <name>_lm.png. far(x, y, z) says how much of its fair share of the light map something there should get, for big things a long way off."""
    bpy.context.view_layer.update()
    meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    for o in meshes:
        for i, slot in enumerate(o.material_slots):
            if slot.material is None:
                slot.material = flat('default', (.5, .5, .5))
    baked = [o for o in meshes if o.get('kind') in ('static', 'move') and not o.get('nobake')]; bad = inside_out(meshes)
    if bad: print(name, 'INSIDE OUT:', bad, flush=True)
    # lightmap unwrap: Poly Haven props keep their own unique layout, ours get projected
    ours = [o for o in baked if not o.get('ph')]; props = [o for o in baked if o.get('ph')]
    for o in baked:
        _name_uv(o)
        l = o.data.uv_layers.new(name='LM'); o.data.uv_layers.active = l
    if ours:
        select(ours); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.smart_project(angle_limit=rad(60), island_margin=0.0, scale_to_bounds=False, correct_aspect=False)
        bpy.ops.object.mode_set(mode='OBJECT')
        for o in ours:      # a piece can bring its own layout, in metres, in a layer called OWN: a big round trunk comes out in one go, with no joins showing
            if 'OWN' in o.data.uv_layers: q = np.empty(len(o.data.loops) * 2, np.float32); o.data.uv_layers['OWN'].data.foreach_get('uv', q); o.data.uv_layers['LM'].data.foreach_set('uv', q * .01); o.data.uv_layers.remove(o.data.uv_layers['OWN'])
    statics = [o for o in baked if o['kind'] == 'static']; movers = [o for o in baked if o['kind'] == 'move']
    st = join('static', statics, 'static') if statics else None
    baked = ([st] if st else []) + movers
    for o in baked:
        o.data.uv_layers.active = o.data.uv_layers['LM']
    select(baked); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.average_islands_scale()
    if far:
        bpy.ops.object.mode_set(mode='OBJECT')
        for o in baked:
            me = o.data; n = len(me.polygons); c = np.empty(n * 3, np.float32); me.polygons.foreach_get('center', c); c = np.c_[c.reshape(-1, 3), np.ones(n)] @ np.array(o.matrix_world).T; s = np.asarray(far(c[:, 0], c[:, 1], c[:, 2]), np.float32) * np.ones(n, np.float32); tot = np.empty(n, np.int32); me.polygons.foreach_get('loop_total', tot); l = me.uv_layers['LM'].data; uv = np.empty(len(l) * 2, np.float32); l.foreach_get('uv', uv); uv = uv.reshape(-1, 2) * np.repeat(s, tot)[:, None]; l.foreach_set('uv', uv.ravel())
        select(baked); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.pack_islands(shape_method='AABB', rotate=True, margin_method='ADD', margin=1.5 / res)
    bpy.ops.object.mode_set(mode='OBJECT')
    full = 0                               # how much of the light map is in use: under about half means some island has come out the wrong shape
    for o in baked:
        uv = np.empty(len(o.data.loops) * 2, np.float32); o.data.uv_layers['LM'].data.foreach_get('uv', uv); o.data.calc_loop_triangles(); t = np.empty(len(o.data.loop_triangles) * 3, np.int32); o.data.loop_triangles.foreach_get('loops', t); q = uv.reshape(-1, 2)[t].reshape(-1, 3, 2); full += float(np.abs((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 1, 1] - q[:, 0, 1]) * (q[:, 2, 0] - q[:, 0, 0])).sum() / 2)
    print(name, f'light map {full * 100:.0f}% used', flush=True)
    print(name, 'static tris', tris(st) if st else 0, 'move', sum(tris(o) for o in movers), 'mats', len(st.material_slots) if st else 0, flush=True)

    if os.environ.get('DRY'): return       # just checking that the room builds
    image = bpy.data.images.new('LMIMG', res, res, float_buffer=True, alpha=True)
    image.colorspace_settings.name = 'Non-Color'
    image.generated_color = (0, 0, 0, 0)
    done = set(); tmp = []
    for o in baked:
        for s in o.material_slots:
            m = s.material
            if m.name in done:
                continue
            done.add(m.name); nt = m.node_tree
            n = nt.nodes.new('ShaderNodeTexImage'); n.image = image
            u = nt.nodes.new('ShaderNodeUVMap'); u.uv_map = 'LM'; nt.links.new(u.outputs[0], n.inputs[0])
            for t in nt.nodes:       # surface textures must keep using UV0
                if t.type in ('TEX_IMAGE', 'NORMAL_MAP') and t is not n:
                    if t.type == 'NORMAL_MAP':
                        t.uv_map = 'UV0'
                    elif not t.inputs[0].is_linked:
                        v = nt.nodes.new('ShaderNodeUVMap'); v.uv_map = 'UV0'; nt.links.new(v.outputs[0], t.inputs[0]); tmp.append((nt, v))
            for t in nt.nodes:
                t.select = False
            n.select = True; nt.nodes.active = n; tmp += [(nt, n), (nt, u)]
    sc = bpy.context.scene
    sc.cycles.samples = 12 if FAST else min(samples, int(os.environ.get('SAMPLES', 96)))
    sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 5
    sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
    sc.cycles.sample_clamp_indirect = 8
    b = sc.render.bake; b.use_pass_direct = True; b.use_pass_indirect = True; b.use_pass_color = False
    b.margin = 0; b.use_clear = True
    for o in meshes_alive():
        if o.get('kind') == 'dyn' or o.get('nobake') == 1:
            o.hide_render = True
    metal = []                                    # metals have no diffuse, so they'd bake black: bake them as if painted
    for mname in done:
        nt = bpy.data.materials[mname].node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b:
            i = b.inputs['Metallic']; metal.append((nt, i, i.default_value, i.links[0].from_socket if i.is_linked else None))
            if i.is_linked: nt.links.remove(i.links[0])
            i.default_value = 0
    panes = []                                    # glass would bake as a solid shutter over clock faces and lamps: let light through
    for mname in done:
        if 'glass' in mname.lower() or 'lense' in mname.lower():
            nt = bpy.data.materials[mname].node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output); was = out.inputs[0].links[0].from_socket
            t = nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(t.outputs[0], out.inputs[0]); panes.append((nt, t, out, was))
    ghosts = [o for o in baked if o.get('ghost')]
    for o in ghosts:                              # big doors must not leave their shadow burnt into the wall
        o.visible_diffuse = o.visible_shadow = o.visible_glossy = False
    # Light everything twice, doors shut and doors open, and keep the brighter of the two for each spot.
    # Otherwise the floor under a sliding bookcase, or the inside of a drawer, would be black once it moved.
    def shot():
        select(baked); bpy.ops.object.bake(type='DIFFUSE')
        a = np.empty(res * res * 4, np.float32); image.pixels.foreach_get(a); return a.reshape(res, res, 4)
    px = shot(); shut = {o: o.matrix_world.copy() for o in movers}; moved = {}
    for o in movers:
        if o.get('open_loc') or o.get('open_rot'):
            r = Euler([rad(v) for v in (o.get('open_rot') or (0, 0, 0))]).to_matrix().to_4x4()
            moved[o.name] = Matrix.Translation(o.get('open_loc') or (0, 0, 0)) @ shut[o] @ r @ shut[o].inverted()
    if moved:
        for o in movers:
            d = moved.get(o.name) or moved.get(o.get('with', ''))
            if d: o.matrix_world = d @ shut[o]
        bpy.context.view_layer.update(); p2 = shot(); px = np.maximum(px, p2)
        for o in movers: o.matrix_world = shut[o]
        bpy.context.view_layer.update()
    for nt, t, out, was in panes:
        nt.links.new(was, out.inputs[0]); nt.nodes.remove(t)
    for nt, i, v, l in metal:
        i.default_value = v
        if l: nt.links.new(l, i)
    write_lightmap(name, px, lm_max)
    for nt, n in tmp:
        nt.nodes.remove(n)
    for o in baked:
        o.data.uv_layers.active = o.data.uv_layers['UV0']; o.data.uv_layers['UV0'].active_render = True
        o['lm'] = 1
    for o in meshes_alive():
        o.hide_render = False
        if o.get('nobake') == 2:
            bpy.data.objects.remove(o)
    export(name)


def meshes_alive():
    return [o for o in bpy.data.objects if o.type == 'MESH']


def write_lightmap(name, px, lm_max):
    from PIL import Image
    import pyoidn
    mask = px[..., 3] > 0.5; c = np.maximum(px[..., :3], 0).copy()
    for _ in range(10):                          # fill gutters so edges never bleed dark
        if mask.all():
            break
        acc = np.zeros_like(c); cnt = np.zeros(mask.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                m2 = np.roll(mask, (dy, dx), (0, 1)); acc += np.roll(c, (dy, dx), (0, 1)) * m2[..., None]; cnt += m2
        f = (~mask) & (cnt > 0); c[f] = acc[f] / cnt[f][:, None]; mask |= f
    c = pyoidn.denoise(c.astype(np.float32).copy(), hdr=True, filter_type='RTLightmap')
    e = np.sqrt(np.clip(c / lm_max, 0, 1))       # gamma 2, decoded in the shader
    a = (np.flipud(e) * 255 + 0.5).astype(np.uint8)
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray(a).save(f'{OUT}/{name}_lm.png')
    print(name, 'lightmap mean', c[px[..., 3] > .5].mean(0), 'p99', np.percentile(c, 99), flush=True)


def claim(name):
    """Blender quietly renames clashes to name.001, so move any earlier object out of the way."""
    o = bpy.data.objects.get(name)
    if o:
        o.name = name + '_part'


def empty(name, at, rot=(0, 0, 0), **props):
    claim(name)
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o)
    o.location = at; o.rotation_euler = [rad(r) for r in rot]
    for k, v in props.items():
        o[k] = v
    return o


def export(name):
    for l in [o for o in bpy.data.objects if o.type == 'LIGHT']:
        bpy.data.objects.remove(l)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', export_format='GLB', export_extras=True, export_yup=True,
                              export_apply=False, export_animations=False, export_image_format='AUTO', export_tangents=False,
                              **(dict(export_vertex_color='ACTIVE') if any(o.get('tinted') for o in bpy.data.objects) else {}))
    print(name, 'glb MB', os.path.getsize(f'{OUT}/{name}.glb') / 1e6, flush=True)
