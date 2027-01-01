"""Set pieces for the Wild West Bank: papered walls over oak panelling, sash windows, the teller's cage, the round vault door, gold bars, a mine cart and barn doors on the canyon."""
from airship import *; from airship import _finish
import samurai as _sam, westart; westart.make(); from PIL import Image as _I
from ship import cask, sack, coil, tube
_sam.MZ, _sam.MR = .98, 1.14; MZ, MR = .98, 1.14      # the round door: how high its middle is, and how big the hole is
SKY = (88, 362, -34, 56)


def heavens(name, a0, a1, e0=-34, e1=56, r=60.0, at=(-19.5, 0, 1.6), px=4096, n=48, m=18):
    """A piece of the sunset canyon from a0 to a1 degrees round from +x (180 is west). Cut from the big picture so it stays sharp."""
    src = f'{G}/west_sky.jpg'; p = f'{G}/west_vista_{name}.jpg'; _I.MAX_IMAGE_PIXELS = None; A0, A1, E0, E1 = SKY
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src): im = _I.open(src); w, h = im.size; k = lambda a: round((A1 - a) / (A1 - A0) * w); q = im.crop((k(a1), round((E1 - e1) / (E1 - E0) * h), k(a0), round((E1 - e0) / (E1 - E0) * h))).convert('RGB'); q.resize((px, round(px * q.height / q.width / 4) * 4), _I.LANCZOS).save(p, quality=94)
    mat = picture('westvista_' + name, p, 1); v = []; f = []; uv = []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((at[0] + r * math.cos(e) * math.cos(a), at[1] + r * math.cos(e) * math.sin(a), at[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    return backcloth('sky_' + name, v, f, uv, mat)


def backcloth(name, v, f, uv, mat):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj(name, me); me.materials.append(mat); o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.3, tint=(.215, .104, .052), key='weswood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.40, .205, .098), key='wesoak', nor=.4), floor=tex('old_wooden_floor_02', 2.4, tint=(.42, .235, .120), key='wesfloor', nor=.5), plank=tex('weathered_planks', 1.6, tint=(.40, .255, .160), key='wesplank', nor=.8), pine=tex('stained_pine', 1.6, tint=(.50, .290, .150), key='wespine', nor=.6), barn=tex('weathered_planks', 1.5, tint=(.44, .118, .068), key='wesbarn', nor=.8),
        block=tex('red_sandstone_wall', 2.0, tint=(.58, .295, .180), key='wesblock', nor=.9), rock=tex('rock_wall_10', 2.2, tint=(.47, .225, .130), key='wesrock', nor=1.0), dirt=tex('cracked_red_ground', 2.2, tint=(.47, .245, .145), key='wesdirt', nor=.8), sand=tex('red_sand', 3.0, tint=(.66, .36, .20), key='wessand', nor=.5),
        plaster=flat('wescream', (.80, .70, .52), .7), gold=flat('wesbrass', (.86, .59, .22), .25, 1.0), bar=flat('wesgold', (1.0, .68, .16), .22, 1.0), copper=flat('wescopper', (.80, .36, .19), .28, 1.0), iron=flat('wesiron', (.050, .048, .050), .42, .7), steel=flat('wessteel', (.52, .52, .53), .28, 1.0), dark=flat('wesdark', (.105, .100, .105), .36, .85), green=flat('wesgreen', (.030, .120, .080), .5), red=flat('wesred', (.42, .045, .028), .55), navy=flat('wesnavy', (.040, .075, .125), .6), leather=flat('wesleather', (.235, .085, .035), .5), cloth=flat('wescloth', (.70, .60, .42), .95), rope=flat('wesrope', (.55, .39, .20), .95), straw=flat('wesstraw', (.80, .58, .22), .95), black=flat('wesblack', (.012, .011, .012), .5), pane=flat('wespane', (.030, .026, .030), .08), bone=flat('wesbone', (.84, .76, .60), .6), leaf=flat('wesleaf', (.100, .230, .085), .6), clay=flat('wesclay', (.60, .245, .120), .8),
        glow=flat('wesglow', (1, .82, .52), .5, 0, (1, .66, .30), 5.0), ember=flat('wesember', (1, .32, .08), .6, 0, (1, .22, .04), 6.0), milk=flat('wesmilk', (1, .90, .74), .4, 0, (1, .74, .42), 2.4))
    for k, n, t in (('paper', 'paper.jpg', .62), ('tin', 'tin.jpg', .75), ('mural', 'mural.jpg', 0), ('signs', 'signs.jpg', 0), ('notices', 'notices.jpg', 0), ('rug', 'rug.jpg', 0), ('mat', 'mat.jpg', 0), ('boxes', 'boxes.jpg', 1.32)): M[k] = picture('wes' + k, f'{G}/west_{n}', .85); M[k]['tile'] = t
    M['glass'] = leafy('wesglass', f'{G}/west_glass.png'); M['hide'] = M['leather']; M['brass'] = M['gold']; M['honey'] = M['oak']; M['board'] = M['plank']; return M


def papered(axis, pos, a0, a1, H, M, face, gaps=(), top=.98, holes=()):
    """Wallpaper over oak panelling, with a picture rail and a carved cornice. Gaps are (from, to, height) of doorways; holes are windows."""
    wall(axis, pos, a0, a1, 0, H, M['paper'], [(g0, g1, -1, h) for g0, g1, h in gaps] + list(holes), face=face); G_ = [g[:2] for g in gaps]; low = [g[:2] for g in gaps] + [h[:2] for h in holes if h[2] < top]; panelling(axis, pos, a0, a1, face, M['wood'], top, low)
    hi = [g[:2] for g in gaps if g[2] > 2.5]; run(axis, pos, a0, a1, H - .035, .07, .090, M['wood'], face, .012, hi); run(axis, pos, a0, a1, H - .095, .05, .055, M['wood'], face, .010, hi); run(axis, pos, a0, a1, H - .135, .020, .030, M['gold'], face, .004, hi)
    for s0, s1 in runs(a0, a1, hi):
        n = max(2, round((s1 - s0) / .20))
        for i in range(n): a = s0 + (s1 - s0) * (i + .5) / n; box('dn', SZ(axis, .030, .055, .045), AX(axis, pos, face, .015, a, H - .172), M['wood'], bevel=.004, grain=False)


def tinned(x0, x1, W, H, M):
    slab(x0, x1, -W, W, H, M['tin'], up=False)


def lampglobe(x, y, H, M, drop=.55, r=.115, power=16, arms=0):
    """A brass hanging lamp with a milk glass shade."""
    cyl('lr', .009, drop, (x, y, H - drop / 2), M['gold'], seg=10); lathe('lc', [(0, .03), (.055, .028), (.070, .006), (.070, 0), (0, 0)][::-1], (x, y, H - .030), M['gold'], seg=22); z = H - drop
    P = [(x, y)] if not arms else [(x + .36 * math.cos(rad(a)), y + .36 * math.sin(rad(a))) for a in np.arange(arms) * 360 / arms + 30]
    if arms: lathe('lh', [(0, .05), (.030, .045), (.055, .01), (.060, -.03), (.030, -.07), (0, -.085)][::-1], (x, y, z), M['gold'], seg=22)
    for px, py in P:
        if arms: d = Vector((px - x, py - y, 0)).normalized(); tube('la', [(x + d.x * .05, y + d.y * .05, z - .01), (x + d.x * .18, y + d.y * .18, z - .075), (x + d.x * .30, y + d.y * .30, z - .065), (px, py, z + .0)], .008, M['gold'], seg=3)
        lathe('lb', [(0, .0), (.045, 0), (.050, -.018), (.030, -.045), (0, -.050)][::-1], (px, py, z + .045 if not arms else z + .020), M['gold'], seg=20); q = sphere('lg', r, (px, py, z - r * .80 + (.0 if not arms else -.0)), M['milk'], seg=22, scale=(1, 1, .86)); q.visible_shadow = False
        lamp('POINT', (px, py, z - r * 1.0), (1, .74, .42), power, .09)


def sash(x0, x1, z0, z1, pos, M, face, d=.15, blind=.24, letters=True):
    """A sash window in a y wall, with a deep sill, a roller blind and gold letters on the glass."""
    w, h, cx = x1 - x0, z1 - z0, (x0 + x1) / 2; Y = lambda q: pos + face * q; B = lambda n, s, p, m='wood', b=.006: box(n, s, p, M[m], bevel=b, grain=False)
    for s, x in ((-1, x0), (1, x1)): B('sj', (.050, d + .03, h + .10), (x - s * .022, Y(-d / 2 + .010), (z0 + z1) / 2)); B('sa', (.095, .030, h + .20), (x + s * .045, Y(.014), (z0 + z1) / 2 + .02))
    B('sh', (w, d + .03, .050), (cx, Y(-d / 2 + .010), z1 - .022)); B('sH', (w + .24, .050, .125), (cx, Y(.022), z1 + .065), b=.010); B('sc', (w + .29, .070, .030), (cx, Y(.032), z1 + .140), b=.008); B('ss', (w + .28, d + .13, .045), (cx, Y(-d / 2 + .060), z0 + .004), b=.012); B('sp', (w + .20, .026, .100), (cx, Y(.012), z0 - .068))
    zm = z0 + h * .50
    for (a, b, y) in ((z0 + .02, zm + .022, -d * .48), (zm - .022, z1 - .04, -d * .76)):
        for s, x in ((-1, x0 + .050), (1, x1 - .050)): B('sf', (.048, .034, b - a), (x, Y(y), (a + b) / 2), b=.004)
        for z in (a + .024, b - .024): B('sf', (w - .10, .034, .048), (cx, Y(y), z), b=.004)
        B('sm', (.022, .026, b - a), (cx, Y(y), (a + b) / 2), b=.003)
    if blind: cyl('bl', .026, w - .09, (cx, Y(-.030), z1 - .075), M['cloth'], seg=16, rot=(0, 90, 0)); B('bc', (w - .12, .006, blind), (cx, Y(-.014), z1 - .070 - blind / 2), 'cloth', .001); B('bb', (w - .11, .014, .020), (cx, Y(-.014), z1 - .070 - blind)); cyl('bt', .0022, .12, (cx, Y(-.014), z1 - .14 - blind), M['rope'], seg=6); sphere('bq', .010, (cx, Y(-.014), z1 - .205 - blind), M['gold'], seg=10)
    if letters: o = plane('gl', w - .16, (w - .16) * .5, (cx, Y(-d * .72 + .001), z0 + h * .27), M['glass'], 'dyn', rot=(0, 0, 0 if face < 0 else 180)); o['nobake'] = 1; o.visible_diffuse = o.visible_glossy = False


def bars(x, y, z, rot, nx, ny, nz, M, seed=1):
    """A stack of gold bars, each layer crossing the last."""
    r = random.Random(seed); L, W_, H_ = .250, .085, .050; c, s = math.cos(rad(rot)), math.sin(rad(rot)); O = []
    for k in range(nz):
        a, b = (nx, ny) if k % 2 == 0 else (nx, ny); turn = 90 * (k % 2); n1, n2 = (ny * 3, nx) if k % 2 == 0 else (nx * 3, ny)
        for i in range(n1):
            for j in range(n2):
                if k == nz - 1 and r.random() < .28: continue
                u, v = (i - (n1 - 1) / 2) * (W_ + .004), (j - (n2 - 1) / 2) * (L + .006); X, Y = (v, u) if k % 2 == 0 else (u, v); an = rot + turn + r.uniform(-1.6, 1.6)
                P = [(-L / 2, -W_ / 2, 0), (L / 2, -W_ / 2, 0), (L / 2, W_ / 2, 0), (-L / 2, W_ / 2, 0), (-L / 2 + .012, -W_ / 2 + .012, H_), (L / 2 - .012, -W_ / 2 + .012, H_), (L / 2 - .012, W_ / 2 - .012, H_), (-L / 2 + .012, W_ / 2 - .012, H_)]; q, w = math.cos(rad(an)), math.sin(rad(an)); ox, oy = x + X * c - Y * s, y + X * s + Y * c
                O.append(mesh('bar', [(ox + p[0] * q - p[1] * w, oy + p[0] * w + p[1] * q, z + k * (H_ + .0015) + p[2]) for p in P], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], M['bar']))
    for o in O:
        md = o.modifiers.new('b', 'BEVEL'); md.width = .0045; md.segments = 1; select([o]); bpy.ops.object.modifier_apply(modifier='b'); bpy.ops.object.shade_smooth_by_angle(angle=rad(35))


def pallet(x, y, rot, M, w=1.0, d=.62): c, s = math.cos(rad(rot)), math.sin(rad(rot)); [box('pl', (w, .085, .020), (x - s * (j - 2) * (d - .085) / 4, y + c * (j - 2) * (d - .085) / 4, .090), M['plank'], bevel=.003, rot=(0, 0, rot), grain=False) for j in range(5)]; [box('pb', (.075, d - .01, .080), (x + c * i * (w / 2 - .06), y + s * i * (w / 2 - .06), .040), M['plank'], bevel=.004, rot=(0, 0, rot), grain=False) for i in (-1, 0, 1)]


def notice(i, axis, pos, a, z, M, face, s=.34, tilt=0, back=True):
    """One of the four pinned notices."""
    rot = {('y', -1): 0, ('y', 1): 180, ('x', 1): 90, ('x', -1): -90}[(axis, face)]; u, v = i % 2 * .5, .5 - i // 2 * .5; d = .004
    if back: box('nb', SZ(axis, .014, s + .05, s + .05), AX(axis, pos, face, .007, a, z), M['wood'], bevel=.003, grain=False); d = .0152
    plane('nt', s, s, AX(axis, pos, face, d, a, z), M['notices'], rot=(0, 0, rot), uv=(u + .002, v + .002, u + .498, v + .498)); [sphere('np', .006, AX(axis, pos, face, d + .003, a + q * s * .44, z + s * .44), M['gold'], seg=10) for q in (-1, 1)]


def cactus(x, y, z, M, s=1.0, arms=((.34, 1, .30), (.46, -1, .22)), pot=True):
    """A ribbed cactus in a clay pot."""
    if pot: lathe('cp', [(0, .02), (.10 * s, .02), (.095 * s, 0), (.080 * s, 0), (.125 * s, .17 * s), (.140 * s, .17 * s), (.140 * s, .205 * s), (.120 * s, .205 * s), (.118 * s, .175 * s), (0, .175 * s)], (x, y, z), M['clay'], seg=26)
    def rib(P, r):
        v = []; f = []; n = 20; P = [Vector(p) for p in P]; K = len(P)
        for i, p in enumerate(P):
            d = (P[min(K - 1, i + 1)] - P[max(0, i - 1)]).normalized(); u = d.orthogonal().normalized() if abs(d.z) < .5 else (Vector((1, 0, 0)) - d * d.x).normalized(); w = d.cross(u); q = r * (1 if i < K - 3 else (.86, .60, .12)[i - K + 3])
            for j in range(n): t = 2 * math.pi * j / n; v.append(tuple(p + (u * math.cos(t) + w * math.sin(t)) * q * (1 if j % 2 else .84)))
        for i in range(K - 1):
            for j in range(n): f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        f.append(tuple((K - 1) * n + j for j in range(n))); mesh('ct', v, f, M['leaf'], smooth=50)
    b = z + (.16 * s if pot else -.05); h = .86 * s; rib([(x, y, b + h * i / 9) for i in range(8)] + [(x, y, b + h * .83), (x, y, b + h * .87), (x, y, b + h * .89)], .068 * s)
    for t, q, L in arms: a = b + h * t; e = .17 * s; rib([(x + q * .03 * s, y, a), (x + q * .09 * s, y, a + .005 * s), (x + q * e * .9, y, a + .03 * s), (x + q * e, y, a + .08 * s), (x + q * e, y, a + .14 * s), (x + q * e, y, a + L * s), (x + q * e, y, a + (L + .035) * s), (x + q * e, y, a + (L + .05) * s)], .044 * s)


def minecart(x, y, rot, M, fill=True, s=1.0):
    """An iron-bound ore cart."""
    c, n = math.cos(rad(rot)), math.sin(rad(rot)); L = lambda a, b, z: (x + (a * c - b * n) * s, y + (a * n + b * c) * s, z * s); R3 = (0, 0, rot); w, d, h = .96, .62, .46
    for q in (-1, 1): box('mc', (w * s, .034 * s, h * s), L(0, q * d / 2, .30 + h / 2), M['plank'], bevel=.004, rot=(q * -9, 0, rot), grain=False); box('mc', (.034 * s, (d + .03) * s, h * s), L(q * w / 2, 0, .30 + h / 2), M['plank'], bevel=.004, rot=R3, grain=False)
    box('mf', ((w - .02) * s, (d - .05) * s, .04 * s), L(0, 0, .31), M['plank'], bevel=.003, rot=R3, grain=False); [box('mi', (.040 * s, (d + .12) * s, .018 * s), L(a, 0, .30 + h + .004), M['iron'], bevel=.003, rot=R3, grain=False) for a in (-w / 2 - .004, w / 2 + .004)]; [box('mi', ((w + .05) * s, .040 * s, .018 * s), L(0, q * (d / 2 + .040), .30 + h + .004), M['iron'], bevel=.003, rot=R3, grain=False) for q in (-1, 1)]
    for a in (-.30, .30):
        cyl('ma', .020 * s, (d + .06) * s, L(a, 0, .17), M['iron'], seg=10, rot=(90, 0, rot)); [lathe('mw', [(0, 0), (.13 * s, 0), (.155 * s, .004), (.155 * s, .014), (.130 * s, .018), (.130 * s, .042), (.045 * s, .042), (.045 * s, .058), (0, .058)], L(a, q * (d / 2 - .09), .155), M['iron'], seg=26, rot=(-90 * q, 0, rot)) for q in (-1, 1)]; [box('mu', (.05 * s, .05 * s, .14 * s), L(a, q * .17, .25), M['iron'], bevel=.004, rot=R3, grain=False) for q in (-1, 1)]
    if fill:
        r = random.Random(5)
        for i in range(44): a, b = r.uniform(-.40, .40), r.uniform(-.24, .24); z = .30 + h - .03 + .12 * (1 - (a / .45) ** 2) * (1 - (b / .30) ** 2) + r.uniform(-.02, .02); q = r.uniform(.045, .085) * s; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=q, location=L(a, b, z), rotation=(r.random() * 6, r.random() * 6, 0)); o = bpy.context.object; _finish(o, M['bar'] if r.random() < .22 else M['rock'], 'static', 0, 'box', None)


