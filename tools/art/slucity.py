"""London by moonlight for the Victorian Detective, all painted from little 3D models: the city seen from the roof with every lamp out, the same city with its lamps lit, and the foggy street outside the study.

    python slucity.py roof|lit|street [pixels per degree] [samples]
Angles go anticlockwise from +x (east), so 180 is due west. Makes gen/slu_sky.jpg, gen/slu_lit.jpg and gen/slu_street.png."""
import sys
PART = sys.argv.pop(1) if len(sys.argv) > 1 else 'roof'
from santasky import *
A0, A1, E0, E1 = {'street': (-78, 78, -46, 58)}.get(PART, (84, 366, -42, 58)); PPD = float(sys.argv[1]) if len(sys.argv) > 1 else 6; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 16; W, H = round((A1 - A0) * PPD), round((E1 - E0) * PPD); LIT = PART == 'lit'; MOON = (147, 25); ROAD = {'street': -4.6}.get(PART, -15.0)
pol = lambda a, d: (d * math.cos(rad(a)), d * math.sin(rad(a)))


def fog(nt, b, far, top, amt):
    """Night air: it thickens with distance, and it lies deep in the streets with a wandering top."""
    L = nt.links; N = nt.nodes.new; V_ = lambda op, a, b_=None: (lambda m: (setattr(m, 'operation', op), [L.new(q, m.inputs[i]) if hasattr(q, 'links') else setattr(m.inputs[i], 'default_value', q) for i, q in enumerate((a, b_)) if q is not None], m.outputs[0])[2])(N('ShaderNodeMath'))
    lp = N('ShaderNodeLightPath'); g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); dist = V_('SUBTRACT', 1, V_('EXPONENT', V_('DIVIDE', lp.outputs['Ray Length'], -far)))
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .030 if PART != 'street' else .22; n.inputs['Detail'].default_value = 5; n.inputs['Distortion'].default_value = .6; L.new(g.outputs['Position'], n.inputs['Vector']); d2 = V_('ADD', V_('MULTIPLY', V_('SUBTRACT', n.outputs[0], .5), 9 if PART != 'street' else 2.4), V_('SUBTRACT', top, s.outputs[2])); deep = V_('MINIMUM', 1, V_('MAXIMUM', 0, V_('DIVIDE', d2, 6.5 if PART != 'street' else 3.4))); deep = V_('MULTIPLY', V_('POWER', deep, 1.15), amt)
    fac = V_('SUBTRACT', 1, V_('MULTIPLY', V_('SUBTRACT', 1, dist), V_('SUBTRACT', 1, deep))); fac = V_('MULTIPLY', fac, lp.outputs['Is Camera Ray']); e = N('ShaderNodeEmission'); r = N('ShaderNodeValToRGB'); c0, c1 = ((.090, .135, .235), (.255, .330, .480)) if not LIT else ((.036, .0150, .0040), (.190, .088, .024)); r.color_ramp.elements[0].position = .34; r.color_ramp.elements[1].position = .70; r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], e.inputs[0]); e.inputs[1].default_value = 1
    if LIT: L.new(V_('MAXIMUM', .02, V_('MULTIPLY', deep, V_('EXPONENT', V_('DIVIDE', lp.outputs['Ray Length'], -430)))), e.inputs[1])      # the lamps only light the fog that's down among them
    mx = N('ShaderNodeMixShader'); L.new(fac, mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0])


