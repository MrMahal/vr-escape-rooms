"""Samurai Castle, section 3: the room at the top of the keep, with painted screens that open on the mountain."""
from samurai import *
random.seed(93); reset(); X0, X1, W, H = -18.8, -11.9, W3, 3.3; CX = (X0 + X1) / 2; M = mats(); wood, gold, black, red, cedar = M['wood'], M['gold'], M['black'], M['red'], M['cedar']; R = (.10, 1.02, 2.46); OW, OH, PX = 1.30, 2.22, X0 - .42
heavens(38, M, 88, 272)
slab(X0, X1, -W, W, 0, M['floor']); coffer(X0, X1, -W, W, H, M, 7, 6)
# straw mats, wall to wall, with no four corners together
tw, th = 1.78, .89; ox, oy = CX - 3 * tw / 2 - th / 2, -2.5 * th; tatami([(ox, ox + th, oy, oy + tw), (ox, ox + th, oy + tw, oy + 2 * tw), (ox, ox + tw, oy + 2 * tw, oy + 5 * th)] + [(ox + th + tw * k, ox + th + tw * (k + 1), oy + th * j, oy + th * (j + 1)) for j in (0, 2) for k in range(3)] + [(ox + th, ox + 2 * th, oy + th, oy + 2 * th)] + [(ox + 2 * th + tw * k, ox + 2 * th + tw * (k + 1), oy + th, oy + 2 * th) for k in range(2)] + [(ox + 6 * th, ox + 7 * th, oy + th, oy + 2 * th)] + [(ox + 2 * th, ox + 2 * th + tw, oy + 3 * th, oy + 4 * th), (ox + th, ox + 2 * th, oy + 3 * th, oy + 4 * th), (ox + 4 * th, ox + 4 * th + tw, oy + 3 * th, oy + 4 * th), (ox + 6 * th, ox + 7 * th, oy + 3 * th, oy + 4 * th + th)] + [(ox + 2 * th + tw * k, ox + 2 * th + tw * (k + 1), oy + 4 * th, oy + 5 * th) for k in range(2)], M)
for q in (-1, 1): box('tb', (7 * th + .10, .06, .034), (ox + 3.5 * th, q * (2.5 * th + .030), .017), black, bevel=.004, grain=False); box('tb', (.06, 5 * th, .034), (ox + 3.5 * th + q * (3.5 * th + .030), 0, .017), black, bevel=.004, grain=False)
# north and south: red posts, gold screens either side of the puzzles
for f, posts in ((-1, (X0 + .06, -17.52, -14.92, X1 - .06)), (1, (X0 + .06, -16.98, -14.32, X1 - .06))):
    framed('y', -f * W, X0, X1, H, M, f, posts=(), rails=R, up=M['leaf'])
    for x in posts: box('pr', (.13, .10, H - .13), (x, -f * (W - .050), (H - .13) / 2), red, bevel=.012, grain=False); [box('pg', (.142, .112, .045), (x, -f * (W - .050), z), gold, bevel=.004, grain=False) for z in (.24, 1.02, 2.46)]
def screens(x0, x1, y, f, n, u0, u1):
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + w * (i + .5); a, b = (i / n, (i + 1) / n) if f < 0 else ((n - 1 - i) / n, (n - i) / n); plane('gs', w - .05, 1.28, (x, y + f * .040, 1.74), M['screen'], rot=(0, 0, 0 if f < 0 else 180), uv=(u0 + (u1 - u0) * a, .02, u0 + (u1 - u0) * b, .98)); box('gb', (w - .002, .034, 1.34), (x, y + f * .0205, 1.74), black, bevel=0, grain=False)
        for q in (-1, 1): box('ge', (.024, .046, 1.34), (x + q * (w / 2 - .012), y + f * .033, 1.74), black, bevel=.004, grain=False); box('ge', (w - .05, .046, .030), (x, y + f * .033, 1.74 + q * .655), black, bevel=.004, grain=False)
