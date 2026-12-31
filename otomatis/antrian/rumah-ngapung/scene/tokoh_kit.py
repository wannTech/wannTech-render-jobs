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
# Emak: sanggul, daster ungu bermotif, sandal
EM = Tokoh(1, (.62, .14, .42), (.72, .46, .30), (.95, .60, .08)); hE = EM.J['head']; M_rbe = new_mat('rambut_emak', (.050, .045, .050), .62, spec=.3)
sphere('EM_r', (0, .052, .050), .272, M_rbe, sx=1.02, sz=.98, seg=44, parent=hE); sphere('EM_c', (0, .13, .335), .125, M_rbe, seg=28, parent=hE); torus('EM_ci', .098, .020, M_kun, hE, (0, .10, .265)).rotation_euler = (R(70), 0, 0); [sphere('EM_p', (s_ * .118, -.155, .170), .098, M_rbe, sx=1.25, sy=.62, sz=.62, seg=24, parent=hE) for s_ in (-1, 1)]; [sphere('EM_a', (s_ * .252, -.02, -.055), .022, M_kun, seg=12, parent=hE) for s_ in (-1, 1)]
M_das = bpy.data.materials['kaos.001']; DS = lathe('EM_ds', [(.150, .12), (.182, .06), (.210, -.06), (.250, -.22), (.262, -.30), (.250, -.30), (.150, .0)], M_das, EM.J['pelvis'], (0, 0, 0), 44); lathe('EM_dl', [(.262, -.262), (.268, -.262), (.272, -.302), (.262, -.302)], M_kun, EM.J['pelvis'], (0, 0, 0), 44)
for i in range(22):                                                       # bunga kecil di daster
    a = i * 2.399; z = -.24 + (i % 6) * .055; r_ = lambda z: .186 + (.055 - z) * .235; q = sphere('EM_f', (r_(z) * math.cos(a), r_(z) * math.sin(a), z), .021, M_pth if i % 2 else M_kun, sx=1, sy=1, sz=1, seg=10, parent=EM.J['pelvis'])
[sphere('EM_f2', (x, y, z), .018, M_pth if i % 2 else M_kun, sy=.5, seg=10, parent=EM.J['spine']) for i, (x, y, z) in enumerate(((-.08, -.146, .10), (.07, -.146, .13), (-.02, -.148, .20), (.10, -.128, .24), (-.11, -.128, .22)))]
for o in list(EM.J['pelvis'].children):
    if o.name.startswith(('EM_ds', 'EM_dl', 'EM_f')): kecuali(o, DDK)
RDK = empty('ROKD', (0, 0, 0), EM.J['pelvis']); q = rbox('RD_a', (.43, .50, .19), (0, -.115, .005), M_das, RDK, .085); spans(RDK, DDK)
[sphere('RD_f', (x, y, .098), .019, M_pth if i % 2 else M_kun, sz=.5, seg=10, parent=RDK) for i, (x, y) in enumerate(((-.12, -.22), (.02, -.27), (.13, -.20), (-.05, -.18), (.09, -.30), (-.14, -.31)))]; [sphere('RD_f', (s_ * .214, y, z), .019, M_pth if s_ > 0 else M_kun, sx=.5, seg=10, parent=RDK) for s_ in (-1, 1) for y, z in ((-.25, .03), (-.12, -.02))]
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