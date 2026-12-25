"""Clockmaker's Mansion, section 1: the study."""
from parts import *
random.seed(3); reset()
G = f'{ASSETS}/gen'
art2d.books(); art2d.damask(f'{G}/damask_green.png', (30, 58, 50), (52, 88, 72)); art2d.nightsky(f'{G}/night.png')
X0, X1, Y0, Y1, H = -3.0, 3.0, -2.5, 2.5, 3.3
wood = tex('dark_wood', 1.1, tint=(.30, .155, .085), key='panelwood', nor=.5)
case = tex('dark_wood', 1.1, tint=(.24, .115, .06), key='casewood', nor=.5)
floor = tex('herringbone_parquet', 1.7, tint=(.42, .235, .12), key='parquet')
paper = picture('damask', f'{G}/damask_green.png', .75); paper['tile'] = 0.95
plaster = flat('ceiling', (.62, .57, .48), .9)
brass = flat('brass', (.78, .55, .24), .28, 1.0)
stone = tex('marble_01', .8, tint=(.50, .47, .43), key='mantelstone', nor=.4) if os.path.exists(f'{ASSETS}/tex/marble_01_diff.jpg') else flat('mantelstone', (.42, .4, .37), .35)
brick = tex('castle_brick_07', 1.0); leather = tex('brown_leather', .6, tint=(.16, .24, .15), key='deskleather')
bookm = picture('books', f'{G}/books.png', .62)

# shell ------------------------------------------------------------------
slab(X0, X1, Y0, Y1, 0, floor)
slab(X0, X1, Y0, Y1, H, plaster, up=False)
WIN = (-1.05, .65, .85, 2.75)                      # y0 y1 z0 z1 on the east wall
SEC = (-.575, .575, 0, 2.3)                        # passage behind the moving bookcase
wall('y', Y1, X0, X1, 0, H, paper, [(-.5, .5, 0, .95)], face=-1)
wall('y', Y0, X0, X1, 0, H, paper, [(-1.75, -.75, 0, 2.2)], face=1)
wall('x', X1, Y0, Y1, 0, H, paper, [WIN], face=-1)
wall('x', X0, Y0, Y1, 0, H, paper, [SEC], face=1)
panelling('y', Y1, X0, X1, -1, wood, gaps=[(-.9, .9)])
panelling('y', Y0, X0, X1, 1, wood, gaps=[(-1.86, -.64)])
panelling('x', X1, Y0, Y1, -1, wood, top=.80)
for ax, p, a0, a1, f in (('y', Y1, X0, X1, -1), ('y', Y0, X0, X1, 1), ('x', X1, Y0, Y1, -1), ('x', X0, Y0, Y1, 1)):
    run(ax, p, a0, a1, H - .05, .10, .13, wood, f, .02); run(ax, p, a0, a1, H - .13, .07, .07, wood, f, .012); run(ax, p, a0, a1, H - .34, .03, .025, wood, f, .006)
for x in (-1.5, 0, 1.5): box('beam', (.16, Y1 - Y0, .14), (x, 0, H - .07), wood, bevel=.015)
for y in (-1.25, 0, 1.25): box('beam', (X1 - X0, .13, .11), (0, y, H - .055), wood, bevel=.012)

# window -----------------------------------------------------------------
wy, wz = (WIN[0] + WIN[1]) / 2, (WIN[2] + WIN[3]) / 2; ww, wh = WIN[1] - WIN[0], WIN[3] - WIN[2]
for y in (WIN[0], WIN[1]): box('wj', (.26, .05, wh + .1), (X1 + .10, y, wz), wood, grain=False)
for z in (WIN[2], WIN[3]): box('ws', (.30, ww + .1, .05), (X1 + .08, wy, z), wood)
box('sill', (.2, ww + .24, .04), (X1 - .04, wy, WIN[2] - .01), wood, bevel=.012)
for y in (WIN[0] - .06, WIN[1] + .06): box('arch', (.035, .11, wh + .12), (X1 - .017, y, wz), wood, bevel=.01, grain=False)
box('archt', (.05, ww + .34, .13), (X1 - .025, wy, WIN[3] + .08), wood, bevel=.014)
for i in range(1, 4): box('mull', (.035, .028 if i != 2 else .06, wh), (X1 + .16, WIN[0] + ww * i / 4, wz), wood, grain=False, bevel=.006)
for i in range(1, 4): box('trans', (.03, ww, .026), (X1 + .16, wy, WIN[2] + wh * i / 4), wood, bevel=.006)
velvet = tex('velour_velvet', .7, tint=(.30, .045, .05), key='curtain', nor=.6)
def curtain(y0, y1, x, z0, z1, seed):
    n = 64; r = random.Random(seed); v = []; f = []
    for j in range(9):
        t = j / 8; z = z0 + (z1 - z0) * t; pinch = 1 - .42 * math.exp(-((t - .38) / .2) ** 2)
        for i in range(n + 1):
            u = i / n; e = y0 if seed % 2 else y1; yy = e + ((y0 + (y1 - y0) * u) - e) * pinch
            v.append((x + .045 * math.sin(u * 38 + math.sin(u * 9) * 1.2) * (.7 + .3 * pinch), yy, z))
    for j in range(8):
        for i in range(n):
            a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    me = bpy.data.meshes.new('curtain'); me.from_pydata(v, [], f); o = obj('curtain', me)
    from lib import _finish
    return _finish(o, velvet, 'static', 0, 'box', 80)
