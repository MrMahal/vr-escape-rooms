"""Set pieces for the Samurai Castle: timber-framed walls, paper screens, straw mats, suits of armour, tiled eaves, stone lanterns and a cherry tree."""
from mus import *; from mus import _finish
from giant import dome
from jungle import vine
import samart; samart.make(); G = f'{ASSETS}/gen'; W3 = 3.0; DW, DH = .64, 2.12; MZ, MR = .94, 1.16     # MZ and MR: middle and radius of the round gate


def leafy(name, path):
    """A picture with holes cut in it, for blossom and bamboo."""
    m = picture(name, path, .9); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); t = next(n for n in nt.nodes if n.type == 'TEX_IMAGE'); a = nt.nodes.new('ShaderNodeMath'); a.operation = 'LESS_THAN'; a.inputs[1].default_value = .5; c = nt.nodes.new('ShaderNodeMath'); c.operation = 'SUBTRACT'; c.inputs[0].default_value = 1.0
    nt.links.new(t.outputs[1], a.inputs[0]); nt.links.new(a.outputs[0], c.inputs[1]); nt.links.new(c.outputs[0], b.inputs['Alpha']); m.use_backface_culling = False; return m


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.4, tint=(.235, .126, .072), key='samwood', nor=.5), cedar=tex('fine_grained_wood', 1.4, tint=(.56, .345, .185), key='samcedar', nor=.45), floor=tex('dark_wooden_planks', 2.0, tint=(.36, .205, .115), key='samfloor', nor=.6), plaster=tex('white_plaster_02', 2.2, tint=(.90, .872, .81), key='samplaster', nor=.3), boards=tex('dark_planks', 1.8, tint=(.36, .200, .114), key='samboards', nor=.7), rock=tex('mossy_rock', 1.5, tint=(.36, .37, .34), key='samrock', nor=1.0), wallstone=tex('castle_wall_slates', 2.2, tint=(.42, .405, .385), key='samwallstone', nor=1.0), bark=tex('bark_willow', .9, tint=(.20, .125, .105), key='sambark', nor=1.0),
        gold=flat('samgold', (.95, .66, .24), .26, 1.0), red=flat('samred', (.44, .028, .020), .20), black=flat('samblack', (.020, .015, .014), .18), paper=flat('sampaper', (1, .90, .72), .9, 0, (1, .80, .52), .95), shade=flat('samshade', (1, .84, .60), .8, 0, (1, .70, .36), 1.9), rose=flat('samrose', (.95, .30, .20), .8, 0, (1, .22, .10), 1.3), linen=flat('samlinen', (.84, .79, .67), .95), edge=flat('samedge', (.028, .050, .034), .9), navy=flat('samnavy', (.030, .060, .175), .8), iron=flat('samiron', (.052, .050, .054), .45, .6), tile=flat('samtile', (.105, .115, .135), .42), bamboo=flat('sambamboo', (.36, .42, .135), .5), bamboo2=flat('sambamboo2', (.62, .47, .24), .55), water=flat('samwater', (.018, .060, .070), .05), stone=tex('stone_wall_04', 1.3, tint=(.40, .395, .375), key='samstone', nor=.7), brass=flat('sambrass', (.70, .48, .22), .34, 1.0), cord=flat('samcord', (.50, .055, .040), .8))
    for k, n, t in (('mat', 'tatami.png', .98), ('rake', 'rake.png', 1.6), ('sand', 'sand.png', 1.4), ('moss', 'moss.png', 1.5), ('wave', 'wave.png', 1.0), ('hemp', 'hemp.png', 1.0), ('leaf', 'leaf.png', 2.0), ('screen', 'gold.jpg', 0), ('scroll', 'scroll.png', 0), ('flag0', 'flag0.png', 0), ('flag1', 'flag1.png', 0), ('flag2', 'flag2.png', 0)): M[k] = picture('sam' + k, f'{G}/sam_{n}', .55 if k in ('leaf', 'screen') else .9); M[k]['tile'] = t
    M['blossom'] = leafy('samblossom', f'{G}/sam_blossom.png'); return M


