"""video.py - wann.jelasin: lift. Semua cue ikut kata VO."""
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
def putar(name, prof, a0, a1, m, parent, caps=None, seg=48):
    n = max(3, int(seg * (a1 - a0) / 360)); k = len(prof); vs = [(r_ * math.cos(R(a0 + (a1 - a0) * i / n)), r_ * math.sin(R(a0 + (a1 - a0) * i / n)), z) for i in range(n + 1) for r_, z in prof]
    fs = [(i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)]; nb = len(fs)
    if a1 - a0 < 359.9: fs += [tuple(range(k)), tuple(n * k + j for j in reversed(range(k)))]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); me.materials.append(caps or m)
    for f in me.polygons: f.use_smooth = f.index < nb; f.material_index = 1 if f.index >= nb else 0
    return link(bpy.data.objects.new(name, me), None, parent)
def kecuali(o, off):
    sp = []; c = 0
    for a, b in off: sp.append((c, a)); c = b
    sp.append((c, END)); spans(o, [x for x in sp if x[1] - x[0] > .01])
W = lambda s, w=None, n=1, d=.08: T(s, w, n) - d
def awan(x, y, z, s, nm='AWN'):
    g = empty(nm, (x, y, z)); [sphere(nm + '_s', (dx * s, dy * s, dz * s), r_ * s, M_awn, sz=.82, seg=24, parent=g) for dx, dy, dz, r_ in ((0, 0, 0, .62), (.62, .1, -.08, .46), (-.60, .05, -.10, .44), (.28, -.2, .28, .40), (-.28, .1, .25, .38), (1.05, .1, -.18, .28), (-1.02, 0, -.2, .27))]; return g
def cylY(name, loc, r, h, m, parent=None, seg=36):                      # silinder bersumbu Y, pusat di loc
    o = cyl(name, (loc[0], loc[1] + h / 2, loc[2]), r, h, m, seg=seg, parent=parent, smooth=False); o.rotation_euler = (R(90), 0, 0); return o
def cincin(name, r0, r1, y0, y1, m, parent, a0=0, a1=360, caps=None):    # cincin bersumbu Y
    o = putar(name, [(r0, -y1), (r1, -y1), (r1, -y0), (r0, -y0)], a0, a1, m, parent, caps, 72); o.rotation_euler = (R(90), 0, 0)
    for f in o.data.polygons: f.use_smooth = False
    return o
# ================================================================ bahan
M_awn = new_mat('awan', (1, 1, 1), 1, emit=.25); M_bja = new_mat('baja', (.62, .66, .72), .30, spec=.8); M_bjt = new_mat('baja_tua', (.22, .26, .33), .45, spec=.6); M_hit = new_mat('hitam', (.035, .037, .045), .45, spec=.5); M_pth = new_mat('putih', (.95, .95, .93), .4); M_mrh = new_mat('merah', (.88, .06, .05), .35, spec=.5); M_kun = new_mat('kuning', (1.0, .68, .04), .4, emit=.08); M_orn = new_mat('oranye', (1.0, .34, .03), .4, emit=.10); M_tos = new_mat('tosca', (.04, .46, .48), .4, spec=.5); M_ink2 = new_mat('tinta2', (.05, .08, .20), .6)
M_tbk = tex_mat('tembok', (.95, .80, .56), (.90, .73, .48), .9, 3, .12); M_tb2 = tex_mat('tembok2', (.52, .74, .72), (.46, .68, .66), .9, 3, .12); M_shf = tex_mat('sumur_lift', (.50, .56, .64), (.42, .48, .57), .92, 2.4, .25); M_pot = new_mat('potongan', (.80, .33, .20), .75); M_ubn = tex_mat('ubin', (.78, .74, .68), (.70, .66, .60), .55, 4, .06); M_tnh = tex_mat('tanah', (.46, .28, .16), (.34, .20, .11), .95, 2.2, .4); M_grs = tex_mat('rumput', (.36, .56, .15), (.24, .44, .09), .95, .7, .25); M_gls = new_mat('kaca_gelap', (.10, .22, .34), .08, spec=.9); M_kay = tex_mat('kayu', (.70, .46, .25), (.58, .36, .18), .8, 5, .2, 'wave'); M_kyt = tex_mat('kayu_tua', (.40, .23, .12), (.30, .16, .08), .75, 5, .2, 'wave')
M_kbn = tex_mat('kabin', (.98, .90, .74), (.94, .84, .66), .5, 2, .03); M_pnt = tex_mat('pintu_lift', (.70, .76, .82), (.62, .68, .75), .35, 3, .04, spec=.6); M_kbl = tex_mat('lantai_kabin', (.15, .40, .55), (.11, .33, .47), .8, 8, .1); M_tal = tex_mat('tali_baja', (.30, .33, .38), (.18, .20, .24), .45, 40, .2, 'wave', spec=.6); M_tmb = tex_mat('tambang', (.86, .68, .40), (.70, .52, .27), .85, 40, .3, 'wave'); M_tlk = new_mat('tali_kecil', (1.0, .50, .05), .5, emit=.12); M_lam = new_mat('lampu', (1, .95, .85), .4, emit=2.4); M_lmt = new_mat('lampu_mati', (.22, .23, .26), .5); M_lst = new_mat('listrik', (1.0, .85, .10), .4, emit=2.2); M_api = new_mat('api', (1.0, .55, .08), .4, emit=4); M_dau = tex_mat('daun', (.24, .52, .16), (.15, .38, .10), .7, 4, .1); M_pot2 = new_mat('pot', (.78, .32, .16), .7); M_ung = new_mat('ungu', (.50, .16, .52), .7); M_bir = new_mat('biru', (.05, .28, .78), .35, spec=.5); M_gln = new_mat('galon', (.20, .55, .95), .1, alpha=.62, spec=.7); M_tir = tex_mat('tirai', (.55, .06, .08), (.40, .03, .05), .9, 6, .15, 'wave'); M_mrm = tex_mat('lantai_kayu', (.52, .32, .17), (.42, .25, .12), .6, 3, .1, 'wave')
# ================================================================ titik waktu
T_KTR = W('S01', 'katrol'); T_K2 = W('S01', 'kamu', 2); T_TGN = W('S02', 'tangan'); T_GTG = W('S03', 'gantung', 1, .12); T_PBT = W('S04', 'pemberatnya'); T_KYK = W('S04', 'kayak', 1, .10); T_MOT = W('S05', 'motor'); T_GYG = W('S06', 'goyang'); T_NBK = W('S06', 'nabrak'); T_REL = W('S07', 'rel', 1, .10); T_KRI = W('S07', 'kiri', 1, .06)
T_MTR = W('S08', 'muter'); T_ING = W('S08', 'ingetinget', 1, .10); T_MTI = W('S09', 'mati', 1, .02); T_TRK = W('S09', 'emak', 1, .10); T_REM = W('S10', 'rem', 1, .10); T_BUK = W('S10', 'butuh'); T_M11 = W('S11', 'mati', 1, .0); T_JPT = W('S11', 'ngejepit', 1, .02); T_R11 = W('S11', 'remnya', 1, .1); T_KAL = W('S12', 'kalau'); T_TL3 = W('S13', 'talinya'); T_BBR = W('S13', 'pasang'); T_ST = W('S13', 'satu'); T_P13 = W('S13', 'putus', 1, .0); T_YLN = W('S13', 'yang'); T_SMP = W('S14', 'semuanya')
T_TAS = W('S15', 'tas', 1, .02); T_MRS = W('S15', 'liftnya', 1, .02); T_DPT = W('S16', 'diputer'); T_MKN = W('S16', 'muternya'); T_NGC = W('S17', 'ngunci', 1, .0); T_NRK = W('S17', 'narik', 1, .0); T_TRS = W('S17', 'terus', 1, .10); T_GGT = W('S18', 'ngegigit', 1, .0); T_KRK = W('S18', 'krek', 1, .02); T_BRH = W('S18', 'liftnya'); T_NMA = W('S18', 'namanya'); T_OTS = W('S19', 'elisha'); T_MTG = W('S20', 'motong'); T_TL20 = W('S20', 'talinya', 1, .0); T_BR2 = W('S20', 'liftnya', 1, .12); T_JGN = W('S21', 'jangan'); T_PCT = W('S21', 'pencet'); T_TGG = W('S21', 'tunggu'); T_TR22 = W('S22', 'terus'); T_UDH = W('S23', 'udah')
for _s in list(S): S[_s] -= .04
S['S01'] = 0.0
# ================================================================ gerak lift (dihitung per frame)
LT = 2.6; XC = -.25; ZM = 4 * LT; ZP = -1.35                             # tinggi lantai, sumbu kabin, lantai ruang mesin, dasar lubang
KS, KR = (.375, .80, ZM + 1.08), .625                                    # roda katrol besar
GX, GY, GZ, GR = -1.36, .30, ZM + .62, .17                               # roda kecil (pengawas kecepatan)
def lin(t, a, b, u, v): return u + (v - u) * max(0, min(1, (t - a) / (b - a)))
ZHNT = 3.35                                                               # tempat kabin berhenti
def CZf(t):
    if t < S['S06']: return lin(t, T_MOT, S['S06'], .6, 2.4)
    if t < S['S07']: return lin(t, S['S06'], S['S07'], 2.9, 4.0)
    if t < T_REL: return 5.4
    if t < S['S08']: return 5.4 if t < T_KRI else 5.4 - 2.5 * sm((t - T_KRI) / (S['S08'] - T_KRI))
    if t < S['S09']: return lin(t, S['S08'], S['S09'], 2.2, 5.0)
    if t < T_MTI: return lin(t, S['S09'], T_MTI, 5.8, 6.55)
    if t < T_TAS: return 6.6
    if t < S['S16']: d = t - T_TAS; return 6.6 - .5 * 1.15 * d * d
    z1 = 6.6 - .5 * 1.15 * (S['S16'] - T_TAS) ** 2
    if t < T_TRS: return lin(t, S['S16'], T_TRS, z1, 4.35)
    if t < T_KRK + .45:
        u = (t - T_TRS) / (T_KRK + .45 - T_TRS); return ZHNT + (4.35 - ZHNT) * (1 - u) ** 1.35
    if t < S['S22']: return ZHNT
    if t < S['S23']: return 0.0
    if t < T_UDH: return 0.0
    if t < S['S24']: return 3.6 * sm((t - T_UDH) / (S['S24'] - T_UDH) * .92)
    return 0.0
def CXf(t):                                                               # goyang sebelum ada rel
    if S['S06'] <= t < T_NBK: return -.16 * math.sin((t - S['S06']) * 5.2) * min(1, (t - S['S06']) / .4)
    if T_NBK <= t < S['S07']:
        d = t - T_NBK; h = .22; return -.60 * sm(d / h) if d < h else -.60 + .16 * abs(math.sin((d - h) * 9)) * math.exp(-(d - h) * 1.6)
    if T_KRK <= t < T_KRK + .7: return .012 * math.sin((t - T_KRK) * 60) * (1 - (t - T_KRK) / .7)
    return 0.0
def CRf(t):
    if S['S06'] <= t < T_NBK: return R(4.5) * math.sin((t - S['S06']) * 5.2 + .6) * min(1, (t - S['S06']) / .4)
    if T_NBK <= t < S['S07']: d = t - T_NBK; return R(5) * math.exp(-d * 1.3) * math.cos(d * 11)
    return 0.0
FT = [i * F1 for i in range(int(END * FPS) + 2)]
CBF = lambda t: 8.35 - CZf(t) if t < T_TAS or t >= S['S22'] else max(ZP + .32, 8.35 - 6.6 - 3.2 * (t - T_TAS) ** 2)      # pemberat: kebalikan kabin
# ================================================================ gedung dibelah (y = 0 bidang potong)
N0 = set(bpy.data.objects); LFT_ = None
XL, XR = -1.68, 1.42; GL, GRX = -6.4, 5.6; DP = 2.7                      # dinding lubang lift, pinggir gedung, kedalaman
box('TN_a', -90, XL - .12, 0, 140, -9, -.02, M_tnh); box('TN_b', XR + .12, 90, 0, 140, -9, -.02, M_tnh); box('TN_c', XL - .12, XR + .12, 0, DP, -9, ZP - .05, M_tnh)
box('TN_ga', -90, GL - .1, -.01, 140, -.14, .012, M_grs); box('TN_gb', GRX + .1, 90, -.01, 140, -.14, .012, M_grs); box('TN_gc', GL - .1, GRX + .1, DP + .2, 140, -.14, .012, M_grs)
for x in (XL - .14, XR): box('SF_dd', x, x + .14, -.012, DP - .02, ZP, ZM - .15, M_pot); 
for x in (XL - .005, XR - .015): box('SF_dk', x, x + .02, .006, DP, ZP, ZM - .14, M_shf)
box('SF_bk', XL, XR, 2.05, DP, ZP, ZM, M_shf); box('SF_ds', XL - .15, XR + .15, -.014, DP - .03, ZP - .16, ZP, M_pot)
for k in range(4):                                                        # pintu lift tiap lantai di belakang lubang
    z = k * LT; rbox('SF_pk', (1.34, .10, 2.02), (XC, 2.02, z + 1.02), M_tos, None, .02); [rbox('SF_pp', (.56, .06, 1.84), (XC + s_ * .285, 1.99, z + .95), M_pnt, None, .008) for s_ in (-1, 1)]; rbox('SF_no', (.34, .05, .34), (.86, 2.03, z + 1.55), M_kun, None, .05); tx(str(k + 1), .26, M_ink2, None, (.86, 1.995, z + 1.545))
