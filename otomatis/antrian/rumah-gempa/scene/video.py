"""video.py - wann.jelasin: rumah tahan gempa. Semua cue ikut kata VO."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
if not os.path.exists(HERE + '/words.json'): os.environ.setdefault('WORDS_JSON', '../words.json')
from kitjob import FPS, OFFSET, WORDS, DUR
os.environ.setdefault('WJ_VIEW', 'Standard'); os.environ.setdefault('WJ_WORLD', '0.6')
def inc(f, g): exec(compile(open(os.path.join(HERE, f), encoding='utf8').read(), f, 'exec'), g)
for _f in ('explainer_kit.py', 'scene_extras.py', 'wj_extras.py'): inc(_f, globals())
from mathutils import Matrix, Euler
R = math.radians
TK = {'sc': sc, 'fr': fr, 'FPS': FPS, 'HERE': HERE, 'FACE': HERE + '/face/', '__name__': 'toy'}; inc('toy_kit.py', TK)
NAT = os.environ.get('WJ_ASSETS', '/workspace/assets') + '/nature/glTF/'; _tpl = {}; inc('nat_kit.py', globals())
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 25)}; E = {k: T(k, end=True) for k in S}; F1 = 1.0 / FPS; END = DUR + 1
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
def pt(name, loc, e_, keys, c=(1, .78, .48), r_=.08, typ='POINT', size=1.2):
    ld = bpy.data.lights.new(name, typ); ld.color = c
    if typ == 'AREA': ld.size = size
    else: ld.shadow_soft_size = r_
    o = bpy.data.objects.new(name, ld); col.objects.link(o); o.location = loc
    for t, v in keys: key(ld, 'energy', t, v * e_, ip='CONSTANT')
    return o
def lathe(name, prof, m, parent=None, loc=(0, 0, 0), seg=28):
    me = bpy.data.meshes.new(name); n = seg; vs = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for r, z in prof for k in range(n)]
    me.from_pydata(vs, [], [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(prof) - 1) for k in range(n)]); [setattr(p, 'use_smooth', True) for p in me.polygons]
    o = link(bpy.data.objects.new(name, me), m, parent); o.location = loc; return o
def inst(name, me, loc, s=1.0, rot=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, me); col.objects.link(o); o.location = loc; o.scale = (s,) * 3; o.rotation_euler = rot; o.parent = parent; return o
_fnt = bpy.data.fonts.load(HERE + '/Baloo2.ttf')
def tx(body, size, m, parent, loc, rot=(R(90), 0, 0), ax='CENTER', ex=.003):
    cu = bpy.data.curves.new('TX', 'FONT'); cu.body = body; cu.font = _fnt; cu.align_x = ax; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = ex; cu.offset = size * .018
    o = link(bpy.data.objects.new('TX', cu), m, parent); o.location = loc; o.rotation_euler = rot; o.visible_shadow = False; return o
def torus(name, R_, r_, m, parent, loc):
    me = bpy.data.meshes.new(name); a_, b_ = 32, 12; vs = [((R_ + r_ * math.cos(2 * math.pi * q / b_)) * math.cos(2 * math.pi * p / a_), r_ * math.sin(2 * math.pi * q / b_), (R_ + r_ * math.cos(2 * math.pi * q / b_)) * math.sin(2 * math.pi * p / a_)) for p in range(a_) for q in range(b_)]
    me.from_pydata(vs, [], [(p * b_ + q, ((p + 1) % a_) * b_ + q, ((p + 1) % a_) * b_ + (q + 1) % b_, p * b_ + (q + 1) % b_) for p in range(a_) for q in range(b_)]); [setattr(f, 'use_smooth', True) for f in me.polygons]; o = link(bpy.data.objects.new(name, me), m, parent); o.location = loc; return o
def bake(o, path, ts, vals):
    """tulis banyak kunci sekaligus (cepat): vals = list tuple 3"""
    setattr(o, path, vals[0]); o.keyframe_insert(path, frame=fr(ts[0]))
    for fc in fcurves_of(o):
        if fc.data_path != path: continue
        n = len(ts); fc.keyframe_points.add(n - 1)
        for kp, t, v in zip(fc.keyframe_points, ts, vals): kp.co = (fr(t), v[fc.array_index]); kp.interpolation = 'LINEAR'
        fc.update()
sm = lambda x: max(0., min(1., x)) ** 2 * (3 - 2 * max(0., min(1., x)))
# ================================================================ bahan
M_grs = tex_mat('rumput', (0.36, 0.56, 0.15), (0.24, 0.44, 0.09), .95, .7, .25); M_tanah = tex_mat('halaman', (.74, .56, .37), (.60, .43, .27), .95, 1.6, .3); M_aspal = tex_mat('jalan', (.27, .27, .29), (.20, .20, .22), .95, 2, .15); M_mrk = new_mat('marka', (.95, .95, .90), .7); M_pav = tex_mat('trotoar', (.68, .67, .63), (.57, .56, .53), .85, 1.4, .12)
M_gen = tex_mat('genteng', (0.72, 0.26, 0.15), (0.52, 0.16, 0.10), .7, 5, .35, 'brick'); M_ptx = new_mat('cat_krem', (.95, .82, .56), .85); M_hj = new_mat('cat_tosca', (.35, .66, .60), .8); M_kay = tex_mat('kayu_tua', (0.58, 0.37, 0.20), (0.45, 0.27, 0.14), .8, 5, .2, 'wave'); M_fin = tex_mat('kayu_muda', (0.76, 0.52, 0.29), (0.64, 0.41, 0.21), .8, 4.5, .2, 'wave')
M_bt1 = tex_mat('bata1', (.80, .30, .14), (.68, .22, .10), .85, 9, .25); M_bt2 = tex_mat('bata2', (.70, .24, .11), (.58, .18, .08), .85, 9, .25); M_bt3 = tex_mat('bata3', (.87, .39, .20), (.76, .30, .14), .85, 9, .25); M_sps = tex_mat('spesi', (.70, .67, .61), (.58, .55, .50), .95, 12, .2); M_btx = tex_mat('bata_jauh', (.78, .30, .15), (.60, .20, .10), .85, 7, .3, 'brick')
M_btn = tex_mat('beton', (.66, .67, .68), (.55, .56, .58), .85, 4, .15); M_bsi = new_mat('besi', (1.0, .45, .06), .4, emit=.25); M_krt = tex_mat('karet', (.05, .05, .06), (.03, .03, .035), .75, 20, .15); M_bja = new_mat('baja', (.62, .66, .72), .3, spec=.7)
M_mrh = new_mat('merah', (.86, .06, .05), .35, spec=.5); M_pth = new_mat('putih', (.95, .95, .93), .4); M_hit = new_mat('hitam', (.035, .037, .045), .45, spec=.5); M_bir = new_mat('biru', (.05, .28, .78), .35, spec=.5); M_kun = new_mat('kuning', (1.0, .72, .06), .4, emit=.2); M_ink2 = new_mat('tinta2', (.05, .08, .20), .6); M_tos = new_mat('pintu', (.10, .48, .46), .5); M_kbl = new_mat('kabel', (.04, .04, .05), .6)
M_ank = new_mat('angkur', (1.0, .42, .04), .35, emit=.9); M_rtk = new_mat('retak', (.03, .02, .02), .95); M_pnh = new_mat('panah', (1.0, .20, .03), .4, emit=.9); M_dbu = new_mat('debu', (.86, .76, .62), 1, alpha=.55); _n = M_dbu.node_tree; _lw = _n.nodes.new('ShaderNodeLayerWeight'); _lw.inputs['Blend'].default_value = .4; _mm = _n.nodes.new('ShaderNodeMath'); _mm.operation = 'SUBTRACT'; _mm.inputs[0].default_value = 1.0; _pp = _n.nodes.new('ShaderNodeMath'); _pp.operation = 'POWER'; _pp.inputs[1].default_value = 2.0; _qq = _n.nodes.new('ShaderNodeMath'); _qq.operation = 'MULTIPLY'; _qq.inputs[1].default_value = .32
_n.links.new(_lw.outputs['Facing'], _mm.inputs[1]); _n.links.new(_mm.outputs[0], _pp.inputs[0]); _n.links.new(_pp.outputs[0], _qq.inputs[0]); _n.links.new(_qq.outputs[0], bsdf_of(M_dbu).inputs['Alpha']); M_lt = tex_mat('lantai', (.90, .86, .78), (.82, .77, .68), .5, 3, .05); M_dlm = new_mat('tembok_dalam', (.98, .86, .62), .85); M_air = new_mat('air', (.20, .60, .95), .1, spec=.7, emit=.2)
M_jdl = new_mat('kaca_jendela', (.10, .16, .22), .1, spec=.8); _b = bsdf_of(M_jdl); _b.inputs['Emission Color'].default_value = (1.0, .66, .26, 1); kin(_b.inputs['Emission Strength'], [(0, 0), (S['S16'], 2.2), (S['S19'], 0)], 'CONSTANT')
M_lmp = new_mat('bohlam', (1, .85, .55), .4, emit=3.0); kin(bsdf_of(M_btn).inputs['Alpha'], [(0, 1), (S['S10'], .22), (S['S11'], 1), (S['S21'], .22), (S['S22'], 1)], 'CONSTANT'); kin(bsdf_of(M_bsi).inputs['Emission Strength'], [(0, .2), (S['S10'], 1.0), (S['S11'], .25), (S['S21'], 1.0), (S['S22'], .2)], 'CONSTANT')
# ================================================================ titik waktu & gempa
T_ATP = T('S01', 'atap') - .22; T_RTK = T('S02', 'retak') - .06; T_MRG = T('S02', 'miring') - .05; T_AMB = T('S02', 'ambruk') - .06; T_TBL = T('S04', 'dua') - .08; T_DRG = T('S07', 'gede') - .10; T_GRK = T('S10', 'jadi') - .05; T_LPS = T('S11', 'lepas') - .15; T_SLP = T('S12', 'selipin') - .10; T_ANK = T('S12', 'namanya') - .06
T_NTK = T('S13', 'nyentak') - .12; T_ANG = S['S14'] + .25; T_TRH = T('S14', 'taruh') - .10; T_TRN = T('S14', 'rumah') - .05; T_SDL = T('S15', 'sandal') - .08; T_GPA = T('S16', 'tanahnya') - .08; T_CUM = T('S17', 'cuma') - .06; T_ISO = T('S18', 'namanya') - .06; T_TIA = T('S19', 'tiangnya') - .06; T_GSR = T('S20', 'cuma') - .06; T_AK2 = T('S21', 'angkurnya') - .45; T_BUA = T('S22', 'buat') - .06
Q = [(S['S02'] + .25, S['S03'] - .15, .050), (T('S07', 'makin', 2) - .05, S['S08'] + .55, .050), (T_GRK, S['S11'] - .05, .050), (T_NTK, S['S14'] - .05, .060), (T_GPA, S['S19'] - .02, .10)]
def gq(t):
    for a, b, A in Q:
        if a <= t <= b: e = min(1, (t - a) / .12, (b - t) / .20); u = t - a; return A * e * (math.sin(2 * math.pi * 2.7 * u) + .42 * math.sin(2 * math.pi * 4.9 * u + 1.0))
    return 0.0
Q5 = Q[4]
def hx(t):                                                             # gerak rumah: ikut tanah, atau pelan kalau di atas karet
    if Q5[0] <= t <= Q5[1]: u = t - Q5[0]; return .045 * min(1, u / .8, (Q5[1] - t) / .2) * math.sin(2 * math.pi * .55 * u)
    return gq(t)
def lean(t):
    if Q5[0] <= t <= Q5[1]: return hx(t) * .10
    v = gq(t - .07) * .42
    if T_MRG <= t: v += R(7) * sm((t - T_MRG) / max(.2, T_AMB - T_MRG)) if t < S['S04'] else 0
    return v
TS = [0.0]
for a, b, _ in Q:
    f0, f1 = int(a * FPS) - 1, int(b * FPS) + 2; TS += [f / FPS for f in range(max(1, f0), f1 + 1)]
TS += [S['S04'] - F1, S['S04'], END]; TS = sorted(set(round(t, 5) for t in TS))
GQ = empty('GEMPA'); bake(GQ, 'location', TS, [(gq(t), 0, 0) for t in TS]); GZ, BH = .10, .26
HX = empty('RUMAHX', (0, 0, 0)); bake(HX, 'location', TS, [(hx(t), 0, 0) for t in TS]); bake(HX, 'rotation_euler', TS, [(0, lean(t), 0) for t in TS]); H = empty('RUMAH', (0, 0, GZ), HX)
mv(H, 'location', [(0, (0, 0, GZ)), (T_ANG, (0, 0, GZ)), (T_ANG + .55, (0, 0, 1.10)), (T_TRN, (0, 0, 1.10)), (T_TRN + .34, (0, 0, GZ + BH - .03)), (T_TRN + .46, (0, 0, GZ + BH)), (END, (0, 0, GZ + BH))])
# ================================================================ lokasi
def bmesh_boxes(name, bx_, mats, parent=None):
    vs, fs, mi = [], [], []
    for (x0, x1, y0, y1, z0, z1), m in bx_:
        k = len(vs); vs += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        fs += [(k, k + 3, k + 2, k + 1), (k + 4, k + 5, k + 6, k + 7), (k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 3, k, k + 4, k + 7)]; mi += [m] * 6
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); [me.materials.append(m) for m in mats]
    for f, m in zip(me.polygons, mi): f.material_index = m
    return link(bpy.data.objects.new(name, me), None, parent)
BM = [M_bt1, M_bt2, M_bt3, M_sps]
box('LR_hal', -7, 7, -14, 5.0, -.3, 0, M_tanah); box('LR_rmp', -90, -7, -30, 5.0, -.3, .0, M_grs); box('LR_rmp', 7, 90, -30, 5.0, -.3, .0, M_grs); box('LR_rmp', -90, 90, 5.0, 6.0, -.3, .012, M_grs); box('LR_trt', -90, 90, 5.75, 6.0, -.3, .09, M_pav); box('LR_jln', -90, 90, 6.0, 9.6, -.3, .01, M_aspal); box('LR_trt', -90, 90, 9.6, 9.9, -.3, .09, M_pav); box('LR_rmp', -90, 90, 9.9, 120, -.3, .012, M_grs)
for i in range(-14, 15): box('LR_mrk', i * 2.4, i * 2.4 + 1.2, 7.72, 7.84, .01, .016, M_mrk)
def rumah(x, y, w, d, h, mw, z=0):
    rbox('LR_r', (w, d, h), (x, y + d / 2, z + h / 2), mw, None, .05); prism_yz('LR_at', [(y - .7, z + h - .05), (y + d / 2, z + h + 1.3), (y + d + .7, z + h - .05), (y + d / 2, z + h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen); rbox('LR_p', (.9, .08, 1.75), (x, y - .02, z + .87), M_kay)
    for dx in (-w * .3, w * .3): rbox('LR_k', (1.05, .08, .95), (x + dx, y - .02, z + 1.35), M_kay); rbox('LR_kc', (.88, .08, .78), (x + dx, y - .04, z + 1.35), M_jdl); rbox('LR_pl', (.05, .09, .8), (x + dx, y - .05, z + 1.35), M_pth)
rumah(-6.4, 11.2, 5.2, 4, 2.45, M_ptx); rumah(.6, 11.8, 5.4, 4, 2.5, M_hj); rumah(7.6, 11.4, 5.5, 4, 2.4, M_ptx); rumah(-14, 12, 5.6, 4, 2.5, M_hj); rumah(16, 12, 6, 4, 2.5, M_hj)
for f, x, y, r_, s in (('CommonTree_1', -3.6, 4.9, 1, .95), ('CommonTree_3', 3.9, 4.8, .3, .90), ('CommonTree_5', -9.4, 14, 2.2, 1.7), ('CommonTree_2', 12.6, 15, .6, 1.8), ('CommonTree_4', -3, 18, 1.4, 2.0), ('CommonTree_5', 4, 19, .2, 2.1), ('CommonTree_1', 9, 18, .7, 2.0), ('CommonTree_3', -16, 18, 2.7, 1.9), ('CommonTree_2', -6.8, 3.2, .5, 1.0), ('CommonTree_4', 6.9, 3.4, 2.0, 1.0),
                       ('Bush_Common', -2.6, 4.4, 1.1, .5), ('Bush_Common_Flowers', -3.0, 3.3, .4, .42), ('Bush_Common_Flowers', 3.0, 3.6, 2.3, .45), ('Bush_Common', 2.7, 4.6, .8, .5), ('Bush_Common', -4.6, 10.6, 1.9, .6), ('Bush_Common_Flowers', 3.4, 10.8, .7, .6)): nat(f, (x, y, 0), r_, s)
random.seed(12)
for i in range(46): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.uniform(-9, 9), random.choice((random.uniform(5.05, 5.65), random.uniform(10, 11))), 0), random.uniform(0, 6), random.uniform(.25, .42))
for i in range(22): nat(random.choice(('Grass_Common_Short', 'Clover_1')), (random.choice((-1, 1)) * random.uniform(2.3, 5.5), random.uniform(.6, 4.6), 0), random.uniform(0, 6), random.uniform(.22, .36))
for i, (x, y) in enumerate(((-2.35, .95), (-2.15, 1.35), (-2.45, 1.7), (-2.2, 2.1))): nat('Flower_3_Group', (x, y, 0), i * 1.4, .55)      # bedeng kembang
for x in (-9, -3.4, 2.9, 8.6): cyl('LR_tg', (x, 10.1, 0), .07, 5.0, M_conc, seg=12)
tube('LR_kb', [(-16, 10.1, 4.6), (-9, 10.1, 4.9), (-6.2, 10.1, 4.6), (-3.4, 10.1, 4.9), (-.2, 10.1, 4.6), (2.9, 10.1, 4.9), (5.8, 10.1, 4.6), (8.6, 10.1, 4.9), (16, 10.1, 4.5)], .018, M_kbl)
for x in [i * .34 - 7 for i in range(9)] + [4.1 + i * .34 for i in range(9)]: rbox('LR_pg', (.16, .05, .75), (x, 5.0, .38), M_pth, None, .02)
for a in ((-7.1, -4.1), (4.0, 7.0)): rbox('LR_pg', (a[1] - a[0], .04, .08), (sum(a) / 2, 5.03, .52), M_pth, None, .01)
box('LR_fd', -1.95, 1.95, .62, 3.35, 0, GZ, M_btn2 if 'M_btn2' in globals() else M_conc)                                                                       # pelat dasar
def pot(x, y, s=1.0, m=M_gen): lathe('LR_pot', [(.001, 0), (.10 * s, 0), (.15 * s, .22 * s), (.17 * s, .22 * s), (.17 * s, .26 * s), (.13 * s, .26 * s), (.12 * s, .20 * s), (.001, .20 * s)], m, None, (x, y, 0), 24); nat('Bush_Common_Flowers', (x, y, .2 * s), x, .16 * s)
pot(-2.35, .05); pot(1.80, .42, 1.1, M_bir); pot(2.12, .75, .85)
random.seed(31); _k = [((-.12 + c * .26 - .12, -.12 + c * .26 + .12, -.12 + q * .13 - .058, -.12 + q * .13 + .058, r_ * .10, r_ * .10 + .092), random.choice((0, 0, 1, 2))) for r_ in range(4) for c in range(3 - (r_ == 3)) for q in range(3 - (r_ == 3) * 2)]; o = bmesh_boxes('LR_tb', _k, BM); o.location = (-2.75, -1.15, 0); o.rotation_euler = (0, 0, R(16))
lathe('LR_psr', [(.75, -.01), (.62, .08), (.38, .27), (.16, .42), (.001, .47)], tex_mat('pasir', (.88, .72, .48), (.76, .60, .38), .95, 6, .4), None, (2.95, -1.35, 0), 40); sk_ = sekop('LR_skp'); sk_.location = (2.75, -1.45, 1.28); sk_.rotation_euler = (R(8), R(-9), 0)
for i, (x, y, z, a) in enumerate(((3.25, -.35, .09, 8), (3.22, -.34, .25, -6))): rbox('LR_smn', (.50, .34, .16), (x, y, z), M_pav, None, .06).rotation_euler = (0, 0, R(a))
for i in range(46): x, y = random.uniform(-3.6, 3.6), random.uniform(-3.6, -.9); sphere('LR_krk', (x, y, .004), random.uniform(.012, .035), M_pav, sz=.5, seg=8)
for i in range(16): nat(random.choice(('Grass_Common_Short', 'Clover_1')), (random.choice((-1, 1)) * random.uniform(1.7, 3.6), random.uniform(-3.4, -1.7), 0), random.uniform(0, 6), random.uniform(.18, .28))
TG = empty('LR_tiang', (2.45, .55, 0)); cyl('LR_t1', (0, 0, 0), .045, 2.3, M_hit, seg=14, parent=TG); rbox('LR_t2', (.34, .10, .07), (-.14, 0, 2.3), M_hit, TG, .02); sphere('LR_t3', (-.24, 0, 2.21), .085, M_lmp, parent=TG, seg=18)
pt('LGT_jln', (2.2, .45, 2.05), 55, [(0, 0), (S['S16'], 1), (S['S19'], 0)], (1, .74, .42), .1)
for o in list(bpy.data.objects):
    if o.name.startswith(('LR_', 'NAT_')) and o.parent is None: o.parent = GQ
# ================================================================ dinding bata
BL, RH, YF, WL = .25, .11, 1.0, 1.5; HOLES = [(-.95, -.30, 0, 12), (.35, 1.05, 6, 11)]
def cells(x0, x1, r0, r1, holes):
    for r_ in range(r0, r1):
        iv = [(x0, x1)]
        for a, b, p, q in holes:
            if p <= r_ < q: iv = [j for i in iv for j in ((i[0], min(i[1], a)), (max(i[0], b), i[1])) if j[1] - j[0] > .01]
        for a, b in iv:
            yield r_, a, b, None
            x = x0 - (BL / 2 if r_ % 2 else 0)
            while x < b:
                p, q = max(x, a), min(x + BL, b)
                if q - p > .045: yield r_, p, q, 1
                x += BL
def dinding(name, x0, x1, r0, r1, holes, dep, parent, y=YF, side=None):
    rr = random.Random(name); L_ = []; g = .008
    for r_, a, b, k in cells(x0, x1, r0, r1, holes):
        z0, z1 = r_ * RH, (r_ + 1) * RH
        if k is None: L_.append(((a, b, y + .012, y + dep - .012, z0, z1), 3))
        else: d = rr.uniform(-.004, .004); L_.append(((a + g, b - g, y + d, y + dep, z0 + g, z1 - g), rr.choice((0, 0, 1, 2))))
    if side is not None: L_ = [((min(side * WL, side * (WL - dep)) + (.0 if side > 0 else 0) if True else 0, max(side * WL, side * (WL - dep)), a, b, z0, z1), m) for (a, b, y0, y1, z0, z1), m in L_]
    return bmesh_boxes(name, L_, BM, parent)
def samping(name, side, dep, parent, r1=15):
    rr = random.Random(name); L_ = []; g = .008; X = side * WL; o0, o1 = (X, X + dep) if side < 0 else (X - dep, X)
    for r_, a, b, k in cells(YF + .02, 3.0, 0, r1, []):
        z0, z1 = r_ * RH, (r_ + 1) * RH; L_.append(((o0 + .012, o1 - .012, a, b, z0, z1), 3) if k is None else ((o0, o1, a + g, b - g, z0 + g, z1 - g), rr.choice((0, 0, 1, 2))))
    return bmesh_boxes(name, L_, BM, parent)
WH = 15 * RH
def pintu(parent, y=YF):
    g = empty('PINTU', (0, 0, 0), parent); rbox('PT_d', (.60, .05, 1.28), (-.625, y + .06, .64), M_tos, g, .015); [rbox('PT_l', (.40, .02, .42), (-.625, y + .03, z), M_tos, g, .01) for z in (.36, .92)]; sphere('PT_g', (-.42, y + .02, .62), .028, M_kun, seg=14, parent=g); [rbox('PT_k', (.045, .10, 1.32), (x, y + .05, .66), M_pth, g, .008) for x in (-.93, -.32)]; rbox('PT_a', (.668, .112, .047), (-.625, y + .05, 1.305), M_pth, g, .008)
    return g
def jendela(parent, y=YF):
    g = empty('JENDELA', (0, 0, 0), parent); rbox('JD_k', (.66, .02, .51), (.70, y + .07, .935), M_jdl, g, .003); [rbox('JD_f', (.045, .09, .55), (x, y + .05, .935), M_pth, g, .008) for x in (.37, .70, 1.03)]; [rbox('JD_f', (.71, .10, .047), (.70, y + .05, z), M_pth, g, .008) for z in (.68, 1.19)]; rbox('JD_a', (.80, .16, .04), (.70, y + .0, .645), M_pth, g, .01); return g
def atap(parent):
    g = empty('ATAP', (0, 0, WH), parent); a = prism_yz('AT_g', [(.50, -.06), (2.0, .92), (3.5, -.06), (2.0, .76)], -1.95, 1.95, M_gen); a.parent = g; rbox('AT_l', (3.92, .05, .13), (0, .43, .0), M_pth, g, .015); tube('AT_n', [(-1.98, 2.0, .92), (1.98, 2.0, .92)], .07, M_gen, g)
    for s_ in (-1, 1): q = prism_yz('AT_s', [(1.02, 0), (2.0, .66), (2.98, 0)], s_ * WL - (.10 if s_ > 0 else 0), s_ * WL + (.10 if s_ < 0 else 0), M_btx); q.parent = g
    for i in range(14): tube('AT_r', [(-1.82 + i * .28, .47, -.02), (-1.82 + i * .28, 1.97, .955)], .022, M_gen, g, 3)
    return g
def lantai(parent, sp): f = box('LT', -1.48, 1.48, 1.0, 3.0, 0, .035, M_lt, parent=parent); b = box('LT_b', -1.48, 1.48, 2.90, 3.0, 0, WH, M_dlm, parent=parent); [spans(o, sp) for o in (f, b)]
def jatuh(g, t, z=1.4):                                                 # atap turun dari atas
    mv(g, 'location', [(t - .3, (0, 0, WH + z)), (t, (0, 0, WH)), (t + .08, (0, 0, WH + .05)), (t + .16, (0, 0, WH))])
# ---------------- rumah A: tipis, ambruk
HA = empty('HA', (0, 0, 0), H); random.seed(21); LA = []
for r_, a, b, k in cells(-WL, WL, 0, 15, HOLES):
    if k: o = bmesh_boxes('A_b', [((-(b - a) / 2 + .008, (b - a) / 2 - .008, -.06, .06, -RH / 2 + .008, RH / 2 - .008), 0), ((-(b - a) / 2, (b - a) / 2, -.048, .048, -RH / 2, RH / 2), 1)], [random.choice((M_bt1, M_bt1, M_bt2, M_bt3)), M_sps], HA); LA.append((o, r_, Vector(((a + b) / 2, YF + .06, (r_ + .5) * RH))))
gz = -GZ + .03
for i, (o, r_, p0) in enumerate(LA):
    t0 = (r_ - 5) * (T_ATP - .45) / 10 + .10 * (p0.x + 1.5) / 3 + .05
    if r_ >= 5: popin(o, t0, S['S04'], .20)
    else: spans(o, [(0, S['S04'])])
    td = T_AMB + random.uniform(0, .10) + (15 - r_) * .008; v = Vector((random.uniform(-.7, .9) + p0.x * .25, -random.uniform(.1, .5) - r_ * .055, random.uniform(-.2, .8))); w_ = [random.uniform(-9, 9) for _ in range(3)]; rest = gz + random.uniform(.02, .10) + max(0, .30 * (1 - r_ / 9.0)); ts, ps, rs = [0], [tuple(p0)], [(0, 0, 0)]; p = p0.copy(); ro = Vector((0, 0, 0)); bn = 0
    for f in range(int(td * FPS), int(td * FPS) + 48):
        t = f / FPS; ts.append(t); ps.append(tuple(p)); rs.append(tuple(ro)); p = p + v * F1; v.z -= 9.8 * F1
        if bn < 3: ro += Vector(w_) * F1
        if p.z < rest: p.z = rest; v = Vector((v.x * .45, v.y * .42, -v.z * .28 if bn < 2 else 0)); w_ = [q * .4 for q in w_]; bn += 1
    bake(o, 'location', ts, ps); bake(o, 'rotation_euler', ts, rs)
AA = atap(HA); jatuh(AA, T_ATP + .22); mv(AA, 'location', [(T_AMB + .02, (0, 0, WH)), (T_AMB + .42, (.12, -.15, .42)), (T_AMB + .50, (.12, -.17, .47)), (T_AMB + .60, (.12, -.17, .42))]); mv(AA, 'rotation_euler', [(T_AMB + .02, (0, 0, 0)), (T_AMB + .42, (R(9), R(-7), R(2))), (T_AMB + .60, (R(8), R(-6), R(2)))]); spans(AA, [(max(.02, T_ATP - .1), S['S04'])])
for s_ in (-1, 1):
    pv = empty('A_sp', (s_ * WL, 0, 0), HA); q = samping('A_s', s_, .12, pv); q.location.x = -s_ * WL; grow(q, .05, T_ATP - .1); mv(pv, 'rotation_euler', [(T_AMB, (0, 0, 0)), (T_AMB + .55, (0, R(s_ * 82), 0)), (T_AMB + .63, (0, R(s_ * 78), 0)), (T_AMB + .72, (0, R(s_ * 82), 0))]); spans(pv, [(0, S['S04'])])
DA, JA = pintu(HA), jendela(HA); popin(DA, T('S01', 'bata') + .1, S['S04']); popin(JA, T('S01', 'terus') - .05, S['S04']); lantai(HA, [(0, S['S04'])]); [grow(o, .05, T_ATP - .2) for o in HA.children if o.name.startswith('LT_b')]
for g, zl, a1 in ((DA, .16, 80), (JA, .20, 74)):
    ts = [0] + [T_AMB + i * F1 for i in range(17)]; an = [0] + [R(a1) * min(1, (i / 14) ** 2) for i in range(17)]
    bake(g, 'rotation_euler', ts, [(a, 0, 0) for a in an]); bake(g, 'location', ts, [(0, YF * (1 - math.cos(a)), -YF * math.sin(a) + zl * a / R(a1) - (.62 * (1 - math.cos(a)) if g is JA else 0) * 0) for a in an])
def retak(pts, y, t0, t1, end, parent, r_=.011): c = tube('RTK', [(x, y, z) for x, z in pts], r_, M_rtk, parent, 3); extend(c, t0, t1); key(c, 'scale', end, Z, ip='CONSTANT'); return c
retak([(1.10, 1.22), (1.17, 1.33), (1.13, 1.42), (1.26, 1.52), (1.24, 1.64)], YF - .008, T_RTK, T_RTK + .3, T_AMB, HA); retak([(.35, .66), (.24, .55), (.27, .44), (.10, .33), (.12, .18), (-.02, .05)], YF - .008, T_RTK + .05, T_RTK + .4, T_AMB, HA); retak([(-.95, 1.32), (-1.06, 1.40), (-1.05, 1.50), (-1.2, 1.62)], YF - .008, T_RTK + .1, T_RTK + .4, T_AMB, HA)
random.seed(8)
for i in range(26):                                                     # debu
    d = sphere('DEBU', (0, 0, 0), random.uniform(.16, .30), M_dbu, seg=14); a = random.uniform(-1.9, 1.9); d.visible_shadow = False; t = T_AMB + .22 + random.uniform(0, .25); mv(d, 'location', [(t, (a * .8, .6, .15)), (t + 1.1, (a * 1.35, .1 - random.random() * .8, .35 + random.random() * .8))], 'SINE'); key(d, 'scale', 0, Z, ip='CONSTANT'); key(d, 'scale', t, (.2,) * 3, ip='SINE'); key(d, 'scale', t + .4, (1.2,) * 3, ip='SINE'); key(d, 'scale', t + 1.2, Z, ip='CONSTANT')
# ---------------- rumah B: tebal, berat
SB = [(S['S04'], S['S09'])]; HB = empty('HB', (0, 0, 0), H); spans(HB, SB); W1 = dinding('B_1', -WL, WL, 0, 15, HOLES, .12, HB); W2_ = dinding('B_2', -WL - .16, WL + .16, 0, 15, HOLES, .24, HB, YF - .24)
grow(W1, S['S04'], S['S04'] + .7)
for s_ in (-1, 1): q = samping('B_s', s_, .12, HB); grow(q, S['S04'], S['S04'] + .7); q = samping('B_t', s_, .16, HB); q.location.x = s_ * .16; popin(q, T_TBL + .08)
popin(W2_, T_TBL); pb, jb = pintu(HB, YF - .10), jendela(HB, YF - .16); popin(pb, S['S04'] + .5); popin(jb, S['S04'] + .6); AB = atap(HB); jatuh(AB, S['S04'] + 1.0); popin(AB, S['S04'] + .72); lantai(HB, [(S['S04'] + .6, S['S09'])])
YB = YF - .25; T_RT2 = S['S08'] - .02
for i, P_ in enumerate(([(.35, .66), (.22, .56), (.26, .42), (.08, .30), (.13, .16), (.0, .04)], [(1.05, 1.21), (1.18, 1.30), (1.14, 1.42), (1.32, 1.50), (1.30, 1.64)], [(-.95, 1.32), (-1.10, 1.24), (-1.08, 1.08), (-1.28, .96), (-1.24, .80), (-1.45, .70)], [(-.30, 1.32), (-.18, 1.42), (-.20, 1.52), (-.06, 1.63)], [(1.05, .66), (1.20, .55), (1.16, .40), (1.38, .28), (1.35, .1)])): retak(P_, YB, T_RT2 - .25 + i * .07, T_RT2 + .15 + i * .07, S['S09'], HB, .014)
PN = empty('PANAH', (-2.42, .55, .42)); prism('PN_a', [(-.55, -.09), (.08, -.09), (.08, -.21), (.46, 0), (.08, .21), (.08, .09), (-.55, .09)], -.05, .05, M_pnh, parent=PN); key(PN, 'scale', 0, Z, ip='CONSTANT'); key(PN, 'scale', T('S07', 'berat') - .1, (.35,) * 3, ip='SINE'); key(PN, 'scale', T_DRG, (.5,) * 3, ip='BACK', ease='EASE_OUT'); key(PN, 'scale', T_DRG + .35, (1.25,) * 3, ip='CONSTANT'); key(PN, 'scale', S['S08'], Z, ip='CONSTANT'); PN.location = (-1.62, .15, .50)
for nm, y, z, s_, m_, par in (('PG1', .40, .16, 1.0, M_pnh, GQ), ('PG2', .52, .92, .42, M_kun, HX)):
    g = empty(nm, (-.62, y, z), par); prism(nm + 'a', [(-.62, 0), (-.40, .15), (-.40, .06), (.40, .06), (.40, .15), (.62, 0), (.40, -.15), (.40, -.06), (-.40, -.06), (-.40, -.15)], -.025, .025, m_, parent=g); g.scale = (s_,) * 3; popin(g, T('S18', 'jadi') + (.0 if par is GQ else .55), T('S18', 'namanya') - .06, .22)
# ---------------- rumah C: rangka beton + angkur
HC = empty('HC', (0, 0, 0), H); spans(HC, [(S['S09'], END)]); BW = empty('BW', (0, YF + .06, .02), HC); BWc = empty('BWc', (0, -YF - .06, -.02), BW)
HID = [(S['S13'], S['S14']), (S['S17'] + (T_CUM - S['S17']), S['S18'])]                                                                    # depan dibuka (lihat dalam)
def onoff(o, off, a=S['S09'], b=END):
    sp = []; c = a
    for p, q in sorted(off): sp.append((c, p)); c = q
    sp.append((c, b)); spans(o, [x for x in sp if x[1] - x[0] > .01])
R1 = dinding('C_1', -WL, WL, 0, 5, HOLES, .12, BWc); R2 = dinding('C_2', -WL, WL, 5, 10, HOLES, .12, BWc); R3 = dinding('C_3', -WL, WL, 10, 15, HOLES, .12, BWc); T_U2, T_U3 = T_SLP + .75, T_ANK - .25
onoff(R1, HID); onoff(R2, HID + [(S['S12'], T_U2), (T_AK2, S['S22'])]); onoff(R3, HID + [(S['S12'], T_U3 + .3), (T_AK2, S['S22'])])
pc, jc = pintu(BWc), jendela(BWc); onoff(pc, HID + [(S['S12'], T_ANK + .1), (T_AK2, S['S22'])]); onoff(jc, HID + [(S['S12'], T_ANK + .1), (T_AK2, S['S22'])])
mv(BW, 'rotation_euler', [(0, (0, 0, 0)), (T_LPS - .1, (R(1), 0, 0)), (T_LPS + .45, (R(17), 0, 0)), (T_LPS + .75, (R(13), 0, 0)), (S['S12'] - .05, (R(15), 0, 0))]); key(BW, 'rotation_euler', S['S12'], (0, 0, 0), ip='CONSTANT')
CS = [samping('C_s', s_, .12, HC) for s_ in (-1, 1)]; lantai(HC, [(S['S09'], END)]); T_AC = E['S09'] - .10; AC = atap(HC); jatuh(AC, T_AC); popin(AC, T_AC - .3)
def tw(nm): return T('S09', nm) - .08
def batang(name, p0, p1, w, t):                                          # balok/kolom beton + besi di dalamnya
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; ax = max(range(3), key=lambda i: abs(d[i])); sz = [w, w, w]; sz[ax] = abs(d[ax]) + w; g = empty(name, tuple((p0 + p1) / 2), HC); sz = [v - (.016 if ax != 2 and i != ax else 0) - (.03 if i == ax and ax != 2 else 0) + (.012 if ax == 2 and i == 2 else 0) for i, v in enumerate(sz)]; rbox(name + '_b', sz, (0, 0, 0), M_btn, g, .012); L_ = abs(d[ax]) / 2 + w * .4; o_ = w * .30; oth = [i for i in range(3) if i != ax]; bs = empty(name + '_i', (0, 0, 0), g)
    for a in (-1, 1):
        for b in (-1, 1): A = [0, 0, 0]; A[oth[0]] = a * o_; A[oth[1]] = b * o_; B = list(A); A[ax] = -L_; B[ax] = L_; tube('BS', [tuple(A), tuple(B)], .014, M_bsi, bs, 2)
    n = max(2, int(2 * L_ / .16))
    for i in range(n + 1):
        P_ = []
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)): A = [0, 0, 0]; A[oth[0]] = a * o_; A[oth[1]] = b * o_; A[ax] = -L_ + i * 2 * L_ / n; P_.append(tuple(A))
        tube('BSg', P_, .007, M_bsi, bs, 1)
    spans(bs, [(S['S10'], S['S11']), (S['S21'], S['S22'])]); popin(g, t); return g
CW_ = .19; yf, yb, zb, zt_ = YF + .05, 2.95, .07, WH - .02
for n_, y in (('f', yf), ('b', yb)): batang('RK_a' + n_, (-WL, y, zt_), (WL, y, zt_), CW_, tw('atas')); batang('RK_s' + n_, (-WL, y, zb), (WL, y, zb), CW_, tw('bawah')); batang('RK_ki' + n_, (-WL, y, zb), (-WL, y, zt_), CW_, tw('kiri')); batang('RK_ka' + n_, (WL, y, zb), (WL, y, zt_), CW_, tw('kanan'))
for x in (-WL, WL): batang('RK_as', (x, yf, zt_), (x, yb, zt_), CW_, tw('atas')); batang('RK_ss', (x, yf, zb), (x, yb, zb), CW_, tw('bawah'))
for i, (rw, t0) in enumerate(((5, T_SLP + .25), (10, T_U2 + .35))):                                                                        # angkur
    for s_ in (-1, 1):
        for dy in (-.03, .03): a = tube('ANK', [(s_ * (WL - .04), YF + .06 + dy, rw * RH + .004), (s_ * 1.02, YF + .06 + dy, rw * RH + .004), (s_ * 1.02, YF + .06 + dy, rw * RH + .05)], .020, M_ank, HC, 3); extend(a, t0, t0 + .35)
# ---------------- isi rumah
HI = empty('ISI', (0, 0, 0), HC); spans(HI, [(p, q) for p, q in HID]); LM = empty('LEMARI', (1.02, 2.62, .035), HI); rbox('IS_l', (.66, .36, 1.22), (0, 0, .61), M_fin, LM, .02); [rbox('IS_p', (.29, .02, 1.08), (s_ * .155, -.185, .62), M_kay, LM, .01) for s_ in (-1, 1)]; [sphere('IS_g', (s_ * .035, -.205, .62), .018, M_kun, seg=10, parent=LM) for s_ in (-1, 1)]
MJ = empty('MEJA', (.42, 1.85, .035), HI); rbox('IS_m', (.80, .50, .04), (0, 0, .52), M_kay, MJ, .012); [rbox('IS_k', (.05, .05, .50), (sx * .34, sy * .19, .25), M_kay, MJ, .01) for sx in (-1, 1) for sy in (-1, 1)]
VS = empty('VAS', (.40, 1.80, .575), HI); lathe('IS_v', [(.001, 0), (.05, 0), (.085, .07), (.075, .13), (.035, .17), (.05, .20)], M_bir, VS); [tube('IS_b', smooth_path([(0, 0, .15), (dx * .4, 0, .27), (dx, 0, .34)], 4), .006, M_leafg, VS) for dx in (-.07, .0, .07)]; [sphere('IS_f', (dx, 0, .35), .032, M_mrh if dx else M_kun, seg=12, parent=VS) for dx in (-.07, .0, .07)]
mv(VS, 'location', [(0, (.40, 1.80, .575)), (T_NTK + .25, (.40, 1.80, .575)), (T_NTK + .60, (.06, 1.62, .575)), (T_NTK + .92, (-.12, 1.52, .09)), (S['S14'], (-.12, 1.52, .09))]); mv(VS, 'rotation_euler', [(T_NTK + .5, (0, 0, 0)), (T_NTK + .92, (0, R(-95), 0))]); key(VS, 'location', S['S14'], (.40, 1.80, .575), ip='CONSTANT'); key(VS, 'rotation_euler', S['S14'], (0, 0, 0), ip='CONSTANT')
FG = empty('FOTO', (-.55, 2.88, 1.32), HI); rbox('IS_ft', (.44, .03, .34), (0, 0, -.18), M_kay, FG, .012); rbox('IS_ft2', (.36, .012, .26), (0, -.02, -.18), M_hj, FG, .004); sphere('IS_ft3', (0, -.03, -.17), .06, M_kun, sy=.1, seg=16, parent=FG)
LG = empty('LAMPU', (-.05, 1.85, WH - .03), HI); tube('IS_kb', [(0, 0, 0), (0, 0, -.30)], .008, M_hit, LG); lathe('IS_kp', [(.02, -.28), (.05, -.30), (.13, -.40), (.12, -.40), (.03, -.31)], M_mrh, LG); sphere('IS_bl', (0, 0, -.39), .045, M_lmp, seg=16, parent=LG)
RK_ = rbox('IS_kr', (1.7, 1.0, .012), (-.35, 1.65, .043), M_hj, HI, .004); BT = empty('BANTAL', (-.95, 2.35, .035), HI); rbox('IS_ks', (.80, .75, .14), (0, 0, .07), M_pth, BT, .05); rbox('IS_bt', (.36, .24, .10), (-.15, .15, .19), M_bir, BT, .045)
tq = [t for t in TS if Q[3][0] - .1 <= t <= Q[3][1] + .1]; bake(LG, 'rotation_euler', [0] + tq + [Q5[0]] + [Q5[0] + i * .1 for i in range(1, int((Q5[1] - Q5[0]) / .1))], [(0, 0, 0)] + [(0, 9 * gq(t - .1), 0) for t in tq] + [(0, 0, 0)] + [(0, R(11) * math.sin(2 * math.pi * .55 * i * .1 - .9), 0) for i in range(1, int((Q5[1] - Q5[0]) / .1))])
bake(LM, 'rotation_euler', [0] + tq + [S['S14']], [(0, 0, 0)] + [(0, 1.3 * gq(t - .05), 0) for t in tq] + [(0, 0, 0)]); bake(FG, 'rotation_euler', [0] + tq + [S['S14']], [(0, 0, 0)] + [(0, 5 * gq(t - .12), 0) for t in tq] + [(0, 0, 0)]); bake(MJ, 'location', [0] + tq + [S['S14']], [(.42, 1.85, .035)] + [(.42 - 1.2 * gq(t), 1.85, .035 + abs(gq(t)) * .4) for t in tq] + [(.42, 1.85, .035)])
pt('LGT_dlm', (-.05, 1.55, 1.30), 26, [(0, 0), (S['S13'], 1), (S['S14'], 0), (T_CUM, 1), (S['S18'], 0)], (1, .84, .60), .12)
# ================================================================ bantalan karet
LYR = [(0, .02, .20, M_bja)]; z_ = .02
for i in range(5):
    LYR.append((z_, .034, .165, M_krt)); z_ += .034
    if i < 4: LYR.append((z_, .0125, .175, M_bja)); z_ += .0125
LYR.append((z_, .02, .20, M_bja)); BH_ = z_ + .02
def karet(parent, loc, s=1.0):
    g = empty('KRT', loc, parent); g.scale = (s,) * 3; [cyl('KR_s', (0, 0, z), r_, h, m, seg=36, parent=g) for z, h, r_, m in LYR]; return g
TB = [0.0] + [t for t in TS if Q5[0] - .1 <= t <= Q5[1] + .1] + [END]
for k, (x, y) in enumerate(((-1.42, 1.02), (0, 1.02), (1.42, 1.02), (-1.42, 2.85), (0, 2.85), (1.42, 2.85))):
    for z, h, r_, m in LYR:
        o = cyl('KR_d', (x, y, GZ + z), r_, h * .985, m, seg=36); u = sm((z + h / 2) / BH_); bake(o, 'location', TB, [(x + gq(t) * (1 - u) + hx(t) * u, y, GZ + z) for t in TB]); popin(o, T_TRH + .05 * (k % 3), None, .24)
T_NMP = S['S06']; TK_ = []
for i, (x, y, z) in enumerate(((2.05, .35, 0), (2.50, .32, 0), (2.27, .33, BH_), (2.28, .75, 0))): q = karet(GQ, (x, y, z)); popin(q, T_NMP + .05 + i * .16, None, .22); key(q, 'scale', T_TRH, Z, ip='CONSTANT'); TK_.append(q)
QM = tx('?', .60, M_kun, None, (2.27, .30, .98)); QM.data.extrude = .03; popin(QM, T('S06', 'buat') - .05, S['S07'], .24)
for o in [o for o in bpy.data.objects if o.name.startswith('LR_t') and o.parent == TG]: spans(o, [(S['S14'], END)])
spans(nat('Bush_Common', (3.4, 1.6, 0), .4, .45)[0], [(0, END)])
# sandal
def sandal(name, parent, m1, m2, s=1.0, side=1):
    g = empty(name, (0, 0, 0), parent); P_ = [(side * (.050 * math.cos(a) * (1.0 + .22 * math.sin(a)) + .006 * math.sin(a)), .145 * math.sin(a)) for a in [2 * math.pi * i / 36 for i in range(36)]]; prism('SD_a', P_, -.012, .012, m1, parent=g); prism('SD_b', [(x * 1.03, z * 1.01) for x, z in P_], .012, .022, m2, parent=g)
    tube('SD_t', smooth_path([(-.045, -.012, .0), (-.036, -.045, .045), (.002, -.030, .085), (.038, -.045, .045), (.045, -.012, .0)], 6), .009, m2, g, 3); g.scale = (s,) * 3; return g
SG = empty('SDL_G', (-1.02, .66, GZ), GQ)
for i, s_ in enumerate((-1, 1)): q = sandal('SDG', SG, M_pth, M_mrh, 1.35, s_); q.location = (s_ * .085, 0, .035); q.rotation_euler = (R(-90), 0, R(s_ * -6))
popin(SG, T_SDL, S['S16'], .22)
# ================================================================ Nias (lokasi lain)
OX = 400; N0 = set(bpy.data.objects); NG = empty('NIA_g', (OX, 0, 0)); tn = [0.0] + [T('S20', 'gempa') - .1 + f * F1 for f in range(0, int((S['S21'] - T('S20', 'gempa')) * FPS))] + [END]
def gn(t): a, b = T('S20', 'gempa') - .08, S['S21'] - .35; return 0 if not a < t < b else .055 * min(1, (t - a) / .15, (b - t) / .3) * (math.sin(2 * math.pi * 2.7 * (t - a)) + .4 * math.sin(2 * math.pi * 4.9 * (t - a) + 1))
bake(NG, 'location', tn, [(OX + gn(t), 0, 0) for t in tn]); box('NIA_t', -60, 60, -20, 80, -.3, 0, M_grs, parent=NG); box('NIA_j', -5.5, 5.5, -9, 1.0, -.29, .012, M_pav, parent=NG)
M_kyn = tex_mat('kayu_nias', (.42, .24, .13), (.28, .15, .08), .7, 7, .25, 'wave'); M_rmb = tex_mat('rumbia', (.56, .42, .22), (.40, .28, .13), .95, 9, .5, 'wave'); M_btu = tex_mat('batu', (.66, .64, .60), (.48, .46, .43), .9, 8, .3)
NH = empty('NIA_h', (OX, 0, 0)); SLD = .10
def ns(t): a = T_GSR - .55; return SLD * sm((t - a) / max(.5, E['S20'] - .5 - a))
bake(NH, 'location', tn, [(OX + gn(t) * .30 + ns(t), 0, 0) for t in tn]); XP = (-1.45, -.5, .5, 1.45)
for x in XP:
    for y in (1.0, 2.0, 3.0): cyl('NIA_p', (x, y, .16), .10, 1.05, M_kyn, seg=18, parent=NH, smooth=True); b = sphere('NIA_b', (x, y, .04), .27, M_btu, sz=.46, seg=20, parent=NG); 
for a, b in ((-1.45, -.5), (.5, 1.45), (-.5, -1.45), (1.45, .5)): tube('NIA_x', [(a, 1.45, .22), (b, 1.45, 1.18)], .07, M_kyn, NH, 4)
rbox('NIA_l', (3.7, 2.7, .14), (0, 2.0, 1.27), M_kyn, NH, .03); rbox('NIA_d', (3.4, 2.4, .85), (0, 2.0, 1.75), M_fin, NH, .03); rbox('NIA_d2', (3.8, 2.8, .10), (0, 2.0, 2.18), M_kyn, NH, .03); [rbox('NIA_r', (.05, .05, .62), (-1.55 + i * .194, .775, 1.80), M_kyn, NH, .01) for i in range(17)]; rbox('NIA_jd', (3.35, .02, .50), (0, .795, 1.80), M_hit, NH, .004)
q = prism_yz('NIA_at', [(.15, 2.1), (1.72, 4.9), (2.28, 4.9), (3.85, 2.1), (3.6, 2.1), (2.0, 4.6), (.4, 2.1)], -2.15, 2.15, M_rmb); q.parent = NH
for s_ in (-1, 1): q = prism_yz('NIA_as', [(.62, 2.2), (2.0, 4.55), (3.38, 2.2)], s_ * 1.85 - .05, s_ * 1.85 + .05, M_kyn); q.parent = NH
for i in range(8): z = 2.25 + i * .33; y = .15 + 1.57 * (z - 2.1) / 2.8; tube('NIA_ar', [(-2.17, y - .02, z), (2.17, y - .02, z)], .035, M_rmb, NH, 3)
rbox('NIA_tg', (.62, .60, .10), (0, .45, 1.05), M_kyn, NH, .02); [rbox('NIA_tg', (.62, .24, .07), (0, -.02 - i * .0 - (3 - i) * .17, .22 + i * .26), M_kyn, NH, .015) for i in range(4)]; [tube('NIA_tr', [(s_ * .30, -.62, .05), (s_ * .30, .25, 1.10)], .035, M_kyn, NH, 3) for s_ in (-1, 1)]
for f, x, y, r_, s in (('CommonTree_1', -5.2, 5, 1, 1.4), ('CommonTree_3', 5.6, 5.5, .3, 1.5), ('CommonTree_5', -9, 12, 2.2, 2.0), ('CommonTree_2', 9, 13, .6, 2.0), ('CommonTree_4', 0, 14, 1.4, 2.4), ('Bush_Common', -3.2, 2.6, 1, .6), ('Bush_Common_Flowers', 3.2, 2.4, 2, .5), ('Bush_Common', 3.8, 4, .8, .7)):
    for o in nat(f, (OX + x, y, 0), r_, s): o.name = 'NIA_n'
random.seed(4)
for i in range(30):
    for o in nat('Grass_Common_Short', (OX + random.choice((-1, 1)) * random.uniform(2.4, 6), random.uniform(1.1, 5), 0), random.uniform(0, 6), random.uniform(.25, .4)): o.name = 'NIA_n'
sphere('NIA_bk', (-22, 60, -6), 22, M_grs, sz=.7, seg=40, parent=NG); sphere('NIA_bk', (24, 66, -8), 26, M_grs, sz=.7, seg=40, parent=NG)
bs_ = sphere('NIA_bs', (1.45, .72, .02), .36, M_btu, sx=1.15, sy=.9, sz=.46, seg=30, parent=NG); cyl('NIA_ps', (1.45, .72, .17), .11, 1.05, M_kyn, seg=24, parent=NH, smooth=True)                                   # tiang depan buat close-up
PG = empty('NIA_pg', (1.45, .36, .33), NG); rbox('NIA_pgb', (.42, .018, .085), (.09, 0, 0), M_kun, PG, .006); [rbox('NIA_pgg', (.004, .004, .05 if i % 5 == 0 else .028), (i * .02, -.011, .015 if i % 5 == 0 else .026), M_ink2, PG, .0005) for i in range(-4, 13)]; tx('10 cm', .055, M_ink2, PG, (.10, -.013, -.024)); popin(PG, T_GSR - .30, S['S21'], .22)
PJ = empty('NIA_pj', (1.45, .598, .33), NH); prism('NIA_pj1', [(-.022, .085), (.022, .085), (0, .035)], -.25, -.235, M_mrh, parent=PJ); popin(PJ, T_GSR - .30, S['S21'], .22)
NIAS = [o for o in bpy.data.objects if o not in N0]
# ================================================================ WANN + Pak RT
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
J2, F2_ = TK['make_wann'](); bsdf_of(bpy.data.materials['kaos.001']).inputs['Base Color'].default_value = (.42, .55, .50, 1); bsdf_of(bpy.data.materials['celana.001']).inputs['Base Color'].default_value = (.20, .16, .13, 1); bsdf_of(bpy.data.materials['sepatu.001']).inputs['Base Color'].default_value = (.22, .13, .08, 1); bpy.data.objects['W_txt.001'].hide_render = True
h2 = J2['head']; PC = empty('PECI', (0, .02, .10), h2); lathe('PC_a', [(.262, -.03), (.258, .10), (.235, .155), (.10, .165), (.001, .165)], M_hit, PC, (0, 0, 0), 44)
for s_ in (-1, 1): torus('KCM', .066, .0085, M_hit, h2, (s_ * .088, -.250, .012))
tube('KCM_b', [(-.024, -.262, .018), (.024, -.262, .018)], .007, M_hit, h2, 3); [tube('KCM_t', [(s_ * .152, -.235, .02), (s_ * .235, -.08, .03), (s_ * .245, .02, .03)], .007, M_hit, h2, 3) for s_ in (-1, 1)]
sp2 = J2['spine']; rbox('RT_n', (.13, .010, .042), (.062, -.163, .225), M_pth, sp2, .004); tx('PAK RT', .034, M_ink2, sp2, (.062, -.170, .2235)); [sphere('RT_k', (-.012, -.164, z), .009, M_pth, seg=10, parent=sp2) for z in (.12, .19, .26)]
exec(compile(open(HERE + '/anim_kit.py', encoding='utf8').read(), 'anim_kit.py', 'exec'))
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')) and o.name.endswith('.001'): o.hide_render = True
def raw2(t, p, ip='BEZIER'):
    P_ = POS[p] if isinstance(p, str) else p
    for j in JN: TK['key'](J2[j], 'rotation_euler', t, tuple(R(v) for v in P_.get(j, (0, 0, 0))), ip)
    TK['key'](J2['pelvis'], 'location', t, (0, 0, .47 + P_.get('pz', 0)), ip)
_l2 = [None]
def cut2(t, p, xy, head=0, z=.018):
    if _l2[0] is not None: raw2(t - F1, _l2[0], 'CONSTANT')
    raw2(max(t, 0), p); _l2[0] = p; key(J2['root'], 'location', max(t, 0), (*xy, z), ip='CONSTANT'); key(J2['root'], 'rotation_euler', max(t, 0), (0, 0, R(head)), ip='CONSTANT')
POS.update({
 'curiga': dict(shL=(-58, -30, 0), shR=(-58, 30, 0), elL=(-88, 0, 38), elR=(-88, 0, -38), spine=(-4, 0, 0), neck=(4, 10, 0)), 'curigaB': dict(shL=(-58, -30, 0), shR=(-70, 12, 0), elL=(-88, 0, 38), elR=(-32, 0, 0), spine=(9, 0, 0), neck=(6, -8, 0)),
 'dorong': dict(shL=(-88, -6, 0), shR=(-80, 6, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(24, 0, 0), neck=(-10, 0, 0), hipL=(-34, 0, 0), knL=(30, 0, 0), hipR=(24, 0, 0), knR=(12, 0, 0), pz=-.02), 'dorongC': dict(shL=(-80, -6, 0), shR=(-88, 6, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(24, 0, 0), neck=(-10, 0, 0), hipR=(-34, 0, 0), knR=(30, 0, 0), hipL=(24, 0, 0), knL=(12, 0, 0), pz=-.02),
 'saji': dict(shL=(-34, 40, 0), shR=(-34, -40, 0), elL=(-52, 0, 0), elR=(-52, 0, 0), spine=(-3, 0, 0), neck=(0, 6, 0)), 'intip': dict(shL=(-48, 12, 0), shR=(-48, -12, 0), elL=(-52, 0, 0), elR=(-52, 0, 0), spine=(24, 0, 0), neck=(16, 0, 0)), 'isi': dict(shL=(-10, 20, 0), shR=(-62, -14, 0), elL=(-60, -40, 0), elR=(-30, 0, 0), spine=(8, 0, 0), neck=(8, 0, 0)),
 'ngelamun': dict(shL=(-8, 16, 0), shR=(-62, -14, 0), elL=(-20, 0, 0), elR=(-30, 0, 0), neck=(-12, 14, 0), spine=(0, 3, 0)), 'pegang': dict(shR=(-74, -24, 0), elR=(-58, 0, 0), shL=(-20, 26, 0), elL=(-60, -30, 0), spine=(4, 0, 0)), 'geleng': dict(shL=(-40, 50, 0), shR=(-40, -50, 0), elL=(-70, 0, 0), elR=(-70, 0, 0), spine=(-3, 0, 0)),
 'stop': dict(shL=(-86, 8, 0), shR=(-86, -8, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), spine=(-8, 0, 0)), 'nunduk': dict(shL=(8, 38, 0), shR=(8, -38, 0), elL=(-10, -88, 0), elR=(-10, 88, 0), spine=(14, 0, 0), neck=(18, 0, 0)),
})
def dadah(t, t1):
    k = 0
    while t < t1: raw(t, 'dadah2' if k % 2 == 0 else 'dadah1'); _lp[0] = 'dadah2' if k % 2 == 0 else 'dadah1'; t += .28; k += 1
POS.update({
 'telpon': dict(shR=(-58, -34, 0), elR=(-128, 0, 0), shL=(4, 14, 0), elL=(-14, 0, 0), neck=(-6, -10, 0)), 'siram': dict(shR=(-58, -10, 0), elR=(-26, 0, 0), shL=(-10, 18, 0), elL=(-40, 0, 0), spine=(8, 0, 0), neck=(8, 0, 0)),
 'jongkok': dict(shL=(-150, -26, 0), shR=(-150, 26, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), spine=(10, 0, 0), hipL=(-112, 16, 0), hipR=(-112, -16, 0), knL=(146, 0, 0), knR=(146, 0, 0), pz=-.245), 'jongkokB': dict(shL=(-46, 10, 0), shR=(-46, -10, 0), elL=(-60, 0, 0), elR=(-60, 0, 0), spine=(4, 0, 0), hipL=(-112, 16, 0), hipR=(-112, -16, 0), knL=(146, 0, 0), knR=(146, 0, 0), pz=-.245),
 'jempol': dict(shR=(-64, -16, 0), elR=(-72, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(-6, 0, 0)), 'ngetok': dict(shR=(-40, -78, 0), elR=(-22, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0)), 'peluk': dict(shL=(-70, 24, 0), shR=(-70, -24, 0), elL=(-60, 0, -60), elR=(-60, 0, 60), spine=(4, 0, 0)),
})
def omong2(a, b):                                                      # Pak RT yang bicara, mulut Wann diam
    t = a; k = 0; MUTE.append((a, b, 'senyum'))
    while t < b - .05: TK['face_set'](F2_, 'mulut', t, ('mulut_buka', 'mulut_datar', 'mulut_o', 'mulut_datar')[k % 4]); t += .11; k += 1
    TK['face_set'](F2_, 'mulut', b, 'mulut_senyum')
def head2(pts):
    for t, r_ in pts: TK['key'](h2, 'rotation_euler', t, tuple(R(v) for v in r_), 'BEZIER')
def go2(t, p, d=.24): raw2(t, _l2[0]); raw2(t + d, p); _l2[0] = p
def muka2(t, m, mu): TK['face_set'](F2_, 'mata', t, 'mata_' + m); TK['face_set'](F2_, 'mulut', t, 'mulut_' + mu)
AWAY = (0, 60); IN0, IN1 = GZ + .035, GZ + BH + .035
# penyiram kembang, HP, sandal di tangan
GM = empty('GEMBOR'); cyl('GM_b', (0, 0, -.20), .085, .17, M_bir, seg=26, r2=.075, parent=GM, smooth=True); tube('GM_c', [(0, -.07, -.16), (0, -.20, -.05), (0, -.25, -.02)], .016, M_bir, GM); c_ = cyl('GM_k', (0, -.245, -.03), .02, .035, M_bir, seg=18, r2=.042, parent=GM, smooth=True); c_.rotation_euler = (R(60), 0, 0); tube('GM_g', smooth_path([(0, -.05, -.04), (0, -.02, .02), (0, .05, .01), (0, .08, -.10)], 5), .010, M_bir, GM); hold(GM, J, 'R', (0, 0, -.02), (62, 0, 0)); spans(GM, [(S['S03'], S['S04'])])
HP = rbox('HP', (.022, .075, .15), (0, 0, 0), M_hit, None, .01); hold(HP, J2, 'R', (.01, -.02, -.05), (0, 0, 0)); spans(HP, [(S['S08'], S['S09'])])
for k_, s_ in (('L', 1), ('R', -1)): q = sandal('SDP', J2['hand' + k_], M_pth, M_mrh, 1.25, s_); q.location = (0, -.06, -.10); q.rotation_euler = (R(62), 0, 0); spans(q, [(S['S22'], END)])
# S01-S03
cut2(0, 'diri', AWAY); cut(0, 'saji', (-1.35, .15), 14, 0); eye(0, 'senang'); go(.35, 'tancepB', .2); go(T('S01', 'terus') - .1, 'angkat', .22); eye(T('S01', 'terus'), 'buka'); go(T_ATP + .2, 'pinggang', .24); eye(T('S01', 'punya'), 'senang'); go(T('S01', 'rumah') - .05, 'sorak', .22)
cut(S['S02'], 'heran', (-1.95, -.75), -20, 0); eye(S['S02'], 'kiri'); go(T_RTK, 'kaget', .16); eye(T_RTK, 'kaget'); mouth(T_AMB, S['S03'], 'o')
cut(S['S03'], 'siram', (-1.45, -.62), 26, 0); eye(S['S03'], 'kaget'); eye(T('S03', 'nyiram') - .05, 'merem'); eye(T('S03', 'nyiram') + .5, 'senang')
# S04-S06
cut(S['S04'], 'dorongA', (-1.35, .0), 30, 0); eye(S['S04'], 'buka'); go(S['S04'] + .5, 'dorongB', .3); cut(T_TBL - .05, 'pinggang', (-.35, -.75), 12, 0); eye(T_TBL, 'senang'); go(T('S04', 'tebel') - .1, 'sorak', .22)
cut(S['S05'], 'pinggang', (-.75, -.35), 0, 0); eye(S['S05'], 'buka'); cut2(S['S05'], 'ngetok', (.42, -.05), 16, 0); muka2(S['S05'], 'kiri', 'senyum'); T_NAH = T('S05', 'nah') - .05; go2(T_NAH, 'jempol'); muka2(T_NAH, 'senang', 'buka'); omong2(T_NAH, E['S05'] + .05); eye(T_NAH + .3, 'senang')
cut2(S['S06'], 'diri', AWAY); cut(S['S06'], 'tancepA', (1.62, .0), -22, 0); eye(S['S06'], 'buka'); go(S['S06'] + .35, 'tancepB', .25); go(T('S06', 'karet'), 'tancepA', .25); go(T('S06', 'buat') - .1, 'heran', .24); eye(T('S06', 'buat'), 'kiri'); T_NNT = T('S06', 'nanti') - .06; go(T_NNT, 'jempol', .22); eye(T_NNT, 'senang')
# S07-S08
cut(S['S07'], 'heran', (.95, -.75), 0, 0); eye(S['S07'], 'buka'); cut(T_DRG - .5, 'kaget', (.95, -.75), 0, 0); eye(T_DRG - .5, 'kaget')
cut(S['S08'], 'kaget', (-.62, -.25), 0, 0); eye(S['S08'], 'kaget'); T_PR = T('S08', 'pak') - .06; cut(T_PR, 'curiga', (-.62, -.10), -16, 0); eye(T_PR, 'kiri'); mouth(T_PR, S['S09'], 'datar'); cut2(T_PR, 'telpon', (.38, -.55), -24, 0); muka2(T_PR, 'kiri', 'datar'); omong2(T('S08', 'nelepon') - .1, S['S09'] - .1)
# S09-S12
cut2(S['S09'], 'diri', AWAY); cut(S['S09'], 'dorongA', (-.55, -.85), 0, 0); eye(S['S09'], 'buka'); go(tw('atas') - .05, 'angkat', .18); go(tw('bawah') - .05, 'nunduk', .18); go(tw('kiri') - .05, 'tunjuk', .18); go(tw('kanan') - .05, 'sorak', .2); eye(tw('kanan'), 'senang')
cut(S['S10'], 'saji', (-.62, -.95), 0, 0); eye(S['S10'], 'buka'); go(T('S10', 'nyambung') - .1, 'jelasin', .24); cut(T_GRK, 'liatatas', (-1.30, -1.05), -14, 0); eye(T_GRK, 'kiri'); go(T('S10', 'nggak') - .05, 'sorak', .24); eye(T('S10', 'nggak'), 'senang')
cut(S['S11'], 'pinggang', (.08, .28), 0, 0); eye(S['S11'], 'buka'); go(T_LPS + .12, 'angkat', .18); eye(T_LPS + .15, 'kaget'); mouth(E['S11'] - .05, S['S12'], 'o')
cut(S['S12'], 'potongA', (.62, .38), -30, 0); eye(S['S12'], 'buka'); go(T_SLP, 'potongB', .25); go(T_SLP + .5, 'potongA', .2); go(T_SLP + .9, 'potongB', .2); cut(T_ANK, 'jempol', (.30, -.45), 0, 0); eye(T_ANK, 'senang')
# S13-S15
cut(S['S13'], 'saji', (-.62, 1.62), 8, IN0); eye(S['S13'], 'buka'); cut(T_NTK, 'kaget', (-.62, 1.62), 0, IN0); eye(T_NTK, 'kaget'); mouth(E['S13'], S['S14'], 'o'); t = T_NTK + .1; k = 0
while t < S['S14'] - .1: raw(t, dict(POS['kaget'], spine=(-6, (13, -13)[k % 2], 0), neck=(0, (-10, 10)[k % 2], 0))); t += .19; k += 1
_lp[0] = 'kaget'
cut(S['S14'], 'nunduk', (-.55, -.25), 0, 0); eye(S['S14'], 'senang'); go(T_ANG - .05, 'angkat', .3); eye(T_ANG + .2, 'merem'); eye(T_TRH, 'buka'); go(T_TRN + .25, 'pinggang', .25); eye(T_TRN + .3, 'senang')
cut(S['S15'], 'pinggang', (-.92, -.05), 0, 0); eye(S['S15'], 'senang'); cut2(S['S15'], 'pinggang', (.15, -.75), 0, 0); muka2(S['S15'], 'buka', 'datar'); g_ = T('S15', 'geleng') if any(w[0] == 'S15' and w[1].lower().startswith('geleng,') for w in WORDS) else S['S15'] + .45
head2([(0, (0, 0, 0)), (S['S15'], (0, 0, 0)), (g_, (0, 0, 16)), (g_ + .22, (0, 0, -16)), (g_ + .44, (0, 0, 16)), (g_ + .66, (0, 0, -16)), (g_ + .88, (0, 0, 0))]); muka2(g_, 'merem', 'datar'); T_RMH = T('S15', 'rumah') - .06; muka2(T_RMH, 'buka', 'buka'); go2(T_RMH, 'saji'); omong2(T_RMH, S['S16'] - .05)
# S16-S18 malam
cut(S['S16'], 'diri', AWAY, 0, 0); cut(T('S15', 'dikasih') - .06, 'diri', AWAY, 0, 0); cut2(S['S16'], 'peluk', (2.10, .42), 26, 0); muka2(S['S16'], 'buka', 'datar'); muka2(T_GPA, 'kaget', 'o')
cut(T_CUM, 'jongkok', (-.55, 1.62), 0, IN1); eye(T_CUM, 'kaget'); go(T('S17', 'goyang') - .1, 'jongkokB', .3); eye(T('S17', 'goyang'), 'kiri'); eye(T('S17', 'pelan'), 'buka')
cut(S['S18'], 'diri', AWAY, 0, 0); cut2(S['S18'], 'diri', AWAY, 0, 0); T_JD = T('S18', 'jadi') - .06
cut(T_ISO, 'tancepB', (-.72, .30), 10, 0); eye(T_ISO, 'buka'); go(T('S18', 'isolasi'), 'jelasin', .25); eye(T('S18', 'isolasi'), 'senang')
# S19-S20 Nias
cut(S['S19'], 'saji', (OX - .95, -1.55), 0, .012); eye(S['S19'], 'buka'); go(T('S19', 'punya'), 'tunjuk', .24); cut(T_TIA, 'tancepB', (OX + .55, .35), -24, .012); eye(T_TIA, 'buka'); go(T('S19', 'numpang'), 'tancepA', .24); eye(T('S19', 'batu'), 'kaget')
cut(S['S20'], 'kaget', (OX - 1.1, -1.7), 0, .012); eye(S['S20'], 'kaget'); cut(T_GSR, 'diri', AWAY, 0, 0)
# S21-S24
cut(S['S21'], 'jelasin', (-.75, -.70), 0, 0); eye(S['S21'], 'buka'); go(T('S21', 'rangka') - .1, 'tunjuk', .24); cut(T_AK2, 'tunjuk', (.55, .30), 0, 0); eye(T_AK2, 'senang')
cut(S['S22'], 'saji', (-.70, -.25), -10, 0); eye(S['S22'], 'buka'); T_BW = T('S22', 'bawa') - .1; cut2(S['S22'], 'diri', (1.5, -.75), -20, 0); muka2(S['S22'], 'senang', 'senyum'); key(J2['root'], 'location', S['S22'], (1.5, -.75, 0), ip='SINE'); key(J2['root'], 'location', T_BW + .1, (.42, -.70, 0), ip='CONSTANT'); go2(T_BW, 'pamer')
eye(T_BW, 'kaget'); cut2(T_BUA, 'pamer', (.22, -.75), 0, 0); muka2(T_BUA, 'buka', 'buka'); omong2(T_BUA, S['S23'] - .08); cut(T_BUA, 'heran', (-.62, -.20), 0, 0); eye(T_BUA, 'kaget'); eye(T('S22', 'cukup'), 'senang')
cut(S['S23'], 'dadah1', (-.55, -.75), 0, 0); eye(S['S23'], 'senang'); dadah(S['S23'] + .28, S['S24'] - .15); cut2(S['S23'], 'angkat', (.60, -.62), 0, 0); muka2(S['S23'], 'senang', 'lebar')
cut(S['S24'], 'saji', (-.30, -.80), 0, 0); eye(S['S24'], 'buka'); cut2(S['S24'], 'pamer', (.62, -.15), 0, 0); muka2(S['S24'], 'buka', 'senyum'); go(T('S24', 'pernah') - .05, 'heran', .24); go(T('S24', 'tulis') - .05, 'dadah1', .22); eye(T('S24', 'tulis'), 'senang'); muka2(T('S24', 'tulis'), 'senang', 'lebar'); dadah(T('S24', 'tulis') + .3, DUR)
DAL = [(S['S13'], S['S14'], 1), (T_CUM, S['S18'], 1)]                    # orang ikut gerak tanah / rumah
dl = lambda t: hx(t) if any(a <= t < b for a, b, _ in DAL) else gq(t)
for r_ in (J['root'], J2['root']): bake(r_, 'delta_location', TS, [(dl(t) if not (r_ is J['root'] and S['S19'] <= t < S['S21']) else gn(t), 0, 0) for t in TS])
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
exec(compile(open(HERE + '/mouth_kit.py', encoding='utf8').read(), 'mouth_kit.py', 'exec'))
# ================================================================ cahaya
exec(compile(open(HERE + '/stage_kit.py', encoding='utf8').read(), 'stage_kit.py', 'exec'))
for n_ in STAGE:
    if n_ != 'malam': STAGE[n_]['gr'] = (.40, .34, .24)
STAGE['cerah'] = dict(STAGE['siang'], az=30, el=36, se=3.3); STAGE['dalam'] = dict(STAGE['siang'], az=12, el=22, se=2.6, fe=30); STAGE['malam'] = dict(STAGE['malam'], se=2.6, bg=1.25, fe=70, az=30, el=40, gr=(.04, .05, .10)); STAGE['nias'] = dict(STAGE['siang'], az=34, el=34, se=3.4)
for t, n in ((0, 'cerah'), (S['S04'], 'pagi'), (S['S07'], 'cerah'), (S['S13'], 'dalam'), (S['S14'], 'cerah'), (S['S16'], 'malam'), (S['S19'], 'nias'), (S['S21'], 'cerah'), (S['S22'], 'emas')): stage(t, n)
stage(S['S04'], 'pagi', az=28, el=30, se=3.2, fe=50); stage(S['S22'], 'emas', az=32, el=30, fe=56); _u = {}
_st.sort(key=lambda x: x[0])
for x in _st: _u[round(x[0], 3)] = x
_st[:] = list(_u.values()); apply_stage(); sun_d.angle = R(4)
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
cam_d.lens = 32; cam_d.clip_start = .03
a = T('S01', 'kamu', 2) - .08
SH(0, T_ATP - .1, (-1.05, -3.6, 1.35), (-.45, 1.0, .92), (-.85, -3.3, 1.35), (-.35, 1.0, .95), 11); SH(T_ATP - .1, a, (.9, -5.9, 1.9), (-.05, 1.2, 1.15), (.7, -5.5, 1.8), (-.05, 1.2, 1.15)); SH(a, S['S02'], (-1.15, -2.45, 1.15), (-.95, .6, 1.02), (-1.05, -2.2, 1.12), (-.95, .6, 1.02), 5.6)
SH(S['S02'], T_RTK, (0, -6.0, 1.6), (-.05, 1.2, 1.05), (0, -5.8, 1.6), (-.05, 1.2, 1.05)); SH(T_RTK, T_MRG, (.75, -1.25, 1.15), (.72, 1.0, 1.02), (.80, -1.05, 1.15), (.78, 1.0, 1.05), 8); SH(T_MRG, S['S03'], (-.3, -6.6, 1.5), (-.10, 1.0, .95), (-.3, -7.0, 1.6), (-.10, 1.0, .80))
a = T('S03', 'nyiram') - .06; SH(S['S03'], a, (-.9, -3.5, 1.35), (-.95, .6, .85), (-.9, -3.3, 1.35), (-.95, .6, .85), 8); SH(a, S['S04'], (-1.55, -2.55, 1.05), (-1.52, -.4, .86), (-1.55, -2.4, 1.03), (-1.52, -.4, .84), 5.6)
SH(S['S04'], T_TBL - .05, (-1.3, -5.6, 1.7), (-.10, 1.0, 1.05), (-1.1, -5.3, 1.65), (-.10, 1.0, 1.10)); SH(T_TBL - .05, S['S05'], (1.7, -4.6, 1.5), (-.10, .8, 1.0), (1.5, -4.2, 1.45), (-.15, .8, 1.0), 11)
SH(S['S05'], T_NAH, (.0, -3.3, 1.2), (-.10, .6, .98), (.0, -3.1, 1.2), (-.10, .6, .98), 5.6); SH(T_NAH, S['S06'], (.42, -1.75, 1.15), (.40, .2, 1.03), (.42, -1.6, 1.15), (.40, .2, 1.04), 4)
a = T('S06', 'buat') - .06; SH(S['S06'], a, (1.95, -2.75, 1.25), (1.95, .4, .70), (1.95, -2.5, 1.2), (1.95, .4, .66), 5.6); SH(a, T_NNT, (2.22, -1.35, .75), (2.25, .4, .60), (2.24, -1.15, .75), (2.26, .4, .62), 4); SH(T_NNT, S['S07'], (1.60, -1.75, 1.12), (1.64, .2, 1.02), (1.60, -1.6, 1.12), (1.64, .2, 1.02), 4)
a = T('S07', 'makin', 2) - .06; SH(S['S07'], a, (.9, -5.8, .75), (-.1, 1.0, 1.15), (.8, -5.4, .7), (-.1, 1.0, 1.15)); SH(a, S['S08'], (-.45, -5.9, 1.05), (-.22, .8, .90), (-.45, -5.6, 1.0), (-.22, .8, .90))
SH(S['S08'], T_PR, (-.45, -2.6, 1.2), (-.45, .8, 1.02), (-.42, -2.4, 1.2), (-.45, .8, 1.02), 8); SH(T_PR, S['S09'], (.0, -2.75, 1.15), (-.08, .0, .98), (.02, -2.5, 1.15), (-.06, .0, .98), 5.6)
a = tw('bawah') - .02; b = tw('kiri') - .05; SH(S['S09'], tw('atas') - .10, (-1.1, -5.4, 1.5), (-.1, 1.0, .95), (-.9, -5.1, 1.5), (-.1, 1.0, .98)); SH(tw('atas') - .10, b, (.0, -5.7, 1.35), (.0, 1.0, 1.0), (.0, -5.5, 1.3), (.0, 1.0, 1.0)); SH(b, S['S10'], (1.6, -5.4, 1.8), (.0, 1.0, 1.05), (1.4, -5.2, 1.75), (.0, 1.0, 1.10))
a = T('S10', 'nyambung') + .25; SH(S['S10'], a, (-1.9, -4.3, 1.7), (-.15, 1.2, .95), (-1.6, -4.1, 1.6), (-.10, 1.2, .95)); SH(a, T_GRK, (-2.5, -1.0, 1.75), (-1.4, 1.1, 1.42), (-2.3, -.9, 1.75), (-1.35, 1.1, 1.42), 8); b = T('S10', 'nggak') - .06; SH(T_GRK, b, (0, -6.2, 1.4), (-.1, 1.0, 1.02), (0, -5.9, 1.4), (-.1, 1.0, 1.02)); SH(b, S['S11'], (-1.30, -3.35, 1.18), (-1.12, .4, 1.02), (-1.28, -3.1, 1.18), (-1.12, .4, 1.02), 5.6)
SH(S['S11'], T_LPS, (.05, -3.3, 1.2), (.05, .8, .98), (.05, -3.1, 1.2), (.05, .8, .98), 8); SH(T_LPS, S['S12'], (-2.3, -3.0, 1.35), (-.10, .8, .92), (-2.1, -2.8, 1.35), (-.10, .8, .92), 11)
SH(S['S12'], T_SLP, (.8, -3.0, 1.55), (.65, .9, .78), (.85, -2.7, 1.5), (.75, .9, .75), 8); SH(T_SLP, T_ANK, (.72, -.35, 1.62), (1.24, 1.06, .62), (.74, -.15, 1.85), (1.24, 1.06, .90), 8); SH(T_ANK, S['S13'], (.35, -2.35, 1.15), (.45, .5, 1.0), (.36, -2.15, 1.15), (.45, .5, 1.0), 5.6)
SH(S['S13'], T_NTK, (-.05, -2.6, 1.15), (-.05, 1.9, .92), (-.05, -2.4, 1.15), (-.05, 1.9, .92)); a = T('S13', 'seisi') - .06; SH(T_NTK, a, (.0, -2.3, 1.05), (.0, 1.9, .88), (.05, -2.1, 1.05), (.0, 1.9, .88)); SH(a, S['S14'], (-.15, -.55, .95), (.0, 1.9, .78), (-.12, -.40, .95), (.0, 1.9, .76), 11)
SH(S['S14'], T_TRH - .15, (-.7, -5.2, 1.0), (-.10, 1.0, 1.10), (-.6, -5.6, 1.0), (-.10, 1.0, 1.30)); SH(T_TRH - .15, T_TRN + .5, (-2.0, -2.9, .55), (-.75, 1.1, .55), (-1.8, -2.7, .50), (-.75, 1.1, .50), 11); SH(T_TRN + .5, S['S15'], (-.40, -2.7, 1.12), (-.42, .4, .98), (-.38, -2.6, 1.12), (-.42, .4, .98), 5.6)
SH(S['S15'], T_RMH, (.12, -2.75, 1.16), (.02, .0, 1.03), (.12, -2.6, 1.16), (.02, .0, 1.03), 5.6); a = T('S15', 'dikasih') - .06; SH(T_RMH, a, (.18, -2.05, 1.18), (.16, -.4, 1.10), (.18, -1.95, 1.18), (.16, -.4, 1.10), 4); SH(a, S['S16'], (-1.10, -.55, .50), (-1.18, .95, .215), (-1.12, -.40, .48), (-1.18, .95, .21), 5.6)
SH(S['S16'], T_GPA, (1.0, -6.3, 1.5), (.15, 1.0, 1.12), (.8, -5.9, 1.45), (.15, 1.0, 1.12)); a = T('S16', 'ke', 2) - .04; SH(T_GPA, a, (.30, -5.6, .8), (.25, .8, .98), (.30, -5.4, .8), (.25, .8, .98)); SH(a, S['S17'], (2.05, -1.95, 1.1), (2.18, .5, 1.0), (2.05, -1.8, 1.1), (2.18, .5, 1.0), 5.6)
SH(S['S17'], T_CUM, (-.4, -4.9, .7), (.0, 1.0, .95), (-.35, -4.7, .7), (.0, 1.0, .95)); SH(T_CUM, S['S18'], (-.15, -1.7, 1.15), (-.10, 1.8, .98), (-.15, -1.4, 1.12), (-.10, 1.8, .96))
SH(S['S18'], T_JD, (-1.55, -.10, .42), (-1.40, 1.02, .235), (-1.52, .02, .40), (-1.40, 1.02, .23), 8); SH(T_JD, T_ISO, (-.75, -2.4, .55), (-.60, 1.0, .52), (-.70, -2.7, .60), (-.55, 1.0, .60), 11); SH(T_ISO, S['S19'], (-.90, -1.55, .88), (-.92, .6, .68), (-.90, -1.4, .86), (-.94, .6, .66), 5.6)
SH(S['S19'], T_TIA, (OX - .9, -8.0, 1.7), (OX - .05, 1.5, 1.95), (OX - .7, -7.4, 1.7), (OX - .05, 1.5, 1.95)); SH(T_TIA, S['S20'], (OX + .92, -2.35, .95), (OX + 1.0, .7, .62), (OX + .95, -2.1, .9), (OX + 1.02, .7, .60), 5.6)
SH(S['S20'], T_GSR, (OX + .3, -7.6, 1.5), (OX - .05, 1.5, 1.85), (OX + .3, -7.3, 1.5), (OX - .05, 1.5, 1.85)); SH(T_GSR, S['S21'], (OX + 1.42, -.85, .55), (OX + 1.50, .6, .27), (OX + 1.45, -.70, .52), (OX + 1.50, .6, .26), 8)
SH(S['S21'], T_AK2, (-.2, -5.3, 1.35), (-.1, 1.0, 1.05), (-.15, -5.0, 1.35), (-.1, 1.0, 1.05)); SH(T_AK2, S['S22'], (.70, -1.55, 1.45), (.98, .9, 1.02), (.75, -1.35, 1.45), (.98, .9, 1.02), 5.6)
SH(S['S22'], T_BW - .05, (.25, -3.9, 1.2), (.20, .4, 1.0), (.15, -3.6, 1.2), (.08, .4, 1.0), 8); SH(T_BW - .05, T_BUA, (-.02, -3.0, 1.15), (-.10, .0, .98), (-.02, -2.8, 1.15), (-.08, .0, .98), 5.6); SH(T_BUA, S['S23'], (.22, -2.35, 1.15), (.16, -.4, 1.02), (.22, -2.2, 1.15), (.16, -.4, 1.02), 4)
SH(S['S23'], S['S24'], (.30, -5.4, 1.35), (.0, .8, 1.06), (.22, -5.8, 1.42), (.0, .8, 1.08)); SH(S['S24'], DUR + .1, (.0, -3.45, 1.18), (.02, .0, 1.0), (.0, -3.2, 1.18), (.02, .0, 1.0), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2))
UTAMA = [o for o in bpy.data.objects if o.name.startswith(('LR_', 'NAT_', 'A_', 'B_', 'C_', 'RK_', 'BS', 'AT_', 'PT_', 'JD_', 'KR_', 'LT', 'ANK'))]; _pas = {}
LAMPU = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith(('LGT_jln', 'LGT_dlm'))]
def lokasi(t):
    t += 1e-4; nx = S['S19'] <= t < S['S21']
    if _pas.get('t') != nx:
        _pas['t'] = nx
        for o in NIAS: o.hide_render = not nx
        for o in UTAMA: o.hide_render = nx
    for o in LAMPU: o.hide_render = o.data.energy < .01
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
