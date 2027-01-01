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
    M = dict(wood=tex('fine_grained_wood', 1.3, tint=(.305, .150, .076), key='weswood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.40, .205, .098), key='wesoak', nor=.4), floor=tex('old_wooden_floor_02', 2.4, tint=(.42, .235, .120), key='wesfloor', nor=.5), plank=tex('weathered_planks', 1.6, tint=(.40, .255, .160), key='wesplank', nor=.8), pine=tex('stained_pine', 1.6, tint=(.50, .290, .150), key='wespine', nor=.6), barn=tex('weathered_planks', 1.5, tint=(.46, .150, .095), key='wesbarn', nor=.8),
        block=tex('red_sandstone_wall', 2.0, tint=(.62, .44, .30), key='wesblock', nor=.9), rock=tex('rock_wall_10', 2.2, tint=(.64, .455, .325), key='wesrock', nor=1.0), dirt=tex('cracked_red_ground', 2.2, tint=(.56, .415, .295), key='wesdirt', nor=.8), sand=tex('red_sand', 3.0, tint=(.66, .36, .20), key='wessand', nor=.5),
        plaster=flat('wescream', (.80, .70, .52), .7), gold=flat('wesbrass', (.86, .59, .22), .25, 1.0), bar=flat('wesgold', (1.0, .68, .16), .22, 1.0), copper=flat('wescopper', (.80, .36, .19), .28, 1.0), iron=flat('wesiron', (.050, .048, .050), .42, .7), steel=flat('wessteel', (.52, .52, .53), .28, 1.0), dark=flat('wesdark', (.105, .100, .105), .36, .85), green=flat('wesgreen', (.030, .120, .080), .5), red=flat('wesred', (.42, .045, .028), .55), navy=flat('wesnavy', (.040, .075, .125), .6), leather=flat('wesleather', (.235, .085, .035), .5), cloth=flat('wescloth', (.70, .60, .42), .95), rope=flat('wesrope', (.55, .39, .20), .95), straw=flat('wesstraw', (.80, .58, .22), .95), black=flat('wesblack', (.012, .011, .012), .5), pane=flat('wespane', (.030, .026, .030), .08), bone=flat('wesbone', (.84, .76, .60), .6), leaf=flat('wesleaf', (.100, .230, .085), .6), clay=flat('wesclay', (.60, .245, .120), .8),
        glow=flat('wesglow', (1, .82, .52), .5, 0, (1, .66, .30), 5.0), ember=flat('wesember', (1, .32, .08), .6, 0, (1, .22, .04), 6.0), milk=flat('wesmilk', (1, .90, .74), .4, 0, (1, .74, .42), 2.4))
    for k, n, t in (('paper', 'paper.jpg', .46), ('paper2', 'paper2.jpg', .46), ('cow', 'hide.jpg', 1.5), ('cameo', 'cameo.jpg', 0), ('tin', 'tin.jpg', .75), ('mural', 'mural.jpg', 0), ('signs', 'signs.jpg', 0), ('notices', 'notices.jpg', 0), ('rug', 'rug.jpg', 0), ('mat', 'mat.jpg', 0), ('boxes', 'boxes.jpg', 1.32)): M[k] = picture('wes' + k, f'{G}/west_{n}', .85); M[k]['tile'] = t
    M['glass'] = leafy('wesglass', f'{G}/west_glass.png'); M['hide'] = M['leather']; M['brass'] = M['gold']; M['honey'] = M['oak']; M['spar'] = M['oak']; M['sack'] = M['cloth']; M['board'] = M['plank']; return M


def papered(axis, pos, a0, a1, H, M, face, gaps=(), top=.98, holes=(), bare=(), paper='paper'):
    """Wallpaper over oak panelling, with a picture rail and a carved cornice. Gaps are (from, to, height) of doorways; holes are windows."""
    wall(axis, pos, a0, a1, 0, H, M[paper], [(g0, g1, -1, h) for g0, g1, h in gaps] + list(holes), face=face); G_ = [g[:2] for g in gaps]; low = [g[:2] for g in gaps] + [h[:2] for h in holes if h[2] < top] + list(bare); panelling(axis, pos, a0, a1, face, M['wood'], top, low)
    hi = [g[:2] for g in gaps if g[2] > 2.5]; run(axis, pos, a0, a1, H - .035, .07, .090, M['wood'], face, .012, hi); run(axis, pos, a0, a1, H - .095, .05, .055, M['wood'], face, .010, hi); run(axis, pos, a0, a1, H - .135, .020, .030, M['gold'], face, .004, hi)
    for s0, s1 in runs(a0, a1, hi):
        n = max(2, round((s1 - s0) / .125))
        for i in range(n): a = s0 + (s1 - s0) * (i + .5) / n; box('dn', SZ(axis, .032, .060, .046), AX(axis, pos, face, .016, a, H - .166), M['wood'], bevel=0, grain=False)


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


def street(M, at=(1.65, -2.55, 1.62), part=None):
    """The town across the way, laid back on to its flat fronts and the dusty ground so that it has depth."""
    import weststreet as w
    a0, a1, e0, e1 = w.SEE; n, m = 110, 48; cap = 52.0; src = f'{G}/west_street.png'
    if part:      # only the piece that shows from another window, so as not to carry the whole picture twice
        im = _I.open(src); W_, H_ = im.size; k = lambda a: round((a1 - a) / (a1 - a0) * W_ / 4) * 4; p = f'{G}/west_street_{part[0]}-{part[1]}.png'; im.crop((k(part[1]), 0, k(part[0]), H_)).save(p); a0, a1, src = part[0], part[1], p; n = round(n * (a1 - a0) / 172)
    mat = leafy('westtown' + ('' if not part else str(part[0])), src); v, uv, f, far = [], [], [], []
    for j in range(m + 1):
        t = j / m; e = rad(e0 + (e1 - e0) * t)
        for i in range(n + 1):
            a = rad(a1 + (a0 - a1) * i / n); d = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))); k = cap / math.cos(e)
            if d.y < -1e-4: k = min(k, (w.YF + 1.0 - at[1]) / d.y)
            if d.z < -1e-4: k = min(k, (w.GZ - at[2]) / d.z)
            v.append(tuple(Vector(at) + d * k)); uv.append((i / n, t))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    return backcloth('town', v, f, uv, mat)


