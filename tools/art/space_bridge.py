"""Halcyon Station, section 3: the bridge. The shutters open at the end."""
from space import *; from space import _finish
random.seed(53); reset(); M = mats(); X0, X1, W, H, LO, HI = -18.8, -11.9, 3.0, 3.1, .35, .72; D = (.60, 2.10, .24); CX = (X0 + X1) / 2; navy = flat('navy', (.035, .06, .13), .5); amber = flat('amberglow', (1, .70, .30), .5, 0, (1, .48, .12), 4.0); blue = flat('blueglow', (.4, .65, 1), .5, 0, (.16, .42, 1), 5.0)
NS = (-15.86, -14.06, .92, 2.12); SS = (-15.62, -14.38, 1.16, 2.12)
shellroom(X0, X1, W, H, LO, HI, M, north=[NS], south=[SS], step=1.38); endwall(X1, -1, W, H, LO, HI, M, D, M['grey']); doorframe(X1, -1, M, *D)
# west bulkhead with the great window
P = octo(W, H, LO, HI, -.012); y1, z0, z1, c = 2.30, 1.00, 2.72, .42; HO = [(-y1, z0), (y1, z0), (y1, z1 - c), (y1 - c, z1), (-y1 + c, z1), (-y1, z1 - c)]
panel('bulk', 'x', X0 - .02, P, .02, M['grey'], 1, holes=[HO[::-1]]); B = [(y * 1.055, 1.86 + (z - 1.86) * 1.13) for y, z in HO]; panel('wf', 'x', X0, B, .07, M['shell'], 1, holes=[HO[::-1]], bevel=.012); v = []
for y, z in HO + HO[:1]: v += [(X0 - .34, y, z), (X0 + .01, y, z)]
o = mesh('wrev', v, [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(6)], M['shell'])
if o.data.polygons[0].normal.z < 0: o.data.flip_normals()
for y in (-1.15, 0, 1.15): box('mull', (.07, .055, z1 - z0), (X0 - .10, y, (z0 + z1) / 2), M['steel'], bevel=.01, grain=False)
box('wsill', (.02, 2 * y1 - .1, .02), (X0 + .075, 0, z0 - .05), blue, bevel=0)
for nm, a, b, k in (('shutU', (z0 + z1) / 2 - .02, z1 + .06, 1), ('shutD', z0 - .06, (z0 + z1) / 2 + .0, -1)):
    n = 4; hh = (b - a) / n; Q = [box('sh', (.05, 2 * y1 + .14, hh - .012), (X0 - .24, 0, a + (i + .5) * hh), M['grey'], 'move', bevel=.008) for i in range(n)] + [box('shb', (.02, 2 * y1 + .10, b - a - .02), (X0 - .272, 0, (a + b) / 2), M['dark'], 'move', bevel=0)] + [box('sho', (.012, .34, .05), (X0 - .212, y, a + (i + .5) * hh), M['orange'], 'move', bevel=0) for i in range(n) for y in (-1.72, -.575, .575, 1.72)]; o = join(nm, Q, 'move', (X0 - .24, 0, (a + b) / 2)); o['open_loc'] = (0, 0, k * 1.0); o['ghost'] = 1
# recessed screens in the side walls
for s, (a, b, c0, d0), nm in ((1, NS, 'course'), (-1, SS, 'dock')):
    y = s * W; box('sbk', (b - a + .10, .03, d0 - c0 + .10), ((a + b) / 2, y + s * .085, (c0 + d0) / 2), M['black'], bevel=0); [box('sfr', (.05, .16, d0 - c0 + .10), (q, y + s * .03, (c0 + d0) / 2), M['dark'], bevel=.008, grain=False) for q in (a - .012, b + .012)]; [box('sfr', (b - a + .074, .16, .05), ((a + b) / 2, y + s * .03, q), M['dark'], bevel=.008) for q in (c0 - .012, d0 + .012)]; empty(nm, ((a + b) / 2, y + s * .062, (c0 + d0) / 2), (0, 0, 0 if s > 0 else 180)); box('sfl', (b - a, .012, .014), ((a + b) / 2, y - s * .056, c0 - .06), blue if s > 0 else amber, bevel=0)
