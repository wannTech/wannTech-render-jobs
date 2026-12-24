"""durian_video.py - wann.jelasin: kebun durian (Wann gaya mainan).
Set utama kebun belakang rumah x=0, pohon juara x=XJ, pembibitan x=XG, penampang tanah x=XA."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
exec(open(os.path.join(HERE, 'kebun_base.py'), encoding='utf8').read())
M_drt = tex_mat('tanah_kebun', (0.40, 0.25, 0.14), (0.25, 0.15, 0.08), 0.95, 4.0, 0.6)
M_btg = tex_mat('kulit_pohon', (0.44, 0.31, 0.20), (0.29, 0.20, 0.13), 0.85, 7.0, 0.5, 'wave')
M_dA = new_mat('daun_dA', (0.115, 0.36, 0.085), 0.38, spec=0.5); M_dB = new_mat('daun_dB', (0.20, 0.48, 0.11), 0.42, spec=0.5); M_dC = new_mat('daun_dalam', (0.055, 0.19, 0.05), 0.8)
M_dL = new_mat('daun_layu', (0.62, 0.47, 0.13), 0.7)
M_dk = new_mat('durian_kulit', (0.40, 0.42, 0.10), 0.55); M_dd = new_mat('durian_duri', (0.66, 0.62, 0.17), 0.5, spec=0.4); M_tgk = new_mat('tangkai', (0.42, 0.33, 0.16), 0.7)
M_put = new_mat('durian_putih', (0.80, 0.74, 0.55), 0.7); M_dag = new_mat('durian_daging', (0.93, 0.56, 0.07), 0.38, spec=0.5); M_pct = new_mat('durian_pucat', (0.62, 0.55, 0.34), 0.55)
M_bj = new_mat('biji_durian', (0.56, 0.30, 0.13), 0.35, spec=0.5); M_poly = new_mat('polybag', (0.035, 0.035, 0.045), 0.35, spec=0.5); M_tape = new_mat('plastik_ikat', (0.93, 0.95, 0.98), 0.25, spec=0.6)
M_akS = new_mat('akar_sehat', (0.88, 0.74, 0.50), 0.7); M_akB = new_mat('akar_busuk', (0.13, 0.075, 0.05), 0.5)
M_air = new_mat('air_bening', (0.16, 0.50, 0.88), 0.12, spec=0.7, alpha=0.62); M_airT = new_mat('air_tetes', (0.45, 0.75, 1.0), 0.15, emit=0.35, spec=0.7)
M_bul = new_mat('kelelawar', (0.27, 0.17, 0.12), 0.85); M_sayap = new_mat('sayap', (0.16, 0.095, 0.085), 0.6); M_mcg = new_mat('moncong', (0.60, 0.40, 0.29), 0.8); M_hit = new_mat('hitam', (0.012, 0.012, 0.015), 0.15, spec=0.8)
M_mata = new_mat('mata_klw', (.98, .90, .62), .25, spec=.6); M_srb = new_mat('serbuk', (1.0, .80, .12), .5, emit=1.8); M_jgt = new_mat('jenggot', (0.93, 0.93, 0.92), 0.9); M_pita = new_mat('pita', (0.88, 0.10, 0.12), 0.5)
M_bin = new_mat('bintang_pusing', (1.0, .84, .12), .4, emit=1.2)

# ================================================================ pohon durian (satu mesh)
def tb(bm, pts, r0, r1, mi, seg=8):
    P = [Vector(p) for p in smooth_path(pts, 5)]; n = len(P); pr = None
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); ref = Vector((0, 1, 0)) if abs(d.y) < .9 else Vector((1, 0, 0)); u = d.cross(ref).normalized(); v = d.cross(u); r_ = r0 + (r1 - r0) * i / (n - 1)
        rg = [bm.verts.new(p + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r_) for k in range(seg)]
        if pr:
            for k in range(seg): f = bm.faces.new((pr[k], pr[(k + 1) % seg], rg[(k + 1) % seg], rg[k])); f.smooth = True; f.material_index = mi
        pr = rg
    f = bm.faces.new(pr); f.material_index = mi; return P
def leaf(bm, p, d, L, w, mi, roll=0.0):
    d = d.normalized(); s_ = d.cross(Vector((0, 0, 1))); s_ = s_.normalized() if s_.length > .05 else Vector((1, 0, 0)); s_ = (Matrix.Rotation(roll, 3, d) @ s_); n = s_.cross(d)
    a = [p, p + d * L * .38 + s_ * w + n * w * .35, p + d * L * .78 + s_ * w * .7 + n * w * .2 - Vector((0, 0, L * .06)), p + d * L * 1.05 - Vector((0, 0, L * .16)), p + d * L * .78 - s_ * w * .7 + n * w * .2 - Vector((0, 0, L * .06)), p + d * L * .38 - s_ * w + n * w * .35, p + d * L * .40, p + d * L * .78 - Vector((0, 0, L * .06))]
    v = [bm.verts.new(q) for q in a]
    for q in ((0, 1, 6), (1, 2, 7, 6), (2, 3, 7), (0, 6, 5), (6, 7, 4, 5), (7, 3, 4)): f = bm.faces.new([v[i] for i in q]); f.material_index = mi; f.smooth = True
def rimbun(bm, c, r_, n, L=.21, w=.048):
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r_ * .74, matrix=Matrix.Translation(c) @ Matrix.Diagonal((1, 1, .72, 1)))
    bm.faces.ensure_lookup_table()
    for f in bm.faces[-80:]: f.material_index = 3; f.smooth = True
    for i in range(n):
        z_ = 1 - 2 * (i + .5) / n; a = i * 2.39996 + random.uniform(-.3, .3); q = math.sqrt(1 - z_ * z_); d = Vector((q * math.cos(a), q * math.sin(a), z_))
        leaf(bm, c + Vector((d.x, d.y, d.z * .72)) * r_ * .66, d + Vector((random.uniform(-.4, .4), random.uniform(-.4, .4), random.uniform(-.55, .15))), L * random.uniform(.8, 1.15), w, 1 if random.random() < .55 else 2, random.uniform(-.5, .5))
def pohon_mesh(name, H=3.7, seed=1, hero=(), dense=62):
    """hero: daftar cabang wajib [(titik...)] berujung daun; bagian tengahnya bersih buat bunga/buah"""
    random.seed(seed); me = bpy.data.meshes.new(name); bm = bmesh.new(); tb(bm, [(0, 0, -.1), (.02, 0, H * .3), (-.02, .01, H * .6), (0, 0, H * .95)], .135, .035, 0, 12)
    for i in range(5): a = i * 1.257 + .3; tb(bm, [(.05 * math.cos(a), .05 * math.sin(a), .30), (.14 * math.cos(a), .14 * math.sin(a), .10), (.27 * math.cos(a), .27 * math.sin(a), -.05)], .055, .02, 0, 6)
    for ps in hero:
        P = tb(bm, ps, .050, .018, 0, 8); rimbun(bm, P[-1], .30, dense)
    nl = 6
    for lv in range(nl):
        z_ = H * (.50 + .085 * lv); L_ = (1.22 - .17 * lv) * H / 3.7; k_ = 4 if lv < 4 else 3
        for k in range(k_):
            a = 2 * math.pi * k / k_ + lv * .9 + random.uniform(-.2, .2)
            if hero and lv < 2 and math.sin(a) < -.15: a = -a                       # depan bawah buat cabang hero
            c, s_ = math.cos(a), math.sin(a); P = tb(bm, [(0, 0, z_), (L_ * .5 * c, L_ * .5 * s_, z_ + .10), (L_ * c, L_ * s_, z_ + .20)], .040 - .004 * lv, .014, 0, 6)
            rimbun(bm, P[-1], .36 - .02 * lv, dense); rimbun(bm, P[len(P) * 5 // 9] + Vector((0, 0, .13)), .27, dense * 2 // 3)
    rimbun(bm, Vector((0, 0, H * .99)), .36, dense); rimbun(bm, Vector((0, 0, H * .85)), .42, dense)
    bm.to_mesh(me); bm.free()
    for m in (M_btg, M_dA, M_dB, M_dC): me.materials.append(m)
    return me
def bibit_mesh(name, h=.42, n=8, lay=False, L=.17):
    random.seed(n); me = bpy.data.meshes.new(name); bm = bmesh.new(); tb(bm, [(0, 0, -.03), (.008, 0, h * .5), (0, 0, h)], .011 + h * .008, .006, 0, 8)
    for i in range(n):
        u = .38 + .62 * i / max(1, n - 1); a = i * 2.4 + .5; leaf(bm, Vector((0, 0, h * u)), Vector((math.cos(a), math.sin(a), -.9 if lay else .55)), L, .035, 1 if i % 2 else 2)
    bm.to_mesh(me); bm.free()
    for m in (M_btg, M_dL if lay else M_dA, M_dL if lay else M_dB, M_dC): me.materials.append(m)
    return me
def inst(name, me, loc, s=1.0, rz=0.0, parent=None): o = link(bpy.data.objects.new(name, me), None, parent); o.location = loc; o.scale = (s, s, s); o.rotation_euler = (0, 0, rz); return o

# ================================================================ buah durian (asal di pangkal tangkai atas; badan menggantung)
def durian_mesh(name, r=.125, n=170, half=False):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); random.seed(4); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=r)
    for f in bm.faces: f.smooth = True
    for i in range(n):
        z_ = 1 - 2 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(1 - z_ * z_); d = Vector((q * math.cos(a), q * math.sin(a), z_)); u = d.cross(Vector((0, 0, 1))); u = u.normalized() if u.length > .02 else Vector((1, 0, 0)); v = d.cross(u); w = r * .155; h_ = r * .27
        b_ = [bm.verts.new(d * r * .975 + (u * math.cos(k * math.pi / 2.5) + v * math.sin(k * math.pi / 2.5)) * w) for k in range(5)]; t_ = bm.verts.new(d * (r + h_))
        for k in range(5): bm.faces.new((b_[k], b_[(k + 1) % 5], t_)).material_index = 1
    for v in bm.verts: v.co.z *= 1.20
    if half: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, -1, 0), clear_outer=True)
    else: tb(bm, [(0, 0, r * 1.15), (.004, 0, r * 1.5), (0, 0, r * 1.95)], .016, .013, 2, 8)
    bm.normal_update(); bm.to_mesh(me); bm.free()
    for m in (M_dk, M_dd, M_tgk): me.materials.append(m)
    return me
DR = .125; ME_DUR = durian_mesh('durian'); ME_HLF = durian_mesh('durian_belah', half=True)
def duri(name, loc, s=1.0, rot=(0, 0, 0), parent=None): o = inst(name, ME_DUR, loc, s, 0, parent); o.rotation_euler = tuple(R(v) for v in rot); return o
def belah(name, loc, rot=(0, 0, 0), s=1.0, parent=None, bagus=True):
    """separuh durian, sisi isi menghadap -Y"""
    g = empty(name, loc, parent); g.rotation_euler = tuple(R(v) for v in rot); g.scale = (s, s, s); inst(name + '_k', ME_HLF, (0, 0, 0), 1, 0, g)
    sphere(name + '_p', (0, 0, 0), DR * .99, M_put, sy=.06, sz=1.2, seg=30, parent=g)
    for sx in (-1, 1):
        sphere(name + '_r', (sx * .051, -.004, 0), .046, M_put, sy=.12, sz=2.35, seg=20, parent=g)
        k_ = ((-.058, .034), (.004, .037), (.066, .032)) if bagus else ((-.045, .018), (.03, .016))
        for z_, r_ in k_: q = sphere(name + '_d', (sx * .050, -.016 if bagus else -.008, z_), r_, M_dag if bagus else M_pct, sx=1.0, sy=.85, sz=1.12, seg=20, parent=g); q.rotation_euler = (0, R(12 * sx), 0)
        if not bagus:
            for z_ in (-.045, .03): sphere(name + '_b', (sx * .050, -.024, z_), .012, M_bj, sz=1.4, seg=12, parent=g)
    return g

# ================================================================ bunga durian (menggantung ke -Z): kuncup -> mekar
def bunga_mesh(name):
    me = bpy.data.meshes.new(name); A, Bm, F, mi = [], [], [], []
    def add(pa, pb, faces, m): b = len(A); A.extend(pa); Bm.extend(pb); F.extend(tuple(b + i for i in q) for q in faces); mi.extend([m] * len(faces))
    def putar(prof, prof2, m, seg=14):
        g = lambda pr: [(r_ * math.cos(2 * math.pi * k / seg), r_ * math.sin(2 * math.pi * k / seg), z_) for r_, z_ in pr for k in range(seg)]
        add(g(prof), g(prof2), [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(len(prof) - 1) for k in range(seg)], m)
    putar([(.004, .06), (.005, .0), (.017, -.006), (.024, -.022), (.021, -.040), (.014, -.046)], [(.004, .06), (.005, .0), (.017, -.006), (.025, -.022), (.026, -.036), (.022, -.042)], 1)
    for k in range(5):
        a = 2 * math.pi * k / 5; c, s_ = math.cos(a), math.sin(a); pa, pb = [], []
        for i in range(6):
            u = i / 5; w = .020 * math.sin(math.pi * (.18 + .72 * u)); rk, zk = .019 * math.cos(u * 1.35) + .001, -.030 - .046 * u
            th = u * 2.5; ro, zo = .020 + .040 * (1 - math.cos(th)) * .62, -.036 - .040 * math.sin(th) * .95
            for v in (-1, 0, 1): pa.append((rk * c - s_ * w * .8 * v, rk * s_ + c * w * .8 * v, zk)); pb.append(((ro + (.004 if v else 0)) * c - s_ * w * 1.25 * v, (ro + (.004 if v else 0)) * s_ + c * w * 1.25 * v, zo))
        add(pa, pb, [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(5) for j in range(2)], 0)
    random.seed(3)
    for k in range(34):
        a = k * 2.4; r_ = .026 * math.sqrt((k + 1) / 34); L_ = random.uniform(.060, .078); q = [(.6, 0), (-.3, .5), (-.3, -.5)]; pa, pb = [], []
        for (rr, zz) in ((.004, -.034), (r_, -.034 - L_)):
            for x, y in q: pb.append((rr * math.cos(a) + x * .0017, rr * math.sin(a) + y * .0017, zz)); pa.append((rr * .3 * math.cos(a), rr * .3 * math.sin(a), max(zz, -.055)))
        add(pa, pb, [(i, (i + 1) % 3, 3 + (i + 1) % 3, 3 + i) for i in range(3)], 0)
        c = Vector((r_ * math.cos(a), r_ * math.sin(a), -.034 - L_)); o6 = [Vector(d) * .0052 for d in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        add([(0, 0, -.052)] * 6, [tuple(c + d) for d in o6], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)], 2)
    me.from_pydata(A, [], F); me.update()
    for m in (M_pet, M_sep, M_pist): me.materials.append(m)
    for p, i in zip(me.polygons, mi): p.material_index = i; p.use_smooth = True
    o = bpy.data.objects.new(name + '_k', me); col.objects.link(o); o.shape_key_add(name='Basis'); kb = o.shape_key_add(name='mekar')
    for d, c in zip(kb.data, Bm): d.co = c
    kb.value = 0; col.objects.unlink(o); return me
def sk(me, pts, ip='SINE'):
    kb = me.shape_keys.key_blocks['mekar']
    for t, v in pts: kb.value = v; kb.keyframe_insert('value', frame=fr(t))
    for fc in fcurves_of(me.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation = ip
ME_BG = bunga_mesh('bunga')
def gerombol(name, loc, n=6, s=1.25, sp=.060, seed=1, parent=None):
    g = empty(name, loc, parent); random.seed(seed)
    for i in range(n):
        a = i * 2.4; r_ = sp * math.sqrt(i / n); o = inst(name + '_f', ME_BG, (r_ * math.cos(a), r_ * math.sin(a), -.05 - .02 * random.random()), s * random.uniform(.9, 1.08), random.uniform(0, 6), g); o.rotation_euler = (R(22 * math.sin(a) * r_ / sp), R(-22 * math.cos(a) * r_ / sp), a)
        tube(name + '_t', [(0, 0, .015), (r_ * .6 * math.cos(a), r_ * .6 * math.sin(a), -.01), (o.location.x, o.location.y, o.location.z + .05)], .0045, M_sep, parent=g, res=2)
    return g

# ================================================================ SET UTAMA: kebun belakang rumah
box('ENV_tanah', -70, 70, -12, 90, -.4, 0, M_grs)
def gundul(name, x, y, r_=.55, h=.05, m=None, sy=1.0, seed=1, cut=False):
    """gundukan bundar; cut = dibelah di y=0 (sisi depan rata)"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); random.seed(seed); rings = []
    a0, a1, seg = (0, math.pi, 28) if cut else (0, 2 * math.pi, 40)
    for i in range(9):
        u = i / 8; rr = r_ * (1 - u); z_ = h * (1 - (1 - u) ** 2.4) - .012
        rings.append([bm.verts.new((rr * (1 + .05 * math.sin(3 * a + seed)) * math.cos(a), sy * rr * (1 + .05 * math.sin(3 * a + seed)) * math.sin(a), z_ + (random.uniform(-.006, .006) if 0 < i < 8 else 0))) for a in [a0 + (a1 - a0) * k / seg for k in range(seg + (1 if cut else 0))]])
    for p, q in zip(rings, rings[1:]):
        n = len(p)
        for k in range(n - 1 if cut else n): bm.faces.new((p[k], p[(k + 1) % n], q[(k + 1) % n], q[k])).smooth = True
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me), m or M_drt); o.location = (x, y, 0); return o
gundul('ENV_petak', 0, 0, .70, .055, seed=2); rumah(-2.9, 9.6); rumah(7.6, 12.5, 5.0)
for i in range(118): cyl('ENV_pagar', (-9 + i * .155, 7.8, 0), .045, 1.05 + .08 * math.sin(i * 1.7), M_bamboo, seg=8, smooth=True)
for z_ in (.3, .8): c_ = cyl('ENV_pagarh', (-9, 7.74, z_), .032, 18.3, M_bamboo, seg=8); c_.rotation_euler = (0, R(90), 0)
tube('ENV_jemur', [(1.6, 8.8, 1.75), (3.1, 8.8, 1.66), (4.6, 8.8, 1.75)], .01, M_kabel)
for x in (1.6, 4.6): cyl('ENV_jemurt', (x, 8.8, 0), .035, 1.78, M_bamboo, seg=8)
for i in range(4): rbox('ENV_kain', (.52, .02, .62), (2.0 + i * .68, 8.8, 1.38), M_kain[i % 3], None, .01)
for f, x, y, r_, s in (('CommonTree_1', -7.6, 9.2, 1.0, 1.0), ('CommonTree_3', 5.6, 10.0, .3, .95), ('CommonTree_5', -5.2, 15, 2.2, 1.25), ('CommonTree_2', 2.6, 16, .6, 1.35), ('CommonTree_4', 9.4, 9.2, 1.4, .9), ('CommonTree_5', -11, 14, .2, 1.3),
                       ('CommonTree_1', 12, 17, .7, 1.4), ('CommonTree_3', -1.0, 18, 2.7, 1.4), ('CommonTree_2', -14, 8, 1.7, 1.1), ('CommonTree_4', 14, 10, 2.1, 1.1),
                       ('Bush_Common', -5.4, 7.3, 1.1, .6), ('Bush_Common_Flowers', 1.0, 7.4, .4, .55), ('Bush_Common', 5.4, 7.2, 2.3, .65), ('Bush_Common_Flowers', -6.4, 5.5, .8, .6), ('Bush_Common', 6.3, 4.0, 1.9, .6),
                       ('Bush_Common_Flowers', -4.6, 2.4, 1.8, .5), ('Rock_Medium_2', 4.2, 1.4, .7, .4), ('Rock_Medium_2', -3.6, 3.6, 2.0, .3)): nat(f, (x, y, 0), r_, s)