def timber(x, W, H, M, t=.20):
    """A pit prop: two posts and a cap, a bit crooked."""
    for q in (-1, 1): box('tp', (t, t, H - t), (x, q * (W - t / 2 - .01), (H - t) / 2), M['plank'], bevel=.014, rot=(0, 0, 2 * q)); box('tb', (t * .6, .62, t * .55), (x, q * (W - .40), H - .46), M['plank'], bevel=.008, rot=(q * 48, 0, 0), grain=False); [cyl('tn', .012, .012, (x + d_ * .05, q * (W - t - .014), H - .10 - .06 * k), M['iron'], seg=8, rot=(90, 0, 0)) for d_ in (-1, 1) for k in (0, 1)]
    box('tc', (t * 1.1, 2 * W - .01, t), (x, 0, H - t / 2), M['plank'], bevel=.014)


def strong(name, x, face, M, r=1.18, t=.28):
    """The great round door. Its front faces along x; its middle is at (x, 0, MZ)."""
    R = (0, 90 * face, 0); m = []; A = lambda d: (x + face * d, 0, MZ); D = lambda n, p, d, mt, s=64: m.append(lathe(n, p, A(d), M[mt], 'move', seg=s, rot=R))
    D('vd', [(0, 0), (r - .02, 0), (r, .02), (r, t - .05), (r - .035, t - .015), (r - .05, t - .010), (r - .16, t - .010), (r - .18, t - .045), (r - .48, t - .045), (r - .50, t - .010), (r - .53, t), (r - .80, t), (r - .83, t - .03), (0, t - .03)], 0, 'steel')
    D('vr', [(r - .165, t - .004), (r - .155, t + .012), (r - .125, t + .012), (r - .115, t - .004)], 0, 'gold'); D('vs', [(r - .545, t - .002), (r - .540, t + .014), (r - .515, t + .014), (r - .505, t - .004)], 0, 'gold')
    for i in range(16): a = rad(i * 22.5); m.append(lathe('vb', [(0, .030), (.026, .026), (.034, .010), (.036, 0), (0, 0)][::-1], (x + face * (t - .010), (r - .085) * math.sin(a), MZ + (r - .085) * math.cos(a)), M['gold'], 'move', seg=14, rot=R))
    for i in range(8):      # the bolts that slide out, in brass collars
        a = rad(i * 45 + 22.5); p = lambda q, d: (x + face * d, q * math.sin(a), MZ + q * math.cos(a)); m.append(cyl('vk', .026, .30, p(r - .33, t - .012), M['dark'], 'move', seg=14, rot=(-math.degrees(a), 0, 0))); [m.append(cyl('vc', .040, .045, p(r - .33 + q, t - .012), M['gold'], 'move', seg=16, rot=(-math.degrees(a), 0, 0))) for q in (-.115, .115)]
    o = join(name, m, 'move', (x, 0, MZ)); return o