def hat(x, y, z, rot, M, mat='leather', s=1.0, tip=(0, 0), band='gold'):
    """A cowboy hat with its brim curled up at the sides."""
    R = [(0, .118), (.035, .122), (.070, .128), (.088, .116), (.094, .085), (.100, .030), (.104, .012), (.150, .006), (.190, .004), (.192, -.002), (.150, 0), (.100, .002), (0, .004)][::-1]; o = lathe('hat', R, (0, 0, 0), M[mat], seg=40, smooth=80); b = lathe('hb', [(.1015, .014), (.1045, .014), (.1020, .034), (.0990, .034)], (0, 0, 0), M[band], seg=40, smooth=80)
    for q in (o, b):
        for v in q.data.vertices:
            r = math.hypot(v.co.x, v.co.y); k = max(0, (r - .105) / .09); v.co.z += .070 * k ** 1.4 * (v.co.y / max(r, .01)) ** 2 - .020 * k * (v.co.x / max(r, .01)) ** 2; v.co.x *= 1.10; v.co.y *= .92 - .10 * k
            if v.co.z > .09: v.co.z -= .030 * math.exp(-(v.co.y / .024) ** 2) * min(1, (v.co.z - .09) / .02)
    h = join('hat', [o, b], 'static'); h.scale = (s, s, s); h.location = (x, y, z); h.rotation_euler = (rad(tip[0]), rad(tip[1]), rad(rot)); return h