def heavens(r, M, a0=0, a1=360): return dome('sky', (-11, 0, 1.6), r, a0, a1, -60, 89.5, picture('samsky', f'{G}/sam_sky.jpg', 1), n=round((a1 - a0) / 6), m=22, shift=1.0)
def runs(a0, a1, gaps):
    S = [(a0, a1)]
    for g0, g1 in gaps: S = [t for s0, s1 in S for t in ((s0, min(s1, g0)), (max(s0, g1), s1)) if t[1] - t[0] > .02]
    return S
def stud(axis, pos, a, z, M, face, r=.028): sphere('nl', r, AX(axis, pos, face, 0, a, z), M['gold'], seg=10, scale=(.45, 1, 1) if axis == 'x' else (1, .45, 1))


def framed(axis, pos, a0, a1, H, M, face, posts=(), rails=(.10, 1.02, 2.30), gaps=(), low=None, up=None, t=.105):
    """A plaster wall between dark posts and rails, with boards along the bottom. Gaps are (from, to, height) of the openings."""
    wall(axis, pos, a0, a1, 0, H, up or M['plaster'], [(g0, g1, 0, h) for g0, g1, h in gaps], face=face)
    for s0, s1 in runs(a0, a1, [g[:2] for g in gaps]): box('db', SZ(axis, .020, s1 - s0 - .012, rails[1] - .06), AX(axis, pos, face, .010, (s0 + s1) / 2, rails[1] / 2), low or M['boards'], bevel=0, grain=False)
    for z in (*rails, H - .07):
        for s0, s1 in runs(a0, a1, [g[:2] for g in gaps if z < g[2] + .05]): box('rl', SZ(axis, .052, s1 - s0, .115 if z != rails[0] else .20), AX(axis, pos, face, .026, (s0 + s1) / 2, z), M['wood'], bevel=.006)
    for a in posts: box('pt', SZ(axis, .080, t, H), AX(axis, pos, face, .040, a, H / 2), M['wood'], bevel=.008); [stud(axis, pos + face * .080, a, z, M, face) for z in rails[1:]]


def shoji(axis, pos, a, z0, w, h, M, face, cols=4, rows=7, foot=.0, kind='static', wood='wood', d=.032):
    """A sliding paper screen: glowing paper in a thin wooden lattice. Returns its parts."""
    P = []; m = M[wood]; B = lambda s, p, mm=m, bv=.003: P.append(box('sj', SZ(axis, *s), AX(axis, pos, face, *p), mm, kind, bevel=bv, grain=False)); f = .045; B((.006, w - .02, h - .02), (.010, a, z0 + h / 2), M['paper'], 0)
    for q in (-1, 1): B((d, f, h), (d / 2, a + q * (w / 2 - f / 2), z0 + h / 2)); B((d, w - 2 * f, f), (d / 2, a, z0 + h / 2 + q * (h / 2 - f / 2)))
    b = foot + (f if foot else 0)
    if foot: B((d * .8, w - 2 * f, foot), (d * .4, a, z0 + f + foot / 2), M['cedar']); B((d, w - 2 * f, f * .7), (d / 2, a, z0 + f + foot))
    for i in range(1, cols): B((.022, .013, h - b - f), (.011 + .002, a - w / 2 + f + (w - 2 * f) * i / cols, z0 + b + (h - b) / 2 - 0), bv=0)
    for j in range(1, rows): B((.0205, w - 2 * f, .013), (.0102 + .002, a, z0 + f + b + (h - b - 2 * f) * j / rows), bv=0)
    return P


def coffer(x0, x1, y0, y1, H, M, nx, ny, m=None, t=.10, d=.13):
    """A ceiling of painted squares between dark beams."""
    slab(x0, x1, y0, y1, H, m or M['leaf'], up=False)
    for i in range(nx + 1): x = min(max(x0 + (x1 - x0) * i / nx, x0 + t / 2), x1 - t / 2); box('bmx', (t, y1 - y0, d), (x, (y0 + y1) / 2, H - d / 2), M['wood'], bevel=.006)
    for j in range(ny + 1): y = min(max(y0 + (y1 - y0) * j / ny, y0 + t / 2), y1 - t / 2); box('bmy', (x1 - x0, t, d - .012), ((x0 + x1) / 2, y, H - (d - .012) / 2), M['wood'], bevel=.006)
    for i in range(1, nx):
        for j in range(1, ny): sphere('bs', .034, (x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, H - d), M['gold'], seg=10, scale=(1, 1, .5))


