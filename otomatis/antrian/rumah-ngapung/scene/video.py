"""video.py - wann.jelasin: rumah ngapung. Semua cue ikut kata VO."""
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
M_at = bahan_air('air_atas', (.13, .46, .66), .72); M_ad = bahan_air('air_depan', (.12, .48, .70), .46)
# ================================================================ titik waktu
for _s in list(S): S[_s] -= .05
S['S01'] = 0.0
W = lambda s, w=None, n=1, d=.08: T(s, w, n) - d
T_KSR = W('S01', 'kasurnya'); T_RM1 = W('S01', 'rumah', 1, .10); T_DIA = W('S02', 'dia'); T_KRG = W('S02', 'kering'); T_TGI = W('S03', 'tinggiin', 1, .12); T_LT3 = W('S03', 'lantainya'); T_AIR = W('S04', 'airnya'); T_KRD = W('S04', 'kerendem'); T_AR5 = W('S05', 'airnya', 1, .12); T_RM5 = W('S05', 'rumahnya', 1, .10); T_DRM = W('S06', 'susun', 1, .15); T_JD7 = W('S07', 'jadi', 1, .12); T_ATS = W('S07', 'ke'); T_KYK = W('S07', 'kayak', 1, .12); T_TBT = W('S08', 'tembok', 1, .12); T_BRT = W('S08', 'berat'); T_KLP = W('S08', 'drumnya', 1, .12); T_TB9 = W('S09', 'temboknya', 1, .10); T_GNT = W('S09', 'ganti', 1, .06)
T_NGP = W('S10', 'ngapung'); T_JGT = W('S10', 'emak', 1, .12); T_HNY = W('S11', 'rumahnya', 1, .12); T_KOK = W('S11', 'kok', 1, .12); T_POJ = W('S13', 'di', 1, .14); T_TCP = W('S13', 'tancepin'); T_J14 = W('S14', 'jadi', 1, .12); T_NMA = W('S14', 'namanya', 1, .12); T_CNC = W('S14', 'cincin'); T_GSR = W('S15', 'geser'); T_MRG = W('S15', 'rumahnya', 1, .12); T_BRG = W('S16', 'barang', 1, .10); T_KRI = W('S16', 'kiri', 1, .12); T_SLG = W('S17', 'ganti', 1, .10); T_BIA = W('S17', 'biar', 1, .12); T_PAS = W('S17', 'pas'); T_TGA = W('S18', 'rumah', 1, .12); T_PLN = W('S19', 'naik', 1, .14); T_NGO = W('S20', 'ngorok'); T_KS2 = W('S20', 'kasurnya', 1, .12); T_DRC = W('S21', 'dirancang', 1, .12); T_JNG = W('S23', 'jangan', 1, .10); T_TTP = W('S23', 'tetep', 1, .12); T_MSH = W('S24', 'masih', 1, .14); T_JGP = W('S25', 'kamu', 1, .1); T_TLS = W('S26', 'tulis')
FT = [i * F1 for i in range(int(END * FPS) + 2)]
def lin(t, a, b, u, v): return u + (v - u) * max(0, min(1, (t - a) / (b - a)))
def eas(t, a, b, u, v): return u + (v - u) * sm((t - a) / (b - a))
# ================================================================ air, rumah: gerak dihitung per frame
FL = .72; DRF = .34                                                       # tinggi lantai rumah drum, bagian drum yang masuk air
def Lf(t):                                                                # tinggi air
    w_ = .014 * math.sin(t * 2.1) + .008 * math.sin(t * 3.7 + 1)
    if t < S['S03']: return .95 + w_
    if t < S['S04']: return 0
    if t < S['S05']: return eas(t, S['S04'] + .1, T_AIR + .9, .25, 1.32) + w_
    if t < T_AR5: return .52 + w_
    if t < S['S06']: return eas(t, T_AR5, S['S06'] - .2, .52, .80) + w_
    if t < S['S07']: return 0
    if t < T_JD7: return .30 + w_
    if t < S['S08']: return eas(t, T_JD7 + .1, T_ATS + .3, .30, .95) + w_
    if t < S['S09']: return eas(t, T_BRT, T_KLP + .3, .80, 1.18) + w_
    if t < S['S10']: return 0
    if t < T_JGT: return eas(t, S['S10'] + .05, T_NGP + .35, .10, 1.10) + w_
    if t < S['S13']: return 1.10 + w_
    if t < S['S14']: return 0
    if t < T_NMA: return .75 + .30 * math.sin((t - S['S14']) * 2.3 - .6) + w_
    if t < S['S17']: return .95 + w_
    if t < T_BIA: return .22 + w_ * .5
    if t < S['S18']: return eas(t, T_BIA + .1, S['S18'] - .15, .25, 1.35) + w_
    if t < S['S19']: return eas(t, S['S18'], T_TGA, 1.05, 1.50) + w_
    if t < S['S20']: return eas(t, S['S19'], S['S20'], 1.10, 1.85) + w_
    if t < S['S21']: return 1.85 + w_
    if t < S['S23']: return 0
    if t < S['S24']: return .55 + .05 * math.sin(t * 5)
    return 1.35 + w_
def Hzf(t):
    if t < S['S06']: return 0
    if S['S08'] <= t < S['S09']: k = T_BRT; return (Lf(t) - DRF) * (1 - sm((t - T_BRT + .05) / .55)) + 0
    return max(0, Lf(t) - DRF)
def Hxf(t):
    if t < T_KOK: return 0
    if T_KOK <= t < T_HNY: return lin(t, T_KOK, T_HNY, 0, 3.2)
    if T_HNY <= t < S['S12']: return lin(t, T_HNY, S['S12'], -1.6, 1.8)
    if S['S12'] <= t < S['S13']: return lin(t, S['S12'], S['S13'], -1.3, 2.9)
    return 0
def Haf(t):                                                               # miring (radian, sumbu Y; + = kanan turun)
    f_ = R(.8) * math.sin(t * 1.9) if Hzf(t) > .02 else 0
    if T_JD7 <= t < S['S08']: return R(1.6) * math.sin(t * 2.4)
    if S['S08'] <= t < S['S09']: return R(1) * math.sin(t * 3) * (1 - sm((t - T_BRT) / .8)) - R(3.0) * sm((t - T_BRT) / .6)
    if S['S10'] <= t < S['S13']: return R(1.7) * math.sin(t * 2.2)
    if S['S15'] <= t < T_GSR: return f_
    if T_GSR <= t < S['S16']: return R(5.0) * sm((t - T_GSR - .55) / (T_MRG + .55 - T_GSR - .55)) + R(1.0) * math.sin((t - T_MRG) * 5) * math.exp(-max(0, t - T_MRG)) * (t > T_MRG)
    if S['S16'] <= t < T_KRI: return R(5.0) * (1 - sm((t - T_BRG) / (T_KRI - T_BRG + .2)))
    return f_ * (.5 if t > S['S14'] else 1)
# ================================================================ lokasi utama: kampung, tanah dibelah di y = YC
N0 = set(bpy.data.objects); YC = -1.35
box('TN_t', -80, 80, YC, 100, -9, -.10, M_tnh); box('TN_h', -5.2, 5.2, YC, 4.6, -.10, 0, M_hal); [box('TN_g', a, b, YC, 4.6, -.10, .006, M_grs) for a, b in ((-80, -5.2), (5.2, 80))]; box('TN_j', -80, 80, 4.9, 6.6, -.10, .01, M_asp); box('TN_k', -80, 80, 4.6, 4.9, -.1, .05, M_btn); box('TN_b', -80, 80, 6.6, 100, -.10, .006, M_grs)
random.seed(3)
for i in range(60): x, z = random.uniform(-7, 7), random.uniform(-3.6, -.35); o = sphere('TN_bt', (x, YC - .005, z), random.uniform(.04, .13), M_btn if i % 3 else M_kyt, sx=1.2, sy=.25, sz=.8, seg=12)
WT = empty('AIR'); me = bpy.data.meshes.new('air_a'); me.from_pydata([(-80, YC, 1), (80, YC, 1), (80, 100, 1), (-80, 100, 1)], [], [(0, 1, 2, 3)]); link(bpy.data.objects.new('air_a', me), M_at, WT); me = bpy.data.meshes.new('air_d'); me.from_pydata([(-80, YC, 0), (80, YC, 0), (80, YC, 1), (-80, YC, 1)], [], [(0, 1, 2, 3)]); link(bpy.data.objects.new('air_d', me), M_ad, WT)
for c in WT.children: c.visible_shadow = False
bake(WT, 'scale', FT, [(1, 1, max(.0001, Lf(t))) if Lf(t) > .01 else (0, 0, 0) for t in FT])
GR_ = box('AIR_garis', -80, 80, YC - .008, YC + .01, -.006, .006, new_mat('garis_air', (.62, .86, .98), .4, emit=.15)); GR_.visible_shadow = False; bake(GR_, 'location', FT, [(0, YC, Lf(t) if Lf(t) > .01 else -5) for t in FT])
def rumah(x, y, w, d, h, mw, nm='LR'):
    rbox(nm + '_r', (w, d, h), (x, y + d / 2, h / 2), mw, None, .05); prism_yz(nm + '_at', [(y - .7, h - .05), (y + d / 2, h + 1.3), (y + d + .7, h - .05), (y + d / 2, h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen); rbox(nm + '_p', (.9, .08, 1.85), (x, y - .02, .92), M_kay)
    for dx in (-w * .32, w * .32): rbox(nm + '_k', (1.05, .08, 1.0), (x + dx, y - .02, 1.40), M_pth); q = rbox(nm + '_kc', (.88, .08, .82), (x + dx, y - .04, 1.40), M_kac); kecuali(q, [(S['S18'], S['S21'])]); q = rbox(nm + '_km', (.88, .08, .82), (x + dx, y - .04, 1.40), M_kcm); spans(q, [(S['S18'], S['S21'])]); rbox(nm + '_kp', (.05, .10, .82), (x + dx, y - .05, 1.40), M_pth); rbox(nm + '_kq', (.88, .10, .05), (x + dx, y - .05, 1.40), M_pth)
rumah(-5.6, 7.6, 4.8, 3.6, 2.5, M_ptx); rumah(.2, 8.6, 5.0, 3.6, 2.6, M_hj); rumah(6.0, 7.8, 4.9, 3.6, 2.5, M_ptx); rumah(-12.2, 8.2, 5.2, 3.6, 2.5, M_hj); rumah(12.4, 8.4, 5.4, 3.6, 2.6, M_hj)
rumah(5.3, 1.5, 4.2, 3.0, 2.45, M_hj, 'TG')                              # tetangga dekat (yang kerendem)
for f, x, y, r_, s in (('CommonTree_1', -4.0, 4.1, 1, .85), ('CommonTree_3', -8.6, 6.8, .3, 1.0), ('CommonTree_5', -9.4, 14, 2.2, 1.5), ('CommonTree_2', 9.4, 13, .6, 1.5), ('CommonTree_4', -2.6, 14, 1.4, 1.6), ('CommonTree_5', 3.6, 15, .2, 1.7), ('CommonTree_1', 15, 14, .7, 1.7), ('CommonTree_2', -7.2, 1.2, .5, .95), ('Bush_Common', -3.6, 2.6, 1.1, .6), ('Bush_Common_Flowers', -4.4, 1.4, .4, .55), ('Bush_Common_Flowers', -3.4, 7.0, 2.3, .5), ('Bush_Common', 3.0, 7.2, .8, .5), ('Bush_Common_Flowers', 8.4, 1.0, .8, .6)): nat(f, (x, y, 0), r_, s)
random.seed(12)
for i in range(40): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.choice((-1, 1)) * random.uniform(2.9, 7.5), random.uniform(-1.0, 4.3), 0), random.uniform(0, 6), random.uniform(.25, .42))
def lathepot(x, y, s=1.0, m=M_gen): lathe('LR_pot', [(.001, 0), (.10 * s, 0), (.15 * s, .22 * s), (.17 * s, .22 * s), (.17 * s, .26 * s), (.13 * s, .26 * s), (.12 * s, .20 * s), (.001, .20 * s)], m, None, (x, y, 0), 24); nat('Bush_Common_Flowers', (x, y, .2 * s), x, .16 * s)
lathepot(-3.15, .75); lathepot(-3.55, 1.05, 1.2, M_bir); lathepot(2.75, .9, 1.1)
for i in range(8): rbox('LR_pg', (.16, .05, .85), (-6.4 + i * .30, .1, .42), M_pth, None, .02)
rbox('LR_ph', (2.3, .04, .08), (-5.35, .13, .60), M_pth, None, .01)
for x in (-7.5, -1.5, 4.5, 10.5): cyl('LR_tg', (x, 7.1, 0), .07, 5.4, M_btn, seg=12); rbox('LR_tgp', (.9, .06, .06), (x, 7.1, 5.1), M_kyt, None, .01)
tube('LR_kb', [(-16, 7.1, 4.9), (-7.5, 7.1, 5.15), (-4.5, 7.1, 4.85), (-1.5, 7.1, 5.15), (1.5, 7.1, 4.85), (4.5, 7.1, 5.15), (7.5, 7.1, 4.85), (10.5, 7.1, 5.15), (18, 7.1, 4.8)], .018, M_hit)
def awan(x, y, z, s): g = empty('AWN', (x, y, z)); [sphere('AWN_s', (dx * s, dy * s, dz * s), r_ * s, M_awn, sz=.82, seg=24, parent=g) for dx, dy, dz, r_ in ((0, 0, 0, .62), (.62, .1, -.08, .46), (-.60, .05, -.10, .44), (.28, -.2, .28, .40), (-.28, .1, .25, .38), (1.05, .1, -.18, .28), (-1.02, 0, -.2, .27))]; kecuali(g, [(S['S18'], S['S21'])]); return g
[awan(*a) for a in ((-7, 34, 15, 2.6), (6, 38, 19, 3.2), (14, 34, 12, 2.4))]
BLN = sphere('BLN', (-6.5, 60, 31), 2.2, new_mat('bulan', (1, .95, .78), 1, emit=1.6), seg=36); spans(BLN, [(S['S18'], T_TGA), (S['S19'], T_PLN)])
TGG = empty('TGG'); [setattr(o, 'parent', TGG) for o in bpy.data.objects if o.name.startswith('TG_') and o.parent is None]; [key(TGG, 'location', t, (0, 0, z), ip='CONSTANT') for t, z in ((0, 0), (T_KOK, -60), (S['S13'], 0))]
# benda kecil yang ikut air
def ngambang(o, x, y, dz, sp, vx=0, ph=0): bake(o, 'location', FT, [(x + vx * ((t - sp[0][0]) if t < sp[0][1] else (t - sp[-1][0])), y, Lf(t) + dz + .012 * math.sin(t * 2.6 + ph)) for t in FT]); bake(o, 'rotation_euler', FT, [(R(5) * math.sin(t * 2 + ph), R(6) * math.sin(t * 1.7 + ph), .25 * math.sin(t * .8 + ph)) for t in FT]); spans(o, sp)
def bebek(nm='BBK', s=1.0):
    g = empty(nm); i_ = empty(nm + 'i', (0, 0, 0), g); i_.scale = (s,) * 3; sphere('BB_a', (0, 0, .06), .13, M_kun, sx=1.25, sy=.95, sz=.80, seg=28, parent=i_); sphere('BB_k', (-.10, 0, .22), .088, M_kun, seg=28, parent=i_); sphere('BB_p', (-.19, 0, .205), .040, M_orn, sx=1.2, sy=1.0, sz=.45, seg=16, parent=i_); sphere('BB_e', (.16, 0, .12), .05, M_kun, sx=1.2, sz=1.0, seg=16, parent=i_); [sphere('BB_m', (-.150, s_ * .058, .245), .016, M_hit, seg=12, parent=i_) for s_ in (-1, 1)]; return g