curtain(WIN[0] - .42, WIN[0] + .2, X1 - .16, .06, 2.98, 1); curtain(WIN[1] - .2, WIN[1] + .42, X1 - .16, .06, 2.98, 2)
cyl('rod', .018, ww + 1.1, (X1 - .16, wy, 3.0), brass, rot=(90, 0, 0), seg=12)
for y in (wy - ww / 2 - .56, wy + ww / 2 + .56): sphere('fin', .035, (X1 - .16, y, 3.0), brass, seg=14)
sky = plane('sky', 9, 4.5, (X1 + 3.2, wy, 2.35), picture('night', f'{G}/night.png', 1), 'dyn', rot=(0, 0, -90)); sky['unlit'] = 1; sky['nobake'] = 1

# fireplace --------------------------------------------------------------
fy = Y1
for s in (-1, 1):
    box('leg', (.27, .34, 1.02), (s * .665, fy - .17, .51), stone, bevel=.012, grain=False); box('legp', (.17, .02, .72), (s * .665, fy - .345, .54), stone, bevel=.014, grain=False)
    box('legb', (.31, .38, .13), (s * .665, fy - .19, .065), stone, bevel=.016)
box('lintel', (1.6, .34, .22), (0, fy - .17, 1.06), stone, bevel=.012); box('lp', (.9, .02, .12), (0, fy - .345, 1.06), stone, bevel=.012)
box('shelf1', (1.72, .40, .05), (0, fy - .20, 1.19), stone, bevel=.014); box('shelf2', (1.84, .46, .045), (0, fy - .23, 1.235), stone, bevel=.012)
box('hearth', (1.9, .62, .05), (0, fy - .55, .025), stone, bevel=.012)
for s in (-1, 1): wall('x', s * .53, fy - .3, fy + .42, 0, 1.0, brick, face=-s)
wall('y', fy + .42, -.55, .55, 0, 1.0, brick, face=-1); slab(-.55, .55, fy - .3, fy + .42, .96, brick, up=False); slab(-.55, .55, fy - .3, fy + .42, .052, brick)
soot = tex('medieval_wood', .5, tint=(.075, .05, .04), key='logs'); iron = flat('iron', (.05, .05, .055), .5, .9)
for x, y, z, a, b, r in ((-.06, .05, .20, 82, 90, .065), (.10, .15, .19, 95, 85, .06), (.0, .10, .31, 88, 70, .055)): cyl('log', r, .62, (x, fy + y, z), soot, seg=14, rot=(90, 0, a), smooth=50)
for x in (-.26, -.13, 0, .13, .26): box('grate', (.022, .36, .022), (x, fy + .1, .125), iron, bevel=.004)
for y in (-.06, .26):
    box('g2', (.68, .024, .024), (0, fy + y, .105), iron, bevel=.004)
    for s in (-1, 1): box('g3', (.024, .024, .30 if y < 0 else .1), (s * .33, fy + y, .2 if y < 0 else .1), iron, bevel=.004)
for s in (-1, 1): sphere('gk', .034, (s * .33, fy - .06, .37), brass, seg=14)
embers = flat('embers', (.02, .01, .005), 1, 0, (1, .28, .05), 5); box('emb', (.56, .30, .03), (0, fy + .1, .075), embers, bevel=.01)
empty('fire', (0, fy + .08, .20)); empty('fire_snd', (0, fy, .4))
model('fancy_picture_frame_02', (0, fy - .035, 2.12), 0, 1.5, budget=9000)
model('brass_candleholders', (-.02, fy - .24, 1.258), 0, .42, budget=9000)
model('marble_bust_01', (.66, fy - .23, 1.258), -20, .62, budget=5000); model('antique_ceramic_vase_01', (-.70, fy - .23, 1.258), 0, .8, budget=4000)

