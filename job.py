import bpy,math
bpy.ops.wm.read_factory_settings(use_empty=True)
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.get_devices();p.refresh_devices()
if not any(d.type=='OPTIX' for d in p.devices):
    p.compute_device_type='CUDA';p.get_devices();p.refresh_devices()
for d in p.devices:d.use=(d.type==p.compute_device_type)
g=[d.name for d in p.devices if d.use];print('GPUs:',g)
if not g:raise SystemExit('NO GPU')
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='GPU';s.cycles.samples=64;s.cycles.use_denoising=True
s.render.resolution_x=1080;s.render.resolution_y=1920;s.frame_start=1;s.frame_end=72;s.render.fps=24
s.render.filepath='/workspace/frames/f_'
bpy.ops.mesh.primitive_plane_add(size=20)
bpy.ops.mesh.primitive_cylinder_add(radius=1,depth=2.4,location=(0,0,1.2));t=bpy.context.object
m=bpy.data.materials.new('o');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.95,0.45,0.1,1);t.data.materials.append(m)
bpy.ops.object.light_add(type='SUN',location=(4,-4,8));bpy.context.object.data.energy=4
w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(0.5,0.65,0.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=0.6;s.world=w
bpy.ops.object.camera_add();c=bpy.context.object;s.camera=c
e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);e.location=(0,0,1.2)
k=c.constraints.new('TRACK_TO');k.target=e
for f in range(1,73):
 a=f/72*math.pi;c.location=(7*math.cos(a),-7*math.sin(a)-2,3.5);c.keyframe_insert('location',frame=f)