def ember_(nm, m): g = empty(nm); lathe(nm + 'a', [(.001, 0), (.12, 0), (.165, .24), (.18, .24), (.18, .265), (.155, .265), (.115, .02), (.001, .02)], m, g, seg=32); return g
def sandal(nm, m): g = empty(nm); rbox(nm + 'a', (.24, .10, .03), (0, 0, 0), m, g, .014); tube(nm + 'b', [(-.08, 0, .02), (.0, -.04, .05), (.03, -.045, .015)], .009, M_pth, g); tube(nm + 'c', [(-.08, 0, .02), (.0, .04, .05), (.03, .045, .015)], .009, M_pth, g); return g
BK1 = bebek('BBK', 1.0); ngambang(BK1, .62, -.35, -.02, [(0, S['S03'])], -.12); EB1 = ember_('EMB1', M_mrh); ngambang(EB1, 1.45, -.45, -.08, [(0, S['S03']), (S['S04'], S['S05'])], -.06, 1); SD1 = sandal('SDL1', M_bir); ngambang(SD1, -1.35, -.55, .0, [(0, S['S03']), (S['S04'], S['S05'])], .08, 2); SD2 = sandal('SDL2', M_mrh); ngambang(SD2, .15, -.75, .0, [(0, S['S03']), (S['S04'], S['S05'])], .05, 3)
BK2 = bebek('BBK2', 1.35); ngambang(BK2, .74, -.55, -.03, [(S['S05'], S['S06'])], -.02)
SKL = empty('SKALA', (1.24, -.75, 0)); rbox('SK_a', (.12, .03, 1.7), (0, 0, .85), M_pth, SKL, .01); [rbox('SK_b', (.06 if i % 5 else .10, .012, .012), (.0, -.018, .1 * i), M_mrh, SKL, .001) for i in range(1, 17)]; spans(SKL, [(S['S05'], S['S06'])])
# hujan
HJ = empty('HUJAN'); random.seed(5); vs, fs = [], []
for i in range(900):
    x, y, z = random.uniform(-9, 9), random.uniform(-2.2, 6), random.uniform(0, 5)
    if abs(x) < 2.45 and y < 3.5: continue
    for k in (0, 5): n = len(vs); vs += [(x, y, z + k), (x + .010, y, z + k), (x + .035, y, z + k + .34), (x + .025, y, z + k + .34)]; fs.append((n, n + 1, n + 2, n + 3))
me = bpy.data.meshes.new('hujan'); me.from_pydata(vs, [], fs); q = link(bpy.data.objects.new('hujan', me), M_hjn, HJ); q.visible_shadow = False; bake(HJ, 'location', FT, [(0, 0, -((t * 9) % 5)) for t in FT]); spans(HJ, [(S['S04'], T_KRD), (S['S10'], T_JGT), (S['S18'], T_NGO)])
# ================================================================ RUMAH
WX, DY, WH = 1.85, 2.9, 2.55
H = empty('RUMAH'); bake(H, 'location', FT, [(Hxf(t), 0, Hzf(t)) for t in FT]); bake(H, 'rotation_euler', FT, [(0, Haf(t), 0) for t in FT])
def boxes(name, bx_, mats, parent=None):
    vs, fs, mi = [], [], []
    for (x0, x1, y0, y1, z0, z1), m in bx_:
        k = len(vs); vs += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; fs += [(k, k + 3, k + 2, k + 1), (k + 4, k + 5, k + 6, k + 7), (k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 3, k, k + 4, k + 7)]; mi += [m] * 6
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); [me.materials.append(m) for m in mats]
    for f, m in zip(me.polygons, mi): f.material_index = m
    return link(bpy.data.objects.new(name, me), None, parent)
def tembok_bata(parent, z0, seed=1):
    """belakang + samping (depan kebuka), bata kelihatan dari dalam dan di ujung depan"""
    rr = random.Random(seed); L_ = []; BL, RH, g, th = .27, .115, .009, .13; n = int(WH / RH)
    L_ += [((-WX, WX, DY - th + .012, DY - .012, 0, n * RH), 3), ((-WX + .012, -WX + th - .012, .012, DY, 0, n * RH), 3), ((WX - th + .012, WX - .012, .012, DY, 0, n * RH), 3)]
    for r_ in range(n):
        a, b = r_ * RH + g, (r_ + 1) * RH - g; x = -WX - (BL / 2 if r_ % 2 else 0)
        while x < WX:
            p, q = max(x, -WX), min(x + BL, WX)
            if q - p > .05: L_.append(((p + g, q - g, DY - th, DY, a, b), rr.choice((0, 0, 1, 2))))
            x += BL
        y = 0 - (BL / 2 if r_ % 2 else 0)
        while y < DY - th:
            p, q = max(y, 0), min(y + BL, DY - th)
            if q - p > .05: [L_.append(((x0, x0 + th, p + g, q - g, a, b), rr.choice((0, 0, 1, 2)))) for x0 in (-WX, WX - th)]
            y += BL
    o = boxes('TB', L_, M_bt + [M_sps], parent); o.location.z = z0; return o
def tembok_papan(parent, z0):
    L_ = []; w_ = .23; n = int(round(2 * WX / w_)) + 1; g = .006; th = .05; JX0, JX1, JZ0, JZ1 = -1.16, -.34, 1.10, 1.80
    for i in range(n):
        x = -WX + i * w_; a, b = x + g, min(x + w_ - g, WX)
        if b - a < .02: continue
        if b > JX0 and a < JX1:
            L_ += [((a, b, DY - th, DY, 0, JZ0), i % 3), ((a, b, DY - th, DY, JZ1, WH), i % 3)]
            if a < JX0 - .02: L_.append(((a, JX0, DY - th, DY, JZ0, JZ1), i % 3))
            if b > JX1 + .02: L_.append(((JX1, b, DY - th, DY, JZ0, JZ1), i % 3))
        else: L_.append(((a, b, DY - th, DY, 0, WH), i % 3))
    L_ += [((p, q, DY - .012, DY + .012, u, v), 3) for p, q, u, v in ((-WX, WX, 0, JZ0), (-WX, WX, JZ1, WH), (-WX, JX0, JZ0, JZ1), (JX1, WX, JZ0, JZ1))] + [((x0 + .02, x0 + .03, 0, DY, 0, WH), 3) for x0 in (-WX, WX - th)]
    m = int(DY / w_)
    for i in range(m + 1): y = i * w_; [L_.append(((x0, x0 + th, y + g, min(y + w_ - g, DY), 0, WH), (i + 1) % 3)) for x0 in (-WX, WX - th)]
    L_ += [((x0, x0 + .11, -.03, .09, 0, WH), 3) for x0 in (-WX - .02, WX - .09)] + [((-WX, WX, -.03, .07, WH - .11, WH), 3)]
    o = boxes('TP', L_, M_pp + [M_kyt], parent); o.location.z = z0; return o
def atap(parent, z0, m, seng=False):
    g = empty('ATAP', (0, 0, z0 + WH), parent); ex = .15 if seng else .35; a = prism_yz('AT_g', [(-.55, -.10), (DY / 2, 1.05), (DY + .5, -.10), (DY / 2, .93)], -WX - ex, WX + ex, m); a.parent = g; rbox('AT_l', (2 * WX + 2 * ex + .03, .05, .15), (0, -.56, -.10), M_pth, g, .015); tube('AT_n', [(-WX - ex - .02, DY / 2, 1.05), (WX + ex + .02, DY / 2, 1.05)], .06, m, g)
    for i in range(17): x = (-WX - ex + .07) + i * (2 * WX + 2 * ex - .14) / 16; tube('AT_r', [(x, -.55, -.085), (x, DY / 2, 1.07)], .020, m, g, 3)
    for s_ in (-1, 1): q = prism_yz('AT_s', [(.02, 0), (DY / 2, .92), (DY - .02, 0)], s_ * WX - (.10 if s_ > 0 else 0), s_ * WX + (.10 if s_ < 0 else 0), M_ptx if not seng else M_pp[1]); q.parent = g
    return g
