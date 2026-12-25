"""Set pieces for the space station: octagonal hull, ribs, hatches, consoles, windows."""
from palace import *; from palace import _finish
import spcart; spcart.make()
WHITE = lambda: picture('spcwhite', f'{G}/spc_white.png', .46); GREY = lambda: picture('spcgrey', f'{G}/spc_grey.png', .5); DECK = lambda: picture('spcdeck', f'{G}/spc_deck.png', .55)


def mats():
    """One set of finishes shared by all three decks."""
    w, g, d, hz = WHITE(), GREY(), DECK(), picture('spchazard', f'{G}/spc_hazard.png', .6); w['tile'] = 1.4; g['tile'] = 1.4; d['tile'] = .8; hz['tile'] = .8
    return dict(white=w, grey=g, deck=d, hazard=hz, steel=flat('steel', (.36, .39, .43), .34, .85), dark=flat('gunmetal', (.055, .062, .075), .45, .3), shell=flat('shell', (.66, .68, .70), .36), orange=flat('orange', (.78, .27, .05), .42), teal=flat('spteal', (.03, .30, .33), .4), rubber=flat('rubber', (.022, .024, .028), .8), pad=flat('padding', (.13, .20, .30), .8), cool=flat('coolglow', (.80, .92, 1), .5, 0, (.62, .84, 1), 5.5), warm=flat('warmglow', (1, .82, .60), .5, 0, (1, .66, .36), 5.0), black=flat('blackhole', (.010, .012, .016), .9))


def octo(W, H, lo, hi, i=0.0, fl=None):
    """Cross-section of the hull, anticlockwise from the floor's right end, shrunk by i."""
    q = i * .4142; fl = i if fl is None else fl; return [(W - lo - q, 0 + fl), (W - i, lo + q), (W - i, H - hi - q), (W - hi - q, H - i), (-W + hi + q, H - i), (-W + i, H - hi - q), (-W + i, lo + q), (-W + lo + q, 0 + fl)]


def facet(p, q, x0, x1, mat, holes=()):
    """A flat strip of hull between two corners of the section, from x0 to x1, facing in. Holes are x0,x1,t0,t1 with t along p to q in metres."""
    L = math.hypot(q[0] - p[0], q[1] - p[1]); xs = sorted({x0, x1, *[h[0] for h in holes], *[h[1] for h in holes]}); ts = sorted({0, L, *[h[2] for h in holes], *[h[3] for h in holes]}); v = []; f = []; idx = {}
    def at(x, t):
        k = (round(x, 5), round(t, 5))
        if k not in idx: idx[k] = len(v); v.append((x, p[0] + (q[0] - p[0]) * t / L, p[1] + (q[1] - p[1]) * t / L))
        return idx[k]
    for a, b in zip(xs, xs[1:]):
        for c, e in zip(ts, ts[1:]):
            if any(h[0] < (a + b) / 2 < h[1] and h[2] < (c + e) / 2 < h[3] for h in holes): continue
            f.append((at(a, c), at(b, c), at(b, e), at(a, e)))
    o = mesh('hull', v, f, mat); n = o.data.polygons[0].normal; c = o.data.polygons[0].center
    if n.y * (0 - c.y) + n.z * (1.4 - c.z) < 0: o.data.flip_normals()
    return o


def shellroom(x0, x1, W, H, lo, hi, M, north=(), south=(), step=1.4, floor=True):
    """Hull with ribs, light strips and pipes. north and south are window or panel holes in the upright wall: x0,x1,z0,z1."""
    P = octo(W, H, lo, hi); f = lambda i, m, h=(): facet(P[i], P[(i + 1) % 8], x0, x1, m, h)
    f(0, M['grey']); f(1, M['white'], [(a, b, c - lo, d - lo) for a, b, c, d in north]); f(2, M['white']); f(3, M['grey']); f(4, M['white']); f(5, M['white'], [(a, b, (H - hi) - d, (H - hi) - c) for a, b, c, d in south]); f(6, M['grey'])
    if floor: slab(x0, x1, -W + lo - .002, W - lo + .002, 0, M['deck'])
    n = max(1, round((x1 - x0) / step)); xs = [x0 + .06] + [x0 + (i) * (x1 - x0) / n for i in range(1, n)] + [x1 - .06]
    for x in xs:
        if any(a - .10 < x < b + .10 for a, b, c, d in list(north) + list(south)): half(x, W, H, lo, hi, M, any(a - .1 < x < b + .1 for a, b, c, d in north), any(a - .1 < x < b + .1 for a, b, c, d in south)); continue
        extrude('rib', octo(W, H, lo, hi, -.01), .10, (x, 0, 0), M['shell'], rot=(90, 0, 90), holes=[octo(W, H, lo, hi, .075, .010)[::-1]], bevel=.008)
        for s in (-1, 1): box('ribo', (.105, .012, .30), (x, s * (W - .074), 1.02), M['orange'], bevel=0)
    # light strips along the shoulders, recessed in a dark channel
    for s in (-1, 1):
        a, b = P[2] if s > 0 else P[5], P[3] if s > 0 else P[4]; cy, cz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; k = 45 * s
        box('lsd', (x1 - x0 - .04, .20, .05), ((x0 + x1) / 2, cy - s * .012, cz - .012), M['dark'], bevel=.006, rot=(-k, 0, 0) if s > 0 else (-k, 0, 0)); box('lsg', (x1 - x0 - .10, .10, .02), ((x0 + x1) / 2, cy - s * .034, cz - .034), M['cool'], bevel=0, rot=(-k, 0, 0))
    return xs


