"""video.py - wann.jelasin: kolam ombak. Semua cue ikut kata VO."""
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
def bahan_air(name, c, al, ns=1.6):
    m = water_material(name, c, al); b = bsdf_of(m); b.inputs['Emission Strength'].default_value = .10; b.inputs['Roughness'].default_value = .30
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m
M_at = bahan_air('air_atas', (.07, .44, .72), .74); M_ad = bahan_air('air_depan', (.05, .42, .74), .50)
# ================================================================ titik waktu
for _s in list(S): S[_s] -= .05
import numpy as np
M_dek = tex_mat('dek', (.90, .82, .66), (.80, .70, .54), .85, 2.2, .15, 'brick'); M_krm = tex_mat('keramik', (.55, .86, .90), (.34, .70, .80), .35, 2.6, .12, 'brick', spec=.6); M_bpt = tex_mat('beton_potong', (.64, .62, .58), (.56, .54, .50), .9, 3, .08); M_bus = new_mat('busa', (1, 1, 1), .8, emit=.30); M_ang = new_mat('angin', (.90, .98, 1), .6, emit=.75, alpha=.85); M_pnk = new_mat('pink', (.96, .24, .46), .4, emit=.06); M_dlm = tex_mat('beton_dalam', (.56, .62, .68), (.46, .52, .58), .9, 3, .1); M_psr = tex_mat('pasir', (.95, .83, .58), (.86, .72, .46), .95, 4, .15); M_bt_ = tex_mat('batu_tnh', (.60, .55, .50), (.48, .43, .38), .9, 3, .2); M_hjb = new_mat('hijau_btn', (.10, .62, .28), .4, emit=.1); M_grz = new_mat('garis_air', (.72, .92, 1), .4, emit=.25)
# ================================================================ titik waktu
for _s in list(S): S[_s] -= .05
S['S01'] = 0.0
T_BYR = W('S01', 'byur', 1, .02); T_KM1 = W('S01', 'kamu', 2, .1); T_EM2 = W('S02', 'emak', 1, .12); T_KYK = W('S03', 'kayak', 1, .12)
T_PAP = W('S04', 'papan', 1, .25); T_MJ = [W('S04', 'maju', 1, 0), W('S04', 'maju', 2, 0)]; T_MD = [W('S04', 'mundur', 1, 0), W('S04', 'mundur', 2, 0)]
T_PRT = W('S05', 'pak', 1, .1); T_OMB = W('S05', 'ombak', 1, 0); T_PGG = W('S06', 'pinggang', 1, .1); T_ANG = W('S07', 'angin', 1, .1); T_BLG = W('S08', 'bawahnya', 1, .1); T_BNG = W('S08', 'bangun', 1, .1)
T_KPS = W('S09', 'kipas', 1, .1); T_NMB = W('S09', 'namanya', 1, .1); T_AIR = W('S10', 'air', 1, .12); T_KLR = W('S10', 'keluar', 1, .1); T_JDO = W('S10', 'jadi', 1, .1)
T_KJB = W('S11', 'anginnya', 1, .1); T_PTU = W('S12', 'pintu', 1, .1); T_KTP = W('S12', 'namanya', 1, .1); T_TIU = W('S13', 'tiup', 1, .05); T_BUA = W('S13', 'buang', 1, .05); T_NPS = W('S13', 'kolamnya', 1, .1)
T_OM14 = W('S14', 'ombaknya', 1, .1); T_NGG = W('S14', 'nggak', 1, .1); T_MRG = W('S15', 'dibikin', 1, .05); T_DGK = W('S15', 'makin', 1, .1); T_KEP = W('S16', 'kepalanya', 1, .1); T_JGK = W('S16', 'jungkir', 1, .12)
T_GDE = W('S17', 'ombak', 1, .1); T_KCG = W('S18', 'dikencengin', 1, .05); T_AI18 = W('S18', 'air', 1, .1); T_MK2 = W('S19', 'makin', 2, .1); T_KLP = W('S19', 'pak', 1, .1); T_LMP = W('S19', 'kelempar', 1, .0); T_MTN = W('S20', 'matiin', 1, .05); T_UNT = W('S20', 'untung', 1, .1); T_TMB = W('S20', 'tombolnya', 1, .15)
T_PLN = W('S21', 'ombaknya', 1, .1); T_MSH = W('S22', 'masih', 1, .1); T_PI23 = W('S23', 'pinggang', 1, .1); T_E23 = W('S23', 'emak', 1, .1); T_SEL = W('S24', 'apa', 1, .05); T_TLS = W('S24', 'tulis', 1, .1)
FT = [i * F1 for i in range(int(END * FPS) + 2)]
def eas(t, a, b, u, v): return u + (v - u) * sm((t - a) / (b - a))
# ================================================================ ukuran kolam (potongan di y = YC)
YC, YB = -1.5, 1.5; X0, X1 = -2.42, 3.2; CX0, CX1 = -3.58, -2.60; WL, FD = -.14, -1.38; OG = 60.0
# ---------------------------------------------------------------- mesin: fase tiupan
TP = 1.55                                                                 # satu tiup + buang
def miring(t): return 0.0 if t < S['S15'] else sm((t - T_MRG) / .9)
def lantai(x, t):
    u = miring(t); return FD + u * (-.03 - FD) * np.clip((x + .5) / (X1 + .5), 0, 1)
def kuat(t):                                                              # tinggi ombak mesin
    if t < S['S13']: return 0
    if t < S['S14']: return .11
    if t < S['S16']: return .13
    if t < S['S17']: return .18
    if t < S['S18']: return .12
    if t < S['S19']: return eas(t, T_KCG, S['S19'], .12, .22)
    if t < S['S20']: return eas(t, S['S19'], T_KLP, .22, .36)
    if t < S['S21']: return .32
    if t < S['S22']: return eas(t, S['S21'] + .2, S['S22'] - .2, .30, .02)
    if t < S['S24']: return .15
    return .13
_G = np.linspace(X0, X1, 181); _wT = 2 * math.pi / TP
def _theta(t):
    d = np.maximum(WL - lantai(_G, t), .05); k = _wT / np.sqrt(1.55 * d); return np.concatenate(([0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(_G))))
fase = lambda t: _wT * (t - S['S13'])
def riak(x, t): return .010 * np.sin(2.3 * x + 1.9 * t) + .007 * np.sin(-4.1 * x + 2.7 * t + 1)
def gema(x, t, x0, t0, A, c=1.5, L=.75, d=.55):                          # satu tendangan: riak menyebar dari x0
    if t < t0: return 0 * x
    r = np.abs(x - x0); q = r - c * (t - t0); return A * np.exp(-d * (t - t0)) * np.exp(-(q / (L * 1.3)) ** 2) * np.cos(2 * math.pi * q / L)
def punuk(x, t, t0, A, c=1.45, w=.50):                                    # satu ombak dari ruang angin
    if t < t0: return 0 * x
    return A * np.exp(-((x - (X0 - .4 + c * (t - t0))) / w) ** 2) * min(1, (t - t0) / .3)
TJM = T_BYR
def tinggi(x, t):                                                         # tinggi permukaan, x = array
    h = WL + riak(x, t)
    if t < S['S04']: return h + gema(x, t, -1.25, TJM, .17, 1.5, .8, 1.1)
    if t < S['S06']:
        for k, a in enumerate(DRG): h = h + punuk(x, t, a + .02, .17, 1.9, .38) - .5 * punuk(x, t, a + .30, .15, 1.9, .38)
        return h
    if t < S['S10']: return h
    if t < S['S11']: return h + punuk(x, t, T_KLR, .30, 1.6, .5)
    if t < S['S13']: return h
    A = kuat(t); A = A * (1 if t > S['S14'] else sm((t - S['S13']) / .8)); th = _theta(t); d = np.maximum(WL - lantai(_G, t), 0)
    a = A * np.minimum(np.maximum(1.25 / np.maximum(d, .05), 1) ** .25, .62 * d / max(A, 1e-3)); ph = th - fase(t) + 2.2; cur = np.clip(a / np.maximum(d, .03) - .18, 0, .5) * 1.7
    y = a * (np.sin(ph + cur * np.sin(ph)) * .85 + .15 * np.cos(2 * ph)); y = np.where(y > 0, y * 1.25, y * .8); return h + np.interp(x, _G, y)
def puncak(t):                                                            # posisi puncak yang lagi pecah
    if t < S['S15'] or miring(t) < .9: return []
    A = kuat(t); ph = _theta(t) - fase(t) + 2.2; d = np.maximum(WL - lantai(_G, t), 0); n0, n1 = math.ceil((ph[0] - math.pi / 2) / (2 * math.pi)), math.floor((ph[-1] - math.pi / 2) / (2 * math.pi)); out = []
    for n in range(n0, n1 + 1):
        x = float(np.interp(math.pi / 2 + 2 * math.pi * n, ph, _G)); dd = float(np.interp(x, _G, d)); q = A * 1.25 / max(dd, .03)
        if q > .48 and x < X1 - .12: out.append((x, min(1, (q - .48) / .25)))
    return out
def Zc(t):                                                                # air di dalam ruang angin
    if t < S['S10']: return WL
    if t < S['S11']: return eas(t, T_AIR, T_KLR + .5, WL, -.72)
    if t < S['S13']: return -.72 + .015 * math.sin(t * 9)
    if S['S13'] <= t < S['S14']:
        if t < T_BUA: return eas(t, T_TIU, T_BUA - .1, WL, -.70)
        if t < T_NPS: return eas(t, T_BUA, T_NPS - .05, -.70, WL + .05)
        return -.33 + .38 * math.cos((t - T_NPS) * 2 * math.pi / 1.5)
    A = kuat(t); return WL - .05 - (.10 + A * 1.3) * math.sin(fase(t) * 1.0 + .4)
def tiup(t):                                                              # 1 = angin masuk, 0 = angin dibuang, None = mesin mati
    if t < S['S10'] or S['S11'] <= t < S['S13']: return None
    if t < S['S11']: return 1
    if t < T_BUA: return 1
    if t < T_NPS: return 0
    return 1 if Zc(t + .05) < Zc(t) else 0
# ================================================================ tanah, kolam, ruang angin
N0 = set(bpy.data.objects)
box('TN_b', -80, 80, YC, YB + .15, -16, FD - .14, M_tnh); box('TN_r', X1 + .16, 80, YC, YB + .15, FD - .14, -.03, M_tnh); box('TN_l', -80, CX0 - .16, YC, YB + .15, FD - .14, -.03, M_tnh); box('TN_bk', -80, 80, YB + .15, 100, -16, -.03, M_tnh)
[box('TN_bn', -80, 80, YC - .004, YC, a, b, m) for a, b, m in ((-16, -5.2, M_bt_), (-2.75, -2.52, M_hal), (-4.05, -3.86, M_psr))]; random.seed(3)
for i in range(26): z = random.uniform(-4.0, -1.75); sphere('TN_bt', (random.uniform(-4.2, 4.2), YC, z), random.uniform(.05, .16), M_bt_, sy=.35, sz=.7, seg=14)
for _x, _z, _a in ((1.4, -3.3, 20), (-2.3, -3.55, -35)):
    _g = empty('TLG', (_x, YC - .01, _z)); _g.rotation_euler = (0, R(_a), 0); rbox('TL_a', (.42, .07, .075), (0, 0, 0), M_ksr, _g, .03); [sphere('TL_b', (sx * .22, 0, sz * .045), .06, M_ksr, sy=.7, seg=16, parent=_g) for sx in (-1, 1) for sz in (-1, 1)]
