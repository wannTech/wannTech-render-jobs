"""video.py - wann.jelasin: kembang api bentuk hati. Semua cue ikut kata VO."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
if not os.path.exists(HERE + '/words.json'): os.environ.setdefault('WORDS_JSON', '../words.json')
from kitjob import FPS, OFFSET, WORDS, DUR
def inc(f, g): exec(compile(open(os.path.join(HERE, f), encoding='utf8').read(), f, 'exec'), g)
inc('dasar_kit.py', globals())
# ================================================================ bahan
M_awn = new_mat('awan', (1, 1, 1), 1, emit=.25); M_bja = new_mat('baja', (.62, .66, .72), .30, spec=.8); M_bjt = new_mat('baja_tua', (.22, .26, .33), .45, spec=.6); M_hit = new_mat('hitam', (.035, .037, .045), .45, spec=.5); M_pth = new_mat('putih', (.95, .95, .93), .4); M_mrh = new_mat('merah', (.88, .06, .05), .35, spec=.5); M_kun = new_mat('kuning', (1.0, .68, .04), .4, emit=.08); M_orn = new_mat('oranye', (1.0, .34, .03), .4, emit=.10); M_tos = new_mat('tosca', (.04, .46, .48), .4, spec=.5); M_ink2 = new_mat('tinta2', (.05, .08, .20), .6); M_bir = new_mat('biru', (.05, .28, .78), .35, spec=.5); M_ung = new_mat('ungu', (.50, .16, .52), .7)
M_tnh = tex_mat('tanah', (.46, .28, .16), (.34, .20, .11), .95, 2.2, .4); M_hal = tex_mat('halaman', (.70, .52, .33), (.56, .40, .24), .95, 1.6, .3); M_grs = tex_mat('rumput', (.36, .56, .15), (.24, .44, .09), .95, .7, .25); M_gen = tex_mat('genteng', (.72, .26, .15), (.52, .16, .10), .7, 5, .35, 'brick'); M_ptx = tex_mat('cat_krem', (.95, .82, .56), (.88, .73, .47), .9, 3, .1); M_hj = tex_mat('cat_tosca', (.42, .68, .64), (.34, .60, .56), .9, 3, .1); M_kay = tex_mat('kayu', (.70, .46, .25), (.58, .36, .18), .8, 5, .2, 'wave'); M_kyt = tex_mat('kayu_tua', (.40, .23, .12), (.30, .16, .08), .75, 5, .2, 'wave'); M_btn = tex_mat('beton', (.66, .67, .68), (.55, .56, .58), .85, 4, .15); M_asp = tex_mat('jalan', (.27, .27, .29), (.20, .20, .22), .95, 2, .15)
M_bt = [tex_mat('bata%d' % i, a, b, .85, 9, .25) for i, (a, b) in enumerate((((.80, .30, .14), (.68, .22, .10)), ((.70, .24, .11), (.58, .18, .08)), ((.87, .39, .20), (.76, .30, .14))))]; M_sps = tex_mat('spesi', (.72, .69, .63), (.60, .57, .52), .95, 12, .2)
M_pp = [tex_mat('papan%d' % i, a, b, .75, 5, .2, 'wave') for i, (a, b) in enumerate((((.84, .60, .34), (.74, .50, .26)), ((.78, .54, .29), (.68, .44, .22)), ((.90, .67, .40), (.80, .57, .32))))]; M_sng = tex_mat('seng', (.10, .50, .56), (.07, .40, .46), .45, 3, .08, spec=.6); M_drm = tex_mat('drum', (.04, .26, .72), (.03, .20, .60), .35, 5, .05, spec=.6); M_drt = new_mat('drum_tua', (.02, .13, .42), .45); M_udr = new_mat('udara', (.62, .86, .96), .6, emit=.05)
M_pnh = new_mat('panah', (1.0, .50, .02), .5, emit=.35); M_lam = new_mat('lampu', (1, .86, .56), .4, emit=2.6); M_kac = new_mat('kaca', (.30, .52, .66), .1, spec=.8); M_kcm = new_mat('kaca_malam', (1.0, .72, .34), .3, emit=1.1); M_dau = tex_mat('daun', (.24, .52, .16), (.15, .38, .10), .7, 4, .1); M_ksr = tex_mat('kasur', (.96, .95, .92), (.88, .87, .84), .9, 8, .1); M_slm = tex_mat('selimut', (.90, .26, .22), (.78, .18, .16), .95, 10, .15); M_btl = tex_mat('bantal', (.45, .72, .88), (.38, .64, .80), .95, 9, .1); M_krt = new_mat('ban', (.05, .05, .055), .7); M_slg = new_mat('selang', (.02, .50, .16), .35, emit=.10); M_hjn = new_mat('hujan', (.80, .90, 1.0), .3, emit=.5, alpha=.45)
M_krf = tex_mat('kraft', (.66, .44, .24), (.54, .34, .17), .85, 5, .15); M_krd = tex_mat('kraft_dalam', (.88, .72, .48), (.78, .60, .38), .9, 6, .1); M_kbk = tex_mat('kain_batik', (.16, .24, .52), (.10, .16, .38), .9, 6, .1); M_emb = new_mat('inti', (.13, .10, .09), .9); M_brs = new_mat('bara', (1, .30, .03), .5, emit=1.6)
def mat_nyala(n, c, e_=1.5, al=1.0): return new_mat(n, c, .6, emit=e_, alpha=al)
WRN = {k: (mat_nyala('ny_' + k, c, 1.7), mat_nyala('hl_' + k, c, .9, .13)) for k, c in dict(merah=(1, .045, .10), putih=(1, .93, .78), biru=(.10, .34, 1), hijau=(.10, .95, .30), emas=(1, .62, .10), ungu=(.75, .20, 1), kunyit=(1, .85, .25)).items()}
M_asap = new_mat('asap', (.42, .44, .52), 1, emit=.05, alpha=.34); 
def lembut(m, a, p_=1.6):                                                # tepi memudar, bukan gelembung
    nt = m.node_tree; lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; q = nt.nodes.new('ShaderNodeMath'); q.operation = 'SUBTRACT'; q.inputs[0].default_value = 1; nt.links.new(lw.outputs['Facing'], q.inputs[1]); w = nt.nodes.new('ShaderNodeMath'); w.operation = 'POWER'; nt.links.new(q.outputs[0], w.inputs[0]); w.inputs[1].default_value = p_; v = nt.nodes.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; nt.links.new(w.outputs[0], v.inputs[0]); v.inputs[1].default_value = a; nt.links.new(v.outputs[0], bsdf_of(m).inputs['Alpha'])
[lembut(h_, .34, 2.2) for _, h_ in WRN.values()]; lembut(M_asap, .42, 1.8); EKR = {k: new_mat('ek_' + k, bsdf_of(a).inputs['Emission Color'].default_value[:3], .6, emit=1.1, alpha=.36) for k, (a, b) in WRN.items()}
M_bmt = new_mat('bola_langit', (.80, .54, .30), .7, emit=.16)
M_jjk = mat_nyala('jejak', (1, .66, .22), 1.5, .85)
# ================================================================ titik waktu
for _s in list(S): S[_s] -= .05
S['S01'] = 0.0
T_TRS = W('S01', 'terus', 1, .16); T_MLU = W('S01', 'malu', 1, .14); T_EMN = W('S02', 'emak', 1, .14); T_BLH = W('S03', 'bolanya', 1, .12); T_DBL = W('S03', 'dibelah'); T_NMA = W('S04', 'namanya', 1, .1); T_NTI = W('S05', 'nanti'); T_TTK = W('S05', 'titik', 1, .12); T_PS6 = W('S06', 'pas', 1, .14); T_BTR = W('S07', 'butirannya'); T_ATS = W('S07', 'di', 1, .14); T_PC8 = W('S08', 'pecah', 1, .02); T_SMN = W('S08', 'semuanya', 1, .12); T_HTN = W('S08', 'hatinya', 1, .14); T_EMK = W('S09', 'emak', 1, .14)
T_STR = W('S10', 'stronsium', 1, .12); T_MR = W('S10', 'merah'); T_TMB = W('S10', 'tembaga', 1, .12); T_BR = W('S10', 'biru'); T_P11 = W('S11', 'pecah', 1, .0); T_BRU = W('S11', 'baru', 1, .12); T_SBU = W('S12', 'sumbu', 1, .1); T_NIK = W('S12', 'naik', 1, .16); T_P12 = W('S12', 'pecah', 1, .02); T_TG = W('S13', 'tiga'); T_DU = W('S13', 'dua'); T_ST = W('S13', 'satu', 1, .10); T_KOK = W('S14', 'cuma', 1, .06); T_GPG = W('S15', 'gepeng'); T_KBT = W('S15', 'kebetulan', 1, .14); T_BIR = W('S17', 'biar', 1, .14); T_BBR = W('S17', 'beberapa', 1, .0) + .10
T_DUR = W('S18', 'duar', 1, .02); T_HT = W('S18', 'hati', 1, .12); T_E18 = W('S18', 'emak', 1, .14); T_INI = W('S19', 'ini', 1, .14); T_KLU = W('S20', 'kalau', 1, .1); T_PCI = W('S20', 'peci'); T_BSA = W('S20', 'bisa', 1, .12); T_SKR = W('S21', 'selamat', 1, .14); T_TLS = W('S22', 'tulis', 1, .1)
FT = [i * F1 for i in range(int(END * FPS) + 2)]
def eas(t, a, b, u, v): return u + (v - u) * sm((t - a) / (b - a))
# ================================================================ lapangan kampung, malam
N0 = set(bpy.data.objects)
box('TN_h', -5.6, 5.6, -30, 4.6, -.10, 0, M_hal); [box('TN_g', a, b, -30, 4.6, -.10, .006, M_grs) for a, b in ((-80, -5.6), (5.6, 80))]; box('TN_j', -80, 80, 4.9, 6.6, -.10, .01, M_asp); box('TN_k', -80, 80, 4.6, 4.9, -.1, .05, M_btn); box('TN_b', -80, 80, 6.6, 120, -.10, .006, M_grs)
def rumah(x, y, w, d, h, mw, nm='LR'):
    rbox(nm + '_r', (w, d, h), (x, y + d / 2, h / 2), mw, None, .05); prism_yz(nm + '_at', [(y - .7, h - .05), (y + d / 2, h + 1.3), (y + d + .7, h - .05), (y + d / 2, h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen); rbox(nm + '_p', (.9, .08, 1.85), (x, y - .02, .92), M_kay)
    for dx in (-w * .32, w * .32): rbox(nm + '_k', (1.05, .08, 1.0), (x + dx, y - .02, 1.40), M_pth); q = rbox(nm + '_kc', (.88, .08, .82), (x + dx, y - .04, 1.40), M_kac); q.hide_render = True; q = rbox(nm + '_km', (.88, .08, .82), (x + dx, y - .04, 1.40), M_kcm); rbox(nm + '_kp', (.05, .10, .82), (x + dx, y - .05, 1.40), M_pth); rbox(nm + '_kq', (.88, .10, .05), (x + dx, y - .05, 1.40), M_pth)
rumah(-5.6, 7.6, 4.8, 3.6, 2.5, M_ptx); rumah(.2, 8.6, 5.0, 3.6, 2.6, M_hj); rumah(6.0, 7.8, 4.9, 3.6, 2.5, M_ptx); rumah(-12.2, 8.2, 5.2, 3.6, 2.5, M_hj); rumah(12.4, 8.4, 5.4, 3.6, 2.6, M_hj)
rumah(6.6, 2.6, 4.2, 3.0, 2.45, M_hj, 'TG')                              # tetangga dekat (yang kerendem)
for f, x, y, r_, s in (('CommonTree_1', -5.2, 4.1, 1, .8), ('CommonTree_3', -8.6, 6.8, .3, 1.0), ('CommonTree_5', -9.4, 14, 2.2, 1.5), ('CommonTree_2', 9.4, 13, .6, 1.5), ('CommonTree_1', 15, 14, .7, 1.7), ('CommonTree_2', -7.2, 1.2, .5, .95), ('Bush_Common', -3.6, 2.6, 1.1, .6), ('Bush_Common_Flowers', -4.4, 1.4, .4, .55), ('Bush_Common_Flowers', -3.4, 7.0, 2.3, .5), ('Bush_Common', 3.0, 7.2, .8, .5), ('Bush_Common_Flowers', 8.4, 1.0, .8, .6)): nat(f, (x, y, 0), r_, s)
random.seed(12)
for i in range(40): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.choice((-1, 1)) * random.uniform(2.9, 7.5), random.uniform(-1.0, 4.3), 0), random.uniform(0, 6), random.uniform(.25, .42))
def lathepot(x, y, s=1.0, m=M_gen): lathe('LR_pot', [(.001, 0), (.10 * s, 0), (.15 * s, .22 * s), (.17 * s, .22 * s), (.17 * s, .26 * s), (.13 * s, .26 * s), (.12 * s, .20 * s), (.001, .20 * s)], m, None, (x, y, 0), 24); nat('Bush_Common_Flowers', (x, y, .2 * s), x, .16 * s)
lathepot(-3.15, .75); lathepot(-3.55, 1.05, 1.2, M_bir); lathepot(4.9, 1.9, 1.1)
for i in range(8): rbox('LR_pg', (.16, .05, .85), (-6.4 + i * .30, .1, .42), M_pth, None, .02)
rbox('LR_ph', (2.3, .04, .08), (-5.35, .13, .60), M_pth, None, .01)
for x in (-7.5, -1.5, 4.5, 10.5): cyl('LR_tg', (x, 7.1, 0), .07, 5.4, M_btn, seg=12); rbox('LR_tgp', (.9, .06, .06), (x, 7.1, 5.1), M_kyt, None, .01)
tube('LR_kb', [(-16, 7.1, 4.9), (-7.5, 7.1, 5.15), (-4.5, 7.1, 4.85), (-1.5, 7.1, 5.15), (1.5, 7.1, 4.85), (4.5, 7.1, 5.15), (7.5, 7.1, 4.85), (10.5, 7.1, 5.15), (18, 7.1, 4.8)], .018, M_hit)
BLN = sphere('BLN', (-18.5, 62, 57), 1.5, new_mat('bulan', (1, .95, .78), 1, emit=1.5), seg=36)
random.seed(21); BTG = bpy.data.meshes.new('btg'); vs, fs = [], []
for i in range(170): a, e = random.uniform(-.75, .75), random.uniform(.10, 1.1); c = Vector((95 * math.sin(a) * math.cos(e), 95 * math.cos(a) * math.cos(e), 95 * math.sin(e))); r_ = random.uniform(.07, .19); n = len(vs); vs += [tuple(c + Vector(v) * r_) for v in ((-1, 0, 0), (0, 0, 1), (1, 0, 0), (0, 0, -1))]; fs.append((n, n + 1, n + 2, n + 3))
BTG.from_pydata(vs, [], fs); link(bpy.data.objects.new('BTG', BTG), new_mat('bintang_langit', (.85, .90, 1), 1, emit=.8))
# lampu hias, spanduk, bakaran jagung, kursi
for y, z0, sg in ((1.9, 3.05, .34), (3.4, 3.35, .40)):
    ps = [(-4.6 + i * .46, y, z0 - sg * math.sin(math.pi * ((i % 10) / 10))) for i in range(21)]; tube('LH_k', ps, .010, M_hit); [sphere('LH_b', (p[0], p[1], p[2] - .06), .050, WRN[('merah', 'kunyit', 'hijau', 'biru', 'ungu')[i % 5]][0], sz=1.25, seg=14) for i, p in enumerate(ps)]; [cyl('LH_t', (s_ * 4.6, y, 0), .045, z0 + .1, M_kyt, seg=12) for s_ in (-1, 0, 1) if s_]
[cyl('SP_t', (s_ * 1.98, 2.5, 0), .045, 2.82, M_kay, seg=14) for s_ in (-1, 1)]; rbox('SP_a', (3.9, .03, .62), (0, 2.48, 2.39), M_mrh, None, .01); tx('TAHUN BARU 2027', .40, M_kun, None, (0, 2.455, 2.37), ex=.006)
GRL = empty('GRL', (1.62, .75, 0)); rbox('GR_a', (.72, .36, .16), (0, 0, .62), M_bjt, GRL, .02); [cyl('GR_k', (sx * .30, sy * .13, 0), .018, .56, M_bja, seg=10, parent=GRL) for sx in (-1, 1) for sy in (-1, 1)]; rbox('GR_b', (.64, .28, .02), (0, 0, .70), M_brs, GRL, .005)
for i in range(4): q = cyl('GR_j', (-.24 + i * .16, -.13, .755), .036, .26, M_kun, seg=14, parent=GRL); q.rotation_euler = (R(-90), 0, 0); q = cyl('GR_j2', (-.24 + i * .16, -.15, .755), .014, .13, M_dau, seg=8, parent=GRL); q.rotation_euler = (R(90), 0, 0)
def kursi(x, y, a, m): g = empty('KRS', (x, y, 0)); g.rotation_euler = (0, 0, R(a)); rbox('KR_a', (.42, .40, .035), (0, 0, .40), m, g, .015); rbox('KR_b', (.42, .035, .42), (0, .19, .64), m, g, .015); [cyl('KR_k', (sx * .18, sy * .16, 0), .016, .40, m, seg=8, parent=g) for sx in (-1, 1) for sy in (-1, 1)]
kursi(-1.72, 1.15, 24, M_bir); kursi(-2.3, 1.6, 30, M_mrh)
# rak tabung peluncur + pembatas
RKX = [2.30 + i * .30 for i in range(5)]; RKY = 3.35
rbox('RK_a', (1.70, .34, .10), (2.90, RKY, .10), M_kyt, None, .01); rbox('RK_b', (1.70, .05, .10), (2.90, RKY - .15, .52), M_kyt, None, .01)
for i, x in enumerate(RKX): lathe('TB_a', [(.001, .06), (.105, .06), (.105, .95), (.085, .95), (.085, .12), (.001, .12)], (M_mrh, M_bir, M_kun, M_tos, M_orn)[i], None, (x, RKY, 0), 28)
# meja + bola belah
TB = empty('MEJA', (0, -.55, 0)); rbox('MJ_a', (1.50, .72, .06), (0, 0, .60), M_kay, TB, .012); rbox('MJ_k', (1.54, .76, .02), (0, 0, .637), M_kbk, TB, .008); [rbox('MJ_t', (.07, .07, .58), (sx * .66, sy * .28, .29), M_kyt, TB, .01) for sx in (-1, 1) for sy in (-1, 1)]; torus('MJ_c', .20, .035, M_kyt, TB, (0, 0, .68)).rotation_euler = (R(90), 0, 0)
spans(TB, [(S['S03'], S['S05']), (S['S06'], T_PS6), (S['S07'], T_SMN), (S['S10'], S['S11']), (S['S12'], T_NIK)])
BO = empty('BOLA', (0, 0, 1.10), TB); RO, RI = .43, .395
arc = lambda r_, n=20: [(r_ * math.cos(math.pi / 2 * k / n), r_ * math.sin(math.pi / 2 * k / n)) for k in range(n + 1)]
def belah(nm, par, s_):                                                  # setengah bola, mulut ke arah -y (s_=1) / +y (s_=-1)
    g = empty(nm, (0, 0, 0), par); a = lathe(nm + 'o', [(max(r_, .001), z) for r_, z in arc(RO)], M_krf, g, seg=56); b = lathe(nm + 'i', [(max(r_, .001), z) for r_, z in reversed(arc(RI))], M_krd, g, seg=56); c = lathe(nm + 'r', [(RI, 0), (RO, 0)], M_krd, g, seg=56)
    for o in (a, b, c): o.rotation_euler = (R(-90 * s_), 0, 0)
    return g
BB = belah('BLK', BO, 1); BF = belah('DPN', BO, -1); [torus('BL_p', .435, .014, M_mrh, p_, (0, 0, 0)).rotation_euler.__setitem__(2, 0) for p_ in ()]
for g_, s_ in ((BB, 1), (BF, -1)):                                        # pita kertas
    for a0 in (0, 90): q = putar('PT', [(RO - .002, -.03), (RO + .006, -.03), (RO + .006, .03), (RO - .002, .03)], 0, 180, M_mrh, g_, None, 48); q.rotation_euler = ((0, 0, 0) if s_ > 0 else (0, 0, R(180))) if a0 == 0 else ((0, R(90), 0) if s_ > 0 else (0, R(90), R(180)))
key(BF, 'location', 0, (0, 0, 0)); mv(BF, 'location', [(T_DBL - .12, (0, 0, 0)), (T_DBL + .12, (.10, -.20, .08)), (T_DBL + .42, (1.6, -.55, .5))]); mv(BF, 'rotation_euler', [(T_DBL - .12, (0, 0, 0)), (T_DBL + .42, (0, R(50), R(-60)))]); key(BF, 'scale', T_DBL + .45, Z, ip='CONSTANT')
_a = cylY('BL_i', (0, .03, 0), .10, .06, M_emb, BO, 36); _b = sphere('BL_i2', (0, .09, 0), .115, M_emb, seg=28, parent=BO); [spans(q, [(0, S['S07']), (S['S12'], T_NIK)]) for q in (_a, _b)]
random.seed(4); PR = []; tries = 0; ACK = empty('ACAK', (0, 0, 0), BO)
while len(PR) < 120 and tries < 40000:
    tries += 1; v = Vector((random.uniform(-.36, .36), random.uniform(.0, .30), random.uniform(-.36, .36)))
    if v.length < RI - .045 and v.length > .145 and all((v - w).length > .066 for w in PR): PR.append(v)
M_btr = new_mat('butir', (.93, .90, .82), .55); M_bt2 = new_mat('butir_hati', (.95, .93, .86), .45, emit=.10)
[sphere('PR', tuple(v), .036, M_btr, seg=16, parent=ACK) for v in PR]; spans(ACK, [(0, S['S07'])])
def hati(n): return [Vector((16 * math.sin(a) ** 3 / 16, 0, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a) + 2.5) / 16)) for a in (2 * math.pi * k / n for k in range(n))]
def rata(pts, n):                                                        # titik berjarak sama di garis tertutup
    P_ = pts + [pts[0]]; L_ = [0]
    for a, b in zip(P_, P_[1:]): L_.append(L_[-1] + (b - a).length)
    out = []
    for k in range(n):
        d = L_[-1] * k / n; i = next(i for i in range(len(L_) - 1) if L_[i + 1] >= d - 1e-9); u = (d - L_[i]) / max(1e-9, L_[i + 1] - L_[i]); out.append(P_[i].lerp(P_[i + 1], u))
    return out
HT = rata(hati(200), 30); KRT = cylY('KRT', (0, -.005, 0), .388, .016, M_krf, BO, 56); popin(KRT, S['S07'] + .12)
HG = empty('HATIB', (0, -.035, 0), BO)
for i, v in enumerate(HT): q = sphere('HB', (v.x * .285, 0, v.z * .285), .029, M_bt2, seg=18, parent=HG); popin(q, T_BTR + i * (W('S07', 'hati') + .15 - T_BTR) / 30, None, .16)
mv(HG, 'scale', [(0, (1, 1, 1)), (T_PC8, (1, 1, 1)), (T_SMN - .02, (1.7, 1, 1.7))], ip='LINEAR'); key(HG, 'scale', T_SMN, (1, 1, 1), ip='CONSTANT'); mv(HG, 'location', [(0, (0, -.035, 0)), (T_PC8, (0, -.035, 0)), (T_SMN - .02, (0, -.45, 0))], ip='LINEAR'); key(HG, 'location', T_SMN, (0, -.035, 0), ip='CONSTANT')
KIL = sphere('KIL', (0, -.06, 0), .20, WRN['kunyit'][0], sy=.4, seg=28, parent=BO); spans(KIL, [(T_PC8, T_SMN)]); KIH = sphere('KIH', (0, -.07, 0), .34, WRN['kunyit'][1], sy=.4, seg=28, parent=BO); spans(KIH, [(T_PC8, T_SMN)])
bs = bsdf_of(M_bt2)
for nm_ in ('Base Color', 'Emission Color'): kin(bs.inputs[nm_], [(0, (.95, .93, .86, 1)), (T_MR - .05, (.95, .93, .86, 1)), (T_MR + .15, (.95, .03, .06, 1)), (T_TMB - .02, (.95, .03, .06, 1)), (T_TMB, (.95, .93, .86, 1)), (T_BR - .05, (.95, .93, .86, 1)), (T_BR + .15, (.05, .22, .95, 1)), (S['S11'] - .02, (.05, .22, .95, 1)), (S['S11'], (.95, .03, .06, 1))])
def toples(x, nama, c, a, b):
    g = empty('TPL', (x, -.27, .65), TB); m = new_mat('bubuk' + nama, c, .8, emit=.12); lathe('TP_a', [(.001, 0), (.105, 0), (.110, .02), (.110, .20), (.001, .20)], m, g, seg=32); lathe('TP_b', [(.095, .20), (.112, .21), (.112, .26), (.001, .26)], M_kay, g, seg=32); rbox('TP_c', (.172, .012, .062), (0, -.112, .10), M_pth, g, .004); tx(nama, .030, M_ink2, g, (0, -.120, .098)); popin(g, a, b)
toples(-.42, 'STRONSIUM', (.90, .05, .08), T_STR + .02, T_TMB); toples(.43, 'TEMBAGA', (.05, .25, .90), T_TMB + .02, S['S11'])
# sumbu tunda (S12)
SMB = empty('SMB', (0, 0, 0), BO); SP_ = [(.04 * math.sin(k * .9), -.05, -.52 + k * .045) for k in range(10)]; tube('SM_a', SP_, .013, M_hjn if 0 else M_kun, SMB); spans(SMB, [(S['S12'], T_NIK)]); API = sphere('API', SP_[0], .036, M_brs, seg=18, parent=BO); APH = sphere('APH', SP_[0], .10, WRN['emas'][1], seg=18, parent=BO)
for q in (API, APH): [key(q, 'location', T_SBU - .25 + k * (T_NIK - .15 - T_SBU + .25) / 9, p, ip='LINEAR') for k, p in enumerate(SP_)]; spans(q, [(T_SBU - .25, T_NIK)])
# butir tunggal di tangan (S05)
BTT = empty('BTT', (.06, -.96, 1.02)); BT1 = sphere('BT1', (0, 0, 0), .080, M_btr, seg=28, parent=BTT); spans(BT1, [(S['S05'], T_NTI)]); q = sphere('BT2', (0, 0, 0), .080, WRN['putih'][0], seg=28, parent=BTT); spans(q, [(T_NTI, T_TTK)]); q = sphere('BT3', (0, 0, 0), .098, WRN['putih'][1], seg=28, parent=BTT); popin(q, T_NTI, T_TTK)
# piring hati (S15)
PRG = empty('PIRING', (.27, -.72, 1.12)); PRP = empty('PIRINGP', (0, 0, 0), PRG); cylY('PI_a', (0, 0, 0), .40, .022, M_kay, PRP, 56); [sphere('PI_h', (v.x * .29, s_ * .022, v.z * .29), .030, WRN['merah'][0], seg=16, parent=PRP) for v in HT for s_ in (-1, 1)]; cyl('PI_t', (0, 0, -1.11), .022, .73, M_kay, seg=12, parent=PRG); cyl('PI_d', (0, 0, -1.12), .15, .03, M_kyt, seg=28, parent=PRG); mv(PRP, 'rotation_euler', [(0, (0, 0, 0)), (T_GPG - .1, (0, 0, R(-8))), (T_KBT - .25, (0, 0, R(90))), (S['S16'], (0, 0, R(90)))]); spans(PRG, [(S['S15'], S['S16'])])
# angka hitung mundur
for t0, t1, a in ((T_TG, T_DU, '3'), (T_DU, T_ST, '2')): g = empty('AGK', (.68, -.45, .98)); tx(a, .95, M_kun, g, (0, 0, 0), ex=.05); popin(g, t0, t1, .2)
# rambu ahli (S19)
RM_ = empty('RMB', (.55, 2.35, 0)); spans(RM_, [(T_INI, S['S20'])]); spans(GRL, [(0, T_INI), (S['S20'], END + 1)]); [(cyl('RM_t', (x, 0, 0), .035, .95, M_pth, seg=12, parent=RM_), cyl('RM_t2', (x, 0, .5), .037, .16, M_mrh, seg=12, parent=RM_)) for x in (1.35, 2.35, 3.35)]; [tube('RM_l', [(1.35, 0, z), (1.85, 0, z - .06), (2.35, 0, z), (2.85, 0, z - .06), (3.35, 0, z)], .014, M_kun, RM_) for z in (.85, .60)]; rbox('RM_p', (1.12, .03, .42), (2.35, -.05, 1.12), M_kun, RM_, .02); tx('KHUSUS AHLI', .155, M_ink2, RM_, (2.35, -.072, 1.11))
LOK_A = [o for o in bpy.data.objects if o not in N0]
# ================================================================ kembang api
def _bintang(r_=.19):
    a = bpy.data.meshes.new('kb'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r_); n = len(bm.faces); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r_ * 3.0); bm.faces.ensure_lookup_table()
    n2 = len(bm.faces); bmesh.ops.create_cone(bm, segments=8, radius1=.02, radius2=r_ * .72, depth=r_ * 6, matrix=Matrix.Translation((0, 0, -r_ * 3)), cap_ends=False); bm.faces.ensure_lookup_table()
    for i_, f in enumerate(bm.faces): f.smooth = True; f.material_index = 0 if i_ < n else 1 if i_ < n2 else 2
    bm.to_mesh(a); bm.free(); return a
KB = {}
for k, (a, b) in WRN.items(): m = _bintang(); m.materials.append(a); m.materials.append(b); m.materials.append(EKR[k]); KB[k] = m
SKY = []
def ledak(t0, C, pts, R_, w, life=1.7, g=1.3, s=1.0, v=4.2, ek=6):
    C = Vector(C); us = [0, .05, .11, .19, .3, .45, .65, .9, 1.2]; us = [u for u in us if u < life * .7] + [life * .74, life * .88, life]
    for p in pts:
        o = bpy.data.objects.new('KB', KB[w]); col.objects.link(o); o.visible_shadow = False; SKY.append(o); L_ = p.length
        if L_ > 1e-4: o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = p.to_track_quat('Z', 'Y')
        ts = [max(0, t0 - F1)] + [t0 + u for u in us]; f = lambda u: 1 - math.exp(-v * u)
        ls = [tuple(C)] + [tuple(C + p * R_ * f(u) - Vector((0, 0, g * u * u))) for u in us]; ss = [(0, 0, 0)]
        for u in us: q = s * (1.25 if u < .2 else 1.0) * (1 if u < life * .74 else max(0, (life - u) / (life * .26))); e_ = (1 if ek > 2 else .65) + ek * math.exp(-5 * u) * min(1, L_ * 1.2); ss.append((q, q, q * e_))
        if t0 < F1: ts[0] = -F1
        bake(o, 'location', ts, ls); bake(o, 'scale', ts, ss)
def acak3(n, r0=.2, r1=1, sd=1): rr = random.Random(sd); out = []; [out.append(Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1))).normalized() * rr.uniform(r0, r1)) for _ in range(n)]; return out
def putr(pts, yaw=0, roll=0, pit=0): M_ = Euler((R(pit), 0, R(yaw))).to_matrix() @ Matrix.Rotation(R(roll), 3, 'Y'); return [M_ @ p for p in pts]
KLT = bpy.data.lights.new('KILAT', 'POINT'); KLT.shadow_soft_size = 1.5; KLO = bpy.data.objects.new('KILAT', KLT); col.objects.link(KLO); KLO.location = (0, -4.5, 5.5); KLT.specular_factor = .2; key(KLT, 'energy', 0, 0, ip='LINEAR'); KLS = []
def kilat(t0, c, amp=420, life=1.3): KLS.append((t0, c, amp * 2.3, life))
def jejak(x, y, z0, z1, t0, t1):                                          # ekor roket naik
    g = empty('JJ', (x, y, z0)); s_ = max(.25, (z1 - z0) / 14); lathe('JJ_a', [(.001, -2.4 * s_), (.045 * s_, -1.2 * s_), (.085 * s_, -.1 * s_), (.001, .05 * s_)], M_jjk, g, seg=12); sphere('JJ_b', (0, 0, 0), .13 * s_, WRN['putih'][0], seg=14, parent=g); sphere('JJ_c', (0, 0, 0), .36 * s_, WRN['emas'][1], seg=14, parent=g); [setattr(q, 'visible_shadow', False) for q in g.children]
    n = 9; [key(g, 'location', t0 + (t1 - t0) * k / n, (x + .06 * s_ * math.sin(k * 2), y, z0 + (z1 - z0) * (1 - (1 - k / n) ** 1.7)), ip='LINEAR') for k in range(n + 1)]; spans(g, [(max(t0, 0), t1)]); SKY.append(g)
def asap(t0, C, r_, n=9, life=2.2, sd=1):
    rr = random.Random(sd)
    for i in range(n): d = Vector((rr.gauss(0, 1), rr.gauss(0, .5), rr.gauss(0, .8))) * r_ * .30; o = sphere('ASP', tuple(C), r_ * rr.uniform(.35, .6), M_asap, seg=14); o.visible_shadow = False; SKY.append(o); s0 = 1; mv(o, 'location', [(t0, tuple(C)), (t0 + .5, tuple(Vector(C) + d)), (t0 + life, tuple(Vector(C) + d * 1.5 + Vector((.3 * r_, 0, .2 * r_))))]); mv(o, 'scale', [(t0, Z), (t0 + .35, (1, 1, 1)), (t0 + life * .6, (1.2,) * 3), (t0 + life, Z)]); key(o, 'scale', 0, Z, ip='CONSTANT') if t0 > .1 else None
def letup(x, t):                                                         # api + asap di mulut tabung
    a = sphere('LTP', (x, RKY - .02, 1.02), .13, WRN['kunyit'][0], sz=1.5, seg=18); b = sphere('LTH', (x, RKY - .02, 1.05), .34, WRN['emas'][1], sz=1.3, seg=18)
    for q in (a, b): q.visible_shadow = False; popin(q, t, t + .16, .07)
    asap(t + .04, (x, RKY - .02, 1.12), .20, 4, .7, int(t * 10))
CT = (0, 30, 19.5); BLOB = lambda sd: [Vector((p.x * 1.0 + .25 * math.sin(i), p.y, p.z * .55 + .18 * math.cos(i * 1.7))) for i, p in enumerate(acak3(46, .05, .75, sd))]
HR = rata(hati(200), 38)
# S01-S02
ledak(.10, (0, 30, 18.5), BLOB(1), 7.8, 'emas', 3.0, .5, 1.25); asap(.15, (0, 31, 18), 3.4, 9, 2.8, 2); kilat(.10, (1, .9, .7), 520, 1.8); jejak(0, 30, 9, 18, -.5, .10); ledak(T_TRS + .06, (0, 30, 18.5), BLOB(5), 8.4, 'kunyit', 2.0, 1.0, 1.25); asap(T_TRS + .11, (0, 31, 18), 3.4, 9, 2.3, 7); kilat(T_TRS + .06, (1, .85, .5), 480, 1.5); jejak(0, 30, 8, 18.5, T_TRS - .42, T_TRS + .06)
# S05, S06
ledak(T_TTK + .02, (0, 30, 19), [Vector((0, 0, 0))], 1, 'putih', 1.6, 0, 2.6); [ledak(T_TTK + .30 + i * .09, (x, 30, z), [Vector((0, 0, 0))], 1, w, 1.4, 0, 1.6) for i, (x, z, w) in enumerate(((-5, 22, 'merah'), (4.6, 15.5, 'biru'), (5.4, 23, 'emas'), (-4, 15, 'hijau'), (1.6, 25, 'ungu'), (-7, 18.5, 'kunyit')))]
ledak(T_PS6 + .30, (0, 30, 19), BLOB(9), 7.4, 'putih', 2.2, .9, 1.25); asap(T_PS6 + .35, (0, 31, 18.6), 3.4, 9, 2.4, 11); kilat(T_PS6 + .30, (1, .9, .7), 480, 1.6); jejak(0, 30, 8, 19, T_PS6 - .02, T_PS6 + .30)
# S08, S09
ledak(T_SMN + .02, CT, HR, 7.4, 'putih', S['S09'] - T_SMN + .1, .35, 1.25, 1.9); kilat(T_SMN + .05, (1, .95, .85), 460, 2.6); ledak(S['S09'] + .02, (0, 30, 18.6), HR, 5.6, 'putih', T_EMK - S['S09'] + .2, .3, 1.15, 6); kilat(S['S09'], (1, .95, .85), 380, 1.8)
# S11: pecah setinggi genteng
jejak(2.30, RKY, 1.0, 3.5, S['S11'] + .12, T_P11); ledak(T_P11, (2.30, RKY, 3.5), acak3(46, .4, 1, 3), 1.9, 'merah', 1.5, 1.2, .30); asap(T_P11 + .05, (2.30, RKY + .3, 3.5), .9, 7, 1.7, 4); kilat(T_P11, (1, .35, .25), 700, 1.2)
# S12: naik dulu baru pecah
jejak(0, 30, 5, 20, T_NIK + .02, T_P12); ledak(T_P12, (0, 30, 20), acak3(64, .75, 1, 8), 7.2, 'merah', S['S13'] - T_P12 + .2, 1.6, 1.2); kilat(T_P12, (1, .30, .25), 480, 1.1)
# S13-S14: jadi garis
letup(2.90, T_ST + .22)
jejak(2.90, RKY, .9, 9, T_ST + .22, S['S14'] - .04); kilat(T_ST + .22, (1, .7, .35), 260, .5); ledak(S['S14'] - .02, CT, putr(HR, 90, 0), 7.0, 'merah', S['S15'] - S['S14'] + .1, .5, 1.25); kilat(S['S14'], (1, .2, .2), 420, 1.6)
# S17: banyak sekaligus
for i, x in enumerate(RKX): jejak(x, RKY, .95, 8.0, T_BBR + i * .08, max(T_BBR + i * .08 + .3, T_BIR - .02)); letup(x, T_BBR + i * .08); kilat(T_BBR + i * .08, (1, .7, .35), 300, .22)
_n0 = len(SKY)
for i, (x, z, yw, rl, r_) in enumerate(((-6.6, 22.5, 82, 20, 3.4), (6.4, 23.5, 66, -24, 3.4), (-6.0, 13.6, 58, 30, 3.0), (6.4, 14.2, 88, -10, 3.0), (0, 18.6, 0, 0, 4.3))): ledak(T_BIR + .04 + i * .10, (x, 30 + i * .3, z), putr(HR, yw, rl), r_, ('ungu', 'biru', 'emas', 'hijau', 'merah')[i], S['S18'] - F1 - T_BIR - .04 - i * .10, .4, .95)
kilat(T_BIR + .1, (1, .55, .6), 420, 1.4)
# S18
ledak(T_DUR, CT, HR, 9.2, 'merah', T_E18 - T_DUR + .4, .10, 1.55, 3.4); ledak(T_DUR + .05, CT, rata(hati(200), 26), 5.6, 'merah', T_E18 - T_DUR + .3, .08, 1.2, 3.4); kilat(T_DUR, (1, .22, .28), 760, 3.4); ledak(T_E18 + .05, (0, 30, 15), HR, 6.0, 'merah', S['S19'] - T_E18, .2, 1.2, 5); kilat(T_E18, (1, .28, .36), 460, 2.4)
# S20: peci
PCI = [Vector((x, 0, z)) for x, z in [(-.95 + 1.9 * k / 11, -.45) for k in range(12)] + [(-.80 + 1.6 * k / 10, .55) for k in range(11)] + [(-.95 + .15 * k / 5, -.45 + k * .2) for k in range(1, 5)] + [(.95 - .15 * k / 5, -.45 + k * .2) for k in range(1, 5)] + [(-.92 + 1.84 * k / 10, -.22) for k in range(11)]]
ledak(T_BSA + .05, (0, 30, 19), PCI, 6.4, 'hijau', S['S21'] - T_BSA + .1, .2, 1.25, 6, .6); kilat(T_BSA + .05, (.35, 1, .45), 420, 1.0)
# S21-S22: pesta
BTN = rata([Vector((q_ * math.sin(a), 0, q_ * math.cos(a))) for k in range(10) for a, q_ in ((math.pi * k / 5, 1.05 if k % 2 == 0 else .45),)], 30)
SNY = [Vector((math.sin(a), 0, math.cos(a))) for a in (2 * math.pi * k / 24 for k in range(24))] + [Vector((s_ * .36, 0, .32)) for s_ in (-1, 1)] + [Vector((.58 * math.sin(a), 0, -.58 * math.cos(a))) for a in (math.pi * (-.33 + .66 * k / 8) for k in range(9))]
BTK = {1: HR, 2: BTN, 3: SNY}
for i, (dt, x, z, w, r_, h) in enumerate(((.05, -4.6, 22.5, 'emas', 4.3, 2), (.45, 4.8, 22.5, 'kunyit', 3.9, 3), (.95, 0, 15.6, 'merah', 4.0, 1), (2.0, -4.9, 21.5, 'biru', 4.0, 1), (2.45, 4.9, 22.5, 'hijau', 4.2, 2), (2.95, 0, 16, 'ungu', 3.9, 3), (3.9, -5.5, 21, 'emas', 4.6, 0), (4.6, 5.6, 19, 'merah', 3.8, 1), (5.4, -5.8, 20, 'emas', 4.4, 0), (6.4, 5.8, 21, 'ungu', 4.2, 0), (7.3, -5.6, 19, 'merah', 3.8, 1), (8.2, 5.4, 19, 'hijau', 4.2, 0))): ledak(S['S21'] + dt, (x, 30, z), BTK[h] if h else acak3(48, .7, 1, 20 + i), r_, w, 2.0 if h else 1.7, .35 if h else .8, 1.0); kilat(S['S21'] + dt, dict(kunyit=(1, .85, .4), emas=(1, .7, .3), biru=(.4, .55, 1), merah=(1, .3, .35), hijau=(.4, 1, .5), ungu=(.8, .4, 1))[w], 260, .8)
random.seed(31)
for i in range(70):                                                       # konfeti
    x, y = random.uniform(-1.9, 1.9), random.uniform(-1.6, 1.4); o = rbox('KNF', (.055, .004, .035), (x, y, 0), (M_mrh, M_kun, M_bir, M_tos, M_ung)[i % 5], None, .001); ph = random.uniform(0, 3.2); v_ = random.uniform(.8, 1.2); ts = [S['S21'] + k * .1 for k in range(int((S['S22'] - S['S21']) / .1) + 1)]; bake(o, 'location', ts, [(x + .10 * math.sin(t * 3 + i), y, 3.6 - ((t - S['S21']) * v_ + ph) % 3.6) for t in ts]); bake(o, 'rotation_euler', ts, [(t * 4 + i, t * 5 + i, i) for t in ts]); [setattr(kp, 'interpolation', 'CONSTANT' if a.co.y - kp.co.y > .5 or kp.co.y - a.co.y > .5 else 'LINEAR') for fc in fcurves_of(o) if fc.data_path == 'location' and fc.array_index == 2 for kp, a in zip(fc.keyframe_points, list(fc.keyframe_points)[1:])]; spans(o, [(S['S21'], S['S22'])])
KLS.sort(key=lambda k: k[0]); en = []
for i, (t0, c, amp, life) in enumerate(KLS):
    nx = KLS[i + 1][0] if i + 1 < len(KLS) else END; key(KLT, 'color', t0, c, ip='CONSTANT')
    for u, v in ((0, 0), (.04, 1), (life * .35, .6), (life, 0)):
        if t0 + u < nx - .01: key(KLT, 'energy', max(0, t0 + u), amp * v, ip='LINEAR')
# bola muter di langit (S16)
BM = empty('BMT', (0, 12, 9)); sphere('BM_a', (0, 0, 0), .95, M_bmt, seg=44, parent=BM); [setattr(torus('BM_p', .952, .035, M_mrh, BM, (0, 0, 0)), 'rotation_euler', r_) for r_ in ((0, 0, 0), (0, 0, R(90)))]; [sphere('BM_h', tuple((Vector((v.x * .52, s_ * 1, v.z * .52)).normalized()) * .97), .055, WRN['merah'][0], seg=12, parent=BM) for v in HT for s_ in (-1, 1)]; mv(BM, 'location', [(S['S16'], (-.5, 16, 14.2)), (S['S17'], (.4, 16, 17.4))], ip='LINEAR'); mv(BM, 'rotation_euler', [(S['S16'], (0, 0, 0)), (S['S17'], (R(210), R(150), R(420)))], ip='LINEAR'); spans(BM, [(S['S16'], S['S17'])])
# ================================================================ tokoh
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
inc('anim_kit.py', globals()); DDK = [(END + .5, END + .9)]; inc('tokoh_kit.py', globals())
RT = Tokoh(2, (.42, .55, .50), (.20, .16, .13), (.22, .13, .08)); h2 = RT.J['head']; PC = empty('PECI', (0, .02, .10), h2); lathe('PC_a', [(.262, -.03), (.258, .10), (.235, .155), (.10, .165), (.001, .165)], M_hit, PC, (0, 0, 0), 44); [torus('KCM', .066, .0085, M_hit, h2, (s_ * .088, -.250, .012)) for s_ in (-1, 1)]; tube('KCM_b', [(-.024, -.262, .018), (.024, -.262, .018)], .007, M_hit, h2, 3); [tube('KCM_t', [(s_ * .152, -.235, .02), (s_ * .235, -.08, .03), (s_ * .245, .02, .03)], .007, M_hit, h2, 3) for s_ in (-1, 1)]
sp2 = RT.J['spine']; rbox('RT_n', (.13, .010, .042), (.062, -.163, .225), M_pth, sp2, .004); tx('PAK RT', .034, M_ink2, sp2, (.062, -.170, .2235)); [sphere('RT_k', (-.012, -.164, z), .009, M_pth, seg=10, parent=sp2) for z in (.12, .19, .26)]
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')) and o.name.endswith(('.001', '.002')) and len(o.name.split('.')) == 2: o.hide_render = True
AWAY = (0, -60)
POS.update({
 'bangun': dict(shL=(-30, 96, 0), shR=(-30, -96, 0), elL=(-40, 0, 0), elR=(-40, 0, 0), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(4, 0, 0), pz=-.375), 'lesehan': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(4, 0, 0), pz=-.375),
 'duduk': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(82, 0, 0), knR=(82, 0, 0), spine=(2, 0, 0)), 'dudukB': dict(shL=(-34, 112, 0), shR=(-34, -112, 0), elL=(-52, 0, 0), elR=(-52, 0, 0), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(70, 0, 0), knR=(94, 0, 0), spine=(-2, 0, 0)), 'mohon': dict(shL=(-62, 24, 0), shR=(-62, -24, 0), elL=(-92, 0, -34), elR=(-92, 0, 34), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(82, 0, 0), knR=(82, 0, 0), spine=(6, 0, 0), neck=(0, 7, 0)),
 'jogetA': dict(shL=(-30, 128, 0), shR=(-20, -48, 0), elL=(-40, 0, 0), elR=(-70, 60, 0), spine=(0, 11, 6), neck=(0, -8, 0), hipL=(-6, 9, 0), hipR=(-20, -2, 0), knR=(30, 0, 0)), 'jogetB': dict(shL=(-20, 48, 0), shR=(-30, -128, 0), elL=(-70, -60, 0), elR=(-40, 0, 0), spine=(0, -11, -6), neck=(0, 8, 0), hipR=(-6, -9, 0), hipL=(-20, 2, 0), knL=(30, 0, 0)),
 'melongo': dict(shL=(0, 10, 0), shR=(0, -10, 0), elL=(-8, 0, 0), elR=(-8, 0, 0), neck=(2, 0, 0), spine=(3, 0, 0)), 'dorong': dict(shL=(-88, -6, 0), shR=(-80, 6, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(24, 0, 0), neck=(-10, 0, 0), hipL=(-34, 0, 0), knL=(30, 0, 0), hipR=(24, 0, 0), knR=(12, 0, 0), pz=-.02), 'dorongC': dict(shL=(-80, -6, 0), shR=(-88, 6, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(24, 0, 0), neck=(-10, 0, 0), hipR=(-34, 0, 0), knR=(30, 0, 0), hipL=(24, 0, 0), knL=(12, 0, 0), pz=-.02),
 'tarikA_': dict(shL=(-74, -6, 0), shR=(-70, 6, 0), elL=(-6, 0, 0), elR=(-6, 0, 0), spine=(-13, 0, 0), neck=(8, 0, 0), hipL=(-26, 0, 0), knL=(22, 0, 0), hipR=(12, 0, 0), knR=(10, 0, 0)), 'tarikB_': dict(shL=(-70, -6, 0), shR=(-74, 6, 0), elL=(-6, 0, 0), elR=(-6, 0, 0), spine=(-13, 0, 0), neck=(8, 0, 0), hipR=(-26, 0, 0), knR=(22, 0, 0), hipL=(12, 0, 0), knL=(10, 0, 0)),
 'usung': dict(shL=(-10, 158, 0), shR=(-10, -158, 0), elL=(-18, 0, 0), elR=(-18, 0, 0), spine=(0, 0, 0)), 'paluA': dict(shR=(-120, -62, 0), elR=(-30, 0, 0), shL=(-20, 40, 0), elL=(-30, 0, 0), spine=(-6, 0, 0)), 'paluB': dict(shR=(-72, -8, 0), elR=(-10, 0, 0), shL=(-20, 40, 0), elL=(-30, 0, 0), spine=(12, 0, 0)), 'stop': dict(shL=(-86, 8, 0), shR=(-86, -8, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), spine=(-8, 0, 0)), 'satujari': dict(shR=(-120, -24, 0), elR=(-52, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), neck=(0, 5, 0)), 'mikir': dict(shR=(-62, 22, 0), elR=(-112, 0, -20), shL=(-30, 0, 0), elL=(-80, 0, 50), spine=(3, 0, 0), neck=(-6, 8, 0)), 'plampung': dict(shL=(-50, 74, 0), shR=(-50, -74, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), spine=(-4, 0, 0)),
 'oleng1': dict(shL=(-30, 86, 0), shR=(-50, -96, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), spine=(0, -10, 0), neck=(0, 6, 0), hipL=(0, 14, 0), hipR=(0, -6, 0)), 'oleng2': dict(shL=(-50, 96, 0), shR=(-30, -86, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), spine=(0, -14, 0), neck=(0, 9, 0), hipL=(0, 16, 0), hipR=(0, -10, 0)), 'intip': dict(shL=(-40, 30, 0), shR=(-126, -22, 0), elL=(-60, 0, 0), elR=(-86, 0, 30), spine=(8, 0, 0)), 'lelap': dict(shL=(0, 4, 0), shR=(0, -4, 0), elL=(-6, 0, 0), elR=(-6, 0, 0)), 'dudukban': dict(shL=(-30, 62, 0), shR=(-30, -62, 0), elL=(-34, 0, 0), elR=(-34, 0, 0), hipL=(-78, 10, 0), hipR=(-78, -10, 0), knL=(46, 0, 0), knR=(46, 0, 0), spine=(-10, 0, 0), neck=(8, 0, 0), pz=-.30),
})
def bolak(f, a, b, p, q, d=.3):
    t = a; k = 0
    while t < b: f(t, p if k % 2 == 0 else q); t += d; k += 1
def omong(X, a, b):
    t = a; k = 0; MUTE.append((a, b, 'senyum'))
    while t < b - .05: TK['face_set'](X.F, 'mulut', t, ('mulut_buka', 'mulut_datar', 'mulut_o', 'mulut_datar')[k % 4]); t += .11; k += 1
    TK['face_set'](X.F, 'mulut', b, 'mulut_senyum')
IKUT = {'W': [], 'E': [], 'R': []}
def w_(t, t1, p, xy, head=0, z=0.0, mata='buka', rumah=None): cut(t, p, xy, head, z); eye(max(t, 0), mata); rumah and IKUT['W'].append((max(t, 0), t1, rumah))
def e_(t, t1, p, xy, head=0, z=0.0, m='buka', mu='senyum', rumah=None): EM.cut(t, p, xy, head, z); EM.muka(max(t, 0), m, mu); rumah and IKUT['E'].append((max(t, 0), t1, rumah))
def r_(t, t1, p, xy, head=0, z=0.0, m='buka', mu='datar', rumah=None): RT.cut(t, p, xy, head, z); RT.muka(max(t, 0), m, mu); rumah and IKUT['R'].append((max(t, 0), t1, rumah))
pergi = lambda f, t: f(t, 0, 'diri', AWAY)
pergi(e_, 0)
_n = dict(shL=(-96, 34, 0), shR=(-96, -34, 0), elL=(-118, 0, 0), elR=(-118, 0, 0), spine=(20, 0, 0), neck=(14, 0, 0), hipL=(-70, 8, 0), hipR=(-70, -8, 0), knL=(96, 0, 0), knR=(96, 0, 0), pz=-.125); POS['nunduk'] = _n
POS['ngakakA'] = dict(shL=(-34, -4, 0), shR=(-34, 4, 0), elL=(-86, 0, 40), elR=(-86, 0, -40), spine=(-13, 0, 0), neck=(-6, 5, 0)); POS['ngakakB'] = dict(POS['ngakakA'], spine=(7, 0, 0), neck=(8, -5, 0)); POS['tutup'] = dict(shL=(-74, 2, 0), shR=(-74, -2, 0), elL=(-112, 0, 8), elR=(-112, 0, -8), spine=(12, 0, 0), neck=(12, 0, 0)); POS['leleh'] = dict(shL=(-66, 14, 0), shR=(-66, -14, 0), elL=(-88, 0, 38), elR=(-88, 0, -38), spine=(-4, 7, 0), neck=(0, 10, 0)); POS['pegangP'] = genggam2((-.42, -.42, 0), 14, (.05, -.76, .50), (.16, -.74, .62), dict(spine=(0, 0, 0))); POS['pegangB'] = genggam2((-.30, -.50, 0), 14, (-.12, -.90, .90), (.06, -.90, .90), dict(spine=(0, 0, 0)))
POS['hit3'] = dict(POS['satujari']); POS['senggol'] = dict(shL=(-34, 50, 0), elL=(-34, 0, 0), shR=(0, -12, 0), elR=(-20, 0, 0), spine=(0, 8, 0), neck=(0, 6, 0))
atas = dict(POS['melongo'], neck=(-24, 0, 0)); POS['atas'] = atas; POS['atas2'] = dict(POS['sorak'], neck=(-20, 0, 0))
# S01
w_(0, 0, 'atas2', (-.80, -.35), 14, 0, 'senang'); e_(0, 0, 'atas2', (.05, -.30), 180, 0, 'senang', 'lebar'); r_(0, 0, 'atas', (.86, -.30), 192, 0, 'buka', 'o'); go(.9, 'heran', .3); eye(.8, 'kiri'); EM.go(.85, 'atas', .3); EM.muka(.8, 'kaget', 'o')
w_(T_TRS, 0, 'atas', (-.80, -.35), 168, 0, 'kaget'); e_(T_TRS, 0, 'atas', (.05, -.30), 180, 0, 'kaget', 'datar'); r_(T_TRS, 0, 'atas', (.86, -.30), 192, 0, 'kaget', 'o'); w_(T_MLU, 0, 'tutup', (-.36, -.40), 8, 0, 'merem'); e_(T_MLU, 0, 'pinggang', (.40, -.32), -30, 0, 'kiri', 'datar'); pergi(r_, T_MLU)
# S02
r_(S['S02'], 0, 'ngakakA', (.0, -.45), 4, 0, 'senang', 'lebar'); bolak(RT.raw, S['S02'] + .1, T_EMN - .05, 'ngakakA', 'ngakakB', .16); RT.l = 'ngakakA'; pergi(e_, S['S02']); w_(S['S02'], 0, 'diri', AWAY); e_(T_EMN, 0, 'pinggang', (.0, -.45), 0, 0, 'buka', 'datar'); EM.head([(T_EMN, (0, 0, 0)), (T_EMN + .35, (0, 0, -20)), (S['S03'] - .1, (0, 0, -20)), (S['S03'], (0, 0, 0))]); pergi(r_, T_EMN)
# S03-S05
pergi(e_, S['S03']); w_(S['S03'], 0, 'intip', (-.74, -.30), 38, 0, 'buka'); w_(T_BLH, 0, 'heran', (-.98, -.25), 34, 0, 'buka'); e_(T_BLH, 0, 'melongo', (1.0, -.20), -34, 0, 'buka', 'senyum'); go(T_DBL, 'kaget', .2); eye(T_DBL, 'kaget'); EM.go(T_DBL, 'kaget', .2); EM.muka(T_DBL, 'kaget', 'o')
w_(S['S05'], 0, 'pegangB', (-.30, -.50), 14, 0, 'buka'); eye(T_NTI, 'senang'); pergi(e_, S['S05'])
w_(T_TTK, 0, 'atas', (-.80, -.35), 168, 0, 'senang'); e_(T_TTK, 0, 'atas', (.05, -.30), 180, 0, 'senang', 'lebar'); r_(T_TTK, 0, 'atas', (.86, -.30), 192, 0, 'buka', 'senyum')
# S06
w_(S['S06'], 0, 'heran', (-.98, -.25), 34, 0, 'buka'); e_(S['S06'], 0, 'melongo', (1.0, -.20), -34, 0, 'buka', 'datar'); pergi(r_, S['S06']); w_(T_PS6, 0, 'atas', (-.80, -.35), 168, 0, 'kaget'); e_(T_PS6, 0, 'pinggang', (.05, -.30), 180, 0, 'merem', 'datar'); r_(T_PS6, 0, 'ngakakA', (.86, -.30), 192, 0, 'senang', 'lebar'); bolak(RT.raw, T_PS6 + .5, S['S07'] - .1, 'ngakakA', 'ngakakB', .16); RT.l = 'ngakakA'
# S07-S09
pergi(r_, S['S07']); pergi(e_, S['S07']); w_(S['S07'], 0, 'tunjuk', (-.92, -.42), 40, 0, 'buka'); go(W('S07', 'hati'), 'pinggang', .24); eye(W('S07', 'hati'), 'senang')
w_(T_SMN, 0, 'atas2', (-.80, -.35), 168, 0, 'senang'); e_(T_SMN, 0, 'atas2', (.05, -.30), 180, 0, 'senang', 'lebar'); r_(T_SMN, 0, 'atas', (.86, -.30), 192, 0, 'kaget', 'o')
w_(S['S09'], 0, 'pinggang', (-.80, -.35), 168, 0, 'senang'); e_(S['S09'], 0, 'pinggang', (.10, -.30), -4, 0, 'buka', 'datar'); r_(S['S09'], 0, 'atas', (.86, -.30), 192, 0, 'buka', 'datar'); e_(T_EMK, 0, 'pinggang', (.05, -.45), 0, 0, 'buka', 'datar'); EM.head([(T_EMK, (0, 0, 0)), (T_EMK + .2, (0, 0, 16)), (T_EMK + .4, (0, 0, -16)), (T_EMK + .6, (0, 0, 0))]); w_(T_EMK, 0, 'diri', AWAY); pergi(r_, T_EMK)
# S10
pergi(e_, S['S10']); w_(S['S10'], 0, 'jelasin', (-.98, -.22), 34, 0, 'buka'); w_(T_STR, 0, 'diri', AWAY)
# S11
for f_, x, h_, mm in ((w_, -.80, 168, 0), (e_, .02, 180, 1), (r_, .84, 192, 1)): (f_(S['S11'], 0, 'atas', (x, -.30), h_, 0, 'buka')); (f_(T_BRU, 0, 'nunduk' if f_ is not e_ else 'tutup', (x * .98, -.45), -x * 14, 0, 'merem'))
go(T_P11, 'kaget', .14); eye(T_P11, 'kaget'); EM.go(T_P11, 'kaget', .14); EM.muka(T_P11, 'kaget', 'o'); RT.go(T_P11, 'kaget', .14); RT.muka(T_P11, 'kaget', 'o'); eye(T_BRU + .55, 'kiri'); EM.muka(T_BRU + .5, 'buka', 'datar')
# S12
pergi(e_, S['S12']); pergi(r_, S['S12']); w_(S['S12'], 0, 'satujari', (-.98, -.22), 34, 0, 'buka'); eye(T_SBU + .3, 'kaget'); w_(T_NIK, 0, 'atas', (-.80, -.35), 168, 0, 'buka'); e_(T_NIK, 0, 'atas', (.05, -.30), 180, 0, 'buka', 'o'); r_(T_NIK, 0, 'atas', (.86, -.30), 192, 0, 'buka', 'o'); go(T_P12, 'atas2', .2); EM.go(T_P12, 'atas2', .2); EM.muka(T_P12, 'senang', 'lebar')
# S13-S14
pergi(e_, S['S13']); w_(S['S13'], 0, 'diri', AWAY); r_(S['S13'], 0, 'pinggang', (-.10, -.40), 6, 0, 'buka', 'datar'); RT.go(T_TG - .05, 'satujari', .2)
for t in (T_TG, T_DU): omong(RT, t, t + .4); RT.raw(t + .12, dict(POS['satujari'], spine=(6, 0, 0))); RT.raw(t + .34, 'satujari')
RT.l = 'satujari'; pergi(r_, T_ST)
for t, p, m in ((S['S14'], 'atas', 'senang'),): w_(t, 0, p, (-.80, -.35), 168, 0, m); e_(t, 0, p, (.05, -.30), 180, 0, m, 'senyum'); r_(t, 0, p, (.86, -.30), 192, 0, m, 'senyum')
w_(T_KOK, 0, dict(POS['heran'], neck=(0, 20, 0)), (-.62, -.35), 10, 0, 'kaget'); e_(T_KOK, 0, dict(POS['melongo'], neck=(0, 22, 0)), (.05, -.30), 0, 0, 'kaget', 'datar'); r_(T_KOK, 0, dict(POS['pinggang'], neck=(0, 22, 0)), (.70, -.32), -10, 0, 'kaget', 'datar')
# S15-S16
pergi(r_, S['S15']); w_(S['S15'], 0, 'pegangP', (-.42, -.42), 14, 0, 'buka'); eye(T_GPG + .2, 'senang'); pergi(e_, S['S15']); e_(T_KBT, 0, 'intip', (.78, -.30), -30, 0, 'kaget', 'o'); w_(S['S16'], 0, 'diri', AWAY); pergi(e_, S['S16'])
# S17-S18
w_(T_BIR, 0, 'atas2', (-.80, -.35), 168, 0, 'senang'); e_(T_BIR, 0, 'atas2', (.05, -.30), 180, 0, 'senang', 'lebar'); r_(T_BIR, 0, 'atas2', (.86, -.30), 192, 0, 'senang', 'lebar')
w_(T_HT, 0, 'sorak', (-.80, -.35), 168, 0, 'senang'); e_(T_HT, 0, 'leleh', (.05, -.30), 180, 0, 'kaget', 'o'); r_(T_HT, 0, 'sorak', (.86, -.30), 192, 0, 'senang', 'lebar')
w_(T_E18, 0, 'diri', AWAY); pergi(r_, T_E18); e_(T_E18, 0, 'leleh', (.0, -.45), 0, 0, 'senang', 'lebar'); bolak(EM.raw, T_E18 + .1, S['S19'] - .1, 'leleh', dict(POS['leleh'], spine=(-4, -7, 0), neck=(0, -10, 0)), .45); EM.l = 'leleh'
MNY = empty('MNY', (0, 0, 0), hE); tube('MNY_a', [(.036 * u, -.2365 - .012 * (1 - u * u), -.108 - .020 * u * u) for u in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)], .0072, new_mat('mulut_manyun', (.16, .05, .05), .7), MNY); spans(MNY, [(T_EMN, S['S03']), (T_EMK, S['S10'])])
AIRM = new_mat('airmata', (.45, .75, 1), .1, emit=.35)
for s_ in (-1, 1):
    for k in range(2): q = sphere('AMT', (s_ * .115, -.262, -.02), .014, AIRM, sz=1.5, seg=12, parent=hE); q.visible_shadow = False; t0 = T_E18 + .35 + k * .75; mv(q, 'location', [(t0, (s_ * .115, -.262, .0)), (t0 + .7, (s_ * .150, -.238, -.13))], ip='LINEAR'); popin(q, t0, t0 + .7, .15)
# S19
pergi(e_, S['S19']); w_(S['S19'], 0, 'stop', (.0, -.45), 0, 0, 'buka'); w_(T_INI, 0, 'tunjuk', (1.55, 1.55), 30, 0, 'buka')
# S20
w_(S['S20'], 0, 'heran', (-.38, -.40), 6, 0, 'buka'); r_(S['S20'], 0, 'diri', (.27, -.42), -12, 0, 'buka', 'senyum'); RT.go(W('S20', 'nyolek'), 'senggol', .18); headk([(W('S20', 'nyolek') + .1, (0, 0, 0)), (W('S20', 'nyolek') + .35, (0, 0, 24)), (T_BSA - .1, (0, 0, 24)), (T_BSA, (0, 0, 0))]); omong(RT, T_KLU + .1, E['S20']); RT.go(T_KLU + .2, 'jelasin', .25); w_(T_BSA, 0, 'heran', (-.80, -.35), 160, 0, 'kaget'); e_(T_BSA, 0, 'pinggang', (.05, -.30), 180, 0, 'kaget', 'o'); r_(T_BSA, 0, 'pamer', (.86, -.30), -12, 0, 'senang', 'lebar')
# S21-S22
for t in (S['S21'],): w_(t, 0, 'sorak', (-.80, -.35), 12, 0, 'senang'); e_(t, 0, 'jogetA', (.05, -.30), 0, 0, 'senang', 'lebar'); r_(t, 0, 'sorak', (.86, -.30), -14, 0, 'senang', 'lebar')
bolak(EM.raw, S['S21'] + .1, T_SKR - .05, 'jogetA', 'jogetB', .28); EM.l = 'jogetA'; w_(T_SKR, 0, 'jelasin', (-.42, -.45), 6, 0, 'senang'); e_(T_SKR, 0, 'leleh', (.40, -.36), -10, 0, 'senang', 'senyum'); pergi(r_, T_SKR)
w_(S['S22'], 0, 'jelasin', (-.46, -.55), 6, 0, 'buka'); e_(S['S22'], 0, 'pinggang', (.16, -.28), 0, 0, 'buka', 'senyum'); r_(S['S22'], 0, 'pinggang', (.74, -.38), -12, 0, 'buka', 'senyum'); go(W('S22', 'rame'), 'heran', .22); w_(T_TLS + .02, 0, 'dadah1', (-.80, -.40), 10, 0, 'senang'); e_(T_TLS + .02, 0, 'dadah1', (.03, -.30), 0, 0, 'senang', 'lebar'); r_(T_TLS + .02, 0, 'pinggang', (.80, -.38), -12, 0, 'senang', 'lebar'); bolak(raw, T_TLS + .3, DUR, 'dadah2', 'dadah1', .28)
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
inc('mouth_kit.py', globals())
# ================================================================ cahaya
inc('stage_kit.py', globals())
STAGE['pesta'] = dict(STAGE['malam'], az=-24, el=36, se=1.15, fe=26, bg=.95, top=(.012, .022, .10), hor=(.07, .09, .26), aw=(.04, .06, .15)); stage(0, 'pesta'); apply_stage(); sun_d.angle = R(4); fill_d.specular_factor = .2
L1 = pt('LGT_a', (-1.6, -3.2, 3.2), 95, [(0, 1)], (1, .80, .54), .5); L2 = pt('LGT_b', (1.9, -.2, 3.0), 60, [(0, 1)], (1, .72, .42), .4); L3 = pt('LGT_c', (0, -1.6, 2.1), 22, [(0, 0), (S['S03'], 1), (T_TTK, 0), (S['S06'], 1), (T_PS6, 0), (S['S07'], 1), (T_SMN, 0), (S['S10'], 1), (S['S11'], 0), (S['S12'], 1), (T_NIK, 0)], (1, .90, .74), .3); [setattr(l_.data, 'specular_factor', .1) for l_ in (L1, L2, L3)]
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
cam_d.lens = 32; cam_d.clip_start = .03; cam_d.clip_end = 400
def LGT(t0, t1, c=(0, -6.6, 1.0), u=15, c2=None, u2=None):               # lebar: tokoh di bawah, langit di atas
    c2 = c2 or (c[0], c[1] + .35, c[2]); u2 = u if u2 is None else u2; g = lambda c_, a: (0, c_[1] + 10 * math.cos(R(a)), c_[2] + 10 * math.sin(R(a))); SH(t0, t1, c, g(c, u), c2, g(c2, u2))
LGT(0, T_TRS, (0, -6.6, 1.0), 14.5); SH(T_TRS, T_MLU, (0, -2, 3), (0, 30, 17.4), (0, 0, 3.4), (0, 30, 17.8)); SH(T_MLU, S['S02'], (.03, -2.95, 1.25), (.02, -.35, 1.0), (.03, -2.7, 1.25), (.02, -.35, 1.02), 5.6)
SH(S['S02'], T_EMN, (.0, -2.5, 1.15), (.0, -.4, 1.0), (.0, -2.3, 1.15), (.0, -.4, 1.02), 5.6); SH(T_EMN, S['S03'], (.0, -2.1, 1.25), (.0, -.4, 1.08), (.0, -1.9, 1.25), (.0, -.4, 1.10), 5.6)
SH(S['S03'], T_BLH, (.05, -2.9, 1.25), (-.30, -.4, 1.04), (.0, -2.7, 1.25), (-.28, -.4, 1.05), 8); SH(T_BLH, S['S04'], (.0, -5.0, 1.45), (.0, -.4, 1.0), (.0, -4.75, 1.45), (.0, -.4, 1.06), 8)
SH(S['S04'], T_NMA, (.05, -2.0, 1.22), (.0, -.5, 1.08), (.03, -1.75, 1.18), (.0, -.5, 1.09), 11); SH(T_NMA, S['S05'], (-.12, -1.30, 1.16), (-.10, -.5, 1.12), (-.10, -1.22, 1.15), (-.09, -.5, 1.12), 11)
SH(S['S05'], T_TTK, (.0, -2.55, 1.18), (-.10, -.6, 1.02), (.0, -2.3, 1.18), (-.08, -.6, 1.04), 5.6); LGT(T_TTK, S['S06'], (0, -6.4, 1.0), 15)
SH(S['S06'], T_PS6, (.0, -2.25, 1.25), (.0, -.5, 1.07), (.0, -1.95, 1.22), (.0, -.5, 1.07), 11); LGT(T_PS6, S['S07'], (0, -6.6, 1.0), 15)
SH(S['S07'], T_BTR, (-.30, -3.6, 1.35), (-.36, -.5, 1.02), (-.28, -3.4, 1.35), (-.34, -.5, 1.03), 8); SH(T_BTR, T_ATS, (.0, -2.25, 1.18), (.0, -.55, 1.08), (.0, -2.05, 1.16), (.0, -.55, 1.09), 11); SH(T_ATS, S['S08'], (.55, -1.75, 1.42), (.02, -.55, 1.08), (.40, -1.75, 1.40), (.02, -.55, 1.08), 11)
SH(S['S08'], T_SMN, (.0, -2.2, 1.18), (.0, -.55, 1.08), (.0, -2.5, 1.18), (.0, -.55, 1.08), 11); SH(T_SMN, T_HTN, (0, -1.2, 2.5), (0, 30, 18.2), (0, -2.6, 2.3), (0, 30, 17.8)); LGT(T_HTN, S['S09'], (0, -6.2, .9), 17, (0, -6.9, .9), 16)
LGT(S['S09'], T_EMK, (0, -5.4, 1.0), 13); SH(T_EMK, S['S10'], (.03, -2.3, 1.2), (.03, -.4, 1.04), (.03, -2.1, 1.2), (.03, -.4, 1.05), 5.6)
SH(S['S10'], T_STR, (-.30, -3.6, 1.35), (-.36, -.5, 1.02), (-.28, -3.4, 1.35), (-.34, -.5, 1.03), 8); SH(T_STR, T_TMB, (-.12, -2.6, 1.22), (-.08, -.55, 1.0), (-.10, -2.4, 1.22), (-.07, -.55, 1.0), 11); SH(T_TMB, S['S11'], (.12, -2.6, 1.22), (.08, -.55, 1.0), (.10, -2.4, 1.22), (.07, -.55, 1.0), 11)
SH(S['S11'], T_BRU, (.5, -6.3, 1.5), (.80, .8, 1.85), (.5, -6.0, 1.5), (.80, .8, 1.9)); SH(T_BRU, S['S12'], (.03, -4.3, 1.0), (.0, -.4, .76), (.03, -4.05, 1.0), (.0, -.4, .78), 8)
SH(S['S12'], T_SBU, (-.30, -3.6, 1.35), (-.36, -.5, 1.02), (-.28, -3.4, 1.35), (-.34, -.5, 1.03), 8); SH(T_SBU, T_NIK, (.05, -1.95, 1.02), (.0, -.55, .92), (.05, -1.8, 1.05), (.0, -.55, .95), 11); LGT(T_NIK, S['S13'], (0, -6.4, 1.0), 15.5)
SH(S['S13'], T_ST, (.20, -3.0, 1.35), (.18, -.4, 1.16), (.20, -2.8, 1.35), (.18, -.4, 1.18), 8); SH(T_ST, S['S14'], (2.90, .10, .95), (2.90, 3.35, 1.25), (2.90, .20, .95), (2.90, 3.35, 1.7))
LGT(S['S14'], T_KOK, (0, -6.4, 1.0), 15.5); SH(T_KOK, S['S15'], (.04, -4.1, 1.2), (.04, -.35, .98), (.04, -3.85, 1.2), (.04, -.35, .99), 8)
SH(S['S15'], T_KBT, (.0, -3.0, 1.22), (-.06, -.55, 1.04), (.0, -2.8, 1.22), (-.04, -.55, 1.05), 8); SH(T_KBT, S['S16'], (.20, -3.6, 1.2), (.18, -.5, 1.0), (.20, -3.35, 1.2), (.18, -.5, 1.01), 8)
SH(S['S16'], S['S17'], (0, 8.2, 11.6), (0, 16, 15.4), (0, 8.6, 12.0), (0, 16, 16.8))
SH(S['S17'], T_BIR, (2.80, .10, .95), (2.90, 3.35, 1.35), (2.90, .25, .95), (2.90, 3.35, 1.8)); LGT(T_BIR, S['S18'], (0, -6.6, 1.0), 16)
SH(S['S18'], T_HT, (0, 0, 2.4), (0, 30, 18.2), (0, -2.5, 2.2), (0, 30, 18.0)); LGT(T_HT, T_E18, (0, -6.0, .9), 17, (0, -7.0, .9), 16); SH(T_E18, S['S19'], (.02, -2.05, 1.22), (.0, -.4, 1.09), (.02, -1.85, 1.22), (.0, -.4, 1.10), 5.6)
SH(S['S19'], T_INI, (.0, -2.6, 1.2), (.0, -.4, 1.02), (.0, -2.4, 1.2), (.0, -.4, 1.03), 5.6); SH(T_INI, S['S20'], (2.3, -2.4, 1.35), (2.42, 2.2, 1.05), (2.35, -2.1, 1.35), (2.44, 2.2, 1.06), 11)
SH(S['S20'], T_BSA, (.02, -3.3, 1.2), (.02, -.4, 1.0), (.02, -3.1, 1.2), (.02, -.4, 1.01), 5.6); LGT(T_BSA, S['S21'], (0, -6.4, 1.0), 15.5)
LGT(S['S21'], T_SKR, (0, -6.5, 1.0), 15.5, (0, -6.9, 1.0), 15.5); SH(T_SKR, S['S22'], (.0, -3.2, 1.2), (.0, -.4, 1.0), (.0, -3.0, 1.2), (.0, -.4, 1.01), 5.6)
SH(S['S22'], T_TLS + .02, (.12, -4.1, 1.2), (.12, -.4, .98), (.12, -3.85, 1.2), (.12, -.4, .99), 5.6); LGT(T_TLS + .02, DUR + .1, (0, -5.6, 1.0), 12.5)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2), 'objek', len(bpy.data.objects))
def lokasi(t): pass
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.24'))
if __name__ == '__main__': render_main()