STG = lambda x: x
for k in range(5):                                                        # pelat lantai
    z = k * LT; t_ = .14
    if k in (0, 4): box('LT_l', GL, XL - .14, -.02, DP, z - t_, z, M_pot)
    else: box('LT_l1', GL, -4.62, -.02, DP, z - t_, z, M_pot); box('LT_l2', -2.42, XL - .14, -.02, DP, z - t_, z, M_pot); box('LT_l3', -4.62, -2.42, 1.45, DP, z - t_, z, M_pot)
    box('LT_r', XR + .14, GRX, -.02, DP, z - t_, z, M_pot)
    if k < 4:
        box('LT_ul', GL + .14, XL - .14, .012, DP, z, z + .012, M_ubn) if k == 0 else [box('LT_u', a, b, y0, DP, z, z + .012, M_ubn) for a, b, y0 in ((GL + .14, -4.62, .012), (-2.42, XL - .14, .012), (-4.62, -2.42, 1.46))]
        box('LT_ur', XR + .14, GRX - .14, .012, DP, z, z + .012, M_ubn)
box('LT_mr', XL - .14, -.62, -.02, DP, ZM - .14, ZM, M_pot); box('LT_m2', 1.12, XR + .14, -.02, DP, ZM - .14, ZM, M_pot); box('LT_m3', -.62, 1.12, 1.35, DP, ZM - .14, ZM, M_pot)      # lubang tali di ruang mesin
for x in (GL, GRX - .14): box('DD_l', x, x + .14, -.008, DP - .01, 0, ZM - .01, M_pot)
box('DD_bl', GL, XL, DP - .1, DP, 0, ZM, M_tbk); box('DD_br', XR, GRX, DP - .1, DP, 0, ZM, M_tb2)
for k in range(4):                                                        # tangga + lorong + isi
    z = k * LT
    if k < 3:
        for i in range(10): box('TG_s', -4.62 + i * .22, -4.62 + (i + 1) * .22, .30, 1.42, z + i * .26 + (.0 if i == 0 else -.12), z + (i + 1) * .26, M_ubn if i % 2 else M_kbn)
        tube('TG_r', [(-4.62, 1.38, z + .95), (-2.42, 1.38, z + .95 + 2.6)], .028, M_mrh); [cyl('TG_t', (-4.51 + i * .22, 1.38, z + (i + 1) * .26), .012, .82, M_bja, seg=8) for i in range(0, 10, 3)]
    for x, m in ((2.35, M_kyt), (4.35, M_tos)): rbox('RG_p', (.80, .06, 1.80), (x, DP - .12, z + .90), m, None, .02); sphere('RG_h', (x + .28, DP - .19, z + .88), .035, M_kun, seg=12); rbox('RG_n', (.22, .02, .13), (x, DP - .16, z + 1.45), M_pth, None, .01); tx('%d0%d' % (k + 1, 1 if x < 3 else 2), .10, M_ink2, None, (x, DP - .172, z + 1.445))
    rbox('RG_j', (.62, .04, .72), (3.35, DP - .11, z + 1.35), M_pth, None, .02); rbox('RG_jk', (.52, .05, .62), (3.35, DP - .115, z + 1.35), M_gls, None, .01); rbox('RG_j2', (.70, .04, .80), (-5.5, DP - .11, z + 1.35), M_pth, None, .02); rbox('RG_jk2', (.60, .05, .70), (-5.5, DP - .115, z + 1.35), M_gls, None, .01); rbox('RG_lp', (.9, .16, .05), (3.35, 1.2, z + 2.42), M_lam, None, .02)
def pot(x, y, z, s=1.0):
    g = empty('POT', (x, y, z)); lathe('PT_a', [(.001, 0), (.11, 0), (.16, .24), (.18, .24), (.18, .29), (.14, .29), (.12, .25), (.001, .25)], M_pot2, g); [setattr(sphere('PT_d', (.13 * math.cos(a), .13 * math.sin(a), .45 + .05 * (i % 2)), .20, M_dau, sx=.45, sy=.18, sz=1.2, seg=14, parent=g), 'rotation_euler', (R(24) * math.sin(-a), R(24) * math.cos(a), a)) for i, a in enumerate([k * 1.047 for k in range(6)])]; sphere('PT_d', (0, 0, .55), .2, M_dau, sx=.4, sy=.4, sz=1.2, seg=14, parent=g); g.scale = (s,) * 3
for x, y, z in ((1.95, .6, 0), (5.1, .5, 0), (1.9, .7, LT), (5.0, .8, 2 * LT), (-6.0, .5, 0), (-5.9, .6, LT), (1.95, .6, 3 * LT), (-5.9, .7, 2 * LT), (-2.05, 2.2, LT), (-2.0, 2.2, 0)): pot(x, y, z + .012)
def galon(x, y, z): g = empty('GLN', (x, y, z)); lathe('GL_a', [(.001, 0), (.125, 0), (.135, .02), (.135, .12), (.127, .14), (.135, .16), (.135, .27), (.10, .33), (.045, .36), (.045, .40)], M_gln, g, seg=28); cyl('GL_t', (0, 0, .39), .052, .035, M_bir, seg=20, parent=g)
for x, y, z in ((2.95, 2.2, 0), (3.25, 2.25, 0), (3.1, 2.2, 2 * LT), (-5.0, 2.2, 0), (-4.7, 2.25, 0)): galon(x, y, z + .012)
for k in (1, 3): # jemuran
    z = k * LT; tube('JM_t', [(2.1, .9, z + 1.85), (5.3, .9, z + 1.85)], .012, M_pth); [rbox('JM_b', (w_, .03, h_), (x, .9, z + 1.85 - h_ / 2), m, None, .012) for x, w_, h_, m in ((2.6, .42, .62, M_mrh), (3.15, .36, .50, M_kun), (3.75, .50, .72, M_bir), (4.3, .34, .46, M_pth), (4.8, .40, .66, M_ung))]
def sepeda(x, y, z): [torus('SP_r', .24, .022, M_hit, None, (x + d, y, z + .26)) for d in (-.36, .36)]; [tube('SP_f', p, .02, M_mrh) for p in ([(x - .36, y, z + .26), (x - .08, y, z + .55), (x + .26, y, z + .58), (x + .36, y, z + .26)], [(x - .36, y, z + .26), (x + .02, y, z + .24), (x + .26, y, z + .58)], [(x - .08, y, z + .62), (x + .02, y, z + .24)])]; rbox('SP_s', (.18, .08, .05), (x - .10, y, z + .65), M_hit, None, .02); tube('SP_h', [(x + .26, y - .14, z + .70), (x + .26, y + .14, z + .70)], .016, M_hit)
sepeda(4.2, 1.3, .012); sepeda(2.9, 1.5, 2 * LT + .012)
# ruang mesin + atap
MXL, MXR, MH = -3.1, 2.7, 2.35
box('RM_bk', MXL, MXR, DP - .1, DP, ZM, ZM + MH, M_tb2); [box('RM_dd', x, x + .14, -.01, DP - .01, ZM + .001, ZM + MH, M_pot) for x in (MXL, MXR - .14)]; box('RM_at', MXL - .2, MXR + .2, 0, DP + .2, ZM + MH, ZM + MH + .16, M_pot); box('RM_lt', MXL + .14, -.62, .012, DP, ZM, ZM + .012, M_ubn); box('RM_l2', 1.12, MXR - .14, .012, DP, ZM, ZM + .012, M_ubn); box('RM_l3', -.62, 1.12, 1.36, DP, ZM, ZM + .012, M_ubn); [box('AT_p', a, b, 0, .12, ZM, ZM + .5, M_tbk) for a, b in ((GL, MXL), (MXR, GRX))]
RMP = rbox('RM_lp', (1.3, .14, .05), (.0, 1.4, ZM + MH - .06), M_lam, None, .02); RMN = [(0, T_MTI), (S['S10'], T_M11), (S['S12'], END)]; spans(RMP, RMN); q = rbox('RM_lm', (1.3, .14, .05), (.0, 1.4, ZM + MH - .06), M_lmt, None, .02); spans(q, [(T_MTI, S['S10']), (T_M11, S['S12'])]); rbox('RM_pn', (.62, .16, 1.15), (2.05, DP - .2, ZM + .95), M_bja, None, .03); [rbox('RM_pl', (.09, .03, .09), (1.90 + i * .15, DP - .29, ZM + 1.32), m, None, .02) for i, m in enumerate((M_mrh, M_kun, M_tos))]; tx('RUANG MESIN', .17, M_ink2, None, (-1.75, DP - .115, ZM + 1.85))
cyl('TR_a', (4.2, 1.4, ZM + .55), .62, 1.35, M_orn, seg=36, smooth=False); cyl('TR_b', (4.2, 1.4, ZM + 1.9), .62, .22, M_orn, seg=36, r2=.2); [cyl('TR_k', (4.2 + a * .45, 1.4 + b * .4, ZM), .04, .56, M_bjt, seg=10) for a in (-1, 1) for b in (-1, 1)]; [lathe('TR_c', [(.625, z), (.645, z), (.645, z + .05), (.625, z + .05)], M_orn, None, (4.2, 1.4, ZM), 36) for z in (.85, 1.2, 1.55)]
rbox('PP_a', (2.6, .10, .55), (-4.75, .12, ZM + .72), M_tos, None, .04); tx('RUSUN MELATI', .30, M_pth, None, (-4.75, .055, ZM + .71))
# sekitar
for x, y, s, m in ((-15, 34, 1.0, M_tbk), (14, 40, 1.15, M_tb2), (-2, 60, 1.3, M_tbk)):
    rbox('GD', (9 * s, 7, 13 * s), (x, y, 6.5 * s), m, None, .1); [rbox('GD_j', (1.0 * s, .1, 1.0 * s), (x + (i - 1.5) * 2 * s, y - 3.55, (1.6 + j * 2.4) * s), M_gls, None, .02) for i in range(4) for j in range(5)]
for f, x, y, r_, s in (('CommonTree_1', -9.5, 5, 1, 1.2), ('CommonTree_3', 9.0, 5, .3, 1.2), ('CommonTree_5', 12.5, 9, 2.2, 1.3), ('CommonTree_2', -13, 10, .6, 1.3), ('CommonTree_4', 7.4, 9, 1.4, 1.0), ('Bush_Common', 6.7, 1.3, 1, 1.0), ('Bush_Common_Flowers', 7.9, 1.0, 2, 1.0), ('Bush_Common', -7.4, 1.2, 0, 1.0), ('Bush_Common_Flowers', -8.6, 1.5, 1, 1.0)): nat(f, (x, y, 0), r_, s)
[awan(x, y, z, s) for x, y, z, s in ((-9, 26, 17, 2.4), (6, 30, 20, 3), (15, 28, 13, 2.4), (-16, 30, 10, 2.2), (1, 34, 26, 3))]
# ================================================================ mesin lift
RG = empty('LIFT_G')                                                     # semua bagian lift jadi, muncul mulai "motor"
rbox('MS_al', (1.9, .5, .16), (.375, .95, ZM + .10), M_bjt, RG, .03); [rbox('MS_tg', (.14, .44, .85), (.375 + s_ * .30, 1.25, ZM + .55), M_bjt, RG, .03) for s_ in (-1, 1)]
KW = empty('KATROL', KS, RG); cincin('KT_r', .52, KR, -.17, .17, M_bja, KW); [cincin('KT_b', KR - .01, KR + .035, y - .012, y + .012, M_bjt, KW) for y in (-.17, -.06, .06, .17)]; [setattr(rbox('KT_s', (1.08, .10, .10), (0, 0, 0), M_kun, KW, .02), 'rotation_euler', (0, R(a), 0)) for a in (0, 60, 120)]
bake(KW, 'rotation_euler', FT, [(0, CZf(t) / KR if t < T_TAS else 6.6 / KR, 0) for t in FT])
MTR = empty('MOTOR', (.375, 1.62, KS[2]), RG); cylY('MT_a', (0, 0, 0), .50, .72, M_tos, MTR, 48); [cincin('MT_f', .49, .54, y - .015, y + .015, M_bjt, MTR) for y in (-.26, -.13, 0, .13, .26)]; rbox('MT_k', (.36, .34, .22), (0, 0, .56), M_kun, MTR, .04)
# rem motor (di depan katrol)
BRK = empty('REM', (.375, .30, KS[2]), RG); DRM = empty('DRUM', (0, 0, 0), BRK); cylY('RM_d', (0, 0, 0), .27, .16, M_bja, DRM, 56); cylY('RM_h', (0, -.09, 0), .08, .05, M_bjt, DRM); [rbox('RM_t', (.05, .02, .05), (.18 * math.cos(a), -.085, .18 * math.sin(a)), M_mrh, DRM, .01) for a in (0, 2.09, 4.19)]; cylY('RM_as', (0, .24, 0), .06, .40, M_bjt, BRK)
bake(DRM, 'rotation_euler', FT, [(0, (CZf(t) if t < S['S09'] else (6.55 + (t - S['S10']) * 1.6 if S['S10'] <= t < T_M11 else 6.55 + (T_M11 - S['S10']) * 1.6 + .22 * sm((t - T_M11) / (T_JPT - T_M11)) if S['S10'] <= t < S['S12'] else 6.6)) / .30, 0) for t in FT])
SEP = []
for s_ in (-1, 1):
    p_ = empty('SEPATU', (0, 0, 0), BRK); cincin('SP_k', .275, .325, -.07, .07, M_mrh, p_, -38 if s_ > 0 else 142, 38 if s_ > 0 else 218); rbox('SP_l', (.07, .12, .98), (s_ * .36, 0, .06), M_orn, p_, .025); cylY('SP_p', (s_ * .36, -.07, -.40), .035, .05, M_bjt, p_); SEP.append((s_, p_)); rbox('MG_t', (.36, .05, .05), (s_ * .20, 0, .50), M_bja, p_, .012); PGG = empty('PGG', (s_ * .60, 0, .50), BRK); tube('PG', [(-s_ * .205 * i / 72, .05 * math.cos(i * math.pi / 6), .05 * math.sin(i * math.pi / 6)) for i in range(73)], .012, M_bja, PGG, 3); PK_, PJ_ = (.61, 1, 1), (1, 1, 1)
    mv(PGG, 'scale', [(0, PK_), (T_MTI, PK_), (T_MTI + .12, PJ_), (S['S10'] - .05, PJ_)]); key(PGG, 'scale', S['S10'], PK_, ip='CONSTANT'); mv(PGG, 'scale', [(T_JPT - .02, PK_), (T_JPT + .10, PJ_), (S['S12'], PJ_)]); key(PGG, 'scale', S['S22'], PK_, ip='CONSTANT')
    BUKA, TUTUP = (s_ * .080, 0, 0), (0, 0, 0); mv(p_, 'location', [(0, BUKA), (T_MTI, BUKA), (T_MTI + .12, TUTUP), (S['S10'] - .05, TUTUP)]); key(p_, 'location', S['S10'], BUKA, ip='CONSTANT'); mv(p_, 'location', [(T_JPT - .02, BUKA), (T_JPT + .10, TUTUP), (S['S12'], TUTUP)]); key(p_, 'location', S['S22'], BUKA, ip='CONSTANT')
