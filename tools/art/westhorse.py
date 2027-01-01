"""Galloping horses for the bank's mural, modelled as soft blobs and drawn side on in four flat tones. Makes gen/_horse_0.png to _horse_4.png."""
import os, math, sys
import numpy as np
import bpy
from PIL import Image, ImageDraw, ImageFilter
G = os.environ['ASSETS'] + '/gen'; W, H, M = 1760, 1320, 400      # pixels, and pixels to the metre
BODY = [((-.56, 1.15), .33), ((-.36, 1.15), .335), ((-.10, 1.15), .315), ((.16, 1.13), .340), ((.42, 1.12), .330), ((.58, 1.16), .225), ((-.72, 1.20), .19), ((.34, 1.33), .17), ((-.50, 1.33), .15)]
NECK = [((.52, 1.24), .290), ((.68, 1.38), .245), ((.82, 1.53), .205), ((.95, 1.67), .175), ((1.06, 1.77), .158)]; HEAD = [((1.12, 1.79), .150), ((1.21, 1.71), .165), ((1.32, 1.61), .128), ((1.44, 1.51), .104), ((1.525, 1.435), .098)]; POLL = (1.10, 1.80)
FR, HR = (.180, .118, .078, .070, .054, .052), (.250, .180, .096, .080, .058, .056)
# each leg runs from the body down to the hoof. First the two nearer to you, then the two behind
POSES = [
    dict(tip=0, f=[[(.50, 1.02), (.80, .93), (1.10, .86), (1.20, .83), (1.44, .78), (1.53, .76)], [(.48, 1.0), (.76, .78), (.98, .60), (1.04, .54), (1.08, .31), (1.15, .25)]], h=[[(-.56, 1.10), (-.66, .84), (-.98, .70), (-1.06, .65), (-1.34, .48), (-1.43, .42)], [(-.50, 1.06), (-.52, .80), (-.82, .54), (-.89, .48), (-1.12, .25), (-1.20, .18)]]),
    dict(tip=-3, f=[[(.50, 1.0), (.66, .80), (.74, .66), (.68, .60), (.42, .54), (.33, .60)], [(.46, .98), (.44, .74), (.22, .52), (.15, .46), (-.06, .36), (-.15, .38)]], h=[[(-.54, 1.08), (-.30, .86), (-.44, .58), (-.42, .50), (-.10, .30), (-.01, .24)], [(-.52, 1.06), (-.40, .82), (-.62, .56), (-.62, .48), (-.34, .22), (-.25, .16)]]),
    dict(tip=4, f=[[(.52, 1.0), (.66, .76), (.76, .50), (.78, .43), (.84, .17), (.91, .10)], [(.50, 1.02), (.76, .86), (.94, .74), (.92, .66), (.72, .50), (.64, .54)]], h=[[(-.56, 1.08), (-.62, .82), (-.90, .60), (-.97, .53), (-1.20, .33), (-1.28, .27)], [(-.52, 1.06), (-.44, .80), (-.70, .56), (-.74, .48), (-.80, .20), (-.74, .12)]]),
    dict(tip=36, f=[[(.50, 1.0), (.72, .78), (.92, .66), (.90, .58), (.68, .44), (.60, .48)], [(.48, 1.02), (.78, .92), (1.02, .88), (1.05, .81), (.94, .58), (.88, .54)]], h=[[(-.54, 1.06), (-.36, .80), (-.66, .60), (-.70, .52), (-.66, .22), (-.58, .14)], [(-.50, 1.04), (-.26, .78), (-.50, .54), (-.53, .46), (-.44, .18), (-.36, .11)]]),
    dict(tip=1, f=[[(.50, 1.02), (.78, .84), (1.02, .70), (1.06, .62), (1.00, .38), (1.02, .31)], [(.48, 1.0), (.58, .76), (.48, .52), (.43, .46), (.20, .34), (.11, .38)]], h=[[(-.54, 1.08), (-.42, .82), (-.64, .54), (-.66, .46), (-.60, .16), (-.52, .09)], [(-.56, 1.08), (-.64, .84), (-.94, .66), (-1.02, .60), (-1.28, .40), (-1.36, .34)]])]