# docking desk under its screen, with three dials
DXC = -15.0; console(DXC, -W + .62, 1.36, .56, .84, M, 180, 18, 'dkc'); empty('dockdesk', (DXC, -W + .62, .84 + .56 * math.tan(rad(18)) * .41 + .002), (0, 0, 180), tilt=18)
# launch desk in front of the window
LX = -17.35; console(LX, 0, 2.10, .74, .80, M, 90, 16, 'lac'); empty('launch', (LX, 0, .80 + .74 * math.tan(rad(16)) * .41 + .002), (0, 0, 90), tilt=16)
def chair(x, y, r):
    Q = [lathe('cb', [(0, 0), (.26, 0), (.26, .03), (.06, .08), (.05, .36), (0, .36)], (0, 0, 0), M['steel'], seg=24), box('cs', (.52, .52, .10), (0, 0, .43), navy, bevel=.035), box('cbk', (.50, .11, .66), (0, .25, .80), navy, bevel=.04, rot=(-10, 0, 0)), box('ch', (.32, .10, .18), (0, .33, 1.22), M['orange'], bevel=.035, rot=(-10, 0, 0))] + [box('ca', (.07, .40, .05), (q * .29, .02, .64), M['shell'], bevel=.015) for q in (-1, 1)] + [box('cap', (.05, .05, .22), (q * .29, .10, .53), M['steel'], bevel=.008, grain=False) for q in (-1, 1)]
    o = join('chair', Q, 'static'); o.rotation_euler = (0, 0, rad(r)); o.location = (x, y, 0); bpy.context.view_layer.update()
chair(-17.45, 1.86, 90 + 180 + 24); chair(-17.45, -1.86, 90 + 180 - 24)
# side stations full of little lights
rr = random.Random(5)
for s in (-1, 1):
    for x, w in ((-12.61, .92),):
        if s > 0: continue
        box('sst', (w, .30, .80), (x, s * (W - .20), .42), M['shell'], bevel=.014); box('ssp', (w - .06, .06, .62), (x, s * (W - .05), 1.42), M['dark'], bevel=.012)
        for i in range(8):
            for j in range(5): box('led', (.055, .010, .024), (x - .345 + i * .0985, s * (W - .084), 1.20 + j * .11), rr.choice((M['dark'], M['steel'], amber, blue, M['cool'], M['steel'])), bevel=0)
model('vintage_spacecraft_instrument', (-12.61, -W + .22, .822), 180, 1.0, budget=5000); model('potted_plant_01', (-18.3, 2.15, 0), 40, .8, budget=5000); model('korean_fire_extinguisher_01', (-12.25, 1.10, 0), -90, 1.0, budget=3500); plaque('x', X1, -1.35, 1.62, .56, .28, 'spc_s4', -1)
box('lbx', (.90, .42, .40), (-12.62, W - .42, .20), M['grey'], bevel=.014); model('gaming_console', (-12.70, W - .42, .402), 170, .9, budget=3000); plaque('y', W, -12.62, 1.62, .84, .21, 'spc_s1', -1)
GX, GY = -13.35, -1.55; lathe('gp', [(0, 0), (.20, 0), (.20, .05), (.12, .10), (.09, .20), (.09, .70), (.16, .80), (.19, .82), (.19, .86), (0, .86)], (GX, GY, 0), M['shell'], seg=30); lathe('gpl', [(.192, .826), (.202, .83), (.202, .848), (.192, .852)], (GX, GY, 0), M['warm'], seg=30); empty('guide', (GX, GY, .862), (0, 0, 140))
# ceiling: a ring of light over the middle of the deck
lathe('crg', [(1.05, -.05), (1.35, -.05), (1.35, 0), (1.05, 0), (1.05, -.05)], (CX, 0, H - .003), M['dark'], seg=48); lathe('crl', [(1.13, -.062), (1.27, -.062), (1.27, -.05), (1.13, -.05)], (CX, 0, H), blue, seg=48); [box('crs', (.9 if a % 90 == 0 else .9, .06, .04), (CX + 1.8 * math.cos(rad(a)), 1.8 * math.sin(rad(a)), H - .022), M['steel'], bevel=.006, rot=(0, 0, a)) for a in (0, 180)]
pipes('y', W - .05, X0, X1, (.44,), .028, (M['steel'],), M['dark']); pipes('y', -W + .05, X0, X1, (.44,), .028, (M['steel'],), M['dark'])
backdrop('vista', 40, -45, 50, 98, 262, (CX, 0, 0), picture('spc_earthp', f'{G}/spc_earth.png', 1), n=60)
for s in (-1, 1): lamp('AREA', (CX, s * 2.2, 2.52), (.42, .62, 1), 16, 6.2, (s * 38, 0, 0), size_y=.12)
for k in range(6): lamp('POINT', (CX + 1.2 * math.cos(k * math.pi / 3), 1.2 * math.sin(k * math.pi / 3), H - .16), (.36, .56, 1), 5.5, .08)
lamp('POINT', (CX, 0, 2.2), (1, .80, .58), 9, .2); lamp('POINT', (DXC, -W + .9, 1.5), (1, .62, .28), 6, .1); lamp('POINT', (LX + .5, 0, 1.7), (1, .74, .48), 7, .12); lamp('POINT', (-12.61, -W + .7, 1.5), (1, .6, .3), 3, .1)
finish_room('space_bridge', 2048, 224)