rbox('RM_al', (.94, .16, .07), (0, 0, -.44), M_bjt, BRK, .02); MG = rbox('MG_a', (.26, .16, .16), (0, 0, .50), M_bir, BRK, .03); cylY('MG_b', (0, -.085, .50), .05, .03, M_pth, BRK)
def pegas(name, x0, x1, z, parent, n=6, r=.05): return tube(name, [(x0 + (x1 - x0) * i / (n * 12), r * math.cos(i * math.pi / 6), z + r * math.sin(i * math.pi / 6)) for i in range(n * 12 + 1)], .012, M_bja, parent, 3)
for s_ in (-1, 1): rbox('PG_t', (.05, .14, .20), (s_ * .62, 0, .50), M_bjt, BRK, .02); rbox('PG_b', (.05, .10, 1.0), (s_ * .62, .03, .02), M_bjt, BRK, .02); cylY('MG_j', (s_ * .20, 0, .50), .001, .001, M_bja, BRK)
KBP = smooth_path([(.0, -.02, .58), (.02, -.02, .74), (.30, .10, .84), (.80, .5, .80), (1.55, 1.9, .55)], 8); tube('KB_k', KBP, .026, M_hit, BRK, 5); PTR = []
for i in range(9):                                                        # titik listrik jalan di kabel
    o = sphere('LST', KBP[0], .042, M_lst, seg=12, parent=BRK); ts, ps = [], []; t = S['S10']
    while t < T_M11: u = ((t * .9 + i / 9) % 1); k_ = (1 - u) * (len(KBP) - 1); a_ = int(min(k_, len(KBP) - 2)); ts.append(t); ps.append(tuple(Vector(KBP[a_]).lerp(Vector(KBP[a_ + 1]), k_ - a_) + Vector((0, -.03, 0)))); t += F1
    bake(o, 'location', ts, ps); spans(o, [(S['S10'], T_M11)])
PTIR = prism('PTR', [(.02, .10), (-.07, -.015), (-.008, -.015), (-.03, -.11), (.075, .025), (.01, .025), (.05, .10)], -.012, .012, M_lst, BRK); PTIR.location = (0, -.125, .50); spans(PTIR, [(0, T_MTI), (S['S10'], T_M11), (S['S12'], END)]); PTM = prism('PTM', [(.02, .10), (-.07, -.015), (-.008, -.015), (-.03, -.11), (.075, .025), (.01, .025), (.05, .10)], -.012, .012, M_lmt, BRK); PTM.location = (0, -.124, .50); spans(PTM, [(T_MTI, S['S10']), (T_M11, S['S12'])])
# roda kecil (pengawas kecepatan) + tali tipisnya sendiri
GOV = empty('GOV', (GX, GY, GZ), RG); rbox('GV_k', (.34, .20, .07), (0, .16, -GZ + ZM + .05), M_bjt, GOV, .02); rbox('GV_t', (.09, .06, .58), (0, .16, -.28), M_bjt, GOV, .02); cylY('GV_as', (0, .05, 0), .028, .30, M_bjt, GOV)
GW = empty('GW', (0, 0, 0), GOV); cincin('GW_r', .140, .162, -.03, .03, M_kun, GW); cincin('GW_r1', .140, .182, -.040, -.026, M_kun, GW); cincin('GW_r2', .140, .182, .026, .040, M_kun, GW); [setattr(rbox('GW_s', (.29, .025, .022), (0, .01, 0), M_kun, GW, .006), 'rotation_euler', (0, R(a), 0)) for a in (0, 90)]; cylY('GW_h', (0, -.02, 0), .036, .06, M_bjt, GW)
for i in range(10): a = R(i * 36); q = rbox('GW_g', (.030, .022, .022), (.188 * math.cos(a), -.040, .188 * math.sin(a)), M_kun, GW, .004); q.rotation_euler = (0, -a, 0)
def Gspd(t):
    if S['S16'] <= t < T_NGC: return 5 + 9.5 * sm((t - S['S16'] - .6) / (T_MKN + .9 - S['S16'] - .6))
    if T_NGC <= t < S['S22']: return 0
    return -(CZf(t + F1) - CZf(t)) / F1 / GR if abs(CZf(t + F1) - CZf(t)) < .2 else 0
_a = 0; GA = []
for t in FT: GA.append((0, _a, 0)); _a += Gspd(t) * F1
_gn = max(i for i, t in enumerate(FT) if t < T_NGC) + 1; _g0 = next(i for i, t in enumerate(FT) if t >= S['S16']); _kr = (R(11.2) - GA[_gn][1]) % R(36)      # pas ngunci, satu gigi nempel di sisi kiri kait
GA = [(0, a[1] + (_kr * min(1, (i - _g0) / (_gn - _g0)) if i >= _g0 else 0), 0) for i, a in enumerate(GA)]
bake(GW, 'rotation_euler', FT, GA)
for s_ in (-1, 1):                                                        # dua beban ayun di roda: makin kencang makin keluar
    o = rbox('GW_b', (.052, .036, .115), (0, -.035, 0), M_mrh, GW, .015); bake(o, 'location', FT, [(s_ * (.066 + .050 * (sm((Gspd(t) - 5) / 8) if S['S16'] <= t < T_NGC else (1 if T_NGC <= t < S['S22'] else 0))), -.035, 0) for t in FT])
HK = empty('KAIT', (-.21, -.03, .27), GOV); rbox('HK_a', (.24, .035, .045), (.12, 0, 0), M_mrh, HK, .012); rbox('HK_b', (.045, .041, .10), (.215, 0, -.045), M_mrh, HK, .010); cylY('HK_p', (0, -.02, 0), .030, .05, M_bjt, HK); rbox('HK_t', (.05, .05, .75), (-.21, .06, -.05), M_bjt, GOV, .015); mv(HK, 'rotation_euler', [(0, (0, R(-22), 0)), (T_NGC - .06, (0, R(-22), 0)), (T_NGC + .05, (0, R(-3.2), 0)), (S['S22'] - .1, (0, R(-3.2), 0))]); key(HK, 'rotation_euler', S['S22'], (0, R(-22), 0), ip='CONSTANT')
GTL = empty('GTL', (0, 0, 0), RG); GRL = [tube('GV_l', [(GX + s_ * .172, GY, ZP + .42), (GX + s_ * .172, GY, GZ)], .013, M_tlk, GTL) for s_ in (-1, 1)]; torus('GV_w', .16, .02, M_kun, RG, (GX, GY, ZP + .42)); cincin('GV_l3', .162, .186, -.012, .012, M_tlk, GOV, 0, 180); cincin('GV_l4', .166, .186, -.012, .012, M_tlk, empty('GVB', (GX, GY, ZP + .42), RG), 180, 360)
MK = []
for i in range(16):                                                       # penanda di tali kecil supaya geraknya kelihatan
    for s_ in (-1, 1):
        o = cyl('GV_m', (GX + s_ * .172, GY, 0), .021, .06, M_pth, seg=12, parent=GTL); bot, top = ZP + .5, GZ - .05; H_ = top - bot
        def zz(t, s_=s_, i=i): c = CZf(t) if not S['S16'] <= t < T_TRS else CZf(S['S16']) - 1.6 * (min(t, T_NGC) - S['S16']); c = c if t < T_TRS or t >= S['S22'] else CZf(T_TRS); return bot + ((i * H_ / 16 + (c if s_ > 0 else -c)) % H_)
        bake(o, 'location', FT, [(GX + s_ * .172, GY, zz(t)) for t in FT])
spans(RG, [(T_MOT, END)]); spans(GTL, [(T_REL, END)])
# rel
RL = []
for x in (-1.07, .57):
    o = box('REL', x - .035, x + .035, .52, .60, ZP, ZM - .16, M_bja, parent=None); o2 = box('REL2', x - .075, x + .075, .60, .63, ZP, ZM - .16, M_bjt); RL += [o, o2]
for o in RL: grow(o, T_REL, T_KRI + .25)
for x in (.72, 1.28): o = box('REL3', x - .02, x + .02, .74, .80, ZP, ZM - .16, M_bjt); spans(o, [(T_KRI, END)])
[rbox('PD_a', (.34, .34, .10), (x, .9, ZP + .05), M_bjt, None, .02) for x in (-.6, .1, 1.0)]; [pegas('PDr', 0, .34, 0, empty('PD', (x, .9, ZP + .08))) for x in (-.6, .1)]
for o in bpy.data.objects:
    if o.name.startswith('PD') and o.type == 'EMPTY': o.rotation_euler = (0, R(-90), 0)
# tali utama (4), dari katrol ke kabin dan ke pemberat
ZK = 2.24; TY = (.63, .74, .86, .97); TLM = []
def panj(t): return max(.05, KS[2] - (CZf(t) + ZK))
for i, y in enumerate(TY):
    a = cyl('TALI_a', (XC, y, KS[2]), .024, 1.0, M_tal, seg=12, down=True); bake(a, 'scale', FT, [(1, 1, panj(t)) for t in FT]); bake(a, 'rotation_euler', FT, [(0, -CXf(t) / panj(t), 0) for t in FT])
    b = cyl('TALI_b', (1.0, y, KS[2]), .024, 1.0, M_tal, seg=12, down=True); bake(b, 'scale', FT, [(1, 1, max(.05, KS[2] - (CBF(t) + 1.72))) for t in FT]); c = putar('TALI_c', [(KR - .003, y - KS[1] - .022), (KR + .044, y - KS[1] - .022), (KR + .044, y - KS[1] + .022), (KR - .003, y - KS[1] + .022)], 0, 180, M_tal, None, None, 64); c.location = KS; c.rotation_euler = (R(90), 0, 0)
    c.scale = (1, 1, -1); g = empty('TALI', (0, 0, 0)); [setattr(o, 'parent', g) for o in (a, b, c)]
    s0 = T_MOT if i == 1 else T_BBR + .1 + (0, 0, .22, .44)[i]; e0 = T_P13 if i == 2 else T_TAS
    spans(g, [(s0, e0), (S['S22'], END)]); TLM.append(g)