def register(x, y, z, rot, M):
    """A big brass cash register with rows of round keys."""
    c, s = math.cos(rad(rot)), math.sin(rad(rot)); P = []; A = lambda o: P.append(o)
    A(box('rb', (.46, .42, .15), (0, 0, .085), M['wood'], bevel=.012)); A(box('rd', (.40, .012, .09), (0, -.214, .085), M['oak'], bevel=.005, grain=False)); A(sphere('rk', .015, (0, -.230, .085), M['gold'], seg=14)); A(box('rt', (.50, .46, .018), (0, 0, .167), M['gold'], bevel=.006, grain=False))
    prof = [(-.19, .176), (-.19, .22), (-.06, .32), (-.02, .42), (-.02, .50), (.17, .50), (.19, .47), (.19, .176)]; o = extrude('rc', prof, .42, (-.21, 0, 0), M['gold'], rot=(90, 0, 90)); A(o)
    for i in range(7):
        for j in range(4): u = (j + .5) / 4; A(lathe('ry', [(0, .012), (.014, .012), (.016, .006), (.016, 0), (0, 0)][::-1], (-.165 + i * .055, -.19 + .13 * u - .008, .22 + .10 * u + .010), M['bone' if j % 2 else 'black'], seg=14, rot=(30, 0, 0)))
    A(box('rw', (.36, .012, .085), (0, -.024, .455), M['black'], bevel=.003, grain=False)); [A(box('rn', (.060, .006, .062), (-.12 + i * .08, -.032, .455), M['bone'], bevel=.002, grain=False)) for i in range(4)]
    A(lathe('rx', [(0, 0), (.030, 0), (.030, .02), (.010, .03), (.010, .09), (0, .09)], (.215, .05, .30), M['gold'], seg=16, rot=(0, 90, 0))); A(box('rx', (.014, .020, .14), (.305, .05, .355), M['gold'], bevel=.004, grain=False)); A(sphere('rx', .022, (.325, .05, .425), M['red'], seg=14)); A(extrude('rs', [(-.20, .50), (-.16, .56), (-.06, .575), (0, .61), (.06, .575), (.16, .56), (.20, .50)], .03, (0, .09, 0), M['gold'], rot=(90, 0, 0)))
    o = join('register', P, 'static', (0, 0, 0)); o.location = (x, y, z); o.rotation_euler = (0, 0, rad(rot)); return o


def strongbox(x, y, rot, M, w=.80, d=.74, h=1.16):
    """An iron safe lined out in gold, with a brass dial and a wheel."""
    P = []; A = lambda o: P.append(o); A(box('sb', (w, d, h - .10), (0, 0, .10 + (h - .10) / 2), M['green'], bevel=.022, grain=False)); [A(lathe('sw', [(0, 0), (.055, 0), (.055, .05), (0, .05)], (i * (w / 2 - .11), j * (d / 2 - .11) + .025, .055), M['iron'], seg=18, rot=(90, 0, 0))) for i in (-1, 1) for j in (-1, 1)]; A(box('sf', (w - .02, d - .02, .05), (0, 0, .11), M['iron'], bevel=.008, grain=False))
    F = -d / 2; A(box('sd', (w - .15, .030, h - .32), (0, F - .012, .13 + (h - .10) / 2), M['green'], bevel=.010, grain=False)); zc = .13 + (h - .10) / 2
    for a, b, e in ((w / 2 - .11, (h - .32) / 2 - .035, .007), (w / 2 - .135, (h - .32) / 2 - .060, .004)):
        for q in (-1, 1): A(box('sg', (2 * a, .004, e), (0, F - .0285, zc + q * b), M['gold'], bevel=0, grain=False)); A(box('sg', (e, .004, 2 * b), (q * a, F - .0285, zc), M['gold'], bevel=0, grain=False))
    for q in (-1, 1): A(cyl('sh', .020, .16, (-w / 2 + .055, F - .014, zc + q * .26), M['gold'], seg=14))
    A(lathe('sk', [(0, .05), (.026, .05), (.030, .03), (.055, .028), (.060, .006), (.075, .004), (.075, 0), (0, 0)][::-1], (.06, F - .027, zc + .16), M['gold'], seg=32, rot=(90, 0, 0))); [A(box('st', (.003, .003, .012), (.06 + .066 * math.sin(rad(a)), F - .032, zc + .16 + .066 * math.cos(rad(a))), M['black'], bevel=0, grain=False, rot=(0, a, 0))) for a in range(0, 360, 20)]
    A(cyl('sx', .016, .05, (.06, F - .05, zc - .09), M['gold'], seg=14, rot=(90, 0, 0))); [A(box('sy', (.20, .016, .018), (.06, F - .072, zc - .09), M['gold'], bevel=.005, grain=False, rot=(0, a, 0))) for a in (0, 60, 120)]; [A(sphere('sz', .016, (.06 + .10 * math.cos(rad(a)), F - .072, zc - .09 + .10 * math.sin(rad(a))), M['gold'], seg=12)) for a in range(0, 360, 60)]
    o = join('safe', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); return o


