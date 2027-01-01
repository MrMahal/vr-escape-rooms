"""Time Machine, section 2: inside the machine. Brass ribs, buttoned leather, eight ages going by outside the portholes, a round console with a glowing heart, and the whole night sky painted on the roof."""
from chrono import *
from atlantis import vault
import atlantis
random.seed(222); reset(); X0, X1, W, H = -11.2, -4.2, W2, H2; M = mats(); wood, gold, oak, cop = M['wood'], M['gold'], M['oak'], M['copper']; XE, XW = -3.85, -11.55; CX = -7.85
slab(X0, X1, -W, W, 0, M['floor']); vault(X0, X1, M, W, SP2, RI2, 48, 8)
# ---- the two long sides: a wooden skirting, buttoned leather, and portholes between the ribs
PH = ((-4.845, 0, 4), (-5.945, 1, 5), (-9.455, 2, 6), (-10.565, 3, 7)); PZ = 1.62; MID = (-6.50, -8.90)
for s in (-1, 1):
    wall('y', s * W, MID[1], MID[0], 0, SP2, M['petrol'], face=-s); [wall('y', s * W, a, b, z0, z1, M['petrol'], face=-s) for a, b in ((X0, MID[1]), (MID[0], X1)) for z0, z1 in ((0, 1.03), (SP2 - .05, SP2))]; panelling('y', s * W, X0, X1, -s, wood, .98); box('cn', (X1 - X0, .065, .085), (-7.7, s * (W - .032), SP2 - .004), gold, bevel=.012, grain=False); box('cn', (X1 - X0, .045, .022), (-7.7, s * (W - .060), SP2 + .050), cop, bevel=.005, grain=False)
    for a, b in ((-6.462, -4.24), (-11.16, -8.938)): quilt(s, a, b, 1.02, SP2 - .05, M, [(x, PZ, .392) for x, *_ in PH if a < x < b])
    for x, kn, ks in PH: porthole(x, s, PZ, kn if s > 0 else ks, M)
for x in (-4.245, -5.395, MID[0], MID[1], -10.01, -11.155): atlantis.hoop(x, W - .002, 0, SP2, RI2 - .002, M, .085, .088, 30, 'gold'); atlantis.hoop(x, W - .004, 0, SP2, RI2 - .004, M, .040, .100, 30, 'copper'); dots('rb', [((x, s * (W - .102), z), (0, -s, 0)) for s in (-1, 1) for z in np.arange(.16, SP2, .19)] + [((x, (W - .102) * math.cos(t), SP2 + (RI2 - .102) * math.sin(t)), (0, -math.cos(t), -math.sin(t))) for t in np.linspace(.07, math.pi - .07, 27)], .011, gold)
# ---- the two ends
for x, f in ((X1, -1), (X0, 1)):
    endwall(x, f, M); panelling('x', x, -W, W, f, wood, .98, gaps=((-DR - .105, DR + .105),)); doorring(x, f, M)
for s in (-1, 1): framed('x', X1, s * 1.94, 1.70, .74, .74 * 720 / 1024, 'blue', M, -1, uv=BLUE(1 if s > 0 else 2))
dial('x', X1, 1.72, 1.22, .105, 1, M, -1); dial('x', X1, 2.02, 1.22, .105, 4, M, -1, 'copper'); dial('x', X1, -1.86, 1.22, .120, 0, M, -1, 'copper'); dial('x', X0, -1.62, 2.10, .120, 3, M, 1); dial('x', X0, -1.98, 1.86, .190, 2, M, 1, 'copper'); dial('x', X0, -1.66, 1.58, .100, 4, M, 1, 'copper')
tunnel_(X1, XE, M); tunnel_(-11.318, X0, M); pocket(-11.440, -11.322, 2.62, M); tunnel_(XW, -11.446, M); halves(-11.352, M); box('sl', (.104, 2 * FLOORGAP + .02, .010), (-11.381, 0, .0012), gold, bevel=.002, grain=False); box('sm', (.060, 2 * FLOORGAP + .03, .0115), (-11.377, 0, .0012), M['black'], bevel=0, grain=False)
# ---- north: the cabinet with the valley in it stands here. Gauges over the top
empty('valley', (-7.70, W - .0250, 1.53)); [dial('y', W, x, 2.235 - .0, r, k, M, -1, c, .05) for x, r, k, c in ()]
# ---- south: a desk, with the tray of blocks on it
DX, DY, DT = -7.70, -W + .44, .80; box('dt', (1.96, .80, .045), (DX, DY - .04, DT - .0225), oak, bevel=.010); box('de', (1.98, .022, .050), (DX, DY + .360, DT - .0225), gold, bevel=.005, grain=False)
for s in (-1, 1):
    box('dp', (.46, .70, DT - .125), (DX + s * .72, DY - .05, (DT - .045) / 2 + .040), wood, bevel=.010); box('db', (.48, .72, .08), (DX + s * .72, DY - .05, .040), M['black'], bevel=.006, grain=False)
    for i in range(3): z = .195 + .215 * i; box('dd', (.38, .018, .185), (DX + s * .72, DY + .305, z), oak, bevel=.006); cyl('dk', .014, .030, (DX + s * .72, DY + .326, z), gold, seg=14, rot=(90, 0, 0), bevel=.003)
