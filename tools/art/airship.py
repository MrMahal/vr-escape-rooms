"""Set pieces for the Sky Airship: varnished walls, slanting promenade windows, girder ribs, gas cells, tub chairs, trunks, and the cloud sea outside."""
from samurai import *; from samurai import _finish
from ship import sack as _sack, coil, shipwheel
import airart; airart.make()
from PIL import Image as _I
S3 = .50; Z0, Z1 = .92, 2.32      # how far the promenade windows lean out, and their bottom and top


def heavens(name, a0, a1, e0=-58, e1=50, r=34.0, at=(-11, 0, 1.6), px=4096, n=48, m=18):
    """A piece of the sky from a0 to a1 degrees round from +x. Cut from the big photograph so it stays sharp."""
    src = f'{G}/air_sky.jpg'; p = f'{G}/air_sky_{name}.jpg'; _I.MAX_IMAGE_PIXELS = None
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        im = _I.open(src); w, h = im.size; k = lambda a: round((360 - a) / 360 * w); q = im.crop((k(a1), round((90 - e1) / 180 * h), k(a0), round((90 - e0) / 180 * h))); q = q.convert('RGB').resize((px, round(px * q.height / q.width / 4) * 4), _I.LANCZOS); a = (np.asarray(q, 'f4') / 255) ** 1.50; l = a.mean(-1, keepdims=True); airart.rgb(l + (a - l) * 1.28).save(p, quality=95)   # deeper, as the game shows plain pictures a little pale
    mat = picture('airsky_' + name, p, 1); v = []; f = []; uv = []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((at[0] + r * math.cos(e) * math.cos(a), at[1] + r * math.cos(e) * math.sin(a), at[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    me = bpy.data.meshes.new('sky'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj('sky_' + name, me); me.materials.append(mat); o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o


def mats():
    M = dict(wood=tex('lacquered_cherry_wood', 1.3, tint=(.235, .105, .050), key='airdark', nor=.4), honey=tex('lacquered_cherry_wood', 1.2, tint=(.62, .375, .180), key='airhoney', nor=.35), boards=tex('lacquered_cherry_wood', 1.2, tint=(.47, .255, .115), key='airboards', nor=.35), floor=tex('herringbone_parquet', 1.9, tint=(.50, .325, .19), key='airfloor', nor=.5), alu=flat('airalum', (.60, .625, .61), .36, .5), deck=tex('metal_plate', 1.2, tint=(.225, .255, .265), key='airdeck', nor=.8), velvet=tex('velour_velvet', .7, tint=(.050, .245, .265), key='airvelvet', nor=.6), hide=tex('brown_leather', .8, tint=(.42, .20, .10), key='airhide', nor=.8), trunk=tex('brown_leather', .9, tint=(.30, .155, .085), key='airtrunk', nor=.8), rope=flat('airrope', (.58, .45, .27), .9), sack=tex('hessian_230', .5, tint=(.64, .54, .38), key='airsack', nor=.9),
        plaster=flat('aircream', (.86, .80, .665), .55), white=flat('airwhite', (.90, .87, .79), .4), gold=flat('airbrass', (.84, .57, .22), .24, 1.0), copper=flat('aircopper', (.82, .38, .21), .24, 1.0), teal=flat('airteal', (.024, .135, .160), .22), coral=flat('aircoral', (.60, .135, .075), .28), black=flat('airblack', (.020, .022, .026), .3), iron=flat('airiron', (.075, .080, .088), .4, .8), steel=flat('airsteel', (.52, .54, .55), .3, 1.0), glow=flat('airglow', (1, .90, .70), .5, 0, (1, .76, .44), 2.4), dusk=flat('airdusk', (.50, .36, .42), .2, 0, (.86, .58, .56), .8), glass=flat('airglass', (.7, .85, .9), .05), leafy=flat('airleaf', (.10, .25, .085), .6), tan=flat('airtan', (.56, .37, .20), .7))
    M['canvas'] = picture('aircanvas', f'{G}/air_canvas.png', .9); M['canvas']['tile'] = 1.6; M['carpet'] = picture('aircarpet', f'{G}/air_carpet.jpg', .95); M['labels'] = picture('airlabels', f'{G}/air_labels.png', .7); M['plate'] = picture('airplate', f'{G}/air_plate.png', .35, .6); M['poster'] = picture('airposter', f'{G}/air_poster.jpg', .6); M['map0'] = picture('airmap0', f'{G}/air_map0.jpg', .6); M['map1'] = picture('airmap1', f'{G}/air_map1.jpg', .6)
    M['spar'] = M['wood']; M['brass'] = M['gold']; return M


def beam3(name, p, q, w, d, mat, kind='static', up=(0, 0, 1), bevel=.004):
    """A squared bar from p to q, w across and d deep."""
    p, q = Vector(p), Vector(q); z = (q - p); L = z.length; z.normalize(); x = Vector(up).cross(z); x = x.normalized() if x.length > 1e-4 else Vector((1, 0, 0)); y = z.cross(x); o = box(name, (w, d, L), (0, 0, 0), mat, kind, bevel=bevel, grain=False); T = Matrix((x, y, z)).transposed().to_4x4(); T.translation = (p + q) / 2; o.data.transform(T @ o.matrix_basis); o.matrix_basis = Matrix(); return o


def promenade(x0, x1, n, M, s=-1, W=W3, frame='wood', rail=True, z0=Z0, z1=Z1, lean=S3, ends=True):
    """Windows that lean outwards so you can look straight down at the clouds. s says which side: -1 is south."""
    m = M[frame]; y0, y1 = s * W, s * (W + lean); P = lambda x, t, k=0: (x, y0 + (y1 - y0) * t + 0 * k, z0 + (z1 - z0) * t)
    slab(x0, x1, min(y0, y1), max(y0, y1), z1, M['plaster'], up=False, name='sof'); box('sil', (x1 - x0, .20, .045), ((x0 + x1) / 2, y0 - s * .055, z0 - .015), m, bevel=.010); box('sir', (x1 - x0, .030, .060), ((x0 + x1) / 2, y0 + s * .010, z0 + .030), M['gold'], bevel=.004, grain=False)
    for i in range(n + 1): x = x0 + (x1 - x0) * i / n; w = .085 if i in (0, n) else .055; x = min(max(x, x0 + w / 2), x1 - w / 2); beam3('mul', P(x, 0), P(x, 1), w, .075, m, up=(1, 0, 0)); beam3('mub', tuple(np.array(P(x, .02)) - np.array((0, s * .042, 0))), tuple(np.array(P(x, .985)) - np.array((0, s * .042, 0))), .010, .012, M['gold'], up=(1, 0, 0), bevel=.002)
    for t, w in ((.012, .05), (.70, .032), (.985, .06)): beam3('hrz', P(x0, t), P(x1, t), .055, w, m, up=(0, -(z1 - z0), s * lean) if s > 0 else (0, (z1 - z0), lean))
    if ends:
        for x, f in ((x0, 1), (x1, -1)): v = [(x, y0, z0), (x, y0, z1), (x, y1, z1)]; mesh('tri', v, [(0, 1, 2) if (f * s > 0) else (0, 2, 1)], m)
    if rail:
        k = max(2, round((x1 - x0) / 1.2)); cyl('hr', .017, x1 - x0 - .16, ((x0 + x1) / 2, y0 - s * .125, z0 + .105), M['gold'], seg=14, rot=(0, 90, 0))
        for i in range(k + 1): x = x0 + .12 + (x1 - x0 - .24) * i / k; cyl('hp', .010, .11, (x, y0 - s * .125, z0 + .052), M['gold'], seg=10); lathe('hpb', [(0, 0), (.026, 0), (.020, .012), (0, .014)], (x, y0 - s * .125, z0 + .008), M['gold'], seg=14)
        for q in (x0 + .08, x1 - .08): sphere('he', .024, (q, y0 - s * .125, z0 + .105), M['gold'], seg=12)


def girder(x, M, W=W3, H=2.95, z=2.34, mat='wood', t=.075, low=1.05, thin=.11, nh=4):
    """An arched rib with round holes in it to save weight, the way real airships had them."""
    N = 14; inner = [(W - .085 - (low - .085) * (1 - math.cos(math.pi / 2 * i / N)), z + (H - thin - z) * math.sin(math.pi / 2 * i / N)) for i in range(N + 1)]; O = [(W, z), (W, H), (-W, H), (-W, z)] + [(-a, b) for a, b in inner] + inner[::-1]; holes = []
    for s in (-1, 1):
        for i in range(nh): u = (i + .75) / (nh + .55); a = math.pi / 2 * u; px, pz = W - .085 - (low - .085) * (1 - math.cos(a)), z + (H - thin - z) * math.sin(a); cx, cz = W - .02, H - .02; dx, dz = cx - px, cz - pz; k = .46; r = min(.40 * abs(dx) * .62, .40 * abs(dz) * .62, .085, math.hypot(dx, dz) * .30); (holes.append(circle(max(r, .016), 14, s * (px + dx * k), pz + dz * k)) if r > .020 else None)
    return extrude('rib', O, t, (x, 0, 0), M[mat], rot=(90, 0, 90), holes=holes, smooth=30)


def opal(x, y, z, M, r=.13, power=16, drop=.16, col=(1, .76, .46)):
    """A milk-glass globe hung from the ceiling."""
    cyl('ow', .010, drop, (x, y, z - drop / 2), M['gold'], seg=10); lathe('oc', [(0, .022), (.052, .018), (.062, 0), (0, 0)][::-1], (x, y, z - .022), M['gold'], seg=22); lathe('ob', [(0, .040), (r * .52, .034), (r * .60, 0), (r * .50, -.012), (0, -.012)][::-1], (x, y, z - drop - .02), M['gold'], seg=26); c = z - drop - .02 - r * .86; sphere('og', r, (x, y, c), M['glow'], seg=26, scale=(1, 1, .92)); ring(r * 1.012, .012, -.006, (x, y, c), M['gold'], h=.012, seg=30); sphere('ok', .014, (x, y, c - r * .92 - .006), M['gold'], seg=10); lamp('POINT', (x, y, c - r - .10), col, power, .13)


def bracket(axis, pos, a, z, face, M, r=.075, power=6):
    """A wall lamp with a little opal globe."""
    q = lambda d, zz: AX(axis, pos, face, d, a, zz); lathe('bk', [(0, 0), (.058, 0), (.050, .016), (.020, .022), (0, .022)], q(0, z), M['gold'], seg=20, rot=(0, 90 * face, 0) if axis == 'x' else (-90 * face, 0, 0)); tube('ba', [q(.02, z), q(.10, z - .035), q(.135, z + .02)], .009, M['gold'], 8); lathe('bc', [(0, 0), (.040, .004), (.046, .026), (.030, .030), (0, .030)], q(.135, z + .015), M['gold'], seg=18); sphere('bg', r, q(.135, z + .040 + r * .92), M['glow'], seg=20); lamp('POINT', q(.27, z + .22), (1, .74, .44), power, .08)


def tub(x, y, rot, M, cloth_='velvet', wood='wood'):
    """A round-backed club chair."""
    R = lambda a, b: (x + a * math.cos(rad(rot)) - b * math.sin(rad(rot)), y + a * math.sin(rad(rot)) + b * math.cos(rad(rot))); lathe('tf', [(0, .045), (.30, .045), (.315, .060), (.315, .12), (0, .12)], (x, y, 0), M[wood], seg=30); [cyl('tl', .022, .05, (*R(.22 * a, .20 * b), .025), M['gold'], seg=12) for a in (-1, 1) for b in (-1, 1)]
    lathe('ts', [(0, 0), (.30, 0), (.318, .03), (.318, .12), (.29, .165), (.15, .185), (0, .19)], (x, y, .12), M[cloth_], seg=34, smooth=60); band(x, y, rot, .12, .385, .375, .46, 62, 298, M[cloth_], flare=.0, t=.085, n=26); band(x, y, rot, .575, .395, .385, .030, 60, 300, M[wood], flare=0, t=.105, n=26)
    for a in (61, 299): u = rad(a); px, py = R(.343 * math.sin(u), -.333 * math.cos(u)); box('ta', (.105, .030, .49), (px, py, .355), M[wood], bevel=.008, rot=(0, 0, rot + a), grain=False)


def trunk(at, size, rot, M, lab=None, strap=True, mat='trunk'):
    """A travelling trunk with brass corners."""
    x, y, z = at; w, d, h = size; R3 = (0, 0, rot); L = lambda a, b, c: (x + a * math.cos(rad(rot)) - b * math.sin(rad(rot)), y + a * math.sin(rad(rot)) + b * math.cos(rad(rot)), z + c); box('tk', (w, d, h), L(0, 0, h / 2), M[mat], bevel=.018, rot=R3); box('tkl', (w + .008, d + .008, .012), L(0, 0, h * .70), M['black'], bevel=.003, rot=R3, grain=False)
    for i in (-1, 1):
        if strap: box('tks', (.050, d + .014, h + .014), L(i * w * .27, 0, h / 2), M['hide'], bevel=.006, rot=R3, grain=False); box('tkb', (.060, .012, .045), L(i * w * .27, -d / 2 - .010, h * .60), M['gold'], bevel=.004, rot=R3, grain=False)
        for j in (-1, 1):
            for k in (0, 1): box('tkc', (.050, .050, .050), L(i * (w / 2 - .021), j * (d / 2 - .021), .021 + k * (h - .042)), M['gold'], bevel=.012, rot=R3, grain=False)
    tube('tkh', [L(-.07, -d / 2, h * .82), L(-.055, -d / 2 - .035, h * .80), L(.055, -d / 2 - .035, h * .80), L(.07, -d / 2, h * .82)], .010, M['hide'], 8)
    if lab is not None: u, v = lab % 2 * .5, .5 - lab // 2 * .5; plane('tkp', .20, .10, L(0, -d / 2 - .0022, h * .38), M['labels'], rot=(0, 0, rot), uv=(u + .003, v + .006, u + .497, v + .494))


def cells(x0, x1, W, z, M, nx, ny, sag=.30, mat='canvas'):
    """Gas bags pressing down between the girders: soft bulges of canvas with rope over them."""
    dx, dy = (x1 - x0) / nx, 2 * W / ny; n = 9
    for i in range(nx):
        for j in range(ny):
            v = []; f = []; uv = []
            for a in range(n + 1):
                for b in range(n + 1): u, w = a / n * 2 - 1, b / n * 2 - 1; k = (math.cos(u * math.pi / 2) ** .55) * (math.cos(w * math.pi / 2) ** .55); v.append((x0 + dx * (i + a / n), -W + dy * (j + b / n), z - sag * k))
            for a in range(n):
                for b in range(n): k = a * (n + 1) + b; f.append((k, k + 1, k + n + 2, k + n + 1))
            mesh('cell', v, f, M[mat], smooth=60)
            for u in (.33, .67):
                H = lambda s, t: z - sag * (math.cos((s * 2 - 1) * math.pi / 2) ** .55) * (math.cos((t * 2 - 1) * math.pi / 2) ** .55) - .006
                tube('net', [(x0 + dx * (i + u), -W + dy * (j + t / 12), H(u, t / 12)) for t in range(13)], .0065, M['rope'], 6); tube('net', [(x0 + dx * (i + t / 12), -W + dy * (j + u), H(t / 12, u)) for t in range(13)], .0065, M['rope'], 6)


def envelope(M, x0=-30, x1=14):
    """The belly of the great gas bag overhead, seen through the windows when you look up."""
    p = f'{G}/air_belly.jpg'
    if not os.path.exists(p):
        w, h = 1024, 512; y = np.linspace(-1, 1, h)[:, None]; x = np.arange(w)[None]; a = np.zeros((h, w, 3), 'f4'); st = (np.abs(y) < .34)[..., None]; a[:] = np.where(st, (.86, .74, .52), (.60, .17, .10)); sh = .40 + .60 * np.clip(-y * .75 + .42, 0, 1) ** 1.2; a *= sh[..., None] * (1 - .16 * np.exp(-((x % 128 - 64) / 3.0) ** 2))[..., None] * (.97 + .05 * airart.noise(w, h, 40, 3))[..., None]; a += np.array((.30, .13, .03)) * np.clip(-y - .15, 0, 1)[..., None] ** 1.5; airart.rgb(a).save(p, quality=94)
    m = picture('airbelly', p, 1); R = 9.0; zc = 3.35 + R; n, k = 16, 30; v = []; f = []; uv = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; e = abs((x - (x0 + x1) / 2) / ((x1 - x0) / 2)); r = R * math.sqrt(max(.03, 1 - e ** 3.2))
        for j in range(k + 1): t = rad(-82 + 164 * j / k); v.append((x, r * math.sin(t), zc - r * math.cos(t))); uv.append((i / n * 4, j / k))
    for i in range(n):
        for j in range(k): q = i * (k + 1) + j; f.append((q, q + 1, q + k + 2, q + k + 1))
    me = bpy.data.meshes.new('belly'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj('belly', me); me.materials.append(m); o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o


def pod(x, y, z, M, L=1.9, r=.42, blade=1.15, turn=20):
    """An engine pod out in the open air, with its propeller standing still. Its nose points forward (-x)."""
    sh = lambda t: r * float(np.interp(t, (0, .02, .14, .36, .66, .93, 1), (0, .45, .86, 1, .92, .5, 0)))
    lathe('pd', [(0, 0), (r * .45, .02), (r * .86, L * .14), (r, L * .36), (r * .92, L * .66), (r * .5, L * .93), (0, L)], (x, y, z), M['white'], seg=30, rot=(0, 90, 0), smooth=50); lathe('ps', [(0, -.26), (.07, -.20), (.105, -.06), (.11, .03), (0, .03)], (x, y, z), M['gold'], seg=20, rot=(0, 90, 0))
    for t, w, m in ((.17, .045, 'gold'), (.50, .17, 'coral'), (.62, .035, 'gold')): lathe('pr', [(sh(t), L * t), (sh(t) + .008, L * t + .004), (sh(t + w / L) + .008, L * t + w - .004), (sh(t + w / L), L * t + w)], (x, y, z), M[m], seg=30, rot=(0, 90, 0), smooth=50)
    for i in range(3):
        a = rad(turn + 120 * i); v = []; f = []; N = 10
        for j in range(N + 1): t = j / N; q = .06 + (blade - .06) * t; w = .035 + .105 * math.sin(math.pi * min(1, t * .86 + .10)) ** .8; tw = rad(56 - 42 * t); [v.append((x - .10 + s * w * math.sin(tw) * .8, y + q * math.sin(a) + s * w * math.cos(tw) * math.cos(a), z + q * math.cos(a) - s * w * math.cos(tw) * math.sin(a))) for s in (-1, 1)]
        for j in range(N): f += [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)]
        o = mesh('pb', v, f, M['wood'], smooth=60); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .018; md.offset = 0; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s')
    q = -1 if y < 0 else 1       # two struts up to the side of the ship, which is what really holds it on
    for a in (-.42, .42): beam3('pst', (x + L * .45 + a * .5, y - q * r * .25, z + r * .80), (x + L * .45 + a, q * (W3 + .024), 2.50), .05, .05, M['white'])
    beam3('pst', (x + L * .45, y - q * r * .8, z - r * .3), (x + L * .45, q * (W3 + .024), .30), .05, .05, M['white'])


def board(axis, pos, a, z, w, h, M, face, d=.062, mat='wood', edge='gold'):
    """A backing board for a puzzle that the game draws. Returns how far out its front is."""
    box('bb', SZ(axis, d, w, h), AX(axis, pos, face, d / 2, a, z), M[mat], bevel=.010, grain=False)
    for q in (-1, 1): box('be', SZ(axis, d + .010, w + .04, .030), AX(axis, pos, face, (d + .010) / 2, a, z + q * h / 2), M[edge], bevel=.005, grain=False); box('be', SZ(axis, d + .009, .030, h), AX(axis, pos, face, (d + .009) / 2, a + q * w / 2, z), M[edge], bevel=.005, grain=False)
    for i in (-1, 1):
        for j in (-1, 1): sphere('bn', .020, AX(axis, pos, face, d + .008, a + i * w / 2, z + j * h / 2), M[edge], seg=12, scale=(.6, 1, 1) if axis == 'x' else (1, .6, 1))
    return d


def sunlight(power=5.2, soft=1.6):
    """Low golden light, from ahead and a little to the left."""
    o = lamp('SUN', (0, 0, 5), (1, .66, .36), power, angle=soft); aim(o, tuple(np.array((0, 0, 5)) - np.array((math.cos(rad(210)) * math.cos(rad(13)), math.sin(rad(210)) * math.cos(rad(13)), math.sin(rad(13)))))); return o
