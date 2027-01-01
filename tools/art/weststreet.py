"""The town across the street, photographed from the bank's window. Makes gen/west_street.png, with nothing where the sky shows through.
west.street() lays the picture back on to the same flat fronts and the ground, so it has real depth when you move about.

    python weststreet.py [width] [samples]"""
import sys
from west import *; from west import _finish, _I
EYE = (1.65, -2.55, 1.62); YF, GZ = -13.2, -.34; SEE = (184, 356, -42, 40)       # where it's seen from, the line of the shop fronts, the height of the street, and the angles in the picture
FRONTS = [  # left edge, width, height, colour, sign, what sort of top it has, upstairs windows
    (-16.6, 5.4, 6.3, 'sgreen', 3, 'step', 2), (-10.9, 4.4, 4.7, 'scream', 2, 'flat', 0), (-5.9, 6.2, 6.6, 'sred', 0, 'arch', 3), (1.0, 5.4, 5.4, 'steal', 1, 'step', 0), (6.9, 5.0, 4.6, 'sgrey', 4, 'flat', 0), (12.5, 5.6, 6.0, 'stan', 5, 'arch', 2)]


def outline(w, h, top):
    """The silhouette of a false front, from bottom left round to bottom right."""
    if top == 'flat': return [(0, 0), (0, h), (w, h), (w, 0)]
    if top == 'step': return [(0, 0), (0, h - .75), (w * .20, h - .75), (w * .20, h), (w * .80, h), (w * .80, h - .75), (w, h - .75), (w, 0)]
    return [(0, 0), (0, h - .70), (w * .22, h - .70)] + [(w * .5 - w * .28 * math.cos(t), h - .70 + .70 * math.sin(t)) for t in np.linspace(0, math.pi, 13)] + [(w * .78, h - .70), (w, h - .70), (w, 0)]


