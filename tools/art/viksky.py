"""A frozen fjord under the northern lights, from north round by the west to south, seen from the boathouse doors. Makes gen/vik_sky.jpg.

    python viksky.py [pixels per degree] [samples]
Angles go anticlockwise from +x (east), so 180 is due west, straight down the fjord."""
import os, sys, math, random
import numpy as np
import bpy
from mathutils import Vector
from PIL import Image, ImageFilter
from westsky import tri, add, fbm
A = os.environ['ASSETS']; G = A + '/gen'; rad = math.radians
FOOT = 'foot' in sys.argv      # the piece of ice straight below, for the floor outside the boathouse
A0, A1, E0, E1 = (78, 282, -89, -35) if FOOT else (78, 282, -36, 62); PPD = float(sys.argv[1]) if len(sys.argv) > 1 else 6; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 24; W, H = round((A1 - A0) * PPD), round((E1 - E0) * PPD); SEA = -1.0


def soft(a, s):
    """Blur a float picture: three box blurs, which is as good as a proper one."""
    r = max(1, round(s)); a = a.astype('f8')
    for ax in (0, 1):
        for _ in range(3): p = [(0, 0)] * a.ndim; p[ax] = (r + 1, r); c = np.cumsum(np.pad(a, p, 'edge'), ax); n = c.shape[ax]; a = (np.take(c, range(2 * r + 1, n), ax) - np.take(c, range(0, n - 2 * r - 1), ax)) / (2 * r + 1)
    return a.astype('f4')


def lights(w, h, az0, az1, el0, el1, stars=True):
    """The sky itself: stars, and curtains of light that fold back on themselves, brighter where they double up."""
    yy = np.linspace(el1, el0, h)[:, None]; out = np.zeros((h, w, 3), 'f4'); t = np.clip(yy / 60, 0, 1); out += (1 - t)[..., None] * np.array((.050, .120, .165)) + t[..., None] * np.array((.012, .022, .062)); xx = np.linspace(az1, az0, w)[None, :]
    if stars:
        r = np.random.default_rng(5); n = int(w * h / 900); s = np.zeros((h, w), 'f4'); y = (r.random(n) ** .8 * h * .98).astype(int); x = r.integers(0, w, n); b = r.random(n) ** 7 * 1.6 + .10; s[y, x] = np.maximum(s[y, x], b); g = s + .35 * np.roll(s, 1, 0) + .35 * np.roll(s, 1, 1) + .18 * np.roll(s, -1, 0) + .18 * np.roll(s, -1, 1); out += g[..., None] * np.array((.92, .97, 1.0)) * np.clip((yy - 1) / 8, 0, 1)[..., None]
    lo = np.array((.10, 1.0, .46)); mid = np.array((.06, .72, .62)); hi = np.array((.62, .22, .86))
    for seed, amt, base, tall, a, b, sway, fold in ((1, 1.0, 17, 26, 84, 276, 15, 5.5), (2, .62, 31, 22, 120, 262, 20, 4.0), (3, .50, 9, 13, 138, 214, 8, 3.2)):
        r = np.random.default_rng(seed); N = int(w * 7); q = np.linspace(0, 1, N); P = lambda f, k: sum(r.normal() / (1 + j * .55) * np.sin(6.28 * f * (1 + j * .83) * q + r.uniform(0, 6.28)) for j in range(k)); az = a + (b - a) * q + fold * P(4.2, 5); el = base + sway * .42 * P(.9, 4) + fold * .22 * P(5.5, 3); L = tall * (1 + .36 * P(2.3, 4)).clip(.35, 2.2); I = (1 + .75 * P(1.6, 4)).clip(.06, 2.6) * np.clip(q / .06, 0, 1) * np.clip((1 - q) / .06, 0, 1); fine = np.convolve(r.random(N + 60), np.ones(9) / 9, 'same')[:N]; fine = (fine - fine.mean()) / fine.std(); I = I * (1 + .30 * fine).clip(.15, 2)
        col = ((az1 - az) / (az1 - az0) * w).astype(int); ok = (col >= 0) & (col < w); bins = np.zeros((h, w, 3), 'f4'); ys = yy[:, 0]
        for i in np.nonzero(ok)[0]:
            u = (ys - el[i]) / L[i]; m = (u > -.10) & (u < 2.4); v = u[m]; k = np.where(v < 0, (1 + v / .10) ** 2, np.exp(-v * 1.9)) * I[i]; p = np.clip(v * 1.15, 0, 1)[:, None]; c = np.where(p < .45, lo + (mid - lo) * p / .45, mid + (hi - mid) * (p - .45) / .55); bins[m, col[i]] += k[:, None] * c
        s = w / 1200; im = soft(bins, .8 * s); halo = soft(bins, 10 * s); im = im / (1 + .030 * im.max(-1, keepdims=True)); out += amt * (im * .046 + halo * .055) * np.clip((yy + 1) / 6, 0, 1)[..., None]
    return out


