"""Two views for the Time Machine, painted from 3D models: the glass city above the clouds at the far end of time, and a beach in Mauritius in 1660.

    python timesky.py far|east|beach [pixels per degree] [samples]
Angles go anticlockwise from +x (east), so 180 is due west. East is the quieter side, behind the machine; it joins on at both ends of far. Makes gen/chr_vista.jpg, gen/chr_east.jpg and gen/chr_dawn.jpg."""
import os
import sys
PART = sys.argv.pop(1) if len(sys.argv) > 1 else 'far'
from santasky import *
import airsky
A0, A1, E0, E1 = {'beach': (80, 280, -60, 60), 'east': (-64, 64, -52, 62)}.get(PART, (64, 296, -52, 62)); PPD = float(sys.argv[1]) if len(sys.argv) > 1 else 4; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 12; W, H = round((A1 - A0) * PPD), round((E1 - E0) * PPD); FAR = PART in ('far', 'east'); EAST = PART == 'east'; SUN = (222, 7) if FAR else (212, 30)
pol = lambda a, d: (d * math.cos(rad(a)), d * math.sin(rad(a))); wave = lambda x, y, s, k: airsky.rough(np.asarray(x, 'f8'), np.asarray(y, 'f8'), s, k)


def air(nt, sh, col, far, power=1.0):
    """The further away, the more sky in front of it."""
    L, N = nt.links, nt.nodes.new; lp = N('ShaderNodeLightPath'); M = lambda op, a, b: (lambda m: (setattr(m, 'operation', op), [L.new(q, m.inputs[i]) if hasattr(q, 'links') else setattr(m.inputs[i], 'default_value', q) for i, q in enumerate((a, b))], m.outputs[0])[2])(N('ShaderNodeMath')); f = M('MULTIPLY', M('SUBTRACT', 1, M('EXPONENT', M('DIVIDE', lp.outputs['Ray Length'], -far), 0)), lp.outputs['Is Camera Ray'])
    e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = power; mx = N('ShaderNodeMixShader'); L.new(f, mx.inputs[0]); L.new(sh, mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])


HAZE = ((.80, .50, .62), 1500) if FAR else ((.58, .76, .90), 1500)
def paint(name, c, glow=0, rough=.5, metal=0, var=.10, size=.5, haze=True, thin=0, c2=None, bump=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L, N = nt.links, nt.nodes.new; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if glow: b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = glow; out = b.outputs[0]
    else:
        g = N('ShaderNodeNewGeometry'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = size; n.inputs['Detail'].default_value = 7; L.new(g.outputs['Position'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); a, z = c, c2 or tuple(q * (1 + var) for q in c); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .68; r.color_ramp.elements[0].color = (*(tuple(q * (1 - var) for q in a) if not c2 else a), 1); r.color_ramp.elements[1].color = (*z, 1); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); out = b.outputs[0]
        if bump: q = N('ShaderNodeBump'); q.inputs['Strength'].default_value = .6; q.inputs['Distance'].default_value = bump; L.new(n.outputs[0], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal'])
        if thin: t = N('ShaderNodeBsdfTranslucent'); L.new(r.outputs[0], t.inputs[0]); mx = N('ShaderNodeMixShader'); mx.inputs[0].default_value = thin; L.new(out, mx.inputs[1]); L.new(t.outputs[0], mx.inputs[2]); out = mx.outputs[0]
    if haze: air(nt, out, *HAZE)
    return m


def drum(Q, k, cx, cy, P, n=24, tx=0, ty=0):
    """A round thing from (radius, height) pairs. It can lean, by tx and ty for every metre up."""
    z0 = P[0][1]; Q.put(k, [(cx + r * math.cos(2 * math.pi * i / n) + (z - z0) * tx, cy + r * math.sin(2 * math.pi * i / n) + (z - z0) * ty, z) for r, z in P for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)])
def pipe(Q, k, P, r, n=8):
    V_, F = [], []
    for i, p in enumerate(P):
        d = (Vector(P[min(i + 1, len(P) - 1)]) - Vector(P[max(i - 1, 0)])).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((1, 0, 0))).normalized(); b = d.cross(a); q = r(i / (len(P) - 1)) if callable(r) else r; V_ += [tuple(Vector(p) + a * q * math.cos(2 * math.pi * j / n) + b * q * math.sin(2 * math.pi * j / n)) for j in range(n)]
    for i in range(len(P) - 1): F += [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for j in range(n)]
    Q.put(k, V_, F)
def blob(Q, k, x, y, z, r, R, n=46, flat=.8, leaf=.34):
    """A mop of leaves."""
    for _ in range(n):
        d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * r * R.uniform(.55, 1); c = Vector((x + d.x, y + d.y, z + d.z * flat)); u = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, .6))).normalized(); w = u.cross(d.normalized() + Vector((.1, 0, 0))).normalized(); s = r * leaf * R.uniform(.6, 1.2); Q.put(k, [tuple(c + u * s), tuple(c + w * s * .55), tuple(c - u * s), tuple(c - w * s * .55)], [(0, 1, 2, 3)])


