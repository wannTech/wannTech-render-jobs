# wj_extras.py - tambahan khas wann.jelasin untuk kit Blender (dipanggil setelah explainer_kit.py + scene_extras.py).
# Isi: tokoh tetap "Wann" (berengsel, bisa berpose), alat (cangkul, sekop, ember, baskom), lokasi nyata (tanah, rumah,
# pagar bambu, pohon pisang), bayangan daun (gobo), kamera dengan ruang tajam, bahan bertekstur.
# Konvensi kit: meter, Z ke atas, bidang belah y = 0, kamera melihat ke +Y, tokoh menghadap -Y (ke kamera).
import math, bpy, bmesh
from mathutils import Vector

# ---------------------------------------------------------------- bahan bertekstur
def tex_mat(name, c1, c2=None, rough=0.6, scale=6.0, bump=0.2, kind='noise', metal=0.0, spec=0.4):
    """bahan dua warna dengan tekstur prosedural + bump (kind: noise | wave | voronoi | brick)"""
    c2 = c2 or tuple(v * 0.75 for v in c1)
    m = new_mat(name, c1, rough, spec=spec); N = m.node_tree.nodes; L = m.node_tree.links; b = bsdf_of(m)
    b.inputs['Metallic'].default_value = metal
    tc = N.new('ShaderNodeTexCoord')
    if kind == 'wave':
        tx = N.new('ShaderNodeTexWave'); tx.inputs['Scale'].default_value = scale; tx.inputs['Distortion'].default_value = 5.0; o = tx.outputs[0]
    elif kind == 'voronoi':
        tx = N.new('ShaderNodeTexVoronoi'); tx.inputs['Scale'].default_value = scale; o = tx.outputs['Distance']
    elif kind == 'brick':
        tx = N.new('ShaderNodeTexBrick'); tx.inputs['Scale'].default_value = scale; tx.inputs['Mortar Size'].default_value = 0.015; o = tx.outputs['Fac']
    else:
        tx = N.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = scale; tx.inputs['Detail'].default_value = 8.0; o = tx.outputs[0]
    L.new(tc.outputs['Object'], tx.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (*c2, 1); ramp.color_ramp.elements[1].color = (*c1, 1)
    ramp.color_ramp.elements[0].position = 0.3; ramp.color_ramp.elements[1].position = 0.7
    L.new(o, ramp.inputs[0]); L.new(ramp.outputs[0], b.inputs['Base Color'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02
    L.new(o, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    return m

M_dirt = tex_mat('wj_dirt', (0.66, 0.42, 0.24), (0.48, 0.30, 0.17), 0.95, 3.0, 0.35)
M_plaster = tex_mat('wj_plaster', (0.86, 0.80, 0.66), (0.72, 0.66, 0.52), 0.9, 2.0, 0.15)
M_roof = tex_mat('wj_roof', (0.62, 0.25, 0.16), (0.45, 0.17, 0.11), 0.75, 6.0, 0.4, 'brick')
M_bamboo = tex_mat('wj_bamboo', (0.80, 0.68, 0.42), (0.62, 0.50, 0.28), 0.6, 12.0, 0.15, 'wave')
M_leafg = tex_mat('wj_leaf', (0.22, 0.48, 0.16), (0.14, 0.32, 0.10), 0.6, 4.0, 0.1)
M_wood2 = tex_mat('wj_wood', (0.55, 0.38, 0.22), (0.38, 0.25, 0.14), 0.7, 9.0, 0.25, 'wave')
M_metal = tex_mat('wj_metal', (0.62, 0.64, 0.66), (0.45, 0.46, 0.48), 0.35, 14.0, 0.1, metal=0.9)
M_plasticB = new_mat('wj_plastic_blue', (0.08, 0.42, 0.85), 0.3, spec=0.5)
M_glassD = new_mat('wj_window', (0.06, 0.09, 0.12), 0.08, spec=0.8)

# ---------------------------------------------------------------- bentuk halus
def _bevel(o, w=0.02, seg=3):
    md = o.modifiers.new('bevel', 'BEVEL'); md.width = w; md.segments = seg; md.limit_method = 'ANGLE'
    for p in o.data.polygons: p.use_smooth = True
    return o

def rbox(name, size, center, m, parent=None, bevel=0.03):
    """kotak bertepi bulat: size (sx, sy, sz), center relatif parent"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me), m, parent); o.location = center
    return _bevel(o, min(bevel, min(size) * 0.45))

def capsule_mesh(name, r, length, m, parent=None, r2=None, seg=14):
    """kapsul menggantung ke -Z dari titik asal (untuk anggota tubuh): panjang `length`, jari-jari r (atas) .. r2 (bawah)"""
    r2 = r if r2 is None else r2
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for i in range(seg // 2 + 1):                                  # setengah bola atas
        a = math.pi / 2 * (1 - i / (seg // 2)); rings.append((r * math.cos(a), r * math.sin(a)))
    for i in range(seg // 2 + 1):                                  # setengah bola bawah
        a = -math.pi / 2 * i / (seg // 2); rings.append((r2 * math.cos(a), -length + r2 * math.sin(a)))
    vs = []
    for rad, z in rings:
        vs.append([bm.verts.new((rad * math.cos(2 * math.pi * k / seg), rad * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for a, b in zip(vs, vs[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, parent)

def joint(name, loc, parent):
    e = empty(name, loc, parent); e.rotation_mode = 'XYZ'; return e

# ---------------------------------------------------------------- tokoh tetap "Wann"
# IDENTITAS TETAP di semua video: wajah, kulit sawo matang, rambut hitam pendek, badan ± 1,72 m. Jangan diubah.
# PAKAIAN/GAYA menyesuaikan topik: pilih OUTFITS[...] atau buat dict sendiri (kaos, celana, sepatu, topi, rompi/celemek).
HOST_ID = dict(skin=(0.70, 0.46, 0.32), hair=(0.06, 0.05, 0.05))
OUTFITS = {
    'harian':  dict(shirt=(0.06, 0.55, 0.52), pants=(0.48, 0.42, 0.30), shoe=(0.92, 0.92, 0.90), hat='bucket', hat_c=(0.90, 0.84, 0.70)),
    'proyek':  dict(shirt=(0.20, 0.30, 0.45), pants=(0.22, 0.24, 0.30), shoe=(0.30, 0.22, 0.14), hat='helm', hat_c=(1.0, 0.78, 0.06), vest=(1.0, 0.42, 0.05)),
    'dapur':   dict(shirt=(0.85, 0.30, 0.25), pants=(0.20, 0.22, 0.28), shoe=(0.15, 0.15, 0.16), hat=None, apron=(0.95, 0.95, 0.92)),
    'pelaut':  dict(shirt=(0.92, 0.93, 0.95), pants=(0.10, 0.16, 0.30), shoe=(0.10, 0.10, 0.11), hat='cap', hat_c=(0.10, 0.16, 0.30)),
    'petani':  dict(shirt=(0.55, 0.62, 0.40), pants=(0.30, 0.27, 0.22), shoe=(0.25, 0.20, 0.15), hat='caping', hat_c=(0.82, 0.70, 0.45)),
    'teknisi': dict(shirt=(0.16, 0.36, 0.62), pants=(0.16, 0.30, 0.55), shoe=(0.12, 0.12, 0.13), hat='cap', hat_c=(0.95, 0.55, 0.10)),
    'rumah':   dict(shirt=(0.93, 0.65, 0.20), pants=(0.25, 0.28, 0.35), shoe=(0.30, 0.30, 0.32), hat=None),
}

def make_host(name, loc, heading=0.0, outfit='harian', look=None):
    """tokoh berengsel. outfit = nama di OUTFITS atau dict. Kembali: dict sendi
    (root, pelvis, spine, neck, shL, shR, elL, elR, hipL, hipR, knL, knR, handL, handR, ftL, ftR)"""
    of = dict(OUTFITS[outfit] if isinstance(outfit, str) else outfit, **(look or {}))
    lk = dict(HOST_ID, **of)
    mS = new_mat(name + '_skin', lk['skin'], 0.55); mT = tex_mat(name + '_shirt', lk['shirt'], None, 0.85, 40, 0.05)
    mP = tex_mat(name + '_pants', lk['pants'], None, 0.9, 40, 0.06); mF = new_mat(name + '_shoe', lk['shoe'], 0.5)
    mH = tex_mat(name + '_hat', lk.get('hat_c', (0.9, 0.84, 0.7)), None, 0.6, 30, 0.08); mK = new_mat(name + '_dark', lk['hair'], 0.4)
    J = {}
    root = empty(name, loc); root.rotation_euler = (0, 0, math.radians(heading)); J['root'] = root
    pel = joint(name + '_pelvis', (0, 0, 0.95), root); J['pelvis'] = pel
    rbox(name + '_hips', (0.34, 0.21, 0.16), (0, 0, -0.02), mP, pel, 0.06)
    sp = joint(name + '_spine', (0, 0, 0.04), pel); J['spine'] = sp
    rbox(name + '_torso', (0.38, 0.23, 0.50), (0, 0, 0.26), mT, sp, 0.09)
    nk = joint(name + '_neck', (0, 0, 0.52), sp); J['neck'] = nk
    capsule_mesh(name + '_neckm', 0.055, 0.06, mS, nk).location = (0, 0, 0.07)
    hd = sphere(name + '_head', (0, 0, 0.19), 0.115, mS, sx=0.95, sy=1.0, sz=1.12, seg=24, parent=nk)
    sphere(name + '_nose', (0, -0.11, 0.17), 0.022, mS, seg=10, parent=nk)
    for sx in (-0.042, 0.042):
        sphere(name + '_eye', (sx, -0.102, 0.21), 0.013, mK, seg=8, parent=nk)
        sphere(name + '_ear', (sx * 2.65, 0.0, 0.19), 0.026, mS, sx=0.5, seg=8, parent=nk)
    sphere(name + '_hair', (0, 0.015, 0.235), 0.112, mK, sx=0.97, sy=1.0, sz=0.85, seg=18, parent=nk)
    hat = lk.get('hat')
    if hat == 'bucket':
        cyl(name + '_hatcrown', (0, 0, 0.27), 0.118, 0.11, mH, seg=24, r2=0.10, parent=nk, smooth=True)
        cyl(name + '_hatbrim', (0, 0, 0.27), 0.19, 0.018, mH, seg=28, parent=nk, smooth=True)
    elif hat == 'helm':
        sphere(name + '_helm', (0, 0, 0.25), 0.135, mH, sz=0.85, seg=22, parent=nk); cyl(name + '_helmbrim', (0, -0.03, 0.245), 0.16, 0.015, mH, seg=26, parent=nk)
    elif hat == 'cap':
        sphere(name + '_cap', (0, 0.01, 0.255), 0.122, mH, sz=0.7, seg=20, parent=nk); box(name + '_visor', -0.08, 0.08, -0.22, -0.08, 0.255, 0.27, mH, parent=nk)
    elif hat == 'caping':
        cyl(name + '_caping', (0, 0, 0.26), 0.30, 0.14, mH, seg=28, r2=0.02, parent=nk, smooth=True)
    if lk.get('vest'):
        rbox(name + '_vest', (0.40, 0.25, 0.36), (0, 0, 0.30), tex_mat(name + '_vestm', lk['vest'], None, 0.7, 30, 0.05), sp, 0.08)
    if lk.get('apron'):
        rbox(name + '_apron', (0.32, 0.03, 0.62), (0, -0.125, 0.10), new_mat(name + '_apronm', lk['apron'], 0.8), sp, 0.01)
    for s, k in ((-1, 'L'), (1, 'R')):
        sh = joint(name + '_sh' + k, (s * 0.225, 0, 0.46), sp); J['sh' + k] = sh
        sphere(name + '_shm' + k, (0, 0, 0), 0.075, mT, seg=14, parent=sh)
        capsule_mesh(name + '_uarm' + k, 0.058, 0.27, mT if True else mS, sh, r2=0.05)
        el = joint(name + '_el' + k, (0, 0, -0.29), sh); J['el' + k] = el
        capsule_mesh(name + '_farm' + k, 0.047, 0.22, mS, el, r2=0.04)
        hn = joint(name + '_hand' + k, (0, 0, -0.27), el); J['hand' + k] = hn
        sphere(name + '_handm' + k, (0, -0.01, -0.03), 0.052, mS, sx=0.8, sy=1.0, sz=1.25, seg=12, parent=hn)
        hp = joint(name + '_hip' + k, (s * 0.095, 0, -0.06), pel); J['hip' + k] = hp
        capsule_mesh(name + '_thigh' + k, 0.082, 0.40, mP, hp, r2=0.065)
        kn = joint(name + '_kn' + k, (0, 0, -0.42), hp); J['kn' + k] = kn
        capsule_mesh(name + '_shin' + k, 0.062, 0.38, mP, kn, r2=0.05)
        ft = joint(name + '_ft' + k, (0, 0, -0.42), kn); J['ft' + k] = ft
        rbox(name + '_shoe' + k, (0.11, 0.25, 0.09), (0, -0.05, -0.02), mF, ft, 0.04)
    return J

# pose: derajat per sendi. Konvensi: lengan/kaki (menggantung): x NEGATIF = ke depan (ke kamera); spine/neck: x POSITIF = membungkuk ke depan.
# abduksi lengan: shL y +, shR y - (keluar ke samping). Siku/lutut: elX x negatif = menekuk ke depan; knX x positif = menekuk ke belakang.
POSES = {
    'diri':     dict(shL=(0, 8, 0), shR=(0, -8, 0), elL=(-8, 0, 0), elR=(-8, 0, 0)),
    'lambai':   dict(shL=(0, 8, 0), shR=(-20, -150, 0), elR=(-35, 0, 0), elL=(-8, 0, 0), neck=(0, 0, 6)),
    'tunjuk':   dict(shR=(-85, -10, 0), elR=(-5, 0, 0), shL=(0, 8, 0), spine=(4, 0, 0)),
    'pikir':    dict(shR=(-35, -5, 0), elR=(-125, 0, 0), shL=(-20, 10, 0), elL=(-80, 0, 0), neck=(8, 8, 0)),
    'bawa':     dict(shL=(-55, 10, 0), shR=(-55, -10, 0), elL=(-45, 0, 0), elR=(-45, 0, 0), spine=(-4, 0, 0)),
    'cangkul_a': dict(spine=(10, 0, 0), shL=(-150, 10, 0), shR=(-140, -10, 0), elL=(-20, 0, 0), elR=(-25, 0, 0), hipL=(-12, 0, 0), knL=(18, 0, 0), hipR=(6, 0, 0)),
    'cangkul_b': dict(spine=(38, 0, 0), shL=(-60, 6, 0), shR=(-50, -6, 0), elL=(-15, 0, 0), elR=(-20, 0, 0), hipL=(-25, 0, 0), knL=(30, 0, 0), hipR=(-10, 0, 0), knR=(15, 0, 0), pelvis_z=-0.06),
    'jongkok':  dict(spine=(28, 0, 0), hipL=(-110, 0, 0), hipR=(-110, 0, 0), knL=(135, 0, 0), knR=(135, 0, 0), shL=(-45, 8, 0), shR=(-45, -8, 0), elL=(-40, 0, 0), elR=(-40, 0, 0), pelvis_z=-0.5),
    'duduk':    dict(hipL=(-90, 0, 0), hipR=(-90, 0, 0), knL=(90, 0, 0), knR=(90, 0, 0), shL=(-20, 8, 0), shR=(-20, -8, 0), elL=(-50, 0, 0), elR=(-50, 0, 0), pelvis_z=-0.47),
    'kaget':    dict(shL=(-40, 70, 0), shR=(-40, -70, 0), elL=(-60, 0, 0), elR=(-60, 0, 0), spine=(-8, 0, 0), neck=(-10, 0, 0)),
}
_JOINTS = ('spine', 'neck', 'shL', 'shR', 'elL', 'elR', 'hipL', 'hipR', 'knL', 'knR')

def pose(J, t, name, ease='EASE_IN_OUT'):
    """kunci pose `name` (atau dict) di detik t, untuk semua sendi (yang tidak disebut = 0)"""
    P = POSES[name] if isinstance(name, str) else name
    for j in _JOINTS:
        d = P.get(j, (0, 0, 0)); key(J[j], 'rotation_euler', t, tuple(math.radians(v) for v in d), ip='SINE', ease=ease)
    key(J['pelvis'], 'location', t, (0, 0, 0.95 + P.get('pelvis_z', 0.0)), ip='SINE', ease=ease)

def cycle(J, t0, t1, a, b, period=0.9):
    """ulang pose a <-> b (mencangkul, menumbuk, mendayung) dari t0 sampai t1, berakhir di a"""
    t, k = t0, 0
    while t < t1:
        pose(J, t, a if k % 2 == 0 else b); t += period / 2; k += 1
    pose(J, t1, a)

def walk(J, stops, step=0.55):
    """jalan lewat titik-titik [(t, (x, y)), ...]: root bergerak linear, kaki & lengan berayun, badan menghadap arah jalan"""
    root = J['root']
    for (t0, p0), (t1, p1) in zip(stops, stops[1:]):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; head = math.atan2(dx, -dy)
        key(root, 'rotation_euler', t0, (0, 0, head), ip='SINE')
        key(root, 'location', t0, (p0[0], p0[1], root.location.z), ip='LINEAR'); key(root, 'location', t1, (p1[0], p1[1], root.location.z), ip='LINEAR')
        n = max(1, int((t1 - t0) / (step / 2)));
        for i in range(n + 1):
            s = (1 if i % 2 else -1) * (0 if i in (0, n) else 1)
            pose(J, t0 + (t1 - t0) * i / n, dict(hipL=(-25 * s, 0, 0), hipR=(25 * s, 0, 0), knL=(20 * max(s, 0), 0, 0), knR=(20 * max(-s, 0), 0, 0),
                                                 shL=(22 * s, 8, 0), shR=(-22 * s, -8, 0), elL=(-15, 0, 0), elR=(-15, 0, 0)))

def hold(obj, J, hand='R', offset=(0, 0, -0.06), rot=(0, 0, 0)):
    """tempelkan benda ke tangan (parent ke sendi tangan)"""
    obj.parent = J['hand' + hand]; obj.location = offset; obj.rotation_euler = tuple(math.radians(v) for v in rot); return obj

# ---------------------------------------------------------------- alat
def cangkul(name='TOOL_cangkul'):
    root = empty(name)
    cyl(name + '_gagang', (0, 0, -0.55), 0.022, 1.1, M_wood2, seg=10, parent=root)
    box(name + '_mata', -0.11, 0.11, -0.30, 0.0, -0.60, -0.58, M_metal, parent=root)
    return root
def sekop(name='TOOL_sekop'):
    root = empty(name)
    cyl(name + '_gagang', (0, 0, -0.75), 0.02, 0.95, M_wood2, seg=10, parent=root)
    box(name + '_mata', -0.12, 0.12, -0.01, 0.01, -1.05, -0.75, M_metal, parent=root)
    return root
def ember(name, loc, m=None, r=0.16, h=0.3):
    root = empty(name, loc); mm = m or M_plasticB
    cyl(name + '_body', (0, 0, 0), r * 0.85, h, mm, seg=24, r2=r, parent=root, smooth=True)
    return root
def baskom(name, loc, m=None, r=0.45):
    root = empty(name, loc); mm = m or M_plasticB
    cyl(name + '_body', (0, 0, 0), r * 0.7, r * 0.35, mm, seg=28, r2=r, parent=root, smooth=True)
    return root

# ---------------------------------------------------------------- lokasi nyata
def ground(name='ENV_ground', size=120, m=None, z=0.0):
    return box(name, -size, size, -4, size, z - 0.3, z, m or M_dirt)

def house(name, x, y, w=6.0, d=5.0, h=2.9, wall=None, roof=None, door=True):
    """rumah kampung: dinding plester, genteng, pintu, dua jendela. (x, y) = pojok kiri depan, menghadap -Y"""
    mw = wall or M_plaster; mr = roof or M_roof
    box(name + '_wall', x, x + w, y, y + d, 0, h, mw)
    prism_yz(name + '_roof', [(y - 0.6, h), (y + d / 2, h + 1.6), (y + d + 0.6, h)], x - 0.5, x + w + 0.5, mr)
    if door: box(name + '_door', x + w * 0.42, x + w * 0.58, y - 0.03, y, 0, 2.0, M_wood2)
    for fx in (0.15, 0.68):
        box(name + '_win', x + w * fx, x + w * (fx + 0.17), y - 0.03, y, 1.0, 1.8, M_glassD)
        box(name + '_sill', x + w * fx - 0.05, x + w * (fx + 0.17) + 0.05, y - 0.08, y, 0.95, 1.0, M_wood2)

def bamboo_fence(name, x0, x1, y, h=1.6, gap=0.13):
    n = int((x1 - x0) / gap)
    for i in range(n):
        cyl(name, (x0 + i * gap, y, 0), 0.05, h * (0.95 + 0.08 * math.sin(i * 7.3)), M_bamboo, seg=8)
    for z in (0.45, h - 0.3): box(name + '_rail', x0, x1, y - 0.07, y - 0.03, z, z + 0.06, M_bamboo)

def banana(x, y, h=3.0, n=7):
    cyl('ENV_banana_trunk', (x, y, 0), 0.12, h, M_bamboo, seg=10)
    for k in range(n):
        a = 2 * math.pi * k / n; L_ = 1.6
        leaf = rbox('ENV_banana_leaf', (0.45, L_, 0.02), (0, -L_ / 2, 0), M_leafg, None, 0.01)
        piv = empty('ENV_banana_piv', (x, y, h)); leaf.parent = piv
        piv.rotation_euler = (math.radians(-35 - 10 * (k % 2)), 0, a)

def gobo(z=5.0, size=40.0, center=(0, 8), density=0.7, cover=0.45):
    """bayangan daun: bidang tak terlihat kamera di atas set, berlubang-lubang (alpha noise), cuma menghasilkan bayangan berbintik"""
    o = box('ENV_gobo', center[0] - size, center[0] + size, center[1] - size, center[1] + size, z, z + 0.01, M_leafg)
    m = bpy.data.materials.new('wj_gobo'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    for nd in list(N): N.remove(nd)
    out = N.new('ShaderNodeOutputMaterial'); mix = N.new('ShaderNodeMixShader'); tr = N.new('ShaderNodeBsdfTransparent'); df = N.new('ShaderNodeBsdfDiffuse')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = density; nz.inputs['Detail'].default_value = 6
    tc = N.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'], nz.inputs['Vector'])
    rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = cover; rp.color_ramp.elements[1].position = cover + 0.04
    L.new(nz.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], mix.inputs[0]); L.new(df.outputs[0], mix.inputs[1]); L.new(tr.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], out.inputs[0])
    o.data.materials.clear(); o.data.materials.append(m)
    o.visible_camera = False; o.visible_glossy = False; o.visible_diffuse = False
    return o

# ---------------------------------------------------------------- matahari, langit, kamera
def sunlight(az=35, el=50, energy=5.0, color=(1.0, 0.95, 0.86), soft=1.0):
    sun_d.energy = energy; sun_d.color = color; sun_d.angle = math.radians(soft)
    a, e = math.radians(az), math.radians(el)
    d = Vector((-math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)))
    sun.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def sky_colors(top=(0.20, 0.45, 0.85), horizon=(0.80, 0.88, 0.95), ground_c=(0.45, 0.40, 0.33)):
    sky.color_ramp.elements[0].color = (*horizon, 1); sky.color_ramp.elements[1].color = (*top, 1)
    mixg.inputs[7].default_value = (*ground_c, 1)

def dof_keys(pts):
    """ruang tajam: pts = [(t, jarak_fokus_m, fstop), ...]; fstop None = mati"""
    cd = cam.data
    for t, dist, fs in pts:
        cd.dof.use_dof = fs is not None; cd.dof.keyframe_insert('use_dof', frame=fr(t))
        if fs is not None:
            cd.dof.focus_distance = dist; cd.dof.aperture_fstop = fs
            cd.dof.keyframe_insert('focus_distance', frame=fr(t)); cd.dof.keyframe_insert('aperture_fstop', frame=fr(t))

def hide_during(o, spans):
    """sembunyikan objek (atau grup induk) di tiap rentang [(t0, t1), ...] - dipakai untuk membuka penampang:
    tanah/separuh benda di depan bidang belah hilang saat kamera melihat penampang, lalu kembali."""
    s = tuple(o.scale); key(o, 'scale', 0.0, s, ip='CONSTANT')
    for a, b in spans:
        key(o, 'scale', a, (0.001, 0.001, 0.001), ip='CONSTANT'); key(o, 'scale', b, s, ip='CONSTANT')