def tatami(R, M, z=.0, over=.006):
    """Straw mats with dark cloth edges. R lists (x0, x1, y0, y1); the cloth runs down the long sides."""
    for x0, x1, y0, y1 in R:
        w, h = x1 - x0, y1 - y0; box('tm', (w - over, h - over, .030), ((x0 + x1) / 2, (y0 + y1) / 2, z + .015), M['mat'], bevel=.004, grain=False)
        for q in (-1, 1):
            if w > h: box('te', (w - over - .008, .034, .0310), ((x0 + x1) / 2, (y0 + y1) / 2 + q * (h / 2 - .0158 - over / 2), z + .0162), M['edge'], bevel=.003, grain=False)
            else: box('te', (.034, h - over - .008, .0310), ((x0 + x1) / 2 + q * (w / 2 - .0158 - over / 2), (y0 + y1) / 2, z + .0162), M['edge'], bevel=.003, grain=False)


def andon(x, y, M, h=.82, w=.27, power=14, z=0, glow='shade'):
    """A square paper lantern standing on four legs."""
    for i in (-1, 1):
        for j in (-1, 1): box('al', (.022, .022, h), (x + i * w / 2, y + j * w / 2, z + h / 2), M['black'], bevel=.003, grain=False)
    for zz in (.16, .20 + .0, h - .012): box('ar', (w + .04, w + .04, .020), (x, y, z + zz), M['black'], bevel=.003, grain=False)
    box('ap', (w - .012, w - .012, h - .235), (x, y, z + .21 + (h - .235) / 2), M[glow], bevel=0, grain=False)
    for q in (-1, 1): box('ax', (w + .004, .010, .010), (x, y + q * w / 2, z + h * .62), M['black'], bevel=0, grain=False); box('ay', (.010, w + .004, .010), (x + q * w / 2, y, z + h * .62), M['black'], bevel=0, grain=False)
    if power: lamp('POINT', (x, y, z + h + .16), (1, .70, .38), power, .10)


def chochin(x, y, z, M, r=.17, h=.44, glow='shade', cord=.5, power=8):
    """A round paper lantern on a cord, with ribs. z is the top of the cord."""
    n = 9; t = z - cord; P = [(r * (.52 + .48 * math.sin(math.pi * (i + .0) / n) ** .62) * (1 if i % 1 == 0 else .97), -h * i / n) for i in range(n + 1)]; Q = []
    for i in range(n): Q += [P[i], ((P[i][0] + P[i + 1][0]) / 2 * 1.035, (P[i][1] + P[i + 1][1]) / 2)]
    lathe('cn', Q + [P[-1]], (x, y, t), M[glow], seg=20, smooth=20)
    for zz, k in ((0, 1), (-h, -1)): lathe('cc', [(0, .030 * k), (r * .54, .030 * k), (r * .56, 0), (r * .54, -.014 * k), (0, -.014 * k)][::k], (x, y, t + zz), M['black'], seg=20)
    cyl('cw', .006, cord, (x, y, z - cord / 2), M['black'], seg=6); cyl('ct', .012, .12, (x, y, t - h - .09), M['cord'], seg=8, r2=.004)
    if power: lamp('POINT', (x, y, t - h - .22), (1, .66, .34) if glow == 'shade' else (1, .42, .26), power, .12)


def band(x, y, rot, z, rx, ry, h, a0, a1, m, flare=.012, t=.007, n=18):
    """A curved strip of lacquered plate, for armour. Angles in degrees from its front."""
    v = []; f = []; c, s = math.cos(rad(rot)), math.sin(rad(rot))
    for i in range(n + 1):
        a = rad(a0 + (a1 - a0) * i / n)
        for dr, dz in ((0, h), (flare, 0), (flare - t, .0), (-t, h)): px, py = (rx + dr) * math.sin(a), -(ry + dr) * math.cos(a); v.append((x + px * c - py * s, y + px * s + py * c, z + dz))
    for i in range(n):
        for j in range(4): k = i * 4; f.append((k + j, k + (j + 1) % 4, k + 4 + (j + 1) % 4, k + 4 + j))
    if a1 - a0 < 359: f += [(0, 3, 2, 1), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]
    o = mesh('bn', v, f, m, smooth=40); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o