def jendela(parent, x, z, y, bolong=False):
    g = empty('JD', (x, y, z), parent)
    if bolong: [rbox('JD_a', sz, p, M_pth, g, .012) for sz, p in (((.98, .07, .08), (0, 0, .39)), ((.98, .07, .08), (0, 0, -.39)), ((.08, .07, .86), (.45, 0, 0)), ((.08, .07, .86), (-.45, 0, 0)))]
    else: rbox('JD_a', (.98, .07, .86), (0, 0, 0), M_pth, g, .015); rbox('JD_b', (.82, .08, .70), (0, -.005, 0), M_kac, g, .005)
    rbox('JD_c', (.05, .09, .72), (0, -.01, 0), M_pth, g, .006); [rbox('JD_t', (.17, .05, .86), (s_ * .43, -.06, -.02), M_mrh, g, .02) for s_ in (-1, 1)]; rbox('JD_g', (1.12, .05, .07), (0, -.07, .45), M_kyt, g, .01); return g
def lemari(parent): g = empty('LMR', (0, 0, 0), parent); rbox('LM_a', (.80, .46, 1.36), (0, 0, .70), M_kyt, g, .02); [rbox('LM_p', (.36, .03, 1.20), (s_ * .19, -.235, .71), M_kay, g, .012) for s_ in (-1, 1)]; [sphere('LM_h', (s_ * .045, -.262, .72), .022, M_kun, seg=12, parent=g) for s_ in (-1, 1)]; return g
def kasur(parent, kaki=True):
    g = empty('KSR', (0, 0, 0), parent)
    if kaki: rbox('KS_k', (1.72, .86, .13), (0, 0, .20), M_kay, g, .02); [rbox('KS_t', (.08, .08, .22), (sx * .80, sy * .37, .11), M_kyt, g, .01) for sx in (-1, 1) for sy in (-1, 1)]; rbox('KS_s', (.07, .88, .62), (-.86, 0, .42), M_kyt, g, .02)
    m = empty('KSM', (0, 0, .27 if kaki else 0), g); rbox('KS_a', (1.66, .82, .20), (0, 0, .10), M_ksr, m, .06); [rbox('KS_g', (.025, .826, .19), (x, 0, .10), M_btl, m, .006) for x in (-.5, -.2, .1, .4, .7)]; q = sphere('KS_b', (-.62, 0, .24), .21, M_btl, sx=.75, sy=1.35, sz=.40, seg=28, parent=m); return g, m
def isi(parent, z, lamp=True):
    g = empty('ISI', (0, 0, z), parent); rbox('IS_f', (.42, .03, .34), (.42, DY - .16, 1.62), M_kun, g, .01); rbox('IS_f2', (.34, .035, .26), (.42, DY - .165, 1.62), M_btl, g, .004); sphere('IS_m', (.42, DY - .19, 1.60), .07, M_orn, sy=.2, seg=16, parent=g)
    if lamp: cyl('IS_l', (0, 1.2, WH - .55), .008, .55, M_hit, seg=8, parent=g); lathe('IS_l2', [(.03, .13), (.17, .0), (.16, .0), (.03, .11)], M_mrh, g, (0, 1.2, WH - .68), 28); sphere('IS_l3', (0, 1.2, WH - .67), .055, M_lam, seg=16, parent=g)
    return g
# ---- A: rumah bata lama (S01-S05)
SA = [(0, S['S05'] + 0), ]; HA = empty('HA'); mv(HA, 'location', [(0, (0, 0, .08)), (T_TGI, (0, 0, .08)), (T_TGI + .55, (0, 0, .66)), (T_TGI + .70, (0, 0, .60))]); spans(HA, [(0, S['S06'])])
box('A_lt', -WX, WX, 0, DY, -.08, 0, M_btn, parent=HA); q = box('A_lt2', -WX + .13, WX - .13, .01, DY - .13, 0, .012, tex_mat('ubin', (.90, .84, .72), (.80, .73, .60), .55, 4, .06), parent=HA); tembok_bata(HA, 0); atap(HA, 0, M_gen); jendela(HA, -.75, 1.45, DY - .16); isi(HA, 0)
PD = box('PONDASI', -WX - .10, WX + .10, -.10, DY + .1, 0, 1.0, M_btn); mv(PD, 'scale', [(0, (1, 1, .02)), (T_TGI, (1, 1, .02)), (T_TGI + .55, (1, 1, .58)), (T_TGI + .70, (1, 1, .52))]); key(PD, 'scale', S['S06'], Z, ip='CONSTANT')
[rbox('PD_u', (.9, .28, .19), (0, -.24, .095 + 0), M_btn, None, .02) for _ in (0,)]; UD = bpy.data.objects['PD_u']; popin(UD, T_TGI + .5, S['S06']); UD2 = rbox('PD_u2', (.9, .30, .38), (0, -.11, .19), M_btn, None, .02); popin(UD2, T_TGI + .4, S['S06'])
LA_ = lemari(HA); LA_.location = (1.22, 2.42, 0); LA_.scale = (1.0,) * 3
KA, KAm = kasur(None, False)                                              # kasur ngambang
KBZ = lambda t: Lf(t) - .07 if t < S['S03'] else (Lf(t) - .07 if t >= S['S04'] else .72)
bake(KA, 'location', FT, [(-.52, .95, KBZ(t) if t < S['S03'] else max(.62 + .30, KBZ(t))) for t in FT]); bake(KA, 'rotation_euler', FT, [(R(2) * math.sin(t * 2.3), R(3.0) * math.sin(t * 1.8), R(-4) + R(3) * math.sin(t * .9)) if t < S['S03'] or t >= S['S04'] else (0, 0, 0) for t in FT]); spans(KA, [(0, S['S03']), (S['S04'], S['S05'])])
KA2, _ = kasur(HA, True); KA2.location = (-.62, 1.9, 0); spans(KA2, [(S['S03'], S['S04']), (S['S05'], S['S06'])])
SLA = rbox('SLM_a', (.86, .86, .05), (.34, 0, .215), M_slm, KAm, .02)
# ---- rakit drum (S06-)
RK = empty('RAKIT', (0, 0, 0), H); spans(RK, [(S['S06'], S['S21']), (S['S23'], END)])
RD_, DX = .275, (-1.46, -.73, 0, .73, 1.46); DRUMS = []
def drum(nm, parent, L_=1.16):
    g = empty(nm, (0, 0, 0), parent); cincin('DR_b', RD_ - .02, RD_, 0, L_, M_drm, g); cylY('DR_t', (0, .035, 0), RD_ - .018, .03, M_drt, g, 40); cylY('DR_t2', (0, L_ - .03, 0), RD_ - .018, .03, M_drt, g, 40); [cincin('DR_r', RD_ - .005, RD_ + .014, y - .018, y + .018, M_drt, g) for y in (.03, L_ * .36, L_ * .64, L_ - .03)]; [cylY('DR_s', (s_ * .13, .012, .06), .035, .03, M_mrh if s_ < 0 else M_pth, g, 20) for s_ in (-1, 1)]; return g
for i, x in enumerate(DX):
    for j, y in enumerate((.10, 1.52)): g = drum('DRUM', RK); g.location = (x, y, RD_ + .005); popin(g, T_DRM + i * .15 + j * .07, None, .24); DRUMS.append(g)
box('RK_l', -WX - .05, WX + .05, -.05, DY + .05, FL - .06, FL, M_kay, parent=RK); [rbox('RK_b', (2 * WX + .14, .10, .10), (0, y, FL - .11), M_kyt, RK, .012) for y in (.02, 1.42, DY - .05)]; [box('RK_g', x, x + .012, -.055, DY + .04, FL - .062, FL + .003, M_kyt, parent=RK) for x in [i * .30 - 1.65 for i in range(12)]]
[rbox('RK_p', (.03, .025, .50), (x + s_ * .285, .07, FL - .33), M_bjt, RK, .004) for x in DX for s_ in (-1, 1)]
TPN = empty('PENYANGGA'); [rbox('PY', (.12, .12, .62), (sx * 1.80, y, .31), M_kyt, TPN, .01) for sx in (-1, 1) for y in (.1, DY - .1)]; spans(TPN, [(S['S06'], T_DRM + .75)])
# udara di dalam drum (S07)
UDG = empty('UDR', (0, 0, 0), RK); cylY('UD_a', (0, .062, RD_ + .005), RD_ - .035, .03, M_udr, UDG, 44); tx('UDARA', .135, M_ink2, UDG, (0, .030, RD_ + .005), ex=.006); [(cylY('UD_a', (x, .062, RD_ + .005), RD_ - .035, .03, M_udr, UDG, 44), tx('UDARA', .135, M_ink2, UDG, (x, .030, RD_ + .005), ex=.006)) for x in (-.73, .73)]; popin(UDG, W('S07', 'udara', 1, .1), S['S08'], .22)
PNA = empty('PNH', (0, YC - .10, 0)); bake(PNA, 'location', FT, [(0, YC - .10, max(0, Hzf(t)) - .20 + .05 * math.sin(t * 9)) for t in FT])
for x in (-.44, 0, .44): prism('PN_a', [(x - .05, -.02), (x + .05, -.02), (x + .05, .11), (x + .10, .11), (x, .25), (x - .10, .11), (x - .05, .11)], -.03, .03, M_pnh, parent=PNA)
spans(PNA, [(T_JD7, T_KYK)])
# ---- C: tembok bata di atas drum (S08)
HC = empty('HC', (0, 0, 0), RK); mv(HC, 'location', [(T_TBT - .25, (0, 0, 2.6)), (T_TBT + .12, (0, 0, 0)), (T_TBT + .2, (0, 0, .05)), (T_TBT + .28, (0, 0, 0))]); tembok_bata(HC, FL, 4); aC = atap(HC, FL, M_gen); jendela(HC, -.75, FL + 1.45, DY - .16); isi(HC, FL); spans(HC, [(T_TBT - .25, T_GNT)])
random.seed(9)
for i in range(46):                                                       # gelembung drum kelelep
    t0 = T_BRT + .05 + random.uniform(0, S['S09'] - T_BRT - .2); x = random.uniform(-1.9, 1.9); o = sphere('GLB', (0, 0, 0), random.uniform(.02, .055), M_udr, seg=12); ts = [t0 + k * F1 for k in range(14)]; bake(o, 'location', ts, [(x + .03 * math.sin(k * .9 + i), -.45 + random.uniform(-.5, .2) * 0, min(.10 + k * .055, Lf(t0) + .02)) for k in range(14)]); spans(o, [(t0, t0 + 14 * F1)])
