"""The Vanishing Act, section 1: the Great Orlando's dressing room, with a mirror ringed in bulbs, a light-up sign, a rail of capes and a wall of giant playing cards."""
from theatre import *
import airship
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 1.9, *a, **q)
airship.lamp = lamp
random.seed(211); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.15; M = mats(); wood, gold, oak = M['wood'], M['gold'], M['oak']; HF, TOP = .96, 2.32; XM = -3.85
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['plaster'], up=False)
papered('y', W, X0, X1, H, M, -1); papered('y', -W, X0, X1, H, M, 1); papered('x', X0, -W, W, H, M, 1, gaps=((-HF, HF, TOP),), bare=((-HF - .005, HF + .005),)); papered('x', X1, -W, W, H, M, -1)
# ---- north: the looking glass and everything on the table in front of it
mx, tz = .70, .76; tw, td = 2.10, .56; ty = W - .035 - td / 2; box('dt', (tw, td, .036), (mx, ty, tz - .018), wood, bevel=.010); box('dr', (tw - .06, td - .05, .13), (mx, ty, tz - .101), wood, bevel=.004, grain=False)
for q in (-1, 1):
    box('dp', (.50, td - .05, tz - .166), (mx + q * (tw / 2 - .29), ty, (tz - .166) / 2), wood, bevel=.006, grain=False)
    for k in range(3): z = .115 + k * .172; box('dd', (.42, .018, .145), (mx + q * (tw / 2 - .29), ty - td / 2 + .020, z), oak, bevel=.006, grain=False); sphere('dk', .014, (mx + q * (tw / 2 - .29), ty - td / 2 + .004, z), gold, seg=12)
box('dd', (.92, .018, .090), (mx, ty - td / 2 + .020, tz - .101), oak, bevel=.006, grain=False); [sphere('dk', .013, (mx + q * .28, ty - td / 2 + .004, tz - .101), gold, seg=12) for q in (-1, 1)]
mw, mh, mz = 1.62, 1.10, 1.52; box('mf', (mw + .26, .053, mh + .26), (mx, W - .0265, mz), oak, bevel=.012, grain=False); box('mi', (mw + .030, .056, mh + .030), (mx, W - .028, mz), gold, bevel=.006, grain=False); g_ = box('mirror', (mw, .010, mh), (mx, W - .0560, mz), M['mirror'], 'dyn', bevel=0, grain=False)
B = [(mx + (mw / 2 + .065) * (2 * i / 9 - 1), mz + q * (mh / 2 + .065)) for i in range(10) for q in (-1, 1)] + [(mx + q * (mw / 2 + .065), mz + (mh / 2 + .065) * (2 * i / 7 - 1)) for i in range(1, 7) for q in (-1, 1)]
for a, b in B: sphere('mb', .034, (a, W - .078, b), M['glow'], seg=14).visible_shadow = False; cyl('mc', .022, .016, (a, W - .056, b), gold, seg=14, rot=(90, 0, 0))
# what's on it: pots, brushes in a mug, powder, a wig stand, roses somebody threw
for a, b, r, h, k, l in ((-.52, .05, .036, .050, 'pink', 'gold'), (-.43, .12, .030, .042, 'teal', 'gold'), (-.60, .14, .028, .060, 'cream', 'wood'), (.34, .10, .042, .034, 'plum', 'gold'), (.20, .15, .026, .070, 'rose', 'silver')): cyl('pt', r, h, (mx + a, ty + b, tz + h / 2), M[k], seg=24); cyl('pl', r + .002, .012, (mx + a, ty + b, tz + h + .005), M[l], seg=24, bevel=.003)
lathe('mg', [(.034, .004), (.038, 0), (.038, .09), (.034, .09), (.034, .004)], (mx - .74, ty + .06, tz), M['cream'], seg=24); R = random.Random(3)
for i in range(6): a, l = i * 1.05, R.uniform(.15, .20); p = Vector((mx - .74 + .014 * math.cos(a), ty + .06 + .014 * math.sin(a), tz + .010)); q = p + Vector((.030 * math.cos(a), .030 * math.sin(a), l)); tube('bs', [tuple(p), tuple(p.lerp(q, .5)), tuple(q)], .0042, oak, seg=1); sphere('bt', .011, tuple(q), M['white' if i % 2 else 'felt'], seg=10, scale=(1, 1, 1.9))
lathe('va', [(0, 0), (.040, 0), (.052, .03), (.050, .09), (.026, .14), (.030, .165), (.022, .160), (0, .03)], (mx - .24, ty + .11, tz), M['silver'], seg=28)
for i in range(9):
    a, r, h = i * 2.4, .030 + .055 * ((i * .37) % 1), .30 - .05 * ((i * .61) % 1); p = (mx - .24 + r * 1.5 * math.cos(a), ty + .11 + r * .8 * math.sin(a), tz + h); tube('rs', [(mx - .24, ty + .11, tz + .08), (mx - .24 + r * .5 * math.cos(a), ty + .11 + r * .3 * math.sin(a), tz + .19), p], .0035, M['leaf'], seg=1); sphere('ro', .028, p, M['rose'], seg=12, scale=(1, 1, .85)); sphere('ri', .016, (p[0], p[1] - .006, p[2] + .012), M['red'], seg=10)
