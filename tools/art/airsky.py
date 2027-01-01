"""The view from the Sky Airship: a sea of clouds at golden hour, modelled in 3D and photographed all the way round. python airsky.py [width]"""
import bpy, math, os, sys
import numpy as np
from PIL import Image
G = os.environ['ASSETS'] + '/gen'; W = int(sys.argv[1]) if len(sys.argv) > 1 else 8192; H = W // 2; rad = math.radians
AZ, EL = 210.0, 8.5            # where the sun is: degrees round from +x, and up. Forward is -x, so it's ahead and a little to the left
E0, E1 = -62, 14               # how far down and up the clouds are photographed. The rest is plain sky


def gradient(w, h):
    """Just the sky, as the inside of a ball. Column 0 looks along +x and it goes round clockwise as the rooms' domes do."""
    el = 90 - (np.arange(h) + .5) / h * 180; az = 360 - (np.arange(w) + .5) / w * 360; A, E = np.meshgrid(az, el); d = np.cos(np.radians(E)) * np.cos(rad(EL)) * np.cos(np.radians(A - AZ)) + np.sin(np.radians(E)) * math.sin(rad(EL)); ang = np.degrees(np.arccos(np.clip(d, -1, 1))); side = (1 + np.cos(np.radians(A - AZ))) / 2; e = np.clip(E, 0, 90)[..., None]; s = side[..., None]
    L = lambda a, b, t: np.asarray(a) * (1 - t) + np.asarray(b) * t
    low = L((.78, .44, .46), (1.0, .47, .15), s ** 1.6); mid = L((.46, .42, .62), (.98, .60, .31), s ** 2); high = L((.13, .27, .54), (.22, .36, .58), s); top = np.asarray((.055, .165, .42)); f = lambda a, b: np.clip((e - a) / (b - a), 0, 1) ** .8
    c = L(low, mid, f(0, 11)); c = L(c, high, f(9, 36)); c = L(c, top, f(34, 90)); g = ang[..., None]; c = c + np.asarray((1.0, .70, .36)) * (.55 * np.exp(-g / 9) + .30 * np.exp(-g / 26)); c = np.where(g < 1.25, np.asarray((4.0, 3.1, 1.9)), c + np.asarray((2.2, 1.5, .8)) * np.exp(-np.maximum(g - 1.25, 0) / .8)); return c.astype('f4')


def wisps(w, h, seed=4):
    """A few thin high clouds, stretched along the sky."""
    r = np.random.default_rng(seed); a = np.zeros((h, w), 'f4')
    for k, (cx, cy) in enumerate(((9, 40), (18, 80), (40, 150), (90, 260))):
        q = r.random((cy + 1, cx)).astype('f4'); q = np.concatenate([q, q[:, :1]], 1); y = np.linspace(0, cy, h, endpoint=False); x = np.linspace(0, cx, w, endpoint=False); yi, xi = y.astype(int), x.astype(int); fy, fx = (y - yi)[:, None], (x - xi)[None]; fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx); a += .55 ** k * ((q[yi][:, xi] * (1 - fx) + q[yi][:, xi + 1] * fx) * (1 - fy) + (q[yi + 1][:, xi] * (1 - fx) + q[yi + 1][:, xi + 1] * fx) * fy)
    a /= a.max(); el = 90 - (np.arange(h) + .5) / h * 180; band = np.exp(-((el - 21) / 9) ** 2) + .6 * np.exp(-((el - 44) / 10) ** 2); return np.clip((a - .56) / .30, 0, 1) ** 1.3 * band[:, None]


def puffs(x, y, s, seed):
    """Round heaps on a loose grid s apart: 1 at the top of a heap, 0 between them."""
    u, v = x / s, y / s; iu, iv = np.floor(u).astype(np.int64), np.floor(v).astype(np.int64); best = np.zeros_like(u)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            cu, cv = iu + a, iv + b; h = (cu * 374761393 + cv * 668265263 + seed * 974711) & 0xffffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff; p = (h & 1023) / 1023; q = ((h >> 10) & 1023) / 1023; k = ((h >> 20) & 1023) / 1023; d2 = ((u - cu - .15 - .7 * p) ** 2 + (v - cv - .15 - .7 * q) ** 2) / (.55 + .40 * k) ** 2; best = np.maximum(best, np.sqrt(np.maximum(0, 1 - d2)) * (.45 + .55 * k))
    return best