screens(-14.84, X1 - .13, W, -1, 2, .02, .46); screens(-14.24, X1 - .13, -W, 1, 2, .55, .92); screens(X0 + .13, -17.06, -W, 1, 1, .62, .86); screens(X0 + .13, -17.60, W, -1, 1, .28, .46)
# east: the round gate, from the inside
roundwall(X1, -1, -W, W, H, M['leaf']); hoop(X1 - .060, X1 + .06, MR - .004, MR + .115, black); hoop(X1 - .072, X1 - .058, MR + .030, MR + .085, gold); hoop(X1 - .01, X1 + .36, MR - .004, MR + .05, black); slab(X1, X1 + .36, -.68, .68, 0, M['floor'], name='slab3')
for y in (-1.62, 1.62, -W + .06, W - .06): box('pr', (.10, .13, H - .13), (X1 - .050, y, (H - .13) / 2), red, bevel=.012, grain=False); [box('pg', (.112, .142, .045), (X1 - .050, y, z), gold, bevel=.004, grain=False) for z in (.24, 1.02, 2.46)]
for q in (-1, 1):
    a, b = sorted((q * 1.68, q * (W - .12))); box('db', (.020, b - a, .96), (X1 - .010, (a + b) / 2, .51), M['boards'], bevel=0, grain=False); [box('rl', (.052, b - a, .115), (X1 - .026, (a + b) / 2, z), wood, bevel=.006) for z in (.10, 1.02)]
box('rl', (.052, 2 * W - .1, .115), (X1 - .026, 0, 2.46), wood, bevel=.006)
# west: four painted leaves in pairs, paper windows beside them, and the balcony
framed('x', X0, -W, W, H, M, 1, posts=(), rails=R, gaps=[(-OW, OW, OH)], up=M['leaf'])
for y in (-OW - .062, OW + .062, -W + .06, W - .06): box('pr', (.10, .13, H - .13), (X0 + .050, y, (H - .13) / 2), red, bevel=.012, grain=False); [box('pg', (.112, .142, .045), (X0 + .050, y, z), gold, bevel=.004, grain=False) for z in (.24, 1.02, 2.46)]
for q in (-1, 1): shoji('x', X0 + .021, q * 2.15, 1.085, 1.42, 1.30, M, 1, cols=5, rows=5)
box('lt', (.12, 2 * OW + .02, .12), (X0 + .055, 0, OH + .06), black, bevel=.008, grain=False); wall('x', PX, -4.2, 4.2, -.3, 4.2, M['plaster'], [(-OW, OW, 0, OH)], face=-1)
dx = X0 - .20
for q in (-1, 1): [wall('y', q * OW, a, b, 0, OH, wood, face=-q) for a, b in ((PX, dx - .045), (dx + .045, X0))]
slab(PX, X0, -OW, OW, OH, wood, up=False); slab(PX, X0, -OW, OW, 0, M['floor'], name='slab4'); [box('tr', (.012, 2 * OW - .01, .010), (dx + s_ * .038, 0, .004), gold, bevel=0, grain=False) for s_ in (-1, 1)]
for q in (-1, 1): a, b = sorted((q * OW, q * (2 * OW + .04))); slab(PX, X0, a, b, .001, M['black']); slab(PX, X0, a, b, OH - .001, M['black'], up=False); wall('y', q * (2 * OW + .04), PX, X0, 0, OH, M['black'], face=-q); wall('x', X0 - .004, a, b, 0, OH, M['black'], face=-1)  # the pockets the screens slide into are dark inside
for i, q in enumerate((-1, 1)):
    D = []
    for k in range(2):
        a = q * (OW / 4 + OW / 2 * k); w = OW / 2; u0 = .30 + .10 * ((q * (k + .5)) / 1 + 2 - .5); D += [box('lb', (.040, w - .004, OH - .010), (dx, a, OH / 2), black, 'move', bevel=.004, grain=False), plane('lp', w - .06, OH - .13, (dx + .0215, a, OH / 2), M['screen'], 'move', rot=(0, 0, 90), uv=(.24 + .13 * (a / w + 1.5), .0, .24 + .13 * (a / w + 2.5), .98))]
    D += [lathe('lh', [(0, 0), (.036, 0), (.040, .006), (.028, .010), (0, .004)], (dx + .021, q * .09, 1.02), gold, 'move', seg=22, rot=(0, 90, 0))]
    o = join(f'leaf{i}', D, 'move', (dx, q * OW / 2, 0)); o['open_loc'] = (0, q * (OW - .02), 0)