def skin(name, c, glow=0, rough=.85, tex_=None, size=3.0, var=.22, metal=0):
    """A plain colour with some grime in it, or a picture laid on from all sides."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; L = nt.links
    if glow: b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = glow
    else:
        g = nt.nodes.new('ShaderNodeNewGeometry'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .9 if PART != 'street' else 1.6; n.inputs['Detail'].default_value = 7; L.new(g.outputs['Position'], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - var * 2; r.inputs[4].default_value = 1 + var; L.new(n.outputs[0], r.inputs[0]); mu = nt.nodes.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; mu.inputs[6].default_value = (*c, 1)
        cb = nt.nodes.new('ShaderNodeCombineColor'); [L.new(r.outputs[0], cb.inputs[i]) for i in range(3)]; L.new(cb.outputs[0], mu.inputs[7]); out = mu.outputs[2]
        if tex_: im = tri(nt, tex_, size); m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.blend_type = 'MULTIPLY'; m2.inputs[0].default_value = 1; L.new(out, m2.inputs[6]); L.new(im.outputs[0], m2.inputs[7]); out = m2.outputs[2]; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .02; L.new(im.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
        L.new(out, b.inputs['Base Color'])
    fog(nt, b, 620 if PART != 'street' else 46, -6.6 if PART != 'street' else -1.6, .93 if not LIT else .80) if PART != 'street' else fog(nt, b, 46, -2.2, .72); return m


BR = ('b0', 'b1', 'b2', 'b3')
def terrace(Q, R, x, y, rot, n, lamps, d=9.0, near=True, hh=None):
    """A row of n tall houses with slate roofs, a chimney stack between each pair and their windows mostly dark. The street is on the -y side."""
    c, s = math.cos(rot), math.sin(rot); M = lambda p, q, r: (x + p * c - q * s, y + p * s + q * c, ROAD + r); w = R.uniform(5.2, 6.4); X = -n * w / 2; wall = R.choice(BR); h0 = hh or R.uniform(9.2, 12.4); rise = R.uniform(2.4, 3.4)
    for i in range(n):
        if R.random() < .25: wall = R.choice(BR)
        h = h0 + R.choice((0, 0, 0, .5, -.5, 1.1)); a, b = X + i * w, X + (i + 1) * w; Q.box(wall, M, a, b, -d / 2, d / 2, 0, h); ov = .28; Q.put('slate', [M(p, q, r) for p in (a, b) for q, r in ((-d / 2 - ov, h - .1), (0, h + rise), (d / 2 + ov, h - .1))], [(0, 3, 4, 1), (1, 4, 5, 2)]); Q.put(wall, [M(p, q, r) for p in (a + .001, b - .001) for q, r in ((-d / 2, h - .2), (0, h + rise - .03), (d / 2, h - .2))], [(0, 1, 2), (5, 4, 3)])
        Q.box('trim', M, a, b, -d / 2 - .34, -d / 2, h - .42, h - .08); Q.box('trim', M, a, b, d / 2, d / 2 + .20, h - .30, h - .08)
        if near and R.random() < .55:      # a dormer in the roof
            p = (a + b) / 2 + R.uniform(-.8, .8); q0 = -d * .36; z0 = h + rise * .18; Q.box(wall, M, p - .75, p + .75, q0, 0, z0, z0 + 1.55); Q.put('slate', [M(p + e, q, r) for q in (q0 - .2, .2) for e, r in ((-.95, z0 + 1.5), (0, z0 + 2.2), (.95, z0 + 1.5))], [(0, 1, 4, 3), (1, 2, 5, 4)]); Q.quad(R.choices(('dark', 'late', 'glow'), (.52, .44, .04))[0], M(p - .42, q0 - .03, z0 + .25), M(p + .42, q0 - .03, z0 + .25), M(p + .42, q0 - .03, z0 + 1.35), M(p - .42, q0 - .03, z0 + 1.35)); Q.box('trim', M, p - .03, p + .03, q0 - .07, q0 - .02, z0 + .25, z0 + 1.35); Q.box('trim', M, p - .42, p + .42, q0 - .07, q0 - .02, z0 + .78, z0 + .84)
        fl = 3 if h > 8.6 else 2; m = 3 if near else 2
        for side in (-1, 1):
            Y = side * d / 2
            for f in range(fl + (1 if h > 11.4 else 0)):
                for k in range(m):
                    p = a + w * (k + .5) / m; r = 1.1 + f * (h - 1.4) / (fl + (1 if h > 11.4 else 0)); ww, hw = .46 if near else .7, .78; P = [M(p + u * ww, Y + side * .03, r + .9 + v_ * hw) for u, v_ in (((-1, -1), (1, -1), (1, 1), (-1, 1))[::1 if side < 0 else -1])]; Q.quad(R.choices(('dark', 'late', 'glow'), (.60, .375, .025))[0], *P)
                    if near: Q.box('trim', M, p - .57, p + .57, *sorted((Y, Y + side * .12)), r + .9 - hw - .14, r + .9 - hw); Q.box('trim', M, p - .02, p + .02, *sorted((Y, Y + side * .06)), r + .9 - hw, r + .9 + hw); Q.box('trim', M, p - ww, p + ww, *sorted((Y, Y + side * .06)), r + .88, r + .94)
    for i in range(n + 1):      # the stacks, each with its row of pots
        p = X + i * w; t = h0 + rise + R.uniform(.9, 1.7); q = R.choice((-.16, 0, .16)) * d; L_ = R.uniform(1.7, 3.0); Q.box(R.choice(BR), M, p - .42, p + .42, q - L_ / 2, q + L_ / 2, h0 - .5, t); Q.box('trim', M, p - .52, p + .52, q - L_ / 2 - .1, q + L_ / 2 + .1, t, t + .16)
        k = int(L_ / .46)
        for j in range(k):
            qq = q - L_ / 2 + L_ * (j + .5) / k; e = R.uniform(.55, 1.05); r = .135; 
            if near: N_ = 8; Q.put('pot', [M(p + r * u * math.cos(2 * math.pi * g / N_), qq + r * u * math.sin(2 * math.pi * g / N_), t + .16 + z) for z, u in ((0, 1.15), (e * .8, .85), (e * .82, 1.15), (e, 1.1)) for g in range(N_)], [(a_ * N_ + g, a_ * N_ + (g + 1) % N_, (a_ + 1) * N_ + (g + 1) % N_, (a_ + 1) * N_ + g) for a_ in range(3) for g in range(N_)] + [tuple(3 * N_ + g for g in range(N_))])
            else: Q.box('pot', M, p - r, p + r, qq - r, qq + r, t + .16, t + .16 + e)


def post(Q, x, y, z, lit='lamp', s=1.0):
    I = lambda p, q, r: (x + p * s, y + q * s, z + r * s); Q.box('iron', I, -.06, .06, -.06, .06, 0, 3.1); Q.box('iron', I, -.11, .11, -.11, .11, 0, .7); Q.box('iron', I, -.40, .40, -.03, .03, 2.86, 2.92)
    v = [I(a * u, b * u, r) for u, r in ((.10, 3.12), (.20, 3.62), (.22, 3.64), (.05, 3.86)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; Q.put(lit, v[:8], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]); Q.put('iron', v[8:], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4, 5, 6, 7)])


def drum(Q, k, cx, cy, P, n=40):
    """A round thing from (radius, height) pairs, heights above the road."""
    Q.put(k, [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), ROAD + z) for r, z in P for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)])


def spire(Q, x, y, rot, h, R, w=2.6, top=None):
    c, s = math.cos(rot), math.sin(rot); M = lambda p, q, r: (x + p * c - q * s, y + p * s + q * c, ROAD + r); Q.box('stone', M, -w, w, -w, w, 0, h * .56); Q.box('trim', M, -w - .25, w + .25, -w - .25, w + .25, h * .56, h * .56 + .5); [Q.put('stone', [M(a * w + u * .5, b * w + v_ * .5, h * .56) for u, v_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [M(a * w, b * w, h * .56 + 3.4)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]) for a in (-1, 1) for b in (-1, 1)]; Q.put('slate', [M(a * w * .86, b * w * .86, h * .56 + .5) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [M(0, 0, h)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for q, n_ in ((-1, 1), (1, -1)): Q.quad('dark', M(-w * .35, q * (w + .05), h * .36), M(w * .35 * n_ * (1 if n_ > 0 else -1), q * (w + .05), h * .36), M(w * .35, q * (w + .05), h * .50), M(-w * .35, q * (w + .05), h * .50))
    Q.box(R.choice(BR) if False else 'stone', M, -w * 1.5, w * 1.5, w, w + 15, 0, 8); Q.put('slate', [M(p, q, r) for q in (w, w + 15.4) for p, r in ((-w * 1.6, 7.9), (0, 12.4), (w * 1.6, 7.9))], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5)])


def clocktower(Q, x, y, rot):
    """The tall clock tower by the river. Its faces are dark till the lamps come back."""
    c, s = math.cos(rot), math.sin(rot); M = lambda p, q, r: (x + p * c - q * s, y + p * s + q * c, ROAD + r); w = 5.2; Q.box('gilt', M, -w, w, -w, w, 0, 52)
    for side in range(4):
        ca, sa = [(1, 0), (0, 1), (-1, 0), (0, -1)][side]; K = lambda u, o, r: M(ca * (w + o) - sa * u, sa * (w + o) + ca * u, r)
        for u in np.linspace(-w, w, 7): Q.put('trim', [K(u + e, o, r) for r in (0, 50) for e, o in ((-.22, 0), (-.22, .35), (.22, .35), (.22, 0))], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)])
        for r in range(6, 50, 7): Q.quad('trim', K(-w, .30, r), K(w, .30, r), K(w, .30, r + .5), K(-w, .30, r + .5))
        for r in range(9, 48, 7):
            for u in (-3.4, -1.7, 0, 1.7, 3.4): Q.quad('dark', K(u - .32, .12, r), K(u + .32, .12, r), K(u + .32, .12, r + 3.6), K(u - .32, .12, r + 3.6))
        N_ = 40; Q.put('trim', [K(4.9 * math.cos(t), 1.20, 58.2 + 4.9 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, N_, endpoint=False)], [tuple(range(N_))]); Q.put('face', [K(4.3 * math.cos(t), 1.28, 58.2 + 4.3 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, N_, endpoint=False)], [tuple(range(N_))])
        for h_ in range(12): t = h_ * math.pi / 6; p0, p1 = 3.4, 4.1; Q.quad('ink', *[K(r * math.cos(t) - e * math.sin(t), 1.33, 58.2 + r * math.sin(t) + e * math.cos(t)) for r, e in ((p0, -.15), (p1, -.15), (p1, .15), (p0, .15))])
        for t, l, e in ((math.pi / 2, 3.5, .14), (math.pi, 2.3, .22)): Q.quad('ink', *[K(r * math.cos(t) - q * math.sin(t), 1.36, 58.2 + r * math.sin(t) + q * math.cos(t)) for r, q in ((-.5, -e), (l, -e * .5), (l, e * .5), (-.5, e))])
        for u in np.linspace(-4.6, 4.6, 7): Q.quad('late', K(u - .42, .95 - .0, 65.9), K(u + .42, .95, 65.9), K(u + .42, .95, 69.6), K(u - .42, .95, 69.6))
    Q.box('gilt', M, -w - 1.1, w + 1.1, -w - 1.1, w + 1.1, 52, 65); Q.box('trim', M, -w - 1.5, w + 1.5, -w - 1.5, w + 1.5, 64.6, 65.4); Q.box('gilt', M, -w - .8, w + .8, -w - .8, w + .8, 65.4, 70); Q.box('trim', M, -w - 1.2, w + 1.2, -w - 1.2, w + 1.2, 70, 70.6)
    for z0, z1, a, b in ((70.6, 79, w + .9, 2.7), (82.5, 96, 2.9, .12)): Q.put('slate', [M(p * e, q * e, z) for e, z in ((a, z0), (b, z1)) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4, 5, 6, 7)])
    Q.box('gilt', M, -2.6, 2.6, -2.6, 2.6, 79, 82.5); [Q.put('gilt', [M(a * (w + .9) + u * .7, b * (w + .9) + v_ * .7, 70.6) for u, v_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [M(a * (w + .9), b * (w + .9), 77)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]) for a in (-1, 1) for b in (-1, 1)]; Q.box('gold', M, -.12, .12, -.12, .12, 96, 99)


def cathedral(Q, x, y):
    """A great dome on a ring of columns."""
    drum(Q, 'stone', x, y, [(19, 0), (19, 30), (17.5, 30.3), (17.5, 46)]); drum(Q, 'trim', x, y, [(17.5, 46), (19.8, 46), (19.8, 47.5), (15.6, 47.5), (15.6, 53), (16.4, 53), (16.4, 54), (15, 54)]); drum(Q, 'slate', x, y, [(15.0 * math.cos(t), 54 + 19 * math.sin(t)) for t in np.linspace(0, math.pi / 2 * .90, 14)], 64); drum(Q, 'stone', x, y, [(2.9, 72), (2.9, 79), (3.4, 79), (3.4, 80), (0.1, 86)], 20); I = lambda p, q, r: (x + p, y + q, ROAD + r); Q.box('gold', I, -.15, .15, -.15, .15, 85, 91); Q.box('gold', I, -1.1, 1.1, -1.1, 1.1, 88, 88.4)
    for i in range(32): a = 2 * math.pi * i / 32; drum(Q, 'trim', x + 19 * math.cos(a), y + 19 * math.sin(a), [(.62, 31), (.55, 45.9)], 10)
    for i in range(32): a = 2 * math.pi * (i + .5) / 32; u = (-math.sin(a), math.cos(a)); Q.quad('late' if i % 2 else 'dark', *[(x + 17.6 * math.cos(a) + u[0] * e, y + 17.6 * math.sin(a) + u[1] * e, ROAD + z) for e, z in ((-.8, 33), (.8, 33), (.8, 42), (-.8, 42))])
    for a in (35, 215): c, s = math.cos(rad(a)), math.sin(rad(a)); M = lambda p, q, r: (x + p * c - q * s, y + p * s + q * c, ROAD + r); Q.box('stone', M, 15, 52, -9, 9, 0, 24); Q.put('slate', [M(p, q, r) for p in (15, 52.5) for q, r in ((-9.6, 23.8), (0, 30), (9.6, 23.8))], [(0, 3, 4, 1), (1, 4, 5, 2), (3, 5, 4)]); [(Q.box('stone', M, 46, 54, q - 4, q + 4, 0, 36), Q.put('slate', [M(50 + a_ * 4, q + b * 4, 36) for a_, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [M(50, q, 50)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])) for q in (-13, 13)]


def bridge(Q, a, b, R, lamps):
    """Two stone towers with a walkway between them high over the river, and the road running through."""
    a, b = Vector((*a, 0)), Vector((*b, 0)); D = (b - a); L_ = D.length; D.normalize(); rot = math.atan2(D.y, D.x); c, s = math.cos(rot), math.sin(rot); M = lambda p, q, r: (a.x + p * c - q * s, a.y + p * s + q * c, ROAD + r); Q.box('stone', M, 0, L_, -5, 5, 2.4, 4.0); Q.box('trim', M, 0, L_, -5.3, -4.9, 4.0, 5.1); Q.box('trim', M, 0, L_, 4.9, 5.3, 4.0, 5.1)
    for t in (.33, .67):
        p = L_ * t; Q.box('stone', M, p - 7, p + 7, -8, 8, -3, 3); [Q.box('stone', M, p - 4.6, p + 4.6, q * 6.4 - 2.2, q * 6.4 + 2.2, 3, 16) for q in (-1, 1)]; Q.box('stone', M, p - 4.6, p + 4.6, -8.6, 8.6, 16, 33); Q.box('trim', M, p - 5, p + 5, -9, 9, 33, 33.8); Q.put('slate', [M(p + u * 4.2, v_ * 8.2, 33.8) for u, v_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [M(p, -3.5, 45), M(p, 3.5, 45)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5)])
        for u in (-1, 1):
            for v_ in (-1, 1): X, Y = M(p + u * 4.6, v_ * 8.6, 0)[:2]; drum(Q, 'stone', X, Y, [(1.5, 3), (1.5, 36), (1.8, 36), (1.8, 37), (.05, 45)], 12)
        for z in (19, 25):
            for v_ in (-5, -1.7, 1.7, 5): [Q.quad(R.choice(('late', 'dark')), M(p + u * 4.68, v_ - .7, z), M(p + u * 4.68, v_ + .7, z), M(p + u * 4.68, v_ + .7, z + 3.4), M(p + u * 4.68, v_ - .7, z + 3.4)) for u in (-1, 1)]
    for q in (-4.2, 4.2): Q.box('iron', M, L_ * .33, L_ * .67, q - 1.0, q + 1.0, 26, 29.2); Q.box('trim', M, L_ * .33, L_ * .67, q - 1.1, q + 1.1, 29.2, 29.6)
    for q in (-6.5, 6.5):      # the chains
        for p0, p1, z0, z1 in ((0, L_ * .33, 7, 30), (L_ * .67, L_, 30, 7)):
            P = [(p0 + (p1 - p0) * t, z0 + (z1 - z0) * t - 6 * 4 * t * (1 - t) * .55) for t in np.linspace(0, 1, 12)]; [Q.put('iron', [M(p, q - .2, z), M(p, q + .2, z), M(p, q + .2, z + .8), M(p, q - .2, z + .8), M(p_, q - .2, z_), M(p_, q + .2, z_), M(p_, q + .2, z_ + .8), M(p_, q - .2, z_ + .8)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]) for (p, z), (p_, z_) in zip(P, P[1:])]; [Q.box('iron', M, p - .08, p + .08, q - .08, q + .08, 4, z) for p, z in P[1:-1]]
    for i in range(12): p = L_ * (i + .5) / 12; [post(Q, *M(p, q, 0)[:2], ROAD + 4) for q in (-4.7, 4.7)]


def ship(Q, x, y, rot, s, R):
    c, sn = math.cos(rot), math.sin(rot); M = lambda p, q, r: (x + (p * c - q * sn) * s, y + (p * sn + q * c) * s, ROAD - 2.0 + r * s); Q.put('hull', [M(*p) for p in ((-9, -1.8, 0), (7, -1.9, 0), (11, 0, 0), (7, 1.9, 0), (-9, 1.8, 0), (-10, -2.3, 3), (7.6, -2.5, 2.6), (13, 0, 3.4), (7.6, 2.5, 2.6), (-10, 2.3, 3))], [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)] + [(5, 6, 7, 8, 9)])
    for p, h in ((-5, 15), (0, 19), (6, 16)): Q.box('hull', M, p - .18, p + .18, -.18, .18, 2, h); [Q.box('hull', M, p - .1, p + .1, -l, l, z, z + .22) for z, l in ((h * .42, 4.4), (h * .64, 3.4), (h * .82, 2.3))]; [Q.put('hull', [M(p, q * .05, h * .9), M(p, q * .05, h * .9 - .15), M(p + e, q * 2.2, 2.8), M(p + e, q * 2.2, 2.95)], [(0, 1, 2, 3)]) for q in (-1, 1) for e in (-.9, .9)]


def grown(Q, k, at, f):
    """Build something, then make it k times the size about a spot on the ground."""
    q = Heap(); f(q)
    for m, v in q.v.items(): Q.put(m, [(at[0] + (x - at[0]) * k, at[1] + (y - at[1]) * k, ROAD + (z - ROAD) * k) for x, y, z in v], q.f[m])


def rig(path, samples, w, h):
    w_ = bpy.data.worlds.new('w'); bpy.context.scene.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.16, .25, .50, 1); w_.node_tree.nodes['Background'].inputs[1].default_value = 0 if LIT else .20
    if not LIT: s = bpy.data.lights.new('moon', 'SUN'); s.energy = 1.5; s.color = (.62, .76, 1); s.angle = rad(1.2); so = bpy.data.objects.new('moon', s); bpy.context.collection.objects.link(so); a, e = MOON if PART != 'street' else (112, 44); d = Vector((math.cos(rad(a)) * math.cos(rad(e)), math.sin(rad(a)) * math.cos(rad(e)), math.sin(rad(e)))); so.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    c = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(co); co.location = (0, 0, 1.6); bpy.context.scene.camera = co; c.type = 'PANO'; c.clip_end = 9000; q = c if hasattr(c, 'panorama_type') else c.cycles; q.panorama_type = 'EQUIRECTANGULAR'; co.rotation_euler = (rad(90), 0, rad((A0 + A1) / 2 - 90)); half = (A1 - A0) / 2; q.longitude_min, q.longitude_max = -rad(half), rad(half); q.latitude_min, q.latitude_max = rad(E0), rad(E1)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.cycles.sample_clamp_indirect = 1.5; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = path; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', 3)); bpy.ops.render.render(write_still=True)


def paints():
    warm = (1, .60, .22); G0 = lambda k: k if LIT else 0
    return dict(b0=skin('b0', (.20, .125, .085)), b1=skin('b1', (.155, .085, .066)), b2=skin('b2', (.25, .195, .135)), b3=skin('b3', (.115, .090, .085)), slate=skin('slate', (.095, .105, .130), rough=.42), trim=skin('trim', (.36, .33, .29)), pot=skin('pot', (.34, .155, .085)), stone=skin('stone', (.34, .315, .28)), gilt=skin('gilt', (.40, .32, .20)), iron=skin('iron', (.030, .032, .038), rough=.5), hull=skin('hull', (.055, .040, .034)), gold=skin('gold', (.75, .50, .16), rough=.3, metal=1), ink=skin('ink', (.02, .02, .03)),
        dark=skin('dark', (.030, .040, .065), rough=.10), glow=skin('glow', warm, 1.5 if not LIT else .9), late=skin('late', (1, .54, .18), .95) if LIT else skin('late', (.030, .040, .065), rough=.10), lamp=skin('lamp', (1, .72, .36), 34) if LIT else skin('lamp', (.10, .12, .15), rough=.2), face=skin('face', (1, .86, .60), 1.15) if LIT else skin('face', (.46, .44, .40), rough=.4), ground=skin('ground', (.070, .068, .072), rough=.55), water=skin('water', (.016, .026, .044), rough=.13), hill=skin('hill', (.035, .042, .050)))


def city():
    bpy.ops.wm.read_factory_settings(use_empty=True); M = paints(); Q = Heap(); R = random.Random(12); lamps = []
    bx = lambda y: -178 - 30 * math.sin(y / 190.0) - 12 * math.sin(y / 77.0 + 1)      # the river's near bank, for each y; it's 78 m wide
    RW = 78; near_ = lambda x, y, P: any(math.hypot(x - p, y - q) < r for p, q, r in P); TOWER, DOME = pol(172, 290), pol(207.5, 318); KEEP = [(*TOWER, 24), (*DOME, 84), (-120, 128, 26), (-285, 128, 26), (*pol(232, 210), 17), (*pol(128, 190), 17), (*pol(150, 420), 17), (*pol(258, 300), 17), (*pol(100, 260), 17), (*pol(190, 520), 20), (*pol(300, 170), 17)]
    wob = lambda x, y: .42 * math.sin(x / 148 + .7) * math.cos(y / 126 - .4) + .12 * math.sin(y / 53)
    seen = []; S = 46; U = 15.2
    def clear(x, y, half, rot):
        for t in (-1, -.5, 0, .5, 1): p, q = x + half * t * math.cos(rot), y + half * t * math.sin(rot); b = bx(q); D = math.hypot(p, q)
        for t in (-1, -.5, 0, .5, 1):
            p, q = x + half * t * math.cos(rot), y + half * t * math.sin(rot); b = bx(q)
            if b - RW - 9 < p < b + 9 or math.hypot(p, q) < 21 or near_(p, q, KEEP): return False
            if p < 4 and abs(q - 9 * math.sin(p / 60)) < 13.5: return False      # Lantern Street, which runs away to the west
        return True
    for i in range(-22, 16):
        for j in range(-48, 49):
            x, y = i * S + (S / 2 if (j // 2) % 2 else 0), j * U + (2.4 if j % 2 else -2.4); rot = wob(x, y); x, y = x + 12 * math.sin(y / 88), y + 9 * math.sin(x / 71); D = math.hypot(x, y)
            if D > 760: continue
            n = R.choice((6, 7, 7)); half = n * 5.8 / 2
            while n > 2 and not clear(x, y, half, rot): n -= 2; half = n * 5.8 / 2
            if not clear(x, y, half, rot): continue
            if any(math.hypot(x - p, y - q) < 9.5 for p, q in seen[-240:]): continue
            seen.append((x, y)); terrace(Q, R, x, y, rot + (0 if j % 2 else math.pi), n, lamps, near=D < 190)
            if D < 420: c, s = math.cos(rot), math.sin(rot); q = (-1 if j % 2 else 1) * 7.0; [post(Q, x + p * c - q * s, y + p * s + q * c, ROAD) for p in (-half * .7, half * .1, half * .8)]
    for side in (-1, 1):      # the two sides of Lantern Street
        x = -24
        while x > -168:
            n = R.choice((3, 4)); L_ = n * 5.8; xm = x - L_ / 2; ym = 9 * math.sin(xm / 60) + side * 12.6; rot = math.atan(9 / 60 * math.cos(xm / 60))
            if bx(ym) + 14 < xm - L_ / 2 and math.hypot(xm + L_ / 2, ym) > 20: terrace(Q, R, xm, ym, rot + (0 if side > 0 else math.pi), n, lamps, near=True, hh=R.uniform(8.6, 10.6))
            x -= L_ + R.choice((0, 0, 5))
    x = -16
    while x > bx(0) + 4: y0 = 9 * math.sin(x / 60); [post(Q, x - (4 if s > 0 else 0), y0 + s * 6.0, ROAD) for s in (-1, 1)]; x -= 10.5
    yb = 128; grown(Q, 1.32, (bx(yb) - RW / 2, yb), lambda q: bridge(q, (bx(yb) - 8, yb - 4), (bx(yb) - RW + 8, yb + 4), R, lamps)); grown(Q, 1.12, TOWER, lambda q: clocktower(q, *TOWER, rad(-9))); grown(Q, 1.36, DOME, lambda q: cathedral(q, *DOME))
    for a, d, h in ((232, 210, 46), (128, 190, 42), (150, 420, 52), (258, 300, 50), (100, 260, 44), (190, 520, 60), (300, 170, 44)): spire(Q, *pol(a, d), R.uniform(0, 3), h, R)
    for a, d, h in ((239, 520, 58), (243, 540, 66), (246, 512, 50), (281, 430, 60), (284, 455, 52), (118, 560, 60), (121, 575, 54), (172, 640, 62), (218, 600, 56)): x, y = pol(a, d); drum(Q, 'b1', x, y, [(2.6, 0), (1.7, h - 2), (2.1, h - 2), (2.1, h), (.1, h)], 14)
    for k in range(26):      # boats
        y = R.uniform(-420, 420); x = bx(y) - R.uniform(10, RW - 10)
        if abs(y - yb) > 20: ship(Q, x, y, math.pi / 2 + R.uniform(-.2, .2), R.uniform(.7, 1.2), R)
    for s in (0, 1): P = [(bx(y) - s * RW, y) for y in range(-900, 901, 20)]; [Q.put('stone', [(p[0], p[1], ROAD - 2.2), (q[0], q[1], ROAD - 2.2), (q[0], q[1], ROAD + 1.1), (p[0], p[1], ROAD + 1.1), (p[0] - .6, p[1], ROAD + 1.1), (q[0] - .6, q[1], ROAD + 1.1), (p[0] - .6, p[1], ROAD - 2.2), (q[0] - .6, q[1], ROAD - 2.2)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 7, 6)]) for p, q in zip(P, P[1:])]; [post(Q, p[0] + (2 if s == 0 else -2), p[1], ROAD) for p in P if math.hypot(*p) < 500]
    Y = list(range(-900, 901, 20)); Q.put('ground', [(r, y, ROAD) for y in Y for r in (900, bx(y))], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(Y) - 1)]); Q.put('ground', [(r, y, ROAD) for y in Y for r in (bx(y) - RW, -2600)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(Y) - 1)]); Q.put('water', [(r, y, ROAD - 2.0) for y in Y for r in (bx(y), bx(y) - RW)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(Y) - 1)])
    Q.put('ground', [(900, 900, ROAD), (-2600, 900, ROAD), (-2600, 2600, ROAD), (900, 2600, ROAD)], [(0, 3, 2, 1)]); Q.put('ground', [(900, -900, ROAD), (-2600, -900, ROAD), (-2600, -2600, ROAD), (900, -2600, ROAD)], [(0, 1, 2, 3)])
    for k in range(1500):      # the far city, all blocks and chimneys
        a, d = R.uniform(80, 370), R.uniform(740, 1700); x, y = pol(a, d); w, h = R.uniform(8, 26), R.uniform(8, 17) * (1.9 if R.random() < .05 else 1); I = lambda p, q, r, t=R.uniform(0, 3): (x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t), ROAD + r); Q.box('b3', I, -w, w, -6, 6, 0, h); Q.put('slate', [I(p, q, r) for p in (-w, w) for q, r in ((-6.4, h), (0, h + 3.4), (6.4, h))], [(0, 3, 4, 1), (1, 4, 5, 2), (0, 1, 2), (3, 5, 4)]); [Q.box('b1', I, p - .8, p + .8, -1.6, 1.6, h, h + 6) for p in (-w * .6, w * .5)]
    n = 90; Q.put('hill', [(*pol(70 + 310 * i / n, 2300), z) for i in range(n + 1) for z in (ROAD - 40, ROAD + 46 + 30 * math.sin(i * .31) + 14 * math.sin(i * .83))], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]); print('houses', len(seen), {k: len(v) for k, v in Q.f.items()}, flush=True); Q.done(M)


def heavens_():
    """More stars than anybody in London has ever seen, a pale band of them from one side to the other, and a thin moon."""
    xx = np.linspace(A1, A0, W)[None, :].repeat(H, 0); yy = np.linspace(E1, E0, H)[:, None].repeat(W, 1); a = np.zeros((H, W, 3), 'f4'); stops = [(-40, (.20, .27, .42)), (0, (.215, .285, .435)), (4, (.17, .235, .39)), (11, (.095, .145, .29)), (24, (.045, .078, .185)), (58, (.020, .038, .110))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    d3 = np.stack([np.cos(np.radians(yy)) * np.cos(np.radians(xx)), np.cos(np.radians(yy)) * np.sin(np.radians(xx)), np.sin(np.radians(yy))], -1); pole = np.array((math.cos(rad(268)) * math.cos(rad(38)), math.sin(rad(268)) * math.cos(rad(38)), math.sin(rad(38)))); off = np.degrees(np.arcsin(np.clip(d3 @ pole, -1, 1))); n1 = fbm(d3[..., 0] * 5 + 9, d3[..., 1] * 5 + d3[..., 2] * 3, 7, 6); n2 = fbm(d3[..., 0] * 12 + 3, d3[..., 1] * 12 - d3[..., 2] * 9, 11, 6); hi = np.clip((yy - 5) / 20, 0, 1)
    band = np.exp(-((off + 14 * (n1 - .5)) / 9.5) ** 2) * hi; dust = np.clip((n2 - .50) * 4.2, 0, 1) * np.exp(-((off + 1.5) / 4.6) ** 2); a += ((band * (.35 + 1.0 * n1)) * (1 - .78 * dust))[..., None] * np.array((.165, .180, .255))
    R = np.random.default_rng(4); pp = W / (A1 - A0); k = int(22 * (A1 - A0))
    for s_ in range(k):
        x, e = R.uniform(0, W), math.degrees(math.asin(R.uniform(0, math.sin(rad(E1))))); y = (E1 - e) * pp; i, j = int(y), int(x)
        if i < 12 or i >= H - 12 or j < 12 or j >= W - 12: continue
        if s_ > k * .45 and R.random() > band[i, j] * 1.7: continue
        m = R.random() ** 5.0; s = (.046 + .066 * m) * pp; r_ = min(11, int(s * 3.2) + 2); g, h = np.mgrid[i - r_:i + r_ + 1, j - r_:j + r_ + 1]; v = np.exp(-((g - y) ** 2 + (h - x) ** 2) / (2 * (s * .60) ** 2)) * (.20 + 1.0 * m) * min(1, max(0, e - 2) / 13 + .04); a[i - r_:i + r_ + 1, j - r_:j + r_ + 1] += v[..., None] * np.array(((1, .88, .74), (.80, .90, 1), (1, 1, 1), (.90, .95, 1))[R.integers(4)])
    ca = np.sin(np.radians(yy)) * math.sin(rad(MOON[1])) + np.cos(np.radians(yy)) * math.cos(rad(MOON[1])) * np.cos(np.radians(xx - MOON[0])); an = np.degrees(np.arccos(np.clip(ca, -1, 1))); u, v = (xx - MOON[0]) * math.cos(rad(MOON[1])), yy - MOON[1]; r_ = 1.15; disc = np.clip((r_ - np.hypot(u, v)) * pp * .8 + .5, 0, 1); cut = np.clip((np.hypot(u + .52, v - .28) - r_ * .98) * pp * .5 + .5, 0, 1)
    a = a * (1 - disc)[..., None] + disc[..., None] * np.array((.050, .082, .185)); a += (disc * cut)[..., None] * np.array((1.0, .97, .88)); a += ((np.exp(-(an / 9) ** 1.1) * .17) + np.exp(-(an / 3.0) ** 1.2) * .16)[..., None] * np.array((.78, .87, 1.0)) * (1 - disc * (1 - cut))[..., None]; return np.clip(a, 0, 1.1)


def street():
    """The houses over the way from the study, with the lamps dead in front of them and the fog lying in the road."""
    bpy.ops.wm.read_factory_settings(use_empty=True); M = paints(); Q = Heap(); R = random.Random(31); brick = lambda c: dict(c=c, tex_='brick_wall_04_diff.jpg', size=1.5)
    for k, c in zip(BR, ((.62, .40, .30), (.52, .30, .25), (.74, .62, .46), (.42, .34, .32))): M[k] = skin(k, c, tex_='brick_wall_04_diff.jpg', size=1.5, var=.15)
    M |= dict(stucco=skin('stucco', (.50, .47, .41), var=.10), ground=skin('ground', (.62, .64, .70), tex_='stone_pathway_02_diff.jpg', size=1.8, rough=.35), flag=skin('flag', (.30, .29, .28), rough=.5), red=skin('red', (.28, .030, .030), rough=.3), green=skin('green', (.020, .110, .070), rough=.3), blue=skin('blue', (.030, .060, .150), rough=.3), black=skin('black', (.020, .020, .024), rough=.25), cloth=skin('cloth', (.38, .32, .26)), glow=skin('glow', (1, .60, .24), .85))
    X = 11.6; Y = -46; I = lambda p, q, r: (X + q, p, ROAD + r); i = 0      # p runs along the street, q goes back into the houses
    while Y < 46:
        w = R.uniform(5.6, 6.8); a, b = Y, Y + w; h = R.uniform(10.5, 12.6); wall = BR[i % 4]; i += 1; low = 3.5; zt = [low + (h - low) * k / 3 for k in range(4)]; n = 3
        holes = [(a + w * (k + .5) / n - .52, a + w * (k + .5) / n + .52, zt[f] + (zt[f + 1] - zt[f]) * .18, zt[f] + (zt[f + 1] - zt[f]) * (.86 if f < 2 else .80)) for f in range(3) for k in range(n)]; xs = sorted({a, b, *[q for o in holes for q in o[:2]]}); zs = sorted({low, h, *[q for o in holes for q in o[2:]]})
        for p0, p1 in zip(xs, xs[1:]):
            for r0, r1 in zip(zs, zs[1:]):
                if not any(o[0] < (p0 + p1) / 2 < o[1] and o[2] < (r0 + r1) / 2 < o[3] for o in holes): Q.quad(wall, I(p1, 0, r0), I(p0, 0, r0), I(p0, 0, r1), I(p1, 0, r1))
        for p0, p1, r0, r1 in holes:
            lit = R.random() < .07; Q.quad('glow' if lit else 'dark', I(p1, .17, r0), I(p0, .17, r0), I(p0, .17, r1), I(p1, .17, r1)); [Q.box(wall, I, *q, 0, .17, r0, r1) for q in ((p0 - .01, p0 + .001), (p1 - .001, p1 + .01))]; Q.box('stucco', I, p0 - .12, p1 + .12, -.14, .17, r0 - .15, r0); Q.box('stucco', I, p0 - .16, p1 + .16, -.06, .01, r1, r1 + .26); Q.box('stucco', I, p0 - .04, p1 + .04, -.02, .17, r1 - .001, r1 + .02)
            for e in (p0, p1 - .07): Q.box('stucco', I, e, e + .07, .08, .15, r0, r1)
            for z in (r0, r1 - .07, (r0 + r1) / 2 - .035): Q.box('stucco', I, p0, p1, .07, .15, z, z + .07)
            Q.box('stucco', I, (p0 + p1) / 2 - .018, (p0 + p1) / 2 + .018, .09, .14, r0, r1)
            if not lit and R.random() < .75: [Q.box('cloth', I, *q, .155, .165, r0 + .05, r1 - .05) for q in ((p0 + .06, p0 + R.uniform(.18, .34)), (p1 - R.uniform(.18, .34), p1 - .06))]
        shop = R.random() < .42; Q.box('stucco', I, a, b, -.10, 0, low - .22, low + .06); Q.box('stucco', I, a, b, -.34, .02, h - .05, h + .34); [Q.box('stucco', I, p, p + .16, -.28, 0, h - .30, h - .05) for p in np.arange(a + .2, b - .2, .48)]; Q.box(wall, I, a, b, -.02, .20, h + .34, h + .95); Q.box('stucco', I, a, b, -.07, .26, h + .95, h + 1.06); Q.put('slate', [I(p, q, r) for p in (a, b) for q, r in ((.2, h + .6), (4.2, h + 3.4), (8, h + .6))], [(0, 1, 4, 3), (1, 2, 5, 4)]); Q.box(R.choice(BR), I, a - .5, a + .5, 2.6, 5.8, h, h + 4.9); Q.box('trim', I, a - .6, a + .6, 2.5, 5.9, h + 4.9, h + 5.1)
        for j in range(6): cx, cy, _ = I(a, 2.95 + j * .5, 0); drum(Q, 'pot', cx, cy, [(.16, h + 5.1), (.125, h + 5.8), (.16, h + 5.82), (.15, h + 6.0), (.01, h + 6.0)], 10)
        if shop:
            c = R.choice(('green', 'red', 'blue', 'black')); Q.box(c, I, a + .05, b - .05, -.16, .02, 0, low - .22); Q.box(c, I, a + .05, b - .05, -.34, 0, low - .78, low - .20); Q.box('gold', I, a + .25, b - .25, -.352, -.33, low - .62, low - .36); dw = 1.1; d0 = R.choice((a + .5, b - .5 - dw)); w0, w1 = (d0 + dw + .25, b - .35) if d0 < a + 1 else (a + .35, d0 - .25); Q.quad('dark', I(w1, -.17, .75), I(w0, -.17, .75), I(w0, -.17, low - .95), I(w1, -.17, low - .95)); [Q.box(c, I, p - .03, p + .03, -.20, -.16, .75, low - .95) for p in np.linspace(w0, w1, 5)]; Q.box(c, I, w0, w1, -.20, -.16, 1.95, 2.0); Q.quad('dark', I(d0 + dw - .15, -.17, 1.2), I(d0 + .15, -.17, 1.2), I(d0 + .15, -.17, low - 1.1), I(d0 + dw - .15, -.17, low - 1.1)); Q.box('flag', I, d0 - .1, d0 + dw + .1, -.5, -.1, 0, .14)
        else:
            Q.box('stucco', I, a, b, -.06, 0, 0, low - .22); d0 = R.choice((a + .7, b - .7 - 1.05)); [Q.box('flag', I, d0 - .25, d0 + 1.3, -.3 - .3 * k, -.06, 0, .54 - .18 * k) for k in range(3)]; Q.box(R.choice(('green', 'red', 'blue', 'black')), I, d0, d0 + 1.05, -.10, -.05, .54, 2.7); [Q.box('stucco', I, d0 + e, d0 + e + .22, -.34, -.06, .54, 2.75) for e in (-.27, 1.10)]; Q.box('stucco', I, d0 - .36, d0 + 1.41, -.50, -.06, 2.75, 3.02); Q.box('gold', I, d0 + .47, d0 + .58, -.12, -.10, 1.7, 1.86); Q.quad('dark', I(d0 + .95, -.11, 2.30), I(d0 + .10, -.11, 2.30), I(d0 + .10, -.11, 2.62), I(d0 + .95, -.11, 2.62)); e0, e1 = (d0 + 1.75, b - .5) if d0 < a + 1 else (a + .5, d0 - .7)
            for p in np.linspace(e0 + .6, e1 - .6, 2): Q.quad('dark', I(p + .5, -.07, .95), I(p - .5, -.07, .95), I(p - .5, -.07, 2.75), I(p + .5, -.07, 2.75)); [Q.box('stucco', I, p + e - .035, p + e + .035, -.12, -.06, .95, 2.75) for e in (-.5, 0, .5)]; [Q.box('stucco', I, p - .5, p + .5, -.12, -.06, z, z + .06) for z in (.95, 1.85, 2.70)]; Q.box('stucco', I, p - .65, p + .65, -.2, -.05, .80, .95)
            [Q.box('iron', I, p - .015, p + .015, -1.15, -1.12, .1, 1.15) for p in np.arange(e0, e1, .15)]; Q.box('iron', I, e0, e1, -1.16, -1.11, 1.0, 1.04); Q.box('iron', I, e0, e1, -1.16, -1.11, .16, .20)
        Y += w
    Q.box('flag', I, -60, 60, -3.0, .1, -.3, .0); Q.box('trim', I, -60, 60, -3.16, -3.0, -.3, .02); Q.box('flag', I, -60, 60, -X - 2, -X + 1.9, -.3, .0); Q.box('trim', I, -60, 60, -X + 1.9, -X + 2.06, -.3, .02); Q.quad('ground', (-2, -60, ROAD - .12), (X + .2, -60, ROAD - .12), (X + .2, 60, ROAD - .12), (-2, 60, ROAD - .12))
    for p in range(-38, 39, 11): post(Q, X - 2.55, p + 3.4, ROAD, 'lamp', 1.15); post(Q, 2.35, p - 2.4 if p != 5 else 99, ROAD, 'lamp', 1.15)
    # a hansom cab, waiting
    cx, cy = X - 4.6, 5.2; C_ = lambda p, q, r: (cx + q, cy + p, ROAD - .12 + r); Q.box('black', C_, -.7, .75, -.62, .62, .85, 2.35); Q.box('black', C_, .7, 1.35, -.62, .62, .70, .82); Q.put('black', [C_(p, q, r) for q in (-.66, .66) for p, r in ((-.8, 2.33), (-.1, 2.60), (.95, 2.35))], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5), (0, 3, 5, 2)]); Q.quad('dark', C_(-.3, -.63, 1.5), C_(.5, -.63, 1.5), C_(.5, -.63, 2.15), C_(-.3, -.63, 2.15)); Q.box('black', C_, -1.25, -.7, -.35, .35, 1.9, 2.05); [Q.box('black', C_, .9, 3.4, q - .03, q + .03, 1.05, 1.12) for q in (-.5, .5)]
    for q in (-.78, .78):
        P = [(u, v_) for u in (.66, .74) for v_ in (q - .04, q + .04)]; n = 30; Q.put('black', [C_(r * math.cos(t) - .05, v_, .74 + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False) for r, v_ in ((.66, q - .04), (.74, q - .04), (.74, q + .04), (.66, q + .04))], [(4 * i + k, 4 * i + (k + 1) % 4, 4 * ((i + 1) % n) + (k + 1) % 4, 4 * ((i + 1) % n) + k) for i in range(n) for k in range(4)]); [Q.put('black', [C_(-.05 - .03 * math.sin(t), q, .74 + .03 * math.cos(t)), C_(-.05 + .03 * math.sin(t), q, .74 - .03 * math.cos(t)), C_(-.05 + .68 * math.cos(t) + .02 * math.sin(t), q, .74 + .68 * math.sin(t) - .02 * math.cos(t)), C_(-.05 + .68 * math.cos(t) - .02 * math.sin(t), q, .74 + .68 * math.sin(t) + .02 * math.cos(t))], [(0, 1, 2, 3)]) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
    Q.done(M)


if __name__ == '__main__':
    print(PART, W, H, flush=True)
    if PART == 'street': street(); rig(f'{G}/_slu_street.png', SPP, W, H); L = np.asarray(Image.open(f'{G}/_slu_street.png').convert('RGBA'), 'f4') / 255; al = L[..., 3:]; yy = np.linspace(E1, E0, H)[:, None, None]; s = np.array((.115, .160, .265)) * (1.15 - .35 * np.clip(yy / 50, 0, 1)) * np.ones((H, W, 3)); out = s * (1 - al) + L[..., :3] * al; Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/slu_street.jpg', quality=95)
    else:
        city(); rig(f'{G}/_slu_{PART}.png', SPP, W, H); L = np.asarray(Image.open(f'{G}/_slu_{PART}.png').convert('RGBA'), 'f4') / 255; al = L[..., 3:]
        if LIT:      # a glow round every light, as you get in fog
            a = L[..., :3] * al; src = np.clip((a - .62) * 2, 0, 1) * (np.linspace(E1, E0, H)[:, None, None] < 16); pp = PPD; im = Image.fromarray((src * 255).astype('uint8')); g = sum(k * np.asarray(im.filter(ImageFilter.GaussianBlur(r * pp)), 'f4') / 255 for k, r in ((.50, .16), (.62, .5), (.75, 1.5), (.95, 4.0))); a = a + g * np.array((1, .80, .52)); Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{G}/slu_lit.jpg', quality=94)
        else: s = heavens_(); out = s * (1 - al) + L[..., :3] * al; Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(f'{G}/slu_sky.jpg', quality=95)
    print(PART, 'done', flush=True)