random.seed(11)
def rumput(cx, n, x0, x1, y0, y1, bebas=()):
    for i in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        if any((x - a) ** 2 + (y - b) ** 2 < c * c for a, b, c in bebas): continue
        dkt = y < .3; bg_ = not dkt and random.random() < .14
        nat(random.choice(('Flower_3_Group', 'Flower_4_Group')) if bg_ else random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Clover_2')), (cx + x, y, 0), random.uniform(0, 6.28), random.uniform(.13, .19) if bg_ or dkt else random.uniform(.20, .32))
rumput(0, 380, -5.6, 5.6, -2.8, 7.4, ((0, 0, .72), (2.6, .5, .6)))
ember('ENV_ember', (-3.4, 3.2, 0), M_kuasG, .13, .22)

# pohon hero: cabang kiri (bunga) & cabang kanan (buah jatuh); pohon B: cabang kiri (bunga)
HB = [[(0, 0, 1.55), (-.45, -.28, 1.74), (-1.20, -.62, 1.98)], [(0, 0, 1.95), (.34, -.26, 2.30), (.98, -.66, 2.60)]]
BB = [[(0, 0, 1.55), (-.45, -.28, 1.72), (-1.15, -.55, 1.95)]]
ME_H = pohon_mesh('pohon_hero', 3.7, 3, HB); ME_B = pohon_mesh('pohon_B', 3.5, 8, BB); ME_P = [pohon_mesh('pohon_P1', 3.6, 12, (), 40), pohon_mesh('pohon_P2', 3.9, 21, (), 40)]
PBX = Vector((2.65, .55, 0))
def titik(ps, u): P = smooth_path(ps, 5); return Vector(P[int(len(P) * u)])
QA = titik(HB[0], .60) - Vector((0, 0, .03)); QB = PBX + titik(BB[0], .60) - Vector((0, 0, .03)); QC = titik(HB[1], .62) - Vector((0, 0, .03))   # bunga A, bunga B, buah jatuh
T_ = T
# waktu penting
T_LMP = T_('S01', 'lempar'); T_BLK = T_('S01', 'belakang'); T_PNY = T_('S01', 'kamu', 2); T_SPL = T_('S02', 'sepuluh'); T_RSA = T_('S03', 'rasanya')
T_PTG = T_('S05', 'potong'); T_TMP = T_('S05', 'tempel'); T_NYT = T_('S06', 'nyatu'); T_SMB = T_('S06', 'Cara'); T_EMP = T_('S07', 'empat'); T_NGG = T_('S08', 'ngegenang'); T_BSK = T_('S08', 'busuk')
T_GND = T_('S09', 'gundukan'); T_TRN = T_('S09', 'biar'); T_GDE = T_('S10', 'gede'); T_BNG = T_('S10', 'bunganya'); T_DIA = T_('S11', 'Dia'); T_MLM = T_('S12', 'malem'); T_KLW = T_('S13', 'Kelelawar')
T_MIN = T_('S14', 'minum'); T_NMP = T_('S14', 'nempel'); T_PND = T_('S15', 'pindah'); T_BRB = T_('S16', 'berubah'); T_JTH = T_('S18', 'jatuh'); T_KRN = T_('S19', 'karena'); T_BRK = T_('S20', 'Bruk'); T_BKA = T_('S22', 'dibuka'); T_TBL = T_('S22', 'tebel')
SEN = 9
# --- S01: biji dilempar, tunas
key_ = key
BJ = sphere('BIJI', (0, 0, .07), .040, M_bj, sx=.8, sy=.8, sz=1.25, seg=20); T_LEP = T_LMP + .16
p0, p1 = Vector((-.62, -1.05, 1.18)), Vector((.02, -.06, .075)); T_LND = T_LEP + .72
for i in range(13): u = i / 12; q = p0 + (p1 - p0) * u + Vector((0, 0, 4 * .95 * u * (1 - u))); key(BJ, 'location', T_LEP + .72 * u, tuple(q), ip='LINEAR'); key(BJ, 'rotation_euler', T_LEP + .72 * u, (u * 9, u * 4, 0), ip='LINEAR')
for t, z_ in ((.12, .20), (.24, .07), (.32, .10), (.40, .055)): key(BJ, 'location', T_LND + t, (.02, -.06, z_), ip='SINE')
key(BJ, 'location', T_LND + .75, (.02, -.06, -.06), ip='CONSTANT'); spans(BJ, [(T_LEP, T_LND + .75)])
puffs('FX_bj', T_LND, (.02, -.08, .07), M_dust, 8, .14, .6, .026, .20)
TN = inst('TUNAS', bibit_mesh('tunas', .30, 4, L=.15), (0, -.03, .02)); TT = T_LND + .55
hidden_until(TN, TT); key(TN, 'scale', TT, (.05,) * 3, ip='SINE'); key(TN, 'scale', TT + .32, (1.15, 1.15, 1.25), ip='SINE'); key(TN, 'scale', TT + .50, (1, 1, 1), ip='CONSTANT'); key(TN, 'scale', S['S02'], Z, ip='CONSTANT')
puffs('FX_tn', TT, (0, -.06, .06), M_dust, 8, .12, .6, .022, .16, seed=8)
# --- S02-S03 pohon dari biji: tumbuh lama
BT = inst('BIBIT_LAMA', bibit_mesh('bibit_lama', .55, 9), (0, -.02, .02)); spans(BT, [(S['S02'], T_SPL - .25)]); 
for t, s in ((S['S02'], .75), (T_SPL - .3, 1.0)): key(BT, 'scale', t, (s,) * 3, ip='LINEAR')
PH = inst('POHON_HERO', ME_H, (0, 0, 0)); PH.rotation_euler = (0, 0, 0)
def besar(o, pts):
    for t, s, ip in pts: key(o, 'scale', t, (s,) * 3 if s else Z, ip=ip)
besar(PH, [(0, 0, 'CONSTANT'), (T_SPL - .25, .28, 'SINE'), (E['S02'] + .1, .92, 'SINE'), (S['S03'], .95, 'CONSTANT'), (S['S04'], 0, 'CONSTANT'), (S['S07'], .22, 'SINE'), (T_EMP + .25, .56, 'SINE'), (E['S07'] + .1, .58, 'CONSTANT'), (S['S08'], 0, 'CONSTANT'), (S['S10'], .56, 'SINE'), (T_GDE + .1, 1.04, 'SINE'), (T_GDE + .3, 1.0, 'CONSTANT')])
# --- buah di pohon hero
random.seed(6); BUAH = []
def buahan(par, sites_, t0, t1=None, s=1.0, grow_=False):
    for i, p in enumerate(sites_):
        o = duri('BUAH', tuple(p - Vector((0, 0, DR * 1.95 * s))), s, (random.uniform(-6, 6), random.uniform(-6, 6), random.uniform(0, 360)), par); BUAH.append(o); spans(o, [(t0, t1 or DUR + 1)])
ST_ = [Vector((math.cos(a) * r_, math.sin(a) * r_, z_)) for a, r_, z_ in ((-1.05, .50, 1.98), (-2.0, .42, 2.36), (.15, .62, 2.05), (3.3, .66, 2.02), (-.4, .52, 2.64), (-2.7, .45, 2.72), (-1.5, .30, 2.74))]
buahan(PH, [ST_[0], ST_[3], ST_[2]], S['S03'], S['S04'], .85); buahan(PH, [ST_[0] * .98, ST_[3], ST_[4]], T_EMP + .1, S['S08'], 1.35)
buahan(PH, ST_, S['S18']); buahan(PH, [QA + Vector((0, 0, .02))], T_BRB + .05, S['S17']); buahan(PH, [QA + Vector((0, 0, .02))], S['S18'])
# --- pohon B dan kebun yang makin penuh
PB_ = inst('POHON_B', ME_B, tuple(PBX)); spans(PB_, [(T_DIA - .06, DUR + 1)]); buahan(PB_, [Vector((-.6, -.2, 1.85)), Vector((.4, -.5, 2.05)), Vector((-.2, -.45, 2.4)), QB - PBX], S['S18'])
random.seed(30)
for i, (x, y, s) in enumerate(((-2.9, 2.6, .92), (.4, 4.2, .95), (4.6, 3.4, 1.0), (-5.2, 4.6, 1.0), (-1.9, 6.0, .9), (3.0, 6.2, .95))):
    g = inst('POHON_K', ME_P[i % 2], (x, y, 0), s, i * 1.3); spans(g, [(S['S10'] if i < 2 else S['S18'], DUR + 1)]); buahan(g, [Vector((math.cos(a) * .55, math.sin(a) * .55, z_)) for a, z_ in ((-1.3 - i * 1.3, 1.95), (-2.2 - i * 1.3, 2.2), (-.5 - i * 1.3, 2.35), (-1.6 - i * 1.3, 2.7))], S['S18'])
# --- bunga
sk(ME_BG, [(T_BNG - .3, 0), (T_BNG + .25, .55), (T_DIA, .55), (S['S12'], .60), (T_MLM + .1, 1.0)])
GA = gerombol('BUNGA_A', tuple(QA), 7, 1.45, .10, 1); GB = gerombol('BUNGA_B', tuple(QB), 7, 1.45, .10, 5)
appear_t = T_BNG - .25; hidden_until(GA, appear_t); key(GA, 'scale', appear_t, (.1,) * 3, ip='SINE'); key(GA, 'scale', appear_t + .35, (1.08,) * 3, ip='SINE'); key(GA, 'scale', appear_t + .5, (1,) * 3, ip='CONSTANT'); key(GA, 'scale', T_BRB - .15, (1,) * 3, ip='SINE'); key(GA, 'scale', T_BRB + .12, Z, ip='CONSTANT')
spans(GB, [(T_DIA - .06, S['S18'])])
for i, (p, sd) in enumerate(((Vector((-.32, -.20, 1.64)), 9), (Vector((.40, -.32, 2.28)), 11), (Vector((-.05, -.35, 2.0)), 13), (Vector((.62, -.05, 1.95)), 15), (Vector((-.55, -.30, 2.35)), 17))): g = gerombol(f'BUNGA_C{i}', tuple(p), 5, 1.35, .09, sd); spans(g, [(T_BNG + .06 * i, S['S18'])])
# buah tumbuh di bekas bunga A
key(BUAH[-1], 'scale', 0, Z, ip='CONSTANT')
BG = duri('BUAH_tumbuh', (0, 0, 0), 1.0); BGp = empty('BG_p', tuple(QA + Vector((0, 0, .02)))); BG.parent = BGp; BG.location = (0, 0, -DR * 1.95)
hidden_until(BGp, T_BRB - .10); key(BGp, 'scale', T_BRB - .10, (.18,) * 3, ip='SINE'); key(BGp, 'scale', T_BRB + .45, (.62,) * 3, ip='SINE'); key(BGp, 'scale', E['S16'] + .1, (1.05,) * 3, ip='SINE'); key(BGp, 'scale', E['S16'] + .25, (1,) * 3, ip='CONSTANT'); key(BGp, 'scale', S['S17'], Z, ip='CONSTANT')
for o in list(BUAH):
    if (o.location + Vector((0, 0, DR * 1.95)) - QA - Vector((0, 0, .02))).length < .001 and o.parent == PH:
        o.animation_data_clear(); o.scale = (1, 1, 1); spans(o, [(S['S18'], DUR + 1)])
# serbuk sari beterbangan
def serbuk(n, t0, t1, a, b=None, sp=.07, life=.9, seed=1, arc=.35, r0=(.007, .012)):
    random.seed(seed)
    for i in range(n):
        d = sphere('SRB', (0, 0, 0), random.uniform(*r0), M_srb, seg=8); d.visible_shadow = False; t = t0 + (t1 - t0) * i / n; o_ = Vector(a) + Vector([random.uniform(-sp, sp) for _ in range(3)]); e_ = (Vector(b) if b else Vector(a) + Vector((0, -.05, -.16))) + Vector([random.uniform(-sp, sp) * (1.6 if b else 2.4) for _ in range(3)])
        for k in range(7): u = k / 6; q = o_ + (e_ - o_) * u + Vector((.02 * math.sin(k * 2 + i), 0, 4 * arc * u * (1 - u) if b else 0)); key(d, 'location', t + life * u, tuple(q), ip='LINEAR')
        show(d, t, t + life)
DA, DB = QA - Vector((0, .02, .20)), QB - Vector((0, .02, .20))
serbuk(30, T_DIA + .35, E['S11'] - .5, DB, DA, .07, 1.0, 2, .30, (.010, .016)); serbuk(34, T_('S12', 'keluar') - .3, S['S13'], DA, None, .07, 1.0, 3)

# ================================================================ kelelawar (kartun, asal di badan, menghadap -Y)
def sayap_mesh(name, s):
    me = bpy.data.meshes.new(name); v = [(0, 0, .05), (.17, 0, .13), (.40, 0, .06), (.32, 0, -.06), (.23, 0, -.02), (.17, 0, -.11), (.09, 0, -.04), (0, 0, -.09), (.12, -.012, .03)]
    v = [(s * x, y, z_) for x, y, z_ in v]; f = [(0, 1, 8), (1, 2, 8), (2, 3, 8), (3, 4, 8), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 0, 8)]; me.from_pydata(v, [], f); me.update(); return me