# ---- the far end of time
def spire(Q, x, y, top, r, R, kind):
    b = -210; h = top - b; prof = {0: [(.55, 0), (.50, .45), (.62, .60), (1.0, .68), (.86, .74), (.50, .80), (.34, .88), (.10, .96), (.02, 1)], 1: [(.80, 0), (.72, .5), (.60, .72), (.42, .86), (.20, .95), (.02, 1)], 2: [(.42, 0), (.38, .62), (.40, .70), (1.35, .735), (1.42, .75), (1.30, .765), (.40, .80), (.30, .90), (.03, 1)], 3: [(.50, 0), (.80, .4), (.95, .62), (.80, .80), (.45, .92), (.05, 1)]}[kind]; P = []
    for (r0, t0), (r1, t1) in zip(prof, prof[1:]):
        for i in range(6): t = i / 6; s = t * t * (3 - 2 * t); P.append((r * (r0 + (r1 - r0) * s), b + h * (t0 + (t1 - t0) * t)))
    P.append((r * prof[-1][0], top)); drum(Q, 'pearl' if R.random() < .7 else 'rose', x, y, P, 32); at = lambda z: float(np.interp(z, [p[1] for p in P], [p[0] for p in P]))
    for z in np.arange(top - h * .05, max(-60, b), -R.uniform(11, 19)):      # lit floors, like rings round a finger
        q = at(z); drum(Q, R.choice(('teal', 'teal', 'warm')), x, y, [(q + .12, z), (q + .30, z + .30), (q + .12, z + .6)], 32)
    for _ in range(int(h * .8)):      # windows
        z = R.uniform(-70, top - h * .06); a = R.uniform(0, 6.28); q = at(z) + .10; w, e = .55 / max(q, .6), 1.1; Q.put('warm' if R.random() < .75 else 'teal', [(x + q * math.cos(a + s * w), y + q * math.sin(a + s * w), z + t * e) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)])
    if kind == 2:      # a garden on the big dish
        z = b + h * .768; q = r * 1.2; drum(Q, 'grass', x, y, [(q, z - .3), (q, z + .4), (.1, z + .6)], 32); [blob(Q, R.choice(('leafA', 'leafB')), x + math.cos(a) * d, y + math.sin(a) * d, z + 2.6, R.uniform(1.6, 2.8), R) for a, d in ((R.uniform(0, 6.28), R.uniform(q * .45, q * .9)) for _ in range(16))]
    drum(Q, 'beam', x, y, [(r * .05 + .15, top - 1), (.05, top + h * .07)], 8)
def island(Q, x, y, z, r, R):
    n = 40; f = lambda a: 1 + .16 * math.sin(a * 2 + x) + .10 * math.sin(a * 5 + y); V_ = []; L_ = [(1.0, 0), (.98, -.10), (.80, -.28), (.52, -.55), (.26, -.85), (.05, -1.15)]
    for k, (q, h) in enumerate(L_): V_ += [(x + r * q * f(2 * math.pi * i / n) * math.cos(2 * math.pi * i / n) * (1 + .10 * R.uniform(-1, 1) * (k > 1)), y + r * q * f(2 * math.pi * i / n) * math.sin(2 * math.pi * i / n) * (1 + .10 * R.uniform(-1, 1) * (k > 1)), z + r * h * (1 + .22 * R.uniform(-1, 1) * (k > 1))) for i in range(n)]
    Q.put('rock', V_, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(len(L_) - 1) for i in range(n)]); Q.put('grass', [(x + r * q * f(2 * math.pi * i / n) * math.cos(2 * math.pi * i / n), y + r * q * f(2 * math.pi * i / n) * math.sin(2 * math.pi * i / n), z + (1 - q) * r * .10 + .02) for q in (1.0, .5, .01) for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)])
    for _ in range(int(r * 2.0)): a, d = R.uniform(0, 6.28), r * .86 * math.sqrt(R.random()); p, q = x + d * math.cos(a), y + d * math.sin(a); s = R.uniform(.10, .20) * r; drum(Q, 'bark', p, q, [(s * .10, z), (s * .07, z + s * 1.1)], 7); blob(Q, R.choice(('leafA', 'leafA', 'leafB', 'leafC')), p, q, z + s * 1.5, s * .8, R, 70)
    for _ in range(3): a = R.uniform(0, 6.28); d = r * .45; p, q = x + d * math.cos(a), y + d * math.sin(a); s = r * R.uniform(.09, .15); drum(Q, 'pearl', p, q, [(s, z), (s, z + s * .8), *[(s * 1.08 * math.cos(t), z + s * .8 + s * 1.08 * math.sin(t)) for t in np.linspace(0, math.pi / 2 - .02, 8)]], 20); drum(Q, 'warm', p, q, [(s * 1.01, z + s * .35), (s * 1.01, z + s * .55)], 20)
