"""walet_video.py - wann.jelasin: rumah walet. Gedung 3 lantai dibelah di y=0; ruang utama = lantai paling atas (z 0..H).
Tanah di z=GZ. Semua cue ikut kata VO lewat T()."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
os.environ.setdefault('WJ_VIEW', 'Standard'); os.environ.setdefault('WJ_WORLD', '0.6')
def inc(f, g): exec(compile(open(os.path.join(HERE, f), encoding='utf8').read(), f, 'exec'), g)
for _f in ('explainer_kit.py', 'scene_extras.py', 'wj_extras.py'): inc(_f, globals())
from mathutils import Matrix, Euler
R = math.radians
TK = {'sc': sc, 'fr': fr, 'FPS': FPS, 'HERE': HERE, 'FACE': HERE + '/face/', '__name__': 'toy'}; inc('toy_kit.py', TK)
NAT = os.environ.get('WJ_ASSETS', '/workspace/assets') + '/nature/glTF/'; _tpl = {}; inc('nat_kit.py', globals())
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 32)}; E = {k: T(k, end=True) for k in S}; F1 = 1.0 / FPS
H, GZ, HW, DP = 2.7, -5.9, 2.3, 3.8                                      # tinggi ruang, tanah, setengah lebar, dalam
T_LB = T('S03', 'di') - .02; T_S4b = T('S04', 'terus', 2) - .08; T_GLP = T('S10', 'gelap')
def spans(o, sp):
    s = tuple(o.scale)
    if sp[0][0] > 0.02: key(o, 'scale', 0.0, Z, ip='CONSTANT')
    for a, b in sp: key(o, 'scale', max(a, 0), s, ip='CONSTANT'); key(o, 'scale', b, Z, ip='CONSTANT')
def popin(o, t, end=None, d=.26):
    s = tuple(o.scale); key(o, 'scale', 0.0, Z, ip='CONSTANT'); key(o, 'scale', t, tuple(v * .02 for v in s), ip='SINE', ease='EASE_OUT'); key(o, 'scale', t + d * .65, tuple(v * 1.12 for v in s), ip='SINE'); key(o, 'scale', t + d, s, ip='CONSTANT')
    if end: key(o, 'scale', end, Z, ip='CONSTANT')
def mv(o, path, pts, ip='SINE'):
    for t, v in pts: key(o, path, t, v, ip=ip, ease='EASE_IN_OUT' if ip == 'SINE' else None)
def kin(sock, pts, ip='LINEAR'):
    for t, v in pts: key_input(sock, t, v)
    for fc in fcurves_of(sock.id_data):
        if fc.data_path == sock.path_from_id('default_value'):
            for kp in fc.keyframe_points: kp.interpolation = ip
# ================================================================ bahan
M_wall = tex_mat('dinding_dalam', (0.60, 0.52, 0.42), (0.47, 0.40, 0.32), .92, 1.7, .22)
M_flr = tex_mat('lantai_semen', (0.50, 0.46, 0.41), (0.38, 0.35, 0.31), .85, 2.2, .18)
M_ceil = tex_mat('plafon', (0.70, 0.66, 0.58), (0.58, 0.54, 0.47), .5, 1.5, .08)
M_cut = tex_mat('bidang_belah', (0.78, 0.33, 0.20), (0.66, 0.26, 0.15), .85, 5, .1)
M_fac = tex_mat('dinding_luar', (0.86, 0.83, 0.74), (0.74, 0.70, 0.60), .9, .8, .15)
M_fin = tex_mat('papan_sirip', (0.66, 0.42, 0.21), (0.56, 0.34, 0.16), .85, 4.5, .22, 'wave')
M_kay = tex_mat('kayu_tua', (0.50, 0.32, 0.17), (0.41, 0.25, 0.13), .8, 5, .2, 'wave')
M_nest = tex_mat('sarang', (0.98, 0.94, 0.84), (0.93, 0.86, 0.72), .34, 26, .30, 'wave', spec=.6)
bsdf_of(M_nest).inputs['Subsurface Weight'].default_value = .25; bsdf_of(M_nest).inputs['Subsurface Radius'].default_value = (.05, .04, .03)
M_liur = new_mat('air_liur', (0.93, 0.96, 0.98), .06, spec=.8, alpha=.72)
M_bod = new_mat('bulu_walet', (0.085, 0.065, 0.075), .55, spec=.35); M_bel = new_mat('perut_walet', (0.50, 0.40, 0.34), .7)
M_chk = tex_mat('bulu_anak', (0.55, 0.50, 0.50), (0.42, 0.37, 0.38), .95, 30, .5); M_bek = new_mat('paruh_anak', (1.0, .70, .16), .5, emit=.1); M_dal = new_mat('mulut_anak', (.92, .25, .25), .5)
M_ew = new_mat('mata_putih', (1, 1, 1), .25, emit=.15); M_ek = new_mat('mata_hitam', (.01, .01, .012), .08, spec=.9)
M_hit = new_mat('speaker_hitam', (.05, .055, .07), .4, spec=.5); M_cone = new_mat('speaker_kon', (.95, .45, .10), .5); M_bir = new_mat('biru_terpal', (.06, .30, .72), .5, spec=.4)
M_air = new_mat('air_kolam', (.10, .48, .80), .05, spec=.8, alpha=.88); M_cel = new_mat('celah_cahaya', (1.0, .90, .66), .5, emit=6)
M_snd = new_mat('gelombang', (1.0, .72, .15), .5, emit=1.6, alpha=.9); M_eko = new_mat('gelombang_biru', (.12, .60, 1.0), .5, emit=4, alpha=.75)
M_blb = new_mat('bohlam', (1.0, .80, .42), .3, emit=5); M_kbl = new_mat('kabel', (.04, .04, .05), .6); M_boot = new_mat('bot', (.10, .32, .20), .35, spec=.5)
M_grs = tex_mat('rumput', (0.34, 0.52, 0.13), (0.20, 0.38, 0.07), .95, .7, .25); M_aspal = tex_mat('jalan', (.40, .38, .36), (.32, .30, .29), .95, 2, .15)
M_gen = tex_mat('genteng', (0.72, 0.26, 0.15), (0.52, 0.16, 0.10), .7, 5, .35, 'brick'); M_ptx = new_mat('cat_krem', (.95, .82, .56), .85); M_hj = new_mat('cat_tosca', (.35, .66, .60), .8)
M_mrh = new_mat('merah', (.85, .07, .06), .45); M_pth = new_mat('putih', (.95, .95, .93), .4); M_hij = new_mat('hijau', (.10, .55, .22), .5)
M_bkl = new_mat('mangkuk', (.93, .95, .97), .15, spec=.7); M_sup = new_mat('kuah', (.90, .58, .16), .12, spec=.8)
M_pin = new_mat('celengan', (.98, .45, .52), .3, spec=.6); M_mas = new_mat('koin', (1.0, .72, .12), .25, emit=.2, spec=.8); M_uap = new_mat('uap', (1, 1, 1), 1, alpha=.22)
# gelombang ekolokasi menyapu semua permukaan ruangan (emisi biru, pita bergerak dari burung)
ECO = Vector((.55, .75, 1.55)); T_EKO = T('S12', 'bunyi'); ENDE = S['S14']
ECOS = []
def eco(m, k=1.0):
    nt_ = m.node_tree; N_, L_ = nt_.nodes, nt_.links; b = bsdf_of(m)
    g = N_.new('ShaderNodeNewGeometry'); d = N_.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; d.inputs[1].default_value = ECO; L_.new(g.outputs['Position'], d.inputs[0])
    def mt(op, a, c=None):
        n = N_.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L_.new(v, n.inputs[i])
        return n
    r_ = N_.new('ShaderNodeValue'); a_ = N_.new('ShaderNodeValue'); x = mt('SUBTRACT', d.outputs['Value'], r_.outputs[0]); fx = mt('FRACT', mt('DIVIDE', x.outputs[0], 1.25).outputs[0]); p = mt('POWER', fx.outputs[0], 5.0)
    ins = mt('LESS_THAN', x.outputs[0], 0.0); q = mt('MULTIPLY', mt('MULTIPLY', p.outputs[0], ins.outputs[0]).outputs[0], a_.outputs[0]); L_.new(q.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (.06, .48, 1.0, 1)
    kin(r_.outputs[0], [(T_EKO, 0.0), (ENDE, 3.4 * (ENDE - T_EKO))]); kin(a_.outputs[0], [(0, 0.0), (T_EKO, 1.5 * k), (ENDE, 0.0)], 'CONSTANT')
for m_ in (M_wall, M_flr, M_ceil, M_kay, M_bir): eco(m_)
# ================================================================ GEDUNG
M_cat = tex_mat('cat_tembok', (0.30, 0.52, 0.47), (0.24, 0.42, 0.38), .85, 1.3, .15); M_bta = tex_mat('bata_luar', (0.72, 0.34, 0.22), (0.50, 0.22, 0.14), .9, 6, .5); M_nat = new_mat('nat', (.58, .53, .46), .95)
def floor_shell(z, tag, hole=False):
    g = empty('GD_' + tag, (0, 0, z)); y1 = DP
    box('GD_lt', -HW, HW, .0, y1, -.2, 0, M_flr, parent=g); box('GD_bk', -HW, HW, y1, y1 + .2, -.2, H + .2, M_wall, parent=g); box('GD_kn', HW, HW + .2, 0, y1 + .2, -.2, H, M_wall, parent=g)
    if hole:
        for a in ((0, 1.0, 0, H), (1.75, y1 + .2, 0, H), (1.0, 1.75, 0, 1.70), (1.0, 1.75, 2.22, H)): box('GD_kr', -HW - .2, -HW, a[0], a[1], a[2], a[3], M_wall, parent=g)
        box('GD_kr', -HW - .2, -HW, 0, y1 + .2, -.2, 0, M_wall, parent=g)
        for a in ((.93, 1.82, 1.63, 1.70), (.93, 1.82, 2.22, 2.29), (.93, 1.0, 1.7, 2.22), (1.75, 1.82, 1.7, 2.22)): box('GD_kus', -HW - .24, -HW + .04, *a, M_kay, parent=g)
    else: box('GD_kr', -HW - .2, -HW, 0, y1 + .2, -.2, H, M_wall, parent=g)
    for a in ((-HW - .2, -HW, -.2, H), (HW, HW + .2, -.2, H), (-HW, HW, -.2, 0)): box('GD_belah', a[0] - .002, a[1] + .002, -.03, .0, a[2], a[3], M_cut, parent=g)
    if not hole:
        for a in ((-HW, HW, DP - .012, DP), (HW - .012, HW, 0, DP), (-HW, -HW + .012, 0, DP)): box('GD_cat', *a, 0, .95, M_cat, parent=g)
    return g
floor_shell(0, 'atas', True); floor_shell(-H - .2, 'tengah'); floor_shell(-2 * (H + .2), 'bawah')
box('GD_plf', -HW, HW, 0, DP, H, H + .2, M_ceil); box('GD_belah', -HW - .2, HW + .2, -.03, 0, H, H + .2, M_cut)
box('GD_atap', -HW - .45, HW + .45, -.25, DP + .45, H + .2, H + .34, M_fac)
prism_yz('GD_genteng', [(-.35, H + .34), (DP / 2, H + 1.25), (DP + .55, H + .34)], -HW - .55, HW + .55, M_gen)
# kulit luar (samping kiri & depan) untuk shot luar
SKN = empty('GD_kulit', (0, 0, 0)); xl = -HW - .22
for a in ((-.12, .93, GZ, H), (1.82, DP + .2, GZ, H), (.93, 1.82, GZ, 1.63), (.93, 1.82, 2.29, H)): box('GK_kr', xl - .05, xl, *a, M_fac, parent=SKN)
box('GK_dp', xl - .05, HW + .25, -.16, -.05, GZ, H + .2, M_fac, parent=SKN)
for z_ in (-3.05, -.12): box('GK_lis', xl - .09, HW + .29, -.21, DP, z_, z_ + .12, M_ptx, parent=SKN)
for i in range(3):
    for j in range(4):
        c_ = cyl('GK_pipa', (-1.6 + j * 1.07, -.17, GZ + 1.8 + i * 2.9), .06, .05, M_hit, seg=14, parent=SKN); c_.rotation_euler = (R(90), 0, 0)
box('GK_pintu', -.5, .5, -.20, -.15, GZ, GZ + 1.9, M_kay, parent=SKN)
# ruang utama: celah cahaya di dinding belakang + berkas
def shaft_mat():
    m = bpy.data.materials.new('berkas'); m.use_nodes = True; n = m.node_tree; N_, L_ = n.nodes, n.links
    for q in list(N_): N_.remove(q)
    o = N_.new('ShaderNodeOutputMaterial'); ad = N_.new('ShaderNodeAddShader'); tr = N_.new('ShaderNodeBsdfTransparent'); em = N_.new('ShaderNodeEmission'); at = N_.new('ShaderNodeAttribute'); at.attribute_name = 'a'
    ml = N_.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = .42; L_.new(at.outputs['Fac'], ml.inputs[0]); em.inputs['Color'].default_value = (1, .82, .50, 1); L_.new(ml.outputs[0], em.inputs['Strength'])
    L_.new(tr.outputs[0], ad.inputs[0]); L_.new(em.outputs[0], ad.inputs[1]); L_.new(ad.outputs[0], o.inputs[0])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m
M_sh = shaft_mat(); T_TTP = T('S10', 'tutup'); T_GLP = T('S10', 'gelap'); CR = [(-1.45, 1.55, .10, .62, 7), (-.35, 1.95, .09, .55, -9), (.62, 1.35, .11, .70, 5), (1.60, 1.80, .10, .58, -6)]; TC = [T_TTP - .1, T('S10', 'semuanya'), T('S10', 'sampai'), T_GLP]
_n = M_uap.node_tree; _lw = _n.nodes.new('ShaderNodeLayerWeight'); _lw.inputs['Blend'].default_value = .35; _mm = _n.nodes.new('ShaderNodeMath'); _mm.operation = 'SUBTRACT'; _mm.inputs[0].default_value = 1.0; _pp = _n.nodes.new('ShaderNodeMath'); _pp.operation = 'POWER'; _pp.inputs[1].default_value = 2.2; _qq = _n.nodes.new('ShaderNodeMath'); _qq.operation = 'MULTIPLY'; _qq.inputs[1].default_value = .30
_n.links.new(_lw.outputs['Facing'], _mm.inputs[1]); _n.links.new(_mm.outputs[0], _pp.inputs[0]); _n.links.new(_pp.outputs[0], _qq.inputs[0]); _n.links.new(_qq.outputs[0], bsdf_of(M_uap).inputs['Alpha'])
BRD = []
for i, (x, z, w_, h_, a_) in enumerate(CR):
    c = empty(f'CEL{i}', (x, DP - .012, z)); c.rotation_euler = (0, R(a_), 0)
    prism(f'CEL_{i}', [(-w_ / 2, -h_ / 2), (w_ * .1, -h_ / 2 - .06), (w_ / 2, -h_ * .1), (w_ * .25, h_ / 2), (-w_ * .3, h_ / 2 - .05), (-w_ * .15, 0)], -.004, .004, M_cel, parent=c)
    me = bpy.data.meshes.new('berkas'); vs = []; fs = []; at = []
    for k, dx in enumerate((-w_ * .35, 0, w_ * .35)):
        b_ = len(vs); vs += [(x + dx, DP - .02, z + h_ / 2), (x + dx, DP - .02, z - h_ / 2), (x + dx * 3 - .25 + .15 * i, .5, max(.02, z - 1.55 - h_ / 2)), (x + dx * 3 - .25 + .15 * i, .5, z - 1.0)]; fs.append((b_, b_ + 1, b_ + 2, b_ + 3)); at += [1, 1, .0, .0]
    b_ = len(vs); vs += [(x - w_ / 2, DP - .02, z), (x + w_ / 2, DP - .02, z), (x + w_ * 1.6 - .25 + .15 * i, .5, z - 1.35), (x - w_ * 1.6 - .25 + .15 * i, .5, z - 1.35)]; fs.append((b_, b_ + 1, b_ + 2, b_ + 3)); at += [1, 1, 0, 0]
    me.from_pydata(vs, [], fs); me.attributes.new('a', 'FLOAT', 'POINT').data.foreach_set('value', [float(v) for v in at]); s_ = link(bpy.data.objects.new(f'BRK{i}', me), M_sh); s_.visible_shadow = False
    spans(s_, [(S['S09'] - .02, TC[i] + .06)]); spans(c, [(0, TC[i] + .1)])
    for j in (-1, 0, 1):
        b = rbox('PPN', (.72, .035, .20), (x, DP - .04, z + j * .215), M_fin, None, .012); b.rotation_euler = (0, R(3 * j + i * 2), 0); popin(b, TC[i] - .06 + .05 * (j + 1), None, .18)
for m_ in (M_cat, M_bta, M_nat): eco(m_)
box('DD_cat', -HW, HW, DP - .012, DP, 0, .95, M_cat); box('DD_cat', HW - .012, HW, 0, DP, 0, .95, M_cat); box('DD_cat', -HW, -HW + .012, 0, DP, 0, .95, M_cat); box('DD_lis', -HW, HW, DP - .02, DP, .95, .985, M_ptx); box('DD_lis', HW - .02, HW, 0, DP, .95, .985, M_ptx); box('DD_lis', -HW, -HW + .02, 0, DP, .95, .985, M_ptx)
for x in (-HW + .10, HW - .10): rbox('DD_kol', (.22, .16, H), (x, DP - .08, H / 2), M_wall, None, .02)
random.seed(14)
for cx, cz, n_ in ((-.95, 1.10, 5), (1.12, .55, 4), (1.05, 2.05, 3), (-1.9, 2.2, 3)):
    for q in range(n_):
        for k in range(random.randint(2, 4)): rbox('DD_bata', (.205, .03, .085), (cx + (k - 1.5) * .22 + .11 * (q % 2), DP - .004, cz + q * .10), M_bta, None, .010)
# isi gudang lama (dikeluarin di S01) & prop tetap
T_KOS = T('S01', 'kosongin'); T_MAT = T('S01', 'matiin'); T_LMP = T('S01', 'lampunya') + .1; T_PNY = T('S01', 'kamu', 2)
for i, (x, y, s_) in enumerate(((1.35, 1.5, .62), (1.42, 1.5, .44), (.75, 2.4, .56), (-1.5, 2.6, .6), (1.75, 2.7, .5))):
    z_ = s_ / 2 if i != 1 else .62 + .22; k_ = rbox('KRD', (s_, s_ * .85, s_), (x, y, z_), M_kay if i % 2 else M_fin, None, .02); rbox('KRD_l', (s_ * 1.01, .05, s_ * .16), (0, -s_ * .41, 0), M_ptx, k_, .005)
    t0 = .35 + .33 * i; mv(k_, 'location', [(0, (x, y, z_)), (t0, (x, y, z_)), (t0 + .5, (HW + 1.6, y - 2.6, z_ + .35))]); spans(k_, [(0, T_MAT)])
ember('PRP_ember', (1.95, 3.35, 0), M_mrh, .14, .24); sp_ = cyl('PRP_sapu', (2.12, 3.6, 0), .018, 1.25, M_kay, seg=8); sp_.rotation_euler = (R(7), R(3), 0); cyl('PRP_ijuk', (2.12, 3.55, 0), .10, .22, M_kbl, seg=14, r2=.035)
for i, (x, y) in enumerate(((-2.0, 3.45), (-1.85, 3.5), (-2.0, 3.3))): rbox('PRP_bata', (.24, .12, .10), (x, y, .05 + .10 * (i == 2) * 1), M_cut, None, .012)
tube('PRP_kabel', [(HW - .02, 3.4, 0.1), (HW - .02, 3.4, 1.4), (HW - .02, 2.2, 1.45), (HW - .02, 1.5, 2.5), (HW - .02, 1.0, 2.65)], .012, M_kbl)
rbox('PRP_saklar', (.03, .10, .14), (HW - .02, 3.4, 1.4), M_pth, None, .01)
LP = empty('LAMPU', (.25, 1.15, H)); cyl('LMP_k', (0, 0, -.55), .008, .55, M_kbl, seg=8, parent=LP); cyl('LMP_s', (0, 0, -.66), .035, .12, M_hit, seg=14, parent=LP); sphere('LMP_b', (0, 0, -.72), .062, M_blb, sz=1.15, seg=20, parent=LP); tl_ = cyl('LMP_tali', (.05, 0, -1.22), .006, .60, M_pth, seg=6, parent=LP); sphere('LMP_bdl', (.05, 0, -1.22), .022, M_mrh, seg=12, parent=LP)
spans(LP, [(0, S['S10']), (T_GLP - .04, S['S11']), (S['S13'], S['S14'])]); kin(bsdf_of(M_blb).inputs['Emission Strength'], [(0, 5.0), (T_LMP, .03)], 'CONSTANT')
def pt(name, loc, e_, keys, c=(1, .78, .48), r_=.08, typ='POINT', size=1.2, shadow=True):
    ld = bpy.data.lights.new(name, typ); ld.color = c; ld.use_shadow = shadow
    if typ == 'AREA': ld.size = size
    else: ld.shadow_soft_size = r_
    o = bpy.data.objects.new(name, ld); col.objects.link(o); o.location = loc
    for t, v in keys: key(ld, 'energy', t, v * e_, ip='CONSTANT')
    return o
pt('LGT_lampu', (.25, 1.1, 1.9), 95, [(0, 1), (T_LMP, 0)])
# ================================================================ WALET
def uvs(bm, r, c, sc3, mi, seg=16):
    M_ = Matrix.Translation(c) @ Matrix.Diagonal((*sc3, 1)); g = bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r, matrix=M_)
    for f in {f for v in g['verts'] for f in v.link_faces}: f.material_index = mi; f.smooth = True
def bird_mesh(name, ph):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    uvs(bm, .05, (0, 0, 0), (.92, 1.9, .86), 0); uvs(bm, .046, (0, -.012, -.010), (.80, 1.65, .80), 1); uvs(bm, .050, (0, -.095, .018), (1, .95, .92), 0)
    for s in (-1, 1):
        uvs(bm, .0185, (s * .030, -.125, .028), (1, .8, 1.1), 2, 10); uvs(bm, .0125, (s * .033, -.137, .029), (1, .7, 1.1), 3, 10)
        n = 9; top = []; bot = []                                            # sayap sabit melengkung ke belakang
        for i in range(n + 1):
            u = i / n; x = s * (.03 + .235 * u); y0 = -.045 + .16 * u ** 1.8; w_ = .085 * (1 - u) ** .55 + .003
            top.append(bm.verts.new((x, y0, .022))); bot.append(bm.verts.new((x, y0 + w_, .016)))
        for i in range(n): f = bm.faces.new((top[i], top[i + 1], bot[i + 1], bot[i])); f.material_index = 0; f.smooth = True
        f = bm.faces.new([bm.verts.new(v) for v in ((s * .004, .07, .004), (s * .028, .075, .004), (s * .046, .185, .004), (s * .030, .165, .004))]); f.material_index = 0
    bmesh.ops.create_cone(bm, segments=8, radius1=.011, radius2=.001, depth=.026, matrix=Matrix.Translation((0, -.150, .010)) @ Matrix.Rotation(R(90), 4, 'X'))
    bm.to_mesh(me); bm.free()
    for m in (M_bod, M_bel, M_ew, M_ek): me.materials.append(m)
    o = bpy.data.objects.new(name + '_k', me); col.objects.link(o); o.shape_key_add(name='Basis'); kb = o.shape_key_add(name='naik')
    for d in kb.data:
        ax = abs(d.co.x)
        if ax > .034 and d.co.z > .012 and d.co.y > -.06: d.co.z += (ax - .034) * 1.15; d.co.x *= .88
    kb.slider_min = -1; P = 7
    for f_, v in ((1 + ph, 1), (4 + ph, -.75), (8 + ph, 1)): kb.value = v; kb.keyframe_insert('value', frame=f_)
    for fc in fcurves_of(me.shape_keys):
        fc.modifiers.new('CYCLES')
        for kp in fc.keyframe_points: kp.interpolation = 'SINE'
    col.objects.unlink(o); return me
BM = [bird_mesh(f'walet{i}', i * 2) for i in range(4)]; BIRDS = []
def fly(pts, t0, t1, s=1.0, k=0, hide=True, dt=.1):
    """walet terbang mulus lewat titik pts dari t0 ke t1, hidung mengikuti arah"""
    P = [Vector(p) for p in smooth_path(pts, 14)]; L_ = [0]
    for a, b in zip(P, P[1:]): L_.append(L_[-1] + (b - a).length)
    o = bpy.data.objects.new('BRD', BM[k % 4]); col.objects.link(o); o.scale = (s,) * 3; o.rotation_mode = 'QUATERNION'; n = max(2, int((t1 - t0) / dt)); pq = None
    def at(u):
        d = u * L_[-1]
        for i in range(len(L_) - 1):
            if d <= L_[i + 1] + 1e-9: return P[i].lerp(P[i + 1], (d - L_[i]) / max(1e-6, L_[i + 1] - L_[i]))
        return P[-1]
    for i in range(n + 1):
        u = i / n; p = at(u); dr = at(min(1, u + .02)) - at(max(0, u - .02)); q = (dr if dr.length > 1e-5 else Vector((0, -1, 0))).to_track_quat('-Y', 'Z')
        if pq: q.make_compatible(pq)
        pq = q; t = t0 + (t1 - t0) * u; key(o, 'location', t, p, ip='LINEAR'); key(o, 'rotation_quaternion', t, q, ip='LINEAR')
    if hide: spans(o, [(t0, t1)])
    BIRDS.append(o); return o
def sit_mesh(name, chick=False, gape=False):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); b_ = 0
    uvs(bm, .058, (0, .01, .02), (1, 1.05, .95), 0, 36)
    if not chick: uvs(bm, .047, (0, -.022, .010), (.85, .85, .85), 1, 36)
    uvs(bm, .050 if not chick else .054, (0, -.030, .085), (1, .96, .95), 0, 36)
    e_ = 1.0 if not chick else 1.25
    for s in (-1, 1):
        uvs(bm, .0175 * e_, (s * .025, -.066, .096), (1, .75, 1.12), 2, 12); uvs(bm, .0122 * e_, (s * .0265, -.0765 - .003 * (e_ - 1) * 4, .096), (1, .65, 1.12), 3, 12); uvs(bm, .0035 * e_, (s * .0265 + .004, -.0865 - .003 * (e_ - 1) * 4, .102), (1, .6, 1), 2, 8)
        uvs(bm, .034, (s * .052, .03, .02), (.42, 1.5, .8) if not chick else (.5, .9, .7), 0, 24)
    if chick:
        for sz_, zz in (((1.25, .8, .40), .079), ((1.05, .75, .34), .066 if not gape else .052)): uvs(bm, .017, (0, -.080, zz), sz_, 4, 12)
        if gape: uvs(bm, .013, (0, -.082, .066), (1.1, .7, .8), 5, 10)
        for a in (-.5, 0, .5): bmesh.ops.create_cone(bm, segments=5, radius1=.006, radius2=.001, depth=.035, matrix=Matrix.Translation((.018 * a, -.025, .148)) @ Matrix.Rotation(a, 4, 'Y'))
    else: bmesh.ops.create_cone(bm, segments=8, radius1=.010, radius2=.001, depth=.022, matrix=Matrix.Translation((0, -.086, .078)) @ Matrix.Rotation(R(90), 4, 'X'))
    bm.to_mesh(me); bm.free()
    for m in ((M_chk if chick else M_bod), M_bel, M_ew, M_ek, M_bek, M_dal): me.materials.append(m)
    return me
SIT = sit_mesh('duduk'); CHK = sit_mesh('anak', True); CHG = sit_mesh('anak_mangap', True, True)
def inst(name, me, loc, s=1.0, rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.location = loc; o.scale = (s,) * 3; o.rotation_euler = rot; o.parent = parent; return o
def nest_mesh(name, r=.105, seg=22, rings=9):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); random.seed(3); V = []
    for sh, k in ((1.0, 0), (.80, 1)):
        for i in range(rings):
            ph = (math.pi / 2) * i / (rings - 1); row = []
            for j in range(seg + 1):
                a = math.pi * j / seg; w_ = 1 + (.025 * math.sin(i * 2.4 + j * .5) + random.uniform(-.012, .012)) * (1 - k); rr = r * sh * math.cos(ph) * w_
                row.append(bm.verts.new((rr * math.cos(a) * 1.02, -rr * math.sin(a) * 1.08, -r * .92 * sh * math.sin(ph) + .012 * math.cos(2 * a) * (1 - i / rings))))
            V.append(row)
    for b_ in (0, rings):
        for i in range(rings - 1):
            for j in range(seg):
                q = (V[b_ + i][j], V[b_ + i][j + 1], V[b_ + i + 1][j + 1], V[b_ + i + 1][j]); bm.faces.new(q if b_ else q[::-1]).smooth = True
    for j in range(seg): bm.faces.new((V[0][j], V[0][j + 1], V[rings][j + 1], V[rings][j])).smooth = True
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(M_nest); return me
NM = nest_mesh('sarang')
# ================================================================ papan sirip, sarang, isi yang nambah
FY = (.95, 1.95, 2.95); T_PS = T('S15', 'pasang'); T_KY = T('S15', 'papan'); TF = [T_PS, T_KY, T('S15', 'kayu')]; FB = H - .30
FIN = []
for r_, y in enumerate(FY):
    g = empty(f'SRP{r_}', (0, y, H)); rbox('SRP_p', (2 * HW - .04, .045, .40), (0, 0, -.20), M_fin, g, .008); FIN.append(g)
    for x in (-1.45, 0.0, 1.45): rbox('SRP_s', (.045, .96 if r_ < 2 else .80, .34), (x + (.02 if r_ % 2 else 0), .5 if r_ < 2 else .42, -.17), M_fin, g, .006)
    key(g, 'location', 0, (0, y, H - .9), ip='CONSTANT'); key(g, 'location', TF[r_] - .16, (0, y, H - .9), ip='SINE', ease='EASE_OUT'); key(g, 'location', TF[r_] + .10, (0, y, H + .015), ip='SINE'); key(g, 'location', TF[r_] + .2, (0, y, H), ip='CONSTANT'); spans(g, [(TF[r_] - .16, DUR + 1)])
from mathutils import Euler
HX, HN = .42, Vector((.42, FY[0] - .024, H - .235)); random.seed(8); T_BRS = T('S17', 'waletnya'); T_LIUR = T('S17', 'air')
NST = []
for r_, y in enumerate(FY):
    for x in (-2.0, -1.62, -1.12, -.72, -.32, .02, .85, 1.24, 1.68, 2.05):
        if r_ == 0 and abs(x - HX) < .38: continue
        n = inst('SRG', NM, (x + random.uniform(-.05, .05), y - .024, H - .22 + random.uniform(-.03, .03)), random.uniform(.8, 1.0)); spans(n, [(S['S18'] - .02 if r_ == 0 else S['S19'], DUR + 1)])
        if random.random() < .55: b = inst('SRG_b', SIT, (n.location.x, y - .070, n.location.z + .005), .95, (0, 0, random.uniform(-.5, .5))); spans(b, [(S['S19'], DUR + 1)])
for lv in (1, 2):                                                        # lantai bawah: ikut penuh
    z_ = -lv * (H + .2); g = empty(f'LT{lv}', (0, 0, z_))
    for r_, y in enumerate(FY):
        rbox('LT_p', (2 * HW - .04, .045, .40), (0, y, H - .20), M_fin, g, .008)
        for x in range(9): n = inst('LT_n', NM, (-1.95 + x * .48 + random.uniform(-.1, .1), y - .03, H - .22), .95, parent=g); (random.random() < .6) and inst('LT_b', SIT, (n.location.x, y - .075, n.location.z), .95, (0, 0, random.uniform(-.5, .5)), g)
    box('LT_plf', -HW, HW, 0, DP, H - .0, H + .005, M_ceil, parent=g); spans(g, [(S['S16'], DUR + 1)])
    pt(f'LGT_lt{lv}', (0, -.5, z_ + 1.5), 60, [(0, .8), (T_LB, 0), (T_S4b, .8), (S['S05'], 0), (S['S06'], .8), (T_GLP + .05, 0), (S['S14'], .6), (S['S25'], 0), (S['S26'], .9)], (1, .85, .65), .3)
# sarang utama: dibangun lapis demi lapis di S17
HR_ = empty('SRG_utama', HN); hn = inst('SRG_u', NM, (0, 0, 0), 1.15, parent=HR_); key(HR_, 'scale', 0, Z, ip='CONSTANT')
ST_ = [(T_BRS - .1, (.55, .5, .10)), (T('S17', 'bikin'), (.75, .7, .28)), (T('S17', 'sarang'), (.88, .85, .50)), (T_LIUR, (.95, .93, .72)), (T('S17', 'liurnya'), (1, 1, .88)), (T('S17', 'sendiri'), (1, 1, 1))]
for (t, s_), nx in zip(ST_, ST_[1:] + [(None, None)]): key(HR_, 'scale', t, s_, ip='SINE')
T_PGG = T('S24', 'panen') - .04; key(HR_, 'scale', T_PGG - .05, (1, 1, 1), ip='CONSTANT'); key(HR_, 'scale', T_PGG, Z, ip='CONSTANT'); key(HR_, 'scale', S['S28'], (1, 1, 1), ip='CONSTANT')
# induk ngelem sarang (S17-S18)
IN = inst('INDUK', SIT, (HX, HN.y - .22, HN.z - .02), 1.5, (0, 0, 0)); t = T_BRS - .1; k = 0
IN.rotation_mode = 'XYZ'
while t < S['S18'] + .5: a = (.35 + .9 * ((k * .618) % 1)) ; sx = -1 if k % 2 else 1; key(IN, 'location', t, (HX + sx * .17, HN.y - .10 + .02 * (k % 3), HN.z - .06), ip='SINE'); key(IN, 'rotation_euler', t, (R(14 if k % 2 else -4), 0, R(-sx * 62)), ip='SINE'); t += .30 if k % 4 else .16; k += 1
spans(IN, [(T_BRS - .12, T('S18', 'dan'))])
DRP = empty('LIUR', (HX - .03, HN.y - .105, HN.z - .05)); d_ = sphere('LIUR_t', (0, 0, 0), .017, M_liur, sz=1.5, seg=18, parent=DRP); T_IYA = T('S18', 'air'); tb = cyl('LIUR_b', (0, 0, 0), .006, .10, M_liur, seg=10, down=True, parent=DRP) if True else None
mv(d_, 'location', [(T('S17', 'air'), (0, 0, -.005)), (T_IYA, (0, 0, -.055)), (T_IYA + .45, (0, 0, -.105)), (T_IYA + .75, (0, 0, -.9))]); spans(DRP, [(T('S17', 'air'), T('S18', 'dan'))]); grow(tb, T('S17', 'air'), T_IYA + .45, 2)
# ================================================================ alat: speaker, kolam, termometer, tangga
T_SPK = T('S03', 'speaker') - .1; SK = empty('SPEAKER', (-HW + .16, .72, 1.93)); SK.rotation_euler = (0, 0, R(48)); rbox('SPK_b', (.30, .22, .40), (0, 0, 0), M_hit, SK, .03)
for z_, r_ in ((-.07, .105), (.115, .052)):
    for rr, m, yy in ((r_, M_cone, -.108), (r_ * .78, M_hit, -.116), (r_ * .32, M_cone, -.124)): c_ = cyl('SPK_c', (0, yy, z_), rr, .012, m, seg=28, parent=SK); c_.rotation_euler = (R(90), 0, 0)
popin(SK, T_SPK)
def rings(name, c, rot, m, t0, t1, r1=1.0, per=.38, life=.8, w_=.012):
    t = t0; i = 0
    while t < t1:
        me = bpy.data.meshes.get('cincin') or bpy.data.meshes.new('cincin')
        if not me.vertices:
            bm = bmesh.new(); vs = [[bm.verts.new(((1 + .009 * math.cos(b)) * math.cos(a), .009 * math.sin(b), (1 + .009 * math.cos(b)) * math.sin(a))) for b in [2 * math.pi * q / 6 for q in range(6)]] for a in [2 * math.pi * p / 56 for p in range(56)]]
            for p in range(56):
                for q in range(6): bm.faces.new((vs[p][q], vs[(p + 1) % 56][q], vs[(p + 1) % 56][(q + 1) % 6], vs[p][(q + 1) % 6])).smooth = True
            bm.to_mesh(me); bm.free(); me.materials.append(None)
        o = bpy.data.objects.new(name, me); col.objects.link(o); o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m; o.location = c; o.rotation_euler = rot; o.visible_shadow = False
        d = Vector((0, -1, 0)); d.rotate(Euler(rot)); key(o, 'scale', 0, Z, ip='CONSTANT'); key(o, 'scale', t, (.12 * r1,) * 3, ip='SINE', ease='EASE_OUT'); key(o, 'scale', t + life, (r1,) * 3, ip='CONSTANT'); key(o, 'scale', t + life + F1, Z, ip='CONSTANT'); mv(o, 'location', [(t, tuple(c)), (t + life, tuple(Vector(c) + d * r1 * .9))], 'LINEAR'); t += per; i += 1
from mathutils import Euler
rings('SND', (-HW + .28, .62, 1.90), (0, 0, R(48)), M_snd, T('S03', 'suara'), E['S03'] + .1, .55)
rings('SND2', (-HW - .3, 1.38, 1.96), (0, 0, R(-90)), M_snd, S['S04'], T('S05', 'kuping') + .4, 1.5, .45, 1.1)
T_KLM = T('S07', 'kolam') - .05; KL = empty('KOLAM', (-.15, 1.85, 0)); KW, KD, KH = 1.15, .62, .24
for a in ((-KW, KW, -KD, -KD + .08), (-KW, KW, KD - .08, KD), (-KW, -KW + .08, -KD, KD), (KW - .08, KW, -KD, KD)): rbox('KLM_d', (a[1] - a[0], a[3] - a[2], KH), ((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, KH / 2), M_bir, KL, .025)
popin(KL, S['S07'] + .02); wt = box('KLM_air', -KW + .07, KW - .07, -KD + .07, KD - .07, .01, .20, M_air, parent=KL); s0 = (1, 1, 1); key(wt, 'scale', 0, (1, 1, .02), ip='CONSTANT'); key(wt, 'scale', T('S07', 'taruh'), (1, 1, .02), ip='SINE'); key(wt, 'scale', E['S07'] + .2, s0, ip='CONSTANT')
rings('RPL', (-.35, 1.65, .215), (R(90), 0, 0), M_air, T_KLM, E['S08'], .45, .5, 1.0)
for o in bpy.data.objects:
    if o.name.startswith('RPL'):
        for fc in fcurves_of(o):
            if fc.data_path == 'location':
                for kp in fc.keyframe_points: kp.co.y = (-.35, 1.65, .215)[fc.array_index]
random.seed(2)
for i in range(16):
    u_ = sphere('UAP', (0, 0, 0), random.uniform(.10, .20), M_uap, seg=14); u_.visible_shadow = False; x, y = random.uniform(-1.6, 1.3), random.uniform(1.3, 2.4); t0 = S['S08'] - .2 + random.uniform(0, 1.2); mv(u_, 'location', [(t0, (x, y, .3)), (t0 + 1.6, (x + .3, y, 1.5))], 'LINEAR'); key(u_, 'scale', 0, Z, ip='CONSTANT'); key(u_, 'scale', t0, (.3,) * 3, ip='SINE'); key(u_, 'scale', t0 + .8, (1.4, 1.2, .7), ip='SINE'); key(u_, 'scale', t0 + 1.6, Z, ip='CONSTANT')
TM = empty('TERMO', (-.92, .55, 1.12)); rbox('TRM_b', (.26, .05, .95), (0, 0, 0), M_pth, TM, .05); cyl('TRM_t', (0, -.035, -.30), .028, .66, M_kbl, seg=14, parent=TM); sphere('TRM_bl', (0, -.045, -.34), .062, M_mrh, seg=18, parent=TM); mr_ = cyl('TRM_m', (0, -.052, -.32), .021, .62, M_mrh, seg=14, parent=TM); T_PNS = T('S06', 'panas'); key(mr_, 'scale', 0, (1, 1, .25), ip='CONSTANT'); key(mr_, 'scale', S['S06'], (1, 1, .25), ip='SINE'); key(mr_, 'scale', T_PNS + .3, (1, 1, 1), ip='CONSTANT')
for i in range(6): rbox('TRM_g', (.05, .01, .010), (.075, -.03, -.22 + i * .11), M_ink, TM, .002)
spans(TM, [(S['S06'], S['S07'])])
def tangga(name, loc, h=1.25, rz=0):
    g = empty(name, loc); g.rotation_euler = (0, 0, R(rz)); n = 5
    for s in (-1, 1):
        for d in (-1, 1): l = rbox('TGG_k', (.05, .035, h * 1.03), (s * .23, d * .17, h / 2), M_fin, g, .008); l.rotation_euler = (R(d * 14.5), 0, 0)
    for i in range(1, n): z_ = h * i / n; rbox('TGG_a', (.46, .11, .03), (0, -.33 * (1 - i / n) - .02, z_), M_fin, g, .006)
    rbox('TGG_t', (.50, .24, .04), (0, 0, h), M_fin, g, .008); return g
TGX, TGH = 1.02, .98; T_BRSH = T('S24', 'terus') - .06; TG = tangga('TANGGA', (TGX, .80, 0), TGH); spans(TG, [(S['S19'], T_BRSH)])
T2 = tangga('TANGGA2', (-1.42, .62, 0), .62); spans(T2, [(S['S03'], S['S04'])])
# ================================================================ LUAR: jalan, rumah tetangga, pohon
box('LR_tnh', -90, 90, -14, 120, GZ - .4, GZ, M_grs); box('LR_jln', -90, 90, -5.4, -2.6, GZ, GZ + .015, M_aspal)
def rumah(x, y, w, d, h, mw, z=GZ):
    rbox('LR_r', (w, d, h), (x, y + d / 2, z + h / 2), mw, None, .05); prism_yz('LR_at', [(y - .7, z + h - .05), (y + d / 2, z + h + 1.3), (y + d + .7, z + h - .05), (y + d / 2, z + h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen)
    rbox('LR_p', (.9, .08, 1.75), (x, y - .02, z + .87), M_kay)
    for dx in (-w * .3, w * .3): rbox('LR_k', (1.05, .08, .95), (x + dx, y - .02, z + 1.35), M_kay); rbox('LR_kc', (.88, .08, .78), (x + dx, y - .04, z + 1.35), M_glassD); rbox('LR_pl', (.05, .09, .8), (x + dx, y - .05, z + 1.35), M_pth)
rumah(-7.0, .2, 5.4, 4, 2.45, M_ptx); rumah(7.6, .6, 5.6, 4, 2.5, M_hj); rumah(-14.5, 2.5, 5.5, 4, 2.4, M_hj); rumah(15, 3, 6, 4, 2.5, M_ptx)
for f, x, y, r_, s in (('CommonTree_1', -10.6, 1.5, 1, 1.1), ('CommonTree_3', 11.6, 3, .3, 1.2), ('CommonTree_5', -4.2, 9, 2.2, 1.7), ('CommonTree_2', 5.6, 10, .6, 1.8), ('CommonTree_4', -12, 10, 1.4, 1.7), ('CommonTree_5', 12, 12, .2, 1.8), ('CommonTree_1', 18, 8, .7, 1.6), ('CommonTree_3', -19, 9, 2.7, 1.7),
                       ('Bush_Common', -3.6, -.4, 1.1, .6), ('Bush_Common_Flowers', -4.6, -1.3, .4, .5), ('Bush_Common', 3.3, -.5, 2.3, .65), ('Bush_Common_Flowers', 4.4, -.9, .8, .6), ('Bush_Common', -9.8, -.6, 1.9, .6), ('Rock_Medium_2', 3.0, -1.7, .7, .4)): nat(f, (x, y, GZ), r_, s)
random.seed(12)
for i in range(150): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.uniform(-13, 11), random.uniform(-2.5, -.3), GZ), random.uniform(0, 6), random.uniform(.25, .42))
for x in (-10, -4.0, 4.2, 11): cyl('LR_tg', (x, -2.2, GZ), .07, 5.2, M_beton_ := M_conc, seg=12)
tube('LR_kb', [(-16, -2.2, GZ + 5.0), (-10, -2.2, GZ + 5.1), (-7, -2.2, GZ + 4.8), (-4, -2.2, GZ + 5.1), (0, -2.2, GZ + 4.8), (4.2, -2.2, GZ + 5.1), (7.6, -2.2, GZ + 4.8), (11, -2.2, GZ + 5.1)], .018, M_kbl)
# kulit luar cuma di shot luar
T_LB = T('S03', 'di') - .02; T_S4b = T('S04', 'terus', 2) - .08; LUAR = [(T_LB, S['S04']), (S['S04'], T_S4b), (S['S05'], S['S06']), (S['S25'], S['S26'])]; spans(SKN, LUAR)
# ================================================================ meja & prop adegan akhir
def bowl(name, r, parent, loc, m=None, soup=True):
    g = empty(name, loc, parent); n = 36; prof = [(.42, .0), (.46, .03), (.70, .16), (.90, .38), (1.0, .62), (.95, .62), (.86, .42), (.60, .20), (0.01, .14)]; me = bpy.data.meshes.new(name); vs = [(p * r * math.cos(2 * math.pi * k / n), p * r * math.sin(2 * math.pi * k / n), z * r) for p, z in prof for k in range(n)]
    me.from_pydata(vs, [], [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(prof) - 1) for k in range(n)]); [setattr(p, 'use_smooth', True) for p in me.polygons]; link(bpy.data.objects.new(name + '_m', me), m or M_bkl, g)
    if soup: cyl(name + '_sup', (0, 0, r * .46), r * .87, r * .02, M_sup, seg=36, parent=g)
    return g
MJ = empty('MEJA', (.1, .62, 0)); rbox('MJ_a', (1.45, .62, .05), (0, 0, .60), M_fin, MJ, .015)
for sx in (-.64, .64):
    for sy in (-.24, .24): rbox('MJ_k', (.055, .055, .58), (sx, sy, .29), M_kay, MJ, .008)
spans(MJ, [(T_BRSH, S['S25']), (S['S26'], S['S27']), (S['S29'], DUR + 1)])
NC = empty('CUCI', (.1, .50, .625)); bowl('CUCI_b', .20, NC, (-.36, .04, 0), M_bir, False); cyl('CUCI_air', (-.36, .04, .085), .165, .006, M_air, seg=30, parent=NC); nb = inst('CUCI_n', NM, (0, .06, .150), 1.40, (R(18), 0, 0), NC); random.seed(6); PLK = []
M_bul = new_mat('bulu_kotor', (.10, .08, .08), .8)
for i in range(9):
    a = math.pi * (.12 + .76 * i / 8); el = .25 + .5 * ((i * .618) % 1); f_ = rbox('BULU', (.010, .004, .052), (.152 * math.cos(a) * math.cos(el), .05 - .160 * math.sin(a) * math.cos(el), .150 - .118 * math.sin(el)), M_bul, NC, .002); f_.rotation_euler = (R(random.uniform(-30, 30)), R(random.uniform(-70, 70)), 0); PLK.append(f_)
TW = empty('PINSET', (0, 0, 0), NC)
for s in (-1, 1): p_ = cyl('PST', (0, 0, 0), .003, .26, M_metal, seg=8, r2=.008, parent=TW); p_.rotation_euler = (R(-24), R(s * 3.5 + 22), 0)
tk = [T('S24', 'bulunya') + .1, T('S24', 'dibersihin') + .15, T('S24', 'satusatu'), T('S24', 'satusatu') + .32]
for i, t in enumerate(tk):
    f_ = PLK[2 + i * 1]; p = Vector(f_.location); key(TW, 'location', t - .10, tuple(p + Vector((.01, -.01, .02))), ip='SINE'); key(TW, 'location', t + .14, tuple(p + Vector((.10, -.04, .22))), ip='SINE'); key(f_, 'location', t - .10, tuple(p), ip='SINE'); key(f_, 'location', t + .14, tuple(p + Vector((.09, -.03, .20))), ip='SINE'); key(f_, 'scale', t + .16, Z, ip='CONSTANT')
spans(NC, [(T_BRSH, S['S25'])])
BX = empty('PANGSA', (.1, .62, .625)); T_SPR = T('S26', 'separuh'); T_IND = T('S26', 'Indonesia')
for i in range(10):
    x, y = -.56 + .28 * (i % 5), -.13 + .28 * (i // 5); b = bowl(f'PG{i}', .115, BX, (x, y, 0), M_bkl, False); inst('PG_n', NM, (0, .05, .11), .82, parent=b); popin(b, S['S26'] + .05 * i)
    if i in (0, 1, 2, 5, 6, 7):
        fl = empty(f'BDR{i}', (x, y + .08, .07), BX); cyl('BDR_t', (0, 0, 0), .006, .30, M_kay, seg=8, parent=fl); rbox('BDR_m', (.17, .008, .055), (.088, 0, .272), M_mrh, fl, .003); rbox('BDR_p', (.17, .008, .055), (.088, 0, .217), M_pth, fl, .003); popin(fl, T_SPR - .1 + .07 * (i % 5) + .05 * (i // 5))
spans(BX, [(S['S26'], S['S27'])])
CG = empty('CELENGAN', (0, 0, 0)); sphere('CG_b', (0, 0, 0), .20, M_pin, sx=1.2, sy=.95, sz=.95, seg=30, parent=CG); sphere('CG_m', (-.235, -.03, .02), .065, M_pin, sx=.7, seg=18, parent=CG); rbox('CG_l', (.10, .02, .012), (0, 0, .192), M_hit, CG, .004)
for s in (-1, 1):
    sphere('CG_h', (-.278, -.03 + s * .022, .02), .012, M_mrh, seg=8, parent=CG); sphere('CG_e', (-.17, -.03 + s * .115, .085), .030, M_ew, seg=14, parent=CG); sphere('CG_p', (-.187, -.035 + s * .128, .087), .019, M_ek, seg=14, parent=CG); cyl('CG_k', (-.11, s * .09, -.24), .04, .1, M_pin, seg=14, parent=CG); cyl('CG_k', (.11, s * .09, -.24), .04, .1, M_pin, seg=14, parent=CG)
    wg = empty('CG_w', (.02, s * .15, .08), CG); me = bpy.data.meshes.new('CGw'); me.from_pydata([(-.10, 0, 0), (.09, 0, 0), (-.05, s * .22, .02), (.10, s * .20, .02), (.10, s * .42, .02), (.02, s * .33, .02)], [], [(0, 1, 3, 2), (2, 3, 4, 5)]); o = link(bpy.data.objects.new('CG_wm', me), M_bod, wg); o.modifiers.new('s', 'SOLIDIFY').thickness = .016
    t = S['S27']; k = 0
    while t < S['S28']: key(wg, 'rotation_euler', t, (R(s * (38 if k % 2 else -22)), 0, 0), ip='SINE'); t += .13; k += 1
KN = cyl('KOIN', (0, 0, 0), .07, .014, M_mas, seg=28); KN.rotation_euler = (R(90), 0, 0); T_TAB = T('S27', 'tabungan'); T_TBG = T('S27', 'terbang')
mv(CG, 'location', [(S['S27'], (-.22, .22, 1.0)), (T_TAB, (-.22, .22, 1.04)), (T('S27', 'yang', 2), (-.22, .20, 1.0)), (T_TBG + .1, (-.36, .20, 1.50)), (S['S28'], (-1.2, .2, 2.2))]); key(CG, 'rotation_euler', 0, (0, 0, R(28))); spans(CG, [(S['S27'], S['S28'])])
mv(KN, 'location', [(T('S27', 'ini') - .1, (-.22, .22, 1.75)), (T_TAB + .12, (-.22, .22, 1.20))]); spans(KN, [(T('S27', 'ini') - .1, T_TAB + .12)])
T_SUP = T('S29', 'sup'); BS = bowl('SUP', .20, None, (.1, .52, .625)); inst('SUP_n', NM, (0, .07, .125), 1.05, (R(10), 0, .3), BS); spans(BS, [(S['S29'], DUR + 1)]); mv(BS, 'location', [(S['S29'], (.1, .66, .625)), (T_SUP, (.1, .66, .625)), (T('S29', 'depan') + .1, (.1, .40, .625))])
random.seed(4)
for i in range(0):
    u_ = sphere('UAP2', (0, 0, 0), .022, M_uap, seg=12); u_.visible_shadow = False; t0 = S['S29'] + i * .42; x = .1 + (1 if i % 2 else -1) * random.uniform(.09, .15); mv(u_, 'location', [(t0, (x, .42, .76)), (t0 + 1.1, (x + (.10 if x > .1 else -.10), .44, .92))], 'LINEAR'); key(u_, 'scale', 0, Z, ip='CONSTANT'); key(u_, 'scale', t0, (.4,) * 3, ip='SINE'); key(u_, 'scale', t0 + .55, (1.3,) * 3, ip='SINE'); key(u_, 'scale', t0 + 1.1, Z, ip='CONSTANT')
_fnt = bpy.data.fonts.load(HERE + '/Baloo2.ttf')
def papan(name, body, x, m, t0, rz):
    g = empty(name, (x, .74, .62)); g.rotation_euler = (0, R(rz), 0); cyl(name + 't', (0, .02, 0), .018, .62, M_kay, seg=10, parent=g); rbox(name + 'p', (.47, .05, .23), (0, 0, .70), m, g, .03); cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.font = _fnt; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = .122; cu.extrude = .003; cu.offset = .0025; o = link(bpy.data.objects.new(name + 'x', cu), M_white, g); o.location = (0, -.030, .70); o.rotation_euler = (R(90), 0, 0); popin(g, t0); return g
papan('PP_BRN', 'BERANI', -.32, M_hij, T('S30', 'berani') - .08, -6); papan('PP_OGH', 'OGAH', .52, M_mrh, T('S30', 'ogah') - .08, 6)
# sarang jatuh dari plafon licin (S14)
T_LIC = T('S14', 'licin'); T_NMP = T('S14', 'nempel'); NJ = inst('SRG_jatuh', NM, (.3, .8, H - .02), 1.5); mv(NJ, 'location', [(S['S14'], (.05, .8, H - .02)), (T_LIC, (.12, .8, H - .02)), (T('S14', 'sarangnya') + .25, (.50, .8, H - .03))]); key(NJ, 'location', T('S14', 'susah'), (.56, .8, H - .04), ip='QUAD', ease='EASE_IN'); key(NJ, 'location', T('S14', 'susah') + .55, (.62, .8, .10), ip='SINE'); key(NJ, 'rotation_euler', T('S14', 'susah'), (0, 0, 0)); key(NJ, 'rotation_euler', T('S14', 'susah') + .55, (R(25), R(200), 0)); spans(NJ, [(S['S14'], S['S15'])])
# ================================================================ anak walet
CH = empty('ANAK', (HX, HN.y - .062, HN.z + .008)); c1 = inst('ANK1', CHK, (0, 0, 0), 1.08, parent=CH); c2 = inst('ANK2', CHG, (0, 0, 0), 1.08, parent=CH)
T_ADA = T('S20', 'masih') - .1; T_SGL = T('S21', 'kesenggol'); T_JTH = T('S21', 'jatuh'); T_TBR = T('S22', 'terbang'); T_SAT, T_DUA, T_HAP = T('S23', 'satu'), T('S23', 'dua'), T('S23', 'hap')
gp = [(T_ADA, 0), (T_ADA + .5, 1), (T_ADA + .85, 0), (T_SGL + .1, 1), (S['S22'], 0), (S['S22'] + .7, 1), (S['S22'] + 1.0, 0), (T_SAT, 1), (T_SAT + .3, 0), (T_DUA, 1), (T_DUA + .25, 0)]
for t, g in [(0, 0)] + gp: key(c1, 'scale', t, Z if g else (1.08,) * 3, ip='CONSTANT'); key(c2, 'scale', t, (1.08,) * 3 if g else Z, ip='CONSTANT')
c0 = Vector((HX, HN.y - .062, HN.z + .008)); P_ = lambda x, z, y=0: tuple(c0 + Vector((x, y, z)))
mv(CH, 'location', [(T_ADA - .25, P_(0, -.075)), (T_ADA + .08, P_(0, .014)), (T_ADA + .2, P_(0, 0)), (T_SGL, P_(0, 0)), (T_SGL + .35, P_(-.03, .01, -.02)), (T('S21', 'anaknya'), P_(-.10, .0, -.05)), (T('S21', 'hampir') + .1, P_(-.155, -.055, -.065)), (T_JTH, P_(-.165, -.12, -.07)), (T_JTH + .30, P_(-.165, -.135, -.07))])
key(CH, 'location', S['S22'], P_(0, 0), ip='SINE')
for t in (T_SAT, T_DUA): mv(CH, 'location', [(t - .05, P_(0, 0)), (t + .13, P_(0, .09)), (t + .27, P_(0, 0))])
mv(CH, 'location', [(T_HAP - .12, P_(0, -.012)), (T_HAP, P_(0, .05))])
mv(CH, 'rotation_euler', [(T_ADA, (0, 0, 0)), (T_ADA + .6, (0, R(9), 0)), (T_ADA + 1.0, (0, 0, 0)), (T_SGL, (0, 0, 0)), (T('S21', 'anaknya'), (0, R(-22), 0)), (T('S21', 'hampir') + .1, (0, R(-50), 0)), (T_JTH, (0, R(-66), 0)), (T_JTH + .3, (0, R(-40), 0))]); key(CH, 'rotation_euler', S['S22'], (0, 0, 0), ip='CONSTANT')
spans(CH, [(T_ADA - .25, T_HAP)])
mv(HR_, 'rotation_euler', [(T_SGL - .02, (0, 0, 0)), (T_SGL + .10, (0, R(-15), 0)), (T_SGL + .22, (0, R(7), 0)), (T('S21', 'anaknya'), (0, R(-13), 0)), (T_JTH + .3, (0, R(-13), 0))]); key(HR_, 'rotation_euler', S['S22'], (0, 0, 0), ip='CONSTANT')
# ================================================================ penerbangan
fly([(-9, -4, 4.6), (-6, -2, 3.4), (-4, .6, 2.2), (-2.6, 1.38, 1.96), (-1.6, 1.5, 1.9)], T('S04', 'satu') - .25, T('S04', 'satu') + 1.15, 1.7, 0)
random.seed(20)
for i in range(10):
    a = random.uniform(-1, 1); t0 = T('S04', 'sepuluh') - .55 + i * .07; fly([(-9 + a, -5 + a * 2, 4.0 + random.uniform(-1, 1.2)), (-6 + a, -2.4, 3.2 + a), (-3.8, .8, 2.1 + .25 * a), (-2.5, 1.38, 1.96)], t0, t0 + 1.0, 1.5, i)
for i in range(46):                                                        # serombongan: dari lubang muter di dalam ruang (belahan)
    t0 = T_S4b - .5 + i * .035; y = random.uniform(.6, 3.2); z = random.uniform(.7, 2.35); rx = random.uniform(.8, 1.8)
    fly([(-8.5, 1.4 + random.uniform(-2.5, 1.5), 2.6 + random.uniform(-1, 2)), (-4.6, 1.4 + random.uniform(-.6, .4), 2.1 + random.uniform(-.3, .5)), (-2.4, 1.38, 1.96 + random.uniform(-.1, .1)), (-1.0, y, z), (rx, y + .4, z + .1), (rx * .5, y - .5, z - .3), (-1.1, y, z - .1), (.5, y + .3, z + .2)], t0, t0 + 2.6, 1.15, i)
def orbit_in(n, t0, t1, seed, s=1.1, zr=(.8, 2.2), spd=1.7, yr=(.7, 3.0), cx=0.0, zo=0.0):
    random.seed(seed)
    for i in range(n):
        y, z, r_, ph, d = random.uniform(*yr), random.uniform(*zr), random.uniform(.6, 1.6), random.uniform(0, 6.28), random.choice((-1, 1)); m = max(5, int((t1 - t0) * spd / r_ * 1.4) + 5); pts = [(cx + r_ * math.cos(ph + d * k * .9), min(3.4, max(.45, y + .55 * math.sin(ph + d * k * .9))), zo + z + .14 * math.sin(k * 1.3 + i)) for k in range(m)]
        L_ = sum((Vector(a) - Vector(b)).length for a, b in zip(pts, pts[1:])); fly(pts, t0, t1, s, i)
def cloud_out(n, t0, t1, seed, c=(-5.2, 0, 3.8), s=1.5):
    random.seed(seed)
    for i in range(n): r_, ph, z = random.uniform(1.2, 4.2), random.uniform(0, 6.28), random.uniform(-1.6, 1.8); m = max(5, int((t1 - t0) * 2.4) + 4); fly([(c[0] + r_ * 1.2 * math.cos(ph + k * .55), c[1] + r_ * .7 * math.sin(ph + k * .55), c[2] + z + .3 * math.sin(k + i)) for k in range(m)], t0, t1, s, i)
cloud_out(24, S['S05'], S['S06'], 5)
orbit_in(9, S['S06'], T('S06', 'waletnya'), 7, yr=(1.9, 3.0)); random.seed(9)
for i in range(16): y = random.uniform(.6, 3); fly([(random.uniform(-.5, 1.8), y, random.uniform(.8, 2.2)), (random.uniform(-.9, .5), y * .7 + .4, random.uniform(1.2, 2.2)), (-2.4, 1.38, 1.96), (-4.5, .6, 2.6), (-8, -1, 4)], T('S06', 'waletnya') + i * .055, T('S06', 'waletnya') + i * .055 + 1.15, 1.25, i)
orbit_in(6, S['S08'], S['S09'], 14, 1.15, yr=(2.0, 3.0)); orbit_in(5, S['S09'], S['S10'], 15, yr=(2.0, 3.0)); eb = fly([(ECO.x + .5, ECO.y + .2, ECO.z + .1), tuple(ECO), (ECO.x - .1, ECO.y - .05, ECO.z), tuple(ECO + Vector((-.16, -.05, .03)))], S['S12'], T('S12', 'terus') + .5, 2.3, 0); 
orbit_in(5, T('S12', 'terus') + .5, S['S14'], 17, 1.3, (1.3, 2.1), yr=(2.0, 3.1)); orbit_in(5, S['S14'], S['S15'], 18, 1.0, (.8, 1.7), yr=(1.6, 3)); orbit_in(7, S['S16'], S['S17'], 19, 1.0, (1.0, 2.0), yr=(1.9, 3)); orbit_in(5, S['S19'], S['S20'], 21, 1.0, (.8, 1.8), yr=(1.8, 3))
fly([P_(0, .06), P_(.10, .06, -.12), P_(.34, .02, -.30), P_(.80, .0, -.55), P_(1.6, .02, -1.0)], T_HAP, T_HAP + .85, 1.25, 1)
orbit_in(4, T_HAP, S['S24'], 23, 1.0, (.9, 1.8), yr=(1.8, 3)); cloud_out(30, S['S25'], S['S26'], 25, (-5.0, .5, 4.0)); orbit_in(5, S['S26'], S['S27'], 26, 1.0, (1.3, 2.1), yr=(1.8, 3.0)); orbit_in(5, S['S27'], S['S28'], 27, 1.0, (1.0, 2.1), yr=(1.7, 3.0))
orbit_in(16, S['S28'], S['S29'], 28, 1.2); orbit_in(8, S['S28'], S['S29'], 29, 1.2, zo=-H - .2); orbit_in(8, S['S28'], S['S29'], 30, 1.2, zo=-2 * H - .4); cloud_out(14, S['S28'], S['S29'], 31, (-6, 1, 4)); orbit_in(6, S['S29'], DUR + .1, 32, .95, (1.5, 2.15), yr=(1.9, 3.1))
# ================================================================ WANN
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
for k in 'LR':
    cyl('W_bot' + k, (0, 0, 0), .088, .15, M_boot, seg=20, r2=.094, parent=J['ft' + k], smooth=True)
    for n in ('W_shoe', 'W_sole'): bpy.data.objects[n + k].data.materials[0] = M_boot
SNT = empty('W_senter', (0, 0, .10), hd); tp_ = cyl('W_tali', (0, 0, 0), .262, .035, M_kbl, seg=40, parent=SNT, smooth=True); tp_.scale = (1, .96, 1); M_snt = new_mat('senter', (1, .97, .85), .3, emit=2.5)
for n, y, r_, h_, m in (('W_snt', -.245, .040, .05, M_kbl), ('W_sntk', -.293, .034, .004, M_snt)): s_ = cyl(n, (0, y, -.012), r_, h_, m, seg=18, parent=SNT); s_.rotation_euler = (R(90), 0, 0)
SEN = [(S['S14'], S['S25'])]; spans(SNT, SEN)
sl = bpy.data.lights.new('LGT_senter', 'SPOT'); sl.color = (1, .95, .82); sl.spot_size = R(52); sl.spot_blend = .8; sl.shadow_soft_size = .03; slo = bpy.data.objects.new('LGT_senter', sl); col.objects.link(slo); slo.parent = SNT; slo.location = (0, -.40, .02); slo.rotation_euler = (R(94), 0, 0); key(sl, 'energy', 0, 0, ip='CONSTANT'); key(sl, 'energy', S['S14'], 22, ip='CONSTANT'); key(sl, 'energy', S['S25'], 0, ip='CONSTANT')
J1, F1C = J, FC_; J2, F2_ = TK['make_wann'](); J2['root'].location = (-5.6, -1.35, GZ); J2['root'].rotation_euler = (0, 0, R(12)); MB = new_mat('kaos_tetangga', (.25, .52, .80), .8); MR = new_mat('rambut_putih', (.80, .79, .76), .6)
def anak2(o):
    for c in o.children: yield c; yield from anak2(c)
for o in list(anak2(J2['root'])) + [o for o in bpy.data.objects if o.name.startswith(('W_torso.', 'W_arm'))]:
    if o.type == 'FONT': o.hide_render = True
    if o.type == 'MESH':
        for sl_ in o.material_slots:
            if o.name.startswith(('W_torso.0', 'W_armL.0', 'W_armR.0')) and sl_.material.name.startswith('kaos'): sl_.link = 'OBJECT'; sl_.material = MB
            if sl_.material.name.startswith('rambut'): sl_.link = 'OBJECT'; sl_.material = MR
def raw2(t, p):
    for j in JN: TK['key'](J2[j], 'rotation_euler', t, tuple(R(v) for v in p.get(j, (0, 0, 0))), 'BEZIER')
inc('anim_kit.py', globals()) if False else exec(compile(open(HERE + '/anim_kit.py', encoding='utf8').read(), 'anim_kit.py', 'exec'))
KUP = dict(shL=(-12, 146, 0), shR=(-12, -146, 0), elL=(-6, 30, 0), elR=(-6, -30, 0), spine=(8, 0, 0), neck=(6, 0, 0))
T_KUP = T('S05', 'nutup') - .1; raw2(0, POS['heran']); raw2(S['S05'], POS['heran']); raw2(T_KUP, POS['heran']); raw2(T_KUP + .2, KUP); t = T_KUP + .4; k = 0
while t < S['S06']: raw2(t, dict(KUP, spine=(8, 5 if k % 2 else -5, 0))); t += .2; k += 1
for ly, seq in (('mata', [(0, 'mata_buka'), (S['S05'], 'mata_kaget'), (T_KUP, 'mata_merem')]), ('mulut', [(0, 'mulut_datar'), (T_KUP, 'mulut_lebar')])):
    for t, n in seq: TK['face_set'](F2_, ly, t, n)
POS.update({
 'tarik': dict(shR=(-168, 14, 0), elR=(-8, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(-5, 0, 0), neck=(-8, 0, 0)), 'tarikB': dict(shR=(-140, 14, 0), elR=(-40, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(4, 0, 0)),
 'dorong': dict(shL=(-84, -8, 0), shR=(-84, 8, 0), elL=(-8, 0, 0), elR=(-8, 0, 0), spine=(20, 0, 0), hipL=(-34, 0, 0), knL=(30, 0, 0), hipR=(22, 0, 0), knR=(10, 0, 0), pz=-.02),
 'kipas': dict(shR=(-62, 10, 0), elR=(-112, 0, 0), shL=(0, 14, 0), elL=(-10, 0, 0), spine=(10, 0, 0), neck=(8, -8, 0)), 'kipasB': dict(shR=(-62, -16, 0), elR=(-96, 0, 0), shL=(0, 14, 0), elL=(-10, 0, 0), spine=(12, 0, 0), neck=(8, 8, 0)),
 'silau': dict(shR=(-112, 24, 0), elR=(-78, 0, -30), shL=(0, 14, 0), elL=(-14, 0, 0), spine=(-6, 0, 0)), 'palu': dict(shR=(-150, -6, 0), elR=(-50, 0, 0), shL=(-95, 4, 0), elL=(-10, 0, 0), spine=(-4, 0, 0)), 'paluB': dict(shR=(-100, -4, 0), elR=(-14, 0, 0), shL=(-95, 4, 0), elL=(-10, 0, 0), spine=(5, 0, 0)),
 'raih': dict(shL=(-120, -8, 0), elL=(-16, 0, 0), shR=(-30, -22, 0), elR=(-46, 0, 0), spine=(3, 0, 0)), 'tadah': dict(shL=(-98, -14, 0), shR=(-98, 14, 0), elL=(-28, 0, 0), elR=(-28, 0, 0), spine=(9, 0, 0)),
 'saji': dict(shL=(-66, -8, 0), shR=(-66, 8, 0), elL=(-22, 0, 0), elR=(-22, 0, 0), spine=(12, 0, 0)), 'tuang': dict(shL=(-72, -6, 0), shR=(-72, 6, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), spine=(14, 0, 0)),
 'tawar': dict(shL=(-34, 62, 0), shR=(-34, -62, 0), elL=(-46, 0, 0), elR=(-46, 0, 0), spine=(-3, 0, 0), neck=(0, 7, 0)), 'panjat': dict(shL=(-105, -4, 0), shR=(-140, 4, 0), elL=(-40, 0, 0), elR=(-20, 0, 0), hipL=(-55, 0, 0), knL=(70, 0, 0)), 'panjatB': dict(shL=(-140, -4, 0), shR=(-105, 4, 0), elL=(-20, 0, 0), elR=(-40, 0, 0), hipR=(-55, 0, 0), knR=(70, 0, 0)),
})
W2 = T
# S01
cut(0, 'dorong', (.35, 1.35), 82); key(J['root'], 'location', 0, (.10, 1.35, 0), ip='SINE'); key(J['root'], 'location', T_MAT - .1, (.95, 1.15, 0), ip='SINE'); eye(0, 'buka')
cut(T_MAT - .06, 'tarik', (.02, 1.20), 14); go(T_LMP - .14, 'tarikB', .12); cut(T_PNY - .02, 'pinggang', (0, 1.0), 0); eye(T_PNY, 'senang'); go(T('S01', 'walet') - .1, 'sorak', .22)
# S02
KR = rbox('KRS', (.40, .36, .30), (-.25, 1.12, .15), M_kay, None, .02); spans(KR, [(S['S02'], S['S03']), (S['S11'], S['S14']), (S['S22'], S['S23'])]); cut(S['S02'], 'nunggu', (-.25, 1.05), 10); eye(S['S02'], 'buka'); eye(T('S02', 'nggak'), 'kiri'); go(T('S02', 'ada'), 'nungguB', .4); eye(T('S02', 'datang'), 'merem')
# S03
cut(S['S03'], 'raih', (-1.42, .62), -62, .66); eye(S['S03'], 'buka'); eye(T_SPK + .1, 'senang'); go(T('S03', 'suara') - .1, 'jelasin', .22)
cut(T_LB, 'diri', (0, 60), 0)
# S04
cut(T_S4b, 'kaget', (.55, .75), -14); eye(T_S4b, 'kaget'); mouth(T_S4b, S['S05'], 'lebar'); go(T('S04', 'serombongan'), 'sorak', .22); eye(T('S04', 'serombongan') + .2, 'senang')
cut(S['S05'], 'diri', (0, 60), 0)
# S06
cut(S['S06'], 'kipas', (.10, .85), 6); eye(S['S06'], 'buka'); t = S['S06'] + .22; k = 1
while t < T('S06', 'waletnya') - .15: raw(t, 'kipasB' if k % 2 else 'kipas'); _lp[0] = 'kipasB' if k % 2 else 'kipas'; t += .2; k += 1
cut(T('S06', 'waletnya') - .05, 'kaget', (.75, .9), -34); eye(T('S06', 'waletnya') - .05, 'kaget'); mouth(T('S06', 'waletnya'), S['S07'], 'o')
# S07-S08
EM = ember('EMB', (0, 0, 0), M_mrh, .13, .22); hold(EM, J, 'R', (-.14, -.12, -.06), (74, 0, 0)); spans(EM, [(S['S07'], S['S08'])]); cut(S['S07'], 'tuang', (.42, 1.02), 158); key(J['root'], 'rotation_euler', S['S07'], (0, 0, R(150)), ip='CONSTANT'); eye(S['S07'], 'buka')
AL = cyl('TUANG', (.22, 1.55, .20), .035, .44, M_air, seg=14, r2=.055, smooth=True); spans(AL, [(T('S07', 'taruh'), E['S07'] + .1)])
cut(S['S08'], 'jelasin', (.30, .92), 6); eye(S['S08'], 'senang'); go(T('S08', 'kayak') - .1, 'sorak', .25)
# S09
cut(S['S09'], 'silau', (.55, 1.05), 28); eye(S['S09'], 'merem'); go(T('S09', 'dari'), 'tunjuk', .24); eye(T('S09', 'dari'), 'buka')
# S10
HM = empty('PALU'); cyl('PL_g', (0, 0, -.20), .014, .24, M_kay, seg=10, parent=HM); rbox('PL_k', (.05, .15, .05), (0, -.01, -.21), M_metal, HM, .01); hold(HM, J, 'R', (0, 0, -.02), (-60, 0, 0)); spans(HM, [(S['S10'], T_GLP)])
cut(S['S10'], 'palu', (-.95, 3.15), 165); eye(S['S10'], 'buka'); t = T_TTP - .22; k = 0
while t < T_GLP - .15: raw(t, 'paluB' if k % 2 else 'palu'); _lp[0] = 'paluB' if k % 2 else 'palu'; t += .16; k += 1
cut(T_GLP - .04, 'heran', (.0, .85), 4); eye(T_GLP - .04, 'buka'); 
# S11
cut(S['S11'], 'heran', (-.2, .75), 6); eye(S['S11'], 'kiri'); headk([(S['S11'], (0, 0, 0)), (S['S11'] + .4, (0, 0, R(0) + 14)), (T('S11', 'lihat'), (0, 0, -14)), (E['S11'], (0, 8, 0))]); eye(T('S11', 'lihat'), 'buka')
# S12-S13
cut(S['S12'], 'diri', (0, 60), 0); cut(T('S12', 'terus') + .5, 'liatatas', (-.55, .95), 14); eye(T('S12', 'terus') + .5, 'kaget'); mouth(T('S12', 'terus') + .5, S['S13'], 'o'); go(T('S13', 'ekolokasi') - .1, 'sorak', .24); eye(T('S13', 'ekolokasi'), 'senang')
# S14
cut(S['S14'], 'liatatas', (-.42, .95), 22); eye(S['S14'], 'buka'); go(T('S14', 'susah') - .05, 'kaget', .16); eye(T('S14', 'susah'), 'kaget'); mouth(T('S14', 'susah'), S['S15'], 'o')
# S15-S16
cut(S['S15'], 'angkat', (-.35, .72), 8); eye(S['S15'], 'buka')
for t in TF: raw(t - .14, 'dorongA'); raw(t + .04, 'angkat')
_lp[0] = 'angkat'; go(T('S15', 'kasar') - .05, 'pinggang', .24); eye(T('S15', 'kasar'), 'senang'); cut(S['S16'], 'tunjuk', (-.62, .62), -8); 
# S17-S18
cut(S['S17'], 'diri', (0, 60), 0); T_DAN = T('S18', 'dan') - .04; cut(T_DAN, 'kaget', (.1, .95), 0); eye(T_DAN, 'kaget'); go(T('S18', 'dimakan') - .1, 'pamer', .24); B8 = bowl('B8', .15, J['spine'], (0, -.33, .10)); popin(B8, T('S18', 'dimakan') - .08, S['S19']); eye(T('S18', 'orang'), 'kiri')
# S19-S21
cut(S['S19'], 'panjat', (TGX, .42), 178); eye(S['S19'], 'buka'); key(J['root'], 'location', S['S19'], (TGX, .42, .10), ip='LINEAR'); T_SIAP = T('S19', 'siap') - .06; key(J['root'], 'location', T_SIAP - F1, (TGX, .60, .72), ip='CONSTANT')
for i in range(4): raw(S['S19'] + i * .26, 'panjatB' if i % 2 else 'panjat')
cut(T_SIAP, 'tawar', (TGX - .04, .80), -12, TGH + .02); eye(T_SIAP, 'senang'); NGK = (TGX - .02, .74)
cut(S['S20'], 'raih', NGK, -52, TGH + .02); eye(S['S20'], 'buka'); go(T_ADA, 'kaget', .2); eye(T_ADA, 'kaget'); mouth(T_ADA, S['S21'], 'o'); 
cut(S['S21'], 'raih', NGK, -52, TGH + .02); eye(S['S21'], 'senang'); eye(T_SGL + .15, 'kaget'); mouth(T_SGL + .1, S['S22'], 'lebar'); go(T('S21', 'hampir'), 'tadah', .2)
# tangan nadah (close up) S21
TGN = empty('NADAH', (0, 0, 0)); mk = bpy.data.materials['kulit']; pl_ = sphere('NDH_p', (0, 0, 0), .085, mk, sx=1.25, sy=1.0, sz=.42, seg=26, parent=TGN)
for i in range(4): f_ = sphere('NDH_j', (-.105 - .004 * (i % 3), -.055 + .036 * i, .022), .023, mk, sx=1.9, sy=.85, sz=.85, seg=14, parent=TGN); f_.rotation_euler = (0, R(28), 0)
f_ = sphere('NDH_t', (.03, -.085, .025), .024, mk, sx=1.6, sz=.9, seg=14, parent=TGN); f_.rotation_euler = (0, R(-20), R(35)); ln_ = cyl('NDH_l', (.07, .01, -.015), .040, .9, mk, seg=18, r2=.05, parent=TGN, smooth=True); ln_.rotation_euler = (0, R(104), R(4))
mv(TGN, 'location', [(T('S21', 'anaknya'), P_(.35, -.70, -.05)), (T('S21', 'hampir') + .05, P_(.25, -.55, -.07)), (T_JTH - .02, P_(-.14, -.185, -.075)), (T_JTH + .3, P_(-.14, -.165, -.075))]); spans(TGN, [(T('S21', 'anaknya'), S['S22'])])
# S22 nunggu
cut(S['S22'], 'nunggu', (-.25, 1.05), 8); key(J['root'], 'location', S['S22'], (-.25, 1.05, 0), ip='CONSTANT'); eye(S['S22'], 'buka'); go(T('S22', 'tungguin'), 'nungguB', .5); eye(T('S22', 'sampai'), 'merem'); eye(T('S22', 'bisa'), 'buka'); go(T('S22', 'bisa'), 'nunggu', .3)
cut(S['S23'], 'diri', (0, 60), 0); T_SRK = T('S23', 'sarangnya') - .08; cut(T_SRK, 'sorak', (TGX - .02, .74), -44, TGH + .02); eye(T_SRK, 'senang')
# S24
cut(S['S24'], 'raih', NGK, -52, TGH + .02); eye(S['S24'], 'buka'); NP = inst('PEGANG', NM, (0, -.33, .16), 1.25, (0, 0, 0), J['spine']); cut(T_PGG, 'pamer', NGK, -22, TGH + .02); eye(T_PGG, 'senang'); spans(NP, [(T_PGG, T_BRSH)])
cut(T_BRSH, 'saji', (.12, 1.08), 0); eye(T_BRSH, 'buka')
cut(S['S25'], 'diri', (0, 60), 0)
# S26-S28
cut(S['S26'], 'tawar', (.1, 1.10), 0); eye(S['S26'], 'buka'); go(T_SPR, 'sorak', .22); eye(T_SPR, 'senang'); go(T('S26', 'dipasok') - .1, 'pinggang', .24)
cut(S['S27'], 'jelasin', (.40, .95), -10); eye(S['S27'], 'buka'); go(T_TAB, 'pamer', .2); eye(T('S27', 'yang', 2), 'kaget'); go(T('S27', 'bisa'), 'kaget', .2)
cut(S['S28'], 'dadah1', (0, .7), 0); eye(S['S28'], 'senang'); t = S['S28'] + .28; k = 0
while t < S['S29'] - .2: raw(t, 'dadah2' if k % 2 == 0 else 'dadah1'); _lp[0] = 'dadah2' if k % 2 == 0 else 'dadah1'; t += .28; k += 1
# S29-S31
cut(S['S29'], 'saji', (.1, 1.12), 0); eye(S['S29'], 'buka'); eye(T('S29', 'depan'), 'senang'); cut(S['S30'], 'tawar', (.1, 1.12), 0); eye(S['S30'], 'buka'); eye(T('S30', 'ogah'), 'senang'); go(T('S30', 'ogah') + .2, 'jelasin', .24); go(S['S31'], 'dadah1', .22); t = S['S31'] + .5; k = 0
while t < DUR: raw(t, 'dadah2' if k % 2 == 0 else 'dadah1'); t += .30; k += 1
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
exec(compile(open(HERE + '/mouth_kit.py', encoding='utf8').read(), 'mouth_kit.py', 'exec'))
# ================================================================ cahaya per bagian
exec(compile(open(HERE + '/stage_kit.py', encoding='utf8').read(), 'stage_kit.py', 'exec'))
def night(o): o.data.energy
STAGE.update({'ruang': dict(STAGE['siang'], se=1.5, az=30, el=40, bg=.50, fe=20), 'remang': dict(STAGE['siang'], sc_=(.75, .82, 1.0), se=.55, az=34, el=38, bg=.24, fe=12, fc=(1, .85, .66)), 'panas': dict(STAGE['terik'], sc_=(1, .66, .34), se=2.4, az=28, el=36, bg=.42, fe=26, fc=(1, .72, .45)),
 'adem': dict(STAGE['siang'], sc_=(.72, .90, 1.0), se=1.25, az=30, el=40, bg=.42, fe=22, fc=(.75, .92, 1)), 'gelap': dict(STAGE['malam'], se=.55, bg=.30, fe=30, fc=(.55, .68, 1.0), az=30, el=40), 'senter': dict(STAGE['siang'], sc_=(.80, .84, 1.0), se=.8, az=34, el=34, bg=.28, fe=26, fc=(1, .88, .70)), 'hangat': dict(STAGE['emas'], se=1.5, az=32, el=36, bg=.42, fe=32, fc=(1, .86, .68))})
for n_ in ('ruang', 'remang', 'panas', 'adem', 'gelap', 'senter', 'hangat'): STAGE[n_]['gr'] = (.16, .17, .22) if n_ == 'gelap' else (.40, .36, .30)
for t, n in ((0, 'remang'), (T_LMP, 'gelap'), (T_PNY - .02, 'adem'), (S['S02'], 'remang'), (S['S03'], 'ruang'), (T_LB, 'emas'), (S['S04'], 'senja'), (T_S4b, 'hangat'), (S['S05'], 'senja'), (S['S06'], 'panas'), (S['S07'], 'ruang'), (S['S08'], 'adem'), (S['S09'], 'remang'), (T_GLP + .05, 'gelap'), (S['S14'], 'senter'), (S['S16'], 'hangat'), (S['S17'], 'senter'), (S['S18'], 'hangat'),
              (S['S19'], 'senter'), (S['S21'], 'hangat'), (S['S22'], 'ruang'), (S['S23'], 'hangat'), (S['S24'], 'senter'), (S['S25'], 'senja'), (S['S26'], 'hangat'), (S['S28'], 'emas'), (S['S29'], 'hangat')): stage(t, n)
stage(S['S05'], 'senja', se=2.4, bg=.8, fe=40); stage(T_PNY - .02, 'adem', se=1.6, bg=.6)
for i, n in enumerate(('hangat', 'gelap', 'ruang', 'gelap', 'hangat')): stage(S['S22'] + .55 + i * .38, n, **(dict(se=.35, bg=.14, fe=9) if n == 'gelap' else {}))
_st.sort(key=lambda x: x[0]); _u = {}
for x in _st: _u[round(x[0], 3)] = x
_st[:] = list(_u.values()); apply_stage()
# lampu rim & isi interior yang ikut suasana
dk = [(0, 1), (T_LMP, .35), (T_PNY - .02, .7), (S['S02'], .7), (T_LB, 0), (T_S4b, 1), (S['S05'], 0), (S['S06'], 1), (T_GLP + .05, .30), (S['S14'], .9), (S['S25'], 0), (S['S26'], 1)]
rim = pt('LGT_rim', (.5, 3.2, 2.15), 62, dk, (1, .82, .58), typ='AREA', size=2.4); rim.rotation_euler = Vector((-.1, -1, -.62)).to_track_quat('-Z', 'Y').to_euler()
rim2 = pt('LGT_rim2', (-.2, -.6, 2.45), 34, dk, (1, .90, .76), typ='AREA', size=2.6); rim2.rotation_euler = Vector((0, .8, -.75)).to_track_quat('-Z', 'Y').to_euler()
pt('LGT_eko', tuple(ECO + Vector((0, -.5, .2))), 22, [(0, 0), (S['S12'], 1), (S['S14'], 0)], (.35, .65, 1.0), .2); pt('LGT_srg', (HX - .5, .15, H - .55), 7, [(0, 0), (S['S17'], 1), (T_DAN, 0), (S['S20'], 1), (S['S22'], 0), (S['S23'], 1), (T_BRSH, 0)], (1, .86, .66), .15)
STR = empty('BINTANG', (0, 0, 0))
# ================================================================ kamera
FOC = []; CUTS = []; YS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0); YS.append(min(c[1], c2[1]))
cam_d.lens = 32; cam_d.clip_start = .03; W_ = T
SH(0, T_MAT - .06, (-.15, -3.4, 1.25), (.42, 1.3, .88), (.05, -3.1, 1.2), (.52, 1.3, .86), 8)
SH(T_MAT - .06, T_PNY - .02, (-.50, -1.15, 1.25), (.10, 1.2, 1.22), (-.44, -1.0, 1.25), (.10, 1.2, 1.22), 5.6)
SH(T_PNY - .02, S['S02'], (-6.5, -15.5, 1.8), (0, 1, -1.4), (-5.8, -14.2, 1.6), (0, 1, -1.35))
SH(S['S02'], S['S03'], (.55, -2.2, .95), (-.22, 1.1, .82), (.42, -1.9, .95), (-.22, 1.1, .82), 5.6)
SH(S['S03'], W_('S03', 'suara') - .08, (.30, -1.7, 1.55), (-1.72, .75, 1.55), (.20, -1.5, 1.55), (-1.78, .75, 1.60), 5.6)
SH(W_('S03', 'suara') - .08, T_LB, (-.95, -.65, 1.85), (-2.0, .72, 1.86), (-1.05, -.50, 1.85), (-2.0, .72, 1.86), 4)
SH(T_LB, S['S04'], (-5.6, -1.9, 2.3), (-2.5, 1.35, 1.95), (-5.2, -1.6, 2.25), (-2.5, 1.35, 1.95), 8)
SH(S['S04'], W_('S04', 'terus') - .05, (-7.2, -4.2, 1.5), (-3.6, 1.0, 2.35), (-6.9, -3.9, 1.5), (-3.6, 1.0, 2.35))
SH(W_('S04', 'terus') - .05, T_S4b, (-6.0, -3.0, .9), (-3.1, 1.2, 2.2), (-5.7, -2.7, .9), (-3.1, 1.2, 2.2))
SH(T_S4b, S['S05'], (.35, -3.9, 1.2), (-.10, 1.3, 1.30), (.25, -3.4, 1.2), (-.05, 1.3, 1.28), 8)
SH(S['S05'], W_('S05', 'tetangga') - .06, (-10.2, -10.5, GZ + 2.2), (-4.2, 0, GZ + 5.0), (-9.6, -9.9, GZ + 2.1), (-4.2, 0, GZ + 5.0))
SH(W_('S05', 'tetangga') - .06, S['S06'], (-5.95, -3.75, GZ + 1.15), (-5.6, -1.35, GZ + 1.02), (-5.9, -3.45, GZ + 1.12), (-5.6, -1.35, GZ + 1.03), 5.6)
SH(S['S06'], W_('S06', 'waletnya') - .05, (.05, -1.75, 1.15), (-.32, .8, 1.02), (.0, -1.55, 1.13), (-.32, .8, 1.02), 5.6)
SH(W_('S06', 'waletnya') - .05, S['S07'], (1.75, -2.4, 1.15), (-.75, 1.3, 1.45), (1.6, -2.2, 1.15), (-.8, 1.3, 1.48), 8)
SH(S['S07'], S['S08'], (-1.15, -1.55, 1.85), (.05, 1.5, .52), (-1.0, -1.35, 1.75), (.05, 1.5, .50), 8)
SH(S['S08'], W_('S08', 'kayak') - .1, (-.35, -1.9, 1.05), (.08, 1.0, .98), (-.30, -1.7, 1.05), (.08, 1.0, .98), 5.6)
SH(W_('S08', 'kayak') - .1, S['S09'], (1.0, -4.0, 1.75), (-.1, 1.6, 1.10), (.8, -3.7, 1.65), (-.1, 1.6, 1.10))
SH(S['S09'], W_('S09', 'dari') - .05, (-.55, -2.7, 1.0), (.18, 1.6, 1.18), (-.45, -2.4, 1.0), (.18, 1.6, 1.18), 8)
SH(W_('S09', 'dari') - .05, S['S10'], (.05, 1.45, 1.55), (-.55, DP, 1.72), (-.05, 1.65, 1.58), (-.60, DP, 1.72), 5.6)
SH(S['S10'], T_GLP - .04, (.75, .35, 1.45), (-.55, 3.5, 1.40), (.65, .45, 1.45), (-.40, 3.5, 1.40), 8)
SH(T_GLP - .04, S['S11'], (.0, -2.8, 1.15), (0, 1.0, 1.15), (.0, -2.5, 1.15), (0, 1.0, 1.15))
SH(S['S11'], S['S12'], (.05, -.95, 1.10), (-.2, .75, 1.07), (.03, -.75, 1.10), (-.2, .75, 1.07), 4)
SH(S['S12'], W_('S12', 'terus') - .03, (ECO.x - .75, ECO.y - 1.45, ECO.z + .02), tuple(ECO + Vector((-.08, 0, 0))), (ECO.x - .62, ECO.y - 1.25, ECO.z + .02), tuple(ECO + Vector((-.10, 0, .02))), 5.6)
SH(W_('S12', 'terus') - .03, W_('S12', 'kayak') - .05, (.7, -4.6, 1.6), (0, 1.6, 1.25), (.6, -4.2, 1.55), (0, 1.6, 1.25))
SH(W_('S12', 'kayak') - .05, S['S13'], (-.60, -1.3, 1.18), (-.40, 1.0, 1.28), (-.58, -1.1, 1.18), (-.40, 1.0, 1.28), 5.6)
SH(S['S13'], S['S14'], (1.5, -4.0, 2.0), (-.05, 1.5, 1.20), (1.2, -3.6, 1.9), (-.05, 1.5, 1.20))
SH(S['S14'], W_('S14', 'sarangnya') - .05, (-.35, -1.0, 1.72), (.12, .85, 2.35), (-.25, -.9, 1.72), (.18, .85, 2.36), 5.6)
SH(W_('S14', 'sarangnya') - .05, S['S15'], (.55, -3.2, 1.05), (.02, 1.0, 1.38), (.5, -2.9, 1.05), (.02, 1.0, 1.32), 8)
SH(S['S15'], W_('S15', 'yang') - .05, (.45, -2.9, 1.05), (-.10, 1.2, 1.62), (.38, -2.7, 1.05), (-.10, 1.2, 1.62), 8)
SH(W_('S15', 'yang') - .05, S['S16'], (.95, -.35, 2.02), (.15, .95, 2.46), (.80, -.20, 2.05), (.15, .95, 2.47), 5.6)
SH(S['S16'], S['S17'], (.55, -3.1, 1.0), (-.08, 1.2, 1.55), (.45, -2.85, 1.0), (-.08, 1.2, 1.55), 8)
hv = tuple(HN)
SH(S['S17'], T_LIUR - .05, (HX - .55, HN.y - 1.15, HN.z - .06), (HX, HN.y, HN.z - .06), (HX - .45, HN.y - .98, HN.z - .04), (HX, HN.y, HN.z - .06), 5.6)
SH(T_LIUR - .05, S['S18'], (HX + .28, HN.y - .80, HN.z + .10), (HX, HN.y - .03, HN.z - .035), (HX + .22, HN.y - .68, HN.z + .09), (HX, HN.y - .03, HN.z - .035), 5.6)
SH(S['S18'], T_DAN, (HX - .22, HN.y - .62, HN.z - .10), (HX - .01, HN.y - .06, HN.z - .06), (HX - .18, HN.y - .54, HN.z - .11), (HX - .01, HN.y - .06, HN.z - .07), 5.6)
SH(T_DAN, S['S19'], (-.10, -1.55, 1.10), (.1, .9, 1.0), (-.06, -1.35, 1.10), (.1, .9, 1.0), 5.6)
SH(S['S19'], T_SIAP, (-.85, -2.6, 1.05), (.72, .75, 1.35), (-.75, -2.4, 1.15), (.72, .75, 1.50), 8)
SH(T_SIAP, S['S20'], (.10, -1.35, 2.00), (.86, .80, 2.06), (.15, -1.2, 2.02), (.84, .80, 2.08), 5.6)
SH(S['S20'], T_ADA - .06, (.18, -1.35, 2.22), (.72, .85, 2.25), (.22, -1.1, 2.24), (.70, .85, 2.28), 5.6)
SH(T_ADA - .06, S['S21'], (HX - .12, HN.y - .88, HN.z + .14), (HX + .04, HN.y - .03, HN.z + .02), (HX - .08, HN.y - .72, HN.z + .12), (HX + .03, HN.y - .03, HN.z + .02), 5.6)
SH(S['S21'], W_('S21', 'anaknya') - .04, (.05, -1.05, 2.18), (.68, .85, 2.27), (.10, -.95, 2.18), (.68, .85, 2.28), 5.6)
SH(W_('S21', 'anaknya') - .04, S['S22'], (HX - .28, HN.y - .95, HN.z - .02), (HX - .06, HN.y - .05, HN.z - .05), (HX - .24, HN.y - .80, HN.z - .05), (HX - .08, HN.y - .05, HN.z - .06), 5.6)
SH(S['S22'], T('S22', 'sampai') - .05, (.75, -2.7, .72), (.02, 1.0, 1.35), (.65, -2.5, .72), (.02, 1.0, 1.35), 8)
SH(T('S22', 'sampai') - .05, S['S23'], (-.10, -1.05, .92), (-.22, 1.0, .85), (-.08, -.9, .92), (-.22, 1.0, .85), 4)
SH(S['S23'], T_SRK, (HX - .30, HN.y - .92, HN.z + .10), (HX, HN.y - .03, HN.z + .03), (HX - .24, HN.y - .78, HN.z + .09), (HX, HN.y - .03, HN.z + .04), 5.6)
SH(T_SRK, S['S24'], (.05, -1.35, 2.10), (.74, .85, 2.22), (.12, -1.15, 2.12), (.72, .85, 2.24), 5.6)
SH(S['S24'], T_BRSH, (-.05, -1.15, 2.12), (.70, .85, 2.20), (.05, -1.0, 2.12), (.72, .85, 2.20), 5.6)
SH(T_BRSH, T('S24', 'dibersihin') - .05, (-.35, -1.35, 1.35), (.08, .85, .92), (-.28, -1.15, 1.32), (.08, .85, .92), 5.6)
SH(T('S24', 'dibersihin') - .05, S['S25'], (-.12, -.22, 1.12), (.10, .52, .74), (-.06, -.14, 1.08), (.11, .52, .75), 5.6)
SH(S['S25'], W_('S25', 'gedung') - .06, (-9.0, -12.5, GZ + 1.5), (-1.2, .5, -1.1), (-8.4, -11.6, GZ + 1.6), (-1.2, .5, -1.1))
SH(W_('S25', 'gedung') - .06, S['S26'], (-6.2, -8.5, GZ + .8), (-1.2, 0, -.6), (-5.6, -8.9, GZ + 3.4), (-1.0, 0, .2))
SH(S['S26'], T_SPR - .15, (-.35, -1.75, 1.45), (.1, .8, .90), (-.28, -1.55, 1.42), (.1, .8, .90), 5.6)
SH(T_SPR - .15, W_('S26', 'dipasok') - .08, (.42, -.85, 1.42), (.08, .64, .74), (.36, -.72, 1.38), (.08, .64, .75), 5.6)
SH(W_('S26', 'dipasok') - .08, S['S27'], (.10, -2.0, 1.15), (.1, .8, .92), (.10, -1.75, 1.15), (.1, .8, .92), 5.6)
SH(S['S27'], T('S27', 'ini') - .15, (-.40, -1.55, 1.12), (.20, .70, 1.0), (-.34, -1.4, 1.12), (.20, .70, 1.0), 5.6)
SH(T('S27', 'ini') - .15, S['S28'], (-.55, -1.75, 1.10), (.10, .60, 1.16), (-.60, -1.9, 1.10), (.02, .60, 1.28), 5.6)
SH(S['S28'], S['S29'], (-1.2, -7.2, 1.5), (0, 1, .85), (-4.6, -14.6, 1.9), (0, 1, -1.35))
SH(S['S29'], W_('S29', 'ada') - .06, (-.18, -1.55, 1.25), (.1, .8, .95), (-.10, -1.35, 1.25), (.1, .8, .93), 5.6)
SH(W_('S29', 'ada') - .06, S['S30'], (.12, -.62, 1.15), (.1, .62, .86), (.12, -.52, 1.14), (.1, .62, .87), 4)
SH(S['S30'], DUR + .1, (.10, -1.95, 1.18), (.1, .8, 1.02), (.10, -1.65, 1.18), (.1, .8, 1.02), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1))
LUARSET = [o for o in bpy.data.objects if o.name.startswith(('LR_', 'NAT_')) or o.name.startswith(('W_torso.', 'W_arm'))and False]
BAWAH = [o for o in bpy.data.objects if o.name.startswith('LT_')]
_pas = {}; LAMPU = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type in ('POINT', 'AREA', 'SPOT') and o.name.startswith('LGT_') and o.name != 'LGT_fill']
def lokasi(t):
    # benda & lampu yang nggak kelihatan kamera dimatiin per shot (hemat waktu render)
    t += 1e-4; i = max(k for k, c in enumerate(CUTS) if c <= t or k == 0); y = YS[i]
    luar = y < -4.5 or T_LB <= t < T_S4b or S['S03'] <= t < S['S04'] or S['S05'] <= t < S['S07'] or S['S25'] <= t < S['S26']
    for o in LAMPU:
        h = o.data.energy < .01 or (o.name.startswith('LGT_lt') and y >= -2.0) or (luar and y < -1 and o.name in ('LGT_rim', 'LGT_rim2', 'LGT_srg', 'LGT_eko') and not (T_PNY - .03 <= t < S['S02'] or S['S28'] <= t < S['S29']))
        if o.hide_render != h: o.hide_render = h
    for n, L, on in (('l', LUARSET, luar), ('b', BAWAH, y < -2.0)):
        if _pas.get(n) != on:
            _pas[n] = on
            for o in L: o.hide_render = not on
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
