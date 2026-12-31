"""Halcyon Station, section 2: the science deck. Plants, a reactor and a rover."""
from space import *; from space import _finish
random.seed(52); reset(); M = mats(); X0, X1, W, H, LO, HI = -11.2, -4.2, 2.8, 2.8, .35, .60; D = (.60, 2.10, .24); CX = -7.7
shellroom(X0, X1, W, H, LO, HI, M); endwall(X0, 1, W, H, LO, HI, M, D, M['grey']); endwall(X1, -1, W, H, LO, HI, M, D, M['grey'])
doorframe(X1, -1, M, *D); doorframe(X0, 1, M, *D); tunnel(X0 - .70, X0, M, *D); leaves(X0 - .16, M, *D)
grow = flat('growglow', (1, .55, .85), .5, 0, (1, .30, .72), 4.0); core = flat('coreglow', (.5, 1, .95), .4, 0, (.12, .95, .85), 6.0); soil = flat('soil', (.05, .032, .022), .95); water = flat('tubewater', (.10, .55, .50), .1)
# plant racks either side of the strand screen
def rack(x, w, plants):
    y = W - .30
    for q in (-1, 1): box('rk', (.05, .50, 1.92), (x + q * (w / 2 - .025), y, 1.0), M['shell'], bevel=.01, grain=False)
    for i, z in enumerate((.52, 1.22)):
        box('rt', (w - .10, .46, .16), (x, y, z), M['dark'], bevel=.012); box('rs', (w - .16, .40, .02), (x, y, z + .078), soil, bevel=0); box('rl', (w - .10, .30, .035), (x, y, z + .635), M['dark'], bevel=.006); box('rg', (w - .20, .16, .012), (x, y, z + .612), grow, bevel=0); lamp('AREA', (x, y - .02, z + .59), (1, .42, .78), 5.5, w - .25, (0, 0, 0), size_y=.2)
        cyl('rp', .012, w - .1, (x, y - .245, z + .02), M['teal'], seg=10, rot=(0, 90, 0))
        for k in range(3): nm, v = plants[(i * 3 + k) % len(plants)]; sprig(nm, v, (x + (k - 1) * .285, y - .01, z + .080), k * 70 + i * 40, (.30, .27, .31)[(k + i) % 3])