def armour(x, y, rot, M, lace, cloth_, crest=0, z=0, big=1.14):
    """A suit of armour sitting on its lacquer chest, helmet and all. rot 0 faces south."""
    old = set(bpy.data.objects); _armour(0, 0, rot, M, lace, cloth_, crest); bpy.context.view_layer.update(); T = Matrix.Translation((x, y, z)) @ Matrix.Scale(big, 4)
    for o in set(bpy.data.objects) - old: o.data.transform(T @ o.matrix_world); o.matrix_world = Matrix()


def _armour(x, y, rot, M, lace, cloth_, crest=0, z=0):
    c, s = math.cos(rad(rot)), math.sin(rad(rot)); L = lambda px, py, pz: (x + px * c - py * s, y + px * s + py * c, z + pz); R3 = (0, 0, rot)
    box('ch', (.60, .48, .46), L(0, .02, .25), M['black'], bevel=.010, rot=R3, grain=False); box('chf', (.66, .54, .045), L(0, .02, .0225), M['wood'], bevel=.008, rot=R3)
    for i in (-1, 1):
        for j in (.075, .43): box('cg', (.075, .010, .075), L(i * .265, -.222, j), M['gold'], bevel=.003, rot=R3, grain=False)
    lathe('cm', [(0, 0), (.070, 0), (.070, .008), (0, .010)], L(0, -.221, .26), M['gold'], seg=22, rot=(90, 0, rot)); lathe('cm2', [(0, 0), (.034, 0), (0, .006)], L(0, -.2305, .26), M['black'], seg=16, rot=(90, 0, rot))
    # skirt, body, collar
    for k in range(5):
        a = (-72 + 36 * k) if k < 5 else 0
        for i in range(4): band(x, y, rot, z + .80 - .078 * i, .205 + .020 * i, .165 + .020 * i, .072, a - 15.5, a + 15.5, M[lace] if i % 2 else M['black'], n=5)
    for k in (130, 180, 230):
        for i in range(4): band(x, y, rot, z + .80 - .078 * i, .205 + .020 * i, .165 + .020 * i, .072, k - 21, k + 21, M[lace] if i % 2 else M['black'], n=5)
    lathe('sd', [(.150, 0), (.185, .34), (.150, .40)], L(0, 0, .50), M[cloth_], seg=20)
    for i in range(6): band(x, y, rot, z + .875 + .062 * i, .196 + .006 * i, .150 + .003 * i, .060, 0, 360, M[lace] if i in (1, 4) else M['black'], flare=.008, n=26)
    band(x, y, rot, z + 1.245, .150, .118, .055, 0, 360, M['gold'], flare=.050, n=26); lathe('nk', [(.082, 0), (.070, .16), (0, .17)], L(0, .01, 1.26), M['black'], seg=18); tube('ob', [L(.205 * math.sin(a), -.158 * math.cos(a), .885) for a in [2 * math.pi * i / 22 for i in range(23)]], .016, M['cord'], seg=8)
    for i in (-1, 1): sphere('obk', .030, L(i * .030, -.175, .885), M['cord'], seg=10, scale=(1.3, .7, .8)); tube('obt', [L(i * .030, -.178, .88), L(i * .055, -.190, .80), L(i * .045, -.188, .74)], .010, M['cord'], seg=6)
    # sleeves and shoulder plates
    for i in (-1, 1):
        tube('sl', [L(i * .19, .0, 1.22), L(i * .285, -.01, 1.10), L(i * .315, -.05, .92), L(i * .270, -.13, .80)], .062, M[cloth_], seg=12); sphere('gl', .060, L(i * .262, -.150, .775), M['black'], seg=12, scale=(1, .9, 1.15))
        for k in range(6): box('so', (.020, .235, .056), L(i * (.262 + .017 * k * .62 + .028), -.004, 1.262 - .054 * k), M['black'] if k % 3 == 0 else M[lace], bevel=.005, rot=(0, -i * 14, rot), grain=False)
        box('sg', (.024, .245, .018), L(i * .284, -.004, 1.300), M['gold'], bevel=.004, rot=(0, -i * 14, rot), grain=False)
    # helmet
    hz = 1.500; lathe('kb', [(.132, 0), (.136, .03), (.128, .085), (.098, .135), (.050, .160), (0, .166)], L(0, 0, hz), M['black'], seg=32, smooth=50)
    for k in range(16): a = rad(22.5 * k); tube('kr', [L(q * math.sin(a), -q * math.cos(a), hz + h) for q, h in ((.138, .012), (.139, .034), (.130, .090), (.100, .139), (.052, .164))], .0040, M['gold'] if k % 4 == 0 else M['black'], seg=5)
    lathe('kt', [(0, .162), (.030, .163), (.026, .176), (.012, .182), (0, .183)], L(0, 0, hz), M['gold'], seg=18); band(x, y, rot, z + hz - .030, .165, .185, .034, -62, 62, M['black'], flare=.030, n=16)
    for i in range(4): band(x, y, rot, z + hz - .040 - .038 * i, .140 + .024 * i, .140 + .024 * i, .040, 64, 296, M[lace] if i % 2 else M['black'], flare=.020, n=22)
    for i in (-1, 1): tube('kc', [L(i * .080, -.06, hz - .02), L(i * .060, -.085, hz - .13), L(0, -.095, hz - .185)], .009, M['cord'], seg=6)
    sphere('hd', .098, L(0, .005, hz - .055), M['black'], seg=18, scale=(.92, 1, 1.2))
    if crest == 0:       # a crescent moon
        O = [(.200 * math.sin(a), -.200 * math.cos(a)) for a in [math.radians(-128 + 256 * k / 26) for k in range(27)]]; I = [(.172 * math.sin(a), .040 - .172 * math.cos(a)) for a in [math.radians(-118 + 236 * k / 26) for k in range(27)]]; extrude('mn', O + I[::-1], .008, L(0, -.168, hz + .240), M['gold'], rot=(90, 0, rot), bevel=.002)
    else:                # two tall horns with a disc between
        for i in (-1, 1): extrude('hn', [(i * p, q) for p, q in ((.020, 0), (.075, .010), (.135, .085), (.150, .200), (.120, .275), (.118, .180), (.090, .090), (.020, .045))][::i], .008, L(0, -.166, hz + .050), M['gold'], rot=(90, 0, rot), bevel=.002)
        lathe('hds', [(0, 0), (.042, 0), (.040, .010), (0, .012)], L(0, -.166, hz + .105), M['gold'], seg=22, rot=(90, 0, rot))