def build():
    reset(); M = mats(); paint = dict(sgreen=(.24, .30, .19), scream=(.62, .52, .36), sred=(.44, .135, .085), steal=(.13, .30, .31), sgrey=(.25, .21, .19), stan=(.52, .34, .19)); P = {k: tex('dark_planks', 2.0, tint=c, key='street' + k, nor=.9) for k, c in paint.items()}; roof = tex('wood_plank_wall', 2.0, tint=(.30, .20, .15), key='streetroof', nor=.8)
    warm = flat('streetlit', (1, .62, .26), .5, 0, (1, .50, .16), 1.05); dim = flat('streetdim', (.10, .085, .085), .12); ruts = {k: tex('cracked_red_ground', 2.2, tint=c, key='street' + k, nor=.8) for k, c in (('rut', (.33, .165, .095)), ('rutedge', (.52, .275, .165)))}; trim = flat('streettrim', (.72, .62, .45), .7)
    slab(-60, 60, -30, 2, GZ, M['dirt']); slab(-60, 60, -70, -30, GZ - .01, M['dirt'])
    def box_(s, p, m, **k): return box('b', s, p, m, bevel=k.pop('b', .010), grain=False, **k)
    for i, (x, w, h, c, sg, top, up) in enumerate(FRONTS):
        o = extrude('front', outline(w, h, top)[::-1], .16, (x, YF - .08, GZ), P[c], rot=(90, 0, 0)); cx = x + w / 2
        # cornices that follow the top edge
        O = outline(w, h, top)
        for (a, b), (e, f) in zip(O[1:-2], O[2:-1]):
            L = math.hypot(e - a, f - b); box_((L + .10, .30, .13), (x + (a + e) / 2, YF + .06, GZ + (b + f) / 2), trim, rot=(0, -math.degrees(math.atan2(f - b, e - a)), 0), b=.02)
        box_((.14, .22, h - .8), (x + .07, YF + .03, GZ + (h - .8) / 2), trim); box_((.14, .22, h - .8), (x + w - .07, YF + .03, GZ + (h - .8) / 2), trim)
        sw = min(w - .7, 4.9); sh = sw / 4; sz = GZ + (h - .85 - sh / 2 - .05 if top != 'flat' else h - .38 - sh / 2); u, v = 0, 1 - (sg + 1) / 6; box_((sw + .12, .06, sh + .12), (cx, YF + .03, sz), trim, b=.02); plane('sg', sw, sh, (cx, YF + .065, sz), M['signs'], rot=(0, 0, 180), uv=(.002, v + .001, .998, v + 1 / 6 - .001))
        # the covered walk in front
        pz = GZ + 2.75; box_((w, 1.9, .12), (cx, YF + .95, GZ + .22), M['plank']); r_ = box_((w + .10, 2.05, .06), (cx, YF + 1.0, pz + .18), roof, rot=(-9, 0, 0)); n = 3 if w < 5 else 4
        for k in range(n): X = x + .15 + (w - .3) * k / (n - 1); box_((.12, .12, 2.55), (X, YF + 1.82, GZ + 1.45), trim); [box_((.07, .07, .46), (X + q * .17, YF + 1.82, GZ + 2.50), trim, rot=(0, q * 45, 0)) for q in (-1, 1) if x < X + q * .2 < x + w]
        box_((w, .10, .16), (cx, YF + 1.82, GZ + 2.72), trim)
        # a door in the middle and a window either side
        batwing = sg == 0
        box_((1.24, .10, 2.30), (cx, YF + .04, GZ + 1.42), trim); box_((1.02, .06, 2.16), (cx, YF + .08, GZ + 1.36), warm if batwing else P[c])
        if batwing: [box_((.48, .05, 1.05), (cx + q * .26, YF + .14, GZ + 1.40), M['oak'], b=.03) for q in (-1, 1)]
        else: box_((.60, .05, .84), (cx, YF + .12, GZ + 1.88), warm if i % 2 else dim); box_((.60, .05, .66), (cx, YF + .12, GZ + .82), trim)
        for q in (-1, 1):
            X = cx + q * (w * .25 + .28); ww = min(1.35, w * .26); box_((ww + .20, .12, 1.66), (X, YF + .04, GZ + 1.62), trim); box_((ww, .08, 1.46), (X, YF + .08, GZ + 1.62), warm if (i + q) % 3 else dim); box_((.05, .05, 1.46), (X, YF + .14, GZ + 1.62), trim); box_((ww, .05, .05), (X, YF + .14, GZ + 1.72), trim)
        for k in range(up):
            X = x + w * (k + 1) / (up + 1) if up < 3 else x + w * (k + .5) / up; z = GZ + 3.75; ok = h > 5.9
            if ok: box_((.94, .10, 1.10), (X, YF + .03, z), trim); box_((.76, .06, .92), (X, YF + .08, z), warm if (k + i) % 2 else dim); box_((.05, .05, .92), (X, YF + .12, z), trim); box_((.76, .05, .05), (X, YF + .12, z), trim)
        box_((w - .5, 7, h - 1.9), (cx, YF - 3.7, GZ + (h - 1.9) / 2), P[c])
    # what people have left lying about
    for X, Y, r in ((-4.9, YF + .7, .34), (-4.3, YF + 1.0, .30), (5.7, YF + .6, .33), (1.7, YF + .7, .32), (17.4, YF + .8, .34), (-15.9, YF + .7, .32)): cask((X, Y, GZ + .28), M, r, .84)
    for X, Y, s, a in ((4.9, YF + .55, .62, 8), (5.0, YF + .60, .44, -14), (2.3, YF + .6, .50, 20), (-9.9, YF + .5, .55, 5)): box_((s, s, s), (X, Y, GZ + .28 + s / 2 + (.62 if s == .44 else 0)), M['oak'], rot=(0, 0, a), b=.012)
    def rail(x0, x1, y):
        for X in (x0, (x0 + x1) / 2, x1): cyl('hr', .055, 1.05, (X, y, GZ + .52), M['plank'], seg=10)
        cyl('hb', .05, x1 - x0 + .3, ((x0 + x1) / 2, y, GZ + 1.0), M['plank'], seg=10, rot=(0, 90, 0))
    rail(-4.6, -1.2, YF + 3.0); rail(2.2, 5.4, YF + 2.9); rail(-15.0, -12.4, YF + 3.0)
    box_((1.9, .62, .50), (8.9, YF + 2.9, GZ + .25), M['plank'], b=.02); slab(8.9 - .87, 8.9 + .87, YF + 2.66, YF + 3.14, GZ + .44, flat('streetwater', (.10, .14, .15), .05))
    # a covered wagon waiting for somebody
    wx, wy, t = -9.0, YF + 4.6, -12; c, s = math.cos(rad(t)), math.sin(rad(t)); L = lambda a, b, z: (wx + a * c - b * s, wy + a * s + b * c, GZ + z)
    box_((3.3, 1.25, .58), L(0, 0, 1.02), M['barn'], rot=(0, 0, t), b=.02); box_((3.5, .10, .10), L(0, .63, 1.32), trim, rot=(0, 0, t)); box_((3.5, .10, .10), L(0, -.63, 1.32), trim, rot=(0, 0, t)); v, f = [], []; A = [rad(-8 + 196 * k / 14) for k in range(15)]
    for a in np.linspace(-1.62, 1.62, 9):
        for q in A: e = 1 + .05 * math.cos(a * math.pi / .405); v.append(L(a, .70 * math.cos(q) * e, 1.30 + 1.15 * math.sin(q) * e + .10 * (a / 1.6) ** 2))
    for i in range(8): f += [(i * 15 + j, i * 15 + j + 1, (i + 1) * 15 + j + 1, (i + 1) * 15 + j) for j in range(14)]
    mesh('tilt', v, f, flat('streettilt', (.80, .72, .56), .9), smooth=60)
    for a, R in ((-1.15, .62), (1.15, .50)):
        for b in (-.78, .78):
            o = lathe('wh', [(R - .07, -.03), (R, -.03), (R, .03), (R - .07, .03), (R - .07, -.03)], L(a, b, R), M['oak'], seg=40, rot=(90, 0, t)); cyl('hu', .09, .16, L(a, b, R), M['oak'], seg=14, rot=(90, 0, t)); [cyl('sp', .022, 2 * R - .08, L(a, b, R), M['oak'], seg=8, rot=(k * 30, 0, t) if False else (0, k * 30, t)) for k in range(6)]
    # the water tower behind the store, a wind pump, and cactus (none near the bank: from the office next door anything that stands on the near ground lies flat along it)
    wx, wy = -12.0, YF - 7.5; cyl('wt', 1.55, 2.3, (wx, wy, GZ + 7.6), M['plank'], seg=26); lathe('wr', [(1.75, 0), (0, 1.15)], (wx, wy, GZ + 8.75), roof, seg=26); [lathe('wi', [(1.56, -.04), (1.59, -.04), (1.59, .04), (1.56, .04)], (wx, wy, GZ + 6.7 + .6 * k), M['iron'], seg=26) for k in range(4)]; [beam3('wl', (wx + a * 1.5, wy + b * 1.5, GZ), (wx + a * 1.1, wy + b * 1.1, GZ + 6.5), .20, .20, M['plank']) for a in (-1, 1) for b in (-1, 1)]; [beam3('wl', (wx - q * 1.35, wy + 1.35, GZ + 2), (wx + q * 1.2, wy + 1.2, GZ + 5.6), .10, .10, M['plank']) for q in (-1, 1)]
    wx, wy = 6.45, YF - 9; [beam3('pl', (wx + a * .9, wy + b * .9, GZ), (wx + a * .10, wy + b * .10, GZ + 9.0), .09, .09, M['iron']) for a in (-1, 1) for b in (-1, 1)]; [beam3('pl', (wx - .9 + .8 * k / 5, wy + .8, GZ + 9 * k / 5), (wx + .9 - .8 * k / 5, wy + .8, GZ + 9 * k / 5), .05, .05, M['iron']) for k in range(1, 5)]
    for k in range(14): a = rad(k * 360 / 14); o = box_((.26, .02, .86), (wx + .74 * math.sin(a), wy + 1.0, GZ + 9.2 + .74 * math.cos(a)), trim, rot=(12, math.degrees(a), 0), b=0)
    box_((.9, .03, .6), (wx - 1.2, wy - .3, GZ + 9.2), M['barn'], b=.01)
    for X, Y, s in ((19.5, YF + 2, 3.0), (-18.6, YF + 2.6, 2.6)): cactus(X, Y, GZ, M, s, pot=False)
    r = random.Random(3); bush = flat('streetbush', (.20, .19, .08), .95)
    for i in range(60):
        X, Y = r.uniform(-26, 26), r.choice((r.uniform(-10.2, -5), r.uniform(-34, -23))); q = r.uniform(.05, .12) if Y > -11 else r.uniform(.3, .8); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=q, location=(X, Y, GZ + q * .3)); o = bpy.context.object; o.scale = (1.3, 1, .7); _finish(o, M['rock'] if Y > -11 else bush, 'static', 0, 'box', None)
    for q in (-.72, .72):      # wheel ruts down the middle of the street, worn into the dust
        X = np.linspace(-40, 40, 161); Y = -8.3 + q + .16 * np.sin(X * .31) + .05 * np.sin(X * 1.3 + q); v = [(x, y + o, GZ + .003 * (1 + k % 2)) for k, o in enumerate((-.13, -.05, .05, .13)) for x, y in zip(X, Y)]; n = len(X)
        for k, m_ in ((0, 'rutedge'), (1, 'rut'), (2, 'rutedge')): mesh('rut', v, [(k * n + i, k * n + i + 1, (k + 1) * n + i + 1, (k + 1) * n + i) for i in range(n - 1)], ruts[m_])
    return M