def kelelawar(name):
    g = empty(name); b = empty(name + '_b', (0, 0, 0), g); sphere(name + '_bd', (0, 0, 0), .085, M_bul, sy=.85, sz=1.25, seg=24, parent=b); sphere(name + '_dd', (0, -.030, -.01), .065, M_mcg, sy=.75, sz=1.2, seg=20, parent=b)
    h = empty(name + '_h', (0, -.03, .135), b); sphere(name + '_kp', (0, 0, 0), .078, M_bul, sx=1.05, seg=24, parent=h); sphere(name + '_mc', (0, -.072, -.020), .036, M_mcg, sy=1.25, sz=.8, seg=18, parent=h); sphere(name + '_hd', (0, -.116, -.010), .013, M_hit, sx=1.2, seg=12, parent=h)
    for s in (-1, 1):
        sphere(name + '_mt', (s * .033, -.056, .022), .025, M_mata, seg=18, parent=h); sphere(name + '_mp', (s * .031, -.071, .022), .0150, M_hit, seg=16, parent=h); sphere(name + '_kl', (s * .031 - .005, -.084, .029), .0048, M_jgt, seg=8, parent=h)
        e_ = sphere(name + '_tl', (s * .056, 0, .078), .030, M_bul, sy=.45, sz=1.45, seg=16, parent=h); e_.rotation_euler = (0, R(18 * s), 0); e_ = sphere(name + '_tm', (s * .055, -.010, .076), .019, M_mcg, sy=.35, sz=1.4, seg=12, parent=h); e_.rotation_euler = (0, R(18 * s), 0)
        cyl(name + '_kk', (s * .03, -.01, -.125), .008, .03, M_hit, seg=8, parent=b)
    wg = []
    for s in (-1, 1): p = empty(name + '_w', (s * .055, .012, .03), b); o = link(bpy.data.objects.new(name + '_wm', sayap_mesh(name + '_wm', s)), M_sayap, p); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .008; wg.append((p, s))
    return g, h, wg
def kepak(wg, t0, t1, per=.26, a=48, b=-34):
    t = t0; k = 0
    while t <= t1 + per:
        for p, s in wg: key(p, 'rotation_euler', t, (0, R(-s * (a if k % 2 else b)), R(s * (8 if k % 2 else -8))), ip='SINE')
        t += per / 2; k += 1
KL, KLh, KLw = kelelawar('KLW'); K2, K2h, K2w = kelelawar('KLW2'); kepak(KLw, S['S13'], S['S17']); kepak(K2w, T_('S11', 'Dia') * 0 + S['S13'] + .07, S['S17'], .30)
spans(KL, [(T_KLW - .25, S['S17'] - .05)]); spans(K2, [(T_KLW - .1, S['S16'])])
def terbang(o, pts, ip='SINE'):
    for t, p, rz in pts: key(o, 'location', t, tuple(p), ip=ip); key(o, 'rotation_euler', t, tuple(R(v) for v in rz), ip=ip)