def rough(x, y, s, seed):
    """Plain smooth noise between -1 and 1."""
    u, v = x / s, y / s; iu, iv = np.floor(u).astype(np.int64), np.floor(v).astype(np.int64); fu, fv = u - iu, v - iv; fu = fu * fu * (3 - 2 * fu); fv = fv * fv * (3 - 2 * fv)
    def k(a, b): h = ((iu + a) * 374761393 + (iv + b) * 668265263 + seed * 974711) & 0xffffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0xffffffff; return ((h ^ (h >> 16)) & 65535) / 32767.5 - 1
    return (k(0, 0) * (1 - fu) + k(1, 0) * fu) * (1 - fv) + (k(0, 1) * (1 - fu) + k(1, 1) * fu) * fv


def two(x, y, s, seed): c, d = math.cos(seed), math.sin(seed); return np.maximum(puffs(x, y, s, seed), .92 * puffs(x * c - y * d, x * d + y * c, s * 1.27, seed + 50))


def heights(x, y):
    r = np.hypot(x, y); a = x + sum(q * rough(x, y, k, 31 + i) for i, (k, q) in enumerate(((210, 26), (70, 7), (24, 1.8)))); b = y + sum(q * rough(x, y, k, 41 + i) for i, (k, q) in enumerate(((210, 26), (70, 7), (24, 1.8)))); far = np.clip((r - 600) / 2600, 0, 1); far = far * far * (3 - 2 * far)
    big = two(a, b, 1700, 1); mid = two(a + 90, b - 160, 330, 12) ** 1.15; lift = .30 + .70 * mid; h = -146 + 20 * rough(x, y, 700, 9) + big * (20 + 300 * far) * lift + mid * (84 + 60 * far)
    for k, (s, q) in enumerate(((150, 46), (60, 20), (24, 8.4), (10, 3.6), (4.4, 1.5))): h = h + q * two(a, b, s, 3 + k) * (lift if k < 2 else .45 + .55 * lift)
    return h - 24 * np.exp(-(r / 170) ** 2)


