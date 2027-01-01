"""Mustang Canyon at sunset, all the way from north round by the west to east, seen from the bank's back porch. Makes gen/west_sky.jpg.

    python westsky.py [pixels per degree] [samples]
Angles go anticlockwise from +x (east), so 180 is due west. The sun is low in the south-west."""
import os, sys, math, random
import numpy as np
import bpy
from mathutils import Vector
from PIL import Image, ImageFilter
A = os.environ['ASSETS']; G = A + '/gen'; T = A + '/tex'; rad = math.radians
A0, A1, E0, E1 = 88, 362, -34, 56; SUN = (215, 9.5); PPD = float(sys.argv[1]) if len(sys.argv) > 1 else 6; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 24; W, H = round((A1 - A0) * PPD), round((E1 - E0) * PPD)


def wave(n, cells, seed, loop=True):
    """A wobbly line of n values from -1 to 1."""
    r = np.random.default_rng(seed); k = r.uniform(-1, 1, cells + (0 if loop else 2)); x = np.arange(n) / n * cells; i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); return k[i % len(k)] * (1 - f) + k[(i + 1) % len(k)] * f


def mat(name, build):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95; build(nt, b)
    # the further away, the more evening haze in front of it
    lp = nt.nodes.new('ShaderNodeLightPath'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'DIVIDE'; mu.inputs[1].default_value = -1500; nt.links.new(lp.outputs['Ray Length'], mu.inputs[0]); ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; nt.links.new(mu.outputs[0], ex.inputs[0]); iv = nt.nodes.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; nt.links.new(ex.outputs[0], iv.inputs[1]); cm = nt.nodes.new('ShaderNodeMath'); cm.operation = 'MULTIPLY'; nt.links.new(iv.outputs[0], cm.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'], cm.inputs[1])
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (1.0, .50, .27, 1); e.inputs[1].default_value = .80; mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(cm.outputs[0], mx.inputs[0]); nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); return m


def tri(nt, name, scale, data=False):
    """A picture laid on from all three sides, so cliffs and flats both look right."""
    g = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeVectorMath'); s.operation = 'SCALE'; s.inputs[3].default_value = 1 / scale; nt.links.new(g.outputs['Position'], s.inputs[0]); i = nt.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f'{T}/{name}', check_existing=True); i.projection = 'BOX'; i.projection_blend = .3; nt.links.new(s.outputs[0], i.inputs[0])
    if data: i.image.colorspace_settings.name = 'Non-Color'
    return i


def strata(nt, b):
    L = nt.links; g = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sp.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .012; L.new(g.outputs['Position'], nz.inputs['Vector']); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 16; L.new(nz.outputs[0], ad.inputs[0]); L.new(sp.outputs[2], ad.inputs[2])
    cv = nt.nodes.new('ShaderNodeCombineXYZ'); L.new(ad.outputs[0], cv.inputs[2]); bn = nt.nodes.new('ShaderNodeTexNoise'); bn.inputs['Scale'].default_value = .115; bn.inputs['Detail'].default_value = 5; bn.inputs['Roughness'].default_value = .62; L.new(cv.outputs[0], bn.inputs['Vector']); rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .30; rp.color_ramp.elements[0].color = (.27, .065, .030, 1); rp.color_ramp.elements[1].position = .72; rp.color_ramp.elements[1].color = (.80, .40, .20, 1)
    for p, c in ((.42, (.52, .165, .070, 1)), (.50, (.72, .285, .125, 1)), (.58, (.40, .110, .048, 1))): e = rp.color_ramp.elements.new(p); e.color = c
    L.new(bn.outputs[0], rp.inputs[0]); im = tri(nt, 'red_sandstone_wall_diff.jpg', 42); hs = nt.nodes.new('ShaderNodeRGBToBW'); L.new(im.outputs[0], hs.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .05; mr.inputs[2].default_value = .42; mr.inputs[3].default_value = .55; mr.inputs[4].default_value = 1.35; L.new(hs.outputs[0], mr.inputs[0]); mx = nt.nodes.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; L.new(rp.outputs[0], mx.inputs[0]); L.new(mr.outputs[0], mx.inputs[3])
    # scree and flat tops are dustier, with a bit of green
    n = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], n.inputs[0]); fl = nt.nodes.new('ShaderNodeMapRange'); fl.inputs[1].default_value = .38; fl.inputs[2].default_value = .80; L.new(n.outputs[2], fl.inputs[0]); gr = nt.nodes.new('ShaderNodeTexNoise'); gr.inputs['Scale'].default_value = .09; gr.inputs['Detail'].default_value = 8; L.new(g.outputs['Position'], gr.inputs['Vector']); gc = nt.nodes.new('ShaderNodeValToRGB'); gc.color_ramp.elements[0].position = .45; gc.color_ramp.elements[0].color = (.58, .245, .115, 1); gc.color_ramp.elements[1].position = .60; gc.color_ramp.elements[1].color = (.225, .205, .085, 1); L.new(gr.outputs[0], gc.inputs[0]); m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; L.new(fl.outputs[0], m2.inputs[0]); L.new(mx.outputs[0], m2.inputs[6]); L.new(gc.outputs[0], m2.inputs[7]); L.new(m2.outputs[2], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = 3.0; L.new(hs.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])


