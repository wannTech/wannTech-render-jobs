"""toy_scene.py - contoh 5 detik: Wann gaya mainan (muka tekstur 2D, badan halus ber-rig) di halaman rumah
dengan pohon/semak/rumput kartun (Quaternius Stylized Nature MegaKit, CC0).
  python3 toy_scene.py still OUT W H SPP t1 t2 ...      (Cycles, cek tampilan)
  python3 toy_scene.py anim  OUT W H SPP                 (semua frame, EEVEE kalau ada GPU)"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__))
A = os.environ.get('WJ_ASSETS', '/root/assets'); NAT = A + '/nature/glTF/'
FACE = HERE + '/face/'
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
MODE, OUT, W, H, SPP = args[0], args[1], int(args[2]), int(args[3]), int(args[4]); TIMES = [float(x) for x in args[5:]]
FPS = 30; DUR = 5.0
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = int(DUR * FPS)
R = math.radians
def fr(t): return t * FPS + 1

# ================================================================ helper
def link(o, m=None, parent=None):
    sc.collection.objects.link(o)
    if m is not None and o.data is not None and hasattr(o.data, 'materials'): o.data.materials.append(m)
    if parent is not None: o.parent = parent
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); e.empty_display_size = 0.05; link(e, parent=parent); e.location = loc; e.rotation_mode = 'XYZ'; return e
def mat(name, c, rough=0.55, sheen=0.0, sss=0.0, spec=0.4, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    for k, v in (('Sheen Weight', sheen), ('Subsurface Weight', sss), ('Specular IOR Level', spec), ('Coat Weight', coat)):
        if k in b.inputs: b.inputs[k].default_value = v
    if sss and 'Subsurface Radius' in b.inputs: b.inputs['Subsurface Radius'].default_value = (0.5, 0.2, 0.1); b.inputs['Subsurface Scale'].default_value = 0.03
    return m
def sphere(name, loc, r, m, sx=1, sy=1, sz=1, parent=None, seg=32, sub=1):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me), m, parent); o.location = loc; o.scale = (sx, sy, sz)
    if sub: o.modifiers.new('sub', 'SUBSURF').levels = sub
    return o
def key(o, path, t, value=None, ip='BEZIER', index=-1):
    if value is not None:
        if index >= 0: getattr(o, path)[index] = value
        else: setattr(o, path, value)
    o.keyframe_insert(data_path=path, frame=fr(t), index=index)
    ad = o.animation_data
    if ad and ad.action:
        try:
            for l in ad.action.layers:
                for st in l.strips:
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            for kp in fc.keyframe_points:
                                if abs(kp.co.x - fr(t)) < 0.01: kp.interpolation = ip
        except Exception:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points:
                    if abs(kp.co.x - fr(t)) < 0.01: kp.interpolation = ip
def _frame(t):
    t = Vector(t).normalized(); ref = Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((1, 0, 0))
    u = t.cross(ref).normalized(); v = t.cross(u).normalized(); return u, v
def loft(name, rings, mats, seg=20, cap0=True, cap1=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); Wt = []; cs = [Vector(r[0]) for r in rings]; vr = []
    for i, (c, rx, ry, mi, w) in enumerate(rings):
        u, v = _frame(cs[min(i + 1, len(cs) - 1)] - cs[max(i - 1, 0)]); ring = []
        for k in range(seg):
            a = 2 * math.pi * k / seg; ring.append(bm.verts.new(cs[i] + u * (rx * math.cos(a)) + v * (ry * math.sin(a)))); Wt.append(w)
        vr.append(ring)
    for i in range(len(vr) - 1):
        for k in range(seg):
            f = bm.faces.new((vr[i][k], vr[i][(k + 1) % seg], vr[i + 1][(k + 1) % seg], vr[i + 1][k])); f.material_index = rings[i][3]; f.smooth = True
    for end, ok in ((0, cap0), (-1, cap1)):
        if not ok: continue
        i = 0 if end == 0 else len(vr) - 1; j = 1 if end == 0 else len(vr) - 2
        d = (cs[i] - cs[j]).normalized(); p = bm.verts.new(cs[i] + d * min(rings[i][1], rings[i][2]) * 0.6); Wt.append(rings[i][4])
        for k in range(seg):
            a_, b_ = vr[i][k], vr[i][(k + 1) % seg]; f = bm.faces.new((a_, b_, p) if end == -1 else (b_, a_, p)); f.material_index = rings[i][3]; f.smooth = True
    bm.normal_update(); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me))
    for m in mats: me.materials.append(m)
    return o, Wt
def blend(z, z0, z1, a, b):
    s = min(1.0, max(0.0, (z - z0) / (z1 - z0))); s = s * s * (3 - 2 * s)
    return {a: 1 - s, b: s} if 0 < s < 1 else ({a: 1.0} if s <= 0 else {b: 1.0})

# ================================================================ Wann gaya mainan
SKIN = (0.74, 0.47, 0.31); HAIR = (0.018, 0.014, 0.012); SHIRT = (0.98, 0.62, 0.06); PANTS = (0.10, 0.17, 0.36)
SHOE = (0.95, 0.95, 0.93); ACC = (0.90, 0.36, 0.18)
HR = 0.25   # jari-jari kepala
def make_wann():
    mS = mat('kulit', SKIN, 0.48, sss=0.15, spec=0.35); mT = mat('kaos', SHIRT, 0.75, sheen=0.4); mP = mat('celana', PANTS, 0.8, sheen=0.3)
    mF = mat('sepatu', SHOE, 0.45, coat=0.2); mA = mat('aksen', ACC, 0.5); mH = mat('rambut', HAIR, 0.38, sheen=0.15, coat=0.1)
    J = {}
    root = empty('WANN'); J['root'] = root
    pel = empty('W_pelvis', (0, 0, 0.47), root); J['pelvis'] = pel
    sp = empty('W_spine', (0, 0, 0.03), pel); J['spine'] = sp
    nk = empty('W_neck', (0, 0, 0.36), sp); J['neck'] = nk
    for s, k in ((-1, 'L'), (1, 'R')):
        J['sh' + k] = empty('W_sh' + k, (s * 0.165, 0, 0.30), sp); J['el' + k] = empty('W_el' + k, (0, 0, -0.16), J['sh' + k])
        J['hand' + k] = empty('W_hand' + k, (0, 0, -0.15), J['el' + k])
        J['hip' + k] = empty('W_hip' + k, (s * 0.085, 0, -0.05), pel); J['kn' + k] = empty('W_kn' + k, (0, 0, -0.19), J['hip' + k])
        J['ft' + k] = empty('W_ft' + k, (0, 0, -0.19), J['kn' + k])
    bpy.context.view_layer.update()
    def P(j): return J[j].matrix_world.translation.copy()
    BONES = [('pelvis', 'pelvis', (0, 0, 0.1)), ('spine', 'spine', (0, 0, 0.2)), ('neck', 'neck', (0, 0, 0.1))]
    nxt = {}
    for k in 'LR':
        BONES += [('sh' + k, 'sh' + k, None), ('el' + k, 'el' + k, None), ('hip' + k, 'hip' + k, None), ('kn' + k, 'kn' + k, None)]
        nxt.update({'sh' + k: 'el' + k, 'el' + k: 'hand' + k, 'hip' + k: 'kn' + k, 'kn' + k: 'ft' + k})
    ad = bpy.data.armatures.new('W_rig'); arm = link(bpy.data.objects.new('W_rig', ad))
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT')
    for bn, jn, off in BONES:
        eb = ad.edit_bones.new(bn); eb.head = P(jn); eb.tail = P(nxt[jn]) if off is None else P(jn) + Vector(off)
    bpy.ops.object.mode_set(mode='OBJECT')
    for bn, jn, _ in BONES:
        c = arm.pose.bones[bn].constraints.new('CHILD_OF'); c.target = J[jn]; c.inverse_matrix = J[jn].matrix_world.inverted()
    arm.hide_render = True
    zp, zs, zn = P('pelvis').z, P('spine').z, P('neck').z
    def tw(z):
        if z < zs + 0.06: return blend(z, zp - 0.02, zs + 0.08, 'pelvis', 'spine')
        if z > zn - 0.03: return blend(z, zn - 0.03, zn + 0.04, 'spine', 'neck')
        return {'spine': 1.0}
    T = [(zp - 0.08, 0.10, 0.09, 1), (zp - 0.06, 0.155, 0.135, 1), (zp + 0.00, 0.172, 0.150, 1), (zp + 0.06, 0.170, 0.150, 1),
         (zp + 0.075, 0.176, 0.155, 0), (zp + 0.085, 0.184, 0.162, 0), (zp + 0.10, 0.176, 0.156, 0),
         (zp + 0.18, 0.178, 0.156, 0), (zp + 0.26, 0.170, 0.146, 0), (zp + 0.32, 0.150, 0.128, 0), (zn - 0.02, 0.10, 0.090, 0),
         (zn - 0.005, 0.060, 0.058, 2), (zn + 0.05, 0.058, 0.056, 2), (zn + 0.10, 0.056, 0.054, 2)]
    parts = [loft('W_torso', [((0, 0, r[0]), r[1], r[2], r[3], tw(r[0])) for r in T], [mT, mP, mS], seg=28)]
    for s, k in ((-1, 'L'), (1, 'R')):
        a0, a1, a2 = P('sh' + k), P('el' + k), P('hand' + k)
        L = lambda p0, p1, t: p0 + (p1 - p0) * t
        Ra = [(a0 + Vector((-s * 0.05, 0, -0.01)), 0.068, 0.066, 0, {'spine': 0.6, 'sh' + k: 0.4}), (a0, 0.072, 0.070, 0, {'spine': 0.2, 'sh' + k: 0.8}),
              (L(a0, a1, 0.40), 0.068, 0.066, 0, {'sh' + k: 1}), (L(a0, a1, 0.52), 0.071, 0.069, 0, {'sh' + k: 1}),
              (L(a0, a1, 0.54), 0.047, 0.045, 1, {'sh' + k: 1}), (L(a0, a1, 0.85), 0.045, 0.043, 1, {'sh' + k: 0.85, 'el' + k: 0.15}),
              (a1, 0.044, 0.042, 1, {'sh' + k: 0.5, 'el' + k: 0.5}), (L(a1, a2, 0.15), 0.043, 0.041, 1, {'sh' + k: 0.15, 'el' + k: 0.85}),
              (L(a1, a2, 0.9), 0.038, 0.036, 1, {'el' + k: 1})]
        parts.append(loft('W_arm' + k, Ra, [mT, mS], seg=18))
        h0, h1, h2 = P('hip' + k), P('kn' + k), P('ft' + k)
        Rl = [(h0 + Vector((-s * 0.02, 0, 0.08)), 0.090, 0.092, 0, {'pelvis': 1}), (h0, 0.088, 0.090, 0, {'pelvis': 0.5, 'hip' + k: 0.5}),
              (L(h0, h1, 0.5), 0.078, 0.080, 0, {'hip' + k: 1}), (L(h0, h1, 0.9), 0.072, 0.074, 0, {'hip' + k: 0.8, 'kn' + k: 0.2}),
              (h1, 0.071, 0.073, 0, {'hip' + k: 0.5, 'kn' + k: 0.5}), (L(h1, h2, 0.15), 0.070, 0.072, 0, {'hip' + k: 0.15, 'kn' + k: 0.85}),
              (L(h1, h2, 0.75), 0.070, 0.072, 0, {'kn' + k: 1}), (L(h1, h2, 0.85), 0.074, 0.076, 0, {'kn' + k: 1})]
        parts.append(loft('W_leg' + k, Rl, [mP], seg=18, cap1=False))
    for o, w in parts:
        for bn in {b for d in w for b in d}: o.vertex_groups.new(name=bn)
        for i, d in enumerate(w):
            tot = sum(d.values())
            for bn, v in d.items(): o.vertex_groups[bn].add([i], v / tot, 'REPLACE')
        o.modifiers.new('rig', 'ARMATURE').object = arm; sb = o.modifiers.new('sub', 'SUBSURF'); sb.levels = 1; sb.render_levels = 2
    for s, k in ((-1, 'L'), (1, 'R')):
        hn = J['hand' + k]
        sphere('W_palm' + k, (0, -0.005, -0.045), 0.055, mS, sx=0.62, sy=0.95, sz=0.92, parent=hn)
        th = sphere('W_thumb' + k, (-s * 0.012, -0.045, -0.035), 0.022, mS, sx=0.8, sy=0.8, sz=1.5, parent=hn); th.rotation_euler = (R(-40), 0, 0)
        ft = J['ft' + k]
        sphere('W_shoe' + k, (0, -0.055, 0.015), 0.1, mF, sx=0.82, sy=1.35, sz=0.62, parent=ft)
        sphere('W_sole' + k, (0, -0.055, -0.035), 0.1, mA, sx=0.86, sy=1.40, sz=0.18, parent=ft, sub=1)
    # kepala
    hd = empty('W_head', (0, 0, 0.21), J['neck']); J['head'] = hd
    sphere('W_skull', (0, 0, 0), HR, mS, sx=1.0, sy=0.94, sz=0.96, parent=hd, seg=48)
    for s in (-1, 1): sphere(f'W_ear{s}', (s * HR * 0.98, 0.01, -0.01), 0.055, mS, sx=0.45, sy=0.8, sz=1.0, parent=hd)
    sphere('W_nose', (0, -HR * 0.93, -0.035), 0.030, mS, sx=1.2, sy=0.8, sz=0.85, parent=hd)
    # muka: kulit tipis di depan kepala dengan tekstur 2D (lapisan mata, mulut, pipi)
    F = {'head': hd}
    for layer, r_, names in (('pipi', 1.004, ['pipi']), ('mata', 1.008, ['mata_buka', 'mata_merem', 'mata_senang', 'mata_kaget', 'mata_kiri']),
                             ('mulut', 1.008, ['mulut_senyum', 'mulut_buka', 'mulut_lebar', 'mulut_o', 'mulut_datar'])):
        F[layer] = face_shell('W_face_' + layer, hd, r_, names)
    # rambut: tudung + gumpalan halus (ikal pendek, gaya clay)
    cap = sphere('W_hair', (0, 0.012, 0.014), HR * 1.05, mH, sx=1.0, sy=0.96, sz=0.97, parent=hd, seg=48)
    bm = bmesh.new(); bm.from_mesh(cap.data)
    def thr(v):
        yy = v.co.y / (HR * 1.05); t_ = -yy * (0.10 if yy < 0 else 0.13)
        if abs(v.co.x) > HR * 0.80 and yy > -0.5: t_ = max(t_, 0.05)
        return t_
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < thr(v)], context='VERTS'); bm.to_mesh(cap.data); bm.free()
    so = cap.modifiers.new('sol', 'SOLIDIFY'); so.thickness = 0.012
    while cap.modifiers[0].name != 'sol':
        bpy.context.view_layer.objects.active = cap; bpy.ops.object.modifier_move_up(modifier='sol')
    random.seed(5)
    for i in range(26):
        th_ = random.uniform(0, 2 * math.pi); ph = random.uniform(0.0, 1.05)
        d = Vector((math.sin(ph) * math.cos(th_), math.sin(ph) * math.sin(th_) * 0.96, math.cos(ph) * 0.97))
        if d.y < -0.40 and d.z < 0.62: continue
        o = sphere(f'W_curl{i:02d}', tuple(d * HR * 1.02 + Vector((0, 0.012, 0.014))), random.uniform(0.075, 0.095), mH, sx=1.0, sy=1.0, sz=0.45, parent=hd, seg=20)
        o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for i, xu in enumerate((-0.15, -0.075, 0.0, 0.075, 0.15)):
        z_ = HR * 0.70 - abs(xu) * 0.35; y_ = -math.sqrt(max(0.0, (HR * 1.04) ** 2 - xu ** 2 - z_ ** 2)) * 0.94 + 0.01
        sphere(f'W_fringe{i}', (xu, y_, z_), 0.085, mH, sx=1.0, sy=0.5, sz=0.6, parent=hd, seg=20).rotation_euler = (R(-25), R(xu * 80), 0)
    # tulisan dada (dicetak)
    cu = bpy.data.curves.new('W_txt', 'FONT'); cu.body = 'wann.jelasin'; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = 0.052; cu.extrude = 0.0008
    try: cu.font = bpy.data.fonts.load(HERE + '/Baloo2.ttf')
    except Exception: pass
    tx = link(bpy.data.objects.new('W_txt', cu), mat('tinta', (0.10, 0.14, 0.32), 0.8), J['spine']); tx.location = (0, -0.161, 0.21); tx.rotation_euler = (R(90), 0, 0)
    J['_rig'] = arm
    return J, F

def face_shell(name, hd, rscale, names):
    """kulit muka: setengah bola depan, UV proyeksi depan, material berlapis tekstur (dipilih dengan kunci CONSTANT)"""
    r = HR * rscale; span = HR * 0.66
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=r)
    for v in bm.verts: v.co.y *= 0.94; v.co.z *= 0.96
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > -r * 0.25], context='VERTS')
    uv = bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        f.smooth = True
        for l in f.loops: l[uv].uv = (0.5 + l.vert.co.x / (2 * span), 0.5 + l.vert.co.z / (2 * span))
    bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.45; tc = nt.nodes.new('ShaderNodeTexCoord')
    col = None; alp = None; vals = []
    for i, n in enumerate(names):
        im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(FACE + n + '.png'); im.extension = 'CLIP'; im.interpolation = 'Cubic'
        nt.links.new(tc.outputs['UV'], im.inputs['Vector'])
        if col is None: col, alp = im.outputs['Color'], im.outputs['Alpha']; vals.append(None); continue
        v = nt.nodes.new('ShaderNodeValue'); v.outputs[0].default_value = 0.0; vals.append(v)
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(v.outputs[0], mx.inputs['Factor']); nt.links.new(col, mx.inputs['A']); nt.links.new(im.outputs['Color'], mx.inputs['B'])
        ma = nt.nodes.new('ShaderNodeMix'); ma.data_type = 'FLOAT'; nt.links.new(v.outputs[0], ma.inputs['Factor']); nt.links.new(alp, ma.inputs['A']); nt.links.new(im.outputs['Alpha'], ma.inputs['B'])
        col, alp = mx.outputs['Result'], ma.outputs['Result']
    nt.links.new(col, b.inputs['Base Color']); nt.links.new(alp, b.inputs['Alpha'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    o = link(bpy.data.objects.new(name, me), m, hd); o.visible_shadow = False
    sb = o.modifiers.new('sub', 'SUBSURF'); sb.levels = 1
    return dict(obj=o, mat=m, names=names, vals=vals)

def face_set(F, layer, t, name):
    L = F[layer]
    for n, v in zip(L['names'], L['vals']):
        if v is None: continue
        v.outputs[0].default_value = 1.0 if n == name else 0.0
        v.outputs[0].keyframe_insert('default_value', frame=fr(t))
    act = L['mat'].node_tree.animation_data.action
    try:
        for l in act.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    except Exception:
        for fc in act.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'

# ---------------- pose
POSES = {
    'diri':   dict(shL=(0, 12, 0), shR=(0, -12, 0), elL=(-10, 0, 0), elR=(-10, 0, 0)),
    'dadah1': dict(shL=(0, 12, 0), shR=(-10, -155, 0), elR=(-10, 0, 35), elL=(-10, 0, 0), spine=(0, -4, 0), neck=(0, 6, 0)),
    'dadah2': dict(shL=(0, 12, 0), shR=(-10, -155, 0), elR=(-10, 0, -15), elL=(-10, 0, 0), spine=(0, -4, 0), neck=(0, 6, 0)),
    'jelasin': dict(shL=(-35, 20, 0), shR=(-40, -20, 0), elL=(-75, 0, 30), elR=(-80, 0, -30), spine=(5, 0, 0)),
    'tunjuk': dict(shL=(0, 14, 0), shR=(-80, -40, 0), elR=(-5, 0, 0), elL=(-15, 0, 0), spine=(3, 0, 6), neck=(0, 0, 25)),
}
JN = ('spine', 'neck', 'shL', 'shR', 'elL', 'elR', 'hipL', 'hipR', 'knL', 'knR')
def pose(J, t, name, ip='BEZIER'):
    P_ = POSES[name]
    for j in JN: key(J[j], 'rotation_euler', t, tuple(R(v) for v in P_.get(j, (0, 0, 0))), ip)

# ================================================================ lingkungan
def imp(f, loc, rot=0.0, s=1.0):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=NAT + f + '.gltf')
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.parent is None: o.location = loc; o.rotation_euler = (0, 0, rot); o.scale = (s, s, s)
    return new
def ground():
    m = bpy.data.materials.new('rumput_tanah'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.8; nz.inputs['Detail'].default_value = 6
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.13, 0.30, 0.05, 1); cr.color_ramp.elements[1].color = (0.30, 0.48, 0.10, 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.9
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0)); g = bpy.context.object; g.data.materials.append(m)
    # jalan tanah setapak
    md = mat('tanah', (0.33, 0.22, 0.13), 0.95)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.9, 3, 0.004)); p = bpy.context.object; p.scale = (0.9, 14, 1); p.data.materials.append(md)
def fence(y=6.5, x0=-8, x1=8):
    mw = mat('bambu', (0.70, 0.56, 0.32), 0.6)
    n = int((x1 - x0) / 0.14)
    for i in range(n):
        h = 1.25 + 0.08 * math.sin(i * 1.7)
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.045, depth=h, location=(x0 + i * 0.14, y, h / 2)); c = bpy.context.object; c.data.materials.append(mw)
        bpy.ops.object.shade_smooth()
    for z in (0.35, 0.95):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.035, depth=x1 - x0, location=((x0 + x1) / 2, y - 0.06, z), rotation=(0, R(90), 0)); bpy.context.object.data.materials.append(mw)
def house():
    mw = mat('dinding', (0.93, 0.89, 0.80), 0.85); mr = mat('genteng', (0.70, 0.25, 0.16), 0.6); mk = mat('kusen', (0.45, 0.28, 0.16), 0.6)
    bpy.ops.mesh.primitive_cube_add(location=(-2.5, 10.5, 1.4)); h = bpy.context.object; h.scale = (3.5, 2.5, 1.4); h.data.materials.append(mw)
    bv = h.modifiers.new('bv', 'BEVEL'); bv.width = 0.05; bv.segments = 3
    bpy.ops.mesh.primitive_cylinder_add(vertices=4, radius=1, depth=7.6, location=(-2.5, 10.5, 3.4), rotation=(0, R(90), 0)); r = bpy.context.object
    r.scale = (0.75, 3.3, 1.0); r.rotation_euler = (R(45), R(90), 0); r.data.materials.append(mr)
    for x in (-4.3, -0.7):
        bpy.ops.mesh.primitive_cube_add(location=(x, 7.97, 1.5)); w = bpy.context.object; w.scale = (0.55, 0.04, 0.5); w.data.materials.append(mk)
        bpy.ops.mesh.primitive_cube_add(location=(x, 7.94, 1.5)); w = bpy.context.object; w.scale = (0.47, 0.03, 0.42); w.data.materials.append(mat('kaca', (0.25, 0.35, 0.40), 0.1))
    bpy.ops.mesh.primitive_cube_add(location=(-2.5, 7.97, 1.05)); d = bpy.context.object; d.scale = (0.5, 0.05, 1.05); d.data.materials.append(mk)

def environment():
    ground(); fence(); house()
    for f, loc, rot, s in (('CommonTree_3', (2.6, 3.2, 0), 0.3, 0.75), ('CommonTree_4', (1.7, 1.2, 0), 1.4, 0.42), ('CommonTree_1', (-3.4, 4.6, 0), 1.0, 0.8), ('CommonTree_5', (5.5, 8.5, 0), 2.2, 1.0),
                           ('CommonTree_2', (-7.5, 9.0, 0), 0.6, 1.1), ('Bush_Common_Flowers', (-1.5, 2.2, 0), 0.0, 0.55), ('Bush_Common', (1.6, 1.6, 0), 1.1, 0.5),
                           ('Bush_Common', (-3.0, 6.0, 0), 2.3, 0.7), ('Bush_Common_Flowers', (4.2, 6.0, 0), 0.8, 0.6), ('Rock_Medium_2', (2.0, 0.4, 0), 0.7, 0.35),
                           ('Plant_1', (-1.0, 0.9, 0), 0.3, 0.6), ('Fern_1', (1.3, 0.2, 0), 1.0, 0.5)):
        imp(f, loc, rot, s)
    random.seed(11)
    kinds = ('Grass_Common_Short', 'Grass_Common_Short', 'Grass_Wispy_Short', 'Clover_1', 'Clover_2', 'Flower_3_Group', 'Flower_4_Group')
    for i in range(170):
        x, y = random.uniform(-5, 6), random.uniform(-1.2, 7.5)
        if abs(x) < 0.45 and abs(y) < 0.5: continue
        if 0.4 < x < 1.4: continue
        imp(random.choice(kinds), (x, y, 0), random.uniform(0, 6.28), random.uniform(0.25, 0.42))

# ================================================================ adegan
environment()
J, F = make_wann()
J['root'].location = (0, 0.3, 0); J['root'].rotation_euler = (0, 0, R(-10))
# animasi 5 detik: dadah + ngomong, kedip, lalu nunjuk ke pohon sambil nengok, senyum
pose(J, 0.0, 'diri'); pose(J, 0.35, 'dadah1'); pose(J, 0.65, 'dadah2'); pose(J, 0.95, 'dadah1'); pose(J, 1.25, 'dadah2'); pose(J, 1.6, 'jelasin')
pose(J, 2.6, 'jelasin'); pose(J, 3.0, 'tunjuk'); pose(J, 4.2, 'tunjuk'); pose(J, 4.7, 'diri')
for t, s in ((0.0, 1.0), (0.18, 0.96), (0.35, 1.03), (0.5, 1.0)):      # hentakan kecil (squash) waktu mulai dadah
    key(J['spine'], 'scale', t, (2 - s, 2 - s, s))
for t0 in (0.0, 0.8, 1.6, 2.4, 3.2, 4.0):                                 # napas/ayun badan
    key(J['pelvis'], 'location', t0, (0, 0, 0.47)); key(J['pelvis'], 'location', t0 + 0.4, (0, 0, 0.462))
key(F['head'], 'rotation_euler', 0.0, (0, 0, 0)); key(F['head'], 'rotation_euler', 1.4, (R(4), R(-6), 0)); key(F['head'], 'rotation_euler', 2.6, (R(-3), R(5), 0))
key(F['head'], 'rotation_euler', 3.2, (0, 0, R(30))); key(F['head'], 'rotation_euler', 4.2, (0, 0, R(28))); key(F['head'], 'rotation_euler', 4.7, (R(3), R(-4), 0))
face_set(F, 'mata', 0.0, 'mata_buka'); face_set(F, 'mulut', 0.0, 'mulut_senyum')
face_set(F, 'mata', 0.35, 'mata_senang')
talk = [(0.4, 'mulut_lebar'), (0.55, 'mulut_buka'), (0.7, 'mulut_lebar'), (0.85, 'mulut_senyum'), (1.65, 'mulut_buka'), (1.8, 'mulut_o'), (1.95, 'mulut_buka'),
        (2.1, 'mulut_senyum'), (2.2, 'mulut_buka'), (2.35, 'mulut_lebar'), (2.5, 'mulut_buka'), (2.65, 'mulut_senyum'), (3.05, 'mulut_o'), (3.25, 'mulut_buka'),
        (3.4, 'mulut_lebar'), (3.6, 'mulut_buka'), (3.75, 'mulut_senyum')]
for t, n in talk: face_set(F, 'mulut', t, n)
face_set(F, 'mata', 1.2, 'mata_buka'); face_set(F, 'mata', 2.0, 'mata_merem'); face_set(F, 'mata', 2.1, 'mata_buka')
face_set(F, 'mata', 3.0, 'mata_kiri'); face_set(F, 'mata', 4.0, 'mata_merem'); face_set(F, 'mata', 4.1, 'mata_buka')
face_set(F, 'mata', 4.5, 'mata_senang'); face_set(F, 'mulut', 4.5, 'mulut_lebar')

# ================================================================ cahaya, kamera, render
w = bpy.data.worlds.new('langit'); sc.world = w; w.use_nodes = True; nt = w.node_tree
gr = nt.nodes.new('ShaderNodeTexGradient'); mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord'); cr = nt.nodes.new('ShaderNodeValToRGB')
mp.inputs['Rotation'].default_value = (0, R(-90), 0); nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
cr.color_ramp.elements[0].color = (0.75, 0.86, 0.95, 1); cr.color_ramp.elements[1].color = (0.25, 0.50, 0.90, 1)
nt.links.new(gr.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = 0.7
sun = link(bpy.data.objects.new('matahari', bpy.data.lights.new('matahari', 'SUN'))); sun.data.energy = 3.0; sun.data.angle = R(3); sun.data.color = (1.0, 0.94, 0.84)
sun.rotation_euler = (R(52), 0, R(-38))
fill = link(bpy.data.objects.new('isi', bpy.data.lights.new('isi', 'AREA'))); fill.data.energy = 60; fill.data.size = 3; fill.location = (-1.5, -3, 2.2)
fill.rotation_euler = (R(65), 0, R(-25)); fill.data.color = (0.85, 0.92, 1.0)
cam = link(bpy.data.objects.new('kamera', bpy.data.cameras.new('kamera'))); sc.camera = cam; cam.data.lens = 35
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4.0
def look(c, t): c = Vector(c); d = Vector(t) - c; return c, d.to_track_quat('-Z', 'Y').to_euler(), d.length
SHOTS = [(0.0, (0.55, -2.4, 1.05), (0.05, 0.3, 0.92)), (2.55, (0.40, -1.95, 1.02), (0.05, 0.3, 0.95)),   # medium, dorong pelan
         (2.6, (-0.35, -1.95, 1.05), (0.85, 0.7, 1.05)), (5.0, (-0.30, -1.75, 1.05), (0.85, 0.7, 1.05))]      # cut: dari samping ke arah pohon
for i in range(0, len(SHOTS), 2):
    (t0, c0, g0), (t1, c1, g1) = SHOTS[i], SHOTS[i + 1]
    for t, c, g in ((t0, c0, g0), (t1, c1, g1)):
        loc, rot, dist = look(c, g); key(cam, 'location', t, loc, 'BEZIER' if t == t0 else 'CONSTANT'); key(cam, 'rotation_euler', t, rot, 'BEZIER' if t == t0 else 'CONSTANT')
        cam.data.dof.focus_distance = dist; cam.data.dof.keyframe_insert('focus_distance', frame=fr(t))
    for o in (cam,):
        pass
sc.render.resolution_x = W; sc.render.resolution_y = H
sc.view_settings.view_transform = 'Standard'
try: sc.view_settings.look = 'Medium High Contrast'
except Exception as ex: print('look', ex)
sc.view_settings.exposure = -0.35
gpu = MODE == 'anim' and os.environ.get('WJ_GPU') == '1'
if gpu:
    sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE_NEXT'
    e = sc.eevee; e.taa_render_samples = SPP
    for k, v in (('use_raytracing', True), ('use_shadows', True), ('shadow_ray_count', 2), ('shadow_step_count', 8), ('use_gtao', True)):
        try: setattr(e, k, v)
        except Exception: pass
    try: sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.4
    except Exception: pass
else:
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
    if os.environ.get('WJ_GPU') == '1':
        try:
            pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
            for d in pr.devices: d.use = True
            sc.cycles.device = 'GPU'
        except Exception as ex: print('gpu', ex)
os.makedirs(OUT, exist_ok=True)
if MODE == 'still':
    for t in TIMES:
        sc.frame_set(int(round(fr(t)))); sc.render.filepath = f'{OUT}/t_{int(t * 100):04d}.png'; bpy.ops.render.render(write_still=True)
else:
    sc.render.filepath = OUT + '/f_'; sc.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(animation=True)