MB = Vector((-.70, -.55, 2.10))
terbang(KL, [(T_KLW - .25, (.95, 1.6, 2.85), (0, -10, 0)), (T_KLW + .25, (-.35, -1.25, 1.72), (0, 6, 0)), (T_KLW + .55, (-.42, -1.45, 1.66), (0, -4, 0)), (S['S14'] - F1, (-.40, -1.50, 1.70), (0, 4, 0))])
HMN = DA + Vector((.23, -.13, -.10))
terbang(KL, [(S['S14'], DA + Vector((.62, -.40, .22)), (6, -18, -50)), (T_MIN - .15, HMN + Vector((.06, 0, 0)), (-22, 0, -62)), (T_MIN + .1, HMN, (-26, 0, -62)), (T_MIN + .5, HMN + Vector((.012, 0, -.02)), (-22, 0, -60)), (T_NMP, HMN + Vector((.03, -.02, 0)), (-20, 0, -48)), (T_NMP + .35, HMN + Vector((.07, -.10, .02)), (-4, 0, -8)), (S['S15'] - F1, HMN + Vector((.08, -.12, .03)), (-4, 0, -2))])
HM2 = DB + Vector((-.24, -.12, -.10)); mid = (HMN + HM2) / 2 + Vector((0, -.35, .42))
terbang(KL, [(S['S15'], HMN + Vector((.10, -.05, 0)), (0, 0, 30)), (T_PND - .05, HMN + Vector((.18, -.1, .05)), (0, 14, 42)), ((T_PND + T_('S15', 'lain')) / 2 + .1, mid, (0, 12, 38)), (T_('S15', 'lain') + .25, HM2 + Vector((-.05, 0, .02)), (-20, 0, 55)), (T_('S15', 'ikut'), HM2, (-26, 0, 62)), (S['S16'] - F1, HM2 + Vector((-.02, 0, -.015)), (-22, 0, 62)), (S['S16'], QA + Vector((1.2, .4, .5)), (0, 0, 60)), (S['S17'], QA + Vector((3, 1.5, 1.5)), (0, -14, 90))])
terbang(K2, [(T_KLW - .1, (2.4, 3.0, 3.3), (0, 0, 0)), (S['S14'], (-1.5, 2.6, 3.0), (0, 10, 0)), (S['S16'], (2.6, 3.0, 3.6), (0, -8, 0))], 'LINEAR')
random.seed(14); SBP = []                                                  # serbuk nempel di badan kelelawar
for i in range(26):
    a = random.uniform(0, 6.28); z_ = random.uniform(-.8, .8); q = math.sqrt(1 - z_ * z_); hd_ = i % 3 == 0
    d = sphere('KLW_s', ((.068 * q * math.cos(a), -abs(.07 * q * math.sin(a)) - .018, .10 * z_) if not hd_ else (.06 * q * math.cos(a), -abs(.074 * q * math.sin(a)) - .02, .10 + .06 * z_ + .02)), random.uniform(.0065, .010), M_srb, seg=8, parent=bpy.data.objects['KLW_b']); d.visible_shadow = False; spans(d, [(T_MIN + .35 + .035 * i, S['S17'])])
serbuk(12, T_MIN + .2, T_NMP + .2, DA, HMN + Vector((-.06, 0, .1)), .05, .5, 7, .03); serbuk(20, T_PND + .1, T_('S15', 'lain'), HMN + Vector((.3, -.15, .1)), HM2 + Vector((-.2, -.1, -.1)), .10, 1.0, 9, .32); serbuk(16, T_('S15', 'serbuk'), S['S16'], HM2 + Vector((.08, 0, .08)), DB, .06, .5, 10, .04)

# ================================================================ XJ: pohon juara
box('XJ_tanah', XJ - 40, XJ + 40, -12, 70, -.4, 0, M_grs)
JB = [[(0, 0, 1.45), (.42, -.40, 1.60), (1.02, -.95, 1.72)], [(0, 0, 1.75), (-.40, -.34, 2.05), (-1.05, -.72, 2.25)]]
PJ = inst('XJ_pohon', pohon_mesh('pohon_juara', 4.1, 17, JB, 70), (XJ, 0, 0)); gundul('XJ_petak', XJ, 0, .8, .06, seed=5)
for i, (a, r_, z_) in enumerate(((-1.2, .58, 2.10), (-2.0, .50, 1.95), (-.5, .70, 2.35), (-2.6, .72, 2.40), (-1.5, .42, 2.62), (-.9, .55, 2.85), (-2.2, .5, 3.0), (.2, .7, 2.2), (3.4, .75, 2.2))): duri('XJ_buah', (XJ + r_ * math.cos(a), r_ * math.sin(a), z_ - .27), 1.18, (0, 0, i * 40))
c_ = cyl('XJ_pita', (XJ, 0, 1.05), .150, .09, M_pita, seg=28, smooth=True); PN = sign('XJ_papan', '', XJ + .52, XJ + 1.26, -.30, .50, .86, .1, M_put, M_pita); text('XJ_pt', 'JUARA 1', (0, -.02, .68), .125, M_pita, parent=PN)
for i, (x, y, s) in enumerate(((-2.8, 5, .9), (2.9, 6, 1.0), (-.6, 10, 1.2), (5, 11, 1.3), (-5.4, 11, 1.3), (-8, 7, 1))): nat(f'CommonTree_{1 + i % 5}', (XJ + x, y, 0), i * 1.0, s)
for i, (x, y) in enumerate(((-1.7, 2.6), (1.8, 2.8), (.3, 4.2))): nat('Bush_Common', (XJ + x, y, 0), i, .6)
random.seed(3); rumput(XJ, 150, -3.4, 3.4, -2.2, 5, ((0, 0, .8),))
# ranting yang dipotong: ujung cabang hero juara (daun sendiri), gunting stek
RT0 = Vector((XJ + .30, -.98, 1.18)); RT = empty('RANTING', tuple(RT0)); tube('RT_pangkal', [(XJ + .02, -.35, 1.30), (XJ + .16, -.70, 1.24), tuple(RT0)], .013, M_btg, res=3)
RTm = inst('RT_ujung', bibit_mesh('ranting', .30, 7, L=.16), (0, 0, 0), 1, 0, RT); RTm.rotation_euler = (R(58), R(18), 0)
spans(RT, [(S['S05'], S['S06'])]); T_CT = T_PTG + .20
key(RT, 'location', T_CT, tuple(RT0), ip='SINE', ease='EASE_IN'); key(RT, 'location', T_CT + .5, tuple(RT0 + Vector((.02, -.12, -.36))), ip='SINE'); key(RT, 'rotation_euler', T_CT, (0, 0, 0), ip='SINE'); key(RT, 'rotation_euler', T_CT + .5, (R(25), 0, R(20)), ip='SINE')
GS = empty('GUNTING', tuple(RT0 + Vector((.02, -.02, 0)))); GS.rotation_euler = (R(20), 0, R(-25)); GT = []
for s in (-1, 1):
    p = empty('GS_p', (0, 0, 0), GS); rbox('GS_b', (.022, .012, .11), (s * .004, 0, .045), M_blade, p, .003); rbox('GS_g', (.026, .022, .16), (s * -.018, 0, -.095), M_pita, p, .008).rotation_euler = (0, R(-8 * s), 0); GT.append((p, s))
for p, s in GT:
    for t, a in ((S['S05'], 24), (T_CT - .12, 28), (T_CT, 2), (T_CT + .3, 4)): key(p, 'rotation_euler', t, (0, R(a * s), 0), ip='SINE')
GS.rotation_euler = (R(90), R(0), R(-112)); spans(GS, [(S['S05'], T_('S05', 'terus') - .05)])
_k = bpy.data.materials['kulit']; sphere('GS_h', (0, -.01, -.13), .058, _k, sx=.95, sy=.8, sz=1.05, seg=20, parent=GS); sphere('GS_j', (-.02, -.045, -.09), .022, _k, sz=1.5, seg=14, parent=GS); cyl('GS_l', (0, 0, -.75), .052, .60, _k, seg=18, r2=.038, parent=GS, smooth=True)
for t, d in ((S['S05'], .16), (T_CT - .2, 0.0)): key(GS, 'location', t, tuple(RT0 + Vector((.06 + d, -.05 - d * .6, 0))), ip='SINE')

# ================================================================ XG: pembibitan
box('XG_tanah', XG - 40, XG + 40, -12, 60, -.4, 0, M_drt)
rbox('XG_meja', (1.7, .62, .05), (XG, -.55, .50), M_tbl2, None, .012)
for sx in (-.75, .75):
    for sy in (-.78, -.32): rbox('XG_kaki', (.06, .06, .50), (XG + sx, sy, .25), M_tbl2, None, .008)
def poly(name, loc, me, s=1.0, rz=0.0, r_=.075):
    g = empty(name, loc); cyl(name + '_p', (0, 0, 0), r_ * .86, .16, M_poly, seg=22, r2=r_, parent=g, smooth=True); cyl(name + '_t', (0, 0, .148), r_ * .93, .010, M_drt, seg=22, parent=g); o = inst(name + '_b', me, (0, 0, .15), 1, rz, g); g.scale = (s,) * 3; return g
ME_S = [bibit_mesh(f'semai{i}', .34 + .05 * i, 7 + i) for i in range(3)]; random.seed(19)
for i in range(9):
    for j in range(5): poly('XG_bibit', (XG - 2.0 + i * .5 + random.uniform(-.04, .04), 1.0 + j * .48, 0), ME_S[(i + j) % 3], 1.0, random.uniform(0, 6))
for x in (-2.7, 2.7):
    for y in (.65, 3.5): cyl('XG_tiang', (XG + x, y, 0), .045, 2.35, M_bamboo, seg=10)
M_paranet = new_mat('paranet', (.05, .16, .09), .9, alpha=.55); rbox('XG_net', (6.4, 3.9, .015), (XG, 2.1, 2.36), M_paranet, None, .002)
for i, (x, y) in enumerate(((-4, 6), (-1.4, 7), (1.6, 6.4), (4.4, 7), (0, 10))): nat(f'CommonTree_{1 + i % 5}', (XG + x, y, 0), i, 1.0)
for i, x in enumerate((-.62, .60)): poly('XG_mb', (XG + x, -.50, .525), ME_S[i], .9, i * 2.0)
rbox('XG_pisau', (.012, .03, .16), (XG + .32, -.72, .533), M_blade, None, .002).rotation_euler = (R(90), 0, R(50)); gl = cyl('XG_gulung', (XG - .33, -.70, .525), .042, .035, M_tape, seg=24)
GX_ = Vector((XG + .12, -.58, .525)); g = empty('SMB', tuple(GX_)); g.scale = (1.25,) * 3
cyl('SM_p', (0, 0, 0), .070, .16, M_poly, seg=26, r2=.080, parent=g, smooth=True); cyl('SM_t', (0, 0, .149), .074, .010, M_drt, seg=26, parent=g)
me = bpy.data.meshes.new('batang_bawah'); bm = bmesh.new(); tb(bm, [(0, 0, .13), (.003, 0, .22), (0, 0, .315)], .0125, .0115, 0, 12)
for a in (.6, 3.6): leaf(bm, Vector((0, 0, .235)), Vector((math.cos(a), math.sin(a), .4)), .13, .03, 1)
bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in (M_btg, M_dA)]; inst('SM_bwh', me, (0, 0, 0), 1, 0, g)
for s in (-1, 1): q = rbox('SM_celah', (.0085, .020, .045), (s * .0072, 0, .330), M_retak, g, .003); q.rotation_euler = (0, R(9 * s), 0)
SC = empty('SM_atas', (0, 0, .305), g); inst('SM_ranting', bibit_mesh('entres', .16, 4, L=.10), (0, 0, .03), 1, 0, SC); q = cyl('SM_runcing', (0, 0, -.005), .002, .045, M_retak, seg=10, r2=.010, parent=SC)
onoff(SC, T_('S05', 'terus') - .05); T_IN = T_TMP + .22
for t, z_, x in ((T_('S05', 'terus') - .05, .22, .05), (T_TMP - .1, .13, .01), (T_IN, -.004, 0), (T_IN + .12, .004, 0), (T_IN + .22, 0, 0)): key(SC, 'location', t, (x, 0, .305 + z_), ip='SINE')
T_IK = E['S05'] - .55
for k in range(7): c_ = cyl('SM_ikat', (0, 0, .290 + k * .0092), .0165, .0105, M_tape, seg=18, parent=g, smooth=True); c_.rotation_euler = (R(7), 0, 0); onoff(c_, T_IK + k * .075)
DN = inst('SM_daun', bibit_mesh('daun_baru', .30, 9, L=.15), (0, 0, .34), 1, 1.0, g); hidden_until(DN, S['S06']); besar(DN, [(S['S06'], .15, 'SINE'), (T_NYT + .5, .80, 'SINE'), (T_('S06', 'pohon', end=True), 1.0, 'CONSTANT')])

# ================================================================ XA: penampang tanah
box('XA_tanah', XA - 40, XA + 40, 0, 60, -6, 0, M_drtB := tex_mat('tanah_belah', (0.46, 0.27, 0.15), (0.33, 0.185, 0.10), .95, 2.2, .3)); box('XA_rumput', XA - 40, XA + 40, -.014, 60, -.045, .006, M_grs)
random.seed(23)
for i in range(60): q = sphere('XA_batu', (XA + random.uniform(-2.4, 2.4), .012, -random.uniform(.12, 1.9)), random.uniform(.015, .055), M_beton if i % 3 else M_drt, sy=.4, sz=random.uniform(.6, .9), seg=10)
for i, (x, y, s) in enumerate(((-3.0, 5, .9), (2.9, 6, 1.0), (.2, 9, 1.2), (5.5, 10, 1.3), (-6, 10, 1.3))): nat(f'CommonTree_{1 + i % 5}', (XA + x, y, 0), i * 1.0, s)
for i, (x, y) in enumerate(((-2.0, 2.6), (2.1, 3.0))): nat('Bush_Common', (XA + x, y, 0), i, .6)
for i in range(120):
    x, y = random.uniform(-3.2, 3.2), random.uniform(.15, 4.5)
    if x * x + y * y > 1.0: nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Clover_2', 'Flower_3_Group')), (XA + x, y, 0), random.uniform(0, 6), random.uniform(.16, .26))