# ================================================================ kabin
CAR = empty('KABIN', (XC, 0, 0)); bake(CAR, 'location', FT, [(XC + CXf(t), 0, CZf(t)) for t in FT]); bake(CAR, 'rotation_euler', FT, [(0, CRf(t), 0) for t in FT])
KBD = empty('KBD', (0, 0, 0), CAR); spans(KBD, [(T_MOT, END)])
rbox('KB_lt', (1.52, 1.42, .10), (0, .95, -.05), M_tos, KBD, .015); rbox('KB_l2', (1.42, 1.36, .02), (0, .95, .005), M_kbl, KBD, .005); rbox('KB_at', (1.52, 1.42, .10), (0, .95, 2.05), M_tos, KBD, .015); [rbox('KB_sd', (.05, 1.42, 2.0), (s_ * .735, .95, 1.0), M_kbn, KBD, .01) for s_ in (-1, 1)]; [rbox('KB_sf', (.06, .04, 2.0), (s_ * .735, .245, 1.0), M_tos, KBD, .01) for s_ in (-1, 1)]
rbox('KB_bk', (1.46, .05, 2.0), (0, 1.64, 1.0), M_kbn, KBD, .01); PNT = [rbox('KB_pt', (.46, .05, 1.78), (s_ * .235, 1.60, .90), M_pnt, KBD, .008) for s_ in (-1, 1)]; rbox('KB_pf', (1.06, .04, .10), (0, 1.60, 1.84), M_bjt, KBD, .01); [rbox('KB_pg', (.056, .034, 1.80), (s_ * .50, 1.605, .90), M_bjt, KBD, .01) for s_ in (-1, 1)]
[tube('KB_pp', [(s_ * .69, .45, .72), (s_ * .69, 1.5, .72)], .022, M_bja, KBD) for s_ in (-1, 1)]; KLP = rbox('KB_lp', (.80, .50, .03), (0, .9, 1.985), M_lam, KBD, .01); KLM = rbox('KB_lm', (.80, .50, .03), (0, .9, 1.984), M_lmt, KBD, .01); kecuali_ = [(0, T_MTI), (S['S12'], END)]; spans(KLP, kecuali_); spans(KLM, [(T_MTI, S['S12'])])
PNL = empty('PANEL', (.62, 1.565, 1.12), KBD); rbox('PN_a', (.17, .03, .60), (0, 0, 0), M_bjt, PNL, .015)
def tombol(x, z, m, teks, r=.032, nm='PN_t'): cylY(nm, (x, -.02, z), r, .025, m, PNL, 24); tx(teks, r * 1.25, M_ink2, PNL, (x, -.0345, z), ex=.001)
[tombol(x, z, M_pth, s_) for x, z, s_ in ((-.04, .02, '1'), (.04, .02, '2'), (-.04, .11, '3'), (.04, .11, '4'))]; rbox('PN_l', (.12, .015, .08), (0, -.015, .22), M_hit, PNL, .008); tx('2', .06, M_orn, PNL, (0, -.025, .22), ex=.001)
def bel(parent, s, m, y=0): return lathe('BEL', [(.001, 1.0), (.18, .98), (.42, .80), (.50, .45), (.62, .12), (.72, .0), (.001, .0)], m, parent, (0, y, 0), 28)
BLT = empty('TBEL', (0, -.02, -.14), PNL); cylY('PN_b', (0, 0, 0), .062, .03, M_kun, BLT, 32); q = empty('BLI', (0, -.018, -.026), BLT); bel(q, 1, M_ink2); q.scale = (.052, .01, .052); sphere('BLK', (0, -.02, -.032), .010, M_ink2, seg=10, parent=BLT); mv(BLT, 'location', [(0, (0, -.02, -.14)), (T_PCT + .30, (0, -.02, -.14)), (T_PCT + .42, (0, -.006, -.14)), (T_PCT + .80, (0, -.006, -.14)), (T_PCT + .92, (0, -.02, -.14))])
rbox('KB_gt', (.36, .60, .12), (0, .80, 2.16), M_bjt, KBD, .02)
# rem pengaman di bawah kabin (kiri dan kanan): baji ketarik ke atas menjepit rel
SG = []; RPG = empty('RPG', (0, 0, 0), KBD); spans(RPG, [(T_REL, END)])
for s_, xr in ((-1, -1.07 - XC), (1, .57 - XC)):
    g = empty('RP', (xr, .56, 0), RPG); prism('RP_h', [(.053, -.10), (.36, -.10), (.36, -.50), (.129, -.50), (.053, -.162)], -.10, .10, M_bir, g); prism('RP_h2', [(-.053, -.10), (-.30, -.10), (-.30, -.50), (-.129, -.50), (-.053, -.162)], -.10, .10, M_bir, g)
    if s_ > 0: g.scale = (-1, 1, 1)
    w1 = prism('BAJI', [(0, .13), (0, -.20), (.081, -.20), (.0068, .13)], -.075, .075, M_orn, g); w2 = prism('BAJI2', [(0, .13), (0, -.20), (-.081, -.20), (-.0068, .13)], -.075, .075, M_orn, g)
    for w_, d_ in ((w1, 1), (w2, -1)):
        lo, hi = (d_ * .058, 0, -.40), (d_ * .0365, 0, -.25); ts = [0, T_NRK + .05, T_GGT + .15, S['S22'] - .05]; mv(w_, 'location', list(zip(ts, (lo, lo, hi, hi)))); key(w_, 'location', S['S22'], lo, ip='CONSTANT')
        for f in range(3): q = rbox('BJ_g', (.012, .14, .018), (-d_ * .001, 0, -.16 + f * .08), M_bjt, w_, .003)
LV = empty('TUAS', (0, .40, -.625), RPG); rbox('TU_a', (1.74, .04, .045), (-.08, .10, 0), M_mrh, LV, .01); [rbox('TU_b', (.20, .06, .05), (x, .13, .015), M_mrh, LV, .01) for x in (-1.07 - XC, .57 - XC)]; rbox('TU_c', (.07, .14, .10), (GX + .172 - XC, -.06, 0), M_mrh, LV, .015); mv(LV, 'location', [(0, (0, .40, -.625)), (T_NRK + .05, (0, .40, -.625)), (T_GGT + .15, (0, .40, -.475)), (S['S22'] - .05, (0, .40, -.475))]); key(LV, 'location', S['S22'], (0, .40, -.625), ip='CONSTANT')
# percikan
random.seed(4)
for i in range(46):
    sx = random.choice((-1.07, .57)); t0 = T_GGT + .1 + random.uniform(0, T_KRK + .35 - T_GGT - .1); p = Vector((sx, .47, CZf(t0) - .30)); v = Vector((random.uniform(-1.5, 1.5), random.uniform(-.9, -.1), random.uniform(.4, 2.4))); ts, ps = [], []
    for f in range(11): ts.append(t0 + f * F1); ps.append(tuple(p)); p = p + v * F1; v.z -= 7 * F1
    o = sphere('API', ps[0], random.uniform(.008, .017), M_api, seg=8); bake(o, 'location', ts, ps); spans(o, [(t0, t0 + 11 * F1)])
# pemberat jadi
CW = empty('PBT', (1.0, .80, 0)); bake(CW, 'location', FT, [(1.0, .80, CBF(t)) for t in FT]); CWG = empty('PBTG', (0, 0, 0), CW); [rbox('PB_f', (.05, .34, 1.70), (s_ * .235, 0, .85), M_bjt, CWG, .01) for s_ in (-1, 1)]; rbox('PB_t', (.52, .34, .08), (0, 0, 1.68), M_bjt, CWG, .01); [rbox('PB_b', (.42, .32, .19), (0, 0, .12 + i * .205), M_orn if i % 2 else M_kun, CWG, .02) for i in range(7)]; spans(CWG, [(T_MOT, END)])
# sisa tali putus
def ekor(x, y, z, arah, parent, L_=.5, sd=0):
    random.seed(sd); P_ = [(x + .10 * k * k / 16 * random.choice((-1, 1)) * (1 if k else 0), y, z + arah * L_ * k / 5) for k in range(6)]; g = empty('EKR', (0, 0, 0), parent); tube('EK', smooth_path(P_, 4), .024, M_tal, g, 4); e_ = Vector(P_[-1]); [tube('EKs', [tuple(e_), tuple(e_ + Vector((.07 * math.cos(a), .05 * math.sin(a), arah * .10)))], .007, M_bja, g, 2) for a in (0, 1.2, 2.4, 3.6, 4.8)]; return g
for i, y in enumerate(TY):
    t0 = T_P13 if i == 2 else T_TAS; spans(ekor(XC, y, KS[2], -1, None, 1.0 + .2 * i, i), [(t0, S['S22'])]); spans(ekor(0, y, 2.2, 1, KBD, .40 + .07 * i, i + 9), [(t0, S['S22'])])
KBN = [KBD, CWG, RG]
# ================================================================ rig awal: katrol + ember + papan
R1 = empty('RIG1'); PX, PRR, PZ, PYY = .215, .47, 4.35, .72; XA, XB = PX - PRR - .02, PX + PRR + .02
rbox('R1_bl', (3.3, .16, .18), (-.13, PYY, PZ + .72), M_kay, R1, .02); [rbox('R1_g', (.05, .06, .80), (PX, PYY + s_ * .12, PZ + .32), M_bjt, R1, .01) for s_ in (-1, 1)]; P1 = empty('P1', (PX, PYY, PZ), R1); cincin('P1_r', .34, PRR, -.05, .05, M_kay, P1); [setattr(rbox('P1_s', (.72, .07, .08), (0, 0, 0), M_kyt, P1, .02), 'rotation_euler', (0, R(a), 0)) for a in (0, 60, 120)]; cylY('P1_h', (0, -.02, 0), .08, .16, M_bjt, P1); cincin('P1_t', PRR, PRR + .04, -.02, .02, M_tmb, empty('P1T', (PX, PYY, PZ), R1), 0, 180)
R2 = empty('LANTAI_K'); box('R1_pp', XL + .02, XR - .02, .02, 2.0, -.06, .0, M_kay, parent=R2); [box('R1_pg', x, x + .02, .015, 2.0, -.062, .004, M_kyt, parent=R2) for x in (-1.1, -.55, 0, .55, 1.0)]
def EZ(t):                                                                # tinggi beban kiri (gantungan tali)
    if t < T_KTR: return lin(t, .15, T_KTR, .50, 1.15)
    if t < S['S02']: return lin(t, T_KTR, S['S02'], 1.3, 2.75)
    if t < S['S03']: return .0 if t < T_TGN else .03 * abs(math.sin((t - T_TGN) * 6))
    if t < S['S04']: return .0
    if t < S['S05']: return 2.5 * sm((t - S['S04'] - .3) / (T_KYK - S['S04'] - .3))
    return 1.1 + .55 * sm((t - S['S05'] - .1) / .9)
def BZ(t):                                                                # tinggi pemberat batu (alas)
    if t < S['S04']: return .62
    if t < S['S05']: return 2.75 - EZ(t)
    return .92 - .55 * sm((t - S['S05'] - .1) / .9)