# commode with the locked drawer ------------------------------------------
c = model('GothicCommode_01', (-1.98, Y1 - .335, 0), 0, 1.0, parts={'door01': 'move', 'door02': 'move', 'door03': 'move'}, prefix='commode')
model('vintage_oil_lamp', (-2.3, Y1 - .3, 1.21), 0, .62, parts={'glass': 'dyn'}, drop=('flame',), prefix='lampA')
empty('flame_lampA', (-2.3, Y1 - .3, 1.21 + .32), size=.055)
model('hanging_picture_frame_02', (-1.95, Y1 - .02, 2.16), 0, 1.15); model('brass_vase_03', (-1.55, Y1 - .3, 1.21), 0, 1.1)

# grandfather clock with its secret drawer ----------------------------------
g = model('vintage_grandfather_clock_01', (1.72, Y1 - .245, 0), 0, 1.0, parts={'HourHand': 'dyn', 'MinuteHand': 'dyn'}, prefix='gclock')
print('GCLOCK', [(k, tuple(round(v, 3) for v in o.matrix_world.translation), [tuple(round(q, 3) for q in o.matrix_world @ Vector(b)) for b in (o.bound_box[0], o.bound_box[6])]) for k, o in g.items()])

# secret door bookcase and its neighbours ------------------------------------
# reserve one slot per case for the special red volumes
RES = {'L': [(2, -1.70, -1.645), (3, -1.36, -1.305), (4, -1.95, -1.895)], 'M': [(2, .16, .215), (3, -.24, -.185), (4, .02, .075)], 'R': [(3, 1.50, 1.555)]}
for nm, y, w, k in (('L', -1.565, 1.70, 'static'), ('M', 0, 1.40, 'move'), ('R', 1.565, 1.70, 'static')):
    o, z0, gap = bookcase('case_' + nm, X0 + .01, y, w, case, bookm, reserve=RES[nm], kind=k, seed=ord(nm), shelves=6)
    if nm == 'M': set_origin(o, (X0 + .35, -.70, 0)); o.name = 'secret_case'
red = []
i = 0
for nm in 'LMR':
    for sh, a, b in RES[nm]:
        z = z0 + sh * gap + .002; kind = 'move'
        me = books_obj(f'redbook_{i}', [(0, 0, 0, 0, 0, .046, .285, .205, 0, 0)], bookm, 'move'); me.location = (X0 + .01 + .34 - .045 - .1025, (a + b) / 2, z); me['case'] = nm; i += 1
wall('x', X0 - .30, -.66, .66, 0, 2.4, flat('dark', (.01, .01, .012), 1), face=1).__setitem__('nobake', 2)

# desk by the window ---------------------------------------------------------
dx, dy = 2.30, -.2; P = []
box('dtop', (.80, 1.62, .045), (dx, dy, .765), case, bevel=.012); box('dlea', (.60, 1.40, .006), (dx, dy, .7895), leather, bevel=.002)
for s in (-1, 1):
    box('ped', (.70, .44, .74), (dx, dy + s * .53, .37), case, grain=False, bevel=.006); box('pedb', (.74, .48, .08), (dx, dy + s * .53, .04), case, bevel=.01)
    for k in range(3): box('dr', (.02, .37, .19), (dx - .355, dy + s * .53, .19 + k * .215), case, bevel=.012); sphere('kn', .016, (dx - .378, dy + s * .53, .19 + k * .215), brass, seg=12)
box('mod', (.04, .62, .12), (dx + .2, dy, .68), case)
model('vintage_oil_lamp', (dx + .22, dy + .60, .79), 0, .68, parts={'glass': 'dyn'}, drop=('flame',), prefix='lampB'); empty('flame_lampB', (dx + .22, dy + .60, .79 + .35), size=.06)
model('round_spectacles', (dx - .06, dy - .52, .80), 70, 1.0, budget=3000); model('horse_statue_01', (dx + .22, dy - .60, .79), -60, 1.1, budget=5000)
model('book_encyclopedia_set_01', (dx + .24, dy - .02, .79), 90, .8, budget=5000)
empty('letter', (dx - .14, dy - .12, .797)); empty('photo', (dx - .06, dy + .34, .797))
# chair, rugs, seating
model('ArmChair_01', (-.98, 1.02, .012), 150 , 1.0); model('Ottoman_01', (-1.75, .38, .012), 20, .85)
rug = art2d_rug = None
import numpy as np
from PIL import Image, ImageDraw
def rugtex(path):
    W, Hh = 1024, 720; im = Image.new('RGB', (W, Hh), (96, 22, 22)); d = ImageDraw.Draw(im)
    for i, (c, w) in enumerate((((34, 28, 44), 26), ((168, 128, 72), 6), ((112, 30, 26), 54), ((168, 128, 72), 5), ((34, 28, 44), 12), ((150, 104, 60), 4))):
        o = sum((26, 6, 54, 5, 12, 4)[:i]); d.rectangle((o, o, W - 1 - o, Hh - 1 - o), outline=c, width=w)
    for k in range(-6, 7):
        for q in (0, 1):
            x = W / 2 + k * 72; y = 59 if q else Hh - 59; d.polygon([(x, y - 20), (x + 20, y), (x, y + 20), (x - 20, y)], fill=(168, 128, 72)); d.polygon([(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], fill=(34, 28, 44))
    for r, c in ((210, (34, 28, 44)), (196, (168, 128, 72)), (188, (52, 60, 84)), (120, (168, 128, 72)), (112, (112, 30, 26)), (52, (34, 28, 44)), (40, (190, 150, 90))):
        d.polygon([(W / 2 + r * 1.7 * math.cos(a) * (1 + .09 * math.cos(8 * a)), Hh / 2 + r * math.sin(a) * (1 + .09 * math.cos(8 * a))) for a in np.linspace(0, 2 * math.pi, 180)], fill=c)
    for a in np.linspace(0, 2 * math.pi, 16, endpoint=False):
        x, y = W / 2 + 262 * math.cos(a), Hh / 2 + 154 * math.sin(a); d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(168, 128, 72)); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(112, 30, 26))
    a = np.asarray(im, np.float32); a *= 1 + (np.arange(Hh)[:, None, None] % 3 - 1) * .07; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); art2d.wear(im, .25, 8, (5, 30, 300)).save(path)