def far():
    bpy.ops.wm.read_factory_settings(use_empty=True); R = random.Random(22); Q = Heap(); o = airsky.build(1700, 820); me = o.data
    c = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', c); c = c.reshape(-1, 3); c[:, 2] = c[:, 2] * .50 + 2; c[:, :2] *= .50; me.vertices.foreach_set('co', c.ravel()); me.update()
    m = bpy.data.materials.new('cloud'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.90, .86, .94, 1); b.inputs['Roughness'].default_value = 1; t = nt.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value = (1, .66, .74, 1); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .35; nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); air(nt, mx.outputs[0], (.93, .56, .58), 2600); me.materials.append(m)
    M = dict(pearl=paint('pearl', (.72, .74, .84), rough=.28, var=.05), rose=paint('rose', (.80, .60, .64), rough=.28, var=.05), teal=paint('teal', (.16, .86, .78), 1.15), warm=paint('warm', (1, .66, .32), 1.25), beam=paint('beam', (.60, .90, 1), 1.4), grass=paint('grass', (.16, .40, .22), rough=.9, var=.3, size=.3), leafA=paint('leafA', (.20, .58, .46), rough=.6, thin=.4, var=.3), leafB=paint('leafB', (.72, .36, .62), rough=.6, thin=.4, var=.25), leafC=paint('leafC', (.88, .66, .34), rough=.6, thin=.4, var=.2), rock=paint('rock', (.33, .29, .40), rough=.9, var=.35, size=.12, bump=1.5), bark=paint('bark', (.60, .56, .60), rough=.8), glass=paint('glass', (.55, .80, .95), rough=.08, metal=.4))
    T_ = [(168, 330, 62, 15, 0), (193, 410, 96, 19, 2), (176, 620, 120, 24, 1), (205, 300, 34, 12, 3), (151, 430, 74, 17, 2), (140, 640, 104, 24, 0), (219, 520, 88, 21, 0), (230, 720, 128, 28, 1), (126, 380, 40, 14, 3), (114, 560, 92, 20, 2), (243, 430, 58, 16, 2), (256, 640, 100, 24, 0), (101, 720, 110, 24, 1), (88, 500, 66, 16, 0), (272, 480, 62, 16, 3), (184, 900, 130, 30, 0), (160, 980, 140, 34, 2), (212, 980, 120, 30, 2), (199, 1250, 150, 40, 1), (170, 1350, 150, 44, 0), (145, 1150, 120, 34, 1), (238, 1150, 130, 34, 2), (120, 1100, 130, 34, 0), (262, 1100, 120, 34, 1)]
    for a, d, h, r, k in T_: x, y = pol(a, d); spire(Q, x, y, h * 1.25 + 14, r * 1.05, R, k)
    for i, j, z in ((0, 1, -4), (1, 2, 16), (1, 3, -14), (4, 5, 4), (6, 7, 10), (8, 9, -10), (10, 11, 4), (0, 4, -18), (3, 6, -12), (2, 15, 20)):      # long thin bridges
        p, q = Vector((*pol(*T_[i][:2]), z)), Vector((*pol(*T_[j][:2]), z + 8)); n = 40; L_ = (q - p).length; P = [tuple(p.lerp(q, t) + Vector((0, 0, 4 * L_ * .07 * t * (1 - t)))) for t in np.linspace(0, 1, n)]; pipe(Q, 'pearl', P, 1.0, 8); pipe(Q, 'teal', [(a, b_, c_ + 1.15) for a, b_, c_ in P], .22, 5)
    for a, d, z, r in ((157, 120, -9, 17), (199, 150, 10, 15), (232, 170, -16, 21), (121, 190, 6, 20), (181, 240, 30, 18), (252, 260, 22, 20), (95, 230, -14, 22), (143, 330, 44, 22)): island(Q, *pol(a, d * .86), z + 6, r * 1.25, R)
    for _ in range(46):      # little boats of light, going home
        a, d, z = R.uniform(75, 285), R.uniform(90, 700), R.uniform(-22, 60); x, y = pol(a, d); s = .5 + d / 420; t = R.uniform(0, 6.28); pipe(Q, 'glass', [(x + math.cos(t) * s * u, y + math.sin(t) * s * u, z) for u in np.linspace(-1.5, 1.5, 9)], lambda u, s=s: s * .42 * math.sin(math.pi * min(.98, max(.02, u))), 8); pipe(Q, 'warm', [(x + math.cos(t) * s * u, y + math.sin(t) * s * u, z - s * .30) for u in (-.9, .9)], s * .10, 6)
    if EAST: [spire(Q, *pol(a, d), h, r, R, k) for a, d, h, r, k in ((52, 620, 70, 20, 0), (38, 900, 120, 28, 1), (17, 760, 84, 22, 3), (-12, 940, 110, 30, 0), (-33, 700, 74, 21, 2), (-52, 860, 104, 26, 1))]; [island(Q, *pol(a, d), z, r, R) for a, d, z, r in ((44, 210, 8, 20), (-40, 190, 2, 21), (6, 330, 26, 26))]
    Q.done(M)