def shoot(W, SPP, strip=None):
    """strip=(.80, .87) only paints that upright strip again and sets it into the picture that's there."""
    a0, a1, e0, e1 = SEE; H = round(W * (e1 - e0) / (a1 - a0)); sundown(5.4); lamp('AREA', (0, -4.0, 9.5), (1, .74, .50), 2500, 16, (52, 0, 0), 4); sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.66, .50, .58, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = EYE; sc.camera = co; c.type = 'PANO'; c.clip_end = 400; cy = c if hasattr(c, 'panorama_type') else c.cycles; cy.panorama_type = 'EQUIRECTANGULAR'; co.rotation_euler = (rad(90), 0, rad((a0 + a1) / 2 - 90)); hf = (a1 - a0) / 2; cy.longitude_min, cy.longitude_max = -rad(hf), rad(hf); cy.latitude_min, cy.latitude_max = rad(e0), rad(e1)
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = f'{G}/_west_street.png' if not strip else f'{G}/_west_strip.png'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 3
    if strip: sc.render.use_border = True; sc.render.use_crop_to_border = False; sc.render.border_min_x, sc.render.border_max_x, sc.render.border_min_y, sc.render.border_max_y = strip[0], strip[1], 0, 1
    bpy.ops.render.render(write_still=True)
    if strip: old = _I.open(f'{G}/_west_street.png').convert('RGBA'); x0, x1 = round(strip[0] * W) + 4, round(strip[1] * W) - 4; old.paste(_I.open(f'{G}/_west_strip.png').convert('RGBA').crop((x0, 0, x1, H)), (x0, 0)); old.save(f'{G}/_west_street.png')
    # cut-out edges: keep the colour going a little way past them so they never show a dark line
    from PIL import ImageFilter; im = _I.open(f'{G}/_west_street.png').convert('RGBA'); a = np.asarray(im).copy(); solid = a[..., 3] > 128; fill = np.asarray(im.convert('RGBa').filter(ImageFilter.GaussianBlur(6)).convert('RGBA')); a[~solid, :3] = np.where(fill[~solid, 3:4] > 2, fill[~solid, :3], (120, 90, 70)); a[..., 3] = np.where(solid, 255, 0); _I.fromarray(a).save(f'{G}/west_street.png')


if __name__ == '__main__': build(); shoot(int(sys.argv[1]) if len(sys.argv) > 1 else 1400, int(sys.argv[2]) if len(sys.argv) > 2 else 16, tuple(map(float, sys.argv[3].split(','))) if len(sys.argv) > 3 else None); print('street done')