def _outward(o, axis, face, an):
    """Half pipes have no inside, so make sure they're all facing up and out."""
    n = Vector(AX(axis, 0, face, math.sin(rad(an)), 0, math.cos(rad(an)))); bm = bmesh.new(); bm.from_mesh(o.data); seen = set(); bm.faces.ensure_lookup_table()
    for f in bm.faces:
        if f in seen: continue
        S = [f]; part = []; seen.add(f)
        while S:
            g = S.pop(); part.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h not in seen: seen.add(h); S.append(h)
        c = sum((g.calc_center_median() for g in part), Vector()) / len(part)
        if sum((g.normal.dot(g.calc_center_median() - c) + .5 * g.normal.dot(n) * (0 if len(part) > 12 else 1)) * g.calc_area() for g in part) < 0: bmesh.ops.reverse_faces(bm, faces=part)
    bm.to_mesh(o.data); bm.free()


def eave(axis, pos, a0, a1, z, M, face, out=.95, rise=.42, under=True, step=.215, back=0.0):
    """A roof of round grey tiles leaning out from a wall. z is the edge it drips from."""
    L = math.hypot(out + back, rise); an = math.degrees(math.atan2(rise, out + back)); mid = (out - back) / 2; w = a1 - a0; c = (a0 + a1) / 2; n = max(2, round(w / step)); T = lambda d, a, zz: AX(axis, pos, face, d, a, zz); tilt = (0, face * an, 0) if axis == 'x' else (-face * an, 0, 0); up = lambda k: (math.sin(rad(an)) * k, math.cos(rad(an)) * k)
    u = up(.030); box('rf', SZ(axis, L, w, .060), T(mid + u[0], c, z + rise / 2 + u[1]), M['tile'], bevel=.004, rot=tilt, grain=False); rr = (0, 90 + face * an, 0) if axis == 'x' else (90 - face * an, 0, 0)
    # half-round tiles and their end caps, all in one piece
    v = []; f = []; q = up(.055); p0, p1 = -back + q[0], out + q[0] + .012; ca, sa = math.cos(rad(an)), math.sin(rad(an)); K = 8
    for i in range(n + 1):
        a = min(max(a0 + w * i / n, a0 + .06), a1 - .06)
        for r, d0, d1 in ((.052, -L / 2, L / 2), (.064, L / 2 - .004, L / 2 + .022)):
            b = len(v); full = r > .06; m = 14 if full else K; span = 2 * math.pi if full else math.pi
            for d in (d0, d1):
                for k in range(m + (0 if full else 1)): t = span * k / m; x_, h_ = r * math.cos(t), r * math.sin(t) + (0.012 if full else 0); v.append(T(mid + q[0] + d * ca + h_ * sa, a + x_, z + rise / 2 + q[1] - d * sa + h_ * ca))
            c_ = m + (0 if full else 1)
            for k in range(m): k2 = (k + 1) % c_; f.append((b + k, b + k2, b + c_ + k2, b + c_ + k))
            if full: f += [tuple(b + c_ + k for k in range(m)), tuple(b + k for k in range(m))[::-1]]
    o = mesh('rb', v, f, M['tile'], smooth=60); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); bm.to_mesh(o.data); bm.free(); _outward(o, axis, face, an)
    if under:
        q = up(-.022); box('ru', SZ(axis, L - .06, w - .01, .040), T(mid + q[0] - .02, c, z + rise / 2 + q[1]), M['cedar'], bevel=0, rot=tilt); m = max(2, round(w / .34)); q = up(-.078)
        for i in range(m + 1): a = a0 + .06 + (w - .12) * i / m; box('rt', SZ(axis, L - .10, .062, .076), T(mid + q[0] - .03, a, z + rise / 2 + q[1]), M['wood'], bevel=.004, rot=tilt)