def heavens(turn=0):
    """Dusk going over to night: stars, a great ringed world, two moons and a ribbon of green light."""
    xx = (np.linspace(A1, A0, W) + turn)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); a = np.zeros((H, W, 3), 'f4'); stops = [(-40, (.62, .36, .50)), (-3, (.98, .62, .52)), (1, (1.0, .70, .52)), (6, (.96, .55, .56)), (13, (.66, .36, .62)), (24, (.30, .22, .54)), (40, (.105, .115, .36)), (62, (.040, .055, .20))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    d3 = np.stack([np.cos(np.radians(yy)) * np.cos(np.radians(xx)), np.cos(np.radians(yy)) * np.sin(np.radians(xx)), np.sin(np.radians(yy))], -1); ang = lambda A, E: np.degrees(np.arccos(np.clip(d3 @ np.array((math.cos(rad(E)) * math.cos(rad(A)), math.cos(rad(E)) * math.sin(rad(A)), math.sin(rad(E)))), -1, 1))); g = ang(*SUN)[..., None]; a += np.array((1.0, .50, .28)) * (.34 * np.exp(-g / 22) + .30 * np.exp(-g / 7)); hi = np.clip((yy - 10) / 26, 0, 1)
    n1 = wave(xx / 26, yy / 1.9 + .6 * wave(xx, xx * 0, 17, 5), 1, 3) * .6 + wave(xx / 9, yy / .8 + wave(xx, xx * 0, 8, 6), 1, 4) * .32      # thin high cloud, and the green ribbons
    a += (np.clip(n1 * 1.6, 0, 1) * np.exp(-((yy - 10) / 7) ** 2))[..., None] * np.array((.42, .16, .10)); w = 31 + 5 * np.sin(np.radians(xx * 2.3 + 30)) + 3.0 * wave(xx, xx * 0, 19, 51) + 1.3 * wave(xx, xx * 0, 6, 52); up = yy - w; ray = .70 + .30 * wave(xx * 1.9, yy * .05, 1, 8) + .2 * wave(xx * 6, yy * .02, 1, 9); s_ = np.where(up > 0, np.exp(-up / 9.5), np.exp(up / 1.1)) * ray * (.5 + .5 * np.sin(np.radians(xx * 2.3 + 60)) ** 2); a += (s_ * .30)[..., None] * (np.array((.10, .95, .70)) * np.exp(-np.maximum(up, 0) / 9)[..., None] + np.array((.55, .22, .95)) * (1 - np.exp(-np.maximum(up, 0) / 9))[..., None])
    R = np.random.default_rng(9); pp = PPD
    for _ in range(int(16 * (A1 - A0))):
        x, e = R.uniform(0, W), R.uniform(8, E1); y = (E1 - e) * pp; i, j = int(y), int(x); m = R.random() ** 5; s = (.050 + .065 * m) * pp; r_ = min(12, int(s * 3.2) + 2)
        if i < 13 or i >= H - 13 or j < 13 or j >= W - 13: continue
        q, h = np.mgrid[i - r_:i + r_ + 1, j - r_:j + r_ + 1]; a[i - r_:i + r_ + 1, j - r_:j + r_ + 1] += (np.exp(-((q - y) ** 2 + (h - x) ** 2) / (2 * (s * .62) ** 2)) * (.16 + .9 * m) * np.clip((e - 8) / 26, 0, 1))[..., None] * np.array(((1, .90, .80), (.80, .92, 1), (1, 1, 1))[R.integers(3)])
    def world(A, E, r, cols, bands, ring=None, tilt=0, light=(-.62, -.30)):
        """A round world lit from one side, with a ring that goes behind it and in front."""
        nonlocal a
        u, v = (xx - A) * np.cos(np.radians(yy)) * -1, yy - E; ct, st = math.cos(rad(tilt)), math.sin(rad(tilt)); p, q = (u * ct + v * st) / r, (-u * st + v * ct) / r; rr = np.hypot(p, q); disc = np.clip((1 - rr) * r * pp * .8 + .5, 0, 1); z = np.sqrt(np.clip(1 - rr ** 2, 0, 1)); lx, ly = light; lz = math.sqrt(max(0, 1 - lx * lx - ly * ly)); pu, qv = u / r, v / r; sun = np.clip((pu * lx + qv * ly + z * lz) * 1.15 + .12, 0, 1) ** .8
        k = np.clip(.5 + .5 * np.sin(q * bands + 1.1 * wave(p * 1.5 + 5, q * 9, 1, 5) + .6 * np.sin(q * bands * 2.3)) + .12 * wave(p * 5, q * 26, 1, 6), 0, 1)[..., None]; body = (np.array(cols[0]) * (1 - k) + np.array(cols[1]) * k) * (.10 + .95 * sun[..., None])
        def belt(front):
            nonlocal a
            e = q / .30; d = np.hypot(p, e); al = np.clip((d - 1.28) * 14, 0, 1) * np.clip((2.30 - d) * 14, 0, 1) * (.66 + .22 * np.sin(d * 17 + 1) + .12 * np.sin(d * 41)) * (1 - .9 * np.exp(-((d - 1.86) / .035) ** 2)); al = np.clip(al, 0, .92) * (q < 0 if front else q >= 0); shade = 1 - .56 * np.clip((1.0 - np.abs(p * .757 - e * .653)) * 7, 0, 1) * np.clip((p * .653 + e * .757) * 4, 0, 1);      # the world's own shadow, which falls behind it and away from the sun
            a = a * (1 - al[..., None] * .86) + (al * shade)[..., None] * np.array(ring) * .95
        if ring: belt(False)
        a = a * (1 - disc[..., None]) + (body * .92 + np.array((.16, .10, .20)) * .30) * disc[..., None]; a += (np.exp(-np.maximum(rr - 1, 0) * 9) * (1 - disc) * .12)[..., None] * np.array(cols[1])
        if ring: belt(True)
    world(203, 29, 9.6, ((.60, .38, .46), (1.0, .80, .64)), 17, (1.0, .84, .74), 20); world(160, 38, 2.5, ((.66, .66, .78), (.92, .90, .96)), 5); world(140, 20, 1.25, ((.80, .52, .44), (.98, .74, .60)), 4); return np.clip(a, 0, 1.15)


# ---- Mauritius, 1660
shore = lambda x, y: -.80 * y - .36 * x - 7.0 + 2.6 * np.sin(x * .055 + y * .020) + 1.1 * np.sin(x * .17 - y * .06) + .9 * wave(x, y, 14, 21)      # how far out to sea, in metres
def ground(x, y): d = shore(x, y); r = np.hypot(x, y); k = np.clip((r - 7) / 12, 0, 1); k = k * k * (3 - 2 * k); return np.where(d > -2, -.055 * (d + 2), .030 * np.minimum(-d - 2, 60) + .22 * wave(x, y, 9, 22) + .10 * wave(x, y, 3.1, 23)) * k
def sheet(name, f, mat, rmax=420, n_a=900, n_r=420, r0=.3):
    a = np.linspace(0, 2 * np.pi, n_a, endpoint=False); r = r0 * (rmax / r0) ** np.linspace(0, 1, n_r); A, Rr = np.meshgrid(a, r); x, y = Rr * np.cos(A), Rr * np.sin(A); v = np.stack([x, y, f(x, y)], -1).reshape(-1, 3); i = np.arange(n_r - 1)[:, None] * n_a + np.arange(n_a)[None]; j = np.arange(n_r - 1)[:, None] * n_a + (np.arange(n_a)[None] + 1) % n_a; add(name, [tuple(q) for q in v.tolist()], np.stack([i, i + n_a, j + n_a, j], -1).reshape(-1, 4).tolist(), mat, True)
def palm(Q, x, y, h, R, lean=None):
    z = float(ground(np.array(x), np.array(y))) - .2; a = R.uniform(0, 6.28) if lean is None else lean; b = R.uniform(.10, .30) * h; P = [(x + math.cos(a) * b * t * t, y + math.sin(a) * b * t * t, z + h * t) for t in np.linspace(0, 1, 15)]; pipe(Q, 'trunk', P, lambda t: .19 - .085 * t + (.10 * (1 - t) ** 8) + .010 * math.sin(t * h * 9), 9); tx, ty, tz = P[-1]; n = R.randint(15, 19)
    for i in range(3): blob(Q, 'nut', tx + .18 * math.cos(i * 2.1), ty + .18 * math.sin(i * 2.1), tz - .15, .14, R, 26, 1, .7)
    for i in range(n):
        t0 = 2 * math.pi * i / n + R.uniform(-.15, .15); up = R.uniform(-.15, 1.0); L_ = R.uniform(2.6, 3.5) * (h / 8) ** .35; spine = []; d = Vector((math.cos(t0), math.sin(t0), up)).normalized(); p = Vector((tx, ty, tz)); m = 20
        for k in range(m + 1): spine.append(p.copy()); p = p + d * (L_ / m); d = (d + Vector((0, 0, -.085 - .03 * (1 - up)))).normalized()
        pipe(Q, 'rib', [tuple(q) for q in spine], lambda t: .024 * (1 - t) + .004, 4); col = R.choice(('palmA', 'palmA', 'palmB'))
        for k in range(2, m * 2):
            u = k / 2; i0 = int(u); q = spine[i0].lerp(spine[min(i0 + 1, m)], u - i0); d = (spine[min(i0 + 1, m)] - spine[max(i0 - 1, 0)]).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); ll = L_ * .24 * math.sin(math.pi * min(1, .12 + .88 * k / (m * 2))) ** .7 + .05
            for e in (-1, 1): tip = q + (s * e * .86 + d * .55).normalized() * ll + Vector((0, 0, -ll * R.uniform(.28, .55))); w = d * .042; mid = q.lerp(tip, .5) + Vector((0, 0, ll * .07)); Q.put(col, [tuple(q - w * .6), tuple(q + w * .6), tuple(mid + w), tuple(tip), tuple(mid - w)], [(0, 1, 2, 3, 4)])