bake(P1, 'rotation_euler', FT, [(0, EZ(t) / PRR, 0) for t in FT])
T5 = [t for t in FT if t < T_MOT + .1]
LA = cyl('R1_ta', (XA, PYY, PZ), .022, 1.0, M_tmb, seg=12, down=True, parent=R1); bake(LA, 'scale', T5, [(1, 1, PZ - (EZ(t) + (.42 if t < S['S02'] else 2.05))) for t in T5])
def BB(t): return .38 if t < T_TGN else .74 if t < S['S03'] else BZ(t) + .62
LB = cyl('R1_tb', (XB, PYY, PZ), .022, 1.0, M_tmb, seg=12, down=True, parent=R1); bake(LB, 'scale', T5, [(1, 1, PZ - BB(t)) for t in T5])
EMB = empty('EMBER', (XA, PYY, 0), R1); bake(EMB, 'location', T5, [(XA, PYY, EZ(t)) for t in T5]); lathe('EM_a', [(.001, 0), (.13, 0), (.175, .26), (.19, .26), (.19, .285), (.165, .285), (.125, .02), (.001, .02)], M_mrh, EMB, seg=32); tube('EM_g', [(.18 * math.cos(a), 0, .27 + .16 * math.sin(a)) for a in [math.pi * k / 10 for k in range(11)]], .010, M_bja, EMB); [sphere('EM_s', (x, y, .30), r_, m, seg=16, parent=EMB) for x, y, r_, m in ((-.07, -.03, .075, M_mrh), (.06, -.05, .07, M_orn), (.0, .07, .08, M_dau), (.08, .06, .06, M_mrh))]; [setattr(cyl('EM_d', (-.03 + i * .025, .02, .28), .012, .26, M_dau, seg=8, parent=EMB), 'rotation_euler', (0, R(-14 + i * 10), 0)) for i in range(4)]; spans(EMB, [(0, S['S02'])])
PPN = empty('PAPAN', (XA, PYY, 0), R1); bake(PPN, 'location', T5, [(XA, PYY, EZ(t)) for t in T5]); rbox('PP_a', (1.12, .66, .07), (0, 0, .045), M_kay, PPN, .015); [tube('PP_t', [(sx * .51, sy * .28, .07), (sx * .51, 0, 1.74), (0, 0, 2.06)], .013, M_tmb, PPN) for sx in (-1, 1) for sy in (-1, 1)]; rbox('PP_pl', (1.10, .06, .06), (0, 0, 1.74), M_kyt, PPN, .012); torus('PP_c', .05, .014, M_bja, PPN, (0, 0, 2.10)); spans(PPN, [(S['S02'], S['S03']), (S['S04'], T_KYK), (S['S05'], T_MOT)])
BTU = empty('BATU', (XB, PYY, 0), R1); bake(BTU, 'location', T5, [(XB, PYY, BZ(t)) for t in T5]); rbox('BT_a', (.50, .34, .44), (0, 0, .22), M_bjt, BTU, .035); rbox('BT_b', (.52, .36, .07), (0, 0, .22), M_kun, BTU, .015); torus('BT_c', .075, .018, M_bja, BTU, (0, 0, .52)); popin(BTU, T_GTG, None, .24)
spans(R1, [(0, T_KYK), (S['S05'], T_MOT)]); spans(R2, [(0, T_KYK), (S['S05'], T_MOT), (S['S07'], T_REL)]); RLP = empty('RELP'); box('RLP_a', -1.105, -1.035, .52, .60, 0, 1.75, M_bja, parent=RLP); box('RLP_b', -1.145, -.995, .60, .63, 0, 1.75, M_bjt, parent=RLP); spans(RLP, [(S['S07'], T_REL)])
LOK_A = [o for o in bpy.data.objects if o not in N0]
# ================================================================ lokasi B: jungkat-jungkit di taman
N0 = set(bpy.data.objects); OB = 400
box('B_gr', OB - 60, OB + 60, -20, 90, -.3, 0, M_grs); rbox('B_ps', (4.2, 2.2, .05), (OB, .6, .02), new_mat('pasir', (.92, .78, .52), .95), None, .02); prism('B_kk', [(OB - .28, 0), (OB + .28, 0), (OB + .06, .52), (OB - .06, .52)], .4, .8, M_mrh); JK = empty('JKT', (OB, .6, .54)); rbox('B_pp', (2.9, .30, .07), (0, 0, 0), M_kun, JK, .02); [rbox('B_pg', (.04, .34, .20), (s_ * .74, 0, .14), M_bir, JK, .012) for s_ in (-1, 1)]
JA = lambda t: R(13) * math.sin((t - T_KYK) * 4.6 - .9); JT = [t for t in FT if T_KYK - .1 <= t <= S['S05'] + .1]; bake(JK, 'rotation_euler', JT, [(0, JA(t), 0) for t in JT])
rbox('B_g', (9, 4, 12), (OB + 1, 18, 6), M_tbk, None, .1); [rbox('B_gj', (1.0, .1, 1.1), (OB - 2 + i * 2, 15.95, 1.8 + j * 2.5), M_gls, None, .02) for i in range(4) for j in range(4)]
for f, x, y, r_, s in (('CommonTree_1', -3.6, 6.5, 1, 1.0), ('CommonTree_3', 4.0, 7, .3, 1.0), ('Bush_Common_Flowers', -1.9, 3.4, 1, 1.0), ('Bush_Common', 1.8, 3.6, 2, 1.0), ('Bush_Common_Flowers', 3.0, 3.1, 0, .9)): nat(f, (OB + x, y, 0), r_, s)
[awan(OB + x, y, z, s, 'AWB') for x, y, z, s in ((-6, 30, 13, 2.4), (6, 34, 17, 3))]; LOK_B = [o for o in bpy.data.objects if o not in N0]
# ================================================================ lokasi C: pameran New York 1854
N0 = set(bpy.data.objects); OC = 800
box('C_lt', OC - 12, OC + 12, -8, 12, -.3, 0, M_mrm); box('C_bk', OC - 12, OC + 12, 7, 7.3, 0, 9, tex_mat('dd_hall', (.86, .74, .55), (.78, .65, .46), .9, 2, .1)); [prism('C_tr', [(OC + x - .9, 1.0), (OC + x + .9, 1.0), (OC + x + 1.1, 8.0), (OC + x - 1.1, 8.0)], 6.6, 6.8, M_tir) for x in (-4.4, 4.4)]
[(cyl('C_kl', (OC + x, 5.9, 0), .26, 7.2, M_pth, seg=28), rbox('C_kb', (.8, .8, .3), (OC + x, 5.9, .15), M_kbn, None, .03)) for x in (-2.7, 2.7, -6.2, 6.2)]
for x in (-1.9, 0, 1.9): q = cyl('C_jd', (OC + x, 6.98, 2.6), .001, .001, M_gls); rbox('C_jk', (1.2, .06, 3.2), (OC + x, 6.95, 3.6), M_lam if 0 else new_mat('jendela_hall', (.65, .85, 1.0), .3, emit=.7), None, .3); [rbox('C_jr', (.06, .08, 3.2), (OC + x + d, 6.92, 3.6), M_kyt, None, .01) for d in (-.6, 0, .6)]
def ZO(t): return 1.55 if t < T_TL20 + .22 else 1.55 - .16 * sm((t - T_TL20 - .22) / .12) + .025 * math.sin((t - T_TL20 - .34) * 26) * math.exp(-(t - T_TL20 - .34) * 6) * (t > T_TL20 + .34)
for s_ in (-1, 1):                                                        # tiang bergerigi
    rbox('C_tg', (.20, .22, 5.2), (OC + s_ * 1.05, .9, 2.6), M_kyt, None, .02)
    for i in range(24): prism('C_gg', [(OC + s_ * .95, .30 + i * .20), (OC + s_ * .86, .30 + i * .20), (OC + s_ * .95, .46 + i * .20)], .82, .98, M_bjt)
rbox('C_ba', (2.5, .70, .26), (OC, 1.0, 5.25), M_kyt, None, .02); PO = empty('C_PO', (OC, .9, 0)); bake(PO, 'location', [t for t in FT if S['S19'] - .1 <= t <= S['S21'] + .1], [(OC, .9, ZO(t)) for t in FT if S['S19'] - .1 <= t <= S['S21'] + .1]); rbox('C_pp', (1.66, 1.1, .12), (0, 0, -.06), M_kay, PO, .02); [rbox('C_pt', (.09, .09, 2.1), (s_ * .76, .3, 1.05), M_kay, PO, .01) for s_ in (-1, 1)]; rbox('C_pa', (1.66, .12, .12), (0, .3, 2.1), M_kay, PO, .01); [cylY('C_cc', (s_ * .80, .0, -.06), .05, .3, M_bja, PO) for s_ in (-1, 1)]; [rbox('C_cp', (.14, .10, .06), (s_ * .85, 0, .03), M_mrh, PO, .01) for s_ in (-1, 1)]
[rbox('C_bx', (.50, .56, .90), (-.52, -.05, .45), M_kyt, PO, .02) for _ in (0, )]; TOA = cyl('C_ta', (OC, 1.08, 5.14), .026, 1.0, M_tmb, seg=12, down=True); TOA.scale = (1, 1, 5.14 - 3.66); key(TOA, 'scale', 0, (1, 1, 5.14 - 3.66), ip='CONSTANT'); key(TOA, 'scale', T_TL20 + .2, (1, 1, 1.26), ip='CONSTANT'); rbox('C_kt', (.12, .14, .08), (0, .20, 2.12), M_bjt, PO, .015); TOB = cyl('C_tb', (0, .18, 2.12), .026, .12, M_tmb, seg=12, parent=PO)
[(lathe('C_lm', [(.001, 0), (.14, .05), (.17, .22), (.09, .34), (.001, .36)], M_lam, None, (OC + x, 3.6, 4.2), 24), tube('C_lt2', [(OC + x, 3.6, 4.55), (OC + x, 3.6, 8.5)], .012, M_bjt)) for x in (-2.0, 2.0)]
random.seed(12)
for i, (x, y) in enumerate(((-1.35, -1.15), (-.72, -1.45), (.62, -1.40), (1.28, -1.10), (-1.9, -.7), (1.9, -.65), (-.05, -1.75))):    # penonton, dilihat dari belakang
    g = empty('C_pn', (OC + x, y, 0)); mr = (new_mat('rb1', (.30, .17, .08), .7), M_hit, new_mat('rb2', (.55, .36, .16), .7))[i % 3]; mb = (M_bjt, M_ung, M_kyt, M_tos, M_mrh, M_bjt, M_ink2)[i]; lathe('PN_b', [(.001, 0), (.24, 0), (.22, .4), (.20, .72), (.13, .86), (.001, .90)], mb, g, seg=28); sphere('PN_k', (0, 0, 1.05), .22, new_mat('klt%d' % i, (.86, .62, .48), .5), seg=28, parent=g); sphere('PN_r', (0, -.03, 1.09), .225, mr, seg=28, parent=g)
    if i % 2 == 0: cyl('PN_t', (0, 0, 1.22), .15, .26, M_hit, seg=28, parent=g); cyl('PN_t2', (0, 0, 1.21), .25, .025, M_hit, seg=28, parent=g)
    else: sphere('PN_s', (0, -.05, 1.30), .10, mr, seg=18, parent=g)
    mv(g, 'location', [(S['S19'] + k * .3 + i * .05, (OC + x, y, .035 * (k % 2))) for k in range(30)])
LOK_C = [o for o in bpy.data.objects if o not in N0]
# ================================================================ tokoh
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
exec(compile(open(HERE + '/anim_kit.py', encoding='utf8').read(), 'anim_kit.py', 'exec'))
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
DDK = [(T_KYK, S['S05']), (T_TGG, S['S22']), (S['S24'], END)]
for o in list(EM.J['pelvis'].children):
    if o.name.startswith(('EM_ds', 'EM_dl', 'EM_f')): kecuali(o, DDK)
RDK = empty('ROKD', (0, 0, 0), EM.J['pelvis']); q = rbox('RD_a', (.43, .50, .19), (0, -.115, .005), M_das, RDK, .085); spans(RDK, DDK)
[sphere('RD_f', (x, y, .098), .019, M_pth if i % 2 else M_kun, sz=.5, seg=10, parent=RDK) for i, (x, y) in enumerate(((-.12, -.22), (.02, -.27), (.13, -.20), (-.05, -.18), (.09, -.30), (-.14, -.31)))]; [sphere('RD_f', (s_ * .214, y, z), .019, M_pth if s_ > 0 else M_kun, sx=.5, seg=10, parent=RDK) for s_ in (-1, 1) for y, z in ((-.25, .03), (-.12, -.02))]
KRJ = empty('KERANJANG'); lathe('KJ_a', [(.001, 0), (.11, 0), (.15, .16), (.16, .16), (.16, .18), (.14, .18), (.10, .02), (.001, .02)], M_kay, KRJ, seg=28); tube('KJ_g', [(.145 * math.cos(a), 0, .17 + .20 * math.sin(a)) for a in [math.pi * k / 10 for k in range(11)]], .012, M_kyt, KRJ); [sphere('KJ_s', (x, y, .19), .058, m, seg=16, parent=KRJ) for x, y, m in ((-.05, -.04, M_mrh), (.05, -.03, M_orn), (0, .05, M_dau))]; [setattr(cyl('KJ_d', (.02 * i - .03, .03, .17), .010, .24, M_dau, seg=8, parent=KRJ), 'rotation_euler', (0, R(-12 + 10 * i), 0)) for i in range(4)]; hold(KRJ, EM.J, 'L', (0, 0, -.42), (0, 0, 0)); KRJ.rotation_mode = 'XYZ'
KPS = empty('KIPAS'); prism('KP_a', [(0, 0)] + [(.17 * math.sin(R(a)), .17 * math.cos(R(a))) for a in range(-60, 61, 12)], -.006, .006, M_kun, KPS); cyl('KP_b', (0, 0, -.10), .011, .12, M_kay, seg=10, parent=KPS); hold(KPS, EM.J, 'R', (0, -.02, -.05), (180, 0, 0)); spans(KPS, [(T_TGG, S['S22']), (S['S24'], END)])
# Otis: jas hitam, topi tinggi, jenggot
OT = Tokoh(2, (.06, .07, .10), (.16, .15, .17), (.03, .03, .03)); hO = OT.J['head']; M_jgt = new_mat('jenggot', (.16, .09, .05), .8); cyl('OT_t', (0, .02, .17), .175, .30, M_hit, seg=36, r2=.19, parent=hO); cyl('OT_t2', (0, .02, .165), .29, .028, M_hit, seg=36, parent=hO); cyl('OT_t3', (0, .02, .20), .181, .05, M_mrh, seg=36, r2=.183, parent=hO); [sphere('OT_j', (s_ * x, y, z), r_, M_jgt, sy=.55, seg=18, parent=hO) for s_ in (-1, 1) for x, y, z, r_ in ((.20, -.10, -.09, .055), (.17, -.155, -.145, .058), (.10, -.185, -.195, .060), (.03, -.20, -.215, .062))]; [setattr(bpy.data.materials['kulit.002'].node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (.88, .62, .48, 1))]
sO = OT.J['spine']; prism('OT_k', [(-.045, .30), (.045, .30), (0, .05)], -.158, -.150, M_pth, sO); [rbox('OT_d', (.055, .03, .05), (s_ * .032, -.150, .285), M_mrh, sO, .012) for s_ in (-1, 1)]
KPK = empty('KAPAK'); cyl('KP_g', (0, 0, -.34), .015, .46, M_kay, seg=12, parent=KPK); prism('KP_m', [(-.02, -.30), (.05, -.30), (.13, -.36), (.13, -.18), (.05, -.24), (-.02, -.24)], -.014, .014, M_bjt, KPK); hold(KPK, OT.J, 'R', (0, -.01, -.04), (-80, 0, 0)); spans(KPK, [(S['S19'], S['S21'])]); [key(KPK, 'rotation_euler', t, (R(a), 0, R(b)), ip='CONSTANT') for t, a, b in ((0, -80, 0), (T_MTG, 0, 62), (T_BR2, -80, 0))]
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')) and o.name.endswith(('.001', '.002')) and len(o.name.split('.')) == 2: o.hide_render = True
    if o.name in ('W_hair.002',): o.hide_render = False