def snow(nt, b):
    L = nt.links; g = nt.nodes.new('ShaderNodeNewGeometry'); n = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], n.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .018; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .66; L.new(g.outputs['Position'], nz.inputs['Vector']); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .46; L.new(nz.outputs[0], ad.inputs[0]); L.new(n.outputs[2], ad.inputs[2]); rp = nt.nodes.new('ShaderNodeMapRange'); rp.inputs[1].default_value = .80; rp.inputs[2].default_value = .95; L.new(ad.outputs[0], rp.inputs[0])
    im = tri(nt, 'rock_wall_08_diff.jpg', 60); hs = nt.nodes.new('ShaderNodeRGBToBW'); L.new(im.outputs[0], hs.inputs[0]); rk = nt.nodes.new('ShaderNodeVectorMath'); rk.operation = 'SCALE'; rk.inputs[0].default_value = (.30, .33, .40); L.new(hs.outputs[0], rk.inputs[3]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(rp.outputs[0], mx.inputs[0]); L.new(rk.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.80, .86, .94, 1); L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .9


def icy(nt, b):
    """Broken plates of snowy ice on black water. Closer to the shore they're packed tight, except down the middle where the channel runs."""
    L = nt.links; g = nt.nodes.new('ShaderNodeNewGeometry'); wob = nt.nodes.new('ShaderNodeTexNoise'); wob.inputs['Scale'].default_value = .06; wob.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], wob.inputs['Vector']); sc = nt.nodes.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'; sc.inputs[3].default_value = 5; L.new(wob.outputs['Color'], sc.inputs[0]); ps = nt.nodes.new('ShaderNodeVectorMath'); ps.operation = 'ADD'; L.new(g.outputs['Position'], ps.inputs[0]); L.new(sc.outputs[0], ps.inputs[1]); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .115; L.new(ps.outputs[0], vo.inputs['Vector'])
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'gap'; sub = nt.nodes.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'; L.new(vo.outputs[0], sub.inputs[0]); L.new(at.outputs['Fac'], sub.inputs[1]); k = nt.nodes.new('ShaderNodeMapRange'); k.inputs[1].default_value = 0; k.inputs[2].default_value = .018; L.new(sub.outputs[0], k.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 8; L.new(g.outputs['Position'], nz.inputs['Vector']); cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .36; cr.color_ramp.elements[0].color = (.42, .60, .74, 1); cr.color_ramp.elements[1].position = .58; cr.color_ramp.elements[1].color = (.78, .86, .93, 1); L.new(nz.outputs[0], cr.inputs[0]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(k.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.004, .012, .022, 1); L.new(cr.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
    ro = nt.nodes.new('ShaderNodeMapRange'); ro.inputs[3].default_value = .07; ro.inputs[4].default_value = .62; L.new(k.outputs[0], ro.inputs[0]); L.new(ro.outputs[0], b.inputs['Roughness']); bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .35; hh = nt.nodes.new('ShaderNodeMath'); hh.operation = 'MULTIPLY_ADD'; hh.inputs[1].default_value = .35; L.new(nz.outputs[0], hh.inputs[0]); L.new(k.outputs[0], hh.inputs[2]); L.new(hh.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])