def bushy(Q, x, y, h, R, k=None):
    """An ebony tree: a few dark limbs and round heads of leaves."""
    z = float(ground(np.array(x), np.array(y))) - .2; k = k or R.choice(('leafA', 'leafB')); pipe(Q, 'bark', [(x, y, z), (x + .1, y, z + h * .3), (x + .1, y + .1, z + h * .55)], lambda t: h * (.035 - .018 * t), 8)
    for i in range(7): a = i * .9 + R.uniform(-.3, .3); d = h * R.uniform(.10, .34) * (i > 0); p = (x + d * math.cos(a), y + d * math.sin(a), z + h * R.uniform(.62, .90)); pipe(Q, 'bark', [(x + .1, y, z + h * .35), tuple(p)], h * .010, 5); blob(Q, k, *p, h * R.uniform(.17, .25), R, 420, .72, .17)
def beach():
    bpy.ops.wm.read_factory_settings(use_empty=True); R = random.Random(5); Q = Heap()
    sand = paint('sand', (.74, .56, .36), c2=(.86, .70, .48), rough=.95, size=2.2, bump=.05); nt = sand.node_tree; L, N = nt.links, nt.nodes.new; sheet('sand', ground, sand)
    sea = bpy.data.materials.new('sea'); sea.use_nodes = True; nt = sea.node_tree; L, N = nt.links, nt.nodes.new; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .12; at = N('ShaderNodeVertexColor'); at.layer_name = 'c'; L.new(at.outputs[0], b.inputs['Base Color']); L.new(at.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .20; g = N('ShaderNodeNewGeometry'); hs = []
    for s, q in ((.5, .30), (2.2, .07), (.12, .5)): n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = s; n.inputs['Detail'].default_value = 3; mp = N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, .42); mp.inputs['Scale'].default_value = (1, 2.4, 1); L.new(g.outputs['Position'], mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector']); m = N('ShaderNodeMath'); m.operation = 'MULTIPLY'; m.inputs[1].default_value = q; L.new(n.outputs[0], m.inputs[0]); hs.append(m.outputs[0])
    a1 = N('ShaderNodeMath'); L.new(hs[0], a1.inputs[0]); L.new(hs[1], a1.inputs[1]); a2 = N('ShaderNodeMath'); L.new(a1.outputs[0], a2.inputs[0]); L.new(hs[2], a2.inputs[1]); bp = N('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .5; L.new(a2.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); air(nt, b.outputs[0], (.62, .80, .92), 2600)
    LV = -.42; sheet('sea', lambda x, y: LV + .05 * np.sin(shore(x, y) * .9) * np.exp(-np.maximum(shore(x, y), 0) / 30), sea, 9000, 1000, 620, 6); o = bpy.data.objects['sea']; me = o.data; c = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', c); c = c.reshape(-1, 3); d = shore(c[:, 0], c[:, 1]); K = [(-4, (.62, .74, .62)), (6, (.22, .66, .62)), (18, (.055, .50, .56)), (60, (.020, .34, .48)), (170, (.012, .20, .38)), (900, (.010, .10, .26))]; col = np.stack([np.interp(d, [k[0] for k in K], [k[1][i] for k in K]) for i in range(3)], -1)
    edge = d - 6.0; lace = lambda at_, w: np.exp(-((edge - at_ - 1.3 * wave(c[:, 0], c[:, 1], 5, 31) - .5 * wave(c[:, 0], c[:, 1], 1.4, 32)) / w) ** 2); f = np.clip(1.1 * lace(0, .55) + .8 * lace(5.4, .42) * (wave(c[:, 0], c[:, 1], 9, 33) > -.25) + .5 * lace(12, .5) * (wave(c[:, 0], c[:, 1], 12, 34) > .1) + 1.0 * np.exp(-((d - 190 - 12 * wave(c[:, 0], c[:, 1], 60, 35)) / 5) ** 2), 0, 1)[:, None]; col = col * (1 - f) + np.array((.95, .97, .96)) * f; v = me.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); v.data.foreach_set('color', np.concatenate([col, np.ones((len(col), 1))], 1).astype('f4').ravel())
    for a, d, h in ((104, 15, 8.2), (113, 21, 9.5), (121, 17, 7.4), (128, 27, 10), (137, 24, 8.4), (143, 36, 9.6), (149, 31, 7.8), (152, 44, 9.0), (96, 24, 9), (88, 19, 8), (133, 40, 11), (117, 33, 10.5), (156, 52, 8.6)): palm(Q, *pol(a, d), h, R, rad(250 + R.uniform(-40, 40)))
    for _ in range(95):
        a = R.uniform(82, 162); d = R.uniform(30, 120) if a < 140 else R.uniform(48, 130); x, y = pol(a, d)
        if shore(np.array(x), np.array(y)) > -9: continue
        bushy(Q, x, y, R.uniform(5, 10), R) if R.random() < .7 else palm(Q, x, y, R.uniform(7, 12), R)
    for _ in range(240):      # low green stuff along the top of the beach
        a = R.uniform(82, 160); d = R.uniform(14, 60); x, y = pol(a, d); s = float(shore(np.array(x), np.array(y)))
        if s > -12: continue
        z = float(ground(np.array(x), np.array(y))); blob(Q, R.choice(('leafA', 'leafB', 'leafC')), x, y, z + .2, R.uniform(.4, 1.0), R, 60, .7, .3)
    for _ in range(26): a, d = R.uniform(150, 262), R.uniform(8, 30); x, y = pol(a, d); z = float(ground(np.array(x), np.array(y))); s = R.uniform(.05, .16); drum(Q, 'rock', x, y, [(s, z - .05), (s * .9, z + s * .35), (s * .4, z + s * .6), (.01, z + s * .62)], 9)
    Q.done(dict(trunk=paint('trunk', (.33, .27, .21), rough=.9, size=6, var=.35), rib=paint('rib', (.42, .44, .16)), nut=paint('nut', (.28, .24, .09)), palmA=paint('palmA', (.13, .30, .055), rough=.42, thin=.35, var=.25), palmB=paint('palmB', (.25, .36, .070), rough=.42, thin=.35, var=.25), leafA=paint('leafA', (.075, .215, .060), rough=.5, thin=.3, var=.35), leafB=paint('leafB', (.14, .27, .065), rough=.5, thin=.3, var=.35), leafC=paint('leafC', (.24, .35, .10), rough=.5, thin=.3, var=.3), bark=paint('bark', (.10, .085, .075), rough=.9), rock=paint('rock', (.22, .20, .20), rough=.9)))
    # green mountains, steep and broken, like the island's own
    n = 420; m = 60; V_ = []; rng = np.linspace(rad(84), rad(176), n); T = np.linspace(0, 1, m)
    for t in T: d = 620 + 900 * t; x, y = d * np.cos(rng), d * np.sin(rng); u = np.degrees(rng); ridge = 120 * np.exp(-((u - 118) / 13) ** 2) + 190 * np.exp(-((u - 139) / 6.5) ** 2) + 96 * np.exp(-((u - 156) / 9) ** 2) + 70 * np.exp(-((u - 97) / 10) ** 2); h = ridge * np.exp(-((t - .5) / .30) ** 2) * (1 + .28 * wave(x, y, 90, 41) + .16 * wave(x, y, 34, 42)) + 9 * wave(x, y, 16, 43); V_ += [(a, b_, c_) for a, b_, c_ in zip(x, y, np.maximum(h, -2) - 2)]
    add('hills', V_, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], paint('hills', (.085, .19, .075), c2=(.17, .28, .10), rough=.95, size=.020), True)