_g = lathe('GUCI', [(.001, 0), (.10, 0), (.19, .12), (.17, .26), (.08, .34), (.11, .40), (.07, .40), (.001, .30)], M_gen, None, (-.6, YC + .02, -3.35), 28); _g.rotation_euler = (0, R(24), 0)
[box('TN_g', a, b, YC, 3.4, -.03, .012, M_grs) for a, b in ((-80, -5.2), (4.9, 80))]; box('TN_g2', -80, 80, 3.4, 100, -.03, .010, M_grs)
box('DK_l', -5.2, CX0 - .16, YC, 3.4, -.03, .03, M_dek); box('DK_r', X1 + .16, 4.9, YC, 3.4, -.03, .03, M_dek); box('DK_b', CX0 - .16, X1 + .16, YB + .15, 3.4, -.03, .03, M_dek)
box('KL_d', CX0 - .16, X1 + .16, YC, YB + .15, FD - .14, FD, M_bpt); box('KL_dk', X0, X1, YC + .02, YB, FD, FD + .012, M_krm); box('KL_r', X1, X1 + .16, YC, YB, FD, .05, M_bpt); box('KL_rk', X1 - .012, X1, YC + .02, YB, FD, .03, M_krm); box('KL_b', CX0 - .16, X1 + .16, YB, YB + .15, FD, .05, M_bpt); box('KL_bk', X0, X1, YB - .012, YB, FD, .03, M_krm); box('KL_g', X0, X1, YB - .03, YB - .012, -.10, -.02, M_bir)
PLG = empty('PLUG'); box('PL_t', CX0 - .16, CX1, YC, YB + .15, FD - .002, -.03, M_tnh, parent=PLG); box('PL_d', CX0 - .16, CX1, YC, YB + .15, -.03, .03, M_dek, parent=PLG); box('PL_w', CX1, X0, YC, YB, FD, .05, M_bpt, parent=PLG); box('PL_k', X0, X0 + .012, YC + .02, YB, FD, .03, M_krm, parent=PLG); spans(PLG, [(0, T_BNG)])
RA = empty('RUANG'); KZ1 = 1.15                                          # ruang angin (beton)
box('RA_l', CX0 - .16, CX0, YC, YB, FD, KZ1, M_bpt, parent=RA); box('RA_lb', CX0, CX0 + .01, YC + .02, YB, FD, KZ1, M_dlm, parent=RA); box('RA_bk', CX0, CX1, .55, YB, FD, KZ1, M_dlm, parent=RA); box('RA_r', CX1, X0, YC, YB, -.80, KZ1, M_bpt, parent=RA); box('RA_rk', X0, X0 + .012, YC + .02, YB, -.80, .03, M_krm, parent=RA); box('RA_dd', CX0, X0, YC + .02, YB, FD, FD + .012, M_dlm, parent=RA)
LBU, LBI = (-3.50, -3.20), (-2.98, -2.68)                                 # lubang buang, lubang tiup
for a, b in ((CX0 - .16, LBU[0]), (LBU[1], LBI[0]), (LBI[1], X0)): box('RA_t', a, b, YC, YB, KZ1, KZ1 + .15, M_bpt, parent=RA)
box('RA_t2', LBU[0], LBI[1], -.70, YB, KZ1, KZ1 + .15, M_bpt, parent=RA)
[cyl('RA_j', (X0 - .09, -1.42 + k * .20, FD), .016, FD * 0 + .58, M_bja, seg=10, parent=RA) for k in range(15)]; rbox('RA_p', (.06, 2.2, .30), (X0 + .03, .1, .78), M_bir, RA, .01)
key(RA, 'scale', 0, Z, ip='CONSTANT'); key(RA, 'scale', T_BNG, (1, 1, .02), ip='SINE', ease='EASE_OUT'); key(RA, 'scale', T_BNG + .55, (1, 1, 1.05), ip='SINE'); key(RA, 'scale', T_BNG + .70, (1, 1, 1), ip='CONSTANT'); RA.location = (0, 0, FD)
for o in RA.children: o.location.z -= FD
TTP = box('TUTUP', LBU[0] - .01, LBU[1] + .01, YC, -.68, KZ1 - .01, KZ1 + .16, M_bjt); spans(TTP, [(T_BNG + .6, T_PTU)])
CRB = empty('CEROBONG'); [box('CR_a', a, b, YC + .02, -.70, KZ1 + .15, KZ1 + .62, M_bjt, parent=CRB) for a, b in ((LBU[0] - .05, LBU[0]), (LBU[1], LBU[1] + .05))]; box('CR_b', LBU[0] - .05, LBU[1] + .05, -.70, -.65, KZ1 + .15, KZ1 + .62, M_bjt, parent=CRB); popin(CRB, T_PTU)
# blower: rumah keong + kipas menghadap kamera
BL = empty('BLOWER', (-2.83, -1.12, KZ1 + .15)); RB = .50; HB = .92
[box('BL_s', a, b, -.36, .42, 0, .55, M_bir, parent=BL) for a, b in ((-.20, -.15), (.15, .20))]; box('BL_sb', -.20, .20, .40, .44, 0, .6, M_bir, parent=BL); cincin('BL_r', RB - .05, RB, HB * 0 - .30, .36, M_bir, BL).location.z = HB; cylY('BL_bk', (0, .34, HB), RB - .02, .04, M_bjt, BL, 48); torus('BL_t', RB - .02, .035, M_kun, BL, (0, -.31, HB))
ROT = empty('ROTOR', (0, -.05, HB), BL); cylY('RO_h', (0, -.03, 0), .10, .26, M_kun, ROT, 28)
for k in range(7): g = empty('RO_g', (0, 0, 0), ROT); g.rotation_euler = (0, R(k * 360 / 7), 0); q = rbox('RO_b', (.145, .16, .31), (0, 0, .25), M_orn if k % 2 else M_pth, g, .02); q.rotation_euler = (0, 0, R(34))
rbox('BL_m', (.34, .30, .30), (.62, .05, .40), M_bjt, BL, .04); rbox('BL_mk', (.05, .32, .32), (.62, .05, .40), M_kun, BL, .01); rbox('BL_kk', (.80, .5, .05), (.45, .05, .22), M_bja, BL, .01)
mv(BL, 'location', [(0, (-2.83, -1.12, 6.5)), (T_KPS - .30, (-2.83, -1.12, 6.5)), (T_KPS + .12, (-2.83, -1.12, KZ1 + .11)), (T_KPS + .24, (-2.83, -1.12, KZ1 + .20)), (T_KPS + .34, (-2.83, -1.12, KZ1 + .15))]); key(BL, 'scale', 0, Z, ip='CONSTANT'); key(BL, 'scale', T_KPS - .30, (1, 1, 1), ip='CONSTANT')
# katup: dua pintu, gantian
def pintu(nm, lb, s_): g = empty(nm, (lb[0] if s_ > 0 else lb[1], -1.10, KZ1 + .075)); rbox(nm + 'a', (.30, .76, .045), (s_ * .15, 0, 0), M_orn, g, .01); popin(g, T_KTP if nm == 'KT1' else T_KTP + .12); q = cylY(nm + 'b', (0, 0, 0), .035, .80, M_kun, g, 16); return g
KT1 = pintu('KT1', LBI, 1); KT2 = pintu('KT2', LBU, -1)
# lantai miring
MRm = bpy.data.meshes.new('mr'); xs_ = np.linspace(-.5, X1, 2); MRm.from_pydata([(-.5, YC + .003, FD), (X1, YC + .003, FD), (X1, YC + .003, FD + .01), (-.5, YC + .003, FD + .01), (X1, YB - .013, FD + .01), (-.5, YB - .013, FD + .01)], [], [(0, 1, 2, 3), (3, 2, 4, 5)]); MRm.materials.append(M_bpt); MRm.materials.append(M_krm); MRm.polygons[1].material_index = 1; MRO = bpy.data.objects.new('MIRING', MRm); col.objects.link(MRO); spans(MRO, [(T_MRG, END + 1)])
# ---------------------------------------------------------------- air: mesh dihitung tiap frame di lokasi(t)
NX = 180; XS = np.linspace(X0, X1, NX); NY = 9; YS = np.linspace(YC + .004, YB - .012, NY)
def bidang(nm, nx, ny, m):
    me = bpy.data.meshes.new(nm); me.from_pydata([(0, 0, 0)] * (nx * ny), [], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = link(bpy.data.objects.new(nm, me), m); o.visible_shadow = False; return o
AA = bidang('AIR_atas', NX, NY, M_at); AD = bidang('AIR_depan', NX, 2, M_ad); AG = bidang('AIR_garis', NX, 2, M_grz); CA = bidang('AIR_ca', 2, 2, M_at); CD = bidang('AIR_cd', 2, 2, M_ad); CG = bidang('AIR_cg', 2, 2, M_grz); CL = bidang('AIR_cl', 2, 2, M_ad)
def isi(o, P_): o.data.vertices.foreach_set('co', np.asarray(P_, dtype=np.float32).ravel()); o.data.update()
def petak(x0, x1, z0, z1, y): return [(x0, y, z0), (x1, y, z0), (x0, y, z1), (x1, y, z1)]
BSA = []; random.seed(8)
for i in range(190): o = sphere('BUSA', (0, -300, -9), random.uniform(.030, .075), M_bus, seg=12); o.visible_shadow = False; BSA.append((o, random.uniform(-1, 1), random.uniform(YC + .05, YB - .1), random.uniform(0, 1), random.uniform(0, 6)))
CPR = []
def cipratan(t0, x, y, n, v, sd=1, z=WL, vx=.9):                          # butiran air terbang
    rr = random.Random(sd)
    for i in range(n): o = sphere('CPR', (0, -300, -9), rr.uniform(.02, .055), M_grz, seg=10); o.visible_shadow = False; CPR.append((o, t0 + rr.uniform(0, .07), (x + rr.uniform(-.16, .16), y + rr.uniform(-.16, .16), z), (rr.gauss(0, vx), rr.gauss(0, vx * .7), v * rr.uniform(.5, 1.1))))
cipratan(TJM, -1.60, -.55, 55, 3.9, 2, WL, 1.0); cipratan(TJM, -.85, -.55, 55, 3.9, 3, WL, 1.0)
# angin: butiran jalan di saluran
ANG = []; random.seed(5)
for i in range(44): o = rbox('ANGIN', (.035, .035, random.uniform(.12, .22)), (0, -300, -9), M_ang, None, .017); o.visible_shadow = False; ANG.append((o, random.uniform(0, 1), random.uniform(-.10, .10), random.uniform(-1.42, -.85), i % 2))
# panah di dalam ruang
def pn(nm, a, b, r_, sp, m=M_pnh, per=.5): g = arrow(nm, a, b, r_, m); spans(g, sp); return g
pn('PN_a', (-2.83, YC - .10, .95), (-2.83, YC - .10, .35), .050, [(S['S10'] + .05, T_JDO), (T_TIU, T_BUA)]); pn('PN_b', (-3.10, YC - .10, -.30), (-3.10, YC - .10, -.85), .050, [(T_AIR, T_JDO), (T_TIU, T_BUA)]); pn('PN_c', (-2.95, YC - .10, -1.08), (-1.95, YC - .10, -1.08), .055, [(T_KLR, T_JDO), (T_TIU + .15, T_BUA)]); pn('PN_d', (-3.35, YC - .10, .45), (-3.35, YC - .10, 1.05), .050, [(T_BUA, T_NPS)]); pn('PN_e', (-3.10, YC - .10, -.85), (-3.10, YC - .10, -.30), .050, [(T_BUA, T_NPS)]); pn('PN_f', (-1.95, YC - .10, -1.08), (-2.95, YC - .10, -1.08), .055, [(T_BUA + .1, T_NPS)])
pn('PN_g', (-1.35, YC - .12, -1.08), (-2.25, YC - .12, -1.08), .060, [(T_BLG + .15, S['S09'])]); pn('PN_h', (.1, YC - .10, FD + .22), (2.75, YC - .10, -.22), .050, [(T_DGK, S['S16'])])
PK1 = arrow('PK1', (0, 0, 0), (.34, 0, 0), .030, M_mrh); PK2 = arrow('PK2', (0, 0, 0), (.62, 0, 0), .036, M_kun)
# ================================================================ kampung + isi kolam umum
def rumah(x, y, w, d, h, mw, nm='LR'):
    rbox(nm + '_r', (w, d, h), (x, y + d / 2, h / 2), mw, None, .05); prism_yz(nm + '_at', [(y - .7, h - .05), (y + d / 2, h + 1.3), (y + d + .7, h - .05), (y + d / 2, h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen); rbox(nm + '_p', (.9, .08, 1.85), (x, y - .02, .92), M_kay)
    for dx in (-w * .32, w * .32): rbox(nm + '_k', (1.05, .08, 1.0), (x + dx, y - .02, 1.40), M_pth); rbox(nm + '_kc', (.88, .08, .82), (x + dx, y - .04, 1.40), M_kac); rbox(nm + '_kp', (.05, .10, .82), (x + dx, y - .05, 1.40), M_pth)
rumah(-5.2, 9.0, 4.8, 3.6, 2.5, M_ptx); rumah(.6, 10.4, 5.0, 3.6, 2.6, M_hj); rumah(6.6, 9.4, 4.9, 3.6, 2.5, M_ptx); rumah(-11.6, 9.8, 5.2, 3.6, 2.5, M_hj); rumah(12.9, 10, 5.4, 3.6, 2.6, M_hj)
for f, x, y, r_, s in (('CommonTree_1', -5.9, 5.4, 1, .85), ('CommonTree_3', 5.8, 6.0, .3, .9), ('CommonTree_5', -9.4, 15, 2.2, 1.5), ('CommonTree_2', 9.4, 15, .6, 1.5), ('CommonTree_1', 15, 16, .7, 1.7), ('CommonTree_2', -1.9, 16, .5, 1.3), ('Bush_Common', -4.6, 4.3, 1.1, .6), ('Bush_Common_Flowers', -3.2, 4.4, .4, .55), ('Bush_Common_Flowers', 4.3, 4.3, 2.3, .55), ('Bush_Common', 2.9, 4.5, .8, .5), ('Bush_Common', .4, 4.5, .2, .45)): nat(f, (x, y, 0), r_, s)
random.seed(12)
for i in range(40): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.uniform(-7.5, 7.5), random.uniform(3.6, 7.5), 0), random.uniform(0, 6), random.uniform(.25, .42))
for i in range(25): rbox('PG_a', (.16, .05, .80), (-6.0 + i * .50, 3.75, .42), M_pth, None, .02)
[rbox('PG_h', (12.4, .04, .07), (0, 3.78, z), M_pth, None, .01) for z in (.30, .62)]
def payung(x, y, m, s=1.0, t=None):
    g = empty('PYG', (x, y, .03)); cyl('PY_t', (0, 0, 0), .025, 1.75 * s, M_pth, seg=12, parent=g); n = 8
    for k in range(n): q = putar('PY_k', [(.001, 2.0 * s), (.45 * s, 1.88 * s), (.85 * s, 1.58 * s), (.84 * s, 1.55 * s), (.44 * s, 1.85 * s), (.001, 1.96 * s)], k * 45, k * 45 + 45, m if k % 2 else M_pth, g, None, 48)
    t and popin(g, t); return g
def ranjang(x, y, a, m, t=None):
    g = empty('RJG', (x, y, .03)); g.rotation_euler = (0, 0, R(a)); rbox('RJ_a', (.46, .85, .06), (0, 0, .26), m, g, .02); q = rbox('RJ_b', (.46, .50, .06), (0, .58, .43), m, g, .02); q.rotation_euler = (R(42), 0, 0); [cyl('RJ_k', (sx * .19, sy, 0), .02, .25, M_pth, seg=8, parent=g) for sx in (-1, 1) for sy in (-.36, .36)]; t and popin(g, t)
payung(2.65, 2.75, M_mrh); ranjang(1.85, 2.5, -14, M_bir); ranjang(3.55, 2.5, 12, M_tos); payung(-4.35, 2.5, M_kun, .9, S['S13']); payung(4.25, 1.4, M_tos, .85, S['S15'] + .1); ranjang(4.2, .2, 20, M_orn, S['S15'] + .2)
rbox('KT_a', (.55, .40, .34), (.95, 2.75, .20), M_mrh, None, .03); rbox('KT_b', (.58, .43, .07), (.95, 2.75, .40), M_pth, None, .02)             # kotak es
sphere('BOLA_p', (.35, 2.35, .19), .16, M_pth, seg=28); torus('BOLA_g', .150, .025, M_mrh, None, (.35, 2.35, .19)); q = torus('BOLA_g', .150, .025, M_bir, None, (.35, 2.35, .19)); q.rotation_euler = (0, 0, R(90))
SP = empty('SPANDUK', (0, 0, 0)); [cyl('SP_t', (x, 3.3, 0), .05, 2.95, M_kay, seg=12, parent=SP) for x in (-2.05, 2.05)]; rbox('SP_a', (4.0, .03, .62), (0, 3.28, 2.55), M_bir, SP, .01); spans(SP, [(S['S23'], END + 1)]); tx('KOLAM OMBAK WARGA', .34, M_kun, SP, (0, 3.255, 2.53), ex=.006)
for y, z0, sg, t in ((3.1, 2.7, .30, S['S13']),):
    g = empty('LH', (0, 0, 0)); ps = [(-4.6 + i * .46, y, z0 - sg * math.sin(math.pi * ((i % 10) / 10))) for i in range(21)]; tube('LH_k', ps, .010, M_hit, g); [cyl('LH_t', (x, y, 0), .04, z0 + .1, M_pth, seg=12, parent=g) for x in (-4.6, 0, 4.6)]
    for i, p in enumerate(ps): me = prismp('LH_b', [(-.10, 0), (.10, 0), (0, -.22)], -.006, .006, (M_mrh, M_kun, M_hjb, M_bir, M_pnk)[i % 5], (0, 0), g); me.location = p
    spans(g, [(t, S['S23'])])
# panel: putaran + tombol merah
PN = empty('PANEL', (-1.05, 1.98, .03)); rbox('PN_t', (.12, .12, .55), (0, .06, .27), M_bja, PN, .01); rbox('PN_k', (.42, .14, .80), (0, .05, .92), M_bjt, PN, .03); rbox('PN_f', (.37, .02, .74), (0, -.025, .92), M_pth, PN, .01); popin(PN, S['S13'])
DIAL = empty('DIAL', (0, -.045, 1.10), PN); cylY('DL_a', (0, 0, 0), .095, .05, M_ink2, DIAL, 36); rbox('DL_b', (.022, .03, .085), (0, -.035, .045), M_orn, DIAL, .005); [rbox('DL_g', (.012, .01, .03), (.125 * math.sin(R(a)), -.040, 1.10 + .125 * math.cos(R(a))), M_mrh if a > 60 else M_ink2, PN, .002) for a in (-120, -80, -40, 0, 40, 80, 120)]; mv(DIAL, 'rotation_euler', [(0, (0, R(-60), 0)), (T_KCG - .1, (0, R(-60), 0)), (T_KCG + .55, (0, R(115), 0)), (S['S22'], (0, R(115), 0)), (S['S22'] + .1, (0, R(-50), 0))])
TBL = empty('TOMBOL', (0, -.04, .76), PN); cylY('TB_b', (0, 0, 0), .105, .03, M_kun, TBL, 40); TBM = cylY('TB_m', (0, -.035, 0), .078, .06, M_mrh, TBL, 40); tx('MATI', .075, M_ink2, PN, (0, -.040, .610))
T_TKN = T_TMB + .05; mv(TBM, 'delta_location', [(0, (0, 0, 0)), (T_TKN - .08, (0, 0, 0)), (T_TKN + .06, (0, .03, 0)), (S['S22'], (0, .03, 0)), (S['S22'] + .1, (0, 0, 0))])
# seluncuran + papan pilihan (S24)
SL = empty('SLN', (2.55, 2.9, 0)); hx = [(.62 * math.cos(R(-60 + k * 20)), .55 * math.sin(R(-60 + k * 20)), 3.1 - k * .078) for k in range(33)]; hx = [(h[0] - .1, h[1] + .35, h[2]) for h in hx] + [(-.25, -.85, .32), (-.33, -1.50, .22)]; tube('SL_a', hx, .23, M_pnk, SL, 8); [cyl('SL_t', (x, y, 0), .05, 3.1, M_pth, seg=12, parent=SL) for x, y in ((.1, .35), (.75, 1.0))]; rbox('SL_p', (1.0, .9, .07), (.35, .55, 3.12), M_kun, SL, .02); popin(SL, S['S24'] + .02, None, .3)
for nm, x, m, t in (('OMBAK', -.66, M_bir, W('S24', 'tim', 1, .05)), ('SELUNCURAN', .66, M_pnk, W('S24', 'tim', 2, .05))): g = empty('PLH', (x, 1.98, .03)); rbox('PH_t', (.06, .05, 1.45), (0, .03, .72), M_kay, g, .01); rbox('PH_a', (.92, .05, .36), (0, 0, 1.58), m, g, .03); tx(nm, .205 if nm == 'OMBAK' else .145, M_pth, g, (0, -.032, 1.575), ex=.006); popin(g, t, T_TLS)
# papan dorong (S04-S06)
DRG = T_MJ; PAPX = [(0, -2.00), (S['S04'], -2.00)]
for a, b in zip(T_MJ, T_MD): PAPX += [(a, -2.02), (a + .28, -1.74), (b, -1.74), (b + .28, -2.02)]
_t = S['S05'] - .05; DRG = list(T_MJ)
while _t < S['S06'] - .9: DRG.append(_t); PAPX += [(_t, -2.02), (_t + .28, -1.74), (_t + .42, -1.74), (_t + .72, -2.02)]; _t += .85
PAP = empty('PAPAN', (-2.0, -.40, 0)); [rbox('PP_a', (.06, .50, 1.35), (0, -.52 + k * .52, -.35), M_pp[k], PAP, .01) for k in range(3)]; [rbox('PP_b', (.05, 1.5, .09), (-.05, 0, z), M_kyt, PAP, .01) for z in (-.75, .15)]; [tube('PP_g', [(-.04, s_ * .2, .15), (-.40, s_ * .2, .55), (-.80, s_ * .17, .70)], .022, M_kay, PAP) for s_ in (-1, 1)]; tube('PP_h', [(-.80, -.26, .70), (-.80, .26, .70)], .026, M_kay, PAP); mv(PAP, 'location', [(t, (x, -.40, 0)) for t, x in PAPX]); spans(PAP, [(T_PAP, S['S06'])])
PPJ = empty('PAPANJ', (-1.9, -.5, WL + .03)); [rbox('PJ_a', (1.35, .5, .06), (0, -.52 + k * .52, 0), M_pp[k], PPJ, .01) for k in range(3)]; PPJ.rotation_euler = (0, 0, R(24)); spans(PPJ, [(S['S06'], S['S08'])])
# gelembung mimpi pantai (S03)
GM = empty('MIMPI', (1.30, .1, 1.50)); M_gm = new_mat('gmb', (.80, .94, 1), .9, emit=.45); cylY('GM_a', (0, .10, 0), .66, .04, M_pth, GM, 56); cylY('GM_b', (0, .07, 0), .61, .04, M_gm, GM, 56); [sphere('GM_c', v, r_, M_pth, sy=.4, seg=20, parent=GM) for v, r_ in (((-.52, .05, -.66), .10), ((-.66, .05, -.86), .06))]
prismp('GM_l', [(-.57, -.2)] + [(-.57 + k * .057, -.02 + .035 * math.sin(k * 1.3)) for k in range(21)] + [(.57, -.2), (.44, -.41), (.2, -.56), (-.2, -.56), (-.44, -.41)], -.02, .03, M_bir, (0, 0), GM); prismp('GM_p', [(-.44, -.40), (-.50, -.26), (-.2, -.17), (.15, -.25), (.38, -.45), (.2, -.56), (-.2, -.56)], -.05, -.02, M_psr, (0, 0), GM); tube('GM_k', [(-.25, -.05, -.22), (-.20, -.05, .0), (-.10, -.05, .18)], .025, M_kyt, GM)
for a in (-170, -135, -60, -20, 20, 55): q = sphere('GM_d', (-.10 + .13 * math.cos(R(a)), -.06, .20 + .07 * math.sin(R(a + 90)) * 0 + .09 * math.sin(R(a))), .14, M_dau, sz=.28, sy=.2, seg=16, parent=GM); q.rotation_euler = (0, R(-a), 0)
sphere('GM_s', (.28, -.02, .28), .11, M_kun, sy=.3, seg=24, parent=GM); popin(GM, W('S03', 'pengen', 1, .1), S['S04'])
# ban pelampung
def ban(nm, m):
    g = empty(nm); torus(nm + 'a', .38, .155, m, g, (0, 0, 0)).rotation_euler = (R(90), 0, 0); [setattr(rbox(nm + 'b', (.11, .34, .34), (.38 * math.cos(a), .38 * math.sin(a), 0), M_pth, g, .15), 'rotation_euler', (0, 0, a)) for a in (.4, 1.97, 3.54, 5.11)]; return g
BE, BR = ban('BNE', M_pnk), ban('BNR', M_bir)
# sakit pinggang: bintang merah
SKT = empty('SAKIT', (0, 0, 0)); [setattr(prismp('SK_a', [(0, .03), (.05, .17), (.02, .17), (.07, .32), (-.04, .15), (.0, .15), (-.04, .03)], -.012, .012, M_mrh, (0, 0), SKT), 'rotation_euler', (0, R(a), 0)) for a in (-45, -90, -135)]; SKT.location = (-3.30, -.56, .66); spans(SKT, [(T_PGG + k * .3, T_PGG + k * .3 + .2) for k in range(int(max(1, (S['S07'] - T_PGG) / .3)))])
# daun terbang (S07)
DN = []; random.seed(14)
for i in range(26): o = sphere('DAUN', (0, -300, -9), .055, M_dau if i % 3 else M_kun, sy=.5, sz=.16, seg=12); DN.append((o, random.uniform(0, 1), random.uniform(-1.1, 1.0), random.uniform(.3, 2.3), random.uniform(0, 6)))
GA = []
for i in range(9): c_ = tube('GUST', [(k * .16, 0, .05 * math.sin(k * .8 + i)) for k in range(9)], .013, M_ang); c_.visible_shadow = False; GA.append((c_, random.uniform(0, 1), random.uniform(-1.2, .8), .35 + i * .22))
LOK_A = [o for o in bpy.data.objects if o not in N0]
# ================================================================ Jerman, kolam ombak tua (S22)
N1 = set(bpy.data.objects)
[box('JR_tp', a, b, -9, 90, -.5, .0, M_grs) for a, b in ((OG - 45, OG - 4.3), (OG + 4.3, OG + 45))]; box('JR_tb', OG - 4.3, OG + 4.3, 11, 90, -.5, 0, M_grs); [box('JR_d', a, b, .6, 7.2, -.5, .03, M_kay) for a, b in ((OG - 4.3, OG - 3.0), (OG + 3.0, OG + 4.3))]; box('JR_db', OG - 4.3, OG + 4.3, 7.2, 11, -.5, .03, M_kay); box('JR_df', OG - 4.3, OG + 4.3, -9, .6, -.5, .03, M_kay); box('JR_ds', OG - 3.2, OG + 3.2, .6, 7.3, -1.6, -1.5, M_krm)
JA = bidang('AIR_jr', 60, 60, M_at); JX = np.linspace(OG - 3.0, OG + 3.0, 60); JY = np.linspace(.58, 7.22, 60); JGX, JGY = np.meshgrid(JX, JY)
M_hju = tex_mat('kayu_hijau', (.20, .46, .36), (.14, .36, .28), .8, 4, .15, 'wave'); rbox('JR_r', (6.2, 2.6, 2.5), (OG, 9.4, 1.25), M_ptx, None, .03)
for k in range(9): rbox('JR_v', (.12, .06, 2.4), (OG - 3.0 + k * .75, 8.07, 1.25), M_hju, None, .01)
rbox('JR_h', (6.3, .08, .14), (OG, 8.06, 2.45), M_hju, None, .01); rbox('JR_h', (6.3, .08, .12), (OG, 8.06, 1.25), M_hju, None, .01); prism_yz('JR_at', [(7.7, 2.4), (9.4, 3.7), (11.1, 2.4), (9.4, 3.5)], OG - 3.5, OG + 3.5, M_gen); rbox('JR_m', (1.5, 1.4, 1.9), (OG, 8.9, 3.4), M_ptx, None, .03); prismp('JR_ma', [(OG - 1.0, 4.25), (OG, 5.3), (OG + 1.0, 4.25)], 8.0, 9.8, M_gen)
cylY('JR_jm', (OG, 8.16, 3.72), .42, .06, M_pth, None, 40); [rbox('JR_ja', (.04, .03, L_), (OG + dx, 8.10, 3.72 + dz), M_ink2, None, .005) for L_, dx, dz in ((.28, 0, .13),)]; rbox('JR_jb', (.20, .03, .04), (OG + .09, 8.10, 3.72), M_ink2, None, .005); rbox('JR_s', (2.7, .06, .62), (OG, 7.05, 2.42), M_ink2, None, .02); [rbox('JR_sk', (.07, .07, .6), (OG + x, 7.12, 1.9), M_hju, None, .01) for x in (-.9, .9)]; tx('SEJAK 1912', .42, M_kun, None, (OG, 7.01, 2.40), ex=.006)
JP = empty('JPL', (OG, 6.5, 0)); [(rbox('JP_a', (1.5, .8, .55), (s_ * 1.0, 0, .05), M_kyt, JP, .05), cyl('JP_b', (s_ * 1.0, 0, .3), .06, 1.1, M_bjt, seg=14, parent=JP)) for s_ in (-1, 1)]; JRD = []
for s_ in (-1, 1): g = empty('JRD', (OG + s_ * 1.0, 7.0, 1.55)); cincin('JR_w', .40, .48, -.04, .04, M_bjt, g); [setattr(rbox('JR_ws', (.05, .05, .84), (0, 0, 0), M_mrh, g, .01), 'rotation_euler', (0, R(a), 0)) for a in (0, 60, 120)]; cylY('JR_wh', (0, 0, 0), .09, .14, M_kun, g, 20); JRD.append(g)
[rbox('JR_bt', (.10, .10, 1.9), (OG + x, 7.25, .9), M_hju, None, .01) for x in (-1.75, -.25, .25, 1.75)]; rbox('JR_br', (3.9, .12, .12), (OG, 7.2, 1.55), M_hju, None, .01)
for x in (-3.6, 3.6): cyl('JR_tb', (OG + x, 6.8, 0), .04, 3.5, M_pth, seg=12); [rbox('JR_bd', (.85, .02, .18), (OG + x + .45, 6.8, 3.35 - k * .18), m, None, .003) for k, m in enumerate((M_hit, M_mrh, M_kun))]
for f, x, y, s in (('Pine_1', -5.6, 9, 1.0), ('Pine_2', 5.8, 9.5, 1.0), ('Pine_3', -8, 14, 1.4), ('Pine_1', 8.5, 15, 1.4), ('Pine_2', -3.2, 17, 1.5), ('Pine_3', 3.4, 18, 1.5), ('Bush_Common_Flowers', -5.0, 4, .6), ('Bush_Common_Flowers', 5.0, 4.5, .6)): nat(f, (OG + x, y, 0), x, s)
LOK_J = [o for o in bpy.data.objects if o not in N1]
# ================================================================ tokoh
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
inc('anim_kit.py', globals()); DDK = [(0, END - .05)]; inc('tokoh_kit.py', globals())
RT = Tokoh(2, (.42, .55, .50), (.20, .16, .13), (.22, .13, .08)); h2 = RT.J['head']; KPC = [(.262, -.03), (.258, .10), (.235, .155), (.10, .165), (.001, .165)]; PC = empty('PECI', (0, .02, .10), h2); lathe('PC_a', KPC, M_hit, PC, (0, 0, 0), 44); [torus('KCM', .066, .0085, M_hit, h2, (s_ * .088, -.250, .012)) for s_ in (-1, 1)]; tube('KCM_b', [(-.024, -.262, .018), (.024, -.262, .018)], .007, M_hit, h2, 3); [tube('KCM_t', [(s_ * .152, -.235, .02), (s_ * .235, -.08, .03), (s_ * .245, .02, .03)], .007, M_hit, h2, 3) for s_ in (-1, 1)]
sp2 = RT.J['spine']; rbox('RT_n', (.13, .010, .042), (.062, -.163, .225), M_pth, sp2, .004); tx('PAK RT', .034, M_ink2, sp2, (.062, -.170, .2235)); [sphere('RT_k', (-.012, -.164, z), .009, M_pth, seg=10, parent=sp2) for z in (.12, .19, .26)]
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')) and o.name.endswith(('.001', '.002')) and len(o.name.split('.')) == 2: o.hide_render = True
AWAY = (0, -60)
POS.update({
 'melongo': dict(shL=(0, 10, 0), shR=(0, -10, 0), elL=(-8, 0, 0), elR=(-8, 0, 0), neck=(2, 0, 0), spine=(3, 0, 0)), 'mikir': dict(shR=(-62, 22, 0), elR=(-112, 0, -20), shL=(-30, 0, 0), elL=(-80, 0, 50), spine=(3, 0, 0), neck=(-6, 8, 0)), 'satujari': dict(shR=(-120, -24, 0), elR=(-52, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), neck=(0, 5, 0)),
 'dudukban': dict(shL=(-30, 62, 0), shR=(-30, -62, 0), elL=(-34, 0, 0), elR=(-34, 0, 0), hipL=(-78, 10, 0), hipR=(-78, -10, 0), knL=(46, 0, 0), knR=(46, 0, 0), spine=(-10, 0, 0), neck=(8, 0, 0), pz=-.30),
 'lesehan': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-88, 14, 0), hipR=(-88, -14, 0), knL=(8, 0, 0), knR=(8, 0, 0), spine=(4, 0, 0), pz=-.375),
 'ancang': dict(shL=(40, 20, 0), shR=(40, -20, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), hipL=(-70, 0, 0), hipR=(-70, 0, 0), knL=(95, 0, 0), knR=(95, 0, 0), spine=(24, 0, 0), neck=(-10, 0, 0), pz=-.15),
 'lompat': dict(shL=(-30, 140, 0), shR=(-30, -140, 0), elL=(-15, 0, 0), elR=(-15, 0, 0), hipL=(-60, 8, 0), hipR=(-18, -8, 0), knL=(70, 0, 0), knR=(50, 0, 0), spine=(4, 0, 0)), 'lompat2': dict(shL=(-50, 110, 0), shR=(-50, -110, 0), elL=(-35, 0, 0), elR=(-35, 0, 0), hipL=(-95, 8, 0), hipR=(-95, -8, 0), knL=(105, 0, 0), knR=(105, 0, 0), spine=(14, 0, 0)),
 'lariA': dict(shL=(-50, 8, 0), shR=(40, -8, 0), elL=(-80, 0, 0), elR=(-80, 0, 0), hipL=(30, 0, 0), knL=(50, 0, 0), hipR=(-55, 0, 0), knR=(50, 0, 0), spine=(10, 0, 0)), 'lariB': dict(shR=(-50, -8, 0), shL=(40, 8, 0), elL=(-80, 0, 0), elR=(-80, 0, 0), hipR=(30, 0, 0), knR=(50, 0, 0), hipL=(-55, 0, 0), knL=(50, 0, 0), spine=(10, 0, 0)),
 'renang': dict(shL=(-50, 74, 0), shR=(-50, -74, 0), elL=(-30, 0, 0), elR=(-30, 0, 0), hipL=(-20, 6, 0), hipR=(10, -6, 0), knL=(40, 0, 0), knR=(30, 0, 0), spine=(-4, 0, 0)), 'encok': dict(shL=(34, 26, 0), shR=(34, -26, 0), elL=(-62, -46, 0), elR=(-62, 46, 0), spine=(26, 0, 0), neck=(-16, 8, 0), hipL=(-12, 6, 0), hipR=(-12, -6, 0), knL=(18, 0, 0), knR=(18, 0, 0), pz=-.012),
 'teriak': dict(shL=(-84, -6, 0), shR=(-84, 6, 0), elL=(-98, 0, 16), elR=(-98, 0, -16), hipL=(0, 8, 0), hipR=(0, -8, 0), spine=(8, 0, 0), neck=(-6, 0, 0)), 'terbang': dict(shL=(-30, 130, 0), shR=(-30, -120, 0), elL=(-20, 0, 0), elR=(-20, 0, 0), hipL=(-70, 24, 0), hipR=(-30, -24, 0), knL=(40, 0, 0), knR=(60, 0, 0), spine=(-10, 8, 0)), 'putarA': dict(shL=(8, 38, 0), shR=(8, -38, 0), elL=(-10, -88, 0), elR=(-10, 88, 0), spine=(0, 14, 0), neck=(0, -12, 0)), 'putarB': dict(shL=(8, 38, 0), shR=(8, -38, 0), elL=(-10, -88, 0), elR=(-10, 88, 0), spine=(0, -14, 0), neck=(0, 12, 0)),
})
DB = POS['dudukban']
POS.update(bG=dict(DB, shL=(-20, 130, 0), shR=(-20, -130, 0)), bGa=dict(DB, shL=(-20, 140, 0), shR=(-20, -116, 0), spine=(-10, 8, 0)), bMohon=dict(DB, shL=(-62, 20, 0), shR=(-62, -20, 0), elL=(-88, 0, -30), elR=(-88, 0, 30), neck=(0, 9, 0)), bMales=dict(DB, shL=(-58, 20, 0), elL=(-112, 0, 22), shR=(-20, -40, 0), neck=(4, 12, 0)), bTunjuk=dict(DB, shR=(-112, -22, 0), elR=(-50, 0, 0), neck=(4, 6, 0)), bGede=dict(DB, shL=(-60, 96, 0), shR=(-60, -96, 0), elL=(-10, 0, 0), elR=(-10, 0, 0)), bPegang=dict(DB, shL=(-20, 38, 0), shR=(-20, -38, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(-2, 0, 0)), bDadah=dict(DB, shR=(-10, -150, 0), elR=(-10, 0, 30)), bDadah2=dict(DB, shR=(-10, -150, 0), elR=(-10, 0, -20)))
def bolak(f, a, b, p, q, d=.3):
    t = a; k = 0
    while t < b: f(t, p if k % 2 == 0 else q); t += d; k += 1
def omong(X, a, b):
    t = a; k = 0; MUTE.append((a, b, 'senyum'))
    while t < b - .05: TK['face_set'](X.F, 'mulut', t, ('mulut_buka', 'mulut_datar', 'mulut_o', 'mulut_datar')[k % 4]); t += .11; k += 1
    TK['face_set'](X.F, 'mulut', b, 'mulut_senyum')
def w_(t, p, xy, head=0, z=0.0, mata='buka'): cut(t, p, xy, head, z); eye(max(t, 0), mata)
def em(t, p, m='buka', mu='senyum'): EM.cut(t, p, EXY, -8, 0.0); EM.muka(max(t, 0), m, mu)
def rt(t, p, m='buka', mu='datar', xy=None): RT.cut(t, p, xy or RXY, -16, 0.0); RT.muka(max(t, 0), m, mu)
EXY, RXY = (.55, -.35), (1.95, .25); PW = (-1.52, 1.98); DEK = .03
em(0, 'bPegang', 'buka', 'datar'); rt(0, 'diri', xy=AWAY)
# S01: lari, loncat, byur
T_LC = T_BYR - .95; w_(0, 'lariA', (-4.1, -.45), 84, DEK, 'senang'); bolak(raw, .12, T_LC - .2, 'lariB', 'lariA', .13); raw(T_LC - .12, 'ancang'); raw(T_LC + .06, 'ancang'); raw(T_LC + .24, 'lompat'); raw(T_BYR - .25, 'lompat2'); raw(T_BYR, 'lompat2'); rw = J['root']
key(rw, 'location', 0, (-4.1, -.45, DEK), ip='LINEAR'); key(rw, 'location', T_LC - .12, (-2.95, -.45, DEK), ip='CONSTANT'); nL = 14
for k in range(nL + 1): u = k / nL; key(rw, 'location', T_LC + .06 + (T_BYR + .04 - T_LC - .06) * u, (-2.95 + 1.7 * u, -.45, DEK + 4 * 1.05 * u * (1 - u) - .55 * u), ip='LINEAR')
key(rw, 'location', T_BYR + .22, (-1.25, -.45, -1.25), ip='SINE'); key(rw, 'location', T_BYR + .62, (-1.25, -.45, -.66), ip='CONSTANT'); key(rw, 'rotation_euler', T_BYR + .12, (0, 0, R(30)), ip='CONSTANT'); raw(T_BYR + .3, 'renang'); _lp[0] = 'renang'; go(T_KM1, 'sorak', .3); eye(T_KM1, 'senang')
EM.muka(T_BYR + .2, 'kiri', 'datar')
# S02-S03
w_(S['S02'], 'renang', (-1.25, -.45), 40, -.68, 'kaget'); em(S['S02'], 'bPegang', 'buka', 'datar'); em(T_EM2, 'bMales', 'buka', 'datar'); EM.muka(W('S02', 'goyang'), 'kiri', 'datar'); EM.muka(W('S02', 'enggak'), 'merem', 'datar'); em(S['S03'], 'bMohon', 'senang', 'senyum'); bolak(EM.raw, S['S03'] + .3, S['S04'] - .2, 'bMohon', dict(POS['bMohon'], neck=(0, -9, 0)), .5); EM.l = 'bMohon'
# S04-S05: dorong papan
WB = (-3.10, -.40); dsr = dict(spine=(20, 0, 0), neck=(-8, 0, 0), hipL=(-30, 0, 0), knL=(26, 0, 0), hipR=(20, 0, 0), knR=(10, 0, 0), pz=-.02)
POS['dgA'] = genggam2((*WB, DEK), 80, (-2.82, -.57, .71), (-2.82, -.23, .71), dict(dsr, spine=(6, 0, 0))); POS['dgB'] = genggam2((*WB, DEK), 80, (-2.54, -.57, .71), (-2.54, -.23, .71), dict(dsr, spine=(30, 0, 0)))
w_(S['S04'], 'melongo', WB, 60, DEK, 'buka'); w_(T_PAP, 'dgA', WB, 80, DEK, 'buka'); headk([(T_PAP, (0, 0, -30)), (S['S06'] - .05, (0, 0, -30)), (S['S06'], (0, 0, 0))], 'CONSTANT')
for t, x in PAPX[2:]: raw(t, 'dgB' if x > -1.9 else 'dgA', 'SINE')
_lp[0] = 'dgA'
for a, b in zip(T_MJ, T_MD): eye(a, 'merem'); eye(b, 'buka')
em(S['S04'], 'bPegang', 'kiri', 'senyum'); EM.muka(T_MJ[0] + .5, 'senang', 'lebar'); EM.go(T_MJ[1] + .3, 'bG', .3); em(S['S05'], 'bG', 'senang', 'lebar'); bolak(EM.raw, S['S05'] + .15, S['S06'] - .1, 'bGa', 'bG', .32); EM.l = 'bG'; eye(S['S05'], 'merem')
rt(T_PRT, 'bPegang', 'buka', 'datar'); omong(RT, T_OMB - .05, E['S05']); RT.go(T_OMB - .05, 'bTunjuk', .25); RT.muka(T_OMB, 'kiri', 'datar')
# S06-S07
w_(S['S06'], 'encok', (-3.10, -.45), 42, DEK, 'buka'); eye(T_PGG, 'merem'); MUTE.append((T_PGG - .05, T_PGG + .55, 'o')); MUTE.append((T_PGG + .56, S['S07'] - .03, 'datar')); bolak(raw, T_PGG, S['S07'] - .1, dict(POS['encok'], spine=(30, 4, 0)), 'encok', .2); _lp[0] = 'encok'; em(S['S06'], 'bPegang', 'kiri', 'datar'); rt(S['S06'], 'bPegang', 'kiri', 'datar')
w_(S['S07'], 'mikir', (-3.05, -.45), 18, DEK, 'kiri'); go(T_ANG, 'satujari', .2); eye(T_ANG, 'kaget'); eye(T_ANG + .45, 'senang')
# S08-S12
w_(S['S08'], 'tunjuk', (-1.75, 1.98), -62, DEK, 'buka'); go(T_BNG + .1, 'kaget', .2); em(S['S08'], 'bPegang', 'kiri', 'senyum'); rt(S['S08'], 'bPegang', 'kiri', 'datar'); w_(S['S09'], 'liatatas', (-1.75, 1.98), -50, DEK, 'buka'); go(T_KPS + .12, 'kaget', .15); eye(T_KPS + .1, 'kaget'); w_(T_NMB, 'pinggang', (-1.75, 1.98), -24, DEK, 'senang')
EM.muka(T_KPS + .1, 'kaget', 'o'); RT.muka(T_KPS + .1, 'kaget', 'o')
w_(S['S10'], 'pinggang', PW, -24, DEK, 'buka'); em(T_JDO, 'bG', 'senang', 'lebar'); rt(T_JDO, 'bPegang', 'kaget', 'o'); go(T_JDO, 'sorak', .2); eye(T_JDO, 'senang')
w_(S['S11'], 'heran', PW, -10, DEK, 'buka'); em(S['S11'], 'bG', 'buka', 'senyum'); EM.go(W('S11', 'sekali'), 'bMales', .3); EM.muka(W('S11', 'sekali'), 'kiri', 'datar'); rt(S['S11'], 'bMales', 'buka', 'datar')
POS['hore'] = dict(POS['sorak']); w_(S['S12'], 'jelasin', (-1.45, 1.98), -14, DEK, 'senang')
w_(T_PTU, 'diri', AWAY)
# S13-S14
w_(S['S13'], 'pinggang', PW, 8, DEK, 'senang'); em(S['S13'], 'bPegang', 'senang', 'senyum'); em(T_NPS, 'bG', 'senang', 'lebar'); rt(S['S13'], 'bPegang', 'senang', 'senyum'); em(S['S14'], 'bPegang', 'buka', 'datar'); rt(S['S14'], 'bMales', 'buka', 'datar'); RT.muka(T_NGG, 'merem', 'datar'); EM.muka(T_NGG, 'merem', 'datar'); w_(S['S14'], 'heran', PW, 20, DEK, 'kiri')
# S15-S16
w_(S['S15'], 'tunjuk', (-.1, 1.98), 30, DEK, 'buka'); em(S['S15'], 'bPegang', 'kaget', 'o'); rt(S['S15'], 'bPegang', 'kaget', 'o'); EM.muka(T_DGK, 'senang', 'senyum'); RXY = (1.25, .75); EXY = (-.75, -.35); em(S['S16'], 'bG', 'senang', 'lebar'); EXY = (.55, -.35); rt(S['S16'], 'bPegang', 'senang', 'senyum'); w_(S['S16'], 'jelasin', (1.05, 1.98), 20, DEK, 'buka'); go(T_JGK, 'sorak', .2); eye(T_JGK, 'senang'); RT.go(T_JGK, 'bG', .25); RT.muka(T_JGK, 'senang', 'lebar')
# S17-S18
RXY = (1.60, .45); em(S['S17'], 'bMohon', 'buka', 'senyum'); EM.go(T_GDE, 'bGede', .25); EM.muka(T_GDE, 'senang', 'lebar'); omong(EM, T_GDE, E['S17']); rt(S['S17'], 'bPegang', 'kiri', 'datar')
POS['putar1'] = genggam2((*PW, DEK), 14, (-1.75, 1.85, .45), (-1.10, 1.86, 1.12), dict(spine=(2, 0, 0))); POS['tekan0'] = genggam2((*PW, DEK), 14, (-1.75, 1.85, .45), (-1.10, 1.76, .84), dict(spine=(4, 0, 0))); POS['tekan1'] = genggam2((*PW, DEK), 14, (-1.75, 1.85, .45), (-1.09, 1.85, .80), dict(spine=(8, 0, 0)))
for k in ('putar1', 'tekan0', 'tekan1'): POS[k].update(shL=(0, 12, 0), elL=(-10, 0, 0))
w_(S['S18'], 'putar1', PW, 14, DEK, 'senang'); w_(S['S19'], 'sorak', (-1.85, 1.98), 20, DEK, 'senang'); em(S['S18'], 'bPegang', 'buka', 'senyum'); rt(S['S18'], 'bPegang', 'kiri', 'datar')
# S19-S21
em(S['S19'], 'bG', 'senang', 'lebar'); bolak(EM.raw, S['S19'] + .2, T_KLP - .1, 'bGa', 'bG', .36); EM.l = 'bG'; rt(S['S19'], 'bPegang', 'kaget', 'datar'); RT.muka(W('S19', 'makin', 2), 'kaget', 'o'); rt(T_KLP, 'bPegang', 'kaget', 'o'); RT.go(T_LMP - .06, 'terbang', .16); T_MDR = T_LMP + .92; RT.go(T_MDR - .14, 'lesehan', .14); EM.muka(T_LMP, 'kaget', 'o'); em(S['S20'], 'bPegang', 'kaget', 'o'); eye(T_LMP, 'kaget')
RT.cut(S['S20'], 'teriak', (2.55, -.35), -6, 0.0); RT.muka(S['S20'], 'kaget', 'datar'); MUTE.append((T_MTN - .05, T_MTN + .85, 'senyum')); RT.muka(T_MTN, 'merem', 'o'); RT.muka(T_MTN + .85, 'kaget', 'o')
w_(T_UNT, 'tekan0', PW, 14, DEK, 'kaget'); go(T_TKN - .12, 'tekan1', .14); eye(T_TKN + .1, 'senang'); w_(S['S21'], 'pinggang', PW, 10, DEK, 'senang'); RT.cut(S['S21'], 'pinggang', (2.55, -.35), -6, 0.0); RT.muka(S['S21'], 'merem', 'senyum'); em(S['S21'], 'bPegang', 'buka', 'datar')
# S22: kartu pos dari Jerman
w_(S['S22'], 'pamer', (OG - 1.25, -.1), 14, DEK, 'senang'); rt(S['S22'], 'bPegang', 'senang', 'lebar', AWAY); go(T_MSH, 'sorak', .2)
# S23-S24
RXY = (1.55, .45); w_(S['S23'], 'sorak', (-.15, 2.0), 0, DEK, 'senang'); em(S['S23'], 'bG', 'senang', 'lebar'); rt(S['S23'], 'bPegang', 'senang', 'senyum'); w_(T_PI23, 'putarA', (-.15, 2.0), 0, DEK, 'senang'); bolak(raw, T_PI23 + .15, T_E23 - .05, 'putarB', 'putarA', .28); _lp[0] = 'putarA'; em(T_E23, 'bG', 'senang', 'lebar'); bolak(EM.raw, T_E23 + .1, S['S24'] - .1, 'bGa', 'bG', .3); EM.l = 'bG'
w_(S['S24'], 'jelasin', (0, 2.0), 0, DEK, 'buka'); go(T_SEL, 'heran', .22); w_(T_TLS, 'dadah1', (0, 2.0), 0, DEK, 'senang'); bolak(raw, T_TLS + .3, DUR, 'dadah2', 'dadah1', .28); em(T_TLS, 'bDadah', 'senang', 'lebar'); bolak(EM.raw, T_TLS + .2, DUR, 'bDadah2', 'bDadah', .3); rt(T_TLS, 'bG', 'senang', 'lebar')
PC2 = empty('PECI2', (0, -300, -9)); lathe('PC_2', KPC, M_hit, PC2, (0, 0, 0), 44); spans(PC, [(0, T_LMP + .15), (S['S22'], END + 1)]); spans(PC2, [(T_LMP + .15, S['S22'])])
cipratan(T_MDR - .02, 2.55, -.25, 46, 3.0, 9, WL); cipratan(T_LMP - .05, 1.75, .3, 30, 3.2, 10, WL + .2)
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
inc('mouth_kit.py', globals())
# mesin: kipas + katup
def laju(t): return 0 if t < T_NMB - .2 else 1.1 if t < S['S10'] else 2.0 if t < S['S18'] else eas(t, T_KCG, T_KCG + .6, 2.0, 3.6) if t < S['S21'] else eas(t, S['S21'] + .1, S['S22'] - .3, 3.6, 0) if t < S['S22'] else 2.0
ag = np.cumsum([laju(t) for t in FT]) * F1 * 2 * math.pi; bake(ROT, 'rotation_euler', FT, [(0, float(a), 0) for a in ag])
def buka(t): v = [tiup(t + k * .03) for k in range(-3, 3)]; v = [.5 if x is None else x for x in v]; return sum(v) / len(v)
def _kt(t):
    if t < S['S13']: q = math.sin((t - T_KTP - .3) * 6.5) if T_KTP + .3 < t else 0; return 70 * max(0, q) ** .6, 70 * max(0, -q) ** .6
    if t >= S['S21']: return (0, 0) if t < S['S22'] else (82 * buka(t), 82 * (1 - buka(t)))
    return 82 * buka(t), 82 * (1 - buka(t))
_k = [_kt(t) for t in FT]; bake(KT1, 'rotation_euler', FT, [(0, R(a), 0) for a, b in _k]); bake(KT2, 'rotation_euler', FT, [(0, R(b), 0) for a, b in _k])
# ================================================================ cahaya
inc('stage_kit.py', globals())
STAGE['cerah'] = dict(STAGE['siang'], az=26, el=42, se=2.8, fe=30, gr=(.34, .30, .14)); STAGE['jerman'] = dict(STAGE['siang'], az=-30, el=36, se=2.5, fe=30, top=(.16, .36, .74), hor=(.88, .88, .86)); STAGE['sore'] = dict(STAGE['emas'], az=30, el=32, se=3.0, fe=36)
for t, n in ((0, 'cerah'), (S['S22'], 'jerman'), (S['S23'], 'sore')): stage(t, n)
apply_stage(); sun_d.angle = R(4); L1 = pt('LGT_ra', (-3.05, -1.9, .2), 26, [(0, 0), (S['S08'], 1), (S['S22'], 0), (S['S23'], .7)], (.95, .97, 1), .4); L2 = pt('LGT_kl', (1.0, -3.2, -.4), 40, [(0, 1), (S['S22'], 0), (S['S23'], 1)], (.92, .98, 1), .6); [setattr(l_.data, 'specular_factor', .0) for l_ in (L1, L2)]; fill_d.specular_factor = .2
# ================================================================ tiap frame: air, busa, angin, pelampung
def _kubur(o): o.location = (0, -300, -9)
_dr = [None]; LOK_A = [o for o in LOK_A if not o.hide_render]; LOK_J = [o for o in LOK_J if not o.hide_render]
def tukar(jr):
    if _dr[0] == jr: return
    _dr[0] = jr
    for o in LOK_A: o.hide_render = jr
    for o in LOK_J: o.hide_render = not jr
def lokasi(t):
    h = tinggi(XS, t); fl = lantai(XS, t); top = np.maximum(h, fl + .004); xs = XS.copy(); pc = puncak(t)
    for xc, s in pc: q = np.clip(1 - np.abs(XS - xc - .05) / .34, 0, 1); xs = xs + .40 * s * q * np.clip((top - WL) / .30, 0, 1) ** 1.2
    jr = S['S22'] - 1e-5 <= t < S['S23'] - 1e-5; tukar(jr)
    V = np.zeros((NY, NX, 3)); V[:, :, 0] = xs; V[:, :, 1] = YS[:, None]; V[:, :, 2] = top + .006 * np.sin(YS[:, None] * 4 + XS * 3 + t * 2.2) * (top > fl + .02); isi(AA, V)
    V = np.zeros((2, NX, 3)); V[0, :, 0] = XS; V[0, :, 2] = np.minimum(fl, top); V[1, :, 0] = xs; V[1, :, 2] = top; V[:, :, 1] = YC + .002; isi(AD, V)
    V = np.zeros((2, NX, 3)); V[:, :, 0] = xs; V[0, :, 2] = top - .013; V[1, :, 2] = top + .004; V[:, :, 1] = YC - .003; isi(AG, V)
    for o in (AA, AD, AG, CA, CD, CG, CL): o.hide_render = jr
    JA.hide_render = not jr; z = Zc(t); on = t >= T_BNG + .3
    isi(CD, petak(CX0, CX1, FD, z, YC + .002)); isi(CG, petak(CX0, CX1, z - .013, z + .004, YC - .003)); isi(CA, [(CX0, YC, z), (CX1, YC, z), (CX0, .55, z), (CX1, .55, z)]); isi(CL, petak(CX1, X0, FD, -.80, YC + .002))
    for o in (CA, CD, CG, CL): o.hide_render = jr or not on
    if jr:
        u = t - S['S22']; w = lambda Y: .17 * (np.sin(2.9 * (Y - 6.5) + 3.4 * u) + .3 * np.sin(5.8 * (Y - 6.5) + 6.8 * u + 1)); H_ = -.10 + w(JGY) * np.clip((7.6 - JGY) / 8 + .35, .3, 1) + .02 * np.sin(JGX * 3 + u * 2); isi(JA, np.stack([JGX, JGY, H_], -1)); p_ = .22 * math.sin(3.4 * u); JP.location.z = p_; [setattr(g, 'rotation_euler', (0, 3.4 * u, 0)) for g in JRD]
    zr = FD + miring(t) * (-.03 - FD); MRm.vertices.foreach_set('co', np.array([(-.5, YC + .003, FD), (X1, YC + .003, FD), (X1, YC + .003, max(zr, FD + .01)), (-.5, YC + .003, FD + .01), (X1, YB - .013, max(zr, FD + .01)), (-.5, YB - .013, FD + .01)], dtype=np.float32).ravel()); MRm.update()
    # busa
    nc = len(pc)
    for i, (o, u, y, v, ph) in enumerate(BSA):
        if S['S20'] - 1e-5 <= t < T_UNT - 1e-5 and y < -.15: _kubur(o); continue
        if i < 150 and nc and not jr:
            xc, s = pc[i % nc]; x = xc + .10 * s + u * .17 + .03 * math.sin(ph + t * 9); zz = float(np.interp(x - .06, xs, top)); o.location = (x, y, max(zz, float(np.interp(x, XS, fl))) + .02 + .07 * s * v); k = s * (.7 + .5 * v) * (.55 + .45 * math.sin(ph + t * 7) ** 2); o.scale = (k, k, k * .8)
        elif i >= 150 and miring(t) >= 1 and kuat(t) > .05 and not jr:
            x = 2.72 + .26 * u + .12 * math.sin(fase(t) + .5); o.location = (x, y, max(WL, float(np.interp(x, XS, fl))) + .012); k = .7 * (.6 + .4 * math.sin(ph + t * 3)); o.scale = (k, k, k * .4)
        else: _kubur(o)
    for o, a, p, v in CPR:
        u = t - a
        if 0 <= u < 1.3 and p[2] + v[2] * u - 4.9 * u * u > WL - .1: o.location = (p[0] + v[0] * u, p[1] + v[1] * u, p[2] + v[2] * u - 4.9 * u * u); k = 1 - u * .5; o.scale = (k, k, k)
        else: _kubur(o)
    # angin di dalam ruang
    f = tiup(t); hid = jr or t < S['S10'] or t >= S['S22']; diam = S['S11'] <= t < T_PTU; sp = 1.6 if t < S['S18'] else 2.4
    for i, (o, u, dx, y, g) in enumerate(ANG):
        _kubur(o)
        if hid or t >= S['S21']: continue
        if f == 1 or (f == 0 and t >= S['S14'] and False): s_ = (u + t * sp) % 1; z0 = 1.62; o.location = (-2.83 + dx - .35 * sm(s_) * (.5 + u), y, z0 + (z + .10 - z0) * s_); o.rotation_euler = (0, .25, 0); o.scale = (1, 1, 1)
        elif f == 0: s_ = (u + t * sp) % 1; o.location = (-3.35 + dx * .8 + (.35 * (1 - sm(s_ * 1.6)) * (1 if i % 2 else -.1)), y, z + .12 + (2.1 - z) * s_); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
        elif diam: o.location = (-3.09 + .36 * math.sin(t * 2.6 + u * 6.28) * (.4 + .6 * abs(dx) * 10), y, .22 + .72 * math.sin(t * 2.1 + u * 12.5)); o.rotation_euler = (0, t * 3 + u * 6, 0); o.scale = (1, 1, 1)
    # angin lewat (S07)
    g7 = T_ANG - .1 <= t < S['S08']
    for o, u, y, zz, ph in DN:
        if g7: s_ = (u + (t - T_ANG) * .85) % 1; o.location = (-5.6 + 5.2 * s_, y, zz + .18 * math.sin(t * 5 + ph)); o.rotation_euler = (t * 5 + ph, t * 4, ph)
        else: _kubur(o)
    for o, u, y, zz in GA:
        if g7: o.location = (-6.0 + 5.6 * ((u + (t - T_ANG) * 1.0) % 1), y, zz)
        else: _kubur(o)
    # panah kaki dan kepala ombak (S16)
    for o in (PK1, PK2): o.scale = (0, 0, 0)
    if S['S16'] <= t < T_JGK + .1:
        c_ = [x for x, s in puncak2(t) if 1.25 < x < 2.65]
        if c_:
            x = max(c_); zt = float(np.interp(x, XS, h)); zb = float(np.interp(x, XS, fl)); q = 1.25
            if t < T_KEP: PK1.location = (x + .10, YC - .10, zb + .09); PK1.rotation_euler = (0, R(-90), 0); PK1.scale = (q, q, q)
            else: PK2.location = (x - .25, YC - .10, zt + .16); PK2.scale = (q, q, q)
    # pelampung + orangnya
    def apung(x): a = float(np.interp(x, XS, h)); b = (float(np.interp(x + .30, XS, h)) - float(np.interp(x - .30, XS, h))) / .6; return a, -math.atan(b) * .8
    ex = -.75 if S['S16'] <= t < S['S17'] else .55; z1, a1 = apung(ex); BE.location = (ex, EXY[1], z1 + .05); BE.rotation_euler = (0, a1, .3); EM.J['root'].delta_location = (0, 0, z1 + .07); EM.J['root'].delta_rotation_euler = (0, a1, 0)
    rx, ry = (1.95, .25) if t < S['S16'] else (1.25, .75) if t < S['S17'] else (1.60, .45) if t < S['S22'] else (1.55, .45); z2, a2 = apung(rx); RR = RT.J['root']; BR.scale = (0, 0, 0) if t < T_PRT else (1, 1, 1)
    BR.location = (rx, ry, z2 + .05); BR.rotation_euler = (0, a2, -.2); RR.delta_location = (0, 0, z2 + .07); RR.delta_rotation_euler = (0, a2, 0)
    if t < T_PRT or jr: RR.delta_location = (0, 0, 0)
    ldr = float(np.interp(2.55, XS, fl)) + .0
    if T_LMP <= t < T_MDR: u = (t - T_LMP) / (T_MDR - T_LMP); p_ = 2 * math.pi * sm(u); RR.delta_location = (.95 * u - .65 * math.sin(p_), -.80 * u, (z2 + .07) * (1 - u) + ldr * u + 4 * 1.15 * u * (1 - u) + .65 * (1 - math.cos(p_))); RR.delta_rotation_euler = (0, p_, 0); BR.location = (rx + .25 * u, ry + .5 * u, z2 + .05 + 4 * .55 * u * (1 - u)); BR.rotation_euler = (3.1416 * u * 0, 6.283 * u, -.2)
    elif T_MDR <= t < S['S20']: RR.delta_location = (.95, -.80, ldr); RR.delta_rotation_euler = (0, 0, 0); BR.location = (rx + .25, ry + .5, z2 + .05)
    elif S['S20'] <= t < S['S22']: RR.delta_location = (0, 0, ldr); RR.delta_rotation_euler = (0, 0, 0); BR.location = (rx + .25, ry + .5, z2 + .05)
    if S['S24'] - 1e-5 <= t < T_TLS - 1e-5:
        for o in (EM.J['root'], RR, BE, BR):
            if o in (BE, BR): o.location.z = -60
            else: o.delta_location = (0, 0, -60)
    PN.location.z = -60 if S['S24'] - 1e-5 <= t < T_TLS - 1e-5 else .03
    u = (t - T_LMP - .15) / .95
    if u < 0: PC2.location = (0, -300, -9)
    elif u < 1: PC2.location = (1.75 - .55 * u - .75 * math.sin(math.pi * u), .2 - 1.2 * u, 1.9 * (1 - u) + WL * u + 4 * .9 * u * (1 - u)); PC2.rotation_euler = (5 * u, 4 * u, 0)
    else: z3, a3 = apung(1.2); PC2.location = (1.2, -1.0, z3 + .05); PC2.rotation_euler = (0, a3, t * .3)
def puncak2(t):
    ph = _theta(t) - fase(t) + 2.2; n0, n1 = math.ceil((ph[0] - math.pi / 2) / (2 * math.pi)), math.floor((ph[-1] - math.pi / 2) / (2 * math.pi)); return [(float(np.interp(math.pi / 2 + 2 * math.pi * n, ph, _G)), 1) for n in range(n0, n1 + 1)]
for o in (AA, AD, AG, CA, CD, CG, CL, JA): o.visible_shadow = False
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
cam_d.lens = 32; cam_d.clip_start = .03; cam_d.clip_end = 400
def LB(t0, t1, x=-.15, D=12.2, x2=None, D2=None, z=.1, el=2.6):           # lebar: potongan kolam, garis air di 42% dari atas
    D2 = D2 or D - .4; x2 = x if x2 is None else x2; f = lambda x_, d: ((x_, YC - d, el), (x_, YC, z - .09 * d)); a, b = f(x, D), f(x2, D2); SH(t0, t1, a[0], a[1], b[0], b[1])
def OR(t0, t1, x, y, zf, D, D2=None, dx=0, fs=5.6, up=.22):                # orang: muka di sepertiga atas
    D2 = D2 or D * .92; SH(t0, t1, (x + dx, y - D, zf + up), (x, y, zf - .09 * D), (x + dx * .8, y - D2, zf + up), (x, y, zf - .09 * D2), fs)
E1, R1 = .95, 1.0                                                       # tinggi muka orang di ban
SH(0, T_BYR - .08, (-2.3, -7.2, 1.35), (-2.45, -.4, .30), (-1.75, -6.6, 1.35), (-1.75, -.4, .25)); SH(T_BYR - .08, T_KM1, (-.9, -6.2, 1.3), (-1.0, -.4, -.15), (-.7, -6.6, 1.3), (-.7, -.4, -.2)); OR(T_KM1, S['S02'], -1.2, -.45, .42, 3.0, dx=.25)
LB(S['S02'], T_EM2, -.2, 8.6, 0, 8.3); OR(T_EM2, W('S02', 'goyang'), EXY[0], EXY[1], .60, 3.1); OR(W('S02', 'goyang'), S['S03'], EXY[0], EXY[1], .62, 2.1)
OR(S['S03'], W('S03', 'pengen', 1, .1), EXY[0], EXY[1], .62, 2.3); SH(W('S03', 'pengen', 1, .1), S['S04'], (.90, -5.1, 1.25), (.88, -.1, .55), (.92, -4.8, 1.25), (.90, -.1, .60))
OR(S['S04'], T_PAP, -3.05, -.4, 1.05, 3.0); SH(T_PAP, T_MJ[0] - .1, (-2.2, -4.8, 1.3), (-2.45, -.4, .15), (-2.1, -4.5, 1.3), (-2.4, -.4, .15)); LB(T_MJ[0] - .1, T_MJ[1] - .05, -1.1, 8.2, -.9, 7.8); SH(T_MJ[1] - .05, S['S05'], (-1.9, -4.2, 1.2), (-2.35, -.4, .35), (-1.8, -3.9, 1.2), (-2.35, -.4, .36))
SH(S['S05'], T_PRT, (.45, -4.0, 1.1), (.55, -.35, .30), (.5, -3.7, 1.1), (.55, -.35, .32)); OR(T_PRT, T_OMB, 1.95, .25, .68, 4.2); OR(T_OMB, S['S06'], 1.95, .25, .70, 2.6)
OR(S['S06'], T_PGG, -3.0, -.45, .95, 3.4); OR(T_PGG, S['S07'], -2.92, -.45, 1.0, 2.1); OR(S['S07'], W('S07', 'nggak'), -3.05, -.45, 1.12, 2.5); OR(W('S07', 'nggak'), T_ANG - .1, -3.05, -.45, 1.14, 2.0); SH(T_ANG - .1, S['S08'], (-2.9, -4.9, 1.3), (-3.0, -.45, .75), (-2.85, -4.5, 1.3), (-3.0, -.45, .78))
LB(S['S08'], T_BLG, -.35, 12.4); SH(T_BLG, W('S08', 'nyambung', 1, .1), (-2.0, -6.0, .6), (-2.5, YC, -.95), (-2.0, -5.5, .55), (-2.45, YC, -1.0)); SH(W('S08', 'nyambung', 1, .1), S['S09'], (-1.3, -4.6, -.25), (-2.2, YC, -1.15), (-1.4, -4.4, -.3), (-2.15, YC, -1.15))
LB(S['S09'], T_NMB, -.9, 12.6, -1.1, 12.0, .5); SH(T_NMB, S['S10'], (-2.5, -5.0, 2.55), (-2.80, -1.2, 1.90), (-2.6, -4.7, 2.5), (-2.80, -1.2, 1.90))
SH(S['S10'], T_AIR, (-2.85, -5.4, 1.3), (-2.95, YC, .55), (-2.85, -5.4, .9), (-2.95, YC, .25)); SH(T_AIR, T_JDO, (-2.4, -6.3, .3), (-2.5, YC, -.60), (-2.1, -6.3, .3), (-2.2, YC, -.60)); LB(T_JDO, S['S11'], -.3, 11.6, 0, 11.0)
OR(S['S11'], T_KJB, EXY[0], EXY[1], .60, 3.0); SH(T_KJB, S['S12'], (-2.9, -5.6, .7), (-3.0, YC, .05), (-2.9, -5.2, .7), (-3.0, YC, .08))
SH(S['S12'], T_PTU, (-1.2, -1.9, 1.45), (-1.45, 1.98, .85), (-1.2, -1.6, 1.45), (-1.45, 1.98, .87), 5.6); SH(T_PTU, T_KTP, (-2.9, -5.3, 1.9), (-3.05, -1.2, 1.05), (-2.9, -5.0, 1.9), (-3.05, -1.2, 1.05)); SH(T_KTP, S['S13'], (-2.95, -4.5, 2.0), (-3.05, -1.2, .98), (-2.95, -4.2, 1.95), (-3.05, -1.2, 1.0), 8)
SH(S['S13'], T_BUA, (-2.55, -7.2, .8), (-2.75, YC, -.15), (-2.55, -6.9, .8), (-2.75, YC, -.15)); SH(T_BUA, T_NPS, (-2.9, -6.6, 1.0), (-3.0, YC, -.28), (-2.9, -6.3, 1.0), (-3.0, YC, -.28)); LB(T_NPS, S['S14'], -.3, 12.2)
LB(S['S14'], T_OM14, 1.1, 8.4, 1.3, 8.0); LB(T_OM14, T_NGG, .6, 9.2, .9, 8.8); OR(T_NGG, S['S15'], 1.95, .25, .68, 3.0)
LB(S['S15'], T_MRG - .15, .9, 9.0); LB(T_MRG - .15, T_DGK, .9, 8.8, 1.1, 8.4); LB(T_DGK, S['S16'], 1.4, 7.6, 1.6, 7.0)
SH(S['S16'], T_KEP, (2.1, -5.3, .15), (2.15, YC, -.62), (2.15, -5.1, .15), (2.2, YC, -.62)); SH(T_KEP, T_JGK, (2.1, -5.0, .5), (2.2, YC, -.42), (2.15, -4.8, .5), (2.25, YC, -.42)); LB(T_JGK, W('S16', 'pecah', 1, .1), 1.5, 6.6, 1.7, 6.2); SH(W('S16', 'pecah', 1, .1), S['S17'], (3.4, -5.0, 1.5), (1.9, -.2, -.35), (3.3, -4.7, 1.45), (1.9, -.2, -.35))
OR(S['S17'], T_GDE, EXY[0], EXY[1], .62, 2.3); OR(T_GDE, S['S18'], EXY[0], EXY[1], .58, 3.1)
SH(S['S18'], T_KCG, (-1.2, -1.0, 1.35), (-1.35, 1.95, .92), (-1.2, -.8, 1.35), (-1.35, 1.95, .94), 5.6); SH(T_KCG, T_AI18, (-1.05, .60, 1.30), (-1.07, 1.95, 1.03), (-1.05, .70, 1.28), (-1.07, 1.95, 1.03), 8); SH(T_AI18, S['S19'], (-2.55, -7.0, .9), (-2.75, YC, -.05), (-2.3, -7.0, .8), (-2.45, YC, -.15))
LB(S['S19'], W('S19', 'makin', 2, .1), .3, 8.6, .6, 8.2); SH(W('S19', 'makin', 2, .1), T_KLP, (1.0, -5.4, .9), (1.05, -.1, .15), (1.1, -5.0, .9), (1.1, -.1, .2)); LB(T_KLP, S['S20'], 1.55, 6.6, 1.75, 6.6, .75)
OR(S['S20'], T_MTN, 2.55, -.35, .80, 3.4); OR(T_MTN, T_UNT, 2.55, -.35, .82, 2.3); SH(T_UNT, T_TMB, (-1.2, -.9, 1.3), (-1.35, 1.95, .90), (-1.2, -.7, 1.3), (-1.33, 1.95, .90), 5.6); SH(T_TMB, S['S21'], (-1.0, .75, 1.05), (-1.05, 1.95, .78), (-1.0, .9, 1.02), (-1.05, 1.95, .78), 8)
SH(S['S21'], T_PLN, (-2.6, -5.0, 2.4), (-2.80, -1.2, 1.75), (-2.6, -4.8, 2.4), (-2.80, -1.2, 1.75)); LB(T_PLN, S['S22'], .2, 11.0, .5, 10.4)
SH(S['S22'], T_MSH, (OG, -6.6, 2.5), (OG, 6, .9), (OG, -5.9, 2.4), (OG, 6, .9)); SH(T_MSH, S['S23'], (OG - .3, -1.0, 2.0), (OG, 6.8, 1.15), (OG - .2, -.3, 2.0), (OG, 6.8, 1.2))
SH(S['S23'], T_PI23, (-.1, -3.6, 1.8), (-.1, 2.0, 1.05), (-.1, -3.2, 1.8), (-.1, 2.0, 1.08), 8); OR(T_PI23, T_E23, -.15, 2.0, 1.12, 2.7); SH(T_E23, S['S24'], (.9, -5.2, 1.2), (.95, 0, .22), (.9, -4.9, 1.2), (.95, 0, .24))
SH(S['S24'], T_SEL, (0, -1.9, 1.5), (0, 2.0, .92), (0, -1.6, 1.5), (0, 2.0, .94), 8); SH(T_SEL, T_TLS, (.62, -4.1, 1.9), (.70, 2.1, 1.20), (.62, -3.8, 1.9), (.70, 2.1, 1.22)); LB(T_TLS, DUR + .1, -.15, 12.2, -.15, 11.6, 1.7)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2), 'objek', len(bpy.data.objects))
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.10'))
if __name__ == '__main__': render_main()