def half(x, W, H, lo, hi, M, no, so):
    """A rib that stops where a window is: top and bottom arcs only on that side."""
    O, I = octo(W, H, lo, hi, -.01), octo(W, H, lo, hi, .075, .010)
    segs = [(7, 0), (0, 1)] + ([] if no else [(1, 2)]) + [(2, 3), (3, 4), (4, 5)] + ([] if so else [(5, 6)]) + [(6, 7)]
    for a, b in segs: extrude('ribp', [O[a], O[b], I[b], I[a]], .10, (x, 0, 0), M['shell'], rot=(90, 0, 90))


def hatch(w, h, c): return [(w, 0), (w, h - c), (w - c, h), (-w + c, h), (-w, h - c), (-w, 0)]


def endwall(x, f, W, H, lo, hi, M, door=None, mat=None):
    """Bulkhead across the room at x facing f, with an optional hatchway (w, h, c)."""
    P = octo(W, H, lo, hi, -.012)
    if door: w, h, c = door; D = hatch(w, h, c); P = [(w + .0, 0), *P[0:1], *P[1:], (-w, 0)] + D[1:-1][::-1]; P[0] = (w, 0); P = [(P[1][0], 0)] + P[2:8] + [(P[8][0], 0), (-w, 0)] + D[1:-1][::-1] + [(w, 0)]
    panel('bulk', 'x', x - f * .02, P, .02, mat or M['white'], f)


def doorframe(x, f, M, w, h, c, d=.10):
    A = hatch(w, h, c); B = hatch(w + .17, h + .15, c + .07); O = [(w + .17, 0)] + B[1:-1] + [(-w - .17, 0), (-w, 0)] + A[1:-1][::-1] + [(w, 0)]
    panel('dfr', 'x', x, O, d, M['shell'], f, bevel=.012); C = hatch(w + .075, h + .06, c + .03); D = hatch(w + .045, h + .035, c + .02); O = [(w + .075, 0)] + C[1:-1] + [(-w - .075, 0), (-w - .045, 0)] + D[1:-1][::-1] + [(w + .045, 0)]; panel('dfl', 'x', x + f * d, O, .008, M['orange'], f)


def tunnel(x0, x1, M, w, h, c):
    """The short passage through the wall between two decks."""
    A = hatch(w, h, c); v = [];
    for y, z in A: v += [(x0, y, z), (x1, y, z)]
    o = mesh('tun', v, [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(5)], M['grey']); p = o.data.polygons[2]
    if p.normal.z > 0: o.data.flip_normals()
    slab(x0, x1, -w, w, 0, M['deck'])


def leaves(x, M, w, h, c, name='gate'):
    """Two sliding door halves that part in the middle."""
    for s in (-1, 1):
        A = [(0, .004), (w - .004, .004), (w - .004, h - c), (w - c, h - .004), (0, h - .004)]; A = A if s > 0 else [(-a, b) for a, b in A][::-1]
        Q = [extrude('lf', A, .07, (x, 0, 0), M['shell'], 'move', rot=(90, 0, 90), bevel=.006)]
        for f in (-1, 1):
            I = [(.05, .10), (w - .10, .10), (w - .10, h - c - .06), (w - c - .05, h - .12), (.05, h - .12)]; I = I if s > 0 else [(-a, b) for a, b in I][::-1]; Q.append(panel('lfi', 'x', x + f * .035, I if f > 0 or True else I, .012, M['grey'], f, kind='move', bevel=.004)); Q.append(box('lfh', (.014, .05, .46), (x + f * .054, s * .10, 1.05), M['orange'], 'move', bevel=.004)); Q.append(box('lfz', (.010, w - .16, .12), (x + f * .050, s * (w / 2 - .01), .24), M['hazard'], 'move', bevel=0))
        o = join(name + ('L' if s < 0 else 'R'), Q, 'move', (x, 0, 0)); o['open_loc'] = (0, s * (w - .01), 0); o['ghost'] = 1


def window(axis, s, W, a0, a1, z0, z1, M, bars=2, d=.30, pad=True):
    """Deep window in the side wall: rounded frame, reveal, slim bars."""
    y = s * W; c = (a0 + a1) / 2; ww = a1 - a0; hh = z1 - z0
    for q in (-1, 1): box('wr', (.05, d, hh + .10), (c + q * (ww / 2 + .012), y + s * (d / 2 - .05), (z0 + z1) / 2), M['shell'], bevel=.008, grain=False); box('wr', (ww + .10, d, .05), (c, y + s * (d / 2 - .05), (z0 + z1) / 2 + q * (hh / 2 + .012)), M['shell'], bevel=.008)
    for i in range(1, bars + 1): box('wb', (.045, .06, hh), (a0 + ww * i / (bars + 1), y + s * (d - .10), (z0 + z1) / 2), M['steel'], bevel=.01, grain=False)
    for q in (-1, 1):
        box('wo', (ww + .16, .035, .06), (c, y - s * .012, (z0 + z1) / 2 + q * (hh / 2 + .05)), M['dark'], bevel=.01); box('wo', (.06, .035, hh + .16), (c + q * (ww / 2 + .05), y - s * .012, (z0 + z1) / 2), M['dark'], bevel=.01, grain=False)


