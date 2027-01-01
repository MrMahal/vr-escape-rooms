"""Three places you can see from the airship's bridge, each on its own mountain top above the clouds. Saved as pictures with clear backgrounds."""
from airship import *
from PIL import Image as _I, ImageFilter as _F
import sys
W0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1024


def crag(seed, r=3.0, h=4.6, flat=.55, snow=True):
    """A steep rocky peak with a flat top for something to stand on."""
    rnd = np.random.default_rng(seed); n, m = 160, 90; ph = rnd.uniform(0, 6.28, (5, 7)); v = []; f = []
    for j in range(m + 1):
        t = j / m
        for i in range(n):
            a = 2 * math.pi * i / n; w = sum(math.sin(a * (k + 2) + ph[0, k]) * .5 ** (k * .5) for k in range(5)) * .10 + sum(abs(math.sin(a * (5 + 3 * k) + t * 3 * (k + 1) + ph[1, k])) * .6 ** k for k in range(5)) * .16 - .18; c = sum(math.sin(t * (14 + 9 * k) + 2 * math.sin(a * (2 + k) + ph[2, k]) + ph[3, k]) * .6 ** k for k in range(5)) * .045
            q = flat + (r - flat) * (1 - t) ** 1.30; q *= 1 + (w + c) * min(1, (1 - t) * 3.2); z = h * t + .10 * math.sin(a * 3 + ph[4, 0]) * (1 - t) - (0 if t < 1 else 0); v.append((q * math.cos(a), q * math.sin(a), z - h))
    v.append((0, 0, 0)); top = len(v) - 1
    for j in range(m):
        for i in range(n): k, q = j * n + i, j * n + (i + 1) % n; f.append((k, q, q + n, k + n))
    for i in range(n): f.append((m * n + i, m * n + (i + 1) % n, top))
    o = mesh('crag', v, f, ROCK, smooth=34); return o