for a, b, r in ((.48, -.13, 15), (.55, -.10, -8)): box('pc', (.063, .088, .0012), (mx + a, ty + b, tz + .0008 + .0014 * (r < 0)), M['white'], bevel=0, rot=(0, 0, r), grain=False)
empty('guide', (mx + .78, ty - .02, tz + .0004), (0, 0, -10))
# the stool, with a cushion
lathe('st', [(0, 0), (.17, 0), (.165, .020), (.05, .045), (.030, .09), (.040, .24), (.026, .30), (.05, .40), (.15, .425), (.16, .445), (0, .445)], (mx - .10, ty - .62, 0), gold, seg=28); sphere('sc', .185, (mx - .10, ty - .62, .470), M['velvet'], seg=28, scale=(1, 1, .30))
# ---- north-west: the card table
CX, CY, CT = -2.28, 2.16, .80; table(CX, CY, 1.62, .92, CT, M, baize='baize'); empty('deal', (CX, CY, CT + .0042)); playbill('y', W, -2.86, 1.80, 0, M, -1, .78); playbill('y', W, -1.72, 1.80, 3, M, -1, .78)
# ---- east: the light-up sign
empty('marquee', (X1 - .0250, .18, 1.60), (0, 0, -90)); trunk((3.10, -2.02, 0), (.92, .52, .50), 90, M); trunk((3.10, -2.02, .50), (.72, .44, .30), 96, M); birdcage(3.10, -2.02, .80, M); hatbox(3.08, 2.34, 0, .24, .26, 'plum', M, 20); hatbox(3.09, 2.35, .295, .20, .20, 'cream', M, -12, 'rose'); topper(3.09, 2.35, .530, 30, M)
# ---- south: the mind-reading cards, and the capes
empty('minds', (.62, -W + .0250, 1.62), (0, 0, 180)); RX0, RX1, RY, RZ = -3.16, -1.42, -2.30, 1.82; cyl('cr', .016, RX1 - RX0, ((RX0 + RX1) / 2, RY, RZ), gold, seg=14, rot=(0, 90, 0))
for x in (RX0 + .03, RX1 - .03):
    cyl('cp', .016, RZ, (x, RY, RZ / 2), gold, seg=14); sphere('ck', .030, (x, RY, RZ + .006), gold, seg=14); box('cf', (.045, .52, .035), (x, RY, .060), gold, bevel=.008, grain=False); [sphere('cw', .030, (x, RY + q * .23, .030), M['black'], seg=12) for q in (-1, 1)]
for i, (c, l) in enumerate((('velvet', 'gold'), ('stars', 'silver'), ('teal', 'gold'), ('plum', 'silver'), ('black', 'rose'), ('stars', 'gold'), ('velvet', 'silver'))): cape(RX0 + .20 + i * .222, RY, RZ - .0045, M, c, l, 1.20 + .05 * (i % 3), (i % 3 - 1) * 7, i, .25)
hatbox(-3.14, -1.42, 0, .21, .22, 'teal', M, 40); hatbox(-3.14, -1.42, .255, .17, .17, 'rose', M, 10, 'silver')
empty('steps', (X0 + .0250, 1.90, 1.66), (0, 0, 90))
# ---- west: six giant cards shut off the way through
XC = -3.800; cw, ch = 2 * HF / 3, TOP / 2
for i in range(6):
    a, b = HF - cw * (i % 3 + .5), TOP - ch * (i // 3 + .5); O = [box('gc', (.014, cw - .010, ch - .010), (XC, a, b), M['cream'], 'move', bevel=0, grain=False)]
    for s, k in ((1, 0), (-1, i + 1)): O.append(plane('gf', cw - .010, ch - .010, (XC + s * .0078, a, b), M['cards'], 'move', rot=(0, 0, 90 * s), uv=CARD(k)))
    d = join('gc_' + 'abcdef'[i], O, 'move', (XC, a, b)); d.visible_shadow = False
for s in (-1, 1): box('ja', (.040, .150, TOP + .115), (X0 + .020, s * (HF + .075), (TOP + .115) / 2), gold, bevel=.010, grain=False); wall('y', s * HF, XM, X0, 0, TOP, M['velvet'], face=-s)
box('jh', (.045, 2 * HF + .34, .17), (X0 + .0225, 0, TOP + .085), gold, bevel=.014, grain=False); slab(XM, X0, -HF, HF, TOP, M['velvet'], up=False); slab(XM, X0, -HF, HF, 0, M['boards'])
for s in range(-4, 5): sphere('jb', .024, (X0 + .050, s * .235, TOP + .085), M['glow'], seg=12).visible_shadow = False
# ---- the middle, and the light
plane('rug', 3.10, 3.10 * 1024 / 1536, (.10, -.10, .0045), M['rug'], rot=(-90, 0, 0)); empty('spawn', (2.1, -.3, 0), (0, 0, 90))
lathe('ro', [(0, .030), (.12, .028), (.20, .016), (.36, .014), (.40, 0), (0, 0)][::-1], (.1, 0, H - .030), M['plaster'], seg=40); opal(.1, 0, H - .028, M, .15, 26, .36, (1, .78, .50))
for x in (-2.3, 2.5): opal(x, 0, H, M, .11, 14, .30, (1, .78, .50))
lamp('AREA', (mx, W - .16, mz), (1, .78, .50), 62, mw, (-90, 0, 0), mh); lamp('AREA', (.1, 0, H - .22), (1, .86, .66), 34, 2.4, (0, 0, 0), 1.8); lamp('AREA', (-2.2, .6, H - .25), (1, .86, .66), 12, .8, (0, 10, 0), .8); lamp('AREA', (2.4, -.6, 2.6), (1, .84, .62), 12, .8, (0, -24, 0), .8); lamp('POINT', (-2.3, -1.4, 2.5), (1, .80, .56), 8, .15); lamp('POINT', (-3.66, 0, 2.20), (1, .74, .44), 1.0, .08)
finish_room('theatre_dressing', 2048, 192)