def spokes(name, x, face, M, r=.36):
    """The wheel in the middle of the vault door."""
    R = (0, 90 * face, 0); m = [cyl('wa', .050, .13, (x + face * .045, 0, MZ), M['gold'], 'move', seg=22, rot=R), lathe('wh', [(0, .05), (.040, .046), (.072, .020), (.076, 0), (0, 0)][::-1], (x + face * .100, 0, MZ), M['gold'], 'move', seg=26, rot=R)]; bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.021, major_segments=56, minor_segments=14, location=(x + face * .105, 0, MZ), rotation=(0, rad(90), 0)); t = bpy.context.object; _finish(t, M['gold'], 'move', 0, 'box', 60); m.append(t)
    for i in range(6): a = rad(i * 60); L = r + .10; m.append(cyl('ws', .0135, L, (x + face * .105, L / 2 * math.sin(a), MZ + L / 2 * math.cos(a)), M['gold'], 'move', seg=12, rot=(-math.degrees(a), 0, 0))); m.append(lathe('wk', [(0, 0), (.016, .004), (.026, .030), (.024, .060), (.014, .082), (0, .088)], (x + face * .105, (L - .01) * math.sin(a), MZ + (L - .01) * math.cos(a)), M['red'], 'move', seg=16, rot=(-math.degrees(a), 0, 0)))
    return join(name, m, 'move', (x + face * .105, 0, MZ))


def sundown(power=5.0, soft=1.4):
    """The low sun in the south-west, the same way the canyon is lit."""
    o = lamp('SUN', (0, 0, 5), (1, .62, .32), power, angle=soft); aim(o, tuple(np.array((0, 0, 5)) - np.array((math.cos(rad(215)) * math.cos(rad(15)), math.sin(rad(215)) * math.cos(rad(15)), math.sin(rad(15)))))); return o