def build(n_a, n_r):
    a = np.linspace(0, 2 * np.pi, n_a, endpoint=False); r = 26 * (16000 / 26) ** np.linspace(0, 1, n_r); A, Rr = np.meshgrid(a, r); x, y = Rr * np.cos(A), Rr * np.sin(A); z = heights(x, y); v = np.stack([x, y, z], -1).reshape(-1, 3).astype('f4'); i = np.arange(n_r - 1)[:, None] * n_a + np.arange(n_a)[None]; j = np.arange(n_r - 1)[:, None] * n_a + (np.arange(n_a)[None] + 1) % n_a; f = np.stack([i, i + n_a, j + n_a, j], -1).reshape(-1, 4)
    me = bpy.data.meshes.new('sea'); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype('i4')); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(len(f), dtype='i4') * 4); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool)); me.update(calc_edges=True); o = bpy.data.objects.new('sea', me); bpy.context.scene.collection.objects.link(o); return o


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; k = min(.5, W / 8192); o = build(int(1200 + 2600 * k), int(700 + 900 * k))
    m = bpy.data.materials.new('cloud'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputMaterial'); d = nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value = (.93, .92, .93, 1); t = nt.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs['Color'].default_value = (1, .80, .62, 1); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .42; nt.links.new(d.outputs[0], mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (.80, .50, .46, 1); em.inputs[1].default_value = .92; ge = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; [setattr(mr.inputs[i], 'default_value', v) for i, v in ((1, -168), (2, -92), (3, .90), (4, .03))]; m2 = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(ge.outputs['Position'], sp.inputs[0]); nt.links.new(sp.outputs[2], mr.inputs[0]); nt.links.new(mr.outputs[0], m2.inputs[0]); nt.links.new(mx.outputs[0], m2.inputs[1]); nt.links.new(em.outputs[0], m2.inputs[2]); nt.links.new(m2.outputs[0], out.inputs[0]); o.data.materials.append(m)
    sky = gradient(1024, 512); im = bpy.data.images.new('sky', 1024, 512, float_buffer=True); im.pixels.foreach_set(np.concatenate([np.minimum(sky, 2)[::-1, ::-1], np.ones((512, 1024, 1), 'f4')], -1).ravel()); w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; n = w.node_tree; e = n.nodes.new('ShaderNodeTexEnvironment'); e.image = im; b = n.nodes['Background']; b.inputs[1].default_value = .95; mp = n.nodes.new('ShaderNodeMapping'); tc = n.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value = (0, 0, math.pi); n.links.new(tc.outputs['Generated'], mp.inputs[0]); n.links.new(mp.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], b.inputs[0])
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = 7.4; l.color = (1, .56, .27); l.angle = rad(2.4); lo = bpy.data.objects.new('sun', l); s.collection.objects.link(lo); from mathutils import Vector; lo.rotation_euler = Vector((-math.cos(rad(EL + 3)) * math.cos(rad(AZ)), -math.cos(rad(EL + 3)) * math.sin(rad(AZ)), -math.sin(rad(EL + 3)))).to_track_quat('-Z', 'Y').to_euler()
    c = bpy.data.cameras.new('c'); c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.latitude_min = rad(E0); c.latitude_max = rad(E1); c.longitude_min = -math.pi; c.longitude_max = math.pi; c.clip_end = 1e5; co = bpy.data.objects.new('c', c); s.collection.objects.link(co); co.rotation_euler = (rad(90), 0, rad(90)); s.camera = co
    h = round(W * (E1 - E0) / 360); s.render.resolution_x = W; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.film_transparent = True; s.cycles.samples = 28; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 4; s.cycles.use_denoising = False; s.view_layers[0].use_pass_z = True; s.view_settings.view_transform = 'Raw'; s.render.threads_mode = 'FIXED'; s.render.threads = 2
    # In strips, each saved as it's done: a full-width render needs more memory than this machine has, and can be picked up where it stopped.
    s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '32'; s.render.image_settings.color_mode = 'RGBA'; n = 8; parts = []; s.render.use_border = s.render.use_crop_to_border = True; s.render.border_min_y, s.render.border_max_y = 0, 1
    for i in range(n):
        f = f'{G}/_sea_{W}_{i}.npy'
        if not os.path.exists(f):
            s.render.border_min_x, s.render.border_max_x = i / n, (i + 1) / n; p = f'{G}/_sea.exr'; s.render.filepath = p; bpy.ops.render.render(write_still=True); q = bpy.data.images.load(p); w_, h_ = q.size; a = np.empty(w_ * h_ * 4, 'f4'); q.pixels.foreach_get(a); bpy.data.images.remove(q); os.remove(p); np.save(f, a.reshape(h_, w_, 4)[::-1].astype('f2')); print('strip', i, w_, h_, flush=True)
        parts.append(np.load(f).astype('f4'))
    a = np.concatenate(parts, 1); assert a.shape[:2] == (h, W), a.shape; import pyoidn; rgb = pyoidn.denoise(np.ascontiguousarray(a[..., :3]), hdr=True, filter_type='RT'); al = np.clip(a[..., 3:], 0, 1); np.savez_compressed(f'{G}/_sea.npz', rgb=rgb.astype('f2'), al=al.astype('f2')); finish(rgb, al)


def finish(rgb, al):
    h = rgb.shape[0]; full = gradient(W, H); ws = wisps(W, H)[..., None]; el = 90 - (np.arange(H) + .5) / H * 180; full = full * (1 - .55 * ws) + np.asarray((1.0, .62, .42)) * 1.05 * .55 * ws; y0 = round((90 - E1) / 180 * H); rows = slice(y0, y0 + h); e = el[rows][:, None, None]
    # far away, everything fades into the colour of the horizon
    hor = gradient(W, H)[round((90 - 1.2) / 180 * H)][None]; hor = np.minimum(hor, 1.25); dist = np.where(e < -.3, 130 / np.tan(np.radians(np.clip(-e, .3, 89))), 9000); fog = 1 - np.exp(-np.clip(dist, 0, 14000) / 6500); fog = np.clip(fog, 0, .93); c = rgb * (1 - fog) + hor * fog; full[rows] = full[rows] * (1 - al) + c * al; full[y0 + h:] = c[-1:]
    x = np.maximum(full * .68, 0); x = (x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2); im = Image.fromarray((x * 255 + np.random.default_rng(1).random(x.shape) - .5).clip(0, 255).astype('uint8')); im.save(f'{G}/air_sky.jpg', quality=95); print('sky', im.size, flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 2: z = np.load(f'{G}/_sea.npz'); W = z['rgb'].shape[1]; H = W // 2; finish(z['rgb'].astype('f4'), z['al'].astype('f4'))
    else: main()