ME_M = pohon_mesh('pohon_muda', 2.0, 5, (), 26); T8b = S['S09']
def akar(par, m, z0, seed=2):
    random.seed(seed); out = []
    for i in range(13):
        a = R(-168 + i * 13); L_ = random.uniform(.55, .85) * (1.0 - .25 * abs(math.cos(a))); p = [(0, -.02, z0), (.35 * L_ * math.cos(a), -.03, z0 - .05 + .40 * L_ * math.sin(a)), (.75 * L_ * math.cos(a) + .05 * math.sin(i * 2), -.03, z0 + .70 * L_ * math.sin(a)), (1.0 * L_ * math.cos(a), -.025, z0 + L_ * math.sin(a))]
        me = bpy.data.meshes.new('akar'); bm = bmesh.new(); tb(bm, p, .034, .006, 0, 8); bm.to_mesh(me); bm.free(); out.append(inst('AKR', me, (0, 0, 0), 1, 0, par)); me.materials.append(m)
    return out
P1 = empty('XA_p1', (XA, .02, 0)); T1 = inst('XA_pohon1', ME_M, (0, .10, 0), .82, 0, P1); M_akG = new_mat('akar_berubah', (0.88, 0.74, 0.50), 0.7); b_ = bsdf_of(M_akG).inputs['Base Color']
for t, c in ((S['S08'], (.88, .74, .50)), (T_NGG + .3, (.85, .70, .46)), (T_BSK, (.13, .075, .05))): b_.default_value = (*c, 1); b_.keyframe_insert('default_value', frame=fr(t))
akar(P1, M_akG, -.02); spans(P1, [(S['S08'], S['S09'])]); key(T1, 'rotation_euler', T_BSK - .3, (0, 0, 0), ip='SINE'); key(T1, 'rotation_euler', E['S08'] + .25, (0, R(13), 0), ip='SINE')
T_AK8 = T_('S08', 'akarnya') - .15
random.seed(5)
for i in range(22):                                                        # daun rontok
    d = bpy.data.meshes.new('dl'); bm = bmesh.new(); leaf(bm, Vector((0, 0, 0)), Vector((1, 0, .1)), .15, .035, 0); bm.to_mesh(d); bm.free(); d.materials.append(M_dL); o = inst('XA_rontok', d, (0, 0, 0), 1, 0); t0 = T_AK8 + .05 * i; x, y = random.uniform(-.75, .75), random.uniform(-.30, .3)
    z0 = random.uniform(1.0, 1.7); key(o, 'location', t0, (XA + x, y, z0), ip='LINEAR'); key(o, 'location', t0 + .9, (XA + x + random.uniform(-.2, .2), y - .1, .14), ip='LINEAR'); key(o, 'rotation_euler', t0, (0, 0, i), ip='LINEAR'); key(o, 'rotation_euler', t0 + .9, (random.uniform(-2, 2), 1.5, i + 2), ip='LINEAR'); show(o, t0, S['S09'])
GEN = box('XA_genang', XA - 3.0, XA + 3.0, -.03, 5, 0, .13, M_air); spans(GEN, [(S['S08'], S['S09'])])
for t, z_ in ((S['S08'], .05), (T_('S08', 'hujan'), .05), (T_NGG + .5, 1.0)): key(GEN, 'scale', t, (1, 1, z_), ip='SINE')
RSP = box('XA_resap', XA - 2.6, XA + 2.6, -.012, -.003, -1.25, 0, new_mat('air_resap', (.12, .26, .42), .3, alpha=.50), origin='top'); spans(RSP, [(S['S08'], S['S09'])])
for t, z_ in ((S['S08'], .02), (T_NGG - .2, .02), (T_NGG + .9, 1.0)): key(RSP, 'scale', t, (1, 1, z_), ip='SINE')
# gundukan (S09)
P2 = empty('XA_p2', (XA, 0, 0)); GD = gundul('XA_gunduk', 0, 0, 1.15, .52, seed=3, cut=True); GD.parent = P2
prf = [(-1.15 * (1 - i / 14), .52 * (1 - (1 - i / 14) ** 2.4) - .012) for i in range(15)]; prf += [(-x, z_) for x, z_ in prf[-2::-1]]; GF = prism('XA_gmuka', prf, .0, .01, M_drtB, P2)
key(P2, 'scale', 0, Z, ip='CONSTANT'); key(P2, 'scale', S['S09'], (1, 1, .03), ip='SINE'); key(P2, 'scale', T_('S09', 'pohonnya'), (1, 1, 1.06), ip='SINE'); key(P2, 'scale', T_('S09', 'pohonnya') + .15, (1, 1, 1), ip='CONSTANT'); key(P2, 'scale', S['S10'], Z, ip='CONSTANT')
P3 = empty('XA_p3', (XA, .02, .50)); T3 = inst('XA_pohon3', ME_M, (0, .10, 0), .82, 0, P3); akar(P3, M_akS, -.02, 4); T_TN = T_GND - .55
hidden_until(P3, T_TN); key(P3, 'location', T_TN, (XA, .02, 1.15), ip='SINE', ease='EASE_IN'); key(P3, 'location', T_GND - .12, (XA, .02, .46), ip='SINE'); key(P3, 'location', T_GND + .05, (XA, .02, .50), ip='CONSTANT'); key(P3, 'scale', T_TN, (1, 1, 1), ip='CONSTANT'); key(P3, 'scale', S['S10'], Z, ip='CONSTANT')
puffs('FX_gd', T_GND - .12, (XA, -.10, .52), M_dust, 12, .25, .8, .045, .45)
for s in (-1, 1):                                                          # parit kecil + aliran air turun
    q = box('XA_parit', XA + s * 1.62 - .30, XA + s * 1.62 + .30, -.03, 3, .0, .05, M_air); spans(q, [(T_TRN, S['S10'])]); key(q, 'scale', T_TRN, (1, 1, .05), ip='SINE'); key(q, 'scale', E['S09'], (1, 1, 1), ip='CONSTANT')
    for j, y in enumerate((-.05, -.05, .28, .55)):
        k_ = math.sqrt(max(.05, 1 - (y / 1.15) ** 2)); pth = [(XA + s * (.22 + (1.30 * k_ - .22) * u), y, .52 * (1 - min(1, ((.22 + (1.30 * k_ - .22) * u) / (1.15 * k_))) ** 2.4) * (k_ if y > 0 else 1) + .035) for u in [i / 7 for i in range(8)]]
        flow('XA_alir', pth, T_TRN - .1 + .1 * j, S['S10'], 1.5, .20, .026, M_airT)
# hujan
def hujan(name, cx, sp, x0=-2.6, x1=2.6, y0=.05, y1=3.4, n=230):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); random.seed(8)
    for i in range(n):
        x, y, z_ = random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(0, 4)
        for k in (0, 4): bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((x, y, z_ + k)) @ Matrix.Diagonal((.0045, .0045, .17, 1)))
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me), M_airT); o.location = (cx, 0, 0); o.visible_shadow = False; spans(o, sp)
    for a, b in sp:
        t = a
        while t < b: key(o, 'location', t, (cx, 0, 0), ip='LINEAR'); key(o, 'location', min(t + .5, b) - F1, (cx, 0, -4 + 4 * F1 / .5), ip='CONSTANT'); t += .5
hujan('XA_hujan', XA, [(S['S08'], S['S10'])])
_c = box('XA_tutup', XA - 5, XA + 5, -6, -.12, -6, -5, M_drt)