reset(); s = bpy.context.scene; s.world.use_nodes = True; bg = s.world.node_tree.nodes['Background']; bg.inputs[0].default_value = (.66, .56, .72, 1); bg.inputs[1].default_value = .85; M = mats(); ROCK = flat('rock', (.24, .17, .165), .95)
# snow lies wherever the rock faces up
nt = ROCK.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); ge = nt.nodes.new('ShaderNodeNewGeometry'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(ge.outputs['Normal'], sep.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.5; nz.inputs['Detail'].default_value = 8; ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(nz.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .9; nt.links.new(sep.outputs[2], ad.inputs[2]); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .84; r.color_ramp.elements[1].position = .97; r.color_ramp.elements[0].color = (.20, .135, .13, 1); r.color_ramp.elements[1].color = (.90, .88, .93, 1); nt.links.new(ad.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color'])
white, red, roof, stone_, win, wood = flat('mw', (.90, .87, .80), .6), flat('mr', (.66, .10, .06), .5), flat('mb', (.10, .25, .34), .5), flat('ms', (.62, .55, .48), .8), flat('mg', (1, .8, .4), .5, 0, (1, .70, .30), 3.0), flat('mwd', (.30, .16, .08), .7)
sets = []
def group(f):
    a = set(bpy.data.objects); f(); sets.append([o for o in bpy.data.objects if o not in a])


def lighthouse():
    crag(3, 3.0, 4.6, .98); R = lambda z: .42 - .135 * z / 2.3
    for i in range(6): z0, z1 = 2.3 * i / 6, 2.3 * (i + 1) / 6; lathe('lt', [(R(z0), z0), (R(z1), z1)], (0, 0, 0), red if i % 2 else white, seg=48)
    lathe('lg', [(.27, 2.3), (.42, 2.34), (.42, 2.40), (.20, 2.40)], (0, 0, 0), M['black'], seg=40); [cyl('lp', .010, .20, (.40 * math.sin(rad(30 * i)), .40 * math.cos(rad(30 * i)), 2.50), M['black'], seg=8) for i in range(12)]; ring(.40, .012, 2.59, (0, 0, 0), M['black'], h=.02, seg=40); cyl('ll', .20, .36, (0, 0, 2.58), win, seg=30); [cyl('lb', .012, .38, (.21 * math.sin(rad(45 * i)), .21 * math.cos(rad(45 * i)), 2.58), M['black'], seg=6) for i in range(8)]; lathe('lr', [(.30, 2.76), (.20, 2.90), (.05, 3.00), (0, 3.02)], (0, 0, 0), red, seg=36); sphere('lk', .05, (0, 0, 3.05), M['gold']); box('ld', (.16, .05, .32), (.05, -.41, .17), wood)
    for z, a in ((.95, 12), (1.60, -14)): box('lw', (.10, .05, .16), (R(z) * math.sin(rad(a)), -R(z) * math.cos(rad(a)), z), win)
    box('hs', (.62, .44, .36), (.62, .02, .16), white); extrude('hr', [(-.30, 0), (.30, 0), (0, .26)], .68, (.62, .02, .34), roof, rot=(90, 0, 90)); box('hw', (.12, .03, .13), (.62, -.21, .20), win)
def windmill():
    crag(11, 3.0, 4.6, .70); lathe('wt', [(.52, 0), (.30, 1.62)], (0, 0, 0), white, seg=12, smooth=5); lathe('wc', [(.36, 1.60), (.37, 1.68), (.24, 1.90), (0, 2.02)], (0, 0, 0), roof, seg=12, smooth=5); lathe('wg', [(.42, .62), (.62, .64), (.62, .68), (.40, .68)], (0, 0, 0), wood, seg=24); [cyl('wp', .010, .18, (.60 * math.sin(rad(24 * i)), .60 * math.cos(rad(24 * i)), .76), wood, seg=6) for i in range(15)]; ring(.60, .012, .84, (0, 0, 0), wood, h=.02, seg=40); box('wd', (.20, .05, .36), (.04, -.50, .18), wood); [box('ww', (.11, .05, .15), (x, -.385, z), win) for x, z in ((-.10, .98), (.12, 1.30))]; cyl('wh', .07, .30, (0, -.42, 1.72), wood, rot=(90, 0, 0))
    for k in range(4):
        a = rad(22 + 90 * k); P = lambda u, v: (u * math.cos(a) - v * math.sin(a), -.56, 1.72 + u * math.sin(a) + v * math.cos(a)); beam3('ws', P(0, 0), P(1.34, 0), .035, .035, wood); mesh('wv', [P(.26, .02), P(1.32, .02), P(1.32, .28), P(.26, .24)], [(0, 1, 2, 3)], white); [beam3('wl', P(.26 + .177 * j, 0), P(.26 + .177 * j, .25 + .006 * j), .014, .014, wood) for j in range(7)]; beam3('wl', P(.26, .245), P(1.32, .285), .014, .014, wood)
def castle():
    crag(23, 3.2, 4.6, .95)
    def tow(x, y, r, h, c=roof, cone=1.0):
        lathe('ct', [(r, -.3), (r, h), (r * 1.18, h + .05), (r * 1.18, h + .16), (0, h + .16)], (x, y, 0), stone_, seg=30); lathe('cr', [(r * 1.26, h + .15), (r * .55, h + .15 + cone * .48), (0, h + .15 + cone)], (x, y, 0), c, seg=30); cyl('cp', .008, .34, (x, y, h + .28 + cone), M['black'], seg=6); mesh('cf', [(x, y, h + .44 + cone), (x + .20, y, h + .385 + cone), (x, y, h + .33 + cone)], [(0, 1, 2)], red); [box('cw', (.05, .03, .11), (x + r * math.sin(rad(q)) * .99, y - r * math.cos(rad(q)) * .99, h * t), win) for q, t in ((-8, .78), (16, .52))]
    tow(-.05, .10, .26, 1.95, red, 1.05); tow(-.66, -.02, .19, 1.15); tow(.60, -.05, .20, 1.35); tow(-.30, -.40, .14, .80, red, .7); tow(.28, -.42, .14, .72, red, .7); box('ck', (1.25, .62, .95), (-.02, .05, .30), stone_); box('cg', (.90, .16, .62), (0, -.42, .15), stone_); box('cd', (.20, .04, .34), (0, -.505, .17), wood); [box('cm', (.09, .18, .09), (x, -.42, .50), stone_) for x in np.linspace(-.40, .40, 5)]; [box('cm', (.10, .64, .10), (x, .05, .82), stone_) for x in np.linspace(-.58, .56, 7)]; [box('cw', (.06, .03, .12), (x, -.265, .58), win) for x in (-.40, -.16, .14, .40)]
for f in (lighthouse, windmill, castle): group(f)
o = lamp('SUN', (0, 0, 5), (1, .62, .32), 5.0, angle=2); aim(o, (4.2, 1.5, 3.3)); o = lamp('SUN', (0, 0, 5), (.62, .52, .80), .9, angle=40); aim(o, (-1, 4, 4))
c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(c); c.data.type = 'ORTHO'; c.data.ortho_scale = 7.2; c.location = (0, -30, .35); c.rotation_euler = (rad(90), 0, 0); s.camera = c; s.render.film_transparent = True; s.render.resolution_x = s.render.resolution_y = W0; s.cycles.samples = 64; s.cycles.use_denoising = True; s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
yy = np.linspace(0, 1, W0)[:, None]
for k, nme in enumerate(('light', 'mill', 'castle')):
    for i, L in enumerate(sets):
        for q in L: q.hide_render = i != k
    p = f'{G}/air_{nme}.png'; s.render.filepath = p; bpy.ops.render.render(write_still=True); a = np.asarray(_I.open(p).convert('RGBA'), 'f4') / 255; n = airart.cloudy(W0, W0, (W0 // 5, W0 // 11, W0 // 24, W0 // 60), 40 + k); haze = np.array((.90, .735, .70)); t = np.clip((yy - .56) / .30 + (n - .5) * .9, 0, 1)[..., None]; rgb_ = a[..., :3] * .90 + haze * .10; rgb_ = rgb_ * (1 - t * .85) + haze * t * .85; al = a[..., 3:] * np.clip(1.45 - 1.45 * np.clip((yy - .66) / .22 + (n - .5) * 1.3, 0, 1.2), 0, 1)[..., None]; m = al > .004
    flatc = np.where(m, rgb_, haze); _I.fromarray((np.concatenate((flatc, al), -1).clip(0, 1) * 255).astype('uint8')).save(p); print('mark', nme, flush=True)