box('dm', (.99, .020, .62), (DX, DY - .30, .37), wood, bevel=.004); empty('rewind', (DX, DY + .02, DT), (0, 0, 180))
for x, z, r, k, c in ((-8.62, 1.40, .125, 0, 'gold'), (-8.60, 1.79, .150, 3, 'copper'), (-6.78, 1.40, .125, 2, 'gold'), (-6.80, 1.79, .150, 5, 'copper')): dial('y', -W, x, z, r, k, M, 1, c)
for s in (-1, 1): pipe([(DX + s * .62, -W + .06, .84), (DX + s * .62, -W + .06, 1.16), (DX + s * .62, -W + .06, 2.02)], .018, M); pipe([(DX + s * .55, -W + .05, .84), (DX + s * .55, -W + .05, 1.30), (DX + s * .55, -W + .05, 2.02)], .012, M, 'gold')
empty('year', (DX, -W + .0250, 1.70), (0, 0, 180)); seat(-8.95, -1.62, M, 0, .50, .24)
# ---- the console in the middle: a brass drum, a sloping deck full of levers, and the glass column with the heart of the machine in it
lathe('cs', [(0, 0), (.66, 0), (.66, .05), (.60, .09), (.52, .15), (.48, .30), (.48, .60), (.54, .70), (.64, .76), (.67, .79), (.67, .83), (.64, .845), (.30, .965), (.30, 1.00), (.25, 1.035), (.215, 1.035), (.215, .96), (0, .96)], (CX, 0, 0), M['petrol'], seg=64, smooth=34); ring(.685, .035, .772, (CX, 0, 0), gold, .070, 64); ring(.50, .030, .28, (CX, 0, 0), cop, .024, 48); ring(.50, .030, .59, (CX, 0, 0), cop, .024, 48); ring(.680, .05, .004, (CX, 0, 0), gold, .052, 64); ring(.262, .050, .992, (CX, 0, 0), gold, .050, 48)
for i in range(14):
    a = 2 * math.pi * (i + .5) / 14
    if math.cos(a) < .62: box('cf', (.022, .070, .22), (CX + .492 * math.cos(a), .492 * math.sin(a), .445), gold, bevel=.006, rot=(0, 0, math.degrees(a)), grain=False)
