"""video.py - wann.jelasin: toilet pesawat. Semua cue ikut kata VO."""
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
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 22)}; E = {k: T(k, end=True) for k in S}; F1 = 1.0 / FPS; END = DUR + 1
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
M_sh = tex_mat('kulit', (.93, .95, .97), (.86, .89, .93), .4, 3, .04, spec=.5); M_shp = new_mat('potongan', (.20, .30, .44), .6); M_dn = new_mat('dinding', (.74, .66, .54), .7); M_lt = tex_mat('karpet', (.16, .30, .52), (.12, .24, .44), .95, 14, .2); M_ltk = tex_mat('lantai_toilet', (.16, .42, .52), (.12, .34, .44), .6, 6, .1); M_pn = new_mat('panel', (.22, .56, .62), .6); M_bly = tex_mat('perut', (.24, .30, .38), (.19, .25, .32), .7, 4, .1)
M_kr = new_mat('keramik', (.97, .97, .96), .12, spec=.7); M_krp = new_mat('keramik_potong', (.98, .55, .30), .5); M_air = new_mat('air', (.12, .52, .95), .08, spec=.8, emit=.15); M_lic = new_mat('licin', (.05, .62, .62), .05, spec=.9, emit=.12); M_cok = tex_mat('coklat', (.42, .22, .08), (.33, .16, .05), .55, 8, .15)
M_mrh = new_mat('merah', (.86, .06, .05), .35, spec=.5); M_pth = new_mat('putih', (.95, .95, .93), .4); M_hit = new_mat('hitam', (.035, .037, .045), .45, spec=.5); M_bir = new_mat('biru', (.05, .28, .78), .35, spec=.5); M_kun = new_mat('kuning', (1.0, .70, .05), .4, emit=.12); M_ink2 = new_mat('tinta2', (.05, .08, .20), .6); M_tos = new_mat('tosca', (.04, .46, .48), .4, spec=.5); M_orn = new_mat('oranye', (1.0, .36, .04), .4, emit=.15); M_hij = new_mat('hijau', (.35, .62, .10), .7, emit=.25)
M_bja = new_mat('baja', (.66, .70, .76), .28, spec=.8); M_kca = new_mat('pipa_kaca', (.55, .82, .95), .1, alpha=.17, spec=.6); M_tkc = new_mat('tangki_kaca', (.62, .80, .90), .12, alpha=.36, spec=.6); M_udr = new_mat('udara', (.10, .75, 1.0), .4, emit=1.2); M_lgt = new_mat('jendela_langit', (.45, .75, 1.0), .3, emit=.8); M_awn = new_mat('awan', (1, 1, 1), 1, emit=.25); M_kay = tex_mat('kayu', (.70, .46, .25), (.58, .36, .18), .8, 5, .2, 'wave')
M_asp = tex_mat('apron', (.60, .61, .62), (.52, .53, .55), .9, 1.2, .12); M_grs = tex_mat('rumput', (.36, .56, .15), (.24, .44, .09), .95, .7, .25); M_gen = tex_mat('genteng', (.72, .26, .15), (.52, .16, .10), .7, 5, .35, 'brick'); M_ptx = new_mat('krem', (.95, .82, .56), .85); M_gls = new_mat('kaca_gelap', (.05, .09, .15), .08, spec=.9); M_wd = new_mat('wajan', (.05, .05, .055), .25, spec=.7); M_gln = new_mat('galon', (.20, .55, .95), .1, alpha=.62, spec=.7); M_isi = tex_mat('isi_tangki', (.10, .42, .62), (.08, .34, .52), .3, 6, .1); M_mdu = new_mat('madu', (1.0, .55, .03), .1, spec=.8, emit=.1); M_bnl = new_mat('banteng', (.72, .30, .18), .8)
# ================================================================ titik waktu
T_GYG = T('S02', 'goyang') - .20; T_MCR = T('S02', 'airnya') - .05; T_PYG = T('S03', 'buka') - .10; T_KRG = T('S04', 'kurangin') - .10; T_SPR = T('S04', 'seuprit') - .25; T_PIP = T('S05', 'kamu') - .05; T_BUA = T('S05', 'buat') - .06; T_NNT = T('S05', 'nanti') - .06; T_KTR = T('S06', 'kotorannya') - .25; T_NMP = T('S06', 'nempel') - .05; T_LPS = T('S07', 'kamu') - .05; T_WJN = T('S07', 'kayak') - .05; T_HRS = T('S08', 'harus') - .06
T_SBG = T('S09', 'kamu') - .05; T_TKI = T('S09', 'tangki') - .12; T_UKB = T('S10', 'udara', 2) - .06; T_PCT = T('S11', 'dipencet') - .02; T_KTP = T('S11', 'katupnya') - .08; T_WUS = T('S11', 'wus') - .10; T_KSR = T('S12', 'kotorannya') - .08; T_NMV = T('S12', 'namanya') - .06; T_SDT = T('S13', 'sedotannya') - .08; T_MSN = T('S14', 'mesin') - .10; T_JTH = T('S15', 'jatuh') - .10; T_NGG = T('S15', 'nggak') - .08; T_DIA = T('S15', 'dia') - .06; T_TKM = T('S16', 'tangkinya') - .06; T_170 = T('S16', 'seratus') - .08; T_TRK = T('S17', 'ada') - .06; T_MDU = T('S18', 'truk') - .06; T_KAK = T('S19', 'kak') - .06
# ================================================================ kabin dibelah (hidung pesawat ke kiri)
PS = empty('PS'); N_A0 = set(bpy.data.objects)
RT = lambda t: 0 if not T_GYG <= t <= S['S04'] - .12 else R(4.2) * min(1, (t - T_GYG) / .3, (S['S04'] - .12 - t) / .4) * math.sin(2 * math.pi * 1.05 * (t - T_GYG))
TS = [0.0] + [T_GYG + i * F1 for i in range(int((S['S04'] - T_GYG) * FPS))] + [S['S04'], END]; bake(PS, 'rotation_euler', TS, [(0, RT(t), 0) for t in TS])
CZ, RO, RI = .35, 1.86, 1.72; YC = -.12
def arc(r_, z0=None, n=40, a0=None, a1=None):
    a0 = math.asin(YC / r_) if a0 is None else a0; a1 = math.pi - a0 if a1 is None else a1
    return [(r_ * math.sin(a0 + (a1 - a0) * i / n), CZ + r_ * math.cos(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def kulit(name, r0, r1, m, x0=-7, x1=6.4):
    A, B = arc(r1), arc(r0); vs = [(x, y, z) for x in (x0, x1) for y, z in A + B]; n = len(A); k = 2 * n; fs = []
    for i in range(n - 1): fs += [(i, i + 1, k + i + 1, k + i), (n + i, k + n + i, k + n + i + 1, n + i + 1), (i, n + i, n + i + 1, i + 1), (k + i, k + i + 1, k + n + i + 1, k + n + i)]
    for i in (0, n - 1): fs.append((i, k + i, k + n + i, n + i))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.validate(); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, PS)
kulit('KB_luar', RO - .04, RO, M_sh); kulit('KB_isi', RI + .02, RO - .04, M_shp); kulit('KB_dlm', RI, RI + .02, M_dn)
zin = lambda y: CZ + math.sqrt(max(0, RI ** 2 - y ** 2)); yin = lambda z: math.sqrt(max(0, RI ** 2 - (z - CZ) ** 2))
def pyz(name, pts, x0, x1, m, parent=None): o = prism_yz(name, pts, x0, x1, m); o.parent = parent or PS; return o
pyz('KB_lt', [(YC - .02, -.09), (YC - .02, 0), (yin(0), 0), (yin(-.09), -.09)], -7, 6.4, M_shp); pyz('KB_lt2', [(YC - .03, -.01), (YC - .03, .006), (yin(0), .006), (yin(0), -.01)], -7, 6.4, M_lt); pyz('KB_lt3', [(YC - .035, -.01), (YC - .035, .010), (1.35, .010), (1.35, -.01)], -.90, .95, M_ltk)
WP = [(.02, 0)] + [(.02, zin(.02))] + [(y, zin(y) + .01) for y in (.3, .6, .9, 1.15, 1.35)] + [(1.35, 0)]
for x in (-.95, .95): pyz('KB_sk', WP, x - .03, x + .03, M_dn)
rbox('KB_bk', (1.86, .04, 1.36), (0, 1.36, .68), M_pn, PS, .01); rbox('KB_bk2', (1.86, .035, .05), (0, 1.335, .60), M_pth, PS, .01); rbox('KB_hd', (1.96, .08, .24), (0, .0, 1.86), M_tos, PS, .03); tx('TOILET', .17, M_pth, PS, (0, -.045, 1.855))
LP = new_mat('lampu', (1, .95, .85), .4, emit=2.4); rbox('KB_lp', (1.2, .10, .03), (0, .75, 1.93), LP, PS, .01); [rbox('KB_lp', (2.0, .10, .03), (x, .75, 1.95), LP, PS, .01) for x in (-2.6, 2.6)]
rbox('KB_cr', (.44, .03, .52), (-.52, 1.33, 1.02), M_bja, PS, .03); rbox('KB_cr2', (.38, .035, .46), (-.52, 1.325, 1.02), M_lgt, PS, .02); rbox('KB_ws', (.56, .40, .10), (-.62, 1.14, .62), M_pth, PS, .04); rbox('KB_ws2', (.48, .34, .56), (-.64, 1.17, .29), M_dn, PS, .03); lathe('KB_wb', [(.001, .672), (.12, .673), (.15, .68)], M_bja, PS, (-.60, 1.08, 0)); tube('KB_kr', smooth_path([(-.60, 1.28, .66), (-.60, 1.28, .82), (-.60, 1.16, .84), (-.60, 1.13, .78)], 5), .018, M_bja, PS)
c_ = cyl('KB_ts', (.70, 1.27, .66), .065, .13, M_pth, seg=24, parent=PS, smooth=True); c_.rotation_euler = (0, R(90), 0); rbox('KB_ts2', (.12, .005, .14), (.765, 1.20, .60), M_pth, PS, .002)
TB = empty('TOMBOL', (.68, 1.33, .95), PS); rbox('KB_tb', (.22, .03, .22), (0, 0, 0), M_bja, TB, .03); BTN = empty('BTN', (0, -.02, 0), TB); c_ = cyl('KB_tb2', (0, 0, 0), .075, .035, M_bir, seg=28, parent=BTN); c_.rotation_euler = (R(90), 0, 0)
mv(BTN, 'location', [(0, (0, -.02, 0)), (T_PCT, (0, -.02, 0)), (T_PCT + .10, (0, .012, 0)), (T_PCT + .45, (0, .012, 0)), (T_PCT + .6, (0, -.02, 0))])
for x in [-1.35 - i * .62 for i in range(8)] + [1.35 + i * .62 for i in range(7)]:
    w = empty('KB_jd', (x, yin(1.12) - .02, 1.12), PS); w.rotation_euler = (R(-18), 0, 0); rbox('KB_jd1', (.34, .05, .46), (0, 0, 0), M_pth, w, .10); rbox('KB_jd2', (.24, .06, .36), (0, -.008, 0), M_lgt, w, .08)
for x0, x1 in ((-7, -1.02), (2.55, 6.4)): pyz('KB_bg', [(1.36, 1.42), (.72, 1.56), (.70, 1.86), (.82, zin(.82) + .0), (yin(1.42), 1.42)], x0, x1, M_pth); [rbox('KB_bgk', (.02, .02, .26), (x, .70, 1.70), M_shp, PS, .004) for x in [x0 + .5 + k * 1.0 for k in range(int(x1 - x0))]]
def kursi(loc, rot, parent, m=M_bir):
    g = empty('KURSI', loc, parent); g.rotation_euler = (0, 0, R(rot)); rbox('KS_a', (.52, .50, .16), (0, 0, .34), m, g, .06); q = rbox('KS_b', (.52, .15, .78), (0, .27, .74), m, g, .07); q.rotation_euler = (R(-8), 0, 0); rbox('KS_c', (.30, .05, .17), (0, .22, 1.04), M_pth, g, .03); [rbox('KS_d', (.06, .42, .06), (s_ * .30, .0, .53), M_hit, g, .02) for s_ in (-1, 1)]; [rbox('KS_e', (.05, .05, .28), (s_ * .20, .05, .14), M_bja, g, .01) for s_ in (-1, 1)]; return g
for x in (-2.95, -3.9, -4.85, -5.8): kursi((x, .95, .006), -90, PS)
KW = kursi((-1.92, .55, .006), -28, PS)
# dapur pesawat
rbox('DP_a', (1.10, .60, 1.40), (1.95, 1.22, .70), M_bja, PS, .03); [rbox('DP_b', (.46, .02, .40), (1.95 + sx * .26, .91, z), m, PS, .02) for sx, z, m in ((-1, .28, M_tos), (1, .28, M_pth), (-1, .74, M_pth), (1, .74, M_tos), (-1, 1.18, M_tos), (1, 1.18, M_pth))]; [rbox('DP_h', (.16, .03, .03), (1.95 + sx * .26, .89, z + .12), M_hit, PS, .01) for sx in (-1, 1) for z in (.28, .74, 1.18)]
# perut pesawat: koper, rangka
for i, (x, z, w, h, m) in enumerate(((-1.05, -1.0, .52, .62, M_mrh), (-1.62, -1.05, .46, .50, M_kun), (-2.15, -.98, .50, .66, M_tos), (-2.75, -1.04, .56, .54, M_bnl), (-3.35, -.98, .48, .66, M_bir), (-3.95, -1.04, .56, .52, M_mrh), (4.35, -1.02, .55, .60, M_kun), (4.95, -1.04, .50, .55, M_bir))): rbox('KP', (w, .34, h), (x, .55, z + .02), m, PS, .06); rbox('KP2', (w * .45, .05, .05), (x, .55, z + h / 2 + .06), M_hit, PS, .02); [rbox('KP3', (.03, .36, h * .96), (x + s_ * w * .25, .55, z + .02), M_hit, PS, .01) for s_ in (-1, 1)]
pyz('KB_lb', [(.0, -1.42), (.0, -1.33), (1.05, -1.33), (1.05, -1.42)], -7, 6.4, M_bly); [pyz('KB_rk', [(yin(z) - .07, z) for z in (-.12, -.4, -.7, -1.0, -1.25)] + [(yin(z) + .01, z) for z in (-1.25, -1.0, -.7, -.4, -.12)], x, x + .07, M_bja) for x in [-6 + k * .9 for k in range(14)]]
# ---------------- kloset (bisa dibelah)
KX, KY = .28, .92
def putar(name, prof, a0, a1, m, parent, caps=None, seg=48):
    n = max(3, int(seg * (a1 - a0) / 360)); k = len(prof); vs = [(r_ * math.cos(R(a0 + (a1 - a0) * i / n)), r_ * math.sin(R(a0 + (a1 - a0) * i / n)), z) for i in range(n + 1) for r_, z in prof]
    fs = [(i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)]; nb = len(fs)
    if a1 - a0 < 359.9: fs += [tuple(range(k)), tuple(n * k + j for j in reversed(range(k)))]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); me.materials.append(caps or m)
    for f in me.polygons: f.use_smooth = f.index < nb; f.material_index = 1 if f.index >= nb else 0
    return link(bpy.data.objects.new(name, me), None, parent)
KL = empty('KLOSET', (KX, KY, .01), PS); KL.scale = (1.06, 1.18, 1.0)
PR = [(.050, .0), (.17, .0), (.175, .04), (.145, .10), (.150, .17), (.215, .27), (.262, .36), (.278, .41), (.274, .435), (.250, .445), (.222, .435), (.215, .40), (.190, .31), (.140, .22), (.085, .15), (.052, .11)]
BLH = [(S['S06'], S['S07']), (T_LPS, T_WJN), (S['S08'], T_HRS), (T_KTP, S['S12'] + .0), (S['S12'], T_NMV), (T_SDT, S['S14'])]                   # saat dibelah
def kecuali(o, off):
    sp = []; c = 0
    for a, b in off: sp.append((c, a)); c = b
    sp.append((c, END)); spans(o, [x for x in sp if x[1] - x[0] > .01])
putar('KL_b', PR, 0, 180, M_kr, KL, M_krp); q = putar('KL_f', PR, 180, 360, M_kr, KL, M_krp); kecuali(q, BLH)
q = torus('KL_d', .245, .024, M_pth, KL, (0, 0, .46)); q.rotation_euler = (R(90), 0, 0); q.scale = (1, .5, 1); kecuali(q, BLH); LD = putar('KL_t', [(.001, 0), (.262, 0), (.270, .012), (.255, .028), (.001, .036)], 0, 360, M_pth, KL); LD.location = (0, .27, .73); LD.rotation_euler = (R(82), 0, 0)
TK_A = empty('TK_AIR', (KX, KY + .33, .01), PS); rbox('KL_tk', (.50, .19, .42), (0, 0, .66), M_kr, TK_A, .05); rbox('KL_tk2', (.54, .22, .05), (0, 0, .89), M_kr, TK_A, .02); cyl('KL_tk3', (0, 0, .915), .04, .02, M_bja, seg=20, parent=TK_A); rbox('KL_tk4', (.26, .16, .46), (0, -.03, .24), M_kr, TK_A, .05); spans(TK_A, [(0, S['S07'] + .1)])
KTK = rbox('KL_ps', (.62, .22, .52), (KX, KY + .33, .27), M_bja, PS, .05); popin(KTK, S['S07'] + .1)
AIR = putar('KL_air', [(.001, .112), (.051, .112), (.084, .152), (.138, .222), (.186, .312), (.198, .345), (.001, .345)], 0, 360, M_air, KL); AIR.location.z = 0
mv(AIR, 'scale', [(0, (1, 1, 1)), (T_MCR, (1, 1, 1)), (S['S03'], (.90, .90, .85)), (S['S04'], (.90, .90, .85)), (T_KRG, (.90, .90, .85)), (T_KRG + .7, (.42, .42, .28))]); mv(AIR, 'location', [(0, (0, 0, 0)), (T_KRG, (0, 0, 0)), (T_KRG + .7, (0, 0, .082))]); key(AIR, 'scale', S['S06'], Z, ip='CONSTANT')
AR2 = putar('KL_ar2', [(.001, .112), (.051, .112), (.080, .148), (.001, .148)], 0, 180, M_air, KL, M_air); spans(AR2, [(S['S06'], T_WUS)])
LIC = putar('KL_lic', [(.051, .112), (.083, .152), (.137, .222), (.186, .312), (.211, .40), (.219, .434), (.212, .434), (.204, .40), (.179, .312), (.131, .226), (.077, .156), (.045, .116)], 0, 180, M_lic, KL, M_lic); grow(LIC, T_LPS + .15, T_LPS + .75); LC2 = putar('KL_lc2', [(.051, .112), (.083, .152), (.137, .222), (.186, .312), (.211, .40), (.219, .434), (.212, .434), (.204, .40), (.179, .312), (.131, .226), (.077, .156), (.045, .116)], 180, 360, M_lic, KL, M_lic); kecuali(LC2, [(0, T_WJN)] + [b for b in BLH if b[0] > T_WJN])
# cipratan
random.seed(5)
for i in range(120):
    o = sphere('CPR', (0, 0, 0), random.uniform(.022, .060), M_air, seg=12); t0 = T_MCR + .05 + random.uniform(0, S['S04'] - T_MCR - .9); a = random.uniform(0, 6.28); v = Vector((math.cos(a) * random.uniform(.2, 1.25), -abs(math.sin(a)) * random.uniform(.2, 1.1), random.uniform(2.2, 4.0))); p = Vector((KX, KY - .05, .42)); ts, ps = [t0], [tuple(p)]
    for f in range(1, 26):
        p = p + v * F1; v.z -= 6.8 * F1
        if p.z < .02: p.z = .02; v = Vector((0, 0, 0))
        if p.z > 1.9: p.z = 1.9; v.z = -abs(v.z) * .3
        ts.append(t0 + f * F1); ps.append(tuple(p))
    bake(o, 'location', ts, ps); spans(o, [(t0, t0 + 26 * F1)])
for i in range(16): a = random.uniform(-.7, .75); o = sphere('CPR_l', (a, random.uniform(.05, .8), .012), random.uniform(.05, .13), M_air, sz=.10, seg=16, parent=PS); t = T_MCR + .4 + i * .07; popin(o, t, S['S04'] if i % 2 else T_KRG, .3)
# kotoran
def kotoran(name, parent, s=1.0):
    g = empty(name, (0, 0, 0), parent); lathe(name + '_b', [(.001, 0), (.085, .0), (.108, .022), (.108, .042), (.088, .062), (.092, .075), (.090, .092), (.070, .112), (.074, .124), (.066, .142), (.046, .160), (.034, .178), (.016, .200), (.001, .212)], M_cok, g, seg=32)
    for s_ in (-1, 1): sphere(name + '_e', (s_ * .032, -.086, .066), .024, M_pth, seg=16, parent=g); sphere(name + '_p', (s_ * .032, -.107, .066), .011, M_hit, seg=12, parent=g)
    tube(name + '_m', [(-.018, -.104, .034), (0, -.110, .028), (.018, -.104, .034)], .0045, M_hit, g, 3); g.scale = (s,) * 3; return g
KT = kotoran('KT', PS, .92); px, py = KX, KY - .035
def ktk(pts, rots=None, sc_=None):
    mv(KT, 'location', pts)
    if rots: mv(KT, 'rotation_euler', [(t, (0, R(a), 0)) for t, a in rots])
_a = (px - .155, py, .325); _b = (px - .118, py, .255); _c = (px - .112, py, .245); _d = (px, py, .150)
ktk([(0, _a), (T_KTR, (px - .02, py, .95)), (T_KTR + .28, _b), (T_KTR + .36, (px - .12, py, .275)), (T_KTR + .44, _b), (T_NMP + .3, _c), (T('S06', 'nggak'), _c), (S['S07'] - .05, (px - .110, py, .242))], [(0, 0), (T_KTR, 0), (T_KTR + .28, 38), (T('S06', 'nggak') - .02, 38), (T('S06', 'nggak') + .12, 46), (T('S06', 'mau'), 32), (T('S06', 'mau') + .2, 44), (S['S07'] - .05, 38)])
key(KT, 'location', S['S08'], (px - .165, py, .345), ip='SINE'); key(KT, 'rotation_euler', S['S08'], (0, R(42), 0), ip='SINE'); key(KT, 'location', S['S08'] + .55, (px + .03, py, .165), ip='SINE'); key(KT, 'rotation_euler', S['S08'] + .55, (0, R(-14), 0), ip='SINE'); key(KT, 'location', S['S08'] + .8, _d, ip='CONSTANT'); key(KT, 'rotation_euler', S['S08'] + .8, (0, 0, 0), ip='CONSTANT')
spans(KT, [(T_KTR, S['S07']), (S['S08'], T_HRS), (T_KTP, T_WUS + .12)])
for i in range(3): x = px - .12 + (i - 1) * .10; g = tube('BAU', smooth_path([(x + .025 * (-1) ** k, py - .03, .50 + k * .07) for k in range(6)], 5), .010, M_hij, PS, 3); extend(g, T_NMP + i * .08, T_NMP + .45 + i * .08); key(g, 'scale', S['S07'], Z, ip='CONSTANT')
# ---------------- pipa, katup, tangki, mesin
PY = .42; JP = smooth_path([(KX, KY, .02), (KX, KY - .05, -.18), (KX + .02, KY - .30, -.42), (KX + .30, PY, -.74), (KX + .75, PY, -.86), (1.55, PY, -.86), (2.20, PY, -.86)], 8)
def jalur(u):
    L_ = [0]; [L_.append(L_[-1] + (Vector(b) - Vector(a)).length) for a, b in zip(JP, JP[1:])]; s_ = max(0, min(1, u)) * L_[-1]
    for i in range(len(JP) - 1):
        if L_[i + 1] >= s_: f = (s_ - L_[i]) / max(1e-6, L_[i + 1] - L_[i]); return Vector(JP[i]).lerp(Vector(JP[i + 1]), f)
    return Vector(JP[-1])
PIPA = tube('PIPA', JP, .112, M_kca, PS, 8); extend(PIPA, T_PIP, T('S05', 'panjang') + .25)
for u in (.06, .30, .52, .76, .97):
    p = jalur(u); d_ = (jalur(u + .01) - jalur(u - .01)).normalized(); c_ = cyl('PP_c', tuple(p), .118, .055, M_bja, seg=28, parent=PS); c_.rotation_euler = d_.to_track_quat('Z', 'Y').to_euler(); popin(c_, T_PIP + .1 + u * .6)
TPT = empty('TUTUP', tuple(jalur(1.0)), PS); c_ = cyl('PP_t', (0, 0, 0), .125, .07, M_mrh, seg=28, parent=TPT); c_.rotation_euler = (0, R(90), 0); popin(TPT, T('S05', 'panjang') + .25, T_TKI)
QM = tx('?', .55, M_kun, PS, (2.05, .10, -.32)); QM.data.extrude = .03; popin(QM, T_BUA, S['S06'], .24)
KP = empty('KATUP', (KX - .045, KY, .085), PS); dk = cyl('KT_d', (.045, 0, -.01), .050, .020, M_mrh, seg=30, parent=KP); popin(KP, S['S08']); mv(KP, 'rotation_euler', [(0, (0, 0, 0)), (T_KTP + .05, (0, 0, 0)), (T_KTP + .30, (0, R(84), 0)), (S['S13'] - .02, (0, R(84), 0))]); key(KP, 'rotation_euler', S['S13'], (0, R(84), 0), ip='CONSTANT')
TK_G = empty('TANGKI', (2.86, PY, -.86), PS)
def tangki(parent, muka=True):
    g = empty('TG_r', (0, 0, 0), parent); g.rotation_euler = (0, R(90), 0); _o = [(.36, -.48), (.37, -.40), (.37, .40), (.36, .48), (.29, .59), (.16, .65), (.001, .66)]; _pr = [(.001, -.66), (.16, -.65), (.29, -.59)] + _o; _in = [(max(.001, r_ - .022), z * .965) for r_, z in reversed(_pr)]; putar('TG_a', _pr + _in, -48, 232, M_bja, g, M_orn, 60); [putar('TG_b', [(.372, z - .03), (.390, z - .03), (.390, z + .03), (.372, z + .03)], -48, 232, M_tos, g) for z in (-.42, .42)]; [rbox('TG_k', (.10, .50, .34), (x, 0, -.34), M_bja, parent, .02) for x in (-.36, .36)]
    if muka: rbox('TG_l', (.46, .02, .14), (0, -.33, -.31), M_pth, parent, .02); tx('TANGKI', .105, M_ink2, parent, (0, -.342, -.31))
    return g
tangki(TK_G); popin(TK_G, T_TKI, None, .3)
def isi(parent): me = [(-.34 * math.cos(R(a)), -.34 * math.sin(R(a))) for a in range(12, 169, 12)]; return pyz('TG_isi', me, -.56, .56, M_isi, parent)
IS = isi(TK_G); spans(IS, [(T_DIA - .1, END)])
K3 = [kotoran('KT_t%d' % i, TK_G, s_) for i, s_ in enumerate((.95, .72, .80))]
for i, (g, x) in enumerate(zip(K3, (-.05, -.36, .32))): mv(g, 'location', [(T_DIA + k * .45, (x, -.16, -.10 + (.03 if (k + i) % 2 else 0))) for k in range(12)]); spans(g, [(T_DIA - .1, END)])
for s_ in (-1, 1): rbox('KCM', (.052, .012, .036), (s_ * .032, -.116, .068), M_hit, K3[0], .008)
rbox('KCM', (.03, .012, .008), (0, -.116, .076), M_hit, K3[0], .002)
MS = empty('MESIN', (2.86, PY - .02, -.36), PS); rbox('MS_a', (.62, .34, .30), (0, 0, .0), M_orn, MS, .05); lathe('MS_r', [(.105, 0), (.125, 0), (.125, .04), (.105, .04)], M_hit, MS, (0, 0, 0)).rotation_euler = (R(90), 0, 0); [o for o in bpy.data.objects if o.name.startswith('MS_r')][0].location = (-.12, -.17, 0); KPS = empty('KIPAS', (-.12, -.19, 0), MS); [setattr(rbox('MS_k', (.19, .012, .042), (0, 0, 0), M_pth, KPS, .006), 'rotation_euler', (0, R(a), 0)) for a in (0, 60, 120)]; cyl('MS_n', (0, .012, 0), .024, .03, M_hit, seg=16, parent=KPS).rotation_euler = (R(90), 0, 0); [rbox('MS_l', (.14, .012, .018), (.16, -.172, z), M_hit, MS, .004) for z in (-.07, 0, .07)]
tube('MS_p', [(.0, .05, -.12), (.0, .05, -.20)], .06, M_bja, MS); popin(MS, T_MSN, None, .3); key(KPS, 'rotation_euler', T_MSN, (0, 0, 0), ip='LINEAR'); key(KPS, 'rotation_euler', S['S16'], (0, R(360 * 9), 0), ip='LINEAR')
# ---------------- udara (titik biru) + kotoran keseret lewat pipa
random.seed(9)
def titik(n, fx, fy, fz, a, b, nm='UDR', jig=.10, r_=.021):
    for i in range(n):
        o = sphere(nm, (0, 0, 0), r_, M_udr, seg=10, parent=PS); p = Vector((random.uniform(*fx), random.uniform(*fy), random.uniform(*fz))); ts = [a + (b - a) * k / 9 for k in range(10)]; bake(o, 'location', ts, [tuple(p + Vector((random.uniform(-jig, jig), random.uniform(-jig, jig) * .5, random.uniform(-jig, jig)))) for _ in ts]); spans(o, [(a, b)])
titik(120, (-2.0, 2.2), (-.05, .85), (.10, 1.62), T_UKB, T_KTP, 'UDR', .10, .031); titik(9, (-1.8, 2.0), (0, .8), (2.45, 3.25), S['S10'], T_KTP, 'UDL', .35, .034)
def alir(n, t0, t1, dur, nm='ALR', u1=1.12):
    for i in range(n):
        o = sphere(nm, (0, 0, 0), random.uniform(.014, .024), M_udr, seg=8, parent=PS); s0 = Vector((KX + random.uniform(-.75, .75), KY - random.uniform(.1, .8), random.uniform(.7, 1.5))); off = Vector((random.uniform(-.05, .05), random.uniform(-.05, .02), random.uniform(-.05, .05))); ts, ps = [0.0], [(0, 0, -50)]; t = t0 + (i / n) * dur
        while t < t1 - .05:
            for f in range(int(dur * FPS) + 1):
                u = f / (dur * FPS); tt = t + f * F1
                if tt > t1: break
                p = s0.lerp(Vector((KX + off.x, KY - .03, .40)), sm(u / .34)) if u < .34 else (Vector((KX, KY - .03, .40)).lerp(Vector((KX, KY, .02)), (u - .34) / .08) + off * .5 if u < .42 else (jalur((u - .42) / .50) + off if u < .92 else jalur(1.0) + Vector(((u - .92) / .08 * .7, 0, 0)) + off * 3)); ts.append(tt); ps.append(tuple(p))
            t += dur + F1 * 2
        ts.append(t1 + F1); ps.append((0, 0, -50)); Q_ = sorted(dict(zip([round(v, 4) for v in ts], ps)).items()); bake(o, 'location', [q[0] for q in Q_], [q[1] for q in Q_])
alir(46, T_WUS, T_NMV, 1.0)
K2 = kotoran('KJ', PS, .74); T0 = T_WUS; ts = [T0 + i * F1 for i in range(int(.30 * FPS))]; TJ0, TJ1 = T_KSR - .05, T_NMV - .10; bake(K2, 'location', [0.0, T0] + [TJ0 + i * F1 for i in range(int((TJ1 - TJ0) * FPS))], [(px, py, .15)] * 2 + [tuple(jalur(.10 + .90 * sm(i * F1 / (TJ1 - TJ0)))  + Vector((0, -.02, -.05))) for i in range(int((TJ1 - TJ0) * FPS))]); spans(K2, [(TJ0, TJ1)])
mv(KT, 'location', [(T_WUS - .10, _d), (T_WUS + .12, (KX, KY - .02, -.12))]); key(KT, 'location', T_KTP, _d, ip='CONSTANT'); key(KT, 'rotation_euler', T_KTP, (0, 0, 0), ip='CONSTANT')
K4 = kotoran('KR', PS, .92); mv(K4, 'location', [(T_SDT, (px, py, .150)), (T_SDT + .30, (px, py, .105)), (T_SDT + .55, (px, py, .155)), (T_SDT + .80, (px, py, .115)), (T_SDT + 1.05, (px, py, .150))]); spans(K4, [(T_SDT, S['S14'])]); titik(26, (KX - .45, KX + .5), (KY - .5, KY - .15), (.5, 1.1), T_SDT, S['S14'], 'UDS', .12)
KABIN = [o for o in bpy.data.objects if o not in N_A0]
def awan(x, y, z, s, parent=None, nm='AWN'):
    g = empty(nm, (x, y, z), parent); [sphere(nm + '_s', (dx * s, dy * s, dz * s), r_ * s, M_awn, sz=.82, seg=24, parent=g) for dx, dy, dz, r_ in ((0, 0, 0, .62), (.62, .1, -.08, .46), (-.60, .05, -.10, .44), (.28, -.2, .28, .40), (-.28, .1, .25, .38), (1.05, .1, -.18, .28), (-1.02, 0, -.2, .27))]; return g
random.seed(3); AW = []
for i, (x, y, z, s) in enumerate(((-6, 9, 5.6, 1.7), (2, 12, 7.5, 2.2), (8, 10, 4.2, 1.6), (-3, 11, -4.6, 2.0), (5, 9, -5.2, 1.7), (13, 12, 6.5, 2.1), (12, 10, -3.8, 1.9), (18, 11, 5.0, 1.8))): g = awan(x, y, z, s); mv(g, 'location', [(0, (x - 6, y, z)), (END, (x + 9, y, z))], 'LINEAR'); AW.append(g)
KABIN += [o for o in bpy.data.objects if o.name.startswith('AWN')]
pt('LGT_wc', (.05, .15, 1.55), 9, [(0, 1)], (1, .96, .88), .25); pt('LGT_kb', (-2.0, -.1, 1.6), 10, [(0, 1)], (1, .95, .85), .3); pt('LGT_dp', (1.6, -.1, 1.6), 8, [(0, 1)], (1, .95, .85), .3); pt('LGT_pr', (1.4, -.9, -.6), 22, [(0, 1)], (.95, .97, 1), .4)
# ================================================================ pesawat utuh (dipakai di 3 lokasi)
def pesawat(loc, s=1.0, roda=False):
    g = empty('PW', loc); g.scale = (s,) * 3; f = empty('PW_f', (0, 0, 0), g); f.rotation_euler = (0, R(-90), 0)
    lathe('PW_b', [(.001, -3.72), (.16, -3.62), (.34, -3.2), (.60, -2.4), (.84, -1.4), (.95, -.5), (.95, 1.7), (.90, 2.3), (.76, 2.8), (.54, 3.15), (.28, 3.36), (.001, 3.44)], M_sh, f, seg=56)
    [rbox('PW_j', (.13, .05, .20), (-1.95 + i * .30, -.905, .27), M_gls, g, .04) for i in range(12)]; rbox('PW_g', (3.9, .04, .10), (-.35, -.942, -.02), M_tos, g, .01); [setattr(rbox('PW_k', (.24, .05, .20), (x, y, .42), M_gls, g, .03), 'rotation_euler', (R(-14), 0, R(a))) for x, y, a in ((-2.50, -.60, -24), (-2.79, -.40, -44))]; rbox('PW_p', (.26, .04, .58), (-2.20, -.862, .10), M_pth, g, .03)
    q = tx('wann.jelasin', .33, M_tos, g, (.0, -.790, .575), (R(58), 0, 0)); q.data.extrude = .008
    for s_ in (1, -1):
        w = prism('PW_s', [(-.75, .75), (.65, .75), (1.95, 3.5), (1.50, 3.55)], -.045, .045, M_sh, parent=g); w.rotation_euler = (R(90 * s_ + 4 * s_), 0, 0); w.location = (0, 0, -.38); w = prism('PW_e', [(2.55, .30), (3.35, .30), (3.75, 1.45), (3.42, 1.45)], -.03, .03, M_sh, parent=g); w.rotation_euler = (R(90 * s_ + 5 * s_), 0, 0); w.location = (0, 0, .16)
        e_ = empty('PW_m', (.15, -s_ * 1.65, -.68), g); e_.rotation_euler = (0, R(-90), 0); lathe('PW_ma', [(.14, -.55), (.24, -.30), (.29, .10), (.28, .42), (.23, .46), (.20, .40), (.06, .36), (.001, .44)], M_tos, e_, seg=32)
    prism('PW_t', [(2.20, .55), (3.45, .28), (3.98, 1.95), (3.42, 1.95)], -.05, .05, M_tos, parent=g); rbox('PW_tl', (.42, .11, .42), (3.38, 0, 1.38), M_kun, g, .10)
    if roda:
        for x, y in ((-2.0, 0), (.55, -.55), (.55, .55)): rbox('PW_r', (.07, .07, .5), (x, y, -1.05), M_bja, g, .01); [setattr(cyl('PW_rd', (x, y + d_, -1.24), .155, .10, M_hit, seg=24, parent=g), 'rotation_euler', (R(90), 0, 0)) for d_ in (.02, .14)]
    return g
# lokasi B: terbang tinggi
N0 = set(bpy.data.objects); OB = 800; PB = pesawat((OB, 0, 0)); mv(PB, 'location', [(k * 1.3, (OB, 0, .10 * (-1) ** k)) for k in range(0, 64)]); mv(PB, 'rotation_euler', [(k * 1.7, (R(3 * (-1) ** k), 0, 0)) for k in range(0, 50)])
for i, (x, y, z, s) in enumerate(((-7, 6, 3.5, 1.3), (1, 9, 5.5, 1.8), (8, 7, 1.5, 1.2), (-4, 5, -4.0, 1.4), (5, 6, -5.0, 1.6), (14, 8, 4.2, 1.6), (12, 5, -3.2, 1.3), (20, 7, 2.5, 1.5), (18, 6, -5.5, 1.6), (26, 8, 5.0, 1.6), (25, 5, -2.5, 1.3), (0, -2.5, -5.4, 1.2))):
    g = awan(OB + x, y, z, s, None, 'AWB')
    for a, b in ((S['S10'], T_UKB), (S['S15'], T_DIA)): key(g, 'location', a, (OB + x - 6, y, z), ip='LINEAR'); key(g, 'location', b, (OB + x + (b - a) * 3.6 - 6, y, z), ip='CONSTANT')
KB = kotoran('KJT', None, 5.0); mv(KB, 'location', [(T_JTH, (OB + 1.7, -.6, -.9)), (T_JTH + .2, (OB + 1.75, -.9, -1.35)), (T_NGG, (OB + 2.1, -.9, -3.6))]); mv(KB, 'rotation_euler', [(T_JTH, (0, 0, 0)), (T_NGG, (0, R(70), 0))]); spans(KB, [(T_JTH, T_DIA)]); SX = empty('SILANG', (OB + 2.1, -1.6, -3.35)); [setattr(rbox('SLG', (1.7, .10, .30), (0, .013 * a / 45, 0), M_mrh, SX, .02), 'rotation_euler', (0, R(a), 0)) for a in (45, -45)]; popin(SX, T_NGG, T_DIA, .22)
key(KB, 'location', T_NGG + .01, (OB + 2.1, -.9, -3.6), ip='CONSTANT'); LOK_B = [o for o in bpy.data.objects if o not in N0]
# lokasi C: terbang rendah
N0 = set(bpy.data.objects); OC = 1200; PC_ = pesawat((OC, 0, 0)); PC_.rotation_euler = (0, R(9), 0); mv(PC_, 'location', [(S['S13'], (OC + .9, 0, -.4)), (S['S14'], (OC - .5, 0, .15))], 'LINEAR'); box('C_gr', OC - 90, OC + 90, -20, 130, -5.2, -5.0, M_grs)
def rmh(x, y, z, s): rbox('C_rm', (3 * s, 2.4 * s, 1.6 * s), (x, y, z + .8 * s), M_ptx, None, .04); q = prism_yz('C_at', [(y - 1.6 * s, z + 1.5 * s), (y, z + 2.6 * s), (y + 1.6 * s, z + 1.5 * s)], x - 1.8 * s, x + 1.8 * s, M_gen); rbox('C_pt', (.5 * s, .05, .9 * s), (x, y - 1.22 * s, z + .45 * s), M_tos, None, .01); [rbox('C_jd', (.5 * s, .05, .45 * s), (x + d_ * s, y - 1.22 * s, z + .9 * s), M_gls, None, .01) for d_ in (-.95, .95)]
for x, y, s in ((-4.2, 5, .9), (.2, 7, 1.0), (4.6, 5.5, .9), (-8, 11, 1.1), (8.5, 12, 1.1), (2.5, 14, 1.2), (-3.5, 15, 1.2)): rmh(OC + x, y, -5.0, s)
for f, x, y, r_, s in (('CommonTree_1', -2.1, 5.5, 1, .95), ('CommonTree_3', 2.5, 6.2, .3, 1.0), ('CommonTree_5', 6.9, 7, 2.2, 1.1), ('CommonTree_2', -6.4, 7, .6, 1.1), ('CommonTree_4', 0, 11, 1.4, 1.2), ('CommonTree_1', 5.5, 11, 2.0, 1.2), ('Bush_Common', -1.2, 3.2, 1, .9), ('Bush_Common_Flowers', 1.6, 3.0, 2, .9)): nat(f, (OC + x, y, -5.0), r_, s)
[awan(OC + x, y, z, s, None, 'AWC') for x, y, z, s in ((-5, 16, 6.5, 1.8), (5, 18, 8.5, 2.2), (0, 22, 12, 2.4))]; LOK_C = [o for o in bpy.data.objects if o not in N0]
# lokasi D: bandara
N0 = set(bpy.data.objects); OD = 400; PD = pesawat((OD, 1.2, 2.02), 1.42, True); box('D_ap', OD - 60, OD + 60, -25, 40, -.3, 0, M_asp); [box('D_gk', OD - 60, OD + 60, y, y + .10, 0, .006, M_kun) for y in (-3.4, 6.5)]; box('D_gr', OD - 90, OD + 90, 14, 140, -.3, .02, M_grs)
rbox('D_tm', (16, 4, 3.2), (OD - 3, 19, 1.6), M_pth, None, .1); rbox('D_tk', (15.4, .1, 1.5), (OD - 3, 16.95, 1.8), M_gls, None, .05); rbox('D_ta', (16.8, 4.8, .3), (OD - 3, 19, 3.35), M_tos, None, .08); cyl('D_mn', (OD + 8.5, 20, 0), .7, 6.5, M_pth, seg=28); cyl('D_mk', (OD + 8.5, 20, 6.5), 1.25, 1.2, M_gls, seg=28, r2=1.5); cyl('D_mt', (OD + 8.5, 20, 7.7), 1.6, .25, M_tos, seg=28)
for f, x, y, r_, s in (('CommonTree_1', -14, 18, 1, 1.8), ('CommonTree_3', 13, 19, .3, 1.8), ('CommonTree_2', 17, 22, .6, 2.0), ('CommonTree_4', 5.4, 22, 1.4, 1.8)): nat(f, (OD + x, y, 0), r_, s)
[awan(OD + x, y, z, s, None, 'AWD') for x, y, z, s in ((-7, 40, 14, 3.2), (6, 45, 18, 4), (18, 42, 12, 3))]
TR = empty('TRUK', (OD + 4.85, -2.35, 0)); rbox('TR_s', (3.0, .95, .16), (0, 0, .42), M_hit, TR, .03); rbox('TR_k', (.85, .95, .95), (-1.08, 0, .95), M_kun, TR, .12); rbox('TR_kc', (.50, .98, .40), (-1.12, 0, 1.12), M_gls, TR, .06); rbox('TR_kd', (.05, .80, .40), (-1.50, 0, 1.12), M_gls, TR, .04); [sphere('TR_lp', (-1.52, s_ * .33, .70), .075, LP, seg=16, parent=TR) for s_ in (-1, 1)]
q = empty('TR_tg', (.45, 0, .98), TR); q.rotation_euler = (0, R(90), 0); lathe('TR_ta', [(.001, -.98), (.30, -.95), (.44, -.86), (.47, -.74), (.47, .74), (.44, .86), (.30, .95), (.001, .98)], M_kun, q, seg=44); [lathe('TR_tb', [(.474, z - .035), (.492, z - .035), (.492, z + .035), (.474, z + .035)], M_hit, q, seg=44) for z in (-.62, .62)]
[setattr(cyl('TR_r', (x, s_ * .47, .24), .24, .14, M_hit, seg=30, parent=TR), 'rotation_euler', (R(90), 0, 0)) for x in (-1.0, .30, .92) for s_ in (-1, 1)]; [setattr(cyl('TR_rv', (x, -.545, .24), .10, .02, M_bja, seg=20, parent=TR), 'rotation_euler', (R(90), 0, 0)) for x in (-1.0, .30, .92)]
rbox('TR_pp', (1.18, .012, .30), (.45, -.478, .98), M_pth, TR, .02); TM = tx('TRUK MADU', .185, M_ink2, TR, (.45, -.492, .98)); popin(TM, T_MDU + .05, None, .28); TQ = tx('? ? ?', .20, M_ink2, TR, (.45, -.492, .98)); spans(TQ, [(0, T_MDU)])
SL = tube('SLG_t', smooth_path([(OD + 5.10, -1.95, 1.40), (OD + 5.05, -1.70, 2.0), (OD + 4.60, -.80, 2.12), (OD + 4.20, .20, 1.75), (OD + 4.0, 1.0, 1.55)], 8), .062, M_tos, None, 6); extend(SL, T_TRK + .15, T_TRK + .7)
TRS = [(T_TRK - .30, (OD + 8.90, -2.35, 0)), (T_TRK + .15, (OD + 4.85, -2.35, 0))]; key(TR, 'location', 0, (OD + 8.90, -2.35, 0), ip='CONSTANT'); mv(TR, 'location', TRS); [key(SL, 'bevel_depth', 0, None) for _ in ()]
for i in range(5): g = kotoran('KS%d' % i, None, .85); a = T_TRK + .70 + i * .17; pth_ = [Vector(p) for p in reversed([(OD + 5.10, -1.95, 1.40), (OD + 5.05, -1.70, 2.0), (OD + 4.60, -.80, 2.12), (OD + 4.20, .20, 1.75), (OD + 4.0, 1.0, 1.55)])]; mv(g, 'location', [(a + k * .16, tuple(p + Vector((0, -.05, -.02)))) for k, p in enumerate(pth_)], 'LINEAR'); spans(g, [(a, a + .62)])
# lebah lucu di truk madu
for i in range(3):
    b_ = empty('LBH', (0, 0, 0)); sphere('LB_b', (0, 0, 0), .07, M_kun, sx=1.35, seg=18, parent=b_); [sphere('LB_s', (x, 0, 0), .0715 - abs(x) * .25, M_hit, sx=.16, seg=16, parent=b_) for x in (-.02, .04)]; [sphere('LB_w', (0, s_ * .03, .08), .05, M_pth, sx=.7, sy=.3, seg=12, parent=b_) for s_ in (-1, 1)]; sphere('LB_e', (-.085, -.035, .015), .014, M_hit, seg=8, parent=b_); mv(b_, 'location', [(T_MDU + k * .14, (OD + 4.70 + i * .55 + .16 * math.sin(k * 1.1 + i * 2), -3.0 - .1 * i, 1.62 + .10 * math.cos(k * 1.7 + i))) for k in range(12)]); popin(b_, T_MDU + .1 + i * .08, S['S19'], .2)
# tangki + galon
TD = empty('TGD', (OD - 1.3, -3.9, .72)); TD.scale = (1.05,) * 3; tangki(TD, False); isi(TD); spans(TD, [(S['S16'], S['S17'])])
def galon(x, y, z, t): g = empty('GLN', (x, y, z)); lathe('GL_a', [(.001, 0), (.125, 0), (.135, .02), (.135, .12), (.127, .14), (.135, .16), (.135, .27), (.10, .33), (.045, .36), (.045, .40)], M_gln, g, seg=28); cyl('GL_t', (0, 0, .39), .052, .035, M_bir, seg=20, parent=g); g.scale = (.92,) * 3; popin(g, t, S['S17'], .22)
for i in range(9): r_ = 0 if i < 5 else (1 if i < 8 else 2); x = (i if r_ == 0 else i - 5 if r_ == 1 else 0) - ((4, 2, 0)[r_]) / 2; galon(OD - 1.3 + x * .27, -4.75, r_ * .372, T_170 + i * .09)
LOK_D = [o for o in bpy.data.objects if o not in N0]
# ================================================================ WANN + Mbak pramugari
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
J2, F2_ = TK['make_wann'](); bsdf_of(bpy.data.materials['kaos.001']).inputs['Base Color'].default_value = (.03, .36, .40, 1); bsdf_of(bpy.data.materials['celana.001']).inputs['Base Color'].default_value = (.03, .30, .34, 1); bsdf_of(bpy.data.materials['sepatu.001']).inputs['Base Color'].default_value = (.03, .03, .04, 1); bpy.data.objects['W_txt.001'].hide_render = True
h2 = J2['head']; M_rbt = new_mat('rambut_mbak', (.055, .028, .018), .45, spec=.5)
sphere('MB_r', (0, .052, .050), .272, M_rbt, sx=1.02, sz=.98, seg=44, parent=h2); sphere('MB_c', (0, .20, .275), .115, M_rbt, seg=28, parent=h2); [sphere('MB_p', (s_ * .115, -.165, .165), .098, M_rbt, sx=1.25, sy=.62, sz=.62, seg=24, parent=h2) for s_ in (-1, 1)]
TP = empty('TOPI', (.06, -.02, .305), h2); TP.rotation_euler = (R(8), R(16), 0); lathe('MB_t', [(.001, .085), (.10, .083), (.118, .070), (.128, .0), (.001, .0)], M_tos, TP, seg=36); lathe('MB_t2', [(.122, .010), (.133, .010), (.131, .028), (.121, .028)], M_kun, TP, seg=36); [sphere('MB_a', (s_ * .252, -.02, -.055), .020, M_kun, seg=12, parent=h2) for s_ in (-1, 1)]
sp2 = J2['spine']; lathe('MB_sy', [(.085, .345), (.118, .335), (.125, .305), (.100, .290)], M_orn, sp2, (0, -.01, 0), 32); sphere('MB_si', (.075, -.13, .300), .040, M_orn, sy=.6, seg=16, parent=sp2); [setattr(rbox('MB_sd', (.045, .012, .13), (.085 + i * .035, -.155, .235), M_orn, sp2, .01), 'rotation_euler', (0, R(-12 - i * 14), 0)) for i in range(2)]; rbox('MB_n', (.12, .010, .040), (-.062, -.163, .215), M_pth, sp2, .004); tx('RANI', .034, M_ink2, sp2, (-.062, -.170, .2135))
lathe('MB_rk', [(.160, .06), (.185, .02), (.215, -.10), (.232, -.20), (.222, -.20), (.150, .0)], [m for m in bpy.data.materials if m.name == 'celana.001'][0], J2['pelvis'], (0, 0, 0), 40)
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
POS.update({
 'nahan': dict(shL=(-26, -22, 0), shR=(-26, 22, 0), elL=(-46, 0, -20), elR=(-46, 0, 20), spine=(12, 0, 0), hipL=(-14, -12, 0), hipR=(-14, 12, 0), knL=(24, 0, 0), knR=(24, 0, 0), pz=-.022), 'nahanB': dict(shL=(-26, -22, 0), shR=(-26, 22, 0), elL=(-46, 0, -20), elR=(-46, 0, 20), spine=(12, 6, 0), neck=(0, -8, 0), hipL=(-26, -12, 0), hipR=(-8, 12, 0), knL=(44, 0, 0), knR=(14, 0, 0), pz=-.026),
 'tutuphidung': dict(shR=(-92, 20, 0), elR=(-92, 0, 0), shL=(-30, 60, 0), elL=(-40, 0, 0), spine=(-8, 0, 0), neck=(-6, 10, 0)), 'seuprit': dict(shR=(-84, -12, 0), elR=(-62, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(4, 0, 0), neck=(4, 6, 0)), 'pencet': dict(shR=(-100, -64, 0), elR=(-10, 0, 0), shL=(4, 24, 0), elL=(-30, 0, 0), spine=(4, 0, -6), neck=(0, -14, 0)),
 'payung': dict(shR=(-70, -8, 0), elR=(-84, 0, 0), shL=(-40, 60, 0), elL=(-50, 0, 0), spine=(-4, 0, 0)), 'duduk': dict(shL=(-34, 12, 0), shR=(-34, -12, 0), elL=(-62, 0, 0), elR=(-62, 0, 0), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(82, 0, 0), knR=(82, 0, 0), spine=(-6, 0, 0), pz=.0), 'dudukB': dict(shL=(-70, 24, 0), shR=(-150, -14, 0), elL=(-60, 0, 0), elR=(-60, 0, 0), hipL=(-86, 6, 0), hipR=(-86, -6, 0), knL=(82, 0, 0), knR=(82, 0, 0), spine=(-8, 0, 0), pz=.0),
 'nampan': dict(shR=(-52, -6, 0), elR=(-46, 0, 0), shL=(-52, 6, 0), elL=(-46, 0, 0), spine=(3, 0, 0)), 'semprot': dict(shR=(-88, -4, 0), elR=(-20, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(8, 0, 0)),
})
AWAY = (0, -60); ZL = .012
# benda di tangan
PY_ = empty('PAYUNG'); cyl('PY_g', (0, 0, -.10), .010, 1.02, M_bja, seg=12, parent=PY_); putar('PY_k', [(.001, .98), (.16, .955), (.32, .89), (.46, .78), (.55, .66), (.54, .655), (.45, .765), (.31, .875), (.15, .94), (.001, .965)], 0, 360, M_mrh, PY_); PY_.parent = PS; PY_.location = (.16, -.24, .92); PY_.rotation_euler = (0, R(7), 0); key(PY_, 'scale', 0, Z, ip='CONSTANT'); key(PY_, 'scale', T_PYG - .02, (.12, .12, .9), ip='BACK', ease='EASE_OUT'); key(PY_, 'scale', T_PYG + .28, (1, 1, 1), ip='CONSTANT'); key(PY_, 'scale', S['S04'], Z, ip='CONSTANT')
SM = empty('SEMPROT'); cyl('SM_a', (0, 0, -.13), .042, .20, M_tos, seg=24, parent=SM, smooth=True); cyl('SM_b', (0, 0, .07), .020, .045, M_pth, seg=16, parent=SM); hold(SM, J, 'R', (0, -.02, 0), (78, 0, 0)); spans(SM, [(S['S07'], T_WJN)])
WJ_ = empty('WAJAN'); putar('WJ_a', [(.001, 0), (.15, 0), (.20, .05), (.21, .055), (.155, -.014), (.001, -.014)], 0, 360, M_wd, WJ_); tube('WJ_b', [(0, .19, .035), (0, .46, .07)], .022, M_kay, WJ_); WJ_.parent = J['spine']; WJ_.location = (.02, -.47, .26); WJ_.rotation_mode = 'ZYX'; WJ_.rotation_euler = (R(62), 0, R(140)); spans(WJ_, [(T_WJN, S['S08'])]); TLR = empty('TELUR', (0, 0, .012), WJ_); putar('TL_a', [(.001, .008), (.085, .006), (.10, 0), (.001, 0)], 0, 360, M_pth, TLR); sphere('TL_b', (0, 0, .012), .036, M_kun, sz=.6, seg=18, parent=TLR); mv(TLR, 'location', [(T_WJN + k * .22, ((.06, -.05, .06, -.04, .02, 0)[k], (.03, -.03, -.04, .04, 0, 0)[k], .012)) for k in range(6)])
NP = empty('NAMPAN', (0, -.37, .13), sp2); NP.rotation_euler = (R(0), 0, 0); putar('NP_a', [(.001, 0), (.20, 0), (.215, .022), (.205, .022), (.195, .010), (.001, .010)], 0, 360, M_bja, NP); lathe('NP_c', [(.001, .012), (.035, .012), (.055, .05), (.058, .085), (.052, .085), (.048, .05), (.001, .03)], M_pth, NP, (-.085, -.02, 0)); lathe('NP_t', [(.001, .070), (.050, .070)], M_bnl, NP, (-.085, -.02, 0)); lathe('NP_m', [(.001, .012), (.055, .012), (.062, .03), (.062, .10), (.048, .12), (.001, .12)], M_mdu, NP, (.085, -.02, 0)); lathe('NP_mt', [(.001, .150), (.050, .150), (.054, .120), (.001, .120)], M_kun, NP, (.085, -.02, 0)); rbox('NP_ml', (.085, .008, .045), (.085, -.082, .062), M_pth, NP, .004); tx('MADU', .026, M_ink2, NP, (.085, -.088, .0605)); spans(NP, [(S['S19'], S['S20'])])
# S01-S03
cut2(0, 'diri', AWAY); cut(0, 'dorongB', (-.30, .62), 40, ZL); eye(0, 'buka'); go(.45, 'dorongA', .22); go(T('S01', 'kloset') - .1, 'dorongB', .22); go(T('S01', 'pesawat') - .1, 'pinggang', .25); eye(T('S01', 'pesawat'), 'senang'); T1B = T('S01', 'kamu', 2) - .08; cut(T1B, 'jelasin', (-.38, .28), 0, ZL); eye(T1B, 'buka'); go(T('S01', 'toilet') - .05, 'sorak', .22); eye(T('S01', 'terbang') - .1, 'senang')
cut(S['S02'], 'pinggang', (-.38, .28), 0, ZL); eye(S['S02'], 'senang'); go(T_GYG + .1, 'kaget', .18); eye(T_GYG + .1, 'kaget'); go(T_MCR + .1, 'stop', .2); eye(T_MCR + .25, 'merem'); go(T('S02', 'kemana') if any(w[1] == 'kemana' for w in WORDS) else T_MCR + .75, 'kaget', .2); mouth(T_GYG + .1, S['S03'], 'o')
cut(S['S03'], 'kaget', (-.52, .46), 10, ZL); eye(S['S03'], 'merem'); cut2(S['S03'], 'pinggang', (.38, -.02), -8, ZL); muka2(S['S03'], 'kaget', 'o'); go2(T_PYG - .05, 'payung', .2); muka2(T_PYG + .25, 'senang', 'senyum')
# S04-S06
cut2(S['S04'], 'diri', AWAY); cut(S['S04'], 'curiga', (-.36, .40), 14, ZL); eye(S['S04'], 'kiri'); go(T_KRG - .1, 'tancepB', .25); eye(T_KRG, 'buka'); cut(T_SPR, 'seuprit', (-.34, .22), 0, ZL); eye(T_SPR, 'senang')
cut(S['S05'], 'tancepA', (-.42, .42), 30, ZL); eye(S['S05'], 'buka'); go(T_PIP, 'tancepB', .25); go(T_BUA, 'heran', .22); eye(T_BUA, 'kiri'); cut(T_NNT, 'jempol', (-.36, .12), 0, ZL); eye(T_NNT, 'senang')
cut(S['S06'], 'diri', AWAY); T_TH = T('S06', 'nggak') - .06; cut(T_TH, 'tutuphidung', (-.36, .15), 0, ZL); eye(T_TH, 'merem'); eye(T_TH + .5, 'kiri'); mouth(T_TH, S['S07'], 'datar')
# S07-S09
cut(S['S07'], 'semprot', (-.30, .34), 26, ZL); eye(S['S07'], 'buka'); cut(T_LPS, 'diri', AWAY); cut(T_WJN, 'nampan', (-.36, .10), 0, ZL); eye(T_WJN, 'senang'); eye(T('S07', 'anti'), 'buka')
cut(S['S08'], 'diri', AWAY); cut(T_HRS, 'curiga', (-.34, .15), 0, ZL); eye(T_HRS, 'kiri'); go(T('S08', 'narik') - .12, 'jempol', .22); eye(T('S08', 'narik') - .05, 'buka')
cut(S['S09'], 'jempol', (-.34, .15), 0, ZL); eye(S['S09'], 'senang'); cut(T_SBG, 'tunjuk', (-.42, .30), 24, ZL); eye(T_SBG, 'buka'); go(T_TKI + .25, 'sorak', .24); eye(T_TKI + .2, 'senang')
# S10-S12
cut(S['S10'], 'diri', AWAY); cut(T_UKB, 'liatatas', (-.40, .20), 0, ZL); eye(T_UKB, 'buka'); go(T('S10', 'lebih') - .1, 'heran', .24); eye(T('S10', 'padat'), 'senang')
cut(S['S11'], 'pinggang', (.10, .46), 34, ZL); eye(S['S11'], 'buka'); go(T_PCT - .28, 'pencet', .26); eye(T_PCT, 'senang'); cut(T_KTP, 'diri', AWAY)
cut(T_NMV, 'jelasin', (-.36, .10), 0, ZL); eye(T_NMV, 'buka'); go(T('S12', 'toilet') - .05, 'sorak', .24); eye(T('S12', 'vakum'), 'senang')
# S13-S15
cut(S['S13'], 'diri', AWAY); cut(S['S14'], 'dorongA', (-.40, .30), 24, ZL); eye(S['S14'], 'buka'); go(T_MSN + .1, 'dorongB', .25); go(T('S14', 'bantuin'), 'jempol', .24); eye(T('S14', 'bantuin'), 'senang'); cut(S['S15'], 'diri', AWAY)
cut(T_DIA, 'duduk', (-1.90, .47), -28, ZL + .02); eye(T_DIA, 'buka'); go(T('S15', 'bareng'), 'dudukB', .25); eye(T('S15', 'bareng'), 'kaget'); go(T('S15', 'sampai'), 'duduk', .25); eye(T('S15', 'mendarat') - .1, 'senang')
# S16-S18 bandara
cut(S['S16'], 'jelasin', (OD - 2.35, -4.55), 16, 0); eye(S['S16'], 'buka'); go(T_TKM, 'tunjuk', .24); go(T_170 + .1, 'kaget', .22); eye(T_170 + .1, 'kaget')
cut(S['S17'], 'liatatas', (OD - .6, -3.4), 20, 0); eye(S['S17'], 'buka'); cut(T_TRK, 'heran', (OD + 2.75, -3.05), 34, 0); eye(T_TRK, 'buka'); go(T('S17', 'nyedot') - .1, 'tutuphidung', .24); eye(T('S17', 'nyedot'), 'merem')
cut(S['S18'], 'curiga', (OD + 3.65, -3.75), 18, 0); eye(S['S18'], 'kiri'); go(T_MDU + .05, 'kaget', .2); eye(T_MDU + .05, 'kaget'); mouth(T_MDU + .1, S['S19'], 'o')
# S19-S21
cut(S['S19'], 'pinggang', (-1.70, .10), 0, ZL); eye(S['S19'], 'senang'); cut2(S['S19'], 'nampan', (-.30, -.02), -14, ZL); muka2(S['S19'], 'senang', 'senyum'); key(J2['root'], 'location', S['S19'], (-.30, -.02, ZL), ip='SINE'); key(J2['root'], 'location', T_KAK - .1, (-1.02, -.02, ZL), ip='CONSTANT')
cut2(T_KAK, 'nampan', (-1.02, -.02), -10, ZL); muka2(T_KAK, 'senang', 'buka'); omong2(T_KAK, S['S20'] - .28); T_MD2 = T('S19', 'madu') + .02; go(T_MD2, 'kaget', .18); eye(T_MD2, 'kaget'); mouth(T_MD2, S['S20'], 'o')
cut(S['S20'], 'sorak', (-.40, .16), 0, ZL); eye(S['S20'], 'senang'); dadah(S['S20'] + .4, S['S21'] - .15); cut2(S['S20'], 'sorak', (.46, .12), 0, ZL); muka2(S['S20'], 'senang', 'lebar')
cut(S['S21'], 'jelasin', (-.34, .06), 0, ZL); eye(S['S21'], 'buka'); cut2(S['S21'], 'pinggang', (.44, .25), -8, ZL); muka2(S['S21'], 'buka', 'senyum'); T_THN = T('S21', 'atau') - .05; go(T_THN, 'nahan', .22); eye(T_THN + .1, 'merem'); t = T_THN + .3; k = 0
while t < T('S21', 'tulis') - .15: raw(t, 'nahanB' if k % 2 == 0 else 'nahan'); _lp[0] = 'nahan'; t += .17; k += 1
go(T('S21', 'tulis') - .05, 'dadah1', .22); eye(T('S21', 'tulis'), 'senang'); muka2(T('S21', 'tulis'), 'senang', 'lebar'); dadah(T('S21', 'tulis') + .3, DUR)
XY = [(S['S02'], S['S03'], -.38, None), (S['S03'], S['S04'], -.52, .38)]
for r_, i_ in ((J['root'], 2), (J2['root'], 3)):
    dx = lambda t: next((w[i_] for w in XY if w[0] <= t < w[1] and w[i_] is not None), None); bake(r_, 'delta_location', TS, [(0, 0, -(dx(t) or 0) * math.sin(RT(t))) for t in TS]); bake(r_, 'delta_rotation_euler', TS, [(0, RT(t) if dx(t) is not None else 0, 0) for t in TS])
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
exec(compile(open(HERE + '/mouth_kit.py', encoding='utf8').read(), 'mouth_kit.py', 'exec'))
# ================================================================ cahaya
exec(compile(open(HERE + '/stage_kit.py', encoding='utf8').read(), 'stage_kit.py', 'exec'))
_lg = dict(STAGE['siang'], gr=(.50, .74, .98), hor=(.62, .84, 1.0), top=(.10, .38, .90)); STAGE['kabin'] = dict(_lg, az=22, el=30, se=2.35, fe=24); STAGE['angkasa'] = dict(_lg, az=34, el=42, se=2.7, fe=40); STAGE['rendah'] = dict(STAGE['siang'], az=34, el=40, se=2.6, fe=36); STAGE['bandara'] = dict(STAGE['siang'], az=30, el=38, se=2.5, fe=32, gr=(.42, .44, .46))
for t, n in ((0, 'kabin'), (S['S10'], 'angkasa'), (T_UKB, 'kabin'), (S['S13'], 'rendah'), (T_SDT, 'kabin'), (S['S15'], 'angkasa'), (T_DIA, 'kabin'), (S['S16'], 'bandara'), (S['S19'], 'kabin')): stage(t, n)
apply_stage(); sun_d.angle = R(4)
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
cam_d.lens = 32; cam_d.clip_start = .03; cam_d.clip_end = 400
_c = (KX - .02, KY, .27)
SH(0, T('S01', 'rumah') - .1, (-.55, -2.35, 1.35), (.02, .8, .62), (-.45, -2.1, 1.30), (.05, .8, .62), 8); SH(T('S01', 'rumah') - .1, T1B, (.4, -6.0, 1.3), (-.05, .8, .58), (.2, -5.6, 1.25), (-.05, .8, .60)); SH(T1B, S['S02'], (-.10, -2.65, 1.12), (-.12, .4, .95), (-.10, -2.45, 1.12), (-.12, .4, .95), 5.6)
SH(S['S02'], T_MCR, (0, -4.0, 1.15), (.0, .6, .85), (0, -3.8, 1.15), (.0, .6, .85)); SH(T_MCR, S['S03'], (.10, -2.4, 1.15), (-.02, .6, .92), (.05, -2.6, 1.15), (-.02, .6, .95), 11); SH(S['S03'], S['S04'], (.02, -3.0, 1.22), (-.02, .3, 1.02), (.02, -2.75, 1.22), (.0, .3, 1.05), 8)
SH(S['S04'], T_KRG - .15, (-.15, -2.3, 1.2), (-.05, .7, .85), (-.12, -2.1, 1.2), (-.05, .7, .85), 8); SH(T_KRG - .15, T_SPR, (.26, -.05, 1.32), (.28, .90, .30), (.26, .05, 1.28), (.28, .90, .30), 11); SH(T_SPR, S['S05'], (-.28, -1.65, 1.15), (-.30, .2, 1.02), (-.28, -1.5, 1.15), (-.30, .2, 1.03), 4)
SH(S['S05'], T_PIP + .05, (-.1, -3.3, .8), (.05, .7, .55), (.1, -3.3, .6), (.15, .7, .35), 11); SH(T_PIP + .05, T_BUA, (.8, -4.3, .3), (.70, .5, -.10), (1.0, -4.3, .15), (.90, .5, -.18)); SH(T_BUA, T_NNT, (1.95, -1.9, -.35), (1.85, .4, -.62), (1.98, -1.7, -.38), (1.90, .4, -.62), 5.6); SH(T_NNT, S['S06'], (-.28, -1.75, 1.13), (-.30, .1, 1.02), (-.28, -1.6, 1.13), (-.30, .1, 1.02), 4)
SH(S['S06'], T_TH, (_c[0] - .05, -.62, .66), _c, (_c[0] - .05, -.45, .62), _c, 8); SH(T_TH, S['S07'], (-.18, -2.05, 1.12), (-.20, .2, .96), (-.18, -1.85, 1.12), (-.20, .2, .96), 5.6)
SH(S['S07'], T_LPS, (-.55, -2.1, 1.2), (-.02, .7, .80), (-.45, -1.95, 1.2), (.0, .7, .80), 8); SH(T_LPS, T_WJN, (_c[0], -.60, .74), _c, (_c[0], -.42, .68), _c, 8); SH(T_WJN, S['S08'], (-.30, -2.0, 1.15), (-.32, .1, .98), (-.30, -1.85, 1.15), (-.32, .1, .98), 5.6)
SH(S['S08'], T_HRS, (_c[0], -.55, .62), _c, (_c[0], -.40, .58), (_c[0], KY, .24), 8); SH(T_HRS, S['S09'], (-.28, -1.75, 1.13), (-.30, .1, 1.02), (-.28, -1.6, 1.13), (-.30, .1, 1.02), 4)
SH(S['S09'], T_SBG, (-.28, -2.0, 1.1), (-.28, .1, .98), (-.28, -1.85, 1.1), (-.28, .1, .98), 5.6); SH(T_SBG, T('S09', 'perut') - .05, (1.2, -5.6, .35), (1.25, .5, -.05), (1.3, -5.3, .25), (1.35, .5, -.10)); SH(T('S09', 'perut') - .05, S['S10'], (2.5, -2.5, -.45), (2.65, .4, -.74), (2.55, -2.3, -.48), (2.70, .4, -.76), 8)
SH(S['S10'], T_UKB, (OB - 1.5, -13.0, 1.8), (OB + .1, 0, .3), (OB - .8, -12.2, 1.5), (OB + .1, 0, .3)); SH(T_UKB, S['S11'], (.2, -6.8, 1.6), (.0, .6, 1.25), (.1, -6.3, 1.55), (.0, .6, 1.25))
SH(S['S11'], T_KTP, (.05, -1.75, 1.18), (.36, .9, .95), (.12, -1.45, 1.15), (.42, .9, .95), 8); SH(T_KTP, T_WUS - .05, (KX + .04, -.15, .30), (KX, KY - .05, .15), (KX + .02, .0, .27), (KX, KY - .05, .14), 8); SH(T_WUS - .05, S['S12'], (KX - .06, -.75, .70), (KX, KY, .24), (KX - .04, -.62, .62), (KX, KY, .22), 8)
SH(S['S12'], T_KSR, (.55, -3.9, .75), (.45, .6, .28), (.70, -4.0, .55), (.62, .6, .05)); SH(T_KSR, T_NMV, (.95, -2.9, -.28), (.95, .5, -.52), (1.95, -2.9, -.42), (1.95, .5, -.66)); SH(T_NMV, S['S13'], (-.28, -1.95, 1.12), (-.30, .1, 1.0), (-.28, -1.75, 1.12), (-.30, .1, 1.0), 5.6)
SH(S['S13'], T_SDT, (OC - 1.2, -13.0, .8), (OC + .1, 0, -.9), (OC - .8, -12.4, .8), (OC, 0, -.8)); SH(T_SDT, S['S14'], (_c[0], -.58, .66), (_c[0], KY, .30), (_c[0], -.45, .62), (_c[0], KY, .30), 8)
SH(S['S14'], T_MSN - .1, (.9, -5.4, .45), (.95, .5, .0), (1.1, -5.2, .4), (1.15, .5, -.05)); SH(T_MSN - .1, S['S15'], (2.55, -2.3, -.25), (2.70, .4, -.58), (2.65, -2.05, -.28), (2.78, .4, -.58), 8)
SH(S['S15'], T_JTH, (OB - 1.2, -11.5, .6), (OB + .2, 0, .1), (OB - .9, -11.2, .5), (OB + .3, 0, .0)); SH(T_JTH, T_DIA, (OB + .6, -10.6, -.9), (OB + .9, 0, -1.2), (OB + .8, -10.2, -1.3), (OB + 1.1, 0, -1.6)); T_BR = T('S15', 'bareng') - .06; SH(T_DIA, T_BR, (-1.95, -2.35, 1.05), (-1.86, .5, .78), (-1.92, -2.15, 1.05), (-1.86, .5, .80), 5.6); SH(T_BR, S['S16'], (2.45, -2.1, -.45), (2.80, .4, -.76), (2.55, -1.85, -.50), (2.83, .4, -.78), 8)
SH(S['S16'], T_170 - .05, (OD - 1.75, -7.6, 1.15), (OD - 1.72, -4, .82), (OD - 1.70, -7.3, 1.15), (OD - 1.70, -4, .80), 8); SH(T_170 - .05, S['S17'], (OD - 1.50, -8.1, 1.1), (OD - 1.62, -4.2, .72), (OD - 1.50, -7.8, 1.05), (OD - 1.60, -4.2, .72), 11)
SH(S['S17'], T_TRK, (OD - 3.0, -15.5, 2.6), (OD - .1, 0, 1.9), (OD - 2.6, -14.8, 2.5), (OD - .1, 0, 1.9)); SH(T_TRK, S['S18'], (OD + 3.30, -9.6, 1.7), (OD + 4.30, -1.5, 1.25), (OD + 3.50, -9.0, 1.6), (OD + 4.30, -1.5, 1.22))
SH(S['S18'], T_MDU, (OD + 3.85, -6.3, 1.15), (OD + 3.95, -3.2, .95), (OD + 3.88, -6.1, 1.15), (OD + 3.98, -3.2, .95), 8); SH(T_MDU, S['S19'], (OD + 5.20, -6.4, 1.25), (OD + 5.00, -2.8, 1.05), (OD + 5.25, -6.0, 1.22), (OD + 5.10, -2.8, 1.05), 8)
SH(S['S19'], T_KAK, (-1.15, -3.0, 1.15), (-1.10, .3, .95), (-1.25, -2.85, 1.15), (-1.25, .3, .95), 8); SH(T_KAK, S['S20'], (-1.30, -2.25, 1.15), (-1.34, .1, .98), (-1.34, -2.05, 1.15), (-1.36, .1, .98), 5.6)
a = T('S20', 'kamu') - .1; SH(S['S20'], a, (.05, -3.3, 1.15), (.03, .4, .92), (.05, -3.1, 1.15), (.03, .4, .94), 8); SH(a, S['S21'], (.75, -6.2, .95), (.85, .6, .35), (.65, -6.8, 1.0), (.85, .6, .35)); SH(S['S21'], DUR + .1, (-.02, -2.75, 1.13), (-.0, .2, .93), (-.02, -2.5, 1.13), (-.0, .2, .94), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS), 'terpendek', round(min(b - a for a, b in zip(CUTS, CUTS[1:])), 2))
_pas = {}; LG_K = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith('LGT_') and o.name in ('LGT_wc', 'LGT_kb', 'LGT_dp', 'LGT_pr')]
def lokasi(t):
    t += 1e-4; w = 'B' if S['S10'] <= t < T_UKB or S['S15'] <= t < T_DIA else 'C' if S['S13'] <= t < T_SDT else 'D' if S['S16'] <= t < S['S19'] else 'A'
    if _pas.get('t') != w:
        _pas['t'] = w
        for k, L_ in (('A', KABIN + LG_K), ('B', LOK_B), ('C', LOK_C), ('D', LOK_D)):
            for o in L_: o.hide_render = k != w
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