def ridge(axis, pos, a0, a1, z, M):
    w = a1 - a0; c = (a0 + a1) / 2
    for k, (t, h) in enumerate(((.20, .10), (.155, .09), (.11, .07))): zz = z + (.05, .145, .225)[k]; box('rg', SZ(axis, t, w + .04 * k, h), AX(axis, pos, 1, 0, c, zz), M['tile'], bevel=.012, grain=False)
    cyl('rgr', .062, w + .12, AX(axis, pos, 1, 0, c, z + .285), M['tile'], seg=14, rot=(90, 0, 0) if axis == 'x' else (0, 90, 0), bevel=.006)


def coping(axis, pos, a0, a1, z, M, t=.26):
    """A little tiled roof along the top of a garden wall, sloping both ways."""
    for f in (-1, 1): eave(axis, pos, a0, a1, z, M, f, out=t + .10, rise=.17, under=False)
    ridge(axis, pos, a0, a1, z + .19, M)


def stonelamp(x, y, M, s=1.0, power=9, z=0):
    """A garden lantern cut from stone."""
    m = M['stone']; T = lambda P, sg=6: lathe('tr', [(r * s, h * s) for r, h in P], (x, y, z), m, seg=sg, rot=(0, 0, 15), smooth=20)
    T([(0, 0), (.27, 0), (.27, .07), (.20, .12), (.12, .15), (0, .15)]); T([(0, .15), (.085, .15), (.078, .45), (.105, .47), (.105, .51), (.078, .53), (.085, .82), (0, .82)], 20); T([(0, .82), (.12, .82), (.24, .92), (.24, .97), (0, .97)]); T([(0, 1.30), (.175, 1.30), (.175, 1.34), (0, 1.34)])
    for k in range(6): a = rad(60 * k + 15); box('tl', (.045 * s, .045 * s, .34 * s), (x + .150 * s * math.cos(a), y + .150 * s * math.sin(a), z + 1.14 * s), m, bevel=.005, rot=(0, 0, 60 * k + 15), grain=False)
    cyl('tg', .105 * s, .30 * s, (x, y, z + 1.13 * s), M['shade'], seg=6, rot=(0, 0, 15)); T([(0, 1.33), (.14, 1.34), (.36, 1.40), (.385, 1.435), (.36, 1.45), (.20, 1.53), (.10, 1.62), (0, 1.64)]); T([(0, 1.62), (.055, 1.62), (.080, 1.68), (.055, 1.735), (.030, 1.76), (.045, 1.80), (0, 1.86)], 18)
    if power: lamp('POINT', (x, y - .30 * s, z + 1.10 * s), (1, .68, .36), power, .10)