# ---- D: tembok papan (S09-)
HDP = empty('HDP', (0, 0, FL), RK); popin(HDP, T_GNT, None, .30); HD = empty('HD', (0, 0, -FL), HDP); tembok_papan(HD, FL); aD = atap(HD, FL, M_sng, True); jendela(HD, -.75, FL + 1.45, DY - .06, True); isi(HD, FL); IN = empty('IN', (0, 0, FL), HD)
rbox('IN_rk', (.80, .20, .04), (1.36, DY - .17, 1.22), M_kyt, IN, .01); [lathe('IN_tp', [(.001, 0), (.05, 0), (.06, .10), (.05, .16), (.001, .17)], m, IN, (1.10 + i * .17, DY - .17, 1.24), 20) for i, m in enumerate((M_mrh, M_tos, M_kun, M_bir))]; [rbox('IN_kr', (1.3, .9, .012), (.15, .75, .008), M_slm, IN, .004)]; KD, KDm = kasur(IN, True); LD = lemari(IN)
KDX = lambda t: (-.80, 2.12, 0); bake(KD, 'location', FT, [(-.82, 2.12, 0) if not S['S20'] <= t < S['S21'] else (-.15, 1.15, 0) for t in FT])
def LDx(t):
    if t < T_GSR: return .55
    if t < S['S16']: return eas(t, T_GSR, T_MRG + .1, .55, 1.38)
    return eas(t, T_BRG - .1, T_KRI - .1, 1.38, .55)
bake(LD, 'location', FT, [((LDx(t) if S['S15'] <= t < T_KRI else .55), (.98 if S['S15'] <= t < T_KRI else 2.40), 0) for t in FT]); kecuali(LD, [(S['S20'], S['S21'])])
SLD = rbox('SLM_d', (1.12, .90, .10), (.24, 0, .28), M_slm, KDm, .045); spans(SLD, [(0, S['S20']), (S['S21'], END)]); SL2 = empty('SLM_e', (.27, 0, .18), KDm); rbox('SLM_f', (1.16, .92, .36), (0, 0, .16), M_slm, SL2, .15); rbox('SLM_g', (.16, .925, .37), (-.50, 0, .16), M_ksr, SL2, .07)
key(SL2, 'scale', 0, Z, ip='CONSTANT'); t = S['S20']; k = 0
while t < S['S21'] - .1: key(SL2, 'scale', t, (1, 1, 1 + .10 * (k % 2)), ip='SINE', ease='EASE_IN_OUT'); t += .85; k += 1
key(SL2, 'scale', S['S21'] - F1, (1, 1, 1), ip='CONSTANT'); key(SL2, 'scale', S['S21'], Z, ip='CONSTANT')
BOL = sphere('BOLA', (0, 0, 0), .13, M_orn, seg=28, parent=IN); bake(BOL, 'location', FT, [(eas(t, T_MRG - .1, T_MRG + .75, -.9, 1.45) if S['S15'] <= t < S['S16'] else -1.45, .42, .13) for t in FT]); bake(BOL, 'rotation_euler', FT, [(0, eas(t, T_MRG - .1, T_MRG + .75, 0, 18), 0) if S['S15'] <= t < S['S16'] else (0, 0, 0) for t in FT])
kecuali(BOL, [(S['S13'], S['S14'])])
ZZ = empty('ZZZ', (0, 0, 0), IN)
for i in range(3):
    o = tx('Z', .17 + .07 * i, M_pth, ZZ, (0, 0, 0)); ts = [t for t in FT if T_NGO <= t < S['S21']]; f_ = lambda t: ((t - T_NGO) * .75 + i / 3) % 1; bake(o, 'location', ts, [(-.62 + .30 * f_(t) + .05 * math.sin(f_(t) * 9), .55, .92 + .85 * f_(t)) for t in ts]); bake(o, 'scale', ts, [(min(1, f_(t) * 4, (1 - f_(t)) * 4),) * 3 for t in ts]); key(o, 'scale', 0, Z, ip='CONSTANT'); key(o, 'scale', S['S21'], Z, ip='CONSTANT')
# ---- tiang pemandu + cincin
PX_, PYS = 2.50, (.16, DY - .25); POSTS = []; TP0 = {(-1, 0): T_TCP - .55, (1, 0): T_TCP - .05, (-1, 1): T_TCP + .35, (1, 1): T_TCP + .65}
for (s_, k), t0 in TP0.items():
    g = empty('TIANG', (s_ * PX_, PYS[k], 0)); cyl('TI_a', (0, 0, -1.7), .075, 6.6, M_bja, seg=28, parent=g, smooth=True); cyl('TI_b', (0, 0, 4.88), .10, .07, M_mrh, seg=28, parent=g); [cyl('TI_c', (0, 0, z), .077, .05, M_mrh, seg=28, parent=g) for z in (1.0, 2.0, 3.0, 4.0)]
    ps = [(t0 - .3, 3.6)] + [(t0 + d, z) for d, z in ((0, 1.35), (.12, 1.40), (.24, .72), (.34, .76), (.46, 0))]; mv(g, 'location', [(t, (s_ * PX_, PYS[k], z)) for t, z in ps]); spans(g, [(t0 - .3, S['S21']), (S['S23'], END)]); POSTS.append(g)
    c = empty('CINCIN', (s_ * PX_, PYS[k], FL - .10), RK); torus('CN_a', .160, .036, M_kun, c, (0, 0, 0)).rotation_euler = (R(90), 0, 0); torus('CN_a', .160, .036, M_kun, c, (0, 0, -.20)).rotation_euler = (R(90), 0, 0); rbox('CN_b', (.46, .07, .26), (-s_ * .40, 0, -.10), M_bjt, c, .012); popin(c, T_CNC - .15 + .06 * k)
    ln = torus('TI_l', .17, .05, M_tnh, None, (s_ * PX_, PYS[k], .02)); ln.rotation_euler = (R(90), 0, 0); popin(ln, t0 + .2)
# ---- pipa & selang
SG = empty('SELANG'); PSX, PSY = -.36, -.55; tube('SG_p', [(PSX, PSY, -1.6), (PSX, PSY, .20)], .055, M_pth, SG); cyl('SG_k', (PSX, PSY, .17), .075, .09, M_bir, seg=20, parent=SG); cyl('SG_i', (PSX, YC - .02, -1.6), .001, .001, M_pth, parent=SG)
PK = empty('PIPA_K', (0, 0, 0), RK); cyl('PK_a', (.36, -.16, FL - .28), .05, .34, M_pth, seg=20, parent=PK); cyl('PK_b', (.36, -.16, FL - .31), .072, .08, M_bir, seg=20, parent=PK); tube('PK_c', [(.36, -.16, FL + .05), (.36, -.16, FL + .52), (.36, -.30, FL + .52), (.36, -.32, FL + .44)], .040, M_pth, PK); rbox('PK_d', (.18, .035, .03), (.36, -.20, FL + .60), M_mrh, PK, .01); cyl('PK_e', (.36, -.20, FL + .52), .018, .08, M_bja, seg=12, parent=PK); spans(PK, [(S['S17'], S['S18'])])
def selpts(z):                                                            # selang: ujung bawah tetap, ujung atas ikut rumah, panjang tetap 2.0
    a, b = Vector((PSX, PSY, .24)), Vector((.36, -.16, FL - .30 + z)); L0 = 1.62; best = None; n = 40
    lo, hi = 0, 3.0
    def crv(h): return [a.lerp(b, u) + Vector((.0 + .55 * h * math.sin(math.pi * u) * math.cos(math.pi * u) * 1.2, -.10 * math.sin(math.pi * u), h * math.sin(math.pi * u) * (.30 - .62 * u))) for u in [i / n for i in range(n + 1)]]
    for _ in range(24):
        m_ = (lo + hi) / 2; c = crv(m_); ln = sum((c[i + 1] - c[i]).length for i in range(n)); lo, hi = (m_, hi) if ln < L0 else (lo, m_)
    return [Vector((p.x, p.y, max(p.z, .05))) for p in crv(lo)]