# ================================================================ WANN: alat & aksi
HLM = empty('W_helm', (0, .012, .055), hd); me = bpy.data.meshes.new('W_helm_m'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=20, radius=.305); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context='VERTS')
for f in bm.faces: f.smooth = True
bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('W_helm_k', me), M_helmet, HLM); o.scale = (1, 1, .88); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; cyl('W_helm_b', (0, -.035, -.008), .335, .022, M_helmet, seg=40, parent=HLM, smooth=True); me = o.data.copy(); q = link(bpy.data.objects.new('W_helm_r', me), None, HLM); q.scale = (.13, 1.055, .925)
HLM.rotation_euler = (R(-8), 0, 0)
JG = empty('W_jenggot', (0, 0, 0), hd)
for i in range(11): a = R(-62 + 12.4 * i); sphere('W_jg', (.205 * math.sin(a), -.185 * math.cos(a) - .010, -.135 - .055 * math.cos(a)), .058, M_jgt, sz=1.25, seg=16, parent=JG)
for i in range(5): sphere('W_jg2', (.05 * (i - 2), -.185, -.235 - .03 * (2 - abs(i - 2))), .055, M_jgt, sz=1.3, seg=16, parent=JG)
for s in (-1, 1): sphere('W_kms', (s * .045, -.247, -.062), .030, M_jgt, sx=1.6, sy=.5, sz=.6, seg=14, parent=JG).rotation_euler = (0, R(16 * s), 0); 
spans(JG, [(T_SPL - .05, S['S03'])])
POS['nungguB'] = dict(POS['nungguB'], spine=(14, 0, 0), neck=(2, 11, 0))
POS.update({
 'makan': dict(shL=(-52, -16, 0), elL=(-68, 0, 0), shR=(-60, 10, 0), elR=(-105, 0, 0), spine=(2, 0, 0)),
 'lemparA': dict(shL=(-52, -16, 0), elL=(-68, 0, 0), shR=(-60, -20, 0), elR=(-110, 0, 0), spine=(7, 0, 6)),
 'lemparB': dict(shL=(-52, -16, 0), elL=(-68, 0, 0), shR=(-165, -28, 0), elR=(-60, 0, 0), spine=(-7, 0, -8)),
 'bangga': dict(shL=(8, 38, 0), shR=(8, -38, 0), elL=(-10, -88, 0), elR=(-10, 88, 0), spine=(-6, 0, 0), neck=(-4, 0, 0)),
 'icip': dict(shL=(-52, -16, 0), elL=(-68, 0, 0), shR=(-72, 22, 0), elR=(-108, 0, 0), spine=(3, 0, 0), neck=(4, 0, 0)),
 'mual': dict(shL=(-40, -10, 0), elL=(-50, 0, 0), shR=(-60, -30, 0), elR=(-60, 0, 0), spine=(-8, 0, 0), neck=(-6, 8, 0)),
 'sambungA': dict(shL=(-72, -14, 0), shR=(-92, 16, 0), elL=(-26, 0, 0), elR=(-40, 0, 0), spine=(10, 0, 0), neck=(6, 0, 0)),
 'sambungB': dict(shL=(-70, -16, 0), shR=(-78, 18, 0), elL=(-28, 0, 0), elR=(-26, 0, 0), spine=(13, 0, 0), neck=(8, 0, 0)),
 'cklA': dict(spine=(-4, 0, 0), shL=(-140, -8, 0), shR=(-130, 10, 0), elL=(-30, 0, 0), elR=(-35, 0, 0)),
 'cklB': dict(spine=(26, 0, 0), shL=(-62, -10, 0), shR=(-52, 10, 0), elL=(-12, 0, 0), elR=(-16, 0, 0), hipL=(-26, 0, 0), knL=(40, 0, 0), hipR=(-18, 0, 0), knR=(32, 0, 0), pz=-.03),
 'tidur': dict(shL=(-34, -10, 0), elL=(-60, 0, 0), shR=(-34, 10, 0), elR=(-60, 0, 0), spine=(-6, 0, 0), neck=(10, 14, 0), hipL=(-80, 6, 0), hipR=(-80, -6, 0), knL=(28, 0, 0), knR=(28, 0, 0), pz=-.345),
 'tangga': dict(shR=(-124, -4, 0), elR=(-8, 0, 0), shL=(-20, 26, 0), elL=(-50, 0, 0), spine=(3, 0, 0), neck=(-6, 0, -14)),
 'tanggaB': dict(shR=(-132, 5, 0), elR=(-10, 0, 0), shL=(-20, 26, 0), elL=(-50, 0, 0), spine=(4, 0, 0), neck=(-6, 0, -14)),
 'nengadah': dict(shL=(-70, 18, 0), shR=(-70, -18, 0), elL=(-50, 0, 0), elR=(-50, 0, 0), neck=(-18, 0, 0), spine=(-5, 0, 0)),
 'pukul': dict(shL=(-20, 60, 0), shR=(-20, -60, 0), elL=(-60, 0, 0), elR=(-60, 0, 0), spine=(12, 0, 0), neck=(14, 0, 0), hipL=(-48, 0, 0), hipR=(-48, 0, 0), knL=(86, 0, 0), knR=(86, 0, 0), pz=-.12),
 'ketok': dict(shR=(-105, -46, 0), elR=(-118, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(-3, 0, 0)),
})
# --- S01 makan durian, lempar biji ke belakang
DP = belah('W_dp', (0, 0, 0), s=.92); DP.parent = J['spine']; DP.location = (-.02, -.255, .13); DP.rotation_euler = (R(-38), 0, 0); spans(DP, [(0, T_BLK + .15), (T_('S22', 'dan') - .05, S['S23'])])
DJ = belah('W_dj', (0, 0, 0), s=.92, bagus=False); DJ.parent = J['spine']; DJ.location = (-.02, -.255, .13); DJ.rotation_euler = (R(-38), 0, 0); spans(DJ, [(T_RSA - .1, S['S04'])])
PG = sphere('W_pongge', (0, -.03, -.09), .036, M_bj, sx=.8, sy=.8, sz=1.2, seg=16, parent=J['handR']); spans(PG, [(0, T_LEP)])
cut(0, 'makan', (-.45, -1.0), 0); eye(0, 'senang'); go(T_LMP - .28, 'lemparA', .18); go(T_LMP, 'lemparB', .16); eye(T_LMP, 'senang'); T_c1 = T_LEP + .42
cut(T_PNY - .05, 'bangga', (-.52, .20), 14); eye(T_PNY - .05, 'senang'); go(T_('S01', 'pohon') - .05, 'sorak', .24)
# --- S02 nunggu, jadi kakek
BK = empty('BANGKU', (-.80, -.35, 0)); cyl('BK_a', (0, 0, .235), .15, .035, M_tbl2, seg=24, parent=BK)
for k in range(3): cyl('BK_k', (.10 * math.cos(k * 2.1), .10 * math.sin(k * 2.1), 0), .017, .24, M_tbl2, seg=8, parent=BK)
spans(BK, [(S['S02'], S['S03']), (S['S18'], T_JTH - .1)]); cut(S['S02'], 'nunggu', (-.80, -.35), 16); eye(S['S02'], 'buka'); go(T_('S02', 'lama') - .1, 'nungguB', .5); eye(T_('S02', 'lama'), 'merem'); mouth(T_('S02', 'lama') + .25, T_('S02', 'Kamu'), 'datar')
cut(T_SPL - .05, 'nunggu', (-.80, -.35), 16); eye(T_SPL - .05, 'kaget'); go(T_('S02', 'tahun') - .05, 'nungguB', .4); eye(T_('S02', 'tahun') + .2, 'merem')
# --- S03 dicicip, hambar
cut(S['S03'], 'nengadah', (-.55, -.65), 10); eye(S['S03'], 'senang'); cut(T_RSA - .1, 'icip', (-.30, -1.05), 0); eye(T_RSA - .1, 'buka'); go(T_('S03', 'belum') + .05, 'mual', .2); eye(T_('S03', 'belum') + .05, 'merem'); mouth(T_('S03', 'belum') + .05, T_('S03', 'seenak') - .02, 'datar'); go(T_('S03', 'durian'), 'heran', .25); eye(T_('S03', 'seenak'), 'kiri')
# --- S04 pohon juara
cut(S['S04'], 'liatatas', (XJ - .55, -.95), 18); eye(S['S04'], 'buka'); go(T_('S04', 'pohon'), 'tunjuk', .3); cut(T_('S04', 'buahnya') - .1, 'nengadah', (XJ + .55, -.85), -16); eye(T_('S04', 'buahnya') - .1, 'senang'); go(T_('S04', 'enak') - .15, 'sorak', .25)
# --- S05
cut(S['S05'], 'pinggang', (XJ - .55, -.55), 24); eye(S['S05'], 'buka'); cut(T_('S05', 'terus') - .05, 'sambungA', (XG - .22, -.10), 20); eye(T_('S05', 'terus') - .05, 'buka'); go(T_IN - .2, 'sambungB', .22); eye(T_IN + .1, 'senang')
# --- S06
cut(S['S06'], 'pinggang', (XG - .34, -.02), 14); eye(S['S06'], 'buka'); go(T_NYT, 'pamer', .3); eye(T_NYT, 'senang'); cut(T_SMB - .08, 'jelasin', (XG - .36, -.04), 10); eye(T_SMB - .08, 'buka'); go(T_('S06', 'sambung') - .05, 'tunjuk', .25); eye(T_('S06', 'sambung'), 'senang')
# --- S07
cut(S['S07'], 'liatatas', (-.75, -.35), 24); eye(S['S07'], 'buka'); go(T_EMP - .1, 'sorak', .25); eye(T_EMP, 'senang')
# --- S08 hujan
cut(S['S08'], 'heran', (XA - .85, .55), 22, .0); eye(S['S08'], 'buka'); go(T_NGG - .1, 'kaget', .2); eye(T_NGG - .1, 'kaget'); go(T_AK8 + .1, 'heran', .3); mouth(T_BSK, S['S09'], 'o')
# --- S09 gundukan
CK = cangkul('CKL'); CK.scale = (.85,) * 3; hold(CK, J, 'R', (0, -.03, .16), (-18, 0, 0)); spans(CK, [(S['S09'], T_GND + .3)])
cut(S['S09'], 'cklA', (XA - 1.05, .10), 78); eye(S['S09'], 'buka'); t = S['S09'] + .22; k = 0
while t < T_GND - .5: go(t, 'cklB' if k % 2 == 0 else 'cklA', .22); t += .30; k += 1
cut(T_TRN - .1, 'pinggang', (XA - 1.02, .22), 14, .10); eye(T_TRN - .1, 'senang'); go(E['S09'] - .4, 'sorak', .25)
# --- S10
cut(S['S10'], 'liatatas', (-.85, -.45), 24); eye(S['S10'], 'buka'); go(T_GDE - .05, 'sorak', .25); eye(T_GDE, 'senang'); cut(T_BNG - .3, 'diri', (0, 40), 0)
# --- S11
cut(S['S11'], 'heran', (.12, -1.15), -8); eye(S['S11'], 'buka'); headk([(S['S11'], (0, 0, 0)), (T_('S11', 'nggak') - .02, (0, 0, 0)), (T_('S11', 'nggak') + .2, (0, 0, 15)), (T_('S11', 'nggak') + .42, (0, 0, -15)), (T_('S11', 'nggak') + .66, (0, 0, 0))]); cut(T_DIA - .06, 'tunjuk', (.35, -.90), 0); eye(T_DIA, 'buka')
# --- S12
cut(S['S12'], 'liatatas', (.05, -.95), 18); eye(S['S12'], 'buka'); cut(T_('S12', 'baru') - .1, 'diri', (0, 40), 0)
# --- S13 tidur di bawah pohon
cut(S['S13'], 'tidur', (.12, -.42), -10); eye(S['S13'], 'merem'); mouth(S['S13'], S['S14'], 'datar'); cut(S['S14'], 'diri', (0, 40), 0); eye(S['S14'], 'senang')
# --- S17 naik tangga bawa kuas
LD = empty('TANGGA', (QA.x - .54, QA.y + .10, 0)); LD.rotation_euler = (0, 0, R(20)); LD.scale = (1, 1, .77); rbox('TG_a', (.56, .46, .05), (0, 0, .395), M_tbl2, LD, .012)
for sx in (-.23, .23):
    for sy in (-.18, .18): rbox('TG_k', (.05, .05, .40), (sx, sy, .19), M_tbl2, LD, .008)
rbox('TG_p', (.50, .03, .06), (0, -.18, .17), M_tbl2, LD, .006)
spans(LD, [(S['S17'], S['S18'])])
KU = empty('KUAS'); cyl('KU_g', (0, 0, -.14), .010, .15, M_kuasG, seg=12, parent=KU); cyl('KU_l', (0, 0, -.165), .012, .03, M_besi, seg=12, parent=KU); cyl('KU_b', (0, 0, -.225), .003, .065, M_kuas, seg=14, r2=.016, parent=KU, smooth=True); KU.scale = (1.5,) * 3; hold(KU, J, 'R', (0, -.03, -.04), (-14, 0, 0)); spans(KU, [(S['S17'], S['S18'])])
cut(S['S17'], 'gantung', (.12, -1.15), 8); eye(S['S17'], 'buka'); T_TG = T_('S17', 'kamu') - .06; cut(T_TG, 'tangga', (LD.location.x, LD.location.y), 62, .37); eye(T_TG, 'senang'); t = T_TG + .2; k = 0
while t < S['S18'] - .3: go(t, 'tanggaB' if k % 2 == 0 else 'tangga', .22); t += .26; k += 1
GB2 = gerombol('BUNGA_A2', tuple(QA), 7, 1.45, .10, 1); spans(GB2, [(S['S17'], S['S18'])]); serbuk(18, T_TG + .3, S['S18'], DA, None, .06, .8, 21)
# --- S18 nunggu buah, jatuh sendiri
cut(S['S18'], 'nunggu', (-.80, -.35), 16); eye(S['S18'], 'buka'); go(T_('S18', 'nunggu') + .1, 'nungguB', .5); eye(T_('S18', 'nunggu') + .1, 'merem'); mouth(T_('S18', 'buahnya'), T_('S18', 'mateng'), 'datar')
JT = empty('JATUH1', (.28, -.62, 1.95)); JTb = duri('JT_b', (0, 0, -DR * 1.95), 1.1, parent=JT); spans(JT, [(S['S18'], S['S19'])]); T_F1 = T_JTH + .05
for t, z_, rx in ((T_F1, 1.95, 0), (T_F1 + .42, .36, 10), (T_F1 + .56, .50, 26), (T_F1 + .70, .345, 40), (T_F1 + .9, .34, 46)): key(JT, 'location', t, (.28 + (t - T_F1) * .15, -.62 - (t - T_F1) * .1, z_), ip='SINE', ease='EASE_IN' if t == T_F1 else 'EASE_IN_OUT'); key(JT, 'rotation_euler', t, (R(rx * .4), R(rx * .5), 0), ip='SINE')
puffs('FX_jt', T_F1 + .42, (.34, -.68, .06), M_dust, 10, .2, .8, .045, .38); cut(T_JTH - .1, 'kaget', (-.85, -.25), 20); eye(T_JTH - .1, 'kaget'); go(T_F1 + .55, 'sorak', .25); eye(T_F1 + .55, 'senang')
# --- S19-S21 BRUK
WX, WY = QC.x - .02, QC.y - .02; cut(S['S19'], 'bangga', (WX, WY), 0); eye(S['S19'], 'senang'); go(T_('S19', 'nunggu'), 'nengadah' if False else 'pinggang', .3); cut(T_KRN + .02, 'pinggang', (WX, WY), 0); eye(T_KRN + .02, 'kiri'); mouth(T_BRK - .3, T_BRK, 'datar')
HP = 1.425; F0 = T_BRK - .30; JB_ = empty('JATUH2', tuple(QC)); duri('JB_b', (0, 0, -DR * 1.95), 1.15, parent=JB_); spans(JB_, [(S['S18'], S['S22'])])
for i in range(9): key(JB_, 'rotation_euler', T_('S19', 'pohonnya') + .08 * i, (0, R((4 + i * .8) * (-1) ** i), 0), ip='SINE')
zb = lambda z_: z_ + DR * 1.95 + DR * 1.35
for t, p, a, e in ((F0, tuple(QC), 0, 'EASE_IN'), (T_BRK, (WX, WY, zb(HP)), 0, 'EASE_OUT'), (T_BRK + .06, (WX + .01, WY - .01, zb(HP - .13)), 4, 'EASE_OUT'), (T_BRK + .24, (WX + .42, WY - .22, zb(HP + .22)), 70, 'EASE_IN'), (T_BRK + .56, (WX + .72, WY - .30, zb(-.02)), 150, 'EASE_OUT'), (T_BRK + .68, (WX + .80, WY - .32, zb(.08)), 175, 'EASE_IN'), (T_BRK + .80, (WX + .86, WY - .33, zb(-.02)), 190, 'EASE_OUT')):
    c = Vector(p) - Vector((0, 0, DR * 1.95)); rt = R(a); q = c + Vector((math.sin(rt) * DR * 1.95, 0, math.cos(rt) * DR * 1.95)); key(JB_, 'location', t, tuple(q), ip='SINE' if t > F0 else 'QUAD', ease=e); key(JB_, 'rotation_euler', t, (0, rt, 0), ip='SINE')
raw(T_BRK - .02, 'pinggang'); raw(T_BRK + .07, 'pukul'); raw(T_BRK + .30, 'pukul'); raw(T_BRK + .5, 'heran'); _lp[0] = 'heran'; eye(T_BRK - F1, 'merem'); eye(T_BRK + .28, 'kaget'); mouth(T_BRK, S['S21'], 'o')
for t, s in ((T_BRK - F1, (1, 1, 1)), (T_BRK + .06, (1.10, 1.10, .84)), (T_BRK + .20, (.95, .95, 1.07)), (T_BRK + .32, (1, 1, 1))): key(J['root'], 'scale', t, s, ip='SINE')
puffs('FX_brk', T_BRK, (WX, WY - .1, HP + .02), M_bin, 10, .30, .55, .030, .50, seed=4); puffs('FX_brk2', T_BRK + .56, (WX + .75, WY - .35, .05), M_dust, 10, .18, .7, .045, .35)
PSG = empty('PUSING', (WX, WY, 1.62))
def bintang_mesh():
    me = bpy.data.meshes.new('bintang5'); bm = bmesh.new(); f = [bm.verts.new((.055 * (1 if k % 2 == 0 else .45) * math.sin(k * math.pi / 5), -.010, .055 * (1 if k % 2 == 0 else .45) * math.cos(k * math.pi / 5))) for k in range(10)]; c1, c2 = bm.verts.new((0, -.028, 0)), bm.verts.new((0, .012, 0))
    for k in range(10): bm.faces.new((f[k], f[(k + 1) % 10], c1)); bm.faces.new((f[(k + 1) % 10], f[k], c2))
    bm.to_mesh(me); bm.free(); me.materials.append(M_bin); return me
MBN = bintang_mesh()
for k in range(5): a = 2 * math.pi * k / 5; inst('PS_b', MBN, (.34 * math.cos(a), .34 * math.sin(a), 0), 1, a + math.pi / 2, PSG)
spans(PSG, [(T_BRK + .28, S['S21'] + .75)]); key(PSG, 'rotation_euler', T_BRK, (0, 0, 0), ip='LINEAR'); key(PSG, 'rotation_euler', S['S22'], (0, 0, R(560)), ip='LINEAR')
go(T_('S21', 'pakai') - .1, 'ketok', .22); eye(S['S21'] + .1, 'senang')
for i in range(3): t = T_('S21', 'helm') - .05 + .16 * i; key(J['elR'], 'rotation_euler', t, (R(-118 + (12 if i % 2 else 0)), 0, 0), ip='SINE')
# --- S22 dibuka
MJ = empty('MEJA', (.05, -1.05, 0)); rbox('MJ_a', (1.10, .46, .05), (0, 0, .47), M_tbl2, MJ, .012)
for sx in (-.47, .47):
    for sy in (-.17, .17): rbox('MJ_k', (.05, .05, .46), (sx, sy, .23), M_tbl2, MJ, .008)
spans(MJ, [(S['S22'], T_('S22', 'dan') - .05)]); UT = duri('UTUH', (.05, -1.08, .67), 1.35, (78, 0, 12)); spans(UT, [(S['S22'], T_BKA + .10)]); T_OP = T_BKA + .10
for s in (-1, 1):
    b = belah('BLH', (.05 + s * .05, -1.10, .66), (-52, 0, 0), 1.12); spans(b, [(T_OP, T_('S22', 'dan') - .05)]); key(b, 'location', T_OP, (.05 + s * .05, -1.10, .70), ip='SINE'); key(b, 'location', T_OP + .28, (.05 + s * .165, -1.10, .655), ip='SINE'); key(b, 'rotation_euler', T_OP, (R(-52), 0, R(-s * 50)), ip='SINE'); key(b, 'rotation_euler', T_OP + .28, (R(-52), 0, R(s * 6)), ip='SINE')
cut(S['S22'], 'sambungB', (.05, -.55), 0); eye(S['S22'], 'buka'); go(T_OP, 'pamer', .2); eye(T_OP, 'senang'); cut(T_('S22', 'dan') - .05, 'makan', (-.15, -1.15), 0); eye(T_('S22', 'dan') - .05, 'senang'); go(T_('S22', 'rasanya') + .05, 'icip', .2); go(T_('S22', 'manis') + .1, 'sorak', .25)
# --- S23-S24
cut(S['S23'], 'sorak', (-.55, -1.25), 4); eye(S['S23'], 'senang'); go(T_('S23', 'bikin'), 'pamer', .3); go(T_('S23', 'durian') - .05, 'sorak', .25)
cut(S['S24'], 'jelasin', (-.10, -1.45), 0); eye(S['S24'], 'buka'); go(T_('S24', 'paling'), 'tunjuk', .3); go(T_('S24', 'daerah'), 'heran', .3); eye(T_('S24', 'daerah'), 'kiri'); t = T_('S24', 'Tulis') - .05; eye(t, 'senang'); go(t, 'dadah1', .25); t += .3; k = 0
while t < DUR: raw(t, 'dadah2' if k % 2 == 0 else 'dadah1'); t += .32; k += 1
for i, (x, y) in enumerate(((.95, -1.15), (-1.15, -1.0))):                 # keranjang hasil panen di akhir
    kr = empty('PANEN', (x, y, 0)); cyl('PN_k', (0, 0, 0), .24, .22, M_bamboo, seg=26, r2=.31, parent=kr, smooth=True); cyl('PN_t', (0, 0, .215), .325, .03, M_tbl2, seg=26, parent=kr)
    for q, (a, r_, z_) in enumerate(((0, .15, .30), (2.1, .15, .30), (4.2, .15, .30), (1.0, .02, .47))): duri('PN_d', (r_ * math.cos(a), r_ * math.sin(a), z_), .98, (random.uniform(50, 100), 0, random.uniform(0, 360)), kr)
    spans(kr, [(S['S23'], DUR + 1)])
lit('LGT_klw', (QB.x - .1, QB.y - 1.5, 1.95), 12, 0, [(T_('S15', 'lain') + .1, S['S16'])], color=(.80, .88, 1.0), rad=.3)
lit('LGT_tangga', (QA.x + .15, QA.y - 1.5, 1.75), 16, 0, [(S['S17'], S['S18'])], color=(.80, .88, 1.0), rad=.3)
spans(HAT, [(0, S['S13']), (T_('S22', 'Pas'), DUR + 1)]); spans(HLM, [(S['S18'], S['S22'])]); spans(SNT, [(S['S17'], S['S18'])]); M_snt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.2
key(sl, 'energy', 0.0, 0.0, ip='CONSTANT'); key(sl, 'energy', S['S17'], 40, ip='CONSTANT'); key(sl, 'energy', S['S18'], 0.0, ip='CONSTANT')
# mulut ikut kata, kedip, napas
VO = {'a': 'buka', 'e': 'buka', 'i': 'lebar', 'o': 'o', 'u': 'o'}; ev = [(0.0, 'senyum')]
for sid, w_, a, b in WORDS:
    v = [ch for ch in w_.lower() if ch in VO]; a += OFFSET; b += OFFSET; n = max(1, len(v)); d = (b - a) / n
    for i, ch in enumerate(v): ev += [(a + i * d, VO[ch]), (a + (i + .72) * d, 'senyum')]
for a, b, n in MUTE: ev = [e_ for e_ in ev if not a <= e_[0] < b] + [(a, n), (b, 'senyum')]
last = None
for t, n in sorted(ev):
    if n != last: TK['face_set'](FC_, 'mulut', t, 'mulut_' + n); last = n
EYES.sort(); t = 1.3; random.seed(6)
while t < DUR - 1:
    cur = [n for a, n in EYES if a <= t][-1]; nx = min([a for a, n in EYES if a > t] + [DUR])
    if cur == 'buka' and nx - t > .2: TK['face_set'](FC_, 'mata', t, 'mata_merem'); TK['face_set'](FC_, 'mata', t + .10, 'mata_buka')
    t += random.uniform(2.0, 3.6)
t = 0.0; k = 0
while t < DUR: v = .014 * (k % 2); key(J['spine'], 'scale', t, (1 - v, 1 - v, 1 + v), ip='SINE'); t += .7; k += 1

# ================================================================ waktu siang-malam
STAGE['hujan'] = dict(top=(0.22, 0.30, 0.42), hor=(0.50, 0.58, 0.66), aw=(.62, .67, .74), gr=(0.26, 0.36, 0.16), bg=0.85, sc_=(0.85, 0.92, 1.0), se=1.9, az=20, el=60, fe=55, fc=(0.85, 0.92, 1.0))
stage(0, 'siang'); stage(S['S02'], 'pagi', ip='LINEAR'); stage(T_('S02', 'lama'), 'siang', ip='LINEAR'); stage(T_('S02', 'Kamu') + .1, 'emas', ip='LINEAR'); stage(T_SPL - .06, 'siang', az=10); stage(S['S04'], 'siang', az=30); stage(T_('S05', 'terus') - .05, 'siang', az=20, el=38, fe=70)
stage(S['S07'], 'pagi', ip='LINEAR'); stage(T_EMP, 'siang', ip='CONSTANT'); stage(S['S08'], 'hujan'); stage(T_TRN - .1, 'hujan', se=2.6, bg=1.0); stage(S['S10'], 'siang'); stage(S['S12'], 'emas', ip='LINEAR', az=60, el=14); stage(T_('S12', 'baru') - .1, 'senja', ip='LINEAR'); stage(T_MLM - .1, 'malam', ip='LINEAR', se=1.8, fe=60)
stage(S['S13'], 'malam', se=1.9, fe=65); stage(T_KLW - .1, 'malam', se=1.9, fe=70); stage(S['S17'], 'malam', se=2.0, fe=95); stage(S['S18'], 'siang'); stage(S['S19'], 'siang', az=28, el=52); stage(S['S22'], 'siang', az=30, el=44); stage(S['S23'], 'emas', se=3.8, fe=80, bg=.78, el=30)
apply_stage()
SG = empty('BINTANG', (0, 0, -9)); ic = bpy.data.meshes.new('bintang'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0); bm.to_mesh(ic); bm.free(); ic.materials.append(M_star); random.seed(41)
for i in range(260):
    az_, el_ = random.uniform(-70, 70), random.uniform(6, 62); D_ = 900; o = bpy.data.objects.new('STR', ic); link(o, None, SG); o.location = (D_ * math.sin(R(az_)) * math.cos(R(el_)), D_ * math.cos(R(az_)) * math.cos(R(el_)), D_ * math.sin(R(el_)) + 9); s = random.uniform(.7, 1.9); o.scale = (s, s, s); o.visible_shadow = False
sphere('BULAN', (900 * math.sin(R(9)) * math.cos(R(17)), 900 * math.cos(R(9)) * math.cos(R(17)), 900 * math.sin(R(17))), 46, M_moon, seg=30, parent=SG).visible_shadow = False
spans(SG, [(T_MLM - .1, S['S18'])])

# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
def off(p, dx, dy, dz): return (p[0] + dx, p[1] + dy, p[2] + dz)
cam_d.lens = 32; cam_d.clip_start = .03; w_ = T_
SH(0, T_c1, (-.10, -3.05, 1.12), (-.36, -.8, .92), (-.12, -2.85, 1.10), (-.36, -.8, .94), 5.6)
SH(T_c1, T_PNY - .05, (.30, -1.10, .40), (.02, 0, .13), (.24, -.92, .34), (.02, 0, .14), 4.0)
SH(T_PNY - .05, S['S02'], (.50, -2.75, .80), (-.22, .1, .62), (.44, -2.45, .80), (-.22, .1, .66), 5.6)
SH(S['S02'], w_('S02', 'lama') - .1, (.10, -3.0, .95), (-.48, 0, .62), (.08, -2.8, .92), (-.48, 0, .62), 5.6)
SH(w_('S02', 'lama') - .1, T_SPL - .05, (-.15, -2.25, .75), (-.62, -.2, .62), (-.18, -2.05, .73), (-.62, -.2, .62), 5.6)
SH(T_SPL - .05, S['S03'], (.10, -4.6, 1.15), (-.22, 0, 1.45), (.10, -4.9, 1.20), (-.20, 0, 1.55), 8)
SH(S['S03'], T_RSA - .1, (.25, -3.2, .85), (-.24, -.2, 1.42), (.20, -3.0, .85), (-.24, -.2, 1.46), 5.6)
SH(T_RSA - .1, w_('S03', 'seenak') - .05, (-.12, -2.75, 1.05), (-.30, -1.0, .92), (-.16, -2.5, 1.04), (-.30, -1.0, .94), 5.6)
SH(w_('S03', 'seenak') - .05, S['S04'], (.10, -2.05, 1.12), (-.30, -1.1, .98), (.06, -1.95, 1.10), (-.30, -1.1, 1.0), 5.6)
SH(S['S04'], w_('S04', 'buahnya') - .1, (XJ + .35, -5.2, 1.10), (XJ - .05, 0, 1.65), (XJ + .30, -4.8, 1.05), (XJ - .05, 0, 1.70), None)
SH(w_('S04', 'buahnya') - .1, S['S05'], (XJ + .10, -3.05, .95), (XJ + .20, -.3, 1.55), (XJ + .05, -2.85, .95), (XJ + .20, -.3, 1.60), 5.6)
SH(S['S05'], w_('S05', 'terus') - .05, tuple(RT0 + Vector((-.22, -1.05, .10))), tuple(RT0 + Vector((-.02, 0, -.02))), tuple(RT0 + Vector((-.18, -.92, .08))), tuple(RT0 + Vector((-.02, 0, -.04))), 5.6)
SH(w_('S05', 'terus') - .05, T_TMP - .12, (XG - .10, -2.75, 1.25), (XG - .04, -.35, .95), (XG - .08, -2.55, 1.22), (XG - .04, -.35, .96), 5.6)
SH(T_TMP - .12, S['S06'], (XG - .06, -1.75, 1.08), (XG - .03, -.58, .93), (XG - .04, -1.55, 1.04), (XG - .02, -.58, .92), 5.6)
SH(S['S06'], T_NYT, (XG - .10, -1.95, 1.08), (XG - .06, -.58, 1.0), (XG - .08, -1.78, 1.08), (XG - .05, -.58, 1.03), 5.6)
SH(T_NYT, T_SMB - .08, (XG + .05, -2.75, 1.18), (XG - .04, -.35, 1.02), (XG + .04, -2.55, 1.16), (XG - .04, -.35, 1.04), 5.6)
SH(T_SMB - .08, S['S07'], (XG - .05, -2.75, 1.20), (XG - .10, -.3, 1.02), (XG - .05, -2.5, 1.16), (XG - .08, -.3, 1.03), 5.6)
SH(S['S07'], T_EMP - .1, (.55, -3.0, .80), (-.22, 0, .72), (.52, -3.2, .85), (-.22, 0, .82), 5.6)
SH(T_EMP - .1, S['S08'], (.15, -3.9, .95), (-.20, 0, 1.15), (.15, -3.7, .95), (-.20, 0, 1.18), 8)
SH(S['S08'], T_NGG - .1, (XA + .45, -4.4, 1.05), (XA - .12, .2, .72), (XA + .40, -4.1, 1.0), (XA - .12, .2, .66), 8)
SH(T_NGG - .1, T_AK8, (XA + .55, -3.1, .75), (XA - .15, .1, .18), (XA + .45, -2.9, .62), (XA - .12, .1, .08), 8)
SH(T_AK8, S['S09'], (XA + .35, -2.2, .05), (XA, 0, -.22), (XA + .25, -2.45, .25), (XA, 0, .05), 5.6)
SH(S['S09'], w_('S09', 'di') - .1, (XA + .35, -3.5, 1.15), (XA - .30, .1, .58), (XA + .32, -3.3, 1.12), (XA - .28, .1, .60), 8)
SH(w_('S09', 'di') - .1, T_TRN - .1, (XA + .55, -3.7, 1.0), (XA, .1, .72), (XA + .48, -3.4, .95), (XA, .1, .62), 8)
SH(T_TRN - .1, S['S10'], (XA + .10, -4.6, 1.25), (XA - .12, .1, .74), (XA + .05, -4.3, 1.15), (XA - .12, .1, .72), 8)
SH(S['S10'], T_BNG - .3, (.55, -4.6, 1.05), (-.15, 0, 1.45), (.50, -5.2, 1.15), (-.10, 0, 1.75), 8)
SH(T_BNG - .3, S['S11'], off(QA, .42, -1.10, -.10), off(QA, .02, 0, -.12), off(QA, .30, -.88, -.12), off(QA, .01, 0, -.13), 4.0)
SH(S['S11'], T_DIA - .06, (.10, -3.0, 1.20), (-.05, -.6, 1.22), (.06, -2.75, 1.18), (-.05, -.6, 1.24), 5.6)
SH(T_DIA - .06, w_('S11', 'pohon') - .05, (1.05, -5.9, 1.30), (1.15, 0, 1.75), (1.05, -5.6, 1.30), (1.15, 0, 1.75), None)
SH(w_('S11', 'pohon') - .05, S['S12'], off(QA, .40, -.98, -.16), off(QA, .06, 0, -.13), off(QA, .32, -.84, -.17), off(QA, .05, 0, -.14), 5.6)
SH(S['S12'], w_('S12', 'baru') - .1, (.65, -3.6, 1.10), (-.18, -.2, 1.45), (.60, -3.4, 1.10), (-.18, -.2, 1.45), 8)
SH(w_('S12', 'baru') - .1, S['S13'], off(QA, -.10, -.80, -.24), off(QA, 0, 0, -.15), off(QA, -.06, -.62, -.24), off(QA, 0, 0, -.16), 4.0)
SH(S['S13'], w_('S13', 'jam') - .1, (.55, -2.85, .90), (.02, -.3, .62), (.50, -2.6, .88), (.02, -.3, .62), 5.6)
SH(w_('S13', 'jam') - .1, T_KLW - .25, (.62, -4.2, .85), (.15, 0, 1.9), (.60, -4.1, .85), (.18, 0, 2.1), None)
SH(T_KLW - .25, S['S14'], (-.40, -2.65, 1.55), (-.38, -1.2, 1.72), (-.40, -2.50, 1.55), (-.40, -1.3, 1.70), 5.6)
SH(S['S14'], T_MIN - .2, off(QA, .55, -1.75, -.10), off(QA, .22, 0, -.10), off(QA, .52, -1.6, -.12), off(QA, .16, 0, -.14), 5.6)
SH(T_MIN - .2, w_('S14', 'terus') - .05, off(QA, .22, -.92, -.20), off(QA, .12, 0, -.22), off(QA, .20, -.80, -.21), off(QA, .11, 0, -.23), 5.6)
SH(w_('S14', 'terus') - .05, S['S15'], tuple(HMN + Vector((.02, -.92, .06))), tuple(HMN + Vector((.02, 0, .05))), tuple(HMN + Vector((.05, -.80, .05))), tuple(HMN + Vector((.06, 0, .06))), 5.6)
SH(S['S15'], w_('S15', 'lain') + .1, (.85, -4.9, 1.45), (.70, 0, 1.78), (1.10, -4.7, 1.45), (.90, 0, 1.76), None)
SH(w_('S15', 'lain') + .1, S['S16'], off(QB, -.18, -1.10, -.18), off(QB, -.10, 0, -.20), off(QB, -.16, -.95, -.19), off(QB, -.09, 0, -.21), 5.6)
SH(S['S16'], S['S17'], off(QA, .42, -1.10, -.12), off(QA, 0, 0, -.16), off(QA, .30, -.95, -.14), off(QA, 0, 0, -.18), 4.0)
SH(S['S17'], T_TG, (.70, -3.1, 1.12), (.12, -.7, 1.10), (.66, -2.9, 1.10), (.12, -.7, 1.10), 5.6)
SH(T_TG, w_('S17', 'pakai') - .05, (QA.x + .10, QA.y - 3.1, 1.25), (QA.x - .28, QA.y, 1.16), (QA.x + .06, QA.y - 2.9, 1.25), (QA.x - .28, QA.y, 1.18), 5.6)
SH(w_('S17', 'pakai') - .05, S['S18'], off(QA, .22, -1.35, -.12), off(QA, -.16, 0, -.18), off(QA, .18, -1.2, -.12), off(QA, -.15, 0, -.18), 5.6)
SH(S['S18'], w_('S18', 'buahnya') - .05, (.55, -4.6, 1.10), (-.12, 0, 1.45), (.50, -4.3, 1.10), (-.12, 0, 1.45), 8)
SH(w_('S18', 'buahnya') - .05, T_JTH - .1, (.60, -2.6, 1.35), (.05, -.4, 1.95), (.55, -2.4, 1.35), (.05, -.4, 1.98), 5.6)
SH(T_JTH - .1, S['S19'], (.35, -3.6, .95), (-.18, -.3, .85), (.32, -3.4, .92), (-.18, -.3, .78), 8)
SH(S['S19'], w_('S19', 'bawah') - .05, (WX + .45, WY - 2.9, 1.05), (WX, WY, 1.10), (WX + .42, WY - 2.7, 1.05), (WX, WY, 1.10), 5.6)
SH(w_('S19', 'bawah') - .05, T_KRN - .02, off(QC, .38, -1.10, -.34), off(QC, 0, 0, -.22), off(QC, .30, -.92, -.32), off(QC, 0, 0, -.22), 4.0)
SH(T_KRN - .02, S['S21'], (WX + .22, WY - 3.2, 1.10), (WX + .10, WY, 1.25), (WX + .20, WY - 3.0, 1.05), (WX + .14, WY, 1.05), 5.6)
SH(S['S21'], S['S22'], (WX + .15, WY - 2.35, 1.22), (WX + .02, WY, 1.12), (WX + .12, WY - 2.1, 1.20), (WX + .02, WY, 1.14), 5.6)
SH(S['S22'], T_OP + .35, (.30, -2.75, 1.25), (.05, -.95, .82), (.26, -2.45, 1.22), (.05, -.95, .80), 5.6)
SH(T_OP + .35, w_('S22', 'dan') - .05, (.10, -2.15, 1.15), (.05, -1.08, .74), (.08, -1.98, 1.12), (.05, -1.08, .72), 4.0)
SH(w_('S22', 'dan') - .05, S['S23'], (.15, -2.95, 1.08), (-.14, -1.1, .96), (.12, -2.75, 1.08), (-.14, -1.1, .98), 5.6)
SH(S['S23'], S['S24'], (.55, -5.2, 1.40), (-.05, 0, 1.45), (.85, -6.4, 1.85), (.10, .5, 1.50), None)
SH(S['S24'], w_('S24', 'Tulis') - .1, (.15, -3.75, 1.05), (-.08, -1.2, .96), (.12, -3.4, 1.05), (-.08, -1.2, .98), 5.6)
SH(w_('S24', 'Tulis') - .1, DUR + .1, (.45, -5.2, 1.35), (0, .2, 1.20), (.80, -7.4, 2.3), (.12, 1.0, 1.42), None)
dof_keys(FOC)
open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'terpanjang', max(round(b - a, 2) for a, b in zip(CUTS, CUTS[1:] + [DUR])))
# tiap lokasi punya koleksi sendiri, cuma aktif waktu dipakai kamera
bpy.context.view_layer.update(); LOC = {k: bpy.data.collections.new('LOK_' + k) for k in ('KEBUN', 'JUARA', 'BIBIT', 'BELAH')}
for c_ in LOC.values(): sc.collection.children.link(c_)
for o in list(bpy.data.objects):
    rt_ = o
    while rt_.parent: rt_ = rt_.parent
    if o.name.startswith('W_') or rt_.name in ('WANN', 'W_rig', 'CAM_main', 'BINTANG', 'CAM_target', 'LGT_key') or sc.collection not in o.users_collection: continue
    x = rt_.matrix_world.translation.x if rt_ is not o else (o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8)).x if o.type in ('MESH', 'CURVE') and max(abs(v) for v in o.scale) > .01 else o.matrix_world.translation.x
    if rt_.name in ('SMB',): x = XG
    if rt_.name.startswith('XA'): x = XA
    if rt_.name.startswith(('RANTING', 'GUNTING', 'XJ')): x = XJ
    if o.name.startswith('XA_alir'): x = XA
    k = 'BIBIT' if x > 450 else 'BELAH' if x < -150 else 'JUARA' if x > 150 else 'KEBUN'
    sc.collection.objects.unlink(o); LOC[k].objects.link(o)
def lokasi(t):
    t += 1e-4; k = 'JUARA' if S['S04'] <= t < T('S05', 'terus') - .05 else 'BIBIT' if T('S05', 'terus') - .05 <= t < S['S07'] else 'BELAH' if S['S08'] <= t < S['S10'] else 'KEBUN'
    for n_, c_ in LOC.items():
        if c_.hide_render != (n_ != k): c_.hide_render = n_ != k
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '-0.15'))
render_main()