AWAY = (0, -60)
POS.update({
 'tarikA': dict(shL=(-148, -8, 0), shR=(-126, 8, 0), elL=(-18, 0, 0), elR=(-24, 0, 0), spine=(-2, 0, 0), hipL=(-8, 0, 0), knL=(10, 0, 0)), 'tarikB': dict(shL=(-86, -8, 0), shR=(-70, 8, 0), elL=(-46, 0, 0), elR=(-50, 0, 0), spine=(12, 0, 0), hipL=(-30, 0, 0), hipR=(-30, 0, 0), knL=(54, 0, 0), knR=(54, 0, 0), pz=-.05),
 'gelantA': dict(shL=(-104, 4, 0), shR=(-80, 14, 0), elL=(-22, 0, 0), elR=(-44, 0, 0), hipL=(-40, 0, 0), knL=(50, 0, 0), hipR=(18, 0, 0), knR=(20, 0, 0), spine=(0, 5, 0)), 'gelantB': dict(shL=(-104, 4, 0), shR=(-80, 14, 0), elL=(-22, 0, 0), elR=(-44, 0, 0), hipR=(-40, 0, 0), knR=(50, 0, 0), hipL=(18, 0, 0), knL=(20, 0, 0), spine=(0, -5, 0)),
 'bawaan': dict(shL=(4, 22, 0), elL=(-10, 0, 0), shR=(8, -38, 0), elR=(-10, 88, 0)), 'curiga': dict(shL=(4, 22, 0), elL=(-10, 0, 0), shR=(-58, 24, 0), elR=(-104, 0, -20), spine=(4, 0, 0), neck=(4, 10, 0)), 'colek': dict(shR=(-84, 10, 0), elR=(-8, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(3, 0, 0)),
 'oleng1': dict(shL=(-30, 86, 0), shR=(-50, -96, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), spine=(0, 13, 0), neck=(0, -9, 0), hipL=(0, 14, 0), hipR=(0, -6, 0)), 'oleng2': dict(shL=(-50, 96, 0), shR=(-30, -86, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), spine=(0, -13, 0), neck=(0, 9, 0), hipL=(0, 6, 0), hipR=(0, -14, 0)),
 'pegangrel': dict(shL=(-70, 20, 0), shR=(-92, -20, 0), elL=(-40, 0, 0), elR=(-40, 0, 0), spine=(4, 0, 0)), 'teriak': dict(shL=(-126, 24, 0), shR=(-126, -24, 0), elL=(-86, 0, 0), elR=(-86, 0, 0), spine=(-6, 0, 0), neck=(-6, 0, 0)), 'tenang': dict(shL=(-66, 14, 0), shR=(-66, -14, 0), elL=(-32, 0, 0), elR=(-32, 0, 0), spine=(2, 0, 0)), 'peluk': dict(shL=(-70, 24, 0), shR=(-70, -24, 0), elL=(-60, 0, -60), elR=(-60, 0, 60), spine=(4, 0, 0)),
 'melayang': dict(shL=(-30, 150, 0), shR=(-30, -150, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), hipL=(-30, 14, 0), hipR=(-14, -14, 0), knL=(50, 0, 0), knR=(34, 0, 0), spine=(-6, 0, 0)), 'melayang2': dict(shL=(-50, 132, 0), shR=(-10, -160, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), hipL=(-14, 14, 0), hipR=(-34, -14, 0), knL=(30, 0, 0), knR=(56, 0, 0), spine=(-6, 0, 0)),
 'duduk': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(82, 0, 0), knR=(82, 0, 0), spine=(-2, 0, 0)), 'lesehan': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(-6, 0, 0), pz=-.375), 'kipasA': dict(shL=(-20, 14, 0), elL=(-40, 0, 0), shR=(-34, -52, 0), elR=(-112, 0, 10), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(-6, 0, 0), pz=-.375), 'kipasB': dict(shL=(-20, 14, 0), elL=(-40, 0, 0), shR=(-34, -38, 0), elR=(-112, 0, -26), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(-6, 0, 0), pz=-.375),
 'cungkil': dict(shL=(-86, 24, 0), shR=(-86, -24, 0), elL=(-20, 0, -30), elR=(-20, 0, 30), spine=(10, 0, 0), hipL=(-24, 0, 0), knL=(24, 0, 0), hipR=(16, 0, 0), knR=(10, 0, 0), pz=-.01), 'pencet': dict(shR=(24, -119, 0), elR=(0, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), neck=(0, 4, 0)), 'pencet0': dict(shR=(0, -70, 0), elR=(-50, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0)),
 'naikA': dict(shL=(4, 22, 0), elL=(-10, 0, 0), shR=(-40, -10, 0), elR=(-40, 0, 0), hipL=(-40, 0, 0), knL=(46, 0, 0), hipR=(6, 0, 0), spine=(12, 0, 0)), 'naikB': dict(shL=(4, 22, 0), elL=(-10, 0, 0), shR=(10, -10, 0), elR=(-40, 0, 0), hipR=(-40, 0, 0), knR=(46, 0, 0), hipL=(6, 0, 0), spine=(12, 0, 0)),
 'angkatkapak': dict(shR=(-30, -140, 0), elR=(-30, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(-3, 0, 0)), 'kapakA': dict(shR=(-58, -142, 0), elR=(-14, 0, 0), shL=(-20, 40, 0), elL=(-30, 0, 0), spine=(0, 0, 0)), 'kapakB': dict(shR=(17, -148.6, 0), elR=(0, 0, 0), shL=(-20, 40, 0), elL=(-30, 0, 0), spine=(0, 0, 0)), 'pamerO': dict(shL=(-20, 100, 0), shR=(-20, -100, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), spine=(-6, 0, 0)), 'satujari': dict(shR=(-120, -24, 0), elR=(-52, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), neck=(0, 5, 0)),
})
def genggam(root, head, tL, tR, dasar):
    P_ = dict(dasar); rnd = random.Random(3); sp_ = tuple(R(v) for v in P_.get('spine', (0, 0, 0))); B_ = Matrix.Translation((root[0], root[1], root[2] + .47 + P_.get('pz', 0) + .03)) @ Matrix.Rotation(R(head), 4, 'Z') @ Euler(sp_).to_matrix().to_4x4()
    for k, s_, tg in (('L', -1, Vector(tL)), ('R', 1, Vector(tR))):
        S0 = B_ @ Matrix.Translation((s_ * .165, 0, .30))
        def gal(q): M_ = S0 @ Euler((R(q[0]), R(q[1]), 0)).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -.16)) @ Euler((R(q[2]), 0, 0)).to_matrix().to_4x4(); return (M_ @ Vector((0, -.01, -.19)) - tg).length + .00012 * abs(q[1]) + (1 if q[2] > 0 or q[2] < -135 or abs(q[1]) > 75 else 0)
        best = [-70, s_ * 10, -40]; e = gal(best); st = 40
        for i in range(2600):
            c = [v + rnd.gauss(0, st) for v in best]; g_ = gal(c)
            if g_ < e: best, e = c, g_
            if i % 260 == 259: st *= .55
        P_['sh' + k] = (best[0], best[1], 0); P_['el' + k] = (best[2], 0, 0); print('genggam', k, 'sisa', round(e, 3))
    return P_
WR = (.945, .905); WH = -52
def tali2(z): return (XB, PYY, z)
POS['tarikA'] = genggam((*WR, 0), WH, tali2(.72), tali2(.86), dict(hipL=(-8, 0, 0), knL=(10, 0, 0), spine=(-2, 0, 0))); POS['tarikB'] = genggam((*WR, 0), WH, tali2(.52), tali2(.65), dict(spine=(9, 0, 0), hipL=(-30, 0, 0), hipR=(-30, 0, 0), knL=(54, 0, 0), knR=(54, 0, 0), pz=-.05))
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
WR2 = (.905, .876); WH2 = -52
POS['tarikC'] = genggam2((*WR2, 0), WH2, tali2(.72), tali2(.83), dict(hipL=(-8, 0, 0), knL=(10, 0, 0), spine=(-7, 0, 0), neck=(-3, 0, 0))); POS['tarikD'] = genggam2((*WR2, 0), WH2, tali2(.60), tali2(.71), dict(spine=(-11, 0, 0), neck=(1, 0, 0), hipL=(-26, 0, 0), hipR=(-26, 0, 0), knL=(46, 0, 0), knR=(46, 0, 0), pz=-.045))
for n_, l_ in (('gelantA', dict(hipL=(-40, 0, 0), knL=(50, 0, 0), hipR=(18, 0, 0), knR=(20, 0, 0))), ('gelantB', dict(hipR=(-40, 0, 0), knR=(50, 0, 0), hipL=(18, 0, 0), knL=(20, 0, 0)))): POS[n_] = dict({k: v for k, v in POS['tarikA'].items() if k[:2] in ('sh', 'el')}, **l_)
def bolak(f, a, b, p, q, d=.3):
    t = a; k = 0
    while t < b: f(t, p if k % 2 == 0 else q); t += d; k += 1
