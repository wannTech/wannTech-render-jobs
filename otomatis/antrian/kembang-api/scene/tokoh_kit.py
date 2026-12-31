"""tokoh_kit.py - kelas Tokoh + Emak (dari lift/scene/video.py)"""
class Tokoh:
    def __init__(s, no, kaos, celana, sepatu):
        s.J, s.F = TK['make_wann'](); s.l = None; k = '.%03d' % no
        for n, c in (('kaos', kaos), ('celana', celana), ('sepatu', sepatu)): bsdf_of(bpy.data.materials[n + k]).inputs['Base Color'].default_value = (*c, 1)
        bpy.data.objects['W_txt' + k].hide_render = True; s.k = k
    def raw(s, t, p, ip='BEZIER'):
        P_ = POS[p] if isinstance(p, str) else p
        for j in JN: TK['key'](s.J[j], 'rotation_euler', t, tuple(R(v) for v in P_.get(j, (0, 0, 0))), ip)
        TK['key'](s.J['pelvis'], 'location', t, (0, 0, .47 + P_.get('pz', 0)), ip)
    def cut(s, t, p, xy, head=0, z=0.0):
        t = max(t, 0)
        if s.l is not None: s.raw(t - F1, s.l, 'CONSTANT')
        s.raw(t, p); s.l = p; key(s.J['root'], 'location', t, (*xy, z), ip='CONSTANT'); key(s.J['root'], 'rotation_euler', t, (0, 0, R(head)), ip='CONSTANT')
    def go(s, t, p, d=.24): s.raw(t, s.l); s.raw(t + d, p); s.l = p
    def muka(s, t, m, mu): TK['face_set'](s.F, 'mata', t, 'mata_' + m); TK['face_set'](s.F, 'mulut', t, 'mulut_' + mu)
    def head(s, pts):
        for t, r_ in pts: TK['key'](s.J['head'], 'rotation_euler', t, tuple(R(v) for v in r_), 'BEZIER')
# Dwi: hijab + gamis pink panjang, sepatu putih
EM = Tokoh(1, (.90, .30, .48), (.90, .30, .48), (.95, .92, .88)); hE = EM.J['head']; M_das = bpy.data.materials['kaos.001']
M_hjb = new_mat('hijab', (.97, .66, .74), .72, spec=.25); M_cpt = new_mat('ciput', (.80, .22, .40), .75)
for o in bpy.data.objects:
    if o.name in ('W_hair.001', 'W_ear-1.001', 'W_ear1.001'): o.hide_render = True
    if o.name in ('W_armL.001', 'W_armR.001'): o.data.materials[1] = M_das                     # lengan panjang
def _hijab():
    import bmesh; me = bpy.data.meshes.new('DW_h'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=64, radius=1)
    A_, B_ = .185, .188; Z0 = -.022
    for v in bm.verts: x, y, z = v.co; v.co = (x * .278, y * (.268 if y < 0 else .290) + (.0 if y < 0 else 0), z * (.285 if z > 0 else .275))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < 0 and (v.co.x / A_) ** 2 + ((v.co.z - Z0) / B_) ** 2 < 1], context='VERTS')
    for v in bm.verts:                                                    # rapikan bibir lubang ke elips
        if v.is_boundary:
            k = math.sqrt((v.co.x / A_) ** 2 + ((v.co.z - Z0) / B_) ** 2); x, z = v.co.x / k, Z0 + (v.co.z - Z0) / k; v.co = (x, -.268 * math.sqrt(max(0, 1 - (x / .278) ** 2 - (z / (.285 if z > 0 else .275)) ** 2)), z)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new('DW_h', me), M_hjb); o.parent = hE
    pt_ = lambda a, q, d: (q * A_ * math.cos(a), -(.268 + d) * math.sqrt(max(0, 1 - (q * A_ * math.cos(a) / .278) ** 2 - ((Z0 + q * B_ * math.sin(a)) / (.285 if Z0 + q * B_ * math.sin(a) > 0 else .275)) ** 2)), Z0 + q * B_ * math.sin(a))
    tube('DW_b', [pt_(2 * math.pi * k / 48, 1.0, .0) for k in range(49)], .017, M_hjb, hE); tube('DW_c', [pt_(math.pi * (.12 + .76 * k / 30), .93, -.006) for k in range(31)], .014, M_cpt, hE)