def mat(name, build, haze=(.045, .135, .165), far=5200):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; build(nt, b); L = nt.links; lp = nt.nodes.new('ShaderNodeLightPath'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'DIVIDE'; mu.inputs[1].default_value = -far; L.new(lp.outputs['Ray Length'], mu.inputs[0]); ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; L.new(mu.outputs[0], ex.inputs[0]); iv = nt.nodes.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L.new(ex.outputs[0], iv.inputs[1]); cm = nt.nodes.new('ShaderNodeMath'); cm.operation = 'MULTIPLY'; L.new(iv.outputs[0], cm.inputs[0]); L.new(lp.outputs['Is Camera Ray'], cm.inputs[1]); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*haze, 1); e.inputs[1].default_value = 1; mx = nt.nodes.new('ShaderNodeMixShader'); L.new(cm.outputs[0], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); return m


def ridged(u, v, seed, oct=7):
    out = np.zeros_like(u, 'f4'); amp = .5; w = np.ones_like(out); tot = 0
    for k in range(oct): n = 1 - np.abs(fbm(u, v, seed + k * 7, 1) * 2 - 1); n = n * n; out += n * amp * w; w = np.clip(n * 1.6, 0, 1); tot += amp; amp *= .5; u, v = u * 2.07 + 3.1, v * 2.07 + 7.7
    return out / tot


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); S, I = mat('snow', snow), mat('ice', icy)
    # the land: finer close by, coarser far off
    na, nr = 1500, 760; az = np.radians(np.linspace(62, 298, na)); R = np.geomspace(40, 11000, nr); AZ, RR = np.meshgrid(az, R); X, Y = RR * np.cos(AZ), RR * np.sin(AZ); s = -X; mid = 260 * np.sin(s / 2300) * np.clip(s / 1500, 0, 1); half = 150 + 60 * np.sin(s / 900 + 1) + .035 * np.clip(s, 0, 6000) + 40 * (fbm(X / 260, Y / 260, 9, 4) - .5) * 2; d = np.abs(Y - mid) - half; end = np.clip((s - 6400) / 1900, 0, 1); d = np.maximum(d, end * 1500 - 300 * (1 - end) * (end > 0)); back = np.clip(-s / 420, 0, 1); d = d * (1 - back) + np.maximum(d, RR - 190) * back; d = d + 45 * back; d = np.where((s < 0) & (RR < 260), -1, d)
    peak = 300 + 980 * ridged(X / 2600 + 4, Y / 2600 + 9, 21); rise = np.clip(d / 1150, 0, 1); rise = .55 * rise ** .8 + .45 * rise ** 1.7; small = (ridged(X / 420, Y / 420, 50, 5) - .4) * 150 * np.clip(d / 260, 0, 1); Z = SEA + np.where(d > 0, 2 + rise * peak * 1.25 + small, -6); add('land', np.stack([X, Y, Z], -1).reshape(-1, 3), [(j * na + i, j * na + i + 1, (j + 1) * na + i + 1, (j + 1) * na + i) for j in range(nr - 1) for i in range(na - 1)], S)
    n = 420; g = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 3 * 9000; X, Y = np.meshgrid(g, g); o = add('ice', np.stack([X, Y, np.full_like(X, SEA)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], I); D = np.hypot(X, Y); gap = .012 + .20 * np.clip((D - 150) / 900, 0, 1) ** .8; lane = np.clip(1 - np.abs(Y - 7 * np.sin(-X / 24) * np.clip(-X / 60, 0, 1)) / np.interp(-X, [0, 30, 200, 900], [4.5, 5.5, 14, 90]), 0, 1) * (X < 4); gap = np.maximum(gap, lane * .9); at = o.data.attributes.new('gap', 'FLOAT', 'POINT'); at.data.foreach_set('value', gap.ravel().astype('f4'))
    # spruces along the near shore, each with snow on it
    B = random.Random(4); fir, cap = mat('fir', lambda nt, b: b.inputs['Base Color'].__setattr__('default_value', (.020, .045, .038, 1))), mat('cap', lambda nt, b: b.inputs['Base Color'].__setattr__('default_value', (.66, .76, .84, 1))); base = []
    for k in range(3):
        v, f, mi = [], [], []; n = 11
        for j in range(7):
            z0, z1, r0 = .06 + j * .13, .30 + j * .122, .235 * (1 - j / 7.6); b0 = len(v); v += [(r0 * (1 + B.uniform(-.25, .25)) * math.cos(i * 6.283 / n), r0 * (1 + B.uniform(-.25, .25)) * math.sin(i * 6.283 / n), z0 + B.uniform(-.02, .02)) for i in range(n)] + [(0, 0, z1)]; f += [(b0 + i, b0 + (i + 1) % n, b0 + n) for i in range(n)]; mi += [1 if B.random() < .38 else 0 for _ in range(n)]
        me = bpy.data.meshes.new('fir'); me.from_pydata(v, [], f); me.materials.append(fir); me.materials.append(cap); me.polygons.foreach_set('material_index', mi); base.append(me)
    r = np.random.default_rng(2)
    for _ in range(5200):
        a, q = r.uniform(74, 286), 150 + 1500 * r.random() ** 1.5; ia, ir = int((a - 62) / 236 * (na - 1)), int(np.searchsorted(R, q)); z = Z[ir, ia]
        if z < SEA + 3 or z > 330 or r.random() < z / 420: continue
        o = bpy.data.objects.new('fir', base[r.integers(3)]); h_ = r.uniform(9, 19); o.scale = (h_, h_, h_); o.rotation_euler[2] = r.uniform(0, 6.3); o.location = (q * math.cos(rad(a)), q * math.sin(rad(a)), z - .8); bpy.context.collection.objects.link(o)
    s = bpy.data.lights.new('moon', 'SUN'); s.energy = .62; s.color = (.66, .82, 1); s.angle = rad(.6); so = bpy.data.objects.new('moon', s); bpy.context.collection.objects.link(so); d = Vector((math.cos(rad(318)) * math.cos(rad(30)), math.sin(rad(318)) * math.cos(rad(30)), math.sin(rad(30)))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    # the lights shine on the snow and in the water
    full = lights(1440, 720, 0, 360, -90, 90, False); full[360:] = full[359:360] * .5; im = bpy.data.images.new('sky', 1440, 720, float_buffer=True); a = np.ones((720, 1440, 4), 'f4'); a[..., :3] = full[::-1]; im.pixels.foreach_set(a.ravel()); im.pack(); w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = im; mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); mp.inputs['Rotation'].default_value = (0, 0, rad(180)); nt.links.new(mp.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value = 1.5
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 20000; cy = c if hasattr(c, 'panorama_type') else c.cycles; cy.panorama_type = 'EQUIRECTANGULAR'; m_ = (A0 + A1) / 2; co.rotation_euler = (rad(90), 0, rad(m_ - 90)); half = (A1 - A0) / 2; cy.longitude_min, cy.longitude_max = -rad(half), rad(half); cy.latitude_min, cy.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = f'{G}/_vik_land.png'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3; bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    print('sky', W, H, flush=True); scene()
    if FOOT: Image.open(f'{G}/_vik_land.png').convert('RGB').save(f'{G}/vik_foot.jpg', quality=95); sys.exit()
    L = np.asarray(Image.open(f'{G}/_vik_land.png').convert('RGBA'), 'f4') / 255; al = L[..., 3:]; s = np.clip(lights(W, H, A0, A1, E0, E1), 0, None); s = np.clip(np.where(s < .0031, s * 12.9, 1.055 * np.clip(s, 1e-6, None) ** (1 / 2.4) - .055), 0, 1); out = s * (1 - al) + L[..., :3] * al; Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/vik_sky.jpg', quality=95); print('sky done', flush=True)
