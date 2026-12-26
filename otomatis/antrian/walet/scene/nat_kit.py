def nat(f, loc, rot=0.0, s=1.0, tilt=0.0):
    if f not in _tpl:
        if os.path.exists(NAT + f + '.gltf'):
            before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=NAT + f + '.gltf'); new = [o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
            _tpl[f] = [(o.data, o.matrix_world.copy()) for o in new if o.type == 'MESH']
            for o in new: bpy.data.objects.remove(o)
        else:
            h, r_ = (3.2, 1.6) if 'Tree' in f else (0.5, 0.6) if 'Bush' in f else (.12, .3) if 'Rock' in f else (.12, .10)
            me = bpy.data.meshes.new('cad_' + f); bm = bmesh.new()
            for i in range(5): bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r_ * .6, matrix=Matrix.Translation((r_ * .5 * math.cos(i * 1.3), r_ * .5 * math.sin(i * 1.3), h + r_ * .3 * math.sin(i * 2))))
            if 'Tree' in f: bmesh.ops.create_cone(bm, segments=8, radius1=.2, radius2=.14, depth=h, matrix=Matrix.Translation((0, 0, h / 2)))
            bm.to_mesh(me); bm.free(); me.materials.append(M_leafg); _tpl[f] = [(me, Matrix.Identity(4))]
    M_ = Matrix.Translation(loc) @ Matrix.Rotation(rot, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Scale(s, 4); out = []
    for me, mw in _tpl[f]: o = bpy.data.objects.new('NAT_' + f, me); col.objects.link(o); o.matrix_world = M_ @ mw; out.append(o)
    return out