def wallclock(axis, pos, a, z, M, face, r=.20):
    """A round wooden wall clock with Roman hour marks. It says seven o'clock: sundown."""
    A = lambda d, u, v: AX(axis, pos, face, d, a + u, z + v); R = (-90 * face, 0, 0) if axis == 'y' else (0, 90 * face, 0); lathe('cw', [(0, 0), (r, 0), (r, .030), (r - .012, .046), (r - .036, .046), (r - .044, .034), (r - .044, .026), (0, .026)], A(0, 0, 0), M['wood'], seg=44, rot=R); lathe('cf', [(0, -.004), (r - .0445, -.004), (r - .0445, 0), (0, 0)], A(.0275, 0, 0), M['bone'], seg=40, rot=R); q = 1 if (axis == 'x') == (face > 0) else -1
    for i in range(12): t = rad(i * 30); box('cm', SZ(axis, .002, .006 if i % 3 else .011, .026), A(.0285, q * (r - .066) * math.sin(t), (r - .066) * math.cos(t)), M['black'], bevel=0, grain=False, rot=(0, math.degrees(t) * q, 0) if axis == 'y' else (-math.degrees(t) * q, 0, 0))
    for t, L, w_ in ((210, .070, .011), (0, .108, .007)): b = rad(t); box('ch', SZ(axis, .003, w_, L), A(.031, q * L * .42 * math.sin(b), L * .42 * math.cos(b)), M['black'], bevel=0, grain=False, rot=(0, t * q, 0) if axis == 'y' else (-t * q, 0, 0))
    sphere('cc', .010, A(.032, 0, 0), M['gold'], seg=12)


def vaultway(x, M, W, H, face=1):
    """The wall with the round hole in it, on the office side: stone blocks, a steel ring and the dark slot the door rolls into. x is the face of the wall; the slot is behind it."""
    roundwall(x, 1, -W, W, H, M['block']); S = 1.20 / 1.14; hoop(x - .020, x + .050, MR - .002, MR + .17, M['dark']); hoop(x + .048, x + .064, MR + .010, MR + .034, M['gold']); hoop(x + .048, x + .064, MR + .134, MR + .158, M['gold'])
    A = arc(48); L = [(y, z) for y, z in A]
    for i in range(23):
        t = -2.48 + 4.96 * i / 22; y, z = (MR + .085) * math.sin(t), MZ + (MR + .085) * math.cos(t)
        if z > .06: lathe('rv', [(0, .026), (.018, .022), (.028, .008), (.030, 0), (0, 0)][::-1], (x + .049, y, z), M['steel'], seg=14, rot=(0, 90, 0))
    lathe('tn', [(1.20, 0), (1.20, .145)], (x - .165, 0, MZ), M['dark'], seg=72, rot=(0, 90, 0)); t = bpy.context.scene.objects[-1]
    X0, X1, Y0, Y1, Z0, Z1 = x - .66, x - .16, -1.25, 3.85, -.205, 2.25; slab(X0, X1, Y0, Y1, Z0, M['dark']); slab(X0, X1, Y0, Y1, Z1, M['dark'], up=False); wall('y', Y0, X0, X1, Z0, Z1, M['dark'], face=1); wall('y', Y1, X0, X1, Z0, Z1, M['dark'], face=-1)
    # both long sides of the slot are plated, with just the round hole left open, so nobody can see out round the edge of it
    r = 1.201; a = math.acos((MZ - Z0) / r); P = [(r * math.sin(t), MZ + r * math.cos(t)) for t in np.linspace(math.pi - a, a - math.pi, 72)]; O = [(Y0 - .02, Z0 - .004), (Y0 - .02, Z1 + .02), (Y1 + .02, Z1 + .02), (Y1 + .02, Z0 - .004)] + P
    for px in (x - .162, x - .657): extrude('pl', O[::-1], .006, (px, 0, 0), M['dark'], rot=(90, 0, 90), smooth=10)
    return X0, X1


