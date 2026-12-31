"""Set pieces for the Giant's Kitchen. You're the size of a thumb, so one real metre is about twenty six of ours."""
from mus import *; from mus import _finish
import gikart; gikart.make(); G = f'{ASSETS}/gen'; W3 = 3.0; BIG = 26; DW, DH = .62, 2.10


def mats():
    """Finishes shared by the three rooms."""
    M = dict(oak=tex('white_oak_veneer', 4.2, tint=(.64, .44, .265), key='gikoak', nor=.5), pine=tex('fine_grained_wood', 3.0, tint=(.74, .56, .345), key='gikpine', nor=.4), sill=tex('white_oak_veneer', 3.4, tint=(.80, .775, .725), key='giksill', nor=.35), dark=tex('white_oak_veneer', 2.4, tint=(.27, .165, .095), key='gikdark', nor=.5),
        cream=flat('gikcream', (.80, .735, .585), .30), white=flat('gikwhite', (.82, .80, .76), .35), paint=flat('gikpaint', (.36, .50, .46), .5), plaster=flat('gikplaster', (.80, .755, .66), .9), red=flat('gikred', (.50, .040, .050), .32), blue=flat('gikblue', (.050, .11, .32), .32), green=flat('gikgreen', (.085, .27, .16), .4), yellow=flat('gikyellow', (.80, .50, .055), .4), pink=flat('gikpink', (.80, .36, .42), .5), steel=flat('giksteel', (.62, .63, .64), .30, 1.0), tray=flat('giktray', (.26, .27, .285), .42, .85), brass=flat('gikbrass', (.80, .58, .26), .28, 1.0),
        sugar=flat('giksugar', (.90, .885, .85), .8), butter=flat('gikbutter', (.88, .62, .165), .42), icing=flat('gikicing', (.90, .87, .84), .35), icepink=flat('gikicepink', (.84, .42, .50), .35), crust=flat('gikcrust', (.39, .175, .060), .8), slate=flat('gikslate', (.058, .064, .072), .75), terra=flat('gikterra', (.55, .235, .125), .85), soil=flat('giksoil', (.060, .038, .026), 1), leaf=flat('gikleaf', (.11, .29, .07), .7), leaf2=flat('gikleaf2', (.20, .40, .10), .7), lead=flat('giklead', (.04, .04, .045), .5), cork=flat('gikcork', (.55, .36, .20), .9), card=flat('gikcard', (.86, .82, .72), .8), glow=flat('gikglow', (1, .93, .80), .4, 0, (1, .86, .62), 2.2))
    for k, n, t, r in (('tiles', 'tiles.png', 7.8, .22), ('ging', 'gingham.png', 2.6, .9), ('toast', 'toast.png', 2.2, .9), ('ginger', 'ginger.png', 2.4, .85), ('biscuit', 'biscuit.png', 1.6, .85), ('ruler', 'ruler.png', 0, .5), ('packet', 'packet.png', 0, .55), ('packside', 'packside.png', 0, .55), ('pages', 'pages.png', 0, .9), ('mustard', 'mustard.png', 0, .35)): M[k] = picture('gik' + k, f'{G}/gik_{n}', r); M[k]['tile'] = t
    for i in range(8): M[f'spine{i}'] = picture(f'gikspine{i}', f'{G}/gik_spine{i}.png', .55)
    for i in range(3): M[f'tin{i}'] = picture(f'giktin{i}', f'{G}/gik_tin{i}.png', .30)
    return M