cu = bpy.data.curves.new('SLG', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('POLY'); P0 = selpts(0); sp.points.add(len(P0) - 1); cu.bevel_depth = .05; cu.bevel_resolution = 5; cu.use_fill_caps = True
for p, c in zip(sp.points, P0): p.co = (*c, 1)
SLO = link(bpy.data.objects.new('SLG', cu), M_slg, SG); TS17 = [t for t in FT if S['S17'] <= t < S['S18']]
for t in TS17[::2]:
    for p, c in zip(sp.points, selpts(Hzf(t))): p.co = (*c, 1); p.keyframe_insert('co', frame=fr(t))
popin(SLO, T_SLG, S['S18']); PKU = tube('PK_u', [(PSX, PSY, .20), (PSX, PSY, .34), (.36, -.16, .34), (.36, -.16, FL - .28)], .052, M_pth, SG); spans(PKU, [(S['S17'], T_SLG)]); spans(SG, [(S['S17'], S['S18'])])
# ---- lain-lain main
PLM = empty('PLM'); torus('PL_a', .30, .105, M_orn, PLM, (0, 0, 0)).rotation_euler = (R(90), 0, 0); [setattr(rbox('PL_b', (.10, .235, .235), (.30 * math.cos(a), .30 * math.sin(a), 0), M_pth, PLM, .10), 'rotation_euler', (0, 0, a)) for a in (.4, 1.97, 3.54, 5.11)]; bake(PLM, 'location', FT, [(-.25, -.62, Lf(t) + .02) for t in FT]); spans(PLM, [(T_KYK, S['S08'])])
PAP = empty('PAPANB'); [rbox('PB_a', (1.5, .20, .035), (0, .03 * i, .04 * i), M_pp[i % 3], PAP, .006) for i in range(3)]; spans(PAP, [(S['S09'], T_TB9)])
PALU = empty('PALU'); cyl('PA_g', (0, 0, -.42), .017, .50, M_kay, seg=12, parent=PALU); rbox('PA_k', (.24, .13, .13), (0, 0, -.42), M_bjt, PALU, .015)
BAN = empty('BAN'); torus('BN_a', .40, .16, M_krt, BAN, (0, 0, 0)).rotation_euler = (R(90), 0, 0); cyl('BN_v', (.25, -.16, .02), .012, .07, M_bja, seg=8, parent=BAN); BNX = lambda t: eas(t, S['S24'] - .1, T_MSH - .1, 3.6, .66) if t < T_MSH else .66
bake(BAN, 'location', FT, [(BNX(t), -.78, Lf(t) + .04) for t in FT]); spans(BAN, [(S['S24'], S['S26'])])
# arus deras (S23)
AR = empty('ARUS'); random.seed(8); vs, fs = [], []
for i in range(150):
    x, y, L_ = random.uniform(0, 12), random.uniform(YC + .02, 5), random.uniform(.5, 1.6); w_ = random.uniform(.015, .04); z = random.uniform(.004, .02)
    for k in (-12, 0, 12): n = len(vs); vs += [(x + k, y - w_, z), (x + k + L_, y - w_ * .4, z), (x + k + L_, y + w_ * .4, z), (x + k, y + w_, z)]; fs.append((n, n + 1, n + 2, n + 3))
me = bpy.data.meshes.new('arus'); me.from_pydata(vs, [], fs); link(bpy.data.objects.new('arus', me), new_mat('buih', (.95, .98, 1), .5, emit=.35), AR).visible_shadow = False; bake(AR, 'location', FT, [((t * 6.5) % 12 - 6, 0, Lf(t)) for t in FT]); spans(AR, [(S['S23'], S['S24'])])
for i, (x0, y, v) in enumerate(((-4.6, -.7, 5.2), (-7.0, -.95, 5.6), (-10.0, -.2, 5.0))):
    g = empty('KYU'); q = cyl('KY_a', (-.6, 0, 0), .11, 1.3, M_kyt, seg=16, parent=g); q.rotation_euler = (0, R(90), 0); tube('KY_b', [(.1, 0, .05), (.25, -.1, .35), (.35, -.12, .5)], .03, M_kyt, g); bake(g, 'location', FT, [(x0 + v * (t - S['S23']), y, Lf(t) + .03) for t in FT]); spans(g, [(S['S23'], T_JNG)])
XB_ = 34.0; RB = empty('RAMBU', (XB_ + .02, .75, 0)); cyl('RB_t', (0, 0, 0), .04, 1.75, M_bja, seg=16, parent=RB); rbox('RB_a', (1.05, .05, .52), (0, -.03, 1.72), new_mat('hijau_rambu', (.02, .42, .16), .5), RB, .03); tx('TITIK', .17, M_pth, RB, (0, -.062, 1.83)); tx('KUMPUL', .17, M_pth, RB, (0, -.062, 1.63)); BKT = prism_yz('BUKIT', [(-1.1, -.1), (-.62, .80), (.9, .94), (9, 1.9), (30, 2.2), (30, -.1)], XB_ - 9, XB_ + 9, M_grs); TND = empty('TENDA', (XB_ - 1.55, 2.6, 1.05)); prism('TD_a', [(-1.0, 0), (1.0, 0), (0, 1.35)], 0, 2.2, M_orn, parent=TND); prism('TD_b', [(-.38, 0), (.38, 0), (0, .85)], -.02, .02, M_kyt, parent=TND); [nat(f, (XB_ + x, y, 1.0 + .11 * max(0, y - .9)), r_, s) for f, x, y, r_, s in (('CommonTree_1', 2.6, 5.5, 1, .9), ('CommonTree_3', -4.0, 6.0, 0, .9), ('CommonTree_2', .3, 9.5, 2, 1.0), ('Bush_Common_Flowers', 1.9, 1.8, 0, .5), ('Bush_Common', -3.0, 2.2, 0, .5), ('Flower_3_Group', -1.2, .9, 0, .20), ('Flower_3_Group', 1.3, .8, 1, .20), ('Grass_Common_Short', -1.5, .6, 1, .3), ('Grass_Common_Short', .9, 1.6, 1, .3))]; spans(BKT, [(T_TTP, S['S24'])]); RB.location.z = 1.10; spans(RB, [(T_TTP, S['S24'])])
LOK_A = [o for o in bpy.data.objects if o not in N0]
# ================================================================ lokasi B: Belanda
N0 = set(bpy.data.objects); OB = 400; T21 = [t for t in FT if S['S21'] - .1 <= t <= S['S22'] + .1]
LB = lambda t: .9 + 5.5 * (0 if t < T_DRC else sm((t - T_DRC - .1) / (W('S21', 'setengah') + .25 - T_DRC)))
box('B_dsr', OB - 60, OB + 60, 0, 120, -6, 0, M_tnh); wb = empty('AIRB'); [setattr(o, 'visible_shadow', False) for o in (link(bpy.data.objects.new('ab_a', bpy.data.meshes['air_a']), None, wb), link(bpy.data.objects.new('ab_d', bpy.data.meshes['air_d']), None, wb))]; bake(wb, 'location', T21, [(OB, .0 - YC, 0) for t in T21]); bake(wb, 'scale', T21, [(1, 1, LB(t)) for t in T21])
for i, (x, m) in enumerate(((-4.1, (.95, .72, .12)), (0, (.16, .52, .42)), (4.1, (.14, .38, .72)))):
    g = empty('B_rm', (OB + x, 2.4, 0)); bake(g, 'location', T21, [(OB + x, 2.4, LB(t) - .55) for t in T21]); mm = tex_mat('blnd%d' % i, m, tuple(v * .82 for v in m), .7, 6, .15, 'wave'); rbox('B_hl', (3.3, 3.4, 1.0), (0, 1.6, .25), M_btn, g, .05); rbox('B_bd', (3.0, 3.0, 2.3), (0, 1.6, 1.9), mm, g, .04); ark = lambda a_, b_: [(a_ * math.cos(math.pi * k / 24), 3.0 + b_ * math.sin(math.pi * k / 24)) for k in range(25)]; prism('B_at', ark(1.70, .95), -.15, 3.35, M_bjt, parent=g); prism('B_at2', ark(1.50, .80), -.17, -.10, mm, parent=g)
    rbox('B_pt', (.75, .06, 1.55), (-.75, .08, 1.55), M_pth, g, .02); rbox('B_pt2', (.60, .06, 1.40), (-.75, .06, 1.55), M_kyt, g, .02); [(rbox('B_jd', (.95, .06, .85), (.65, .08, z), M_pth, g, .02), rbox('B_jk', (.80, .06, .70), (.65, .06, z), M_kac, g, .01), rbox('B_jp', (.04, .07, .72), (.65, .05, z), M_pth, g, .004)) for z in (1.75, )]; rbox('B_jd', (.9, .06, .50), (0, -.17, 3.34), M_pth, g, .02); rbox('B_jk', (.76, .06, .38), (0, -.19, 3.34), M_kac, g, .01); rbox('B_tr', (3.2, .8, .06), (0, -.2, .78), M_kay, g, .01); [tube('B_rl', [(-1.55, -.58, .8 + z), (1.55, -.58, .8 + z)], .02, M_pth, g) for z in (.35, .65)]; [cyl('B_rt', (-1.55 + k * .62, -.58, .78), .018, .68, M_pth, seg=8, parent=g) for k in range(6)]; [torus('B_cn', .20, .05, M_kun, g, (s_ * 1.86, 1.2, .5)).__setattr__('rotation_euler', (R(90), 0, 0)) for s_ in (-1, 1)]
for x in (-6.0, -2.05, 2.05, 6.0): cyl('B_ti', (OB + x, 3.6, 0), .13, 9.6, M_bja, seg=28, smooth=True); cyl('B_tj', (OB + x, 3.6, 9.55), .17, .14, M_mrh, seg=28)
prism_yz('B_tg', [(10, 0), (16, 6.9), (19, 6.9), (30, 0)], OB - 70, OB + 70, M_grs); MGX = OB - 5.2; cyl('B_kn', (MGX, 17.6, 6.6), 1.5, 5.2, M_ptx, seg=10, r2=.95); cyl('B_kn2', (MGX, 17.6, 11.8), 1.1, .9, M_kyt, seg=10, r2=.25); BL_ = empty('BLG', (MGX, 16.3, 11.4)); [setattr(rbox('B_bl', (.42, .06, 3.3), (1.75 * math.sin(R(a)), 0, 1.75 * math.cos(R(a))), M_pth, BL_, .01), 'rotation_euler', (0, R(a), 0)) for a in (0, 90, 180, 270)]; bake(BL_, 'rotation_euler', T21, [(0, t * .9, 0) for t in T21])
MTR = empty('MTR', (OB + 2.05, 1.35, 0)); rbox('MT_a', (.46, .05, 5.5), (0, 0, .9 + 2.75), M_kun, MTR, .01); [rbox('MT_g', (.40 if i % 10 == 0 else .20, .02, .035), (-.02 if i % 10 == 0 else -.12, -.035, .9 + i * .1), M_ink2, MTR, .002) for i in range(1, 55)]; [tx(str(i), .30, M_ink2, MTR, (.10, -.04, .9 + i + .17)) for i in range(1, 6)]; popin(MTR, T_DRC - .05); PLT = empty('PLT', (OB + 2.05, 1.1, 0)); rbox('PL_x', (2.5, .05, .95), (0, 0, 7.05), M_mrh, PLT, .07); tx('5,5 m', .72, M_pth, PLT, (0, -.04, 7.02)); popin(PLT, W('S21', 'lima', 1, .05))
[nat(f, (OB + x, y, z), r_, s) for f, x, y, z, r_, s in (('CommonTree_1', 6, 17.5, 6.8, 1, 1.0), ('CommonTree_3', 9.5, 18, 6.8, 0, 1.1), ('CommonTree_2', 1.5, 18, 6.8, 2, .9), ('Bush_Common_Flowers', -1.5, 16.6, 6.9, 0, .8), ('Bush_Common', 3.6, 16.6, 6.9, 0, .8))]
for a in ((-9, 40, 17, 2.8), (6, 44, 21, 3.4), (15, 40, 14, 2.6)): g = empty('AWB', (OB + a[0], a[1], a[2])); [sphere('AWB_s', (dx * a[3], 0, dz * a[3]), r_ * a[3], M_awn, sz=.82, seg=24, parent=g) for dx, dz, r_ in ((0, 0, .62), (.62, -.08, .46), (-.6, -.1, .44), (.2, .25, .4))]
LOK_B = [o for o in bpy.data.objects if o not in N0]
# ================================================================ lokasi C: Demak
N0 = set(bpy.data.objects); OC = 800; T22 = [t for t in FT if S['S22'] - .1 <= t <= S['S23'] + .1]; LC = lambda t: 1.25 + .07 * math.sin((t - S['S22']) * 2.2)
box('C_dsr', OC - 60, OC + 60, -1.0, 140, -6, 0, M_tnh); wc = empty('AIRC', (OC, -1.0 - YC, 0)); [setattr(o, 'visible_shadow', False) for o in (link(bpy.data.objects.new('ac_a', bpy.data.meshes['air_a']), None, wc), link(bpy.data.objects.new('ac_d', bpy.data.meshes['air_d']), None, wc))]; bake(wc, 'scale', T22, [(1, 1, LC(t)) for t in T22])
def rapung(x, y, m, mr):
    g = empty('C_rm', (OC + x, y, 0)); bake(g, 'location', T22, [(OC + x, y, LC(t)) for t in T22]); bake(g, 'rotation_euler', T22, [(0, R(1.1) * math.sin(t * 2 + x), 0) for t in T22]); rbox('C_ps', (3.7, 3.4, .34), (0, 1.5, .02), M_btn, g, .04); rbox('C_lt', (3.8, 3.5, .07), (0, 1.5, .22), M_kay, g, .01); rbox('C_bd', (2.9, 2.3, 1.95), (0, 1.9, 1.22), m, g, .03); q = prism_yz('C_at', [(.25, 2.10), (1.9, 3.05), (3.5, 2.10), (1.9, 2.93)], -1.75, 1.75, mr); q.parent = g; [q2 for q2 in [prism_yz('C_as', [(.8, 2.18), (1.9, 2.90), (3.0, 2.18)], s_ * 1.42 - .04, s_ * 1.42 + .04, m) for s_ in (-1, 1)] if not setattr(q2, 'parent', g)]; rbox('C_pt', (.72, .05, 1.5), (-.6, .74, 1.0), M_tos, g, .015); rbox('C_jd', (.92, .05, .80), (.65, .74, 1.35), M_pth, g, .015); rbox('C_jk', (.76, .06, .64), (.65, .73, 1.35), M_kac, g, .01); [cyl('C_tr', (s_ * 1.7, .0, .25), .04, 1.9, M_kyt, seg=12, parent=g) for s_ in (-1, 1)]; lathe('C_po', [(.001, 0), (.11, 0), (.16, .24), (.18, .27), (.001, .22)], M_gen, g, (1.35, .15, .26), 24); nat('Bush_Common_Flowers', (OC + x + 1.35, y + .15, 1.70), 0, .17); return g
rapung(-.55, 1.0, M_hj, M_gen); rapung(5.2, 5.5, M_ptx, M_sng); rapung(-6.0, 6.5, M_pp[0], M_gen)
for i in range(14): rbox('C_jb', (.30, .8, .04), (OC + 1.75 + i * .33, -.15, 1.52), M_pp[i % 3], None, .006)
[cyl('C_jt', (OC + 1.8 + i * 1.1, y, -.2), .045, 1.72, M_kyt, seg=10) for i in range(5) for y in (-.5, .2)]
g = empty('C_sp'); lathe('SP_a', [(.001, -.10), (.20, -.06), (.27, .10), (.24, .10), (.17, -.02), (.001, -.05)], M_mrh, g, seg=36); g.scale = (3.4, 1.15, 1.2); bake(g, 'location', T22, [(OC - 1.9 + .1 * (t - S['S22']), -.55, LC(t) + .06) for t in T22])
random.seed(7)
for i in range(15):                                                       # bakau
    x, y = OC + random.choice((-1, 1)) * random.uniform(3.2, 9), random.uniform(9, 14); [tube('C_ak', [(x + .5 * math.cos(a), y + .5 * math.sin(a), .2), (x + .25 * math.cos(a), y + .25 * math.sin(a), 1.2), (x, y, 1.7)], .035, M_kyt) for a in (0, 1.2, 2.4, 3.6, 4.8)]; [sphere('C_dn', (x + random.uniform(-.6, .6), y + random.uniform(-.3, .3), 2.2 + random.uniform(-.2, .8)), random.uniform(.5, .8), M_dau, seg=16) for _ in range(4)]
for a in ((-9, 50, 14, 2.8), (6, 54, 18, 3.4), (16, 50, 11, 2.6)): g = empty('AWC', (OC + a[0], a[1], a[2])); [sphere('AWC_s', (dx * a[3], 0, dz * a[3]), r_ * a[3], M_awn, sz=.82, seg=24, parent=g) for dx, dz, r_ in ((0, 0, .62), (.62, -.08, .46), (-.6, -.1, .44), (.2, .25, .4))]
LOK_C = [o for o in bpy.data.objects if o not in N0]
# ================================================================ tokoh
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
inc('anim_kit.py', globals()); DDK = [(S['S02'], S['S03']), (S['S20'], S['S21'])]; inc('tokoh_kit.py', globals())
key(RDK, 'scale', S['S20'], Z, ip='CONSTANT')
RT = Tokoh(2, (.42, .55, .50), (.20, .16, .13), (.22, .13, .08)); h2 = RT.J['head']; PC = empty('PECI', (0, .02, .10), h2); lathe('PC_a', [(.262, -.03), (.258, .10), (.235, .155), (.10, .165), (.001, .165)], M_hit, PC, (0, 0, 0), 44); [torus('KCM', .066, .0085, M_hit, h2, (s_ * .088, -.250, .012)) for s_ in (-1, 1)]; tube('KCM_b', [(-.024, -.262, .018), (.024, -.262, .018)], .007, M_hit, h2, 3); [tube('KCM_t', [(s_ * .152, -.235, .02), (s_ * .235, -.08, .03), (s_ * .245, .02, .03)], .007, M_hit, h2, 3) for s_ in (-1, 1)]
sp2 = RT.J['spine']; rbox('RT_n', (.13, .010, .042), (.062, -.163, .225), M_pth, sp2, .004); tx('PAK RT', .034, M_ink2, sp2, (.062, -.170, .2235)); [sphere('RT_k', (-.012, -.164, z), .009, M_pth, seg=10, parent=sp2) for z in (.12, .19, .26)]
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')) and o.name.endswith(('.001', '.002')) and len(o.name.split('.')) == 2: o.hide_render = True
RSL = empty('RANSEL', (0, .20, .20), J['spine']); rbox('RS_a', (.27, .15, .32), (0, 0, 0), M_mrh, RSL, .05); rbox('RS_b', (.20, .06, .14), (0, .09, -.06), M_orn, RSL, .03); [tube('RS_t', [(s_ * .10, -.05, .13), (s_ * .115, -.22, .12), (s_ * .125, -.36, .04), (s_ * .12, -.34, -.08)], .014, M_mrh, RSL) for s_ in (-1, 1)]; spans(RSL, [(T_TTP, S['S24'])])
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
KZ = lambda t: Lf(t) - .07
r_(0, 0, 'diri', AWAY); e_(0, 0, 'diri', AWAY)
# S01
w_(0, S['S03'], 'lesehan', (-.42, .95), 8, .20, 'merem', 'kasur'); go(.30, 'bangun', .22); eye(.42, 'kaget'); mouth(.4, .8, 'o'); headk([(0, (0, 0, 0)), (.9, (0, 0, 0)), (1.25, (16, 0, -14)), (T_KSR + .7, (14, 0, 14)), (T_RM1, (0, 0, 0))]); go(T_RM1, 'lesehan', .3); eye(T_RM1, 'buka')
# S02
e_(S['S02'], S['S03'], 'dudukB', (1.22, 2.38), -4, 1.02, 'kaget', 'o'); bolak(EM.raw, S['S02'] + .1, T_DIA - .1, 'dudukB', dict(POS['dudukB'], knL=(94, 0, 0), knR=(70, 0, 0)), .22); EM.l = 'dudukB'; e_(T_DIA, S['S03'], 'mohon', (1.22, 2.38), -8, 1.02, 'merem', 'senyum'); EM.muka(T_KRG, 'kaget', 'lebar'); go(S['S02'] + .3, dict(POS['lesehan'], neck=(-14, 0, 0)), .3); headk([(S['S02'] + .2, (0, 0, 0)), (S['S02'] + .6, (-10, 0, 28)), (S['S03'] - .1, (-10, 0, 28)), (S['S03'], (0, 0, 0))])
# S03
w_(S['S03'], 0, 'tancepA', (-2.25, -.45), 48); go(T_LT3, 'tancepB', .3); eye(T_LT3, 'buka'); go(T_TGI, 'angkat', .4); eye(T_TGI, 'senang'); pergi(e_, S['S03'])
# S04
w_(S['S04'], 0, 'pinggang', (-.55, .50), 6, .60, 'senang'); e_(S['S04'], 0, 'diri', (.45, .62), -8, .60, 'senang', 'lebar'); go(T_AIR, 'liatatas', .25); eye(T_AIR, 'kaget'); EM.go(T_AIR + .1, 'kaget', .22); EM.muka(T_AIR + .1, 'kaget', 'o')
w_(T_KRD, 0, 'melongo', (-.30, .35), 4, .60, 'merem'); eye(T_KRD + .5, 'buka'); e_(T_KRD, 0, 'melongo', (.34, .40), -4, .60, 'merem', 'datar'); EM.head([(T_KRD, (0, 0, 0)), (T_KRD + .5, (0, 0, 0)), (T_KRD + .8, (0, 0, -30)), (S['S05'] - .1, (0, 0, -30)), (S['S05'], (0, 0, 0))]); EM.muka(T_KRD + .5, 'buka', 'datar')
# S05
pergi(e_, S['S05']); w_(S['S05'], 0, 'mikir', (-.30, -.30), 8, 0, 'buka'); eye(W('S05', 'balik'), 'kiri'); w_(T_AR5, 0, 'diri', AWAY); w_(T_RM5, 0, 'pinggang', (-.10, -.35), 4, 0, 'kaget'); go(W('S05', 'ikut'), 'sorak', .22); eye(W('S05', 'ikut'), 'senang')
# S06
w_(S['S06'], 0, 'heran', (-1.55, -.50), 20, 0, 'buka'); go(W('S06', 'lantai'), 'tunjuk', .24); w_(T_DRM - .05, 0, 'dorong', (-2.38, -.12), 80, 0, 'senang'); bolak(raw, T_DRM, S['S07'] - .1, 'dorong', 'dorongC', .3); _lp[0] = 'dorong'
# S07
w_(S['S07'], 0, 'diri', AWAY); w_(T_KYK, S['S08'], 'plampung', (-.25, -.62), 8, -.70, 'senang', 'air'); bolak(raw, T_KYK + .1, S['S08'] - .1, 'plampung', dict(POS['plampung'], shL=(-50, 60, 0), shR=(-50, -88, 0), spine=(-4, 5, 0)), .4); _lp[0] = 'plampung'
# S08
w_(S['S08'], S['S09'], 'pamer', (-.35, .45), 6, FL, 'senang', 'rumah'); go(T_BRT, 'kaget', .18); eye(T_BRT, 'kaget'); mouth(T_BRT, T_KLP, 'o'); e_(S['S08'], S['S09'], 'diri', (.55, .60), -8, FL, 'buka', 'senyum', 'rumah'); EM.go(T_BRT + .05, 'kaget', .18); EM.muka(T_BRT, 'kaget', 'o')
# S09
pergi(e_, S['S09']); POS['gendong'] = genggam2((-.20, -.62, 0), 0, (-.46, -.90, .70), (.06, -.90, .70), dict(spine=(-6, 0, 0))); w_(S['S09'], 0, 'gendong', (-.20, -.62), 0, 0, 'senang'); key(PAP, 'location', S['S09'], (-.20, -.93, .73), ip='CONSTANT'); w_(T_TB9, 0, 'heran', (-2.25, -.50), 36, 0, 'buka'); go(T_GNT + .1, 'sorak', .22); eye(T_GNT + .1, 'senang')
# S10
w_(S['S10'], S['S11'], 'heran', (-.70, .45), 6, FL, 'kaget', 'rumah'); go(T_NGP, 'sorak', .22); eye(T_NGP, 'senang'); e_(S['S10'], S['S11'], 'melongo', (.55, .60), -6, FL, 'kaget', 'o', 'rumah'); EM.go(T_NGP, 'sorak', .22); EM.muka(T_NGP, 'senang', 'lebar')
w_(T_JGT, S['S11'], 'pinggang', (-.95, 1.05), 24, FL, 'senang', 'rumah'); e_(T_JGT, S['S11'], 'jogetA', (.18, .55), 0, FL, 'senang', 'lebar', 'rumah'); bolak(EM.raw, T_JGT + .02, S['S11'] - .05, 'jogetA', 'jogetB', .25); EM.l = 'jogetA'
# S11
e_(S['S11'], T_HNY, 'jogetB', (.72, .95), -10, FL, 'senang', 'lebar', 'rumah'); bolak(EM.raw, S['S11'] + .02, T_HNY - .1, 'jogetB', 'jogetA', .27); EM.l = 'jogetB'; w_(S['S11'], T_HNY, 'pinggang', (-.42, .42), 8, FL, 'buka', 'rumah'); headk([(S['S11'], (0, 0, 0)), (T_KOK, (0, 0, 0)), (T_KOK + .3, (0, 0, -34)), (T_HNY - .1, (0, 0, -34)), (T_HNY, (0, 0, 0))]); eye(T_KOK + .2, 'kiri')
w_(T_HNY, S['S13'], 'kaget', (-.55, .40), 6, FL, 'kaget', 'rumah'); mouth(T_HNY, S['S12'], 'o'); e_(T_HNY, S['S13'], 'kaget', (.55, .50), -6, FL, 'kaget', 'o', 'rumah')
# S12
BGK = empty('BANGKU', (.25, -.85, 0)); rbox('BG_a', (.95, .55, .07), (0, 0, .80), M_kay, BGK, .015); [rbox('BG_k', (.08, .08, .78), (sx * .40, sy * .20, .39), M_kyt, BGK, .01) for sx in (-1, 1) for sy in (-1, 1)]; spans(BGK, [(S['S12'], S['S13'])]); LOK_A.extend([BGK, *BGK.children]); r_(S['S12'], 0, 'melongo', (.25, -.82), 8, .875, 'kaget', 'o'); RT.head([(S['S12'], (0, 0, -30)), (S['S13'] - .1, (0, 0, 26))])
# S13
pergi(r_, S['S13']); pergi(e_, S['S13']); w_(S['S13'], 0, 'satujari', (-1.35, -.55), 8, 0, 'senang'); w_(T_POJ, 0, 'paluA', (-2.02, -.36), -34, 0, 'buka')
for t in (T_TCP - .55, T_TCP - .31, T_TCP - .05, T_TCP + .19, T_TCP + .5, T_TCP + .75): raw(t - .10, 'paluA'); raw(t, 'paluB')
_lp[0] = 'paluB'; hold(PALU, J, 'R', (0, -.01, -.045), (-25, 0, 0)); spans(PALU, [(T_POJ, S['S14'])])
# S14
w_(S['S14'], 0, 'diri', AWAY); w_(T_J14, T_NMA, 'dadah1', (-.45, .45), 6, FL, 'senang', 'rumah'); e_(T_J14, T_NMA, 'sorak', (.5, .55), -6, FL, 'senang', 'lebar', 'rumah'); w_(T_NMA, S['S15'], 'tunjuk', (1.18, .22), 10, FL, 'senang', 'rumah'); pergi(e_, T_NMA)
# S15
def LG(t): return LDx(t) - (.92 if t < S['S16'] else .77)
e_(S['S15'], S['S16'], 'dorong', (LG(S['S15']), .95), 88, FL, 'buka', 'datar', 'rumah'); EM.J['root'].location = (0, 0, 0)
for t in [x for x in FT if T_GSR <= x <= T_MRG + .1][::3]: key(EM.J['root'], 'location', t, (LG(t), .95, FL), ip='LINEAR')
key(EM.J['root'], 'location', T_MRG + .14, (LG(T_MRG + .14), .95, FL), ip='CONSTANT'); bolak(EM.raw, T_GSR, T_MRG, 'dorong', 'dorongC', .26); EM.l = 'dorong'; w_(S['S15'], S['S16'], 'heran', (-1.15, .62), 16, FL, 'buka', 'rumah'); go(T_MRG + .1, 'oleng2', .3); eye(T_MRG + .1, 'kaget'); mouth(T_MRG + .1, S['S16'], 'o'); EM.go(T_MRG + .35, 'kaget', .25); EM.muka(T_MRG + .3, 'kaget', 'o')
# S16
w_(S['S16'], T_KRI, 'satujari', (-1.18, .50), 18, FL, 'buka', 'rumah'); e_(S['S16'], T_KRI, 'tarikA_', (LG(S['S16']), .95), 88, FL, 'buka', 'datar', 'rumah')
for t in [x for x in FT if T_BRG - .1 <= x < T_KRI - .05][::3]: key(EM.J['root'], 'location', t, (LG(t), .95, FL), ip='LINEAR')
key(EM.J['root'], 'location', T_KRI - .08, (LG(T_KRI - .08), .95, FL), ip='CONSTANT')
bolak(EM.raw, T_BRG, T_KRI - .05, 'tarikA_', 'tarikB_', .26); EM.l = 'tarikA_'; w_(T_KRI, S['S17'], 'pamer', (-.45, .45), 6, FL, 'senang', 'rumah'); e_(T_KRI, S['S17'], 'pinggang', (.55, .55), -6, FL, 'senang', 'lebar', 'rumah')
# S17
pergi(e_, S['S17']); w_(S['S17'], 0, 'tunjuk', (-1.12, -.70), 22, 0, 'buka'); eye(T_SLG, 'senang'); w_(T_BIA, 0, 'diri', AWAY)
# S18, S19
w_(S['S18'], S['S19'], 'heran', (-.55, .55), 6, FL, 'kaget', 'rumah'); w_(S['S19'], S['S20'], 'pinggang', (-.55, .45), 6, FL, 'senang', 'rumah')
# S20: Emak tidur
BRG_ = Matrix(((0, 0, -1), (1, 0, 0), (0, -1, 0))).to_euler()
w_(S['S20'], 0, 'diri', AWAY); e_(S['S20'], S['S21'], 'lelap', (0, 0), 0, 0, 'merem', 'senyum', 'rumah'); key(EM.J['root'], 'rotation_euler', S['S20'], tuple(BRG_), ip='CONSTANT'); key(EM.J['root'], 'location', S['S20'], (.47, 1.13, FL + .27 + .20 + .12), ip='CONSTANT'); EM.head([(S['S20'], (0, 0, -58)), (S['S21'] - .1, (0, 0, -58)), (S['S21'], (0, 0, 0))]); t = T_NGO; MUTE.append((T_NGO, T_KS2, 'senyum'))
while t < S['S21']: TK['face_set'](EM.F, 'mulut', t, 'mulut_o'); TK['face_set'](EM.F, 'mulut', t + .55, 'mulut_senyum'); t += 1.1
# S21, S22
pergi(e_, S['S21']); w_(S['S21'], 0, 'diri', AWAY); w_(S['S22'], S['S23'], 'dadah1', (OC - 1.35, 1.15), 10, 1.52, 'senang', 'demak'); bolak(raw, S['S22'] + .2, S['S23'] - .1, 'dadah2', 'dadah1', .3); _lp[0] = 'dadah1'
# S23
w_(S['S23'], 0, 'diri', AWAY); w_(T_JNG, 0, 'stop', (-.05, -.55), 0, 0, 'buka'); w_(T_TTP, 0, 'jelasin', (XB_ - .52, -.10), 8, .85, 'senang'); go(W('S23', 'ngungsi'), 'tunjuk', .22); e_(T_TTP, 0, 'pinggang', (XB_ + .56, .10), -8, .87, 'buka', 'senyum')
# S24
e_(S['S24'], T_MSH, 'melongo', (.40, .50), 10, FL, 'buka', 'o', 'rumah'); w_(S['S24'], T_MSH, 'pinggang', (-.55, .40), 14, FL, 'buka', 'rumah'); go(W('S24', 'dateng'), 'dadah1', .25); r_(S['S24'], T_MSH, 'dudukban', (0, -.78), -30, 0, 'senang', 'lebar', 'ban')
r_(T_MSH, S['S26'], 'dudukban', (0, -.78), -18, 0, 'senang', 'lebar', 'ban'); omong(RT, T_MSH + .05, E['S24']); w_(T_MSH, S['S25'], 'heran', (-.50, .22), 30, FL, 'buka', 'rumah'); pergi(e_, T_MSH)
# S25, S26
w_(S['S25'], S['S26'], 'jelasin', (-.55, .40), 6, FL, 'senang', 'rumah'); go(T_JGP, 'sorak', .24); e_(S['S25'], S['S26'], 'sorak', (.45, .45), -6, FL, 'senang', 'lebar', 'rumah'); RT.go(S['S25'], dict(POS['dudukban'], shR=(-20, -140, 0)), .3)
pergi(r_, S['S26']); w_(S['S26'], END, 'jelasin', (-.42, .22), 4, FL, 'buka', 'rumah'); e_(S['S26'], END, 'pinggang', (.36, .52), -8, FL, 'buka', 'senyum', 'rumah'); go(W('S26', 'setinggi'), 'heran', .22); go(T_TLS, 'dadah1', .22); eye(T_TLS, 'senang'); bolak(raw, T_TLS + .3, DUR, 'dadah2', 'dadah1', .28); EM.muka(T_TLS, 'senang', 'lebar'); EM.go(T_TLS, 'dadah1', .25)
# ikut benda
def ikut(t, k, X):
    m = next((c for a, b, c in IKUT[k] if a <= t + 1e-6 < b - 1e-6), None)
    if m is None: return (0, 0, 0), 0
    if m == 'kasur': return (0, 0, KZ(t)), 0
    if m == 'air': return (0, 0, Lf(t)), 0
    if m == 'demak': return (0, 0, LC(t) - 1.25), 0
    if m == 'ban': return (BNX(t), 0, Lf(t) + .05), 0
    a = Haf(t); x, z = X(t); return (x * math.cos(a) + z * math.sin(a) - x + Hxf(t), 0, -x * math.sin(a) + z * math.cos(a) - z + Hzf(t)), a
def posisi(root):
    P_ = {}
    for fc in fcurves_of(root):
        if fc.data_path == 'location': P_[fc.array_index] = fc
    return lambda t: (P_[0].evaluate(fr(t) + .01), P_[2].evaluate(fr(t) + .01))
for r0, k in ((J['root'], 'W'), (EM.J['root'], 'E'), (RT.J['root'], 'R')):
    X = posisi(r0); V_ = [ikut(t, k, X) for t in FT]; bake(r0, 'delta_location', FT, [v[0] for v in V_])
    bake(r0, 'delta_rotation_euler', FT, [(0, v[1] if not S['S20'] <= t < S['S21'] else 0, 0) for t, v in zip(FT, V_)])
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
inc('mouth_kit.py', globals())
# ================================================================ cahaya
inc('stage_kit.py', globals())
STAGE['cerah'] = dict(STAGE['siang'], az=26, el=34, se=2.7, fe=30, gr=(.34, .24, .14)); STAGE['mendung'] = dict(STAGE['siang'], az=24, el=40, se=1.55, fe=30, top=(.24, .34, .48), hor=(.60, .68, .75), aw=(.72, .76, .82), sc_=(.90, .94, 1.0), gr=(.28, .22, .15)); STAGE['malamr'] = dict(STAGE['malam'], az=-24, el=36, se=1.05, fe=22, bg=.95, top=(.015, .035, .13), hor=(.06, .12, .28)); STAGE['pagir'] = dict(STAGE['pagi'], az=30, el=28, se=2.7, fe=34)
for t, n in ((0, 'pagir'), (S['S03'], 'cerah'), (S['S04'], 'mendung'), (S['S05'], 'cerah'), (S['S08'], 'cerah'), (S['S10'], 'mendung'), (T_JGT, 'cerah'), (S['S18'], 'malamr'), (S['S21'], 'cerah'), (S['S22'], 'cerah'), (S['S23'], 'mendung'), (S['S24'], 'pagir')): stage(t, n)
apply_stage(); sun_d.angle = R(4)
LK = [(0, .35), (S['S03'], .25), (S['S18'], 1.0), (S['S21'], .3)]; L1 = pt('LGT_rm', (0, .95, FL + 1.70), 42, LK, (1, .80, .50), .32); L1.parent = H; L2 = pt('LGT_dp', (0, -.9, FL + 1.3), 12, [(0, .0), (S['S18'], 1), (S['S21'], 0)], (1, .86, .62), .3); L2.parent = H; L3 = pt('LGT_a', (0, .9, 2.45), 9, [(0, 1), (S['S06'], 0)], (1, .88, .66), .2); LOK_A += [L1, L2, L3]; [setattr(l_.data, 'specular_factor', .0) for l_ in (L1, L2, L3)]; fill_d.specular_factor = .2
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
def SK(t0, t1, c, g, c2=None, g2=None, fs=None):                          # nempel ke rumah
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); n = max(2, int((t1 - t0) * FPS / 3)); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
    for i in range(n + 1): u = i / n; t = t0 + (t1 - F1 - t0) * u; te = t if i else t0 + .01; d = Vector((Hxf(te), 0, Hzf(te))); w = sm(u); cam_key(t, (tuple(Vector(c).lerp(Vector(c2), w) + d), tuple(Vector(g).lerp(Vector(g2), w) + d)), 'CONSTANT' if i == n else 'LINEAR')