def cowskin(x, y, rot, M, s=1.0):
    """A cowhide on the floor."""
    P = [(0, .98), (.16, .96), (.24, .80), (.34, .70), (.56, .86), (.68, .80), (.60, .58), (.48, .40), (.50, .10), (.52, -.20), (.50, -.42), (.66, -.66), (.74, -.86), (.60, -.92), (.42, -.72), (.24, -.74), (.07, -.80), (.03, -1.16)]; P = P + [(-a, b) for a, b in P[::-1] if a > 0]; n = len(P); Q = []
    for i in range(n):
        for t in (0, .25, .5, .75): p = [P[(i + k) % n] for k in (-1, 0, 1, 2)]; Q.append(tuple(.5 * (2 * p[1][c] + (p[2][c] - p[0][c]) * t + (2 * p[0][c] - 5 * p[1][c] + 4 * p[2][c] - p[3][c]) * t * t + (3 * p[1][c] - p[0][c] - 3 * p[2][c] + p[3][c]) * t ** 3) * s for c in (0, 1)))
    o = extrude('cow', Q[::-1], .008, (x, y, .0045), M['cow'], rot=(0, 0, rot)); return o


def chair(x, y, rot, M, m='oak'):
    """A plain spindle-back chair."""
    P = []; A = P.append; A(extrude('cs', [(.21 * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)), .205 * math.copysign(abs(math.sin(t)) ** .55, math.sin(t))) for t in np.linspace(0, 2 * math.pi, 37)[:-1]], .032, (0, 0, .445), M[m], bevel=.006))
    for i in (-1, 1):
        for j in (-1, 1): a, b = Vector((i * .145, j * .145, .435)), Vector((i * .195, j * .200, 0)); A(beam3('cl', tuple(a), tuple(b), .032, .032, M[m]))
        A(cyl('cr', .010, .34, (i * .172, 0, .20), M[m], seg=10, rot=(90, 0, 0)))
    A(cyl('cr', .010, .34, (0, .01, .20), M[m], seg=10, rot=(0, 90, 0)))
    for i in range(-3, 4): u = i / 3; A(beam3('ck', (u * .150, .165, .455), (u * .185, .245, .880), .016 if abs(i) < 3 else .028, .016 if abs(i) < 3 else .028, M[m]))
    v = []; f = []
    for i in range(13):
        u = i / 12 * 2 - 1; z0, z1 = .860, .955 - .035 * u * u; yb = .245 + .012 - .030 * u * u * 0
        for d, z in ((-.013, z0), (.013, z0), (.013, z1), (-.013, z1)): v.append((u * .215, yb + d + .018 * (z - z0) / .09 - .02 * (1 - u * u) * -1, z))
    for i in range(12): f += [(4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k) for k in range(4)]
    f += [(3, 2, 1, 0), (48, 49, 50, 51)]; t = mesh('ct', v, f, M[m], smooth=50); bm = bmesh.new(); bm.from_mesh(t.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(t.data); bm.free(); A(t)
    o = join('chair', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); return o


GROUND = -3.75      # the canyon floor, seen from the porch. The herd in vault.js runs on it.
def clumps(seed=6):
    """Where the boulders (first twelve) and the sagebrush stand: x, y, size."""
    r = random.Random(seed); P = []
    for i in range(44): a = rad(r.uniform(112, 248)); q = r.uniform(4.6, 15.6); P.append((-19.5 + q * math.cos(a), q * math.sin(a), r.uniform(.22, .55) if i < 12 else r.uniform(.14, .30)))
    return P


def apron(M, at=(-19.5, 0, 1.6), e=-19.0):
    """The nearest piece of canyon floor, as far out as where the painted one takes over, coloured to match it all the way round."""
    R = (at[2] - GROUND) / math.tan(rad(-e)); src = f'{G}/west_sky.jpg'; p = f'{G}/west_apron_vista.jpg'; n = 3072
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        from PIL import ImageFilter; _I.MAX_IMAGE_PIXELS = None; A0, A1, E0, E1 = SKY; im = np.asarray(_I.open(src).convert('RGB'), 'f4') / 255; h, w = im.shape[:2]; row = int((E1 - e) / (E1 - E0) * h); band = np.median(im[row - 26:row + 26], 0); k = 181; pad = np.pad(band, ((k, k), (0, 0)), 'edge'); med = np.stack([np.median(pad[i:i + 2 * k:9], 0) for i in range(w)]); g = np.ones(121) / 121; med = np.stack([np.convolve(np.pad(med[:, c], 60, 'edge'), g, 'valid') for c in range(3)], 1)
        yy, xx = np.mgrid[0:n, 0:n].astype('f4'); X = (xx + .5) / n * 2 - 1; Y = 1 - (yy + .5) / n * 2; r = np.hypot(X, Y); az = np.degrees(np.arctan2(Y, X)) % 360; u = np.clip((A1 - az) / (A1 - A0) * w, 0, w - 1).astype(int); rim = med[u]; mid = med.mean(0) * .95; t = np.clip(r, 0, 1)[..., None] ** 1.5; base = mid * (1 - t) + rim * t
        d = np.asarray(_I.open(os.environ['ASSETS'] + '/tex/cracked_red_ground_diff.jpg').convert('L').resize((768, 768), _I.LANCZOS), 'f4') / 255; d = np.tile(d, (4, 4)); s = np.asarray(_I.open(os.environ['ASSETS'] + '/tex/terrain_red_01_diff.jpg').convert('L').resize((512, 512), _I.LANCZOS), 'f4') / 255; s = np.tile(s, (6, 6)); big = westart.cloudy(n, n, (900, 420, 160, 60), 31); stones = np.clip((westart.cloudy(n, n, (260, 90), 5) - .50) * 5, 0, 1); f = (d / d.mean()) ** .8 * (1 + (s / s.mean() - 1) * .42 * stones) * (.84 + .32 * big); fade = np.clip((1 - r) / .16, 0, 1); f = f / f.mean(); f = 1 + (f - 1) * (.12 + .62 * fade); out = base * f[..., None]; el = -np.degrees(np.arctan2(math.tan(rad(-e)), np.maximum(r, .01))); v = (E1 - el) / (E1 - E0) * h; real = im[np.clip(v, 0, h - 1).astype(int), u]; t = np.clip((r - .74) / .20, 0, 1); t = (t * t * (3 - 2 * t) * (el > E0 + .6))[..., None]; out = out * (1 - t) + real * t        # the outer part is the painting itself, laid flat, so there's no edge to see
        from PIL import ImageDraw; sh = _I.new('L', (n, n), 0); dr = ImageDraw.Draw(sh); px = n / 2 / R; sx, sy = math.cos(rad(32)), math.sin(rad(32))
        for x, y, s_ in clumps():
            for k in range(14): q = s_ * (k * .26 - .2); w_ = s_ * (1.15 - k * .055); X0, Y0 = n / 2 + (x - at[0] + q * sx) * px, n / 2 - (y - at[1] + q * sy) * px; dr.ellipse((X0 - w_ * px, Y0 - w_ * px, X0 + w_ * px, Y0 + w_ * px), fill=255)
        out = out * (1 - .46 * np.asarray(sh.filter(ImageFilter.GaussianBlur(7)), 'f4') / 255)[..., None]; _I.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(p, quality=93)
    m = picture('westvista_apron', p, 1); N = 64; v = [(at[0], at[1], GROUND)]; uv = [(.5, .5)]; f = []
    for i in range(N + 1): a = rad(84 + 192 * i / N); v.append((at[0] + R * math.cos(a), at[1] + R * math.sin(a), GROUND)); uv.append((.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)))
    return backcloth('apron', v, [(0, i + 1, i + 2) for i in range(N)], uv, m)