BX = PX - 1.75; BY = 2.55; box('bf', (PX - BX, 2 * BY, .12), ((PX + BX) / 2, 0, -.061), cedar, bevel=.006); [box('bfl', (PX - BX - .02, .006, .004), ((PX + BX) / 2, -BY + .3 * k, .0005), M['black'], bevel=0, grain=False) for k in range(1, 17)]
def rail(a, b):
    (x0, y0), (x1, y1) = a, b; L = math.hypot(x1 - x0, y1 - y0); c = ((x0 + x1) / 2, (y0 + y1) / 2); ax = abs(x1 - x0) > .01
    for z, t in ((.96, .075), (.66, .050), (.20, .060)): (cyl('rr', t / 2, L + (.34 if z > .9 else 0), (*c, z), red, seg=14, rot=(0, 90, 0) if ax else (90, 0, 0)) if z > .9 else box('rr', (L, t, t) if ax else (t, L, t), (*c, z), red, bevel=.006, grain=False))
    n = max(1, round(L / .62))
    for i in range(1, n): t = i / n; box('rs', (.050, .050, .46), (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, .43), red, bevel=.005, grain=False); box('rs2', (.060, .060, .26), (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, .81), red, bevel=.006, grain=False)
rx = BX + .10; ry = BY - .10; rail((rx, -ry), (rx, ry)); [rail((rx, q * ry), (PX, q * ry)) for q in (-1, 1)]
for q in (-1, 1): box('rp', (.12, .12, 1.12), (rx, q * ry, .56), red, bevel=.010, grain=False); lathe('rk', [(0, 0), (.066, 0), (.066, .05), (.045, .065), (.072, .11), (.060, .16), (.020, .205), (0, .22)], (rx, q * ry, 1.12), gold, seg=20)
eave('x', PX, -4.2, 4.2, 2.62, M, -1, out=1.45, rise=.60, back=.1); eave('x', BX - .15, -9, 9, -2.1, M, -1, out=2.6, rise=1.15, back=.4, under=False); wall('x', BX - .02, -BY - .02, BY + .02, -1.4, -.12, M['plaster'], face=-1); [slab(BX + .10, PX, a, b, -.99, M['tile'], name='lowroof') for a, b in ((-9, -BY - .02), (BY + .02, 9))]; [wall('y', q * (BY + .02), BX - .02, PX, -1.2, -.12, M['plaster'], face=q) for q in (-1, 1)]
vine([(PX - .02, 4.10, 3.42), (PX - .80, 3.95, 3.22), (BX + .1, 3.5, 3.0), (BX - .05, 2.7, 2.72), (BX - .25, 1.9, 2.62), (BX - .30, 1.35, 2.42)], .045, M['bark'], 4, .03, .8); vine([(BX - .05, 2.7, 2.72), (BX - .55, 2.3, 2.35), (BX - .75, 2.0, 2.05)], .028, M['bark'], 5, .03, .8)
rb = random.Random(4); C = []
for _ in range(120): t = rb.random(); a = Vector((BX + .05, 3.2, 2.9)).lerp(Vector((BX - .32, 1.25, 2.38)), t) if rb.random() < .62 else Vector((BX - .05, 2.7, 2.72)).lerp(Vector((BX - .80, 1.95, 2.0)), t); C.append(tuple(a + Vector((rb.gauss(0, .13), rb.gauss(0, .14), rb.gauss(0, .12)))))
cards('blossom', C, M, 6, (.22, .34), lambda p, r: 0 if r.random() < .45 else 1)
# boards for the crests and the lanterns
CY = -15.65; box('cb', (2.40, .040, 1.42), (CY, -W + .072, 1.735), black, bevel=.010, grain=False); [box('cbe', (2.44, .050, .034), (CY, -W + .070, 1.735 + q * .71), gold, bevel=.004, grain=False) for q in (-1, 1)]; empty('crests', (CY, -W + .0925, 1.735), (0, 0, 180))
AX_ = -16.22; box('cb', (2.40, .040, 1.42), (AX_, W - .072, 1.735), black, bevel=.010, grain=False); [box('cbe', (2.44, .050, .034), (AX_, W - .070, 1.735 + q * .71), gold, bevel=.004, grain=False) for q in (-1, 1)]; empty('amida', (AX_, W - .0925, 1.735))
desk('soroban', -13.40, 1.50, 1.34, .92, .84, 40, M, red)
# Lady Hotaru's tea things in the corner, and blossom in a tall vase
LX, LY = -17.80, -2.10; box('ttb', (.86, .56, .05), (LX, LY, .40), black, bevel=.012, grain=False); box('ttg', (.80, .50, .012), (LX, LY, .371), gold, bevel=.002, grain=False); [box('ttl', (.05, .05, .37), (LX + a * .36, LY + b * .21, .185), black, bevel=.008, grain=False) for a in (-1, 1) for b in (-1, 1)]; model('tea_set_01', (LX - .153 * 1.35, LY + .048 * 1.35, .426), 0, 1.35, budget=4200, drop=('sugar',))
for a, b, k in ((.02, .56, 'hemp'), (.72, .02, 'navy')): lathe('zb', [(0, 0), (.24, 0), (.27, .035), (.24, .075), (0, .085)], (LX + a, LY + b, .031), M[k], seg=28)
VX, VY = -18.30, 2.42; box('vs', (.40, .40, .46), (VX, VY, .23), black, bevel=.012, grain=False); lathe('va', [(0, 0), (.085, 0), (.125, .10), (.130, .20), (.085, .33), (.048, .42), (.060, .47), (.050, .47), (.038, .42), (0, .40)], (VX, VY, .46), M['navy'], seg=32)
for k, (a, b, c) in enumerate(((.10, -.24, .62), (.30, .02, .78), (-.02, -.05, .95))): vine([(VX, VY, .86), (VX + a * .4, VY + b * .4, .92 + c * .45), (VX + a, VY + b, .90 + c)], .013, M['bark'], 60 + k, .02, .7)
C = []
for a, b, c in ((.10, -.24, .62), (.30, .02, .78), (-.02, -.05, .95)):
    for _ in range(13): t = rb.uniform(.45, 1.05); C.append((VX + a * t + rb.gauss(0, .05), VY + b * t + rb.gauss(0, .05), .90 + c * t + rb.gauss(0, .05)))
