"""Quick look at a room straight from Blender, before spending minutes on lighting.
look.py <room> out_prefix "x,y,yaw,pitch;..."   x,y are Blender floor coordinates, yaw 0 looks north (+y), 90 west."""
import sys, math, os
room, out, views = sys.argv[1:4]; src = open(f'{room}.py').read(); i = src.rindex('finish_room('); exec(compile(src[:i], room, 'exec'))
for n in os.environ.get('HIDE', '').split(','):
    if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n])
import lib; sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('N', 10)); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4; sc.render.resolution_x, sc.render.resolution_y = 640, 400; sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = .6
for o in bpy.data.objects:
    if o.type == 'MESH' and o.get('unlit'):
        for s in o.material_slots:
            nt = s.material.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); t = next((n for n in nt.nodes if n.type == 'TEX_IMAGE'), None)
            if t and o.get('tinted'):
                if not nt.nodes.get('PV'): c = nt.nodes.new('ShaderNodeVertexColor'); m = nt.nodes.new('ShaderNodeVectorMath'); m.name = 'PV'; m.operation = 'MULTIPLY'; nt.links.new(t.outputs[0], m.inputs[0]); nt.links.new(c.outputs[0], m.inputs[1]); nt.links.new(m.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1; b.inputs['Base Color'].default_value = (0, 0, 0, 1); [nt.links.remove(l) for l in list(b.inputs['Base Color'].links)]
            elif t: nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .8
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.angle = math.radians(90); cam.data.clip_start = .02
for k, v in enumerate(views.split(';')):
    a = [float(q) for q in v.split(',')]; x, y, yaw, p = a[:4]; cam.location = (x, y, a[4] if len(a) > 4 else 1.62); cam.rotation_euler = (math.radians(90 + p), 0, math.radians(yaw)); sc.render.filepath = f'{out}{k}.png'; bpy.ops.render.render(write_still=True); print('look', k, flush=True)