def cards(name, P, M, seed=1, size=(.30, .46), tone=None):
    """Sprays of blossom, or bamboo leaves, on flat cut-out cards. P lists points; tone(p) gives 0 sunlit, 1 plain, 2 shade, 3 bamboo."""
    r = random.Random(seed); v = []; f = []; uv = []; Q4 = ((0, .5), (.5, .5), (0, 0), (.5, 0))
    for p in P:
        s = r.uniform(*size) / 2; k = tone(p, r); q = Euler((r.uniform(-.9, .9), r.uniform(-.9, .9), r.uniform(0, 6.28)) if k == 3 else (r.uniform(0, 3.14), r.uniform(0, 3.14), r.uniform(0, 6.28))).to_matrix(); a, b = q @ Vector((s, 0, 0)), q @ Vector((0, 0, s) if k == 3 else (0, s, 0)); c = Vector(p) + (Vector((0, 0, s)) if k == 3 else Vector()); n = len(v); v += [tuple(c - a - b), tuple(c + a - b), tuple(c + a + b), tuple(c - a + b)]; f.append((n, n + 1, n + 2, n + 3)); u0, v0 = Q4[k]; uv += [(u0, v0), (u0 + .5, v0), (u0 + .5, v0 + .5), (u0, v0 + .5)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj(name, me); _finish(o, M['blossom'], 'dyn', 0, None); o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o


def sakura(x, y, M, boughs, r=.17, seed=3, n=600, name='blossom', z=0, sun=(-.7, -.35, .62), size=(.30, .46)):
    """An old cherry tree. Each bough is a list of points from the trunk outwards; blossom gathers towards the ends."""
    rr = random.Random(seed); P = []
    for i, b in enumerate(boughs):
        b = [(x + p[0], y + p[1], z + p[2]) for p in b]; vine(b, r if i == 0 else r * .52, M['bark'], seed + i, .035, .90)
        for j in range(len(b) - 1):
            for t in (.35, .7, 1.0):
                if i == 0 and j < len(b) - 2: continue
                q = Vector(b[j]).lerp(Vector(b[j + 1]), t); w = (j + t) / (len(b) - 1)
                if w > .30: P.append((q, .30 + .34 * w))
                if w > .45 and rr.random() < .75: e = q + Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(-.25, .6))).normalized() * rr.uniform(.35, .75); vine([tuple(q), tuple(q.lerp(e, .5) + Vector((0, 0, .05))), tuple(e)], r * .16, M['bark'], seed + 40 + i * 9 + j, .02); P.append((e, .34))
    mid = sum((p for p, _ in P), Vector()) / len(P); C = []; S = Vector(sun).normalized()
    for _ in range(n): p, q = rr.choice(P); d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, .72))); C.append(tuple(p + d * q * .52))
    def tone(p, r): k = (Vector(p) - mid).dot(S) + r.gauss(0, .25); return 0 if k > .28 else 1 if k > -.42 else 2
    return cards(name, C, M, seed, size, tone)


def arc(n=40):
    """The round gate's outline from floor to floor, as (across, up) with 0 in the middle."""
    a = math.acos(-MZ / MR); return [(MR * math.sin(t), MZ + MR * math.cos(t)) for t in [-a + 2 * a * i / n for i in range(n + 1)]]