C, A, F = 'calathea_orbifolia_01', 'anthurium_botany_01', 'fern_02'; rack(-7.62, .98, ((C, 0), (A, 1), (F, 0), (A, 3), (C, 2), (F, 2))); rack(-4.90, .98, ((A, 0), (F, 1), (C, 3), (C, 1), (A, 4), (F, 3)))
# the strand screen, with a working shelf
screenbox('dnab', 'y', W, -6.28, 1.46, 1.14, .92, M, -1, .06); empty('dna', (-6.28, W - .064, 1.46), (0, 0, 0)); box('dns', (1.20, .30, .04), (-6.28, W - .20, .80), M['shell'], bevel=.01); [box('dnk', (.04, .26, .20), (-6.28 + q * .5, W - .18, .69), M['steel'], bevel=.008, grain=False) for q in (-1, 1)]
model('potted_plant_02', (-5.80, W - .20, .821), 0, .30, budget=3000); model('industrial_microscope', (-6.62, W - .22, .821), 200, .42, budget=3500) if 0 else None
for i, c in enumerate((core, grow, M['warm'])): x = -6.70 + i * .10; cyl('tt', .014, .13, (x, W - .20, .895), c, seg=12); lathe('tr', [(.020, 0), (.024, 0), (.024, .012), (.020, .012)], (x, W - .20, .87), M['steel'], seg=14)
box('trk', (.32, .07, .05), (-6.60, W - .20, .845), M['dark'], bevel=.006)
# the reactor: a caged column of light in the corner
RX, RY = -9.95, -1.78; lathe('rb', [(0, 0), (.58, 0), (.58, .10), (.50, .16), (.50, .40), (.56, .46), (.56, .54), (.40, .60), (0, .60)], (RX, RY, 0), M['shell'], seg=40, smooth=32); lathe('rb', [(0, 2.10), (.40, 2.10), (.56, 2.16), (.56, 2.26), (.48, 2.32), (.48, H - .01), (0, H - .01)], (RX, RY, 0), M['shell'], seg=40, smooth=32)
cyl('rc', .13, 1.52, (RX, RY, 1.35), core, seg=28); [lathe('rr', [(.36, -.02), (.40, -.02), (.40, .02), (.36, .02), (.36, -.02)], (RX, RY, z), M['steel'], seg=36) for z in (.98, 1.35, 1.72)]; [cyl('rv', .018, 1.52, (RX + .38 * math.cos(k * math.pi / 4), RY + .38 * math.sin(k * math.pi / 4), 1.35), M['steel'], seg=10) for k in range(8)]
lathe('ro', [(.505, .22), (.515, .23), (.515, .33), (.505, .34)], (RX, RY, 0), M['orange'], seg=40); [box('rz', (.02, .30, .10), (RX + .584 * math.cos(a), RY + .584 * math.sin(a), .05), M['hazard'], bevel=0, rot=(0, 0, math.degrees(a))) for a in (0.0, 1.05, 2.1)] if 0 else None
lamp('POINT', (RX, RY, 1.0), (.14, .95, .85), 15, .20); lamp('POINT', (RX, RY, 1.7), (.14, .95, .85), 15, .20)
# control rods panel
screenbox('rodb', 'y', -W, -7.70, 1.42, 1.10, 1.06, M, 1, .06); empty('rods', (-7.70, -W + .064, 1.42), (0, 0, 180))
model('utility_box_02', (-8.80, -W + .107, 1.12), 180, .5, budget=4000)
# workbench
BX = -5.42; box('wb', (1.70, .62, .05), (BX, -W + .42, .84), M['shell'], bevel=.012); [box('wbl', (.06, .54, .82), (BX + q * .80, -W + .42, .41), M['steel'], bevel=.01, grain=False) for q in (-1, 1)]; box('wbd', (.50, .52, .40), (BX + .50, -W + .42, .60), M['grey'], bevel=.01); [box('wbh', (.20, .02, .02), (BX + .50, -W + .69, z), M['orange'], bevel=.004) for z in (.48, .68)]
model('industrial_microscope', (BX - .52, -W + .40, .866), 170, .62, budget=5000); model('classic_laptop', (BX + .02, -W + .42, .866), 170, .9, budget=4000); model('circuit_board', (BX + .52, -W + .46, .866), 20, .9, budget=4000); model('vintage_spacecraft_instrument', (BX + .55, -W + .17, 1.30), 180, .9, budget=5000) if 0 else None; model('desk_lamp_arm_01', (BX + .72, -W + .30, .866), 200, .75, budget=4000)
plaque('y', -W, -4.90, 1.86, .56, .28, 'spc_s3', 1)
# the rover's sand table
TX, TY = -9.70, 1.62; box('rtb', (1.40, 1.22, .70), (TX, TY, .37), M['shell'], bevel=.02); box('rtk', (1.30, 1.14, .04), (TX, TY, .02), M['rubber'], bevel=0); [box('rte', (1.46, .05, .12), (TX, TY + q * .61, .76), M['dark'], bevel=.01) for q in (-1, 1)]; [box('rte', (.05, 1.20, .12), (TX + q * .705, TY, .76), M['dark'], bevel=.01) for q in (-1, 1)]; box('rtg', (1.30, .012, .03), (TX, TY - .614, .60), M['cool'], bevel=0); empty('rover', (TX, TY, .722), (0, 0, 0))
GX, GY = -5.05, -1.30; GX = -4.95; GY = 1.30; lathe('gp', [(0, 0), (.20, 0), (.20, .05), (.12, .10), (.09, .20), (.09, .70), (.16, .80), (.19, .82), (.19, .86), (0, .86)], (GX, GY, 0), M['shell'], seg=30); lathe('gpl', [(.192, .826), (.202, .83), (.202, .848), (.192, .852)], (GX, GY, 0), M['warm'], seg=30); empty('guide', (GX, GY, .862), (0, 0, 130))
pipes('y', -W + .05, X0, X1, (.44, .54), .026, (M['teal'], M['steel']), M['dark']); pipes('y', W - .05, X0, X1, (.42,), .028, (M['teal'],), M['dark'])
box('cl', (5.6, .30, .05), (CX, 0, H - .035), M['dark'], bevel=.01); [box('clg', (1.5, .16, .02), (CX + x, 0, H - .066), M['cool'], bevel=0) for x in (-1.85, 0, 1.85)]
for y, r, m in ((.85, .06, 'teal'), (1.02, .045, 'steel'), (-.9, .09, 'steel')): cyl('duct', r, X1 - X0, (CX, y, H - .02 - r), M[m], seg=18, rot=(0, 90, 0)); [cyl('dr', r * 1.12, .05, (X0 + .55 + i * 1.18, y, H - .02 - r), M['dark'], seg=18, rot=(0, 90, 0)) for i in range(6)]
for s in (-1, 1): lamp('AREA', (CX, s * 2.10, 2.28), (.50, .84, .95), 17, 6.2, (s * 38, 0, 0), size_y=.12)
for x in (-1.85, 0, 1.85): lamp('AREA', (CX + x, 0, H - .10), (.72, .92, 1), 12, 1.4, (0, 0, 0), size_y=.15)
lamp('SPOT' if 0 else 'POINT', (TX, TY, 2.2), (1, .78, .52), 9, .1); lamp('POINT', (BX + .2, -W + .7, 1.7), (1, .80, .56), 7, .1)
finish_room('space_lab', 2048, 224)