cam_d.lens = 32; cam_d.clip_start = .03; cam_d.clip_end = 400; F_ = FL
# S01-S02
SH(0, T_KSR, (-.30, -2.35, 1.75), (-.36, .95, 1.22), (-.30, -2.2, 1.75), (-.36, .95, 1.20), 5.6); SH(T_KSR, T_RM1, (.15, -6.4, 2.05), (.05, .9, 1.45), (.10, -5.7, 1.95), (.02, .9, 1.42)); SH(T_RM1, S['S02'], (.05, -3.0, 1.45), (.02, .7, 1.12), (.05, -2.75, 1.45), (.02, .7, 1.12), 8)
SH(S['S02'], T_DIA, (.35, -2.2, 1.75), (.55, 1.9, 1.62), (.42, -1.9, 1.78), (.62, 1.9, 1.66), 11); SH(T_DIA, S['S03'], (.98, -.35, 2.02), (1.14, 2.3, 1.83), (1.0, -.15, 2.02), (1.16, 2.3, 1.84), 4)
# S03
SH(S['S03'], T_LT3, (-1.75, -3.3, 1.25), (-1.85, -.2, .82), (-1.70, -3.1, 1.25), (-1.80, -.2, .82), 5.6); SH(T_LT3, S['S04'], (-.60, -7.3, 1.75), (-.60, .8, 1.55), (-.60, -7.6, 1.85), (-.60, .8, 1.75))
# S04
SH(S['S04'], T_AIR, (.2, -6.9, 2.3), (.05, .9, 1.65), (.15, -6.4, 2.2), (.05, .9, 1.65)); SH(T_AIR, T_KRD, (.0, -3.5, 1.95), (-.02, .55, 1.42), (.0, -3.2, 1.95), (-.02, .55, 1.45), 8); SH(T_KRD, S['S05'], (.04, -2.1, 1.88), (.04, .4, 1.66), (.04, -1.95, 1.88), (.04, .4, 1.68), 4)
# S05
SH(S['S05'], T_AR5, (-.10, -2.9, 1.45), (-.12, -.3, 1.0), (-.10, -2.7, 1.45), (-.12, -.3, 1.02), 4); SH(T_AR5, T_RM5, (.80, -2.45, 1.25), (.88, -.6, .92), (.80, -2.3, 1.35), (.88, -.6, 1.02), 4); SH(T_RM5, S['S06'], (.0, -3.2, 1.65), (-.02, -.3, 1.22), (.0, -2.95, 1.65), (-.02, -.3, 1.25), 5.6)
# S06
SH(S['S06'], T_DRM - .05, (-1.0, -4.1, 1.25), (-1.05, .0, .85), (-.95, -3.9, 1.25), (-1.0, .0, .85), 8); SH(T_DRM - .05, W('S06', 'plastik'), (-1.0, -5.9, 1.35), (-1.0, .3, .85), (-.95, -5.6, 1.3), (-.95, .3, .82)); SH(W('S06', 'plastik'), S['S07'], (.9, -2.2, .95), (.35, .3, .36), (.7, -2.0, .85), (.25, .3, .36), 8)
# S07
SH(S['S07'], T_JD7, (.15, -2.05, .52), (.05, .1, .34), (.10, -1.85, .48), (.03, .1, .33), 8); SH(T_JD7, T_ATS, (.0, -3.2, .72), (.0, .1, .50), (.0, -3.2, .95), (.0, .1, .78), 11); SH(T_ATS, T_KYK, (.3, -5.8, 1.7), (.05, .8, .95), (.25, -5.5, 1.75), (.05, .8, 1.05)); SH(T_KYK, S['S08'], (-.22, -3.1, 1.55), (-.24, -.6, 1.15), (-.22, -2.9, 1.55), (-.24, -.6, 1.17), 4)
# S08
SH(S['S08'], T_BRT, (.1, -6.8, 2.2), (.0, .8, 1.85), (.1, -6.4, 2.1), (.0, .8, 1.85)); SH(T_BRT, T_KLP, (.05, -4.0, 1.75), (.05, .6, 1.42), (.05, -3.8, 1.55), (.05, .6, 1.15), 8); SH(T_KLP, S['S09'], (-.2, -4.3, 1.15), (-.05, .1, 1.02), (-.1, -4.0, 1.10), (.0, .1, .98), 11)
# S09
SH(S['S09'], T_TB9, (-.18, -3.35, 1.45), (-.20, -.6, 1.02), (-.18, -3.1, 1.45), (-.20, -.6, 1.05), 5.6); SH(T_TB9, W('S09', 'yang'), (-.75, -7.4, 1.9), (-.70, .8, 1.7), (-.70, -7.0, 1.9), (-.68, .8, 1.7)); SH(W('S09', 'yang'), S['S10'], (-1.75, -4.2, 1.45), (-1.70, .0, 1.20), (-1.70, -4.0, 1.45), (-1.66, .0, 1.20), 8)
# S10
SH(S['S10'], T_NGP, (.2, -7.2, 1.7), (.0, .8, 1.85), (.2, -6.9, 1.9), (.0, .8, 2.05)); SK(T_NGP, T_JGT, (-.05, -4.0, FL + 1.0), (-.05, .6, FL + .80), (-.05, -3.7, FL + 1.0), (-.05, .6, FL + .80), 8); SK(T_JGT, S['S11'], (.0, -2.5, FL + 1.0), (-.02, .6, FL + .80), (.02, -2.25, FL + 1.0), (.0, .6, FL + .80), 5.6)
# S11, S12
SK(S['S11'], T_KOK, (.05, -2.5, FL + 1.05), (.05, .6, FL + .86), (.05, -2.35, FL + 1.05), (.05, .6, FL + .86), 5.6); SK(T_KOK, T_HNY, (-.48, -1.45, FL + 1.08), (-.38, .8, FL + 1.02), (-.50, -1.25, FL + 1.08), (-.38, .8, FL + 1.04), 8); SH(T_HNY, S['S12'], (.1, -8.4, 2.6), (.1, .8, 2.0), (.1, -8.4, 2.6), (.1, .8, 2.0)); SH(S['S12'], S['S13'], (.28, -3.5, 2.25), (.26, -.6, 1.80), (.28, -3.2, 2.25), (.26, -.6, 1.84))
# S13
SH(S['S13'], T_POJ, (-1.30, -2.75, 1.25), (-1.28, -.4, .98), (-1.30, -2.6, 1.25), (-1.28, -.4, .99), 4); SH(T_POJ, T_TCP + .28, (-1.5, -4.4, 1.6), (-1.75, .1, 1.35), (-1.4, -4.2, 1.6), (-1.65, .1, 1.35), 11); SH(T_TCP + .28, S['S14'], (.4, -8.8, 3.0), (.0, .9, 1.9), (.4, -8.4, 3.0), (.0, .9, 1.9))
# S14
SK(S['S14'], T_J14, (1.85, -1.50, FL + .42), (2.28, .16, FL - .14), (1.95, -1.30, FL + .34), (2.32, .16, FL - .16), 5.6); SH(T_J14, T_NMA, (.1, -9.0, 2.4), (.0, .8, 2.05), (.1, -8.7, 2.4), (.0, .8, 2.05)); SK(T_NMA, S['S15'], (1.75, -2.8, FL + .95), (1.80, .2, FL + .64), (1.77, -2.6, FL + .92), (1.82, .2, FL + .64), 5.6)
# S15, S16
SK(S['S15'], T_MRG, (.25, -3.6, FL + 1.15), (.20, 1.0, FL + .82), (.30, -3.3, FL + 1.15), (.30, 1.0, FL + .82), 11); SH(T_MRG, S['S16'], (.0, -7.2, 2.1), (.0, .8, 1.95), (.0, -6.9, 2.1), (.0, .8, 1.95)); SK(S['S16'], T_KRI, (.05, -3.9, FL + 1.12), (.05, .8, FL + .82), (.0, -3.7, FL + 1.12), (.0, .8, FL + .82), 11); SH(T_KRI, S['S17'], (.05, -7.2, 2.0), (.0, .8, 1.95), (.05, -6.8, 2.0), (.0, .8, 1.95))
# S17
SH(S['S17'], T_SLG, (-.42, -3.5, 1.15), (-.42, -.4, .74), (-.40, -3.3, 1.15), (-.40, -.4, .74), 5.6); SH(T_SLG, T_BIA, (.1, -2.6, .72), (.0, -.3, .42), (.05, -2.4, .70), (.0, -.3, .42), 8); SH(T_BIA, S['S18'], (.35, -3.9, .95), (.02, -.1, .72), (.30, -3.7, 1.25), (.02, -.1, 1.10), 11)
# S18-S20
SH(S['S18'], T_TGA, (.5, -8.6, 2.6), (.3, .9, 2.2), (.4, -8.2, 2.6), (.25, .9, 2.25)); SH(T_TGA, S['S19'], (3.9, -3.0, 2.15), (4.40, 1.5, 1.62), (4.0, -2.6, 2.1), (4.45, 1.5, 1.60), 8); SH(S['S19'], T_PLN, (.6, -9.4, 2.9), (.9, .9, 2.35), (.6, -9.4, 2.9), (.9, .9, 2.35)); SH(T_PLN, S['S20'], (2.0, -4.1, 2.3), (1.65, .3, 1.6), (2.0, -3.9, 2.8), (1.65, .3, 2.15), 11)
SK(S['S20'], T_NGO, (.0, -3.3, FL + 1.35), (.0, 1.1, FL + .80), (.0, -3.0, FL + 1.35), (.0, 1.1, FL + .78), 8); SK(T_NGO, T_KS2, (-.55, -1.05, FL + 1.15), (-.62, 1.1, FL + .78), (-.55, -.9, FL + 1.15), (-.62, 1.1, FL + .78), 5.6); SK(T_KS2, S['S21'], (.1, -4.3, FL + 1.0), (.05, 1.0, FL + .55), (.1, -4.6, FL + .95), (.05, 1.0, FL + .45), 11)
# S21, S22
SH(S['S21'], W('S21', 'yang'), (OB + .3, -9.5, 4.2), (OB, 3, 3.6), (OB + .2, -9.0, 4.1), (OB, 3, 3.6)); SH(W('S21', 'yang'), T_DRC, (OB + .9, -4.6, 2.3), (OB + .3, 2.6, 2.1), (OB + .7, -4.3, 2.3), (OB + .25, 2.6, 2.1), 11); SH(T_DRC, S['S22'], (OB + 1.2, -14.0, 5.2), (OB + .9, 3, 5.4), (OB + 1.2, -13.6, 5.4), (OB + .9, 3, 5.6))
SH(S['S22'], W('S22', 'juga'), (OC + .6, -8.0, 3.2), (OC + .1, 2, 2.3), (OC + .4, -7.6, 3.1), (OC + .05, 2, 2.3)); SH(W('S22', 'juga'), S['S23'], (OC - .95, -2.9, 2.55), (OC - 1.0, 1.4, 2.22), (OC - .95, -2.7, 2.55), (OC - 1.0, 1.4, 2.24), 8)
# S23
SH(S['S23'], T_JNG, (.3, -6.6, 2.5), (.1, .8, 1.3), (.2, -6.3, 2.4), (.1, .8, 1.3)); SH(T_JNG, T_TTP, (.0, -2.75, 1.35), (.0, -.5, 1.08), (.0, -2.55, 1.35), (.0, -.5, 1.09), 5.6); SH(T_TTP, S['S24'], (XB_ + .10, -3.9, 2.2), (XB_ + .10, .2, 1.82), (XB_ + .10, -3.7, 2.2), (XB_ + .10, .2, 1.83), 8)
# S24-S26
SH(S['S24'], T_MSH, (.9, -7.0, 2.7), (.75, .3, 2.05), (.75, -6.5, 2.6), (.55, .3, 2.05)); SH(T_MSH, S['S25'], (.42, -3.5, 2.25), (.34, -.4, 1.95), (.42, -3.3, 2.25), (.34, -.4, 1.95), 8); SH(S['S25'], T_JGP, (.05, -5.2, 2.6), (.05, .6, 2.35), (.05, -5.6, 2.7), (.05, .6, 2.4)); SH(T_JGP, S['S26'], (.5, -9.2, 3.4), (.3, .9, 2.6), (.6, -10.2, 3.7), (.35, .9, 2.7)); SK(S['S26'], DUR + .1, (.0, -2.55, FL + 1.08), (-.02, .4, FL + .86), (.0, -2.3, FL + 1.08), (-.02, .4, FL + .87), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2))
_pas = {}
def lokasi(t):
    t += 1e-4; w = 'B' if S['S21'] <= t < S['S22'] else 'C' if S['S22'] <= t < S['S23'] else 'A'
    if _pas.get('t') != w:
        _pas['t'] = w
        for k, L_ in (('A', LOK_A), ('B', LOK_B), ('C', LOK_C)):
            for o in L_: o.hide_render = k != w
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