def balls(name, L, y, mat, flat=1.0):
    m = bpy.data.metaballs.new(name); m.resolution = .022; m.render_resolution = .014; m.threshold = .30; o = bpy.data.objects.new(name, m); bpy.context.collection.objects.link(o)
    for (x, z), r in L: e = m.elements.new(); e.co = (x, y, z); e.radius = r * 1.34; e.stiffness = 2.0
    m.materials.append(mat); return o


def along(P, R, n=11): return [((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n), r + (s - r) * i / n) for (a, r), (b, s) in zip(zip(P, R), zip(P[1:], R[1:])) for i in range(n)] + [(P[-1], R[-1])]


def tone(name, lo, mid, hi):
    """Three flat greys, picked by which way the coat faces."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); g = nt.nodes.new('ShaderNodeNewGeometry'); d = nt.nodes.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; v = np.array((.35, -.42, .84)); d.inputs[1].default_value = v / np.linalg.norm(v); nt.links.new(g.outputs['Normal'], d.inputs[0]); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; r.color_ramp.elements[0].color = (lo,) * 3 + (1,); r.color_ramp.elements[1].position = .30; r.color_ramp.elements[1].color = (mid,) * 3 + (1,); e = r.color_ramp.elements.new(.80); e.color = (hi,) * 3 + (1,); nt.links.new(d.outputs['Value'], r.inputs[0]); em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(r.outputs[0], em.inputs[0]); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], o.inputs[0]); return m


def px(p): return (W * .475 + p[0] * M, H * .95 - p[1] * M)


def lock(d, root, way, L, w, fill, bend=.3, n=14):
    """One lock of mane or tail: a tapering curl from root. way is an angle in degrees, bend how much it lifts at the end."""
    a = math.radians(way); P = []; x, y = root
    for i in range(n + 1): t = i / n; P.append((x, y, w * (1 - t) ** .75 * (.65 + .8 * t))); b = a + bend * t * 2.2; x += math.cos(b) * L / n; y += math.sin(b) * L / n
    A, B = [], []
    for i, (x, y, r) in enumerate(P): q = P[min(n, i + 1)]; o = P[max(0, i - 1)]; t = math.atan2(q[1] - o[1], q[0] - o[0]); A.append(px((x - math.sin(t) * r, y + math.cos(t) * r))); B.append(px((x + math.sin(t) * r, y - math.cos(t) * r)))
    d.polygon(A + B[::-1], fill=fill)


def one(k, pose):
    bpy.ops.wm.read_factory_settings(use_empty=True); near, far = tone('near', .25, .58, .86), tone('far', .16, .30, .42); c0 = np.array((-.50, 1.05)); a = math.radians(pose['tip']); R = np.array(((math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a))))
    squash = lambda p: np.array((p[0] - .115 * math.tanh(p[0] / .35), p[1]))
    def turn(p): return tuple(R @ (squash(p) - c0) + c0)
    nod = math.radians(-46 if pose['tip'] > 20 else 0); Rn = np.array(((math.cos(nod), -math.sin(nod)), (math.sin(nod), math.cos(nod)))); face = lambda p: turn(tuple(Rn @ (np.array(p) - np.array(POLL)) + np.array(POLL)))
    hind = (lambda p: tuple(squash(p))) if pose['tip'] > 20 else turn; balls('near', [(turn(p), r) for p, r in BODY] + along([turn(p) for p, r in NECK], [r for p, r in NECK], 6) + along([face(p) for p, r in HEAD], [r for p, r in HEAD], 7) + along([turn(p) for p in pose['f'][0]], FR) + along([hind(p) for p in pose['h'][0]], HR), 0, near)
    balls('far', along([turn(p) for p in pose['f'][1]], [r * .94 for r in FR]) + along([hind(p) for p in pose['h'][1]], [r * .94 for r in HR]), .42, far)
    sc = bpy.context.scene; c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = W / M; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = ((W / 2 - W * .475) / M, -9, (H * .95 - H / 2) / M); o.rotation_euler = (math.radians(90), 0, 0); sc.camera = o; sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Raw'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = f'{G}/_horse_{k}.png'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; bpy.ops.render.render(write_still=True)
    im = Image.open(f'{G}/_horse_{k}.png').convert('RGBA'); s = 2; im = im.resize((W * s, H * s), Image.LANCZOS); top = Image.new('RGBA', im.size, (0, 0, 0, 0)); back = Image.new('RGBA', im.size, (0, 0, 0, 0)); d, b = ImageDraw.Draw(top), ImageDraw.Draw(back); global px; p0 = px; px = lambda p: tuple(s * v for v in p0(p)); rn = np.random.default_rng(40 + k); ink, sheen = (22, 22, 22, 255), (92, 92, 92, 255); t = math.degrees(a)
    # the tail streams out behind, and the mane off the crest of the neck
    q = turn((-.88, 1.25)) if pose['tip'] < 20 else turn((-.86, 1.22)); drop = 176 if pose['tip'] < 20 else 205
    for i in range(11): lock(b, (q[0] + .02 * rn.normal(), q[1] + .03 * rn.normal()), drop + rn.uniform(-15, 17) + t * .3, rn.uniform(.50, .80), rn.uniform(.030, .050), ink if i % 4 else sheen, rn.uniform(-.1, .28))
    crest = [turn(p) for p in ((.42, 1.48), (.52, 1.56), (.61, 1.64), (.70, 1.72), (.79, 1.80), (.88, 1.86), (.97, 1.91), (1.06, 1.94))]
    for i, p in enumerate(crest):
        for j in range(4): lock(d, (p[0] + rn.uniform(-.03, .03), p[1] - .05), 168 + rn.uniform(-16, 20) + t * .8, rn.uniform(.26, .42), rn.uniform(.026, .040), ink if (i + j) % 4 else sheen, rn.uniform(-.1, .35))
    for j in range(3): lock(d, face((1.12, 1.92)), -42 + 9 * j + t + math.degrees(nod), .20, .020, ink, .1)
    for dx, sh in ((.055, (70, 70, 70, 255)), (0, (140, 140, 140, 255))): e = [face(v) for v in ((1.045 + dx, 1.88), (1.065 + dx, 2.075), (1.145 + dx, 1.89))]; (b if dx else d).polygon([px(v) for v in e], fill=sh)
    e = px(face((1.235, 1.765))); r = 7 * s; d.ellipse([e[0] - r, e[1] - r * .8, e[0] + r, e[1] + r * .8], fill=(14, 14, 14, 255)); d.ellipse([e[0] + r * .1, e[1] - r * .6, e[0] + r * .6, e[1] - r * .1], fill=(240, 240, 240, 255)); e = px(face((1.565, 1.455))); d.ellipse([e[0] - 5 * s, e[1] - 4 * s, e[0] + 5 * s, e[1] + 3 * s], fill=(30, 30, 30, 255))
    # hooves
    for L, fn, o_, sh in ((pose['f'][0], turn, d, 34), (pose['h'][0], hind, d, 34), (pose['f'][1], turn, b, 20), (pose['h'][1], hind, b, 20)):
        u, v = np.array(fn(L[-2])), np.array(fn(L[-1])); w = (v - u) / np.linalg.norm(v - u); n = np.array((-w[1], w[0])); A = v - w * .012; B_ = v + w * .075; o_.polygon([px(A - n * .046), px(A + n * .046), px(B_ + n * .066), px(B_ - n * .066)], fill=(sh, sh, sh, 255))
    px = p0; back.alpha_composite(im); back.alpha_composite(top); back.resize((W, H), Image.LANCZOS).save(f'{G}/_horse_{k}.png')


if __name__ == '__main__':
    for k in ([int(v) for v in sys.argv[1:]] or range(5)): one(k, POSES[k])
    print('horses done')
