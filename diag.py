import bpy
p=bpy.context.preferences.addons['cycles'].preferences
for t in ('CUDA','OPTIX'):
    try:
        p.compute_device_type=t
        p.get_devices()
        p.refresh_devices()
        print('DIAG',t,[(d.name,d.type) for d in p.devices])
    except Exception as e: print('DIAG',t,'ERR',e)