def strata_(pale=''): return picture('wesstrata' + pale, f'{G}/west_strata{pale}.jpg', .95)


def cliff(M, x0=-18.84, seed=5):
    """The red cliff the old mine was dug into, curving round on both sides of the porch."""
    r = np.random.default_rng(seed); ny, nz = 76, 26; Y = np.concatenate([-np.geomspace(3.0, 27, ny // 2)[::-1], np.geomspace(3.0, 27, ny // 2)]); Z = np.linspace(GROUND - .4, 11.5, nz); k = [(r.uniform(.25, 1.5), r.uniform(.2, 1.3), r.uniform(0, 6.28), r.uniform(0, 6.28)) for _ in range(9)]; v = []
    for z in Z:
        for y in Y: d = abs(y) - 3.0; q = min(1, d / 1.2); h = sum(math.sin(a * y + c) * math.sin(b * z + e) / (1 + .6 * i) for i, (a, b, c, e) in enumerate(k)); ledge = .34 * (math.floor(z / 1.35 + .25 * math.sin(y * .4)) % 2) + .10 * math.sin(z * 5.2 + .5 * math.sin(y)); v.append((x0 - q * (.05 + .46 * abs(h) + ledge * .8 + .020 * d ** 1.75 + .16 * max(0, 1.5 - (z - GROUND)) ** 1.5), y, z))
    f = [(j * ny + i, j * ny + i + 1, (j + 1) * ny + i + 1, (j + 1) * ny + i) for j in range(nz - 1) for i in range(ny - 1) if i != ny // 2 - 1 or Z[j] > 3.2]; V = np.array(v).reshape(nz, ny, 3); arc = np.zeros((nz, ny)); arc[:, 1:] = np.cumsum(np.hypot(np.diff(V[..., 0], axis=1), np.diff(V[..., 1], axis=1)), 1); arc = np.median(arc, 0); mat = tex('rock_wall_10', 2.6, tint=(.47, .245, .165), key='wescliff', nor=1.0); me = bpy.data.meshes.new('cliff'); me.from_pydata(v, [], [q[::-1] for q in f]); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = (arc[q.vertex_index % ny] / 3.1, (v[q.vertex_index][2] + 5) / 3.1)
    o = _finish(obj('cliff', me), mat, 'move', 0, None, 50); return o


def brush(M, seed=6):
    """Real boulders and sagebrush between the porch and the painted ground."""
    r = random.Random(seed); sage = flat('wessage', (.215, .200, .095), .95); made = []
    for i, (x, y, s) in enumerate(clumps(seed)):
        big = i < 12
        for k in range(1 if big else 4):
            px, py = (x, y) if big else (x + r.uniform(-.8, .8) * s, y + r.uniform(-.8, .8) * s); z = s * (.30 if big else r.uniform(.25, .7)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if big else 1, radius=s * (1 if big else r.uniform(.45, .75)), location=(px, py, GROUND + z), rotation=(r.random() * 6, r.random() * 6, r.random() * 6)); o = bpy.context.object
            for w in o.data.vertices: w.co *= 1 + r.uniform(-.16, .12)
            o.scale = (1.3, 1.0, .75) if big else (1, 1, .8); _finish(o, strata_('_pale') if big else sage, 'static', 0, 'box', 30)
            if big:
                for l in o.data.uv_layers.active.data: l.uv = (l.uv[0] * .2 + i * .13, l.uv[1] * .125 + i * .07)
            made.append(o)
    return join('brush', made, 'move', (0, 0, 0))