rugtex(f'{G}/rug.png')
plane('rug', 3.1, 2.2, (.2, .0, .012), picture('rug', f'{G}/rug.png', .95), rot=(-90, 0, 0))

# south wall: front door, cabinet, casket table -------------------------------
panel_door('frontdoor', 1.0, 2.2, (-1.75, Y0 - .02, 0), case, brass, 'static')
for x in (-1.80, -.70): box('jamb', (.11, .06, 2.26), (x, Y0 + .03, 1.13), wood, bevel=.012, grain=False)
box('head', (1.36, .08, .15), (-1.25, Y0 + .04, 2.29), wood, bevel=.02)
model('vintage_cabinet_01', (1.35, Y0 + .36, 0), 180, 1.0, budget=15000, drop=())
model('tea_set_01', (1.35, Y0 + .33, .955), 180, .8, budget=8000)
model('round_wooden_table_01', (-2.38, -1.80, 0), 0, .55, budget=2500); empty('casket', (-2.38, -1.80, .56), (0, 0, 40))
model('hanging_picture_frame_01', (-.1, Y0 + .02, 1.95), 180, .9)
model('potted_plant_01', (2.55, -2.05, 0), 0, 1.0, budget=9000)
model('Chandelier_03', (0, 0, H - .13), 0, 1.0, budget=16000, prefix='chandelier')
empty('owl', (1.02, 1.62, 1.28), (0, 0, -28)); cyl('perch', .016, 1.2, (1.02, 1.62, .62), brass, seg=14); lathe('pbase', [(0, 0), (.16, 0), (.16, .02), (.05, .05), (.02, .10), (0, .1)], (1.02, 1.62, 0), brass, seg=28); cyl('pbar', .012, .24, (1.02, 1.62, 1.22), brass, seg=12, rot=(0, 90, -28))
empty('spawn', (.15, -.45, 0), (0, 0, 0))

# light -------------------------------------------------------------------------
lamp('AREA', (X1 + .75, wy, wz + .35), (.42, .56, 1), 120, 1.7, (0, 90 - 14, 0), 1.9)
s = lamp('SUN', (0, 0, 5), (.55, .68, 1), 3.4, angle=1.2); s.rotation_euler = Vector((-1, .34, -.62)).to_track_quat('-Z', 'Y').to_euler()
lamp('AREA', (0, fy - .02, .36), (1, .42, .12), 46, .5, (90, 0, 180), .3); lamp('POINT', (0, fy + .02, .5), (1, .40, .11), 10, .12)
lamp('POINT', (0, fy - .55, .5), (1, .45, .15), 14, .15)
for p, e in (((-2.3, Y1 - .3, 1.62), 16), ((dx + .22, dy + .60, 1.25), 18)): lamp('POINT', p, (1, .62, .28), e, .05)
for i in range(6):
    a = i * math.pi / 3; lamp('POINT', (.33 * math.cos(a), .33 * math.sin(a), H - .62), (1, .66, .34), 7, .04)
for x, z in ((-.20, 1.72), (0, 1.62), (.17, 1.55)): lamp('POINT', (x, fy - .26, z), (1, .58, .24), 2.2, .02)
bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value = (.01, .013, .025, 1) if bpy.context.scene.world.use_nodes else None
finish_room('mansion_study', 2048, 224)