ZL = .016; ZC = .016
# --- S01
EM.cut(0, 'diri', AWAY); OT.cut(0, 'diri', AWAY)
cut(0, 'tarikC', WR2, WH2, 0); eye(0, 'buka'); bolak(raw, 0, T_KTR - .1, 'tarikC', 'tarikD', .42); _lp[0] = 'tarikC'
cut(T_K2, 'tarikD', WR2, WH2, 0); eye(T_K2, 'senang'); go(W('S01', 'udah'), 'tarikC', .5)
# --- S02
cut(S['S02'], 'pinggang', (.88, 1.02), -20, 0); eye(S['S02'], 'buka'); go(W('S02', 'ikut'), 'kaget', .2); eye(W('S02', 'ikut'), 'kaget'); EM.cut(S['S02'], 'bawaan', (XA, PYY), 10, .085); EM.muka(S['S02'], 'senang', 'lebar'); EM.go(W('S02', 'minta'), dict(POS['dadah1'], shL=(4, 22, 0)), .25)
cut(T_TGN, 'gelantA', WR, WH, .34); eye(T_TGN, 'kaget'); bolak(raw, T_TGN, S['S03'] - .1, 'gelantA', 'gelantB', .24); _lp[0] = 'gelantA'; mouth(T_TGN, S['S03'], 'o'); EM.cut(T_TGN, 'bawaan', (XA, PYY), 18, .085); EM.muka(T_TGN, 'kiri', 'o'); EM.head([(T_TGN, (0, 0, 0)), (T_TGN + .3, (-4, 0, 16)), (S['S03'] - .1, (-4, 0, 16))]); EM.head([(S['S03'], (0, 0, 0))])
# --- S03
EM.cut(S['S03'], 'diri', AWAY); cut(S['S03'], 'heran', (-.10, .70), 0, 0); eye(S['S03'], 'buka'); go(W('S03', 'ujung'), 'tunjuk', .22); cut(T_GTG, 'dorongB', (-.02, .78), 52, 0); eye(T_GTG, 'senang'); go(W('S03', 'pemberat'), 'pinggang', .22)
# --- S04
cut(S['S04'], 'liatatas', (1.10, 1.45), -20, 0); eye(S['S04'], 'senang'); EM.cut(S['S04'], 'bawaan', (XA, PYY), 8, .085); EM.muka(S['S04'], 'senang', 'lebar'); EM.go(S['S04'] + .3, dict(POS['sorak'], shL=(4, 22, 0)), .3)
cut(T_KYK, 'duduk', (OB - 1.14, .60), 78, .15); eye(T_KYK, 'senang'); key(J['root'], 'rotation_euler', T_KYK, (0, 0, R(60)), ip='CONSTANT'); EM.cut(T_KYK, 'duduk', (OB + 1.14, .60), -60, .15); EM.muka(T_KYK, 'senang', 'lebar')
# --- S05
cut(S['S05'], 'colek', (1.14, 1.06), -40, 0); eye(S['S05'], 'buka'); eye(W('S05', 'enteng'), 'senang'); EM.cut(S['S05'], 'bawaan', (XA, PYY), 8, .085); EM.muka(S['S05'], 'senang', 'senyum')
cut(T_MOT, 'jempol' if 'jempol' in POS else 'satujari', (-1.05, 1.35), 24, ZM + ZL); eye(T_MOT, 'senang'); EM.cut(T_MOT, 'diri', AWAY)
# --- S06
cut(S['S06'], 'oleng1', (XC - .33, .75), 0, ZC); EM.cut(S['S06'], 'oleng2', (XC + .34, .85), 0, ZC); eye(S['S06'], 'kaget'); EM.muka(S['S06'], 'kaget', 'o'); bolak(raw, S['S06'] + .1, S['S07'] - .15, 'oleng1', 'oleng2', .45); _lp[0] = 'oleng1'; bolak(EM.raw, S['S06'] + .1, S['S07'] - .15, 'oleng1', 'oleng2', .45); EM.l = 'oleng1'; mouth(T_GYG, S['S07'], 'o'); eye(T_NBK + .2, 'kaget'); EM.muka(T_NBK + .2, 'kaget', 'o')
# --- S07
EM.cut(S['S07'], 'diri', AWAY); cut(S['S07'], 'pegangrel', (-.66, .92), -38, 0); eye(S['S07'], 'buka'); go(W('S07', 'kamu') + .1, 'sorak', .25); cut(T_REL, 'diri', AWAY)
cut(T_KRI, 'pinggang', (XC - .30, .75), 0, ZC); eye(T_KRI, 'senang'); EM.cut(T_KRI, 'bawaan', (XC + .32, .80), 0, ZC); EM.muka(T_KRI, 'senang', 'senyum')
# --- S08
EM.cut(S['S08'], 'diri', AWAY); cut(S['S08'], 'liatatas', (-.72, 1.10), -10, ZM + ZL); eye(S['S08'], 'kiri'); cut(T_MTR, 'diri', AWAY); cut(T_ING, 'satujari', (-.74, .55), -8, ZM + ZL); eye(T_ING, 'senang')
# --- S09
cut(S['S09'], 'pinggang', (XC - .32, .72), 6, ZC); eye(S['S09'], 'buka'); EM.cut(S['S09'], 'bawaan', (XC + .32, .78), -6, ZC); EM.muka(S['S09'], 'senang', 'senyum'); go(T_MTI + .05, 'kaget', .16); mouth(T_MTI, T_TRK, 'o'); eye(T_MTI + .05, 'kaget'); EM.go(T_MTI + .05, 'kaget', .16); EM.muka(T_MTI + .05, 'kaget', 'o')
cut(T_TRK, 'heran', (XC - .36, .80), 14, ZC); eye(T_TRK, 'kaget'); EM.cut(T_TRK, 'teriak', (XC + .20, .62), -4, ZC); EM.muka(T_TRK, 'kaget', 'o'); mouth(T_TRK, S['S10'], 'o'); bolak(EM.raw, T_TRK + .1, S['S10'] - .1, 'teriak', dict(POS['teriak'], spine=(-2, 5, 0), neck=(-6, -6, 0)), .14); EM.l = 'teriak'
# --- S10, S11
cut(S['S10'], 'tenang', (XC - .20, .60), 6, ZC); eye(S['S10'], 'senang'); eye(S['S10'] + .6, 'buka'); EM.cut(S['S10'], 'curiga', (XC + .36, .85), -12, ZC); EM.muka(S['S10'], 'kiri', 'datar'); cut(T_REM, 'diri', AWAY); EM.cut(T_REM, 'diri', AWAY)
# --- S12
EM.cut(S['S12'], 'curiga', (XC + .20, .60), -6, ZC); EM.muka(S['S12'], 'kiri', 'datar'); cut(S['S12'], 'pinggang', (XC - .38, .85), 16, ZC); eye(S['S12'], 'kiri'); EM.cut(T_KAL, dict(POS['curiga'], neck=(-14, 0, 0)), (XC + .20, .62), -4, ZC); EM.muka(T_KAL, 'kaget', 'datar'); EM.go(W('S12', 'putus') - .1, dict(POS['satujari'], neck=(-14, 0, 0)), .2)
MUTE.append((T_KAL, S['S13'], 'datar')); t = T_KAL; k = 0
while t < E['S12']: TK['face_set'](EM.F, 'mulut', t, ('mulut_buka', 'mulut_datar', 'mulut_o', 'mulut_datar')[k % 4]); t += .11; k += 1
TK['face_set'](EM.F, 'mulut', E['S12'], 'mulut_datar')
# --- S13
EM.cut(S['S13'], 'diri', AWAY); cut(S['S13'], 'satujari', (XC - .05, .60), 0, ZC); eye(S['S13'], 'buka'); cut(T_TL3, 'diri', AWAY); cut(T_YLN, 'pinggang', (XC - .32, .70), 0, ZC); eye(T_YLN, 'senang'); EM.cut(T_YLN, 'bawaan', (XC + .32, .78), 0, ZC); EM.muka(T_YLN, 'buka', 'senyum')
# --- S14
cut(S['S14'], 'curiga', (XC - .28, .66), 6, ZC); eye(S['S14'], 'kaget'); go(W('S14', 'gimana'), 'heran', .2); EM.cut(S['S14'], 'teriak', (XC + .32, .78), -8, ZC); EM.muka(S['S14'], 'kaget', 'o'); cut(T_SMP, 'diri', AWAY); EM.cut(T_SMP, 'diri', AWAY)
# --- S15
cut(T_MRS, 'melayang', (XC - .33, .72), 0, ZC + .10); eye(T_MRS, 'kaget'); mouth(T_MRS, S['S16'], 'o'); EM.cut(T_MRS, 'melayang2', (XC + .33, .82), 0, ZC + .12); EM.muka(T_MRS, 'kaget', 'o'); bolak(raw, T_MRS + .1, S['S16'] - .1, 'melayang', 'melayang2', .22); _lp[0] = 'melayang'; bolak(EM.raw, T_MRS + .1, S['S16'] - .1, 'melayang2', 'melayang', .22); EM.l = 'melayang'
cut(S['S16'], 'diri', AWAY); EM.cut(S['S16'], 'diri', AWAY)
# --- S18
cut(T_KRK, 'melayang', (XC - .30, .72), 0, ZC); eye(T_KRK, 'kaget'); go(T_KRK + .3, 'peluk', .2); EM.cut(T_KRK, 'melayang2', (XC + .32, .80), 0, ZC); EM.muka(T_KRK, 'kaget', 'o'); EM.go(T_KRK + .3, 'peluk', .2); cut(T_BRH, 'peluk', (XC - .31, .66), 14, ZC); eye(T_BRH, 'merem'); EM.cut(T_BRH, 'peluk', (XC + .32, .72), -14, ZC); EM.muka(T_BRH, 'merem', 'datar'); eye(W('S18', 'berhenti') + .1, 'kaget'); go(W('S18', 'berhenti') + .1, 'pinggang', .24); EM.muka(W('S18', 'berhenti') + .2, 'buka', 'senyum'); cut(T_NMA, 'diri', AWAY); EM.cut(T_NMA, 'diri', AWAY)
# --- S19, S20 Otis
OT.cut(S['S19'], 'angkatkapak', (OC + .20, .62), 0, 1.55); OT.muka(S['S19'], 'buka', 'senyum'); OT.cut(T_OTS, 'pamerO', (OC + .20, .62), 0, 1.55); OT.muka(T_OTS, 'senang', 'lebar'); OT.go(W('S19', 'rem'), 'angkatkapak', .25)
OT.cut(S['S20'], 'pinggang', (OC + .20, .62), 0, 1.55); OT.muka(S['S20'], 'buka', 'senyum'); OT.go(W('S20', 'terus'), 'angkatkapak', .3); OT.cut(T_MTG, 'kapakA', (OC - .50, .88), 0, 2.452); OT.muka(T_MTG, 'buka', 'datar'); OT.go(T_TL20, 'kapakB', .20); OT.muka(T_TL20 + .15, 'kaget', 'o'); OT.cut(T_BR2, 'pamerO', (OC + .20, .62), 0, 1.55); OT.muka(T_BR2, 'senang', 'lebar'); bolak(OT.raw, T_BR2 + .3, S['S21'] - .1, 'pamerO', 'sorak', .35); OT.cut(S['S21'], 'diri', AWAY)
# --- S21
cut(S['S21'], 'heran', (XC - .30, .70), 6, ZC); eye(S['S21'], 'kiri'); EM.cut(S['S21'], 'curiga', (XC + .32, .78), -8, ZC); EM.muka(S['S21'], 'buka', 'datar')
EM.cut(T_JGN, 'curiga', (XC + .46, .92), -34, ZC); EM.muka(T_JGN, 'kaget', 'o'); cut(T_JGN, 'cungkil', (XC - .14, 1.20), 172, ZC); bolak(raw, T_JGN + .1, T_PCT - .1, 'cungkil', dict(POS['cungkil'], spine=(4, 4, 0)), .2); _lp[0] = 'cungkil'
SLX = empty('SILANG', (-.06, .72, 1.50), KBD); [setattr(rbox('SLG', (.80, .05, .13), (0, .01 * a / 45, 0), M_mrh, SLX, .02), 'rotation_euler', (0, R(a), 0)) for a in (45, -45)]; popin(SLX, W('S21', 'maksa', 1, .02), T_PCT, .22)
cut(T_PCT, 'pencet0', (-.10, 1.36), 0, ZC); eye(T_PCT, 'senang'); go(T_PCT + .12, 'pencet', .28); EM.cut(T_PCT, 'diri', AWAY)
cut(T_TGG, 'lesehan', (XC - .30, .80), 8, ZC); eye(T_TGG, 'senang'); EM.cut(T_TGG, 'kipasA', (XC + .32, .82), -8, ZC); EM.muka(T_TGG, 'senang', 'senyum'); bolak(EM.raw, T_TGG + .1, S['S22'] - .15, 'kipasA', 'kipasB', .18); EM.l = 'kipasA'
# --- S22
cut(S['S22'], 'jelasin', (XC - .30, .70), 8, ZC); eye(S['S22'], 'senang'); EM.cut(S['S22'], 'bawaan', (XC + .26, .62), 0, ZC); EM.muka(S['S22'], 'senang', 'senyum'); EM.head([(S['S22'] + k * .17, ((14 if k % 2 else -4), 0, 0)) for k in range(6)] + [(T_TR22 - .02, (0, 0, 0))])
EM.cut(T_TR22, 'naikA', (-4.50, .84), 38, .0); EM.muka(T_TR22, 'senang', 'lebar'); cut(T_TR22, 'diri', AWAY)
def tangga(t0, n0, n1, d):
    for i in range(n0, n1): t = t0 + (i - n0) * d; key(EM.J['root'], 'location', t, (-4.73 + i * .22, .84, i * .26), ip='SINE' if i < n1 - 1 else 'CONSTANT'); EM.raw(t, 'naikA' if i % 2 else 'naikB')
tangga(T_TR22, 1, 9, .27); EM.l = 'naikA'
cut(W('S22', 'dia'), 'heran', (-2.10, .62), 0, ZL) if 0 else None
# --- S23, S24
cut(S['S23'], 'sorak', (XC, .62), 0, ZC); eye(S['S23'], 'senang'); EM.cut(S['S23'], 'naikA', (-4.0, .84), 38, .78); EM.muka(S['S23'], 'merem', 'o'); tangga(T_UDH - .05, 4, 9, .30); EM.l = 'naikA'; bolak(raw, S['S23'] + .3, S['S24'] - .1, 'dadah1', 'dadah2', .28); _lp[0] = 'dadah1'
EM.cut(S['S24'], 'kipasA', (XC + .36, .74), -10, ZC); EM.muka(S['S24'], 'merem', 'o'); bolak(EM.raw, S['S24'] + .1, DUR, 'kipasA', 'kipasB', .18); cut(S['S24'], 'jelasin', (XC - .24, .56), 0, ZC); eye(S['S24'], 'buka'); go(W('S24', 'berapa'), 'heran', .22); t = W('S24', 'tulis'); go(t, 'dadah1', .22); eye(t, 'senang'); bolak(raw, t + .3, DUR, 'dadah2', 'dadah1', .28); EM.muka(t, 'senang', 'lebar')
KJ_ON = [(S['S02'], T_KYK), (S['S05'], T_MOT), (T_KRI, T_MTI), (S['S12'], T_KAL), (T_YLN, S['S14']), (S['S22'], S['S24'])]; spans(KRJ, KJ_ON)
# ikut kabin / papan / jungkat-jungkit
def ikut(t, siapa):
    if t < S['S02']: return 0, 0, 0
    if siapa == 'E' and (t < S['S03'] or S['S04'] <= t < T_KYK or S['S05'] <= t < T_MOT): return 0, EZ(t), 0
    if T_KYK <= t < S['S05']: s_ = -1 if siapa == 'W' else 1; a = JA(t); return 0, -s_ * 1.14 * math.sin(a), 0
    in_ = [(S['S06'], S['S07']), (T_KRI, S['S08']), (S['S09'], T_REM), (S['S12'], T_TL3), (T_YLN, T_SMP), (T_MRS, S['S16']), (T_KRK, T_NMA), (S['S21'], S['S22'])] + ([(S['S22'], T_TR22), (S['S24'], END), (S['S23'], S['S24'])] if siapa == 'W' else [(S['S22'], T_TR22), (S['S24'], END)])
    if any(a <= t + 1e-6 < b for a, b in in_): return CXf(t), CZf(t), CRf(t)
    return 0, 0, 0
for r_, n_ in ((J['root'], 'W'), (EM.J['root'], 'E')): V_ = [ikut(t, n_) for t in FT]; bake(r_, 'delta_location', FT, [(a, 0, b) for a, b, c in V_]); bake(r_, 'delta_rotation_euler', FT, [(0, c, 0) for a, b, c in V_])
FO = [t for t in FT if S['S19'] - .1 <= t <= S['S21']]; bake(OT.J['root'], 'delta_location', FO, [(0, 0, ZO(t) - 1.55) for t in FO])
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
exec(compile(open(HERE + '/mouth_kit.py', encoding='utf8').read(), 'mouth_kit.py', 'exec'))
# ================================================================ cahaya
exec(compile(open(HERE + '/stage_kit.py', encoding='utf8').read(), 'stage_kit.py', 'exec'))
STAGE['gedung'] = dict(STAGE['siang'], az=24, el=30, se=2.5, fe=26, gr=(.34, .22, .13)); STAGE['taman'] = dict(STAGE['siang'], az=30, el=40, se=2.6, fe=30); STAGE['padam'] = dict(STAGE['malam'], az=24, el=34, se=.75, fe=26, bg=.7, top=(.04, .08, .24), hor=(.10, .18, .38), aw=(.12, .18, .32), gr=(.05, .05, .08)); STAGE['pameran'] = dict(STAGE['emas'], az=26, el=36, se=1.7, fe=34, fc=(1, .92, .80), gr=(.30, .20, .12))
for t, n in ((0, 'gedung'), (T_KYK, 'taman'), (S['S05'], 'gedung'), (T_MTI, 'padam'), (T_REM, 'gedung'), (T_M11, 'padam'), (S['S12'], 'gedung'), (S['S19'], 'pameran'), (S['S21'], 'gedung')): stage(t, n)
apply_stage(); sun_d.angle = R(4)
L1 = pt('LGT_kb', (0, .55, 1.75), 9, [(0, 1), (T_MTI, .10), (S['S12'], 1)], (1, .95, .85), .25); L1.parent = CAR; L2 = pt('LGT_mr', (-.6, -.2, ZM + 1.9), 26, [(0, 1), (T_MTI, .25), (S['S10'], 1), (T_M11, .25), (S['S12'], 1)], (1, .95, .86), .3); L3 = pt('LGT_sh', (.0, -.4, 1.9), 14, [(0, 1)], (1, .95, .88), .3); L4 = pt('LGT_ot', (OC + 1.2, -1.6, 4.2), 70, [(0, 1)], (1, .82, .58), .4)
LOK_A += [L1, L2, L3]; LOK_C.append(L4)
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
def SK(t0, t1, c, g, c2=None, g2=None, fs=None):                          # nempel ke kabin: z relatif lantai kabin
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); n = max(2, int((t1 - t0) * FPS / 3)); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
    for i in range(n + 1): u = i / n; t = t0 + (t1 - F1 - t0) * u; dz = Vector((0, 0, CZf(t if i else t0 + .01))); w_ = sm(u); cam_key(t, (tuple(Vector(c).lerp(Vector(c2), w_) + dz), tuple(Vector(g).lerp(Vector(g2), w_) + dz)), 'CONSTANT' if i == n else 'LINEAR')