def console(x, y, w, d, h, M, face=0, tilt=22, name='con'):
    """Free-standing desk with a sloping top. face: degrees, 0 looks towards -y (you stand on the -y side)."""
    P = [(-d / 2 + .10, 0), (d / 2, 0), (d / 2, h + d * math.tan(rad(tilt)) * .82), (-d / 2 + .02, h), (-d / 2, h - .06), (-d / 2 + .06, h - .12)]; o = extrude(name, P, w, (0, 0, 0), M['shell'], rot=(90, 0, 90), bevel=.012); Q = [o]
    for s in (-1, 1): Q.append(extrude(name + 's', [(-d / 2 + .13, .03), (d / 2 - .03, .03), (d / 2 - .03, h + d * math.tan(rad(tilt)) * .82 - .04), (-d / 2 + .06, h - .03), (-d / 2 + .10, h - .11)], .014, (s * (w / 2 + .0085), 0, 0), M['orange'] if s < 0 else M['orange'], rot=(90, 0, 90)))
    Q.append(box(name + 'g', (w - .26, .03, h * .52), (0, -d / 2 + .086, h * .47), M['grey'], bevel=.01)); Q.append(box(name + 'l', (w - .34, .036, .018), (0, -d / 2 + .084, h * .79), M['cool'], bevel=0)); [Q.append(box(name + 'v', (.22, .040, .014), (q * (w / 2 - .30), -d / 2 + .085, h * .30 + j * .030), M['black'], bevel=0)) for q in (-1, 1) for j in range(4)]
    Q.append(box(name + 'k', (w - .06, .02, .09), (0, -d / 2 + .10, .065), M['rubber'], bevel=0)); o = join(name, Q, 'static'); o.rotation_euler = (0, 0, rad(face)); o.location = (x, y, 0); bpy.context.view_layer.update(); return o


def pipes(axis, p, a0, a1, zs, r, mats, ring):
    for z, m in zip(zs, mats):
        cyl('pp', r, a1 - a0, ((a0 + a1) / 2, p, z), m, seg=14, rot=(0, 90, 0)); n = max(2, round((a1 - a0) / .9))
        for i in range(n): cyl('ppr', r * 1.35, .035, (a0 + (i + .5) * (a1 - a0) / n, p, z), ring, seg=14, rot=(0, 90, 0))


def screenbox(name, axis, pos, c, z, w, h, M, face, d=.05):
    """Dark framed screen on a wall; the game draws what it shows."""
    b = (d, w + .10, h + .10) if axis == 'x' else (w + .10, d, h + .10); at = (pos + face * d / 2, c, z) if axis == 'x' else (c, pos + face * d / 2, z); box(name, b, at, M['dark'], bevel=.016)
    for q in (-1, 1): box(name + 'e', ((.012, w + .06, .008) if axis == 'x' else (w + .06, .012, .008)), ((pos + face * (d + .004), c, z + q * (h / 2 + .028)) if axis == 'x' else (c, pos + face * (d + .004), z + q * (h / 2 + .028))), M['steel'], bevel=0)


def plaque(axis, pos, c, z, w, h, pic, face):
    m = picture('sg_' + pic, f'{G}/{pic}.png', .55); r = {('y', -1): 0, ('y', 1): 180, ('x', 1): 90, ('x', -1): -90}[(axis, face)]; at = (pos + face * .0075, c, z) if axis == 'x' else (c, pos + face * .0075, z); plane('sign', w, h, at, m, rot=(0, 0, r)); return box('signb', (.010, w + .02, h + .02) if axis == 'x' else (w + .02, .010, h + .02), (pos, c, z) if axis == 'x' else (c, pos, z), flat('steel', (.36, .39, .43), .34, .85), bevel=0)


def sprig(name, k, at, rot=0, size=.26, budget=2500):
    """One plant out of a Poly Haven set, sized to fit a planter `size` metres across and stood on `at`."""
    import json
    names = [n['name'] for n in json.load(open(f'{ASSETS}/models/{name}/{name}.gltf'))['nodes']]; me = names[k % len(names)]; o = model(name, (0, 0, 0), rot, 1, budget=budget, drop=[n for n in names if n != me])['main']; bpy.context.view_layer.update()
    P = [o.matrix_world @ Vector(c) for c in o.bound_box]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]; s = min(size / max(hi[0] - lo[0], hi[1] - lo[1]), 1.5 * size / (hi[2] - lo[2]))
    o.data.transform(Matrix.Translation(at) @ Matrix.Scale(s, 4) @ Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])) @ o.matrix_world); o.matrix_world = Matrix.Identity(4); return o