_hijab()
q = lathe('DW_d', [(.120, .47), (.165, .42), (.205, .36), (.232, .29), (.240, .235), (.228, .230), (.19, .30), (.10, .40)], M_hjb, EM.J['spine'], (0, 0, 0), 56); q.scale = (1.0, .86, 1)
q = sphere('DW_d2', (0, -.085, .235), .150, M_hjb, sx=1.12, sy=.62, sz=.80, seg=36, parent=EM.J['spine'])
[sphere('DW_br', (.108 + .020 * math.cos(a), -.200, .252 + .020 * math.sin(a)), .013, M_pth, sy=.6, seg=12, parent=EM.J['spine']) for a in (2 * math.pi * k / 5 for k in range(5))]; sphere('DW_br', (.108, -.206, .252), .011, M_kun, seg=12, parent=EM.J['spine'])
NMT = empty('DW_n', (-.030, -.219, .252), EM.J['spine']); NMT.rotation_euler = (R(3), 0, 0); rbox('DW_n1', (.150, .012, .072), (0, 0, 0), M_pth, NMT, .012); tx('DWI', .062, new_mat('tinta_dwi', (.72, .06, .28), .6), NMT, (0, -.0085, -.001), ex=.002)
lathe('DW_s', [(.150, .14), (.180, .08), (.196, -.04), (.222, -.20), (.250, -.36), (.258, -.440), (.246, -.440), (.150, .0)], M_das, EM.J['pelvis'], (0, 0, 0), 52); lathe('DW_l', [(.244, -.375), (.254, -.375), (.265, -.440), (.252, -.446)], M_hjb, EM.J['pelvis'], (0, 0, 0), 52)
for i in range(16): a = 2 * math.pi * i / 16; sphere('DW_f', (.249 * math.cos(a), .249 * math.sin(a), -.31), .013, M_pth, seg=10, parent=EM.J['pelvis'])
def genggam2(root, head, tL, tR, dasar):                                  # kayak genggam, tapi siku dihukum kalau masuk badan
    P_ = dict(dasar); B_ = Matrix.Translation((root[0], root[1], root[2] + .47 + P_.get('pz', 0) + .03)) @ Matrix.Rotation(R(head), 4, 'Z') @ Euler(tuple(R(v) for v in P_['spine'])).to_matrix().to_4x4()
    for k, s_, tg in (('L', -1, Vector(tL)), ('R', 1, Vector(tR))):
        rnd = random.Random(5); S0 = Matrix.Translation((s_ * .165, 0, .30)); tl = B_.inverted() @ tg
        def gal(q):
            A_ = S0 @ Euler((R(q[0]), R(q[1]), 0)).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -.16)); el = A_.translation; M_ = A_ @ Euler((R(q[2]), 0, R(q[3]))).to_matrix().to_4x4()
            h_ = M_ @ Vector((0, -.01, -.19)); m_ = (el + h_) / 2
            return (h_ - tl).length + max(0, .17 - s_ * el.x) + max(0, .150 + m_.y) + .00005 * (abs(q[1]) + abs(q[3])) + (1 if q[2] > 0 or q[2] < -125 or abs(q[1]) > 60 or abs(q[3]) > 80 else 0)
        best = [-60, s_ * -15, -50, 0]; e = gal(best); st = 40
        for i in range(6000):
            c = [v + rnd.gauss(0, st) for v in best]; g_ = gal(c)
            if g_ < e: best, e = c, g_
            if i % 500 == 499: st *= .6
        P_['sh' + k] = (best[0], best[1], 0); P_['el' + k] = (best[2], 0, best[3]); print('genggam2', k, 'sisa', round(e, 3), 'jarak tangan', round(((S0 @ Euler((R(best[0]), R(best[1]), 0)).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -.16)) @ Euler((R(best[2]), 0, R(best[3]))).to_matrix().to_4x4() @ Vector((0, -.01, -.19))) - tl).length, 3), [round(v) for v in best])
    return P_