def blue():
    """A clean morning, with fat white clouds sitting along the horizon."""
    xx = np.linspace(A1, A0, W)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); a = np.zeros((H, W, 3), 'f4'); stops = [(-60, (.60, .78, .90)), (0, (.80, .90, .95)), (5, (.66, .84, .95)), (16, (.38, .66, .90)), (36, (.18, .46, .80)), (60, (.10, .32, .68))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    def pile(x, y, k): n = np.zeros_like(x); [n := n + q * airsky.two(x * s, y * s, 1, k + i) for i, (s, q) in enumerate(((1, .55), (2.3, .28), (5.1, .15), (11, .08)))]; return n
    e = np.clip(yy, .2, 60); b = pile(xx / 15 + 3, yy / 7.5, 7); env = np.exp(-((e - 7) / 7.5) ** 2) * (.72 + .28 * wave(xx, yy * 0, 23, 12)); d = np.clip((b * 1.25 * env - .26) * 5, 0, 1) * np.clip(e / 1.2, 0, 1); up = pile(xx / 15 + 3 - .05, (yy + 1.0) / 7.5, 7); lit_ = np.clip(.66 + (b - up) * 2.6, 0, 1)[..., None]; c = np.array((.66, .74, .84)) * (1 - lit_) + np.array((1.0, .985, .95)) * lit_; a = a * (1 - d[..., None] * .96) + c * d[..., None] * .96
    w = np.clip(wave(xx / 9 + yy / 14, yy / 2.6, 1, 15) * .7 + wave(xx / 3 + yy / 5, yy / 1.1, 1, 16) * .3, 0, 1) * np.exp(-((yy - 40) / 13) ** 2); a += w[..., None] * .22; return np.clip(a, 0, 1.05)


def rig(path, samples):
    w_ = bpy.data.worlds.new('w'); bpy.context.scene.world = w_; w_.use_nodes = True; b = w_.node_tree.nodes['Background']; b.inputs[0].default_value = ((.52, .42, .74, 1) if FAR else (.42, .66, .95, 1)); b.inputs[1].default_value = .34 if FAR else .85
    s = bpy.data.lights.new('sun', 'SUN'); s.energy = 7.5 if FAR else 3.7; s.color = (1, .50, .34) if FAR else (1, .90, .74); s.angle = rad(1.5); so = bpy.data.objects.new('sun', s); bpy.context.collection.objects.link(so); a, e = SUN; d = Vector((math.cos(rad(a)) * math.cos(rad(e)), math.sin(rad(a)) * math.cos(rad(e)), math.sin(rad(e)))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    if FAR: f = bpy.data.lights.new('fill', 'SUN'); f.energy = .7; f.color = (.55, .70, 1); f.angle = rad(20); fo = bpy.data.objects.new('fill', f); bpy.context.collection.objects.link(fo); fo.rotation_euler = Vector((.7, .2, .6)).to_track_quat('Z', 'Y').to_euler()
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6 if FAR else 1.5); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 20000; q = c if hasattr(c, 'panorama_type') else c.cycles; q.panorama_type = 'EQUIRECTANGULAR'; co.rotation_euler = (rad(90), 0, rad((A0 + A1) / 2 - 90)); half = (A1 - A0) / 2; q.longitude_min, q.longitude_max = -rad(half), rad(half); q.latitude_min, q.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 3; sc.cycles.sample_clamp_indirect = 1.5; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = path; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', 2)); bpy.ops.render.render(write_still=True)


if __name__ == '__main__':
    print(PART, W, H, flush=True); p = f'{G}/_chr_{PART}.png'
    if not os.environ.get('KEEP'): (far if FAR else beach)(); rig(p, SPP)      # KEEP=1 paints a new sky behind what's already been lit
    L = np.asarray(Image.open(p).convert('RGBA'), 'f4') / 255; al = L[..., 3:]; s = heavens() if PART == 'far' else blue() if not FAR else (lambda k: heavens() * (1 - k) + heavens(360) * k)((lambda q: q * q * (3 - 2 * q))(np.clip((32 - np.linspace(A1, A0, W)) / 64, 0, 1))[None, :, None]); out = s * (1 - al) + L[..., :3] * al
    if FAR:      # lights have a little halo
        src = np.clip((L[..., :3] * al - .72) * 2.4, 0, 1) * (np.linspace(E1, E0, H)[:, None, None] < 30); im = Image.fromarray((src * 255).astype('uint8')); out = out + sum(k * np.asarray(im.filter(ImageFilter.GaussianBlur(r * PPD)), 'f4') / 255 for k, r in ((.20, .16), (.22, .6), (.20, 1.8)))
    Image.fromarray((np.clip(out, 0, 1) * 255 + .5).clip(0, 255).astype('uint8')).save(f"{G}/chr_{'east' if EAST else 'vista' if FAR else 'dawn'}.jpg", quality=95); print(PART, 'done', flush=True)