lathe('ct', [(0, 0), (.262, 0), (.262, .05), (.215, .09), (0, .09)][::-1], (CX, 0, H - .152), gold, seg=48, rot=(0, 0, 0)); ring(.30, .04, H - .070, (CX, 0, 0), cop, .068, 48)
SL = lambda r: .845 + (.64 - r) / .34 * .12      # how high the deck is, this far out from the middle
for a, l, c in ((62, -14, 'red'), (84, 20, 'cream'), (106, 6, 'teal'), (150, 22, 'red'), (172, -8, 'cream'), (210, 16, 'teal'), (232, -18, 'red'), (276, 10, 'cream'), (298, -12, 'red')): lever(CX + .515 * math.cos(rad(a)), .515 * math.sin(rad(a)), SL(.515) - .002, M, l, a + 90, c, .15)
for a in (128, 190, 254, 318, 42): r = .46; c = (CX + r * math.cos(rad(a)), r * math.sin(rad(a)), SL(r) + .012); lathe('kb', [(0, 0), (.058, 0), (.058, .016), (.048, .024), (0, .024)][::-1], c, gold, seg=28); cyl('kc', .046, .004, (c[0], c[1], c[2] + .0255), M['cream'], seg=26, bevel=.001); box('kd', (.006, .040, .003), (c[0], c[1], c[2] + .0290), M['black'], bevel=0, rot=(0, 0, a), grain=False)
# the wing on the side you come in by, where the mouse lives
EX = CX + .90; box('et', (.66, 1.24, .045), (EX, 0, .7775), oak, bevel=.010); box('ee', (.022, 1.26, .050), (EX + .335, 0, .7775), gold, bevel=.005, grain=False); [box('es', (.68, .022, .050), (EX - .002, s * .625, .7775), gold, bevel=.005, grain=False) for s in (-1, 1)]
for s in (-1, 1): lathe('el', [(0, 0), (.085, 0), (.085, .020), (.040, .045), (.030, .10), (.036, .30), (.030, .56), (.050, .70), (.060, .755), (0, .755)], (EX + .20, s * .50, 0), gold, seg=26); tube('eb', [(EX + .17, s * .50, .22), (EX - .05, s * .40, .26), (CX + .47, s * .22, .30)], .016, cop, seg=3)
empty('echo', (EX + .03, 0, .80), (0, 0, 90)); empty('column', (CX, 0, 1.00)); empty('heart', (CX, 0, 2.05))
# ---- the corners: the Visitor on a stool, umbrellas in a stand, the Professor's coat
seat(-10.42, -1.88, M, 0, .62, .29); empty('guide', (-10.42, -1.88, .622), (0, 0, 62)); empty('steps', (X0 + .0250, 1.94, 1.62), (0, 0, 90)); empty('spawn', (-4.9, 0, 0), (0, 0, 90))
trunk((-10.72, 2.10, 0), (.72, .46, .42), 90, M, mat='petrol'); trunk((-4.70, 2.12, 0), (.66, .44, .38), 90, M); armill = None
lathe('us', [(0, 0), (.13, 0), (.135, .02), (.125, .05), (.135, .46), (.145, .48), (.130, .48), (.120, .06), (0, .05)], (-4.66, -2.14, 0), gold, seg=36)
for i, (a, t, c) in enumerate(((20, 9, 'red'), (140, 8, 'teal'), (260, 10, 'black'))): x, y = -4.66 + .05 * math.cos(rad(a)), -2.14 + .05 * math.sin(rad(a)); dx, dy = math.sin(rad(t)) * math.cos(rad(a)), math.sin(rad(t)) * math.sin(rad(a)); P = lambda q: (x + dx * q, y + dy * q, .06 + math.cos(rad(t)) * q); tube('ub', [P(0), P(.36), P(.72)], .030, M[c], seg=1); tube('uh', [P(.70), P(.86)], .008, wood, seg=1); q = P(.86); tube('uk', [q, (q[0], q[1], q[2] + .05), (q[0] + .03, q[1], q[2] + .085), (q[0] + .065, q[1], q[2] + .065), (q[0] + .07, q[1], q[2] + .03)], .012, oak, seg=4)
# a round rug of brass plate in the floor, with the hours on it
for r0, r1, m in ((.98, 1.02, 'gold'), (1.46, 1.50, 'gold')): lathe('fr', [(r0, 0), (r1, 0), (r1, .0035), (r0, .0035), (r0, 0)], (CX, 0, 0), M[m], seg=96, smooth=10)
for i in range(24): a = 2 * math.pi * i / 24; L = .30 if i % 2 == 0 else .14; box('ft', (L, .030 if i % 2 == 0 else .016, .0070), (CX + 1.24 * math.cos(a), 1.24 * math.sin(a), 0), M['copper' if i % 2 == 0 else 'gold'], bevel=.001, rot=(0, 0, math.degrees(a)), grain=False)
# ---- light
for x in (-4.82, -5.95, -9.45, -10.58): [lamp('AREA', (x, s * (W - .16), PZ), (.80, .90, 1), 4.2, .5, (-s * 90, 0, 0), .5) for s in (-1, 1)]
for x in (-5.0, -10.5): opal(x, 0, H, M, .105, 14, .12, (1, .78, .50))
lamp('POINT', (CX, 0, 1.85), (.42, .84, 1), 16, .16); lamp('POINT', (CX, 0, 2.65), (.42, .84, 1), 8, .16); lamp('AREA', (-7.7, .9, 2.90), (1, .84, .62), 16, 2.1, (30, 0, 0), .4); lamp('AREA', (-7.7, -.9, 2.90), (1, .84, .62), 19, 2.1, (-30, 0, 0), .4); lamp('AREA', (-5.2, 0, 2.7), (1, .86, .66), 8, 1.6, (0, 0, 0), 1.6); lamp('AREA', (-10.2, 0, 2.7), (1, .86, .66), 8, 1.6, (0, 0, 0), 1.6)
finish_room('time_cabin', 2048, 192)