def dome(name, at, r, a0, a1, e0, e1, mat, n=48, m=16, shift=0.0):
    """A piece of a huge ball with a wrapped-round photograph on its inside. Angles in degrees anticlockwise from +x, and up from level. `shift` turns the picture."""
    v = []; f = []; uv = []; me = bpy.data.meshes.new(name)
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = a1 + (a0 - a1) * i / n; v.append((at[0] + r * math.cos(e) * math.cos(rad(a)), at[1] + r * math.cos(e) * math.sin(rad(a)), at[2] + r * math.sin(e))); uv.append((shift - a / 360, .5 + math.degrees(e) / 180))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj(name, me); _finish(o, mat, 'dyn', 0, None, 80); o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = False; p = o.data.polygons[len(f) // 2 + n // 2]; c = Vector(p.center) - Vector(at)
    if p.normal.dot(c) > 0: raise SystemExit('dome faces away')
    return o


def lounge(a0=-150, a1=35): return dome('lounge', (-7.5, 0, 1.6), 34, a0, a1, -58, 72, picture('giklounge', f'{G}/gik_lounge.jpg', 1), shift=.25)


def lid(far=False):
    """The kitchen ceiling, high overhead, and the wall over the shelf."""
    m = flat('gikfarwall', (.62, .54, .42), 1)
    for o in (slab(-19.45, 30, -36, 17, 19.9, flat('gikceil', (.70, .66, .52), 1), up=False, name='ceil'), wall('y', W3 + .02, -19.45, 30, 7.9, 19.95, m, face=-1, name='ceilwall'), *([wall('x', -19.42, -36, 17, 7.9, 19.95, m, face=1, name='ceilend')] if far else [])): o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False


def tiled(x0, x1, M, top=7.8, holes=()):
    """The kitchen wall: giant Delft tiles, two high, with a wooden shelf along the top."""
    wall('y', W3, x0, x1, 0, top, M['tiles'], holes, face=-1); run('y', W3, x0, x1, .10, .20, .16, M['white'], -1, .03)


def can(at, r, h, label, lid, M, turn=0, seg=56, knob=True):
    """A round enamel tin with a label that goes right round it."""
    x, y, z = at; v = []; f = []; uv = []; n = seg
    for j, t in enumerate((0, 1)):
        for i in range(n + 1): a = 2 * math.pi * i / n + rad(turn); v.append((x + r * math.cos(a), y + r * math.sin(a), z + .06 * h + .88 * h * t)); uv.append((i / n, t))
    for i in range(n): f.append((i, i + 1, i + n + 2, i + n + 1))
    me = bpy.data.meshes.new('can'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    _finish(obj('can', me), label, 'static', 0, None, 70); lathe('canb', [(0, 0), (r * 1.03, 0), (r * 1.035, .03 * h), (r * 1.0, .06 * h), (r, .066 * h)], (x, y, z), lid, seg=seg)
    P = [(r, .934 * h), (r * 1.035, .945 * h), (r * 1.045, 1.0 * h), (r * 1.02, 1.03 * h), (r * .94, 1.045 * h)] + ([(r * .5, 1.075 * h), (r * .12, 1.09 * h), (r * .10, 1.12 * h), (r * .20, 1.15 * h), (r * .20, 1.19 * h), (0, 1.22 * h)] if knob else [(0, 1.045 * h)]); lathe('canl', P, (x, y, z), lid, seg=seg)


def cube(x, y, z, s, M, r=0, seed=0): return box('sug', (s, s, s), (x, y, z + s / 2), M['sugar'], bevel=s * .055, rot=(0, 0, r), grain=False)


def reel(x, y, M, thread, h=.92, r=.34):
    """A wooden cotton reel, standing on end."""
    lathe('rl', [(0, 0), (r, 0), (r, .05), (r * .62, .15), (r * .62, h - .15), (r, h - .05), (r, h), (0, h)], (x, y, 0), M['pine'], seg=40)
    n = 15; P = []
    for i in range(n): z = .165 + (h - .33) * i / (n - 1); P += [(r * .80, z - .020), (r * .86, z), (r * .80, z + .020)]
    lathe('rt', [(r * .6, .15)] + P + [(r * .6, h - .15)], (x, y, 0), thread, seg=32, smooth=60)


def peg(x, y, M, rot=0, h=1.75, card=(1.0, 1.24), name='steps'):
    """A clothes peg standing on its legs, holding a card for you to read."""
    B = []
    for q in (-1, 1): B.append(extrude('pg', [(-.055, 0), (.055, 0), (.075, h * .55), (.052, h * .80), (.020, h), (-.05, h), (-.075, h * .6)][::1], .24, (q * .10, 0, 0), M['pine'], rot=(90, 0, 90) if 0 else (90, 0, 0), bevel=.008))
    B.append(cyl('ps', .062, .236, (0, 0, h * .60), M['steel'], seg=20, rot=(90, 0, 0)))
    for k in (-1, 0, 1): B.append(lathe('pr', [(.058, -.014), (.074, 0), (.058, .014)], (0, k * .055, h * .60), M['steel'], seg=20, rot=(90, 0, 0)))
    o = join('peg', B, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); return o


def pegcard(x, y, face, M, z=1.56):
    """A clothes peg holding up a card that faces `face` degrees (0 south, 90 east)."""
    a = rad(face); nx, ny = math.sin(a), -math.cos(a); peg(x, y, M, face); box('crd', (1.02, .018, 1.22), (x + nx * .125, y + ny * .125, z), M['card'], bevel=.004, rot=(0, 0, face), grain=False); empty('steps', (x + nx * .1345, y + ny * .1345, z), (0, 0, face))


def mug(at, s, M, body, inside=None, rot=0): lathe('mg', [(0, 0), (.9 * s, 0), (s, .10 * s), (s, 2.1 * s), (.93 * s, 2.1 * s), (.93 * s, .2 * s), (0, .2 * s)], at, body, seg=48); tube('mh', [(at[0] + math.cos(rad(rot)) * d * s, at[1] + math.sin(rad(rot)) * d * s, at[2] + h * s) for d, h in ((.97, 1.75), (1.35, 1.80), (1.62, 1.50), (1.62, 1.0), (1.36, .62), (.97, .55))], .13 * s, body, seg=14)


def book(x0, x1, y0, y1, h, i, M, back=False):
    """A cookbook standing up, spine to the room. `back` shows its pages instead."""
    c = (.42 * .9, .1, .12); cols = ((.36, .034, .050), (.034, .155, .175), (.52, .275, .050), (.18, .060, .20), (.44, .105, .030), (.060, .175, .055), (.030, .070, .24), (.47, .165, .20)); cl = flat(f'gikcloth{i}', cols[i], .7); t = .05
    box('bkc', (x1 - x0 - .06, y1 - y0 - 2 * t, h - .16), ((x0 + x1) / 2 - .03 * 0, (y0 + y1) / 2, h / 2), M['card'], bevel=0, grain=False)
    for q in (y0 + t / 2, y1 - t / 2): box('bkb', (x1 - x0, t, h), ((x0 + x1) / 2, q, h / 2), cl, bevel=.012, grain=False)
    box('bks', (t, y1 - y0 - .004, h), (x1 - t / 2, (y0 + y1) / 2, h / 2), cl, bevel=.012, grain=False); plane('bkp', y1 - y0 - .07, h - .06, (x1 + .003, (y0 + y1) / 2, h / 2), M[f'spine{i}'], rot=(0, 0, 90)); plane('bkq', y1 - y0 - 2 * t, h - .16, (x0 + .027, (y0 + y1) / 2, h / 2), M['pages'], rot=(0, 0, -90), uv=(0, 0, max(.2, (y1 - y0) / 1.2), 1))


def slice_of_toast(w, h): 
    """The outline of a slice of bread: square at the bottom, two round shoulders at the top."""
    P = [(-w * .92, 0), (w * .92, 0), (w * .94, h * .52)]; r = w * .30
    for k in range(13): a = -math.pi * .30 + (math.pi * .80) * k / 12; P.append((w - r + r * math.cos(a), h - r * 1.02 + r * math.sin(a)))
    P.append((0, h - .045)); return P + [(-x, z) for x, z in P[:1:-1][1:]]
def inset(P, d):
    """Shrink an outline by d."""
    n = len(P); o = []
    for i in range(n):
        a, b, c = Vector(P[i - 1]), Vector(P[i]), Vector(P[(i + 1) % n]); u, w = (b - a).normalized(), (c - b).normalized(); m = Vector((-u.y - w.y, u.x + w.x)); m.normalize(); k = max(.4, m.dot(Vector((-u.y, u.x)))); o.append(tuple(b + m * d / k))
    return o


def passage(px, x0, M, m):
    """A short way through between two rooms, 1.24 wide and 2.1 high."""
    for q in (-1, 1): wall('y', q * DW, px, x0, 0, DH, m, face=-q)
    slab(px, x0, -DW, DW, DH, m, up=False); slab(px, x0, -DW, DW, 0, M['oak'])


def blob(pts, r, mat, name='ic', kind='static', seg=10): return tube(name, pts, r, mat, seg, kind)
def dollop(x, y, z, r, mat, h=.55): return lathe('dl', [(0, 0), (r, 0), (r * 1.02, r * .22), (r * .72, r * .5), (r * .78, r * .62), (r * .46, r * .92), (r * .48, r * 1.0), (r * .14, r * 1.5), (0, r * (1.2 + h))], (x, y, z), mat, seg=20, smooth=70)