def desert(nt, b):
    L = nt.links; im = tri(nt, 'terrain_red_01_diff.jpg', 6); g = nt.nodes.new('ShaderNodeNewGeometry'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .022; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .62; L.new(g.outputs['Position'], nz.inputs['Vector']); rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .40; rp.color_ramp.elements[0].color = (.66, .300, .145, 1); rp.color_ramp.elements[1].position = .64; rp.color_ramp.elements[1].color = (.335, .265, .105, 1); e = rp.color_ramp.elements.new(.52); e.color = (.74, .385, .19, 1); L.new(nz.outputs[0], rp.inputs[0]); hs = nt.nodes.new('ShaderNodeRGBToBW'); L.new(im.outputs[0], hs.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .05; mr.inputs[2].default_value = .36; mr.inputs[3].default_value = .55; mr.inputs[4].default_value = 1.35; L.new(hs.outputs[0], mr.inputs[0]); mx = nt.nodes.new('ShaderNodeVectorMath'); mx.operation = 'SCALE'; L.new(rp.outputs[0], mx.inputs[0]); L.new(mr.outputs[0], mx.inputs[3]); L.new(mx.outputs[0], b.inputs['Base Color'])


def add(name, v, f, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, q)) for q in v], [], f); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.update()
    return o


FLOOR = -7.0
def mesa(ang, dist, r, h, seed, m, long=1.0, turn=0, cliff=.42, steps=3, N=420, K=64):
    """A flat-topped hill: a skirt of scree, then cliffs in layers with ledges between, grooved by the rain."""
    cx, cy = dist * math.cos(rad(ang)), dist * math.sin(rad(ang)); th = np.arange(N) / N * 2 * np.pi; big = 1 + .24 * wave(N, 7, seed) + .13 * wave(N, 15, seed + 1) + .05 * wave(N, 40, seed + 2); groove = -np.abs(wave(N, 64, seed + 3)) * .055 - np.abs(wave(N, 150, seed + 4)) * .022; rng = np.random.default_rng(seed); ledge = sorted(rng.uniform(cliff + .12, .94, steps)); v = []
    for k in range(K):
        t = k / (K - 1); z = t if t < 1 else 1
        if t < cliff: q = 1.10 + .78 * (1 - t / cliff) ** 1.55; g = .5 * t / cliff; rough = .035 * wave(N, 90, seed + 50 + k // 6) * (1 - t / cliff + .3)
        else: q = 1.10 - .055 * (t - cliff) / (1 - cliff) - .045 * sum(1 / (1 + math.exp(-(t - l) * 130)) for l in ledge); g = 1; rough = .010 * wave(N, 120, seed + 90 + k // 2)
        R = r * q * (big + groove * g + rough); x, y = R * np.cos(th) * long, R * np.sin(th); c, s = math.cos(rad(turn)), math.sin(rad(turn)); zz = FLOOR - 1.5 + (h + 1.5) * z + (h * .018 * wave(N, 30, seed + 7) * max(0, t - .9) * 10); v += list(zip(cx + x * c - y * s, cy + x * s + y * c, zz + 0 * x))
    top = len(v); v.append((cx, cy, FLOOR + h * 1.012)); f = [(k * N + i, k * N + (i + 1) % N, (k + 1) * N + (i + 1) % N, (k + 1) * N + i) for k in range(K - 1) for i in range(N)] + [((K - 1) * N + i, (K - 1) * N + (i + 1) % N, top) for i in range(N)]; return add('mesa', v, f, m)


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); rock, sand = mat('strata', strata), mat('desert', desert); scrub = mat('scrub', lambda nt, b: b.inputs['Base Color'].__setattr__('default_value', (.115, .120, .045, 1)))
    # the valley floor: flat where the horses run, rolling further out
    n = 260; g = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 2.4 * 5200; X, Y = np.meshgrid(g, g); D = np.hypot(X, Y); rng = np.random.default_rng(3); Z = np.zeros_like(X)
    for k in range(26): a = rng.uniform(0, 6.28); q = rng.uniform(.0025, .012); Z += np.sin((X * math.cos(a) + Y * math.sin(a)) * q + rng.uniform(0, 6.28)) * .020 / q / 3
    Z = FLOOR + Z * np.clip((D - 110) / 500, 0, 1) * .55; add('floor', list(zip(X.ravel(), Y.ravel(), Z.ravel())), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sand)
    for a, d, r, h, s, l, t, c in ((147, 430, 96, 128, 11, 1.5, 60, .40), (163, 820, 88, 190, 12, 1.0, 0, .46), (121, 330, 92, 104, 13, 1.7, 25, .38), (100, 420, 120, 120, 14, 1.6, 0, .4), (197, 640, 62, 205, 15, .78, 30, .50), (205.5, 930, 52, 232, 16, .7, 0, .50), (240, 430, 84, 112, 17, 1.2, -30, .40), (253, 660, 120, 150, 18, 1.5, -45, .42), (262, 480, 84, 126, 19, 1.3, 10, .40), (281, 760, 130, 175, 20, 1.4, 0, .42), (303, 520, 90, 120, 21, 1.3, 30, .42), (326, 700, 120, 165, 22, 1.5, 40, .42), (350, 560, 110, 140, 23, 1.2, 0, .40), (181, 2300, 420, 250, 24, 2.2, 90, .5), (170, 3000, 300, 330, 25, 1.4, 90, .5), (219, 2900, 420, 250, 26, 1.8, 120, .5), (238, 3100, 420, 300, 27, 1.7, 150, .5), (152, 2400, 380, 270, 28, 2.0, 60, .5), (270, 2900, 600, 300, 29, 1.6, 0, .5), (310, 2800, 600, 280, 30, 1.6, 30, .5), (188.5, 1500, 46, 250, 31, .8, 0, .55)): mesa(a, d, r, h, s, rock, l, t, c)
    # fallen boulders and sage bushes
    B = random.Random(5); base = []
    for k in range(3):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; w = np.random.default_rng(k); o.data.vertices.foreach_set('co', (np.array([v.co[:] for v in o.data.vertices]) * (1 + w.uniform(-.26, .26, (len(o.data.vertices), 1)))).ravel()); base.append(o.data); bpy.data.objects.remove(o)
    for d in base: d.materials.clear()
    rk, sg = [d.copy() for d in base], [d.copy() for d in base]; [d.materials.append(rock) for d in rk]; [d.materials.append(scrub) for d in sg]
    for i in range(9000):
        a, d = B.uniform(85, 365), 16 + 840 * B.random() ** 1.9; x, y = d * math.cos(rad(a)), d * math.sin(rad(a)); big = B.random() < .07; ring = math.hypot((x + 38) / 17, y / 36)
        if big and d < 90 or .60 < ring < 1.40 and B.random() < .97: continue
        o = bpy.data.objects.new('b', B.choice(rk if big else sg)); q = B.uniform(1.0, 3.8) if big else B.uniform(.14, .62) * (1 if d > 60 else .75); o.scale = (q * B.uniform(.8, 1.4), q, q * B.uniform(.5, .8)); o.rotation_euler[2] = B.uniform(0, 6.3); z = FLOOR + (0 if d < 110 else float(Z[np.abs(g - y).argmin(), np.abs(g - x).argmin()]) - FLOOR); o.location = (x, y, z + q * .15); bpy.context.collection.objects.link(o)
    s = bpy.data.lights.new('sun', 'SUN'); s.energy = 5.6; s.color = (1, .54, .25); s.angle = rad(1.4); so = bpy.data.objects.new('sun', s); bpy.context.collection.objects.link(so); d = Vector((math.cos(rad(SUN[0])) * math.cos(rad(13)), math.sin(rad(SUN[0])) * math.cos(rad(13)), math.sin(rad(13)))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.66, .46, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 9000
    cy = c if hasattr(c, 'panorama_type') else c.cycles; cy.panorama_type = 'EQUIRECTANGULAR'; mid = (A0 + A1) / 2; co.rotation_euler = (rad(90), 0, rad(mid - 90)); half = (A1 - A0) / 2; cy.longitude_min, cy.longitude_max = -rad(half), rad(half); cy.latitude_min, cy.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = f'{G}/_west_land.png'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; bpy.ops.render.render(write_still=True)


def fbm(u, v, seed, oct=6):
    """Cloudy noise over a plane, about 0 to 1."""
    T_ = np.random.default_rng(seed).random((256, 256)).astype('f4'); out = np.zeros_like(u, 'f4'); amp = .5; tot = 0
    for k in range(oct):
        i, j = np.floor(u).astype(int), np.floor(v).astype(int); f, g = (u - i).astype('f4'), (v - j).astype('f4'); f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g); q = lambda a, b: T_[a & 255, b & 255]; out += amp * ((q(i, j) * (1 - f) + q(i + 1, j) * f) * (1 - g) + (q(i, j + 1) * (1 - f) + q(i + 1, j + 1) * f) * g); tot += amp; amp *= .52; u, v = u * 2.03 + 17.3, v * 2.03 + 5.1
    return out / tot


def heaven():
    """A sunset sky with long thin clouds lit from underneath."""
    xx = np.linspace(A1, A0, W)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); a = np.zeros((H, W, 3), 'f4'); stops = [(-40, (.95, .50, .30)), (0, (1.0, .60, .30)), (5, (1.0, .67, .36)), (12, (.99, .68, .45)), (22, (.90, .62, .56)), (34, (.62, .56, .66)), (46, (.36, .46, .63)), (60, (.22, .36, .56))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    ca = np.sin(np.radians(yy)) * math.sin(rad(SUN[1])) + np.cos(np.radians(yy)) * math.cos(rad(SUN[1])) * np.cos(np.radians(xx - SUN[0])); an = np.degrees(np.arccos(np.clip(ca, -1, 1))); a += (np.exp(-(an / 26) ** 1.4) * .34)[..., None] * np.array((1, .78, .34)) + (np.exp(-(an / 7) ** 1.2) * .55)[..., None] * np.array((1, .86, .55)); disc = np.clip((1.25 - an) / .12, 0, 1)[..., None]; a = a * (1 - disc) + disc * np.array((1.0, .97, .80))
    # clouds lie flat overhead like a ceiling, so towards the horizon they close up into long streaks
    hi = np.radians(np.clip(yy, 1.5, 90)); R = np.minimum(1 / np.tan(hi), 14); U, V_ = R * np.cos(np.radians(xx)), R * np.sin(np.radians(xx))
    for seed, fx, fy, cut, amt, lo, top, col, edge in ((3, .55, 1.9, .53, .92, 2, 30, (.60, .33, .40), (1.0, .64, .32)), (11, .8, 3.4, .55, .75, 12, 60, (.62, .44, .55), (1.0, .74, .58))):
        c, s_ = math.cos(.5 + seed), math.sin(.5 + seed); u, v = (U * c - V_ * s_) * fx, (U * s_ + V_ * c) * fy; n = fbm(u, v, seed); d = np.clip((n - cut) * 7, 0, 1) * np.clip((yy - lo) / 6, 0, 1) * np.clip((top - yy) / 14, 0, 1); d = d * d * (3 - 2 * d); thick = np.clip((n - cut) * 4.2, 0, 1); near = np.exp(-(an / 48) ** 1.5); k = np.clip(1 - thick + .40 * near, 0, 1)[..., None]; base = np.array(col) * (1 - k) + np.array(edge) * k + near[..., None] * np.array((.24, .14, .02)); a = a * (1 - (d * amt)[..., None]) + base * (d * amt)[..., None]
    return np.clip(a, 0, 1.15)


if __name__ == '__main__':
    print('sky', W, H, flush=True); scene(); L = np.asarray(Image.open(f'{G}/_west_land.png').convert('RGBA'), 'f4') / 255; al = L[..., 3:]; s = heaven(); out = s * (1 - al) + L[..., :3] * al
    yy = np.linspace(E1, E0, H)[:, None, None]; xx = np.linspace(A1, A0, W)[None, :, None]; glow = np.exp(-((xx - SUN[0]) / 30) ** 2 - ((yy - 3) / 11) ** 2) * .20; out = out + glow * np.array((1, .66, .30)); Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/west_sky.jpg', quality=95); print('sky done', flush=True)