cam_d.lens = 32; cam_d.clip_start = .03; cam_d.clip_end = 400
# S01-S05 rig awal
SH(0, T_KTR, (.05, -2.45, 1.15), (.40, .75, .98), (.05, -2.3, 1.22), (.40, .75, 1.05), 8); SH(T_KTR, T_K2, (-.35, -1.5, 3.7), (.10, .72, 4.12), (-.25, -1.3, 3.75), (.12, .72, 4.15), 8); SH(T_K2, S['S02'], (.1, -5.0, 1.7), (.02, .7, 1.75), (.1, -4.7, 1.7), (.02, .7, 1.80))
SH(S['S02'], T_TGN, (.20, -2.55, 1.25), (.24, .75, .98), (.20, -2.40, 1.25), (.24, .75, 1.0), 8); SH(T_TGN, S['S03'], (.25, -3.0, 1.35), (.36, .75, 1.10), (.25, -2.7, 1.35), (.38, .75, 1.12), 8)
SH(S['S03'], T_GTG, (.12, -2.1, 1.2), (.10, .7, 1.02), (.12, -1.95, 1.2), (.12, .7, 1.03), 5.6); SH(T_GTG, S['S04'], (.32, -2.3, 1.15), (.36, .72, .95), (.34, -2.05, 1.12), (.40, .72, .95), 8)
SH(S['S04'], T_PBT + .1, (.0, -5.6, 1.9), (.02, .7, 2.05), (.0, -5.3, 1.9), (.02, .7, 2.1)); SH(T_PBT + .1, T_KYK, (1.6, -3.2, 2.5), (.25, .72, 1.85), (1.5, -3.0, 2.2), (.22, .72, 1.8), 11)
SH(T_KYK, S['S05'], (OB - .3, -4.6, 1.2), (OB, .6, .95), (OB + .2, -4.3, 1.2), (OB, .6, .95), 11)
SH(S['S05'], T_MOT, (.42, -2.3, 1.2), (.42, .8, 1.02), (.42, -2.1, 1.2), (.44, .8, 1.02), 8); SH(T_MOT, S['S06'], (1.5, -2.9, ZM + 1.55), (.18, 1.0, ZM + 1.0), (1.2, -2.6, ZM + 1.5), (.18, 1.0, ZM + 1.02), 11)
# S06, S07
SH(S['S06'], T_NBK, (XC + .1, -4.0, CZf(S['S06'] + .5) + 1.15), (XC + .1, .7, CZf(S['S06'] + .5) + .95), (XC + .1, -3.8, CZf(T_NBK) + 1.15), (XC + .1, .7, CZf(T_NBK) + .95)); SK(T_NBK, S['S07'], (XC - .50, -3.7, 1.15), (XC - .55, .7, .95), (XC - .55, -3.4, 1.15), (XC - .60, .7, .95), 8)
SH(S['S07'], T_REL, (-.62, -2.2, 1.2), (-.66, .8, 1.0), (-.62, -2.0, 1.2), (-.68, .8, 1.02), 5.6); SH(T_REL, T_KRI, (-.2, -6.6, 2.4), (-.18, .7, 3.0), (-.2, -6.6, 3.4), (-.18, .7, 3.9)); SK(T_KRI, S['S08'], (-.22, -3.3, 1.15), (-.22, .7, .92), (-.22, -3.0, 1.15), (-.22, .7, .92), 11)
# S08
SH(S['S08'], T_MTR, (-.75, -2.0, ZM + 1.15), (-1.08, .5, ZM + .88), (-.95, -1.5, ZM + 1.05), (-1.18, .4, ZM + .80), 8); SH(T_MTR, T_ING, (GX + .10, -.75, GZ + .06), (GX + .04, GY, GZ - .03), (GX + .06, -.60, GZ + .04), (GX + .02, GY, GZ - .02), 8); SH(T_ING, S['S09'], (-.98, -1.55, ZM + 1.12), (-1.0, .5, ZM + .94), (-.98, -1.4, ZM + 1.12), (-1.0, .5, ZM + .95), 5.6)
# S09-S12
SK(S['S09'], T_TRK, (XC, -2.75, 1.15), (XC, .7, .93), (XC, -2.6, 1.15), (XC, .7, .93), 8); SK(T_TRK, S['S10'], (XC + .10, -1.75, 1.10), (XC + .12, .65, .98), (XC + .12, -1.45, 1.10), (XC + .14, .65, 1.0), 5.6); SK(S['S10'], T_REM, (XC - .05, -1.95, 1.12), (XC - .02, .65, .98), (XC - .05, -1.8, 1.12), (XC - .02, .65, .98), 5.6)
SH(T_REM, S['S11'], (.55, -1.75, KS[2] + .18), (.40, .30, KS[2] + .05), (.45, -1.55, KS[2] + .14), (.38, .30, KS[2] + .05), 11); SH(S['S11'], T_R11, (.35, -1.35, KS[2] + .35), (.375, .30, KS[2] + .28), (.36, -1.25, KS[2] + .33), (.375, .30, KS[2] + .26), 11); SH(T_R11, S['S12'], (.05, -1.55, KS[2] + .10), (.36, .30, KS[2] + .04), (.12, -1.35, KS[2] + .08), (.37, .30, KS[2] + .03), 11)
SK(S['S12'], T_KAL, (XC + .05, -1.95, 1.12), (XC + .06, .65, .96), (XC + .06, -1.8, 1.12), (XC + .07, .65, .97), 5.6); SK(T_KAL, S['S13'], (XC + .16, -1.55, 1.05), (XC + .17, .62, 1.0), (XC + .16, -1.4, 1.05), (XC + .17, .62, 1.0), 4)
# S13-S15
zc = 6.6; SK(S['S13'], T_TL3, (XC - .02, -1.75, 1.12), (XC - .02, .6, 1.0), (XC - .02, -1.65, 1.12), (XC - .02, .6, 1.0), 4); SH(T_TL3, T_ST, (-1.55, -1.25, zc + 3.15), (-.18, .80, zc + 2.72), (-1.35, -1.05, zc + 3.10), (-.20, .80, zc + 2.72), 11); SH(T_ST, T_YLN, (-1.05, -.55, zc + 3.05), (-.24, .82, zc + 2.78), (-1.0, -.50, zc + 3.0), (-.24, .82, zc + 2.76), 8); SK(T_YLN, S['S14'], (XC - .4, -3.6, 1.7), (XC + .05, .7, 1.55), (XC - .3, -3.4, 1.6), (XC + .05, .7, 1.5), 11)
SK(S['S14'], T_SMP, (XC + .02, -1.95, 1.08), (XC + .02, .65, .98), (XC + .02, -1.8, 1.08), (XC + .02, .65, .98), 5.6); SH(T_SMP, T_MRS, (-1.2, -.70, zc + 2.95), (-.24, .80, zc + 2.72), (-1.1, -.60, zc + 2.95), (-.24, .80, zc + 2.72), 8); SH(T_MRS, S['S16'], (-.2, -5.4, 6.3), (-.18, .7, 6.4), (-.2, -5.4, 5.6), (-.18, .7, 5.4))
# S16-S18
SH(S['S16'], T_DPT, (GX + .42, -1.05, GZ + .12), (GX + .06, GY, GZ - .02), (GX + .30, -.80, GZ + .08), (GX + .03, GY, GZ), 8); SH(T_DPT, T_MKN, (GX + .75, -1.9, ZM - .9), (GX + .16, GY, ZM - .55), (GX + .75, -1.9, ZM - .5), (GX + .14, GY, ZM - .1), 11); SH(T_MKN, S['S17'], (GX + .02, -.62, GZ + .03), (GX, GY, GZ), (GX, -.50, GZ + .02), (GX, GY, GZ), 8)
SH(S['S17'], T_TRS, (GX - .10, -.60, GZ + .14), (GX - .02, GY, GZ + .05), (GX - .06, -.48, GZ + .12), (GX - .02, GY, GZ + .06), 8); SK(T_TRS, S['S18'], (-.55, -1.75, -.35), (-.88, .45, -.28), (-.70, -1.40, -.38), (-.95, .45, -.32), 11)
SK(S['S18'], T_KRK, (-1.02, -.62, -.30), (-1.06, .50, -.30), (-1.03, -.52, -.30), (-1.06, .50, -.30), 11); SK(T_KRK, T_BRH, (-.6, -3.2, .30), (-.42, .6, .42), (-.6, -3.1, .30), (-.40, .6, .42)); SK(T_BRH, T_NMA, (XC, -2.15, 1.12), (XC, .7, .96), (XC, -2.0, 1.12), (XC, .7, .97), 5.6); SK(T_NMA, S['S19'], (-.05, -1.70, -.62), (-.70, .50, -.28), (-.30, -1.35, -.55), (-.88, .50, -.30), 11)
# S19, S20
SH(S['S19'], T_OTS, (OC - .4, -6.0, 1.75), (OC, 1.0, 2.35), (OC - .1, -5.5, 1.8), (OC, 1.0, 2.35)); SH(T_OTS, S['S20'], (OC + .15, -2.3, 2.75), (OC + .16, .65, 2.45), (OC + .15, -2.1, 2.75), (OC + .16, .65, 2.47), 5.6); SH(S['S20'], T_MTG, (OC + .9, -4.2, 2.1), (OC + .05, .8, 2.45), (OC + .7, -3.9, 2.1), (OC + .05, .8, 2.5), 11); SH(T_MTG, T_BR2, (OC - .15, -2.6, 3.2), (OC - .12, .9, 3.22), (OC - .12, -2.4, 3.2), (OC - .12, .9, 3.2), 8); SH(T_BR2, S['S21'], (OC + .1, -5.6, 1.9), (OC, 1.0, 2.15), (OC + .1, -5.1, 1.9), (OC, 1.0, 2.2))
# S21, S22
SK(S['S21'], T_JGN, (XC, -2.6, 1.15), (XC, .7, .95), (XC, -2.4, 1.15), (XC, .7, .95), 8); SK(T_JGN, T_PCT, (XC - .05, -2.0, 1.25), (XC, .9, .98), (XC - .05, -1.85, 1.25), (XC, .9, .98), 11); SK(T_PCT, T_TGG, (.20, -.35, 1.18), (.14, 1.5, 1.02), (.22, -.15, 1.16), (.17, 1.5, 1.02), 8); SK(T_TGG, S['S22'], (XC, -2.25, .95), (XC, .7, .62), (XC, -2.1, .95), (XC, .7, .62), 8)
SK(S['S22'], T_TR22, (XC + .02, -2.05, 1.12), (XC + .02, .65, .96), (XC + .02, -1.9, 1.12), (XC + .02, .65, .97), 5.6); SH(T_TR22, S['S23'], (-3.6, -4.1, 1.5), (-3.75, .8, 1.35), (-3.4, -4.0, 1.9), (-3.55, .8, 1.75), 11)
# S23, S24
SK(S['S23'], T_UDH, (XC, -2.0, 1.1), (XC, .6, .98), (XC, -2.3, 1.1), (XC, .6, 1.0), 5.6); SH(T_UDH, S['S24'], (-1.6, -14.5, 5.4), (-1.45, 1, 5.2), (-1.6, -15.6, 6.0), (-1.45, 1, 5.7)); SH(S['S24'], DUR + .1, (XC + .02, -2.55, 1.12), (XC + .03, .62, .93), (XC + .02, -2.25, 1.12), (XC + .03, .62, .94), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2))
_pas = {}
def lokasi(t):
    t += 1e-4; w = 'B' if T_KYK <= t < S['S05'] else 'C' if S['S19'] <= t < S['S21'] else 'A'
    if _pas.get('t') != w:
        _pas['t'] = w
        for k, L_ in (('A', LOK_A), ('B', LOK_B), ('C', LOK_C)):
            for o in L_: o.hide_render = k != w
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