def roundwall(x, face, y0, y1, H, m, d=.0):
    """An x wall with the round gate through it."""
    A = arc(); v = []; f = []; Y = MR + .35; Z = MZ + MR + .30; wall('x', x, y0, y1, 0, H, m, [(-Y, Y, 0, Z)], face=face); O = []
    for y, z in A:      # each point on the curve, and the point on the square round it straight outwards
        dy, dz = y, z - MZ; k = min(Y / abs(dy) if abs(dy) > 1e-6 else 99, (Z - MZ) / dz if dz > 1e-6 else 99); O.append((y * k if k < 99 else y, max(0, MZ + dz * k)) if z > .001 else (math.copysign(Y, y), 0))
    P = []; [P.append(((x, *a), (x, *b))) for a, b in zip(A, O)]
    v = [q for p in P for q in p]; F = []
    for i in range(len(P) - 1):
        j = 2 * i; F.append((j, j + 1, j + 3, j + 2)); b, c = O[i], O[i + 1]
        if abs(b[0] - c[0]) > 1e-4 and abs(b[1] - c[1]) > 1e-4: v.append((x, math.copysign(Y, b[0] + c[0]), Z)); F.append((j + 1, len(v) - 1, j + 3))
    o = mesh('rw', v, F, m); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.faces.ensure_lookup_table()
    if bm.faces[0].normal.x * face < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(o.data); bm.free(); return o


def hoop(x0, x1, r0, r1, m, name='hp', kind='static'):
    """A ring round the gate from floor to floor, r0 to r1 and x0 to x1."""
    A = arc(48); v = []; f = []; g = lambda y, z, r: (y * r / MR, max(0 if r1 - r0 > .05 else .002, MZ + (z - MZ) * r / MR))
    for y, z in A: a, b = g(y, z, r0), g(y, z, r1); v += [(x0, *a), (x1, *a), (x1, *b), (x0, *b)]
    for i in range(len(A) - 1): f += [(4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j) for j in range(4)]
    f += [(0, 1, 2, 3), tuple(4 * (len(A) - 1) + q for q in (3, 2, 1, 0))]; o = mesh(name, v, f, m, kind, smooth=40); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o


def table(x0, x1, y0, y1, h, M, m='black', trim='gold'):
    """A lacquer table with curled feet."""
    cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0; box('tt', (w, d, .045), (cx, cy, h - .0225), M[m], bevel=.010, grain=False); box('tr', (w - .10, d - .10, .075), (cx, cy, h - .082), M[m], bevel=.004, grain=False); box('tg', (w - .092, d - .092, .010), (cx, cy, h - .112), M[trim], bevel=.002, grain=False)
    for i in (-1, 1):
        for j in (-1, 1): x, y = cx + i * (w / 2 - .075), cy + j * (d / 2 - .075); box('tl', (.062, .062, h - .09), (x, y, (h - .09) / 2), M[m], bevel=.010, grain=False); box('tf', (.080, .080, .040), (x, y, .020), M[trim], bevel=.008, grain=False)
        box('ts', (.030, d - .20, .030), (cx + i * (w / 2 - .075), cy, .16), M[m], bevel=.006, grain=False)


def desk(name, x, y, w, L, z, an, M, m):
    """A sloping board on a stand; its near edge is z high."""
    c, s = math.cos(rad(an)), math.sin(rad(an)); cy, cz = y + L / 2 * c, z + L / 2 * s; box('dk', (w, L, .05), (x, cy + .025 * s, cz - .025 * c), m, bevel=.008, rot=(an, 0, 0), grain=False); T = lambda u, v, k: (x + u, cy + v * c - k * s, cz + v * s + k * c)
    for q in (-1, 1): box('dr', (.045, L + .06, .075), T(q * (w / 2 + .010), 0, -.012), M['black'], bevel=.006, rot=(an, 0, 0), grain=False); box('dr2', (w + .065, .045, .075), T(0, q * (L / 2 + .010), -.012), M['black'], bevel=.006, rot=(an, 0, 0), grain=False)
    for u in (-w / 2 + .06, w / 2 - .06):
        for v in (-L / 2 + .07, L / 2 - .07): p = T(u, v, -.06); box('dl', (.065, .065, p[2]), (p[0], p[1], p[2] / 2), M['wood'], bevel=.006)
        a, b = T(u, -L / 2 + .07, 0), T(u, L / 2 - .07, 0); box('ds', (.040, b[1] - a[1], .05), (a[0], (a[1] + b[1]) / 2, .22), M['wood'], bevel=.005)
    empty(name, T(0, 0, .0006), (an - 90, 0, 0))