cards('spray', C, M, 8, (.15, .24), lambda p, r: 0 if r.random() < .5 else 1)
for x, y in ((-14.0, .0), (-16.8, .0)): chochin(x, y, H - .13, M, .18, .44, 'rose' if x < -15 else 'shade', .20, 17)
andon(-12.35, -2.52, M, .86, .28, 12, .0); andon(-12.35, 2.52, M, .86, .28, 12, .0)
GX, GY = -13.62, -2.40; box('st', (.38, .34, .94), (GX, GY, .47), red, bevel=.012, grain=False); box('stg', (.40, .36, .022), (GX, GY, .905), gold, bevel=.004, grain=False); empty('guide', (GX, GY, .9405), (0, 0, 170)); empty('steps', (X1 - .0525, -2.28, 1.74), (0, 0, -90)); empty('spawn', (-12.6, 0, 0))
lamp('AREA', (CY, -W + 1.05, 2.95), (1, .80, .50), 18, 2.2, (32, 0, 0), .15); lamp('AREA', (AX_, W - 1.05, 2.95), (1, .80, .50), 18, 2.2, (-32, 0, 0), .15); lamp('AREA', (-13.4, 1.0, 2.95), (1, .82, .56), 13, 1.2, (-8, 0, 0), .3)
for y in (-2.15, 2.15): lamp('AREA', (X0 + .20, y, 1.75), (1, .74, .56), 9, 1.2, (0, -90, 0), 1.2)
s = lamp('SUN', (0, 0, 0), (1, .62, .38), 3.2, angle=3); s.location = Vector((-20, 0, 0)) + 20 * Vector((math.cos(rad(208)) * math.cos(rad(14)), math.sin(rad(208)) * math.cos(rad(14)), math.sin(rad(14)))); aim(s, (-20, 0, 0)); lamp('AREA', (BX - 1.5, 0, 6.5), (.92, .74, .92), 420, 7)
finish_room('samurai_tower', 2048, 192)
