"""video.py - wann.jelasin: pom bensin. Bidang belah y=0 (tanah di depannya, FRONT, hilang di shot penampang). Semua cue ikut kata VO."""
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
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 28)}; E = {k: T(k, end=True) for k in S}; F1 = 1.0 / FPS; END = DUR + 1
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
# ================================================================ bahan
M_grs = tex_mat('rumput', (0.36, 0.56, 0.15), (0.24, 0.44, 0.09), .95, .7, .25); M_tanah = tex_mat('tanah_jalan', (.70, .52, .34), (.56, .40, .25), .95, 1.6, .3)
M_aspal = tex_mat('jalan', (.27, .27, .29), (.20, .20, .22), .95, 2, .15); M_mrk = new_mat('marka', (.95, .95, .90), .7); M_pav = tex_mat('lantai_pom', (.68, .67, .63), (.57, .56, .53), .85, 1.4, .12)
M_gen = tex_mat('genteng', (0.72, 0.26, 0.15), (0.52, 0.16, 0.10), .7, 5, .35, 'brick'); M_ptx = new_mat('cat_krem', (.95, .82, .56), .85); M_hj = new_mat('cat_tosca', (.35, .66, .60), .8)
M_kay = tex_mat('kayu_tua', (0.58, 0.37, 0.20), (0.45, 0.27, 0.14), .8, 5, .2, 'wave'); M_fin = tex_mat('kayu_muda', (0.76, 0.52, 0.29), (0.64, 0.41, 0.21), .8, 4.5, .2, 'wave')
M_mrh = new_mat('merah', (.86, .06, .05), .35, spec=.5); M_pth = new_mat('putih', (.95, .95, .93), .4); M_hij = new_mat('hijau', (.08, .55, .20), .5); M_hit = new_mat('hitam', (.035, .037, .045), .45, spec=.5); M_ban = tex_mat('ban', (.045, .045, .05), (.025, .025, .03), .9, 30, .2)
M_bir = new_mat('biru', (.05, .28, .78), .35, spec=.5); M_krom = new_mat('krom', (.72, .74, .77), .22, spec=.8); bsdf_of(M_krom).inputs['Metallic'].default_value = .75; M_msn = tex_mat('mesin', (.42, .43, .46), (.30, .31, .34), .45, 14, .12)
M_or = tex_mat('tangki_luar', (.93, .33, .08), (.86, .27, .06), .4, 1.2, .04); M_dlm = tex_mat('tangki_dalam', (.40, .43, .48), (.31, .34, .39), .6, 1.5, .08); M_rim = new_mat('tepi_belah', (.93, .93, .95), .35, emit=.15)
M_lyr = new_mat('layar', (.012, .03, .03), .25, spec=.5); M_dig = new_mat('digit', (.45, 1.0, .55), .5, emit=1.8); M_kun = new_mat('kuning', (1.0, .72, .06), .4, emit=.15); M_ink2 = new_mat('tinta2', (.05, .08, .20), .6)
M_kaca = new_mat('kaca', (.80, .92, .97), .05, spec=.8, alpha=.22); M_udr = new_mat('udara', (.45, .88, 1.0), .3, emit=2.2); M_sor = new_mat('sorot', (1.0, .80, .05), .4, emit=2.6); M_kbl = new_mat('kabel', (.04, .04, .05), .6)
M_api1 = new_mat('api_luar', (1.0, .28, .02), .6, emit=1.5); M_api2 = new_mat('api_dalam', (1.0, .62, .06), .6, emit=2.2); M_lmp = new_mat('lampu_kanopi', (1, .97, .88), .4, emit=3.5); M_psr = tex_mat('pasir', (.86, .62, .38), (.74, .50, .29), .95, .4, .2); M_kkt = tex_mat('kaktus', (.22, .50, .22), (.14, .36, .15), .8, 9, .3)
FUEL = (.035, .56, .15); M_fuel = new_mat('bensin', FUEL, .10, spec=.7, emit=.16, alpha=.95)
def clip_mat(name, pts, c=FUEL, emit=.16, wob=.0):
    """cairan: cuma kelihatan di bawah ketinggian z (dunia) yang di-keyframe"""
    m = new_mat(name, c, .12, spec=.6, emit=emit); n = m.node_tree; N_, L_ = n.nodes, n.links; b = bsdf_of(m); g = N_.new('ShaderNodeNewGeometry'); s = N_.new('ShaderNodeSeparateXYZ'); L_.new(g.outputs['Position'], s.inputs[0])
    v = N_.new('ShaderNodeValue'); lt = N_.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; L_.new(s.outputs['Z'], lt.inputs[0]); L_.new(v.outputs[0], lt.inputs[1]); L_.new(lt.outputs[0], b.inputs['Alpha'])
    ln = N_.new('ShaderNodeMath'); ln.operation = 'SUBTRACT'; L_.new(v.outputs[0], ln.inputs[0]); L_.new(s.outputs['Z'], ln.inputs[1]); ed = N_.new('ShaderNodeMapRange'); ed.inputs['From Min'].default_value = 0; ed.inputs['From Max'].default_value = wob or .05; ed.inputs['To Min'].default_value = .9; ed.inputs['To Max'].default_value = emit; L_.new(ln.outputs[0], ed.inputs['Value']); L_.new(ed.outputs[0], b.inputs['Emission Strength'])
    kin(v.outputs[0], pts); return m
M_uap = new_mat('uap', (.80, 1.0, .55), 1, alpha=.22, emit=.4)
_n = M_uap.node_tree; _lw = _n.nodes.new('ShaderNodeLayerWeight'); _lw.inputs['Blend'].default_value = .35; _mm = _n.nodes.new('ShaderNodeMath'); _mm.operation = 'SUBTRACT'; _mm.inputs[0].default_value = 1.0; _pp = _n.nodes.new('ShaderNodeMath'); _pp.operation = 'POWER'; _pp.inputs[1].default_value = 2.0; _qq = _n.nodes.new('ShaderNodeMath'); _qq.operation = 'MULTIPLY'; _qq.inputs[1].default_value = .55
_n.links.new(_lw.outputs['Facing'], _mm.inputs[1]); _n.links.new(_mm.outputs[0], _pp.inputs[0]); _n.links.new(_pp.outputs[0], _qq.inputs[0]); _n.links.new(_qq.outputs[0], bsdf_of(M_uap).inputs['Alpha'])
# ================================================================ titik waktu
T_GAL = T('S06', 'gali') - .10; T_TKN = T('S06', 'tangkinya') - .12; T_KBR = T('S06', 'dikubur') + .30; T_NMT = S['S06'] and T('S06', 'namanya') - .06
T_PIP = T('S09', 'pipa') - .1; T_PMP = T('S09', 'pompa') - .08; T_LUB = T('S17', 'luber') - .06; T_BKR = T('S18', 'kebakar') - .1; T_CTK = S['S22']; T_BRH = T('S22', 'berhenti') - .05; T_NOL = T('S12', 'nol') - .02; T_LBG = T('S19', 'ada') - .08; T_TUT = T('S21', 'ketutup') + .28
T_NZL = T('S22', 'namanya') - .06; T_SEN = T('S23', 'sensor') - .1; T_KKI = T('S07', 'nggak') - .08; T_MOT = T('S08', 'motornya') - .06; T_ALT = T('S11', 'alatnya') - .08; T_ANG = T('S11', 'angka') - .06; T_MTR = T('S16', 'tangki') - .08
CUTV = [(T_GAL, S['S07']), (T_KKI, T_MOT), (S['S09'], S['S10']), (S['S26'], S['S27'])]                       # shot penampang
FT = [];                                                               # rentang depan utuh
_a = 0
for a, b in CUTV: FT.append((_a, a)); _a = b
FT.append((_a, END))
# ================================================================ TANAH, penampang, jalan
PX, PZ, TR, TL, TZ = 2.05, -3.2, .95, 1.75, -2.0; YB = 1.45
fg = box('FR_tanah', -60, 60, -30, 0, -.3, 0, M_tanah); spans(fg, FT)
box('GD_kiri', -60, -PX, 0, YB, -9, 0, M_soil); box('GD_kanan', PX, 60, 0, YB, -9, 0, M_soil); box('GD_bawah', -PX, PX, 0, YB, -9, PZ, M_soil); box('GD_belakang', -60, 60, YB, 4.8, -9, -.001, M_soil)
for a in ((-60, -PX), (PX, 60)): box('GD_ats', a[0], a[1], -.004, YB, -.05, .004, M_tanah)
box('GD_ats', -60, 60, YB, 4.8, -.05, .004, M_tanah); lid = box('GD_tutup', -PX, PX, -.004, YB, -.05, .004, M_tanah); spans(lid, [(0, T_GAL), (T_KBR, END)])
plug = box('GD_sumbat', -PX, PX, .001, YB - .01, PZ, 0, M_soil); mv(plug, 'scale', [(0, (1, 1, 1)), (T_GAL, (1, 1, 1)), (T_TKN - .05, (1, 1, .03))]); key(plug, 'scale', T_TKN, Z, ip='CONSTANT')
FILL = [box('GD_isi', -PX, PX, .001, YB - .01, TZ + TR + .03, -.005, M_soil, origin='top'), box('GD_isi', -PX, -TL - .04, .001, YB - .01, PZ, TZ + TR + .03, M_soil), box('GD_isi', TL + .04, PX, .001, YB - .01, PZ, TZ + TR + .03, M_soil), box('GD_isi', -TL - .04, TL + .04, .001, YB - .01, PZ, TZ - TR - .03, M_soil)]
for o in FILL: spans(o, [(T_KBR - .02, END)])
random.seed(3); M_btu = tex_mat('batu', (.72, .68, .60), (.55, .51, .45), .9, 8, .3)
for i in range(46):
    x, z = random.uniform(-6, 6), random.uniform(-6.5, -.5)
    if abs(x) < PX + .15 and z > PZ - .15: continue
    sphere('GD_batu', (x, .0, z), random.uniform(.04, .11), M_btu, sx=1.4, sy=.35, sz=.9, seg=12)
for i in range(9):
    x = random.choice((-1, 1)) * random.uniform(2.3, 5); tube('GD_akar', [(x, -.004, -.03), (x + .05, -.01, -.22), (x - .04, -.01, -.42), (x + .06, -.004, -.60)], .012, M_kay)
box('LR_rmp', -90, 90, 4.8, 6.0, -.3, .012, M_grs); box('LR_trt', -90, 90, 5.75, 6.0, -.3, .09, M_pav); box('LR_jln', -90, 90, 6.0, 9.6, -.3, .01, M_aspal); box('LR_trt', -90, 90, 9.6, 9.9, -.3, .09, M_pav); box('LR_rmp', -90, 90, 9.9, 120, -.3, .012, M_grs)
for i in range(-14, 15): box('LR_mrk', i * 2.4, i * 2.4 + 1.2, 7.72, 7.84, .01, .016, M_mrk)
def rumah(x, y, w, d, h, mw, z=0):
    rbox('LR_r', (w, d, h), (x, y + d / 2, z + h / 2), mw, None, .05); prism_yz('LR_at', [(y - .7, z + h - .05), (y + d / 2, z + h + 1.3), (y + d + .7, z + h - .05), (y + d / 2, z + h + 1.12)], x - w / 2 - .4, x + w / 2 + .4, M_gen); rbox('LR_p', (.9, .08, 1.75), (x, y - .02, z + .87), M_kay)
    for dx in (-w * .3, w * .3): rbox('LR_k', (1.05, .08, .95), (x + dx, y - .02, z + 1.35), M_kay); rbox('LR_kc', (.88, .08, .78), (x + dx, y - .04, z + 1.35), M_glassD); rbox('LR_pl', (.05, .09, .8), (x + dx, y - .05, z + 1.35), M_pth)
rumah(-5.6, 11.2, 5.2, 4, 2.45, M_ptx); rumah(1.6, 11.8, 5.4, 4, 2.5, M_hj); rumah(9, 11.4, 5.5, 4, 2.4, M_ptx); rumah(-13.5, 12, 5.6, 4, 2.5, M_hj); rumah(17, 12, 6, 4, 2.5, M_hj)
for f, x, y, r_, s in (('CommonTree_1', -1.9, 13, 1, 1.35), ('CommonTree_3', 5.4, 13, .3, 1.4), ('CommonTree_5', -9.4, 14, 2.2, 1.7), ('CommonTree_2', 12.6, 15, .6, 1.8), ('CommonTree_4', -4, 18, 1.4, 2.0), ('CommonTree_5', 3.5, 19, .2, 2.1), ('CommonTree_1', 9, 18, .7, 2.0), ('CommonTree_3', -16, 18, 2.7, 1.9), ('CommonTree_2', -5.6, 4.9, .5, .95), ('CommonTree_4', 6.0, 5.0, 2.0, .95),
                       ('Bush_Common', -3.9, 5.2, 1.1, .5), ('Bush_Common_Flowers', -2.9, 5.3, .4, .42), ('Bush_Common_Flowers', 3.9, 5.2, 2.3, .45), ('Bush_Common', 4.8, 5.1, .8, .5), ('Bush_Common', -2.6, 10.6, 1.9, .6), ('Bush_Common_Flowers', 4.6, 10.8, .7, .6)): nat(f, (x, y, 0), r_, s)
random.seed(12)
for i in range(70): nat(random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Flower_3_Group')), (random.uniform(-9, 9), random.choice((random.uniform(4.85, 5.6), random.uniform(10, 11))), 0), random.uniform(0, 6), random.uniform(.25, .42))
for i in range(16): nat('Grass_Common_Short', (random.choice((-1, 1)) * random.uniform(3.6, 7), random.uniform(.3, 4.4), 0), random.uniform(0, 6), random.uniform(.25, .4))
for x in (-9, -3.4, 2.9, 8.6): cyl('LR_tg', (x, 10.1, 0), .07, 5.0, M_conc, seg=12)
tube('LR_kb', [(-16, 10.1, 4.6), (-9, 10.1, 4.9), (-6.2, 10.1, 4.6), (-3.4, 10.1, 4.9), (-.2, 10.1, 4.6), (2.9, 10.1, 4.9), (5.8, 10.1, 4.6), (8.6, 10.1, 4.9), (16, 10.1, 4.5)], .018, M_kbl)
# ================================================================ MOTOR
def torus(name, R_, r_, m, parent, loc):
    me = bpy.data.meshes.new(name); a_, b_ = 32, 12; vs = [((R_ + r_ * math.cos(2 * math.pi * q / b_)) * math.cos(2 * math.pi * p / a_), r_ * math.sin(2 * math.pi * q / b_), (R_ + r_ * math.cos(2 * math.pi * q / b_)) * math.sin(2 * math.pi * p / a_)) for p in range(a_) for q in range(b_)]
    me.from_pydata(vs, [], [(p * b_ + q, ((p + 1) % a_) * b_ + q, ((p + 1) % a_) * b_ + (q + 1) % b_, p * b_ + (q + 1) % b_) for p in range(a_) for q in range(b_)]); [setattr(f, 'use_smooth', True) for f in me.polygons]; o = link(bpy.data.objects.new(name, me), m, parent); o.location = loc; return o
def smooth_out(P, n=6):
    Q = P[-1:] + P + P[:2]; out_ = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = (Vector((*q, 0)) for q in Q[i - 1:i + 3])
        for k in range(n): t = k / n; v = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); out_.append((v.x, v.y))
    return out_
TPO = smooth_out([(.30, .665), (.335, .77), (.27, .875), (.10, .905), (-.06, .86), (-.17, .74), (-.16, .665), (.06, .650)])
def motor(name, m, loc, rz=0, tank=True):
    g = empty(name, loc); g.rotation_euler = (0, 0, R(rz)); B = {'root': g, 'rd': []}
    for x in (-.52, .54):
        w = empty(name + '_rd', (x, 0, .27), g); torus('MT_ban', .205, .065, M_ban, w, (0, 0, 0)); torus('MT_velg', .150, .016, M_krom, w, (0, 0, 0)); h_ = cyl('MT_as', (0, .06, 0), .042, .12, M_krom, seg=16, parent=w); h_.rotation_euler = (R(90), 0, 0)
        for k in range(5): s_ = rbox('MT_jari', (.028, .03, .30), (0, 0, 0), M_hit, w, .008); s_.rotation_euler = (0, R(36 * k), 0)
        B['rd'].append(w)
    for y in (-.075, .075): tube('MT_grp', [(.54, y, .27), (.36, y, .88)], .022, M_krom, g); tube('MT_arm', [(-.52, y, .27), (-.05, y, .36)], .022, M_hit, g); tube('MT_shk', [(-.42, y, .33), (-.30, y, .68)], .024, M_mrh, g)
    tube('MT_rgk', [(.34, 0, .80), (.27, 0, .50), (.12, 0, .30), (-.12, 0, .30), (-.24, 0, .62), (-.56, 0, .74)], .026, M_hit, g)
    B['msn'] = rbox('MT_msn', (.30, .22, .22), (.06, 0, .39), M_msn, g, .035); B['msn'].data.materials[0] = M_msn
    for i in range(5): rbox('MT_srp', (.20, .235, .014), (.13, 0, .49 + i * .030), M_msn, g, .004)
    c_ = cyl('MT_bak', (-.0, -.125, .38), .075, .04, M_krom, seg=24, parent=g); c_.rotation_euler = (R(90), 0, 0)
    tube('MT_knl', smooth_path([(.24, -.07, .50), (.30, -.12, .36), (.14, -.15, .25), (-.12, -.15, .25)], 6), .022, M_krom, g); k_ = cyl('MT_knp', (-.12, -.155, .25), .036, .46, M_hit, seg=18, r2=.046, parent=g, smooth=True); k_.rotation_euler = (0, R(-74), 0)
    if tank:
        o = prism('MT_tnk', TPO, -.125, .125, m, parent=g); md = o.modifiers.new('b', 'BEVEL'); md.width = .055; md.segments = 5; md.limit_method = 'ANGLE'; md.angle_limit = R(50); [setattr(f, 'use_smooth', True) for f in o.data.polygons]; B['tnk'] = o
        B['cap'] = cyl('MT_cap', (.10, 0, .900), .036, .020, M_krom, seg=20, parent=g)
    s_ = rbox('MT_jok', (.48, .20, .075), (-.38, 0, .745), M_hit, g, .035); s_.rotation_euler = (0, R(4), 0); prism('MT_bdy', [(-.18, .70), (-.18, .60), (-.42, .60), (-.72, .74), (-.70, .79), (-.60, .72)], -.085, .085, m, parent=g)
    rbox('MT_lb', (.03, .12, .05), (-.72, 0, .74), M_mrh, g, .01); tube('MT_stg', smooth_path([(.24, -.30, .98), (.30, -.18, .99), (.35, 0, .92), (.30, .18, .99), (.24, .30, .98)], 6), .014, M_hit, g)
    for y in (-.30, .30): tube('MT_grip', [(.20, y, .975), (.25, y * .82, .985)], .022, M_hit, g)
    l_ = sphere('MT_lmp', (.45, 0, .82), .075, M_hit, sx=.9, seg=20, parent=g); sphere('MT_lmk', (.485, 0, .82), .060, M_lmp, sx=.7, seg=18, parent=g); rbox('MT_spb', (.30, .10, .018), (.56, 0, .555), m, g, .006); tube('MT_std', [(-.08, .04, .27), (-.12, .17, .012)], .012, M_hit, g); return B
# ================================================================ RAK BENSIN BOTOLAN
RK = empty('RAK', (.62, 1.05, 0))
for x in (-.55, .55):
    for y in (-.14, .16): rbox('RK_t', (.05, .05, 1.28 if y > 0 else .86), (x, y, .64 if y > 0 else .43), M_kay, RK, .008)
for z in (.32, .74): rbox('RK_p', (1.22, .38, .04), (0, .01, z), M_fin, RK, .01)
rbox('RK_pp', (1.26, .04, .30), (0, .17, 1.36), M_pth, RK, .02); tx('BENSIN', .20, M_mrh, RK, (0, .145, 1.355))
BP = [(.001, 0), (.052, 0), (.056, .02), (.056, .15), (.045, .19), (.020, .225), (.019, .27), (.001, .27)]; bt0 = lathe('BTL0', BP, M_fuel, None, (0, 0, -50), 20); BTL = []
for r_, z in ((0, .76), (1, .34)):
    for i in range(7):
        b = empty('BTL', (-.48 + i * .16, -.04 if i % 2 else .05, z), RK); inst('BTL_k', bt0.data, (0, 0, 0), 1.12, parent=b); cyl('BTL_t', (0, 0, .295), .026, .035, M_mrh if i % 3 else M_bir, seg=14, parent=b); BTL.append(b)
T_LDS = T('S02', 'ludes'); random.seed(5); od = list(range(14)); random.shuffle(od)
for k, i in enumerate(od):
    b = BTL[i]; t = S['S02'] + .05 + (T_LDS - S['S02']) * k / 14; key(b, 'scale', 0, (1, 1, 1), ip='CONSTANT'); key(b, 'scale', t, (1, 1, 1), ip='SINE'); key(b, 'scale', t + .06, (1.15, 1.15, 1.15), ip='SINE'); key(b, 'scale', t + .14, Z, ip='CONSTANT')
spans(RK, [(0, S['S03'])])
MA = motor('MA', M_bir, (-1.35, 1.9, 0)); mv(MA['root'], 'location', [(0, (-4.2, 1.95, 0)), (1.5, (-.75, 1.95, 0))]); spans(MA['root'], [(0, S['S03'])])
MC = motor('MC', M_hij, (-3, 2.6, 0)); mv(MC['root'], 'location', [(0, (-6.2, 2.7, 0)), (.7, (-5.2, 2.7, 0)), (2.7, (-1.9, 2.7, 0))]); spans(MC['root'], [(0, S['S03'])])
for B, t1, d in ((MA, 1.5, 3.4), (MC, 2.7, 4.3)):
    for w in B['rd']: mv(w, 'rotation_euler', [(0, (0, 0, 0)), (t1, (0, d / .27, 0))])
# ================================================================ TANGKI UTUH (di atas tanah, lalu diturunin)
def tangki(name, loc):
    g = empty(name, loc); c_ = cyl(name + '_b', (-TL, 0, 0), TR, 2 * TL, M_or, seg=56, parent=g, smooth=True); c_.rotation_euler = (0, R(90), 0); md = c_.modifiers.new('b', 'BEVEL'); md.width = .10; md.segments = 5; md.limit_method = 'ANGLE'
    for x in (-1.05, 0, 1.05): q = cyl(name + '_s', (x - .04, 0, 0), TR + .012, .08, M_pth, seg=56, parent=g, smooth=True); q.rotation_euler = (0, R(90), 0)
    cyl(name + '_m', (-.5, 0, TR - .02), .22, .14, M_pth, seg=28, parent=g); return g
TG = tangki('TKA', (.35, 2.55, 1.18)); T_TG = T('S03', 'tangki') - .22; z0 = 1.18
for x in (-1.1, 1.1): q = rbox('TKA_kk', (.22, 1.3, .55), (x, 0, -.92), M_conc, TG, .03)
tx('BENSIN', .42, M_pth, TG, (.52, -TR - .012, .0)); mv(TG, 'location', [(T_TG - .22, (.35, 2.55, 5.5))]); key(TG, 'location', T_TG + .16, (.35, 2.55, z0 - .05), ip='SINE'); key(TG, 'location', T_TG + .27, (.35, 2.55, z0 + .10), ip='SINE'); key(TG, 'location', T_TG + .40, (.35, 2.55, z0), ip='CONSTANT'); spans(TG, [(T_TG - .22, S['S06'])])
random.seed(8)
for i in range(12):
    a = i * .52; d = sphere('DBU', (0, 0, 0), .16, M_tanah, seg=12); t0 = T_TG + .12; mv(d, 'location', [(t0, (.35 + 1.5 * math.cos(a), 2.4 + .8 * math.sin(a), .05)), (t0 + .55, (.35 + 2.4 * math.cos(a), 2.2 + 1.5 * math.sin(a), .22))]); key(d, 'scale', 0, Z, ip='CONSTANT'); key(d, 'scale', t0, (.5,) * 3, ip='SINE'); key(d, 'scale', t0 + .25, (1.1,) * 3, ip='SINE'); key(d, 'scale', t0 + .6, Z, ip='CONSTANT')
# uap (S04) dan api
T_NGU = T('S04', 'nguap') - .15; T_KB4 = T('S04', 'kebakar') - .1; random.seed(2)
for i in range(26):
    u_ = sphere('UAP', (0, 0, 0), random.uniform(.13, .26), M_uap, seg=16); u_.visible_shadow = False; x = -.15 + random.uniform(-.16, .16); t0 = T_NGU + i * .085
    if t0 > T_KB4 - .5: t0 = T_NGU + random.uniform(0, 1.0)
    mv(u_, 'location', [(t0, (x, 2.5, 2.25)), (t0 + 1.3, (x + random.uniform(-.7, .9), 2.4, 3.7))], 'LINEAR'); key(u_, 'scale', 0, Z, ip='CONSTANT'); key(u_, 'scale', t0, (.3,) * 3, ip='SINE'); key(u_, 'scale', t0 + .7, (1.3, 1.2, 1.1), ip='SINE'); key(u_, 'scale', t0 + 1.3, Z, ip='CONSTANT')
def api(name, loc, s, t0, t1, seed=0):
    g = empty(name, loc); random.seed(seed); P = [(.001, 0), (.12, .03), (.17, .12), (.15, .24), (.09, .38), (.035, .50), (.001, .60)]
    for i, (dx, dy, k) in enumerate(((0, 0, 1.0), (-.13, .04, .68), (.14, .03, .74), (.02, -.05, .55))):
        for m, q in ((M_api1, 1.0), (M_api2, .58)):
            f = lathe(name + '_f', P, m, g, (dx, dy - (.09 if q < 1 else 0), 0), 18); f.visible_shadow = False; t = t0
            while t < t1: h = random.uniform(.75, 1.25); key(f, 'scale', t, (k * q * random.uniform(.85, 1.15), k * q * .8, k * q * h), ip='SINE'); key(f, 'rotation_euler', t, (0, R(random.uniform(-11, 11)), 0), ip='SINE'); t += .10
    g.scale = (s,) * 3; popin(g, t0, t1, .3); return g
api('API1', (-.15, 2.45, 2.18), 2.0, T_KB4, S['S05'], 1); pt('LGT_api1', (-.15, 1.6, 2.9), 160, [(0, 0), (T_KB4 + .1, 1), (S['S05'], 0)], (1, .45, .12), .3)
# ================================================================ TANGKI PENDAM (dibelah) + bensin
TB = tangki('TKB', (0, 0, 0)); mv(TB, 'location', [(T_TKN, (0, .0, 2.6)), (T_KBR - .06, (0, .0, TZ)), (T_KBR, (0, .0, TZ))]); spans(TB, [(T_TKN, T_NMT)])
for x in (-1.1, 1.1): tube('TKB_tali', [(x, 0, TR), (x * .3, 0, 5.5)], .025, M_hit, TB)
BL = empty('BELAH', (0, 0, 0)); n = 28; me = bpy.data.meshes.new('cangkang'); vs = []
for i in range(n + 1): a = math.pi * i / n; vs += [(-TL, TR * math.sin(a), TZ + TR * math.cos(a)), (TL, TR * math.sin(a), TZ + TR * math.cos(a))]
fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)] + [tuple(2 * i for i in range(n + 1)), tuple(2 * i + 1 for i in range(n + 1))]; me.from_pydata(vs, [], fs); [setattr(f, 'use_smooth', len(f.vertices) == 4) for f in me.polygons]; link(bpy.data.objects.new('BL_ckg', me), M_dlm, BL)
for a in ((-TL - .06, TL + .06, TZ + TR, TZ + TR + .06), (-TL - .06, TL + .06, TZ - TR - .06, TZ - TR), (-TL - .06, -TL, TZ - TR, TZ + TR), (TL, TL + .06, TZ - TR, TZ + TR)): box('BL_tepi', a[0], a[1], -.035, .05, a[2], a[3], M_or, parent=BL)
spans(BL, [(T_NMT, END)])
T_ADA7 = T('S07', 'ada') - .1; ZF = TZ + .52; M_f1 = clip_mat('bensin_tangki', [(0, TZ - TR - .1), (S['S07'] - .3, TZ - TR - .05), (S['S07'] + 2.6, ZF), (S['S09'] + .5, ZF), (S['S10'], ZF - .16), (S['S26'], ZF)], wob=.10)
fb = prism_yz('BL_bsn', [(TR * .995 * math.sin(math.pi * i / 24), TZ + TR * .995 * math.cos(math.pi * i / 24)) for i in range(25)], -TL + .002, TL - .002, M_f1, 0, (0, 0)); spans(fb, [(T_NMT, END)]); fb.location.y = .012
random.seed(6)                                                         # gelembung kecil biar cairannya hidup
for i in range(16):
    b = sphere('BL_glb', (0, 0, 0), random.uniform(.015, .035), M_udr, seg=10); x = random.uniform(-1.6, 1.6); t = S['S07'] + 1.5 + random.uniform(0, 1.5)
    while t < S['S10']: key(b, 'location', t, (x, -.01, TZ - TR + .1), ip='LINEAR'); key(b, 'location', t + 1.7, (x + .08, -.01, ZF - .25), ip='CONSTANT'); t += 1.72
    spans(b, [(S['S07'] + 2.6, S['S10']), (S['S26'], S['S27'])])
tx('PULUHAN RIBU LITER', .37, M_ink2, None, (0, -.05, TZ - .12)); o7 = bpy.data.objects[col.objects[-1].name]; popin(o7, T('S07', 'puluhan') - .08, S['S08'])
# gumpalan tanah galian
random.seed(4)
for i in range(30):
    c_ = sphere('CLD', (0, 0, 0), random.uniform(.06, .15), M_soil if i % 2 else M_tanah, sx=1.2, seg=8, smooth=False); t0 = T_GAL + random.uniform(0, .75); x = random.uniform(-1.5, 1.5); s_ = 1 if x > 0 else -1; z_ = -3.0 * (t0 - T_GAL) / .85
    mv(c_, 'location', [(t0, (x, .1, z_)), (t0 + .26, (x + s_ * .6, 0, 1.0)), (t0 + .5, (s_ * random.uniform(2.3, 3.1), .3 + .02 * i, .10 + .008 * i))]); spans(c_, [(t0, S['S07'])])
# ================================================================ DISPENSER
def dispenser(name, loc, buka=False):
    g = empty(name, loc); rbox('DS_kk', (.80, .56, .10), (0, 0, .05), M_conc, g, .02)
    rbox('DS_blk', (.62, .10, 1.32), (0, .15, .76), M_pth, g, .02); [rbox('DS_ssg', (.045, .36, 1.32), (s * .295, 0, .76), M_mrh, g, .015) for s in (-1, 1)]
    rbox('DS_ats', (.60, .34, .60), (0, .0, 1.12), M_pth, g, .02); rbox('DS_kep', (.70, .42, .17), (0, 0, 1.50), M_mrh, g, .035); tx('BENSIN', .115, M_pth, g, (0, -.215, 1.50))
    rbox('DS_lyr', (.50, .02, .42), (0, -.172, 1.17), M_lyr, g, .012); p = empty(name + '_pnl', (0, 0, 0), g); rbox('DS_pnl', (.55, .03, .70), (0, -.165, .46), M_pth, p, .012); rbox('DS_grs', (.55, .034, .10), (0, -.166, .60), M_mrh, p, .004)
    for y, s in ((1.31, 'RUPIAH'), (1.10, 'LITER')): tx(s, .058, M_kun, g, (-.225, -.186, y), ax='LEFT')
    return g, p
def nozel(name, m=M_mrh):
    """asal = ujung corong, corong ke atas lalu belok ke +x"""
    g = empty(name); N = {'root': g}; sp = smooth_path([(0, 0, 0), (0, 0, .07), (0, 0, .13), (.025, 0, .172), (.08, 0, .195), (.14, 0, .20)], 6); tube('NZ_crg', sp, .0165, M_krom, g, res=6); cyl('NZ_ujg', (0, 0, -.0006), .0125, .0012, M_hit, seg=20, parent=g)
    rbox('NZ_bdn', (.17, .058, .066), (.205, 0, .205), m, g, .022); rbox('NZ_gg', (.20, .042, .040), (.365, 0, .205), m, g, .018); tube('NZ_plg', smooth_path([(.15, 0, .18), (.17, 0, .115), (.26, 0, .098), (.38, 0, .105), (.445, 0, .165), (.445, 0, .20)], 5), .0085, M_hit, g)
    pv = empty('NZ_piv', (.185, 0, .172), g); rbox('NZ_tuas', (.21, .022, .014), (.105, 0, 0), M_kun, pv, .005); cyl('NZ_smb', (.465, 0, .205), .021, .001, M_krom, seg=16, parent=g); rbox('NZ_smb2', (.05, .046, .046), (.475, 0, .205), M_krom, g, .012); N['tuas'] = pv; return N
DX, DY = .95, .85; DA, PNA = dispenser('DSA', (DX, DY, 0)); popin(DA, T_PMP, None, .32)
DB, PNB = dispenser('DSB', (-2.35, 2.5, 0)); spans(DB, [(S['S14'], END)]); DC, PNC = dispenser('DSC', (2.6, 2.5, 0)); spans(DC, [(S['S14'], END)])
for d_ in (DB, DC): tx('0', .13, M_dig, d_, (.225, -.186, 1.25), ax='RIGHT'); tx('0,00', .13, M_dig, d_, (.225, -.186, 1.04), ax='RIGHT')
def rol(parent, seq, z, last=END):
    for (t, s), nx in zip(seq, seq[1:] + [(last, None)]): o = tx(s, .150, M_dig, parent, (.228, -.186, z), ax='RIGHT'); spans(o, [(t, nx[0])])
rp = lambda v: f'{v:,}'.replace(',', '.'); lt_ = lambda v: f'{v / 10000:.2f}'.replace('.', ',')
sq = [(T_PMP, 0)]; t = T_ALT; v = 0
while t < T_NOL - .25: v = min(20000, int(20000 * ((t - T_ALT) / (E['S11'] + .1 - T_ALT)) ** 1.0) // 130 * 130 + (0 if t > E['S11'] else 0)); sq.append((t, v)); t += .085
sq = [x for x in sq if x[0] < E['S11'] + .1] + [(E['S11'] + .1, 20000), (T_NOL, 0), (S['S13'], 35000), (T('S13', 'orang') - .05, 0), (S['S14'], 0), (S['S16'], 0)]
rol(DA, [(t, rp(v)) for t, v in sq], 1.24); rol(DA, [(t, lt_(v)) for t, v in sq], 1.03)
sl0 = rbox('NOL_c', (.40, .012, .034), (.05, -.195, 1.245), M_mrh, DA, .004); sl0.rotation_euler = (0, R(-14), 0); popin(sl0, T('S13', 'nggak') - .02, T('S13', 'orang') - .05, .18)
GLW = rbox('NOL_g', (.53, .012, .45), (0, -.166, 1.17), M_sor, DA, .012); popin(GLW, T_NOL, S['S13'], .2)
# isi dispenser: roda gigi alat ukur
spans(PNA, [(0, S['S11']), (S['S12'], END)]); MTRG = empty('ALAT', (0, 0, 0), DA); spans(MTRG, [(S['S11'], S['S12'])])
rbox('AL_bg', (.54, .02, .72), (0, .08, .46), M_hit, MTRG, .005); hs = cyl('AL_rmh', (0, .06, .47), .235, .05, M_msn, seg=40, parent=MTRG, smooth=True); hs.rotation_euler = (R(90), 0, 0); hs.scale = (1.0, .78, 1); hf_ = cyl('AL_bsn', (0, .005, .47), .205, .03, M_fuel, seg=40, parent=MTRG); hf_.rotation_euler = (R(90), 0, 0); hf_.scale = (1.0, .74, 1)
def gigi(x, z, r, n, m, dr, ph=0):
    P = []
    for i in range(n):
        for a, q in ((-.30, .80), (-.17, 1.0), (.17, 1.0), (.30, .80)): th = 2 * math.pi * (i + a) / n + ph; P.append((r * q * math.cos(th), r * q * math.sin(th)))
    g = empty('AL_g', (x, -.055, z), MTRG); o = prism('AL_gg', P, -.02, .02, m, parent=g); c_ = cyl('AL_as', (0, -.02, 0), r * .25, .02, M_hit, seg=16, parent=g); c_.rotation_euler = (R(90), 0, 0); rbox('AL_tk', (.02, .006, .02), (r * .55, -.023, 0), M_hit, g, .003)
    key(g, 'rotation_euler', 0, (0, 0, 0), ip='CONSTANT'); key(g, 'rotation_euler', S['S11'] + .6, (0, 0, 0), ip='LINEAR'); key(g, 'rotation_euler', S['S12'], (0, dr * 9.5, 0), ip='CONSTANT')
gigi(-.083, .47, .105, 9, M_kun, 1); gigi(.083, .47, .105, 9, M_or, -1, math.pi / 9)
for nm, P in (('AL_p1', [(-.0, 0, .10), (-.0, 0, .32)]), ('AL_p2', [(.0, 0, .62), (.0, 0, .84)])): tube(nm, P, .042, M_krom, MTRG); tube(nm + 'b', [(x, y - .022, z) for x, y, z in P], .027, M_fuel, MTRG)
M_btk = new_mat('bintik', (.75, 1.0, .72), .3, emit=1.6)
fl = flow('AL_al', [(0, -.055, .10), (0, -.055, .32), (-.17, -.085, .40), (-.17, -.085, .54), (0, -.055, .62), (0, -.055, .84)], S['S11'], S['S12'], 1.1, .11, .012, M_btk)
for o in fl: o.parent = DA
# pipa dari tangki ke dispenser + aliran
PIP = [(DX, -.05, TZ - TR + .16), (DX, -.05, -.45), (DX, -.03, -.22), (DX, .30, -.22), (DX, DY, -.20), (DX, DY, .05)]; p1 = tube('PIPA', PIP, .075, M_pvc); p2 = tube('PIPA_b', [(x, y - .032, z) for x, y, z in PIP[:3]], .048, M_fuel); extend(p1, T_PIP, T_PIP + .55); extend(p2, T_PMP + .05, T_PMP + .5)
flow('ALR', [(DX, -.135, TZ - TR + .18), (DX, -.135, -.18)], T_PMP + .4, S['S10'], 2.2, .30, .028, M_btk); flow('ALR2', [(DX, -.135, TZ - TR + .18), (DX, -.135, -.18)], S['S26'], S['S27'], 2.2, .30, .028, M_btk)
ft_ = cyl('PIPA_k', (DX, -.05, TZ - TR + .10), .11, .08, M_mrh, seg=20); popin(ft_, T_PIP)
# selang & nozel di dispenser A (gantung)
NG = nozel('NZG'); NG['root'].parent = DA; NG['root'].location = (.375, -.06, .72); NG['root'].rotation_euler = (R(0), R(-78), 0); NG['root'].scale = (.8,) * 3; HANG = [(0, S['S16'])]; sN = NG['root']; spans(sN, [(0, S['S14']), (S['S26'], END)])
SLG = tube('SLG', smooth_path([(.33, .02, 1.42), (.50, -.02, 1.40), (.60, -.10, .95), (.52, -.12, .42), (.40, -.10, .40), (.375, -.06, .68)], 7), .017, M_hit, DA); spans(SLG, [(0, S['S14']), (S['S26'], END)])
# ================================================================ BANGUNAN POM (nambah)
T_KNP = S['S10']; KN = empty('KANOPI', (0, 0, 0))
rbox('KN_a', (6.4, 3.6, .34), (.1, 2.1, 3.25), M_pth, KN, .04); rbox('KN_m', (6.5, 3.7, .13), (.1, 2.1, 3.36), M_mrh, KN, .03)
for x in (-1.75, 1.95): rbox('KN_t', (.26, .26, 3.1), (x, 3.0, 1.55), M_pth, KN, .03); rbox('KN_tm', (.28, .28, .55), (x, 3.0, .28), M_mrh, KN, .03)
for x in (-1.6, .1, 1.8):
    for y in (1.1, 2.9): rbox('KN_l', (.7, .28, .03), (x, y, 3.07), M_lmp, KN, .01)
rbox('KN_pp', (3.5, .14, .72), (.1, .45, 3.82), M_mrh, KN, .05); tx('POM BENSIN WANN', .37, M_pth, KN, (.1, .372, 3.80)); spans(KN, [(T_KNP, END)])
pdl = [box('PD_b', -3.5, 3.7, -.003, 4.7, 0, .018, M_pav), box('PD_f', -3.5, 3.7, -4.5, -.003, -.02, .018, M_pav)]; spans(pdl[0], [(T_KNP, END)]); spans(pdl[1], [(T_KNP, S['S26']), (S['S27'], END)])
PL = empty('PAPAN', (-3.05, 1.4, 0)); rbox('PL_t', (.16, .16, 2.7), (0, 0, 1.35), M_msn, PL, .02); rbox('PL_p', (.95, .14, 1.35), (0, -.02, 2.35), M_mrh, PL, .05); tx('BENSIN', .20, M_pth, PL, (0, -.10, 2.80)); rbox('PL_k', (.80, .02, .72), (0, -.10, 2.24), M_pth, PL, .02); tx('24', .42, M_mrh, PL, (0, -.115, 2.30)); tx('JAM', .15, M_ink2, PL, (0, -.115, 2.02)); spans(PL, [(S['S14'], END)])
for i, (x, y) in enumerate(((-1.2, 4.2), (-.95, 4.25), (3.2, 3.9))): c_ = cyl('PRP_krc', (x, y, .018), .13, .5, M_or, seg=18, r2=.02, smooth=True); spans(c_, [(T_KNP, END)])
apr = cyl('PRP_apar', (1.95, 2.80, .30), .075, .42, M_mrh, seg=18, smooth=True); spans(apr, [(T_KNP, END)])
for x in (-2.2, 3.3): em_ = ember('PRP_em', (x, 3.6, .018), M_bir, .14, .26); spans(em_, [(T_KNP, END)])
# ================================================================ MOTOR PEMBELI + tangki motor dibelah
BX, BY = -.55, 1.0; MB = motor('MB', M_mrh, (BX, BY, .018), 0, True); MB_ON = [(S['S07'], S['S14']), (S['S16'], S['S19']), (S['S20'], S['S23']), (S['S26'], END)]; spans(MB['root'], MB_ON)
T_GLP = T('S16', 'gelap') - .08; TBL = [(T_GLP, T_LUB), (S['S20'], T_NZL)]                                # tangki motor dibelah
for o in (MB['tnk'], MB['cap']): hide_during(o, TBL)
CT = empty('TMB', (0, 0, 0), MB['root']); cx_, cz_ = .085, .775; IN_ = [(cx_ + (x - cx_) * .88, cz_ + (z - cz_) * .86) for x, z in TPO]; nn = len(TPO)
me = bpy.data.meshes.new('cincin'); vs = [(x, -.012, z) for x, z in TPO] + [(x, -.012, z) for x, z in IN_] + [(x, .11, z) for x, z in TPO] + [(x, .11, z) for x, z in IN_]
fs = []
for i in range(nn): j = (i + 1) % nn; fs += [(i, j, nn + j, nn + i), (i, 2 * nn + i, 2 * nn + j, j), (nn + i, nn + j, 3 * nn + j, 3 * nn + i)]
me.from_pydata(vs, [], fs); me.materials.append(M_rim); me.materials.append(M_mrh); me.materials.append(M_hit)
for k, f in enumerate(me.polygons): f.material_index = k % 3
link(bpy.data.objects.new('TMB_c', me), None, CT); M_glp = new_mat('tangki_gelap', (.075, .08, .10), .7); prism('TMB_b', TPO, .108, .125, M_glp, parent=CT)
rbox('TMB_lh', (.075, .10, .05), (.10, .05, .893), M_glp, CT, .004); [rbox('TMB_br', (.014, .11, .045), (.10 + s * .044, .04, .905), M_krom, CT, .003) for s in (-1, 1)]
zt = lambda z: z + .018; ZH = .772                                        # ujung corong; lubang di +.026
LV = [(0, zt(.60)), (S['S16'], zt(.705)), (S['S17'], zt(.705)), (T('S17', 'naik') - .05, zt(.73)), (T('S17', 'naik', 2) + .1, zt(.82)), (T_LUB, zt(.90)), (S['S20'] - .1, zt(.90))]
M_f2 = clip_mat('bensin_motor', LV + [(S['S20'], zt(.690)), (S['S21'], zt(.755)), (T_TUT, zt(ZH + .030)), (T_CTK + .02, zt(ZH + .046)), (END, zt(ZH + .046))], wob=.018); prism('TMB_i', [(x, z) for x, z in IN_], .0, .107, M_f2, parent=CT); spans(CT, TBL)
NZ = nozel('NZ1'); nr = NZ['root']; nr.parent = MB['root']; nr.location = (.10, -.004, ZH); nr.rotation_euler = (0, 0, R(180)); spans(nr, [(S['S17'], S['S19']), (S['S20'], S['S23'])])
sg = tube('SLG1', smooth_path([(-.42, 0, .975), (-.60, .02, .94), (-.95, .25, .50), (-1.3, .8, .10), (-1.6, 1.4, .55), (-1.75, 1.6, 1.30)], 8), .017, M_hit, MB['root']); spans(sg, [(S['S17'], S['S19']), (S['S20'], S['S23'])])
tu = NZ['tuas']; key(tu, 'rotation_euler', 0, (0, R(0), 0), ip='CONSTANT'); key(tu, 'rotation_euler', T_CTK - .02, (0, R(0), 0), ip='LINEAR'); key(tu, 'rotation_euler', T_CTK + .07, (0, R(24), 0), ip='SINE'); key(tu, 'rotation_euler', T_CTK + .16, (0, R(17), 0), ip='SINE'); key(tu, 'rotation_euler', T_CTK + .24, (0, R(20), 0), ip='CONSTANT')
for a_, b_, lv in ((S['S17'], T_LUB, .72), (S['S20'], T_CTK, .665)): st_ = cyl('KCR', (.10, -.004, lv), .0125, ZH - lv, M_fuel, seg=14, parent=MB['root'], smooth=True); spans(st_, [(a_, b_)])
random.seed(7)
for i in range(10):                                                     # cipratan di permukaan
    d = sphere('CPR', (0, 0, 0), .006, M_fuel, seg=8, parent=MB['root'])
    for a_, b_, z0_, z1_ in ((S['S17'], T_LUB, .71, .88), (S['S20'], T_CTK, .69, .80)):
        t = a_ + i * .05
        while t < b_ - .3: z_ = z0_ + (z1_ - z0_) * (t - a_) / (b_ - a_); s_ = random.choice((-1, 1)) * random.uniform(.03, .085); key(d, 'location', t, (.10, -.012, z_), ip='LINEAR'); key(d, 'location', t + .14, (.10 + s_ * .6, -.012, z_ + .035), ip='LINEAR'); key(d, 'location', t + .28, (.10 + s_, -.012, z_), ip='CONSTANT'); t += .42
    spans(d, [(S['S17'], T_LUB), (S['S20'], T_CTK)])
# lubang + jalur udara di corong (dibikin jelas)
def lubang(N, t0, t1, jalur=True, k=1.0):
    g = N['root']; h_ = cyl('LB_h', (0, 0, 0), .0072, .004, M_hit, seg=20, parent=g); return h_
def lub(N, side, sp):
    g = N['root']; y = .0168 * side; h_ = sphere('LB_h', (0, y, .026), .0072, M_hit, sy=.25, seg=16, parent=g); r_ = torus('LB_r', .0125, .0022, M_sor, g, (0, y, .026)); spans(h_, sp); return r_
r1 = lub(NZ, 1, [(S['S20'], S['S23'])]); spans(r1, [(S['S20'], S['S23'])])
AIR = tube('UDR_p', [(0, .0168, .034), (0, .0168, .13), (.025, .0168, .172), (.08, .0168, .195), (.15, .0168, .20)], .0036, M_udr, nr, 4); spans(AIR, [(S['S20'], S['S23'])])
hx, hz = .10, ZH + .026; T_NYD = T('S20', 'lubang') - .1; random.seed(9)
for i in range(20):                                                     # udara kesedot
    d = sphere('UDR_t', (0, 0, 0), .0058, M_udr, seg=10, parent=MB['root']); a = random.uniform(-.5, 1.0) * math.pi; r_ = random.uniform(.075, .115); t = T_NYD + i * .034 - .3; z_ = min(.875, hz + abs(r_ * math.sin(a)) * .8 + .015); x_ = hx + r_ * math.cos(a)
    while t < T_TUT: key(d, 'location', t, (x_, -.03, z_), ip='QUAD', ease='EASE_IN'); key(d, 'location', t + .42, (hx, -.024, hz), ip='LINEAR'); key(d, 'location', t + .60, (hx, -.026, hz + .11), ip='CONSTANT'); t += .68
    spans(d, [(T_NYD + i * .034, T_TUT)])
xs = empty('MPT', (hx, -.034, hz + .002), MB['root'])
for a in (45, -45): q = rbox('MPT_x', (.044, .004, .008), (0, 0, 0), M_mrh, xs, .002); q.rotation_euler = (0, R(a), 0)
bsdf_of(M_mrh).inputs['Emission Color'].default_value = (.86, .06, .05, 1); bsdf_of(M_mrh).inputs['Emission Strength'].default_value = .10; popin(xs, T('S21', 'udaranya') - .02, T_NZL, .2)
# luber (S17-S18)
LB = [(.10, -.02, .915), (.10, -.10, .905), (.11, -.142, .85), (.115, -.150, .74), (.11, -.145, .64)]
for i, (dx, r_, d) in enumerate(((0, .036, 0), (-.042, .031, .06), (.044, .032, .10), (-.080, .024, .20), (.084, .025, .16))): q = tube('LBR', smooth_path([(x + dx * min(1.15, .55 + k * .2), y + .012 + abs(dx) * .12, z + ((0, .05, .01, .13, .09)[i] if k == 4 else 0)) for k, (x, y, z) in enumerate(LB)], 6), r_, M_fuel, MB['root']); extend(q, T_LUB + d * .5, T_LUB + .32 + d); key(q, 'scale', S['S19'], Z, ip='CONSTANT')
pd_ = sphere('LBR_g', (.10, 0, .912), .062, M_fuel, sz=.35, seg=20, parent=MB['root']); pd_.scale = (1.5, 1.1, .35); popin(pd_, T_LUB, S['S19'], .2); random.seed(3)
for i in range(26):
    d = sphere('LBR_t', (0, 0, 0), random.uniform(.010, .019), M_fuel, sz=1.3, seg=10, parent=MB['root']); t = T_LUB + .30 + i * .075; x_ = .11 + random.uniform(-.10, .10)
    if t > T_BKR + .2: t = T_LUB + .05; v_ = Vector((random.uniform(-.25, .25), random.uniform(-.25, -.1), 0)); mv(d, 'location', [(t, (.10, -.03, .92)), (t + .16, (.10 + v_.x * .5, v_.y * .6, 1.02 + random.uniform(0, .1))), (t + .42, (.10 + v_.x, v_.y, .70))]); spans(d, [(t, t + .42)]); continue
    key(d, 'location', t, (x_, -.15, .63), ip='QUAD', ease='EASE_IN'); key(d, 'location', t + .22, (x_, -.13, .50), ip='CONSTANT'); spans(d, [(t, t + .22)])
M_pns = new_mat('mesin_panas', (.45, .20, .15), .5); b_ = bsdf_of(M_pns); b_.inputs['Emission Color'].default_value = (1, .16, .02, 1); kin(b_.inputs['Emission Strength'], [(0, 0), (S['S18'], .1), (T('S18', 'panas'), 1.5), (T_BKR, 2.6), (S['S19'], 0)])
for i in range(5): q = rbox('PNS', (.204, .238, .0145), (.13, 0, .49 + i * .030), M_pns, MB['root'], .004); spans(q, [(S['S18'], S['S19'])])
q = rbox('PNS', (.304, .224, .224), (.06, 0, .39), M_pns, MB['root'], .035); spans(q, [(S['S18'], S['S19'])])
M_asp = M_uap.copy(); bsdf_of(M_asp).inputs['Base Color'].default_value = (1, 1, 1, 1); bsdf_of(M_asp).inputs['Emission Color'].default_value = (1, 1, 1, 1); random.seed(5)
for i in range(0):
    u_ = sphere('ASP', (0, 0, 0), .035, M_asp, seg=12, parent=MB['root']); t = S['S18'] + .25 + i * .11; x_ = .12 + random.uniform(-.1, .1); mv(u_, 'location', [(t, (x_, -.17, .55)), (t + .6, (x_ + .05, -.2, .92))], 'LINEAR'); key(u_, 'scale', 0, Z, ip='CONSTANT'); key(u_, 'scale', t, (.3,) * 3, ip='SINE'); key(u_, 'scale', t + .35, (1.2,) * 3, ip='SINE'); key(u_, 'scale', t + .6, Z, ip='CONSTANT')
api('API2', (BX + .10, BY - .20, .50), .95, T_BKR, S['S19'], 6); pt('LGT_api2', (BX + .1, BY - .7, .85), 34, [(0, 0), (T_BKR + .08, 1), (S['S19'], 0)], (1, .45, .12), .15)
# ================================================================ TERA: bejana ukur
BJ = empty('BEJANA', (-.35, .85, .018)); lathe('BJ_b', [(.001, .30), (.10, .33), (.23, .42), (.23, .78), (.10, .92), (.062, .955), (.062, .975)], M_krom, BJ, (0, 0, 0), 36); BZ0, BZ1 = .97, 1.27
lathe('BJ_l', [(.058, BZ0), (.058, BZ1), (.085, BZ1 + .05)], M_kaca, BJ, (0, 0, 0), 30); T_BJ = S['S14']; M_f3 = clip_mat('bensin_bejana', [(0, .9), (S['S14'], .97), (T('S14', 'namanya'), 1.06), (E['S14'], 1.125), (S['S15'], 1.125), (S['S16'], 1.125)], wob=.02); cyl('BJ_i', (0, 0, BZ0), .052, BZ1 - BZ0, M_f3, seg=28, parent=BJ, smooth=True)
for a in (90, 210, 330): tube('BJ_k', [(.16 * math.cos(R(a)), .16 * math.sin(R(a)), .40), (.24 * math.cos(R(a)), .24 * math.sin(R(a)), 0)], .017, M_hit, BJ)
rbox('BJ_sk', (.035, .012, .30), (.082, -.03, 1.12), M_pth, BJ, .004)
for i in range(9): rbox('BJ_g', (.026 if i % 4 == 0 else .016, .004, .004), (.082, -.038, 1.0 + i * .03), M_ink2, BJ, .001)
ar_ = empty('BJ_p', (.115, -.045, 1.107), BJ); prism('BJ_pp', [(0, 0), (.05, .025), (.05, -.025)], -.004, .004, M_mrh, parent=ar_); tx('20 L', .075, M_ink2, BJ, (.215, -.045, 1.105)); rbox('BJ_lb', (.18, .010, .095), (.215, -.030, 1.107), M_pth, BJ, .012); spans(BJ, [(S['S14'], S['S16'])])
NT = nozel('NZT'); nt_ = NT['root']; nt_.parent = BJ; nt_.location = (0, 0, 1.22); nt_.rotation_euler = (0, 0, R(180)); spans(nt_, [(S['S14'], S['S15'])]); kc = cyl('KCT', (0, 0, 1.04), .011, .18, M_fuel, seg=12, parent=BJ); spans(kc, [(S['S14'], E['S14'])]); st = tube('SLG2', smooth_path([(-.50, 0, 1.425), (-.65, .02, 1.38), (-.95, .3, .8), (-1.2, .8, .25), (-1.7, 1.4, .8), (-1.95, 1.6, 1.35)], 8), .017, M_hit, BJ); spans(st, [(S['S14'], S['S15'])])
MJ = empty('MEJA', (.22, .72, .018)); cyl('MJ_t', (0, 0, .93), .19, .03, M_fin, seg=32, parent=MJ); cyl('MJ_k', (0, 0, 0), .03, .93, M_kay, seg=12, parent=MJ); cyl('MJ_a', (0, 0, 0), .14, .03, M_kay, seg=24, parent=MJ)
GS = empty('GELAS', (.0, -.02, .96), MJ); lathe('GS_k', [(.001, .004), (.040, .004), (.052, .15), (.056, .15), (.044, 0), (.001, 0)], M_kaca, GS, (0, 0, 0), 28); gi = cyl('GS_i', (0, 0, .008), .039, .070, M_fuel, seg=26, r2=.045, parent=GS, smooth=True); key(gi, 'scale', 0, (1, 1, .03), ip='CONSTANT'); key(gi, 'scale', T('S15', 'setengah') - .1, (1, 1, .03), ip='SINE'); key(gi, 'scale', T('S15', 'gelas') + .1, (1, 1, 1), ip='CONSTANT'); spans(MJ, [(S['S15'], S['S16'])])
kg = cyl('GS_tg', (0, 0, .085), .0085, .30, M_fuel, seg=10, parent=GS); spans(kg, [(T('S15', 'setengah') - .1, T('S15', 'gelas') + .1)]); tx('100 ML', .055, M_ink2, MJ, (0, -.205, 1.045)); bpy.data.objects[col.objects[-1].name].location = (0, -.075, .915); rbox('GS_lb', (.17, .008, .062), (0, -.183, .915), M_pth, MJ, .008); col.objects[-2].location = (0, -.190, .915)
SEG = empty('SEGEL', (.0, -.205, .62), BJ); c_ = cyl('SG_c', (0, 0, 0), .10, .012, M_mrh, seg=32, parent=SEG); c_.rotation_euler = (R(90), 0, 0); tx('SAH', .085, M_pth, SEG, (0, -.022, .0)); SEG.rotation_euler = (0, R(-10), 0); SEG.location = (0, -.24, .62); popin(SEG, T('S14', 'ulang') - .02, S['S15'], .22)
# ================================================================ nozel close-up S19
NC = nozel('NZC'); nc = NC['root']; r2_ = lub(NC, 1, [(S['S19'], S['S20'])]); nc.scale = (1.4,) * 3; spans(nc, [(S['S19'], S['S20'])]); popin(r2_, T_LBG, S['S20'], .24); t = T_LBG + .3; k = 0
while t < S['S20'] - .1: key(r2_, 'scale', t, (1.35,) * 3 if k % 2 == 0 else (1, 1, 1), ip='SINE'); t += .24; k += 1
NCP = (.02, .42, 1.02); mv(nc, 'location', [(S['S19'], (.30, .40, .52)), (S['S20'], (.30, .40, .52))]); nc.rotation_euler = (0, R(5), R(180))
# colokan listrik S23
CL = empty('COLOK', (.30, .42, 1.30)); rbox('CL_b', (.15, .10, .17), (0, 0, 0), M_pth, CL, .035); [cyl('CL_k', (s * .035, 0, .08), .012, .10, M_krom, seg=12, parent=CL) for s in (-1, 1)]; tube('CL_kb', smooth_path([(0, 0, -.08), (.01, 0, -.20), (.10, .02, -.27), (.20, .05, -.20), (.30, .1, -.30)], 6), .014, M_hit, CL); popin(CL, T('S23', 'tanpa') - .08, S['S24'])
XX = empty('SILANG', (0, -.085, .01), CL)
for a in (45, -45): q = rbox('XX', (.36, .03, .05), (0, 0, 0), M_mrh, XX, .012); q.rotation_euler = (0, R(a), 0)
popin(XX, T_SEN + .12, None, .22)
# ================================================================ TEXAS
OX = 400; TXS0 = len(bpy.data.objects); box('TXS_t', OX - 160, OX + 160, -60, 260, -.4, 0, M_psr); box('TXS_l', OX - 13.5, OX + 13.5, -1.5, 27, 0, .02, M_pav)
bm = bmesh.new(); dm = bpy.data.meshes.new('dsp_low')
def bx(x0, x1, y0, y1, z0_, z1_, mi):
    g = bmesh.ops.create_cube(bm, size=1.0); [setattr(v, 'co', Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0_ + z1_) / 2 + v.co.z * (z1_ - z0_)))) for v in g['verts']]
    for f in {f for v in g['verts'] for f in v.link_faces}: f.material_index = mi
bx(-.45, .45, -.3, .3, 0, .12, 3); bx(-.32, .32, -.18, .18, .12, 1.45, 0); bx(-.36, .36, -.22, .22, 1.45, 1.66, 1); bx(-.25, .25, -.20, -.17, .95, 1.36, 2); bx(-.33, .33, -.195, -.17, .55, .68, 1); bx(.34, .42, -.14, -.02, .75, 1.10, 4)
bm.to_mesh(dm); bm.free(); [dm.materials.append(m) for m in (M_pth, M_mrh, M_lyr, M_conc, M_hit)]
T_SRT = T('S24', 'seratus') - .55
for r_ in range(10):
    for c in range(12): o = inst('TXS_d', dm, (OX - 11 + c * 2.0, 1.2 + r_ * 2.55, .02), 1.0); popin(o, T('S24', 'pom') - .1 + .085 * r_ + .02 * abs(c - 5.5), None, .22)
for y in (4.8, 12.4, 20.0):
    rbox('TXS_k', (25, 2.2, .35), (OX, y, 4.2), M_pth, None, .04); rbox('TXS_km', (25.1, 2.3, .14), (OX, y, 4.34), M_mrh, None, .03); [rbox('TXS_kt', (.25, .25, 4.1), (OX - 11.0 + 1.0 + i * 4.0, y, 2.05), M_pth, None, .02) for i in range(6)]
def kaktus(x, y, s): g = empty('TXS_kk', (x, y, 0)); g.scale = (s,) * 3; capsule_mesh('TXS_c', .28, 2.6, M_kkt, g).location = (0, 0, 2.6); [(tube('TXS_ca', smooth_path([(0, 0, z), (d * .7, 0, z + .02), (d * .82, 0, z + .5), (d * .82, 0, z + 1.0)], 6), .16, M_kkt, g)) for d, z in ((-1, 1.0), (1, 1.35))]
for a in ((OX - 17, 8, 1.4), (OX + 17, 12, 1.6), (OX - 19, 26, 1.8), (OX + 21, 30, 1.7), (OX - 3.3, -3.0, .62), (OX + 15.5, -1, 1.0)): kaktus(*a)
M_btm = tex_mat('batu_merah', (.72, .36, .20), (.58, .26, .14), .95, .25, .3)
for x, y, w_, h_ in ((OX - 40, 95, 34, 13), (OX + 32, 110, 42, 16), (OX + 2, 130, 26, 10)): lathe('TXS_bk', [(w_ * .62, 0), (w_ * .5, h_ * .45), (w_ * .40, h_ * .5), (w_ * .36, h_), (.01, h_)], M_btm, None, (x, y, 0), 18)
TXS = [o for o in bpy.data.objects if o.name.startswith('TXS_')]
# ================================================================ papan pilihan
def papan(name, body, x, m, t0, rz):
    g = empty(name, (x, .56, .018)); g.rotation_euler = (0, R(rz), 0); cyl(name + 't', (0, .02, 0), .020, 1.15, M_kay, seg=10, parent=g); rbox(name + 'p', (.54, .05, .27), (0, 0, 1.24), m, g, .03); tx(body, .125, M_white, g, (0, -.030, 1.235)); popin(g, t0); return g
papan('PP_A', '10 RIBU', -.74, M_bir, T('S27', 'sepuluh') - .08, -5); papan('PP_B', 'FULL TANK', .18, M_mrh, T('S27', 'full') - .08, 5); bpy.data.objects['PP_Bp'].scale.x = 1.12
# motor antre di penutup
MD = motor('MD', M_bir, (2.4, 1.75, .018)); spans(MD['root'], [(S['S26'], END)]); ME = motor('ME', M_hij, (-2.6, 1.55, .018)); spans(ME['root'], [(S['S26'], END)])
# motor mogok S25
MG = motor('MG', M_mrh, (0, 7.2, .012)); spans(MG['root'], [(S['S25'], S['S26'])]); mv(MG['root'], 'location', [(S['S25'], (-.35, 6.9, .012)), (S['S26'], (.75, 6.9, .012))], 'LINEAR')
for w in MG['rd']: mv(w, 'rotation_euler', [(S['S25'], (0, 0, 0)), (S['S26'], (0, 1.1 / .27, 0))], 'LINEAR')
# ================================================================ WANN + pembeli
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']; bpy.data.objects['W_txt'].visible_shadow = False
J1, F1C = J, FC_; J2, F2_ = TK['make_wann'](); bsdf_of(bpy.data.materials['kaos.001']).inputs['Base Color'].default_value = (.16, .45, .78, 1); bpy.data.objects['W_txt.001'].hide_render = True
M_hlm = new_mat('helm', (.90, .90, .88), .2, spec=.7); hl = sphere('HLM', (0, .02, .045), .285, M_hlm, sy=.98, sz=.98, seg=40, parent=J2['head']); bm = bmesh.new(); bm.from_mesh(hl.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < (.055 if v.co.y < -.05 else -.12)], context='VERTS'); bm.to_mesh(hl.data); bm.free(); hl.modifiers.new('s', 'SOLIDIFY').thickness = .02; rbox('HLM_s', (.06, .30, .012), (0, 0, .29), M_mrh, hl, .005)
def topi(name, m):
    g = empty(name, (0, .012, .10), hd); lathe(name + '_a', [(.268, -.02), (.272, .03), (.255, .10), (.20, .165), (.10, .20), (.001, .208)], m, g, (0, 0, 0), 40); v_ = cyl(name + '_v', (0, -.20, .005), .175, .018, m, seg=36, parent=g); v_.scale = (1.05, .85, 1); v_.rotation_euler = (R(-9), 0, 0); return g
CP = topi('TOPI', M_mrh); tx('POM', .075, M_pth, CP, (0, -.262, .075), (R(72), 0, 0)); spans(CP, [(S['S10'], S['S16']), (S['S26'], END)])
M_kls = tex_mat('kulit_sapi', (.50, .28, .13), (.38, .20, .09), .7, 12, .2); CW = empty('KOBOI', (0, .012, .10), hd); lathe('KB_a', [(.262, -.02), (.255, .06), (.225, .16), (.19, .215), (.11, .20), (.001, .185)], M_kls, CW, (0, 0, 0), 40); br = lathe('KB_b', [(.25, .0), (.36, -.004), (.46, .02), (.462, .032), (.36, .012), (.25, .016)], M_kls, CW, (0, 0, 0), 48)
for v in br.data.vertices: v.co.z += .55 * v.co.x ** 2 * (1 if abs(v.co.x) > .2 else .4)
lathe('KB_p', [(.268, .0), (.266, .045), (.258, .045)], M_hit, CW, (0, 0, 0), 40); spans(CW, [(S['S24'], S['S25'])])
exec(compile(open(HERE + '/anim_kit.py', encoding='utf8').read(), 'anim_kit.py', 'exec'))
for o in list(bpy.data.objects):
    if o.name.startswith(('W_curl', 'W_fringe')):
        if o.name.endswith('.001'): o.hide_render = True
        else: spans(o, [(0, S['S10']), (S['S16'], S['S24']), (S['S25'], S['S26'])])
def raw2(t, p, ip='BEZIER'):
    P_ = POS[p] if isinstance(p, str) else p
    for j in JN: TK['key'](J2[j], 'rotation_euler', t, tuple(R(v) for v in P_.get(j, (0, 0, 0))), ip)
    TK['key'](J2['pelvis'], 'location', t, (0, 0, .47 + P_.get('pz', 0)), ip)
_l2 = [None]
def cut2(t, p, xy, head=0, z=.018):
    if _l2[0] is not None: raw2(t - F1, _l2[0], 'CONSTANT')
    raw2(max(t, 0), p); _l2[0] = p; key(J2['root'], 'location', max(t, 0), (*xy, z), ip='CONSTANT'); key(J2['root'], 'rotation_euler', max(t, 0), (0, 0, R(head)), ip='CONSTANT')
def go2(t, p, d=.24): raw2(t, _l2[0]); raw2(t + d, p); _l2[0] = p
def muka2(t, m, mu): TK['face_set'](F2_, 'mata', t, 'mata_' + m); TK['face_set'](F2_, 'mulut', t, 'mulut_' + mu)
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
W2 = T; J2SEM = (0, 60)
cut2(0, 'diri', (-1.55, 1.55), 20); muka2(0, 'buka', 'senyum'); go2(1.9, 'tunjuk')
# S01-S02
cut(0, 'saji', (-.28, .92), 0); eye(0, 'senang'); go(T('S01', 'jalan') - .1, 'tunjuk', .24); eye(1.0, 'buka'); go(T('S01', 'kamu', 2) - .1, 'pinggang', .24); go(T('S01', 'pom') - .1, 'sorak', .22); eye(T('S01', 'pom'), 'senang')
cut(S['S02'], 'saji', (-.28, .92), 0); eye(S['S02'], 'buka'); eye(T('S02', 'botolnya') - .1, 'kiri'); go(T_LDS - .12, 'kaget', .18); eye(T_LDS - .08, 'kaget'); mouth(T_LDS, S['S03'], 'o')
cut2(S['S02'], 'kaget', J2SEM, 0)
# S03-S05
cut(S['S03'], 'heran', (-.65, .8), 0); eye(S['S03'], 'buka'); eye(T('S03', 'kamu'), 'kiri'); go(T_TG - .05, 'kaget', .14); eye(T_TG + .05, 'kaget'); go(T('S03', 'segede'), 'sorak', .25); eye(T('S03', 'segede') + .1, 'senang')
cut(S['S04'], 'liatatas', (-.75, .9), 16); eye(S['S04'], 'buka'); go(T_NGU + .2, 'heran', .3); eye(T('S04', 'dan'), 'kiri'); go(T_KB4, 'kaget', .15); eye(T_KB4, 'kaget'); mouth(T_KB4, S['S05'], 'o')
cut(S['S05'], 'heran', (0, .7), 0); eye(S['S05'], 'buka'); T_NGR = T('S05', 'ngeri') - .1; go(T_NGR, 'stop', .18); eye(T_NGR, 'merem'); headk([(S['S05'], (0, 0, 0)), (T_NGR, (0, 0, 0)), (T_NGR + .12, (0, 0, 18)), (T_NGR + .26, (0, 0, -18)), (T_NGR + .40, (0, 0, 18)), (S['S06'] - .05, (0, 0, 0))])
# S06
SK = sekop('SKP'); hold(SK, J, 'R', (0, -.03, .10), (-14, 0, 0)); SK.scale = (.62,) * 3; spans(SK, [(S['S06'], T_TKN)]); cut(S['S06'], 'tancepA', (.1, .55), 12); eye(S['S06'], 'buka'); t = S['S06'] + .2; k = 0
while t < T_TKN - .15: raw(t, 'tancepB' if k % 2 == 0 else 'tancepA'); _lp[0] = 'tancepB' if k % 2 == 0 else 'tancepA'; t += .19; k += 1
key(J['root'], 'location', S['S06'], (.1, .55, -.05), ip='CONSTANT'); key(J['root'], 'location', T_GAL, (.1, .55, -.05), ip='SINE'); key(J['root'], 'location', T_TKN - .08, (.1, .55, PZ + .1), ip='CONSTANT')
cut(T_TKN, 'dorongA', (-2.55, .5), 30); eye(T_TKN, 'kaget'); go(T_KBR - .3, 'dorongB', .3); eye(T_KBR, 'senang'); cut(T_NMT, 'pinggang', (-.95, .5), 0); eye(T_NMT, 'senang'); go(T('S06', 'pendam') - .1, 'sorak', .22)
# S07-S09
cut(S['S07'], 'saji', (.35, .55), -14); eye(S['S07'], 'buka'); go(T('S07', 'kaki') - .15, 'nunduk', .24); eye(T('S07', 'kaki'), 'kaget'); go(T('S07', 'puluhan'), 'kaget', .2); mouth(T('S07', 'liter') + .3, S['S08'], 'o')
cut(S['S08'], 'nunduk', (.35, .55), 0); eye(S['S08'], 'buka'); go(T_MOT, 'heran', .24); eye(T_MOT, 'kiri')
cut(S['S09'], 'dorongA', (.25, .55), -40); eye(S['S09'], 'buka'); go(T_PIP, 'dorongB', .3); go(T_PMP, 'sorak', .22); eye(T_PMP, 'senang')
# S10-S13
cut(S['S10'], 'pinggang', (.30, .85), 0); eye(S['S10'], 'buka'); cut2(S['S10'], 'curiga', (-.35, .52), 14); muka2(S['S10'], 'kiri', 'datar'); T_INI = T('S10', 'ini') - .08; go2(T_INI, 'curigaB'); muka2(T_INI, 'buka', 'datar')
t = T_INI; k = 0
while t < E['S10']: TK['face_set'](F2_, 'mulut', t, 'mulut_buka' if k % 2 == 0 else 'mulut_datar'); t += .11; k += 1
MUTE.append((T_INI, S['S11'], 'senyum')); go(T('S10', 'bang') - .1, 'saji', .22); eye(T('S10', 'bang'), 'senang')
cut(S['S11'], 'tunjuk', (.22, .62), -20); eye(S['S11'], 'buka'); cut2(S['S11'], 'heran', J2SEM, 0); cut(T_ANG, 'tunjuk', (.22, .52), -10); eye(T_ANG, 'senang')
cut(S['S12'], 'saji', (.20, .48), 0); eye(S['S12'], 'buka'); T_DM = T('S12', 'dimulai') - .1; go(T_DM, 'tunjuk', .24); eye(T_DM, 'senang'); cut(T_NOL - .06, 'sorak', (.20, .48), 0)
cut2(S['S13'], 'heran', (-.30, .55), 10); muka2(S['S13'], 'kaget', 'o'); go2(T('S13', 'orang'), 'sorak'); muka2(T('S13', 'orang'), 'senang', 'lebar'); cut(S['S13'], 'saji', (.25, .62), -6); eye(S['S13'], 'buka'); go(T('S13', 'orang') - .1, 'pinggang', .24); eye(T('S13', 'orang'), 'senang')
# S14-S15
cut(S['S14'], 'isi', (-.80, .98), 24); eye(S['S14'], 'buka'); cut2(S['S14'], 'curigaB', (.34, .95), -14); muka2(S['S14'], 'buka', 'senyum'); T_TRA = T('S14', 'tera') - .1; go(T_TRA, 'pinggang', .24); eye(T_TRA, 'senang'); go2(T_TRA, 'sorak'); muka2(T_TRA, 'senang', 'lebar'); cut2(S['S15'], 'heran', J2SEM, 0)
cut(S['S15'], 'tunjuk', (.30, 2.0), 0); eye(S['S15'], 'buka'); cut(T('S15', 'setengah') - .12, 'intip', (-.06, 1.42), 0); go(T('S15', 'setengah'), 'jelasin', .24); eye(T('S15', 'gelas'), 'senang')
# S16-S18
WB = (BX - .10, BY + .68); cut(S['S16'], 'heran', WB, 0); eye(S['S16'], 'kiri'); eye(T('S16', 'masalah'), 'buka'); cut(T_MTR, 'intip', WB, 0); eye(T_MTR, 'buka'); go(T('S16', 'nggak') - .1, 'heran', .24); eye(T('S16', 'nggak'), 'kaget')
cut(S['S17'], 'ngelamun', (BX - .42, BY + .40), 0); eye(S['S17'], 'kiri'); cut(T_LUB, 'kaget', (BX - .30, BY + .48), 0); eye(T_LUB, 'kaget'); mouth(T_LUB, S['S18'], 'o')
cut(S['S18'], 'kaget', (BX - .30, BY + .48), 0); eye(S['S18'], 'kaget'); cut(T_BKR, 'kaget', (BX - .45, BY + .75), 0); mouth(T_BKR, S['S19'], 'o')
# S19
POS['pgn'] = dict(shL=(-66, -10, 0), shR=(-66, 10, 0), elL=(-26, 0, 0), elR=(-26, 0, 0), spine=(4, 0, 0), neck=(6, 0, 0)); cut(S['S19'], 'pgn', (-.24, .80), 0); eye(S['S19'], 'buka'); eye(T_LBG, 'kaget'); 
cut(S['S20'], 'heran', (BX - .52, BY + .62), 0); eye(S['S20'], 'buka'); cut(T_CTK, 'heran', (BX - .34, BY + .66), 0); eye(T_CTK, 'kaget'); cut(T_BRH, 'sorak', (BX - .30, BY + .52), 0); eye(T_BRH, 'senang'); go(T('S22', 'nozel') - .1, 'pinggang', .24)
# S23
cut(S['S23'], 'saji', (-.05, .75), 0); eye(S['S23'], 'buka'); go(T_SEN, 'geleng', .2); headk([(S['S23'], (0, 0, 0)), (T_SEN, (0, 0, 0)), (T_SEN + .16, (0, 0, 14)), (T_SEN + .34, (0, 0, -14)), (T_SEN + .52, (0, 0, 14)), (S['S24'] - .1, (0, 0, 0))]); eye(T_SEN, 'merem'); eye(T_SEN + .6, 'senang')
# S24-S25
cut(S['S24'], 'pinggang', (OX - .3, -2.6), 0, 0); eye(S['S24'], 'buka'); go(T('S24', 'ada'), 'sorak', .24); eye(T('S24', 'ada'), 'senang'); 
cut(S['S25'], 'dorong', (-1.30, 6.9), 78, .012); eye(S['S25'], 'merem'); key(J['root'], 'location', S['S25'], (-1.28, 6.88, .012), ip='LINEAR'); key(J['root'], 'location', S['S26'] - F1, (-.18, 6.88, .012), ip='CONSTANT'); t = S['S25'] + .2; k = 0
while t < S['S26'] - .05: raw(t, 'dorongC' if k % 2 == 0 else 'dorong'); _lp[0] = 'dorongC' if k % 2 == 0 else 'dorong'; t += .24; k += 1
eye(T('S25', 'nggak'), 'buka'); mouth(E['S25'], S['S26'], 'o')
# S26-S27
cut(S['S26'], 'dadah1', (.28, .60), 0, .018); eye(S['S26'], 'senang'); dadah(S['S26'] + .28, S['S27'] - .15); cut2(S['S26'], 'sorak', (-1.35, .95), 0); muka2(S['S26'], 'senang', 'lebar')
cut(S['S27'], 'saji', (-.28, .60), 0, .018); eye(S['S27'], 'buka'); eye(T('S27', 'full'), 'senang'); cut2(S['S27'], 'diri', J2SEM, 0); go(T('S27', 'full') + .2, 'jelasin', .24); go(T('S27', 'tulis') - .05, 'dadah1', .22); dadah(T('S27', 'tulis') + .3, DUR)
for m_ in bpy.data.materials:
    if m_.name.startswith('rambut'): bsdf_of(m_).inputs['Roughness'].default_value = .62; bsdf_of(m_).inputs['Coat Weight'].default_value = 0
exec(compile(open(HERE + '/mouth_kit.py', encoding='utf8').read(), 'mouth_kit.py', 'exec'))
# ================================================================ cahaya
exec(compile(open(HERE + '/stage_kit.py', encoding='utf8').read(), 'stage_kit.py', 'exec'))
for n_ in STAGE: STAGE[n_]['gr'] = (.40, .34, .24)
STAGE['teduh'] = dict(STAGE['siang'], se=2.9, az=28, el=30, bg=.62, fe=42); STAGE['texas'] = dict(STAGE['terik'], hor=(1.0, .84, .62), se=3.6, az=38, el=42, gr=(.6, .45, .28)); STAGE['cek'] = dict(STAGE['siang'], se=2.4, az=24, el=30, bg=.60, fe=30)
for t, n in ((0, 'siang'), (S['S04'], 'terik'), (S['S06'], 'siang'), (S['S10'], 'teduh'), (S['S16'], 'cek'), (S['S18'], 'emas'), (S['S19'], 'teduh'), (S['S20'], 'cek'), (S['S23'], 'teduh'), (S['S24'], 'texas'), (S['S25'], 'senja'), (S['S26'], 'emas'), (S['S27'], 'emas')): stage(t, n)
stage(S['S25'], 'senja', se=2.6, bg=.80, fe=34, az=50, el=16); stage(S['S26'], 'emas', az=34, el=30); stage(S['S27'], 'emas', az=30, el=28, fe=60); stage(S['S18'], 'emas', se=2.2, bg=.45, fe=20, az=30, el=30)
_st.sort(key=lambda x: x[0]); _u = {}
for x in _st: _u[round(x[0], 3)] = x
_st[:] = list(_u.values()); apply_stage()
sun_d.angle = R(4)
# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; t0 = max(t0, 0); cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
cam_d.lens = 32; cam_d.clip_start = .03
a = T('S01', 'pinggir') - .05; b = T('S01', 'kamu', 2) - .08
SH(0, a, (.30, -2.05, 1.05), (.16, 1.0, .84), (.24, -1.80, 1.03), (.14, 1.0, .84), 5.6)
SH(a, b, (1.9, -3.4, 1.7), (-.15, 1.6, .85), (1.6, -3.1, 1.6), (-.15, 1.6, .85), 11)
SH(b, S['S02'], (-.95, -1.35, 1.0), (.02, 1.0, .95), (-.85, -1.15, 1.0), (.02, 1.0, .95), 5.6)
a = T('S02', 'botolnya') - .06
SH(S['S02'], a, (.95, -.62, .95), (.60, 1.0, .68), (.88, -.45, .93), (.60, 1.0, .68), 5.6); SH(a, S['S03'], (.10, -1.55, 1.05), (.12, 1.0, .88), (.10, -1.35, 1.05), (.12, 1.0, .88), 5.6)
a = T('S03', 'segede') - .06
SH(S['S03'], a, (.0, -5.6, 1.2), (.10, 1.8, 1.55), (.0, -5.3, 1.2), (.10, 1.8, 1.45)); SH(a, S['S04'], (-1.9, -1.9, .75), (-.10, 1.8, 1.25), (-1.7, -1.6, .72), (-.10, 1.8, 1.28), 8)
a = T('S04', 'dan') - .05
SH(S['S04'], T_NGU - .02, (-.95, -1.25, 1.05), (-.50, 1.2, 1.22), (-.90, -1.05, 1.05), (-.50, 1.2, 1.25), 5.6); SH(T_NGU - .02, a, (.9, -3.0, 1.9), (-.10, 2.4, 2.45), (.8, -2.7, 2.0), (-.10, 2.4, 2.55), 8); SH(a, S['S05'], (.35, -4.5, 1.25), (-.10, 1.9, 1.85), (.30, -3.9, 1.25), (-.10, 1.9, 1.85), 11)
SH(S['S05'], T_NGR - .02, (0, -3.4, 1.15), (.10, 1.3, 1.45), (0, -3.1, 1.15), (.10, 1.3, 1.45), 8); SH(T_NGR - .02, S['S06'], (.10, -.95, 1.12), (0, .7, 1.04), (.08, -.80, 1.12), (0, .7, 1.04), 4)
SH(S['S06'], T_GAL, (.5, -2.6, 1.15), (.1, .5, .62), (.45, -2.4, 1.1), (.1, .5, .60), 8); SH(T_GAL, T_TKN, (0, -9.2, .9), (0, .4, -1.15), (0, -8.8, .7), (0, .4, -1.35)); SH(T_TKN, T_NMT, (.2, -10.2, .8), (-.15, .3, -.85), (.15, -9.4, .4), (-.10, .3, -1.05)); SH(T_NMT, S['S07'], (.0, -8.0, .3), (0, .3, -1.05), (0, -7.5, .1), (0, .3, -1.10))
SH(S['S07'], T_KKI, (.9, -1.75, 1.15), (.0, .8, .80), (.8, -1.55, 1.10), (.0, .8, .78), 5.6); SH(T_KKI, T_ADA7, (.35, -2.2, .55), (.30, .5, .40), (.35, -4.6, -.6), (.15, .4, -.95), None); SH(T_ADA7, S['S08'], (0, -7.2, .1), (0, .3, -1.05), (0, -7.7, .3), (0, .3, -.98))
SH(S['S08'], T_MOT, (-1.1, -3.7, -1.2), (.0, .2, -1.85), (-.9, -3.4, -1.25), (.0, .2, -1.85)); SH(T_MOT, S['S09'], (-.1, -2.3, 1.0), (-.18, .9, .70), (-.1, -2.1, 1.0), (-.18, .9, .70), 5.6)
SH(S['S09'], T_PMP - .04, (.4, -7.6, .1), (.15, .3, -.98), (.45, -7.2, .0), (.2, .3, -.95)); SH(T_PMP - .04, S['S10'], (1.7, -4.3, .95), (.62, .5, .18), (1.6, -4.0, .9), (.62, .5, .22), 11)
SH(S['S10'], T_INI, (.35, -2.1, 1.25), (.15, .9, 1.02), (.30, -1.9, 1.22), (.12, .9, 1.02), 5.6); SH(T_INI, S['S11'], (-.12, -1.05, 1.10), (-.30, .6, 1.03), (-.13, -.92, 1.10), (-.30, .6, 1.03), 4)
SH(S['S11'], T_ALT, (.55, -1.45, 1.05), (.68, .75, .86), (.60, -1.2, 1.0), (.72, .75, .84), 5.6); SH(T_ALT, T_ANG, (.86, -.50, .66), (.95, .8, .50), (.88, -.36, .64), (.95, .8, .50), 5.6); SH(T_ANG, S['S12'], (.80, -.72, 1.26), (.80, .75, 1.08), (.82, -.58, 1.26), (.82, .75, 1.09), 5.6)
SH(S['S12'], T_NOL - .06, (.45, -1.30, 1.15), (.46, .7, 1.00), (.47, -1.1, 1.15), (.48, .7, 1.00), 5.6); SH(T_NOL - .06, S['S13'], (.93, -.46, 1.24), (.93, .75, 1.13), (.93, -.38, 1.24), (.93, .75, 1.13), 5.6)
a = T('S13', 'orang') - .06; SH(S['S13'], a, (.90, -.55, 1.25), (.85, .75, 1.12), (.88, -.42, 1.25), (.85, .75, 1.12), 5.6); SH(a, S['S14'], (.20, -1.8, 1.15), (.22, .8, .98), (.20, -1.6, 1.15), (.22, .8, .98), 5.6)
SH(S['S14'], T_TRA, (-.05, -1.75, 1.35), (-.28, .9, .92), (-.08, -1.55, 1.32), (-.28, .9, .94), 5.6); SH(T_TRA, S['S15'], (-.95, -1.55, 1.0), (-.28, .85, .92), (-.85, -1.4, 1.0), (-.28, .85, .92), 5.6)
a = T('S15', 'setengah') - .12; SH(S['S15'], a, (-.24, -.12, 1.22), (-.24, .85, 1.12), (-.24, .0, 1.20), (-.24, .85, 1.12), 5.6); SH(a, S['S16'], (.10, -.38, 1.25), (.06, .85, 1.08), (.10, -.28, 1.24), (.06, .85, 1.08), 5.6)
bx_, by_ = BX + .10, BY; SH(S['S16'], T_MTR, (BX + .55, -1.55, 1.1), (BX + .02, 1.2, .90), (BX + .45, -1.35, 1.1), (BX + .02, 1.2, .90), 5.6)
a = T_GLP; SH(T_MTR, a, (BX + .20, -.75, 1.10), (BX + .02, 1.1, .93), (BX + .16, -.60, 1.08), (BX + .02, 1.1, .92), 5.6); SH(a, S['S17'], (bx_ - .06, .10, .92), (bx_ - .01, by_, .83), (bx_ - .05, .18, .92), (bx_ - .01, by_, .83), 5.6)
a = T('S17', 'naik', 2) - .08; SH(S['S17'], a, (BX - .02, -.55, 1.12), (BX - .08, 1.1, .98), (BX - .02, -.38, 1.11), (BX - .06, 1.1, .97), 5.6); SH(a, T_LUB, (bx_ - .05, .16, .93), (bx_ - .02, by_, .84), (bx_ - .05, .26, .94), (bx_ - .02, by_, .85), 5.6); SH(T_LUB, S['S18'], (BX + .12, -.45, 1.02), (BX + .03, 1.1, .92), (BX + .12, -.30, 1.02), (BX + .03, 1.1, .93), 5.6)
SH(S['S18'], T_BKR - .02, (bx_ + .10, .02, .66), (bx_ + .01, by_, .58), (bx_ + .08, .14, .65), (bx_ + .01, by_, .57), 5.6); SH(T_BKR - .02, S['S19'], (BX + .1, -1.35, 1.05), (BX - .0, 1.2, .86), (BX + .1, -1.15, 1.05), (BX, 1.2, .86), 5.6)
SH(S['S19'], T_LBG, (.10, -1.35, 1.05), (-.05, .7, .90), (.12, -1.1, 1.02), (-.03, .7, .88), 5.6); SH(T_LBG, S['S20'], (.24, -.12, .64), (.285, .40, .585), (.27, -.03, .62), (.29, .40, .580), 4)
SH(S['S20'], T_NYD, (bx_ + .05, .12, .95), (bx_ - .02, by_, .855), (bx_ + .04, .24, .94), (bx_ - .02, by_, .85), 8); SH(T_NYD, S['S21'], (bx_ + .02, .46, .86), (bx_, by_, .825), (bx_ + .015, .52, .86), (bx_, by_, .825), 8); SH(S['S21'], T_CTK, (bx_ - .03, .50, .84), (bx_, by_, .815), (bx_ - .02, .57, .84), (bx_, by_, .812), 8)
SH(T_CTK, T_BRH, (bx_ - .20, .02, 1.02), (bx_ - .22, by_, .93), (bx_ - .20, .08, 1.02), (bx_ - .22, by_, .93), 8); SH(T_BRH, T_NZL, (BX + .10, -.75, 1.08), (BX - .08, 1.1, .95), (BX + .08, -.60, 1.08), (BX - .08, 1.1, .95), 5.6); SH(T_NZL, S['S23'], (BX - .75, -.55, 1.15), (BX - .10, 1.1, .97), (BX - .65, -.42, 1.13), (BX - .10, 1.1, .97), 5.6)
SH(S['S23'], T_SEN, (.05, -1.55, 1.12), (.04, .8, 1.03), (.06, -1.35, 1.12), (.06, .8, 1.04), 5.6); SH(T_SEN, S['S24'], (.18, -1.0, 1.18), (.12, .7, 1.12), (.17, -.86, 1.18), (.12, .7, 1.12), 5.6)
SH(S['S24'], T_SRT, (OX + .5, -6.4, 1.15), (OX - .1, 0, 1.45), (OX + .45, -6.0, 1.15), (OX - .1, 0, 1.45), 11); SH(T_SRT, S['S25'], (OX + 1.5, -13, 5.5), (OX, 6, 1.0), (OX + .5, -25, 23), (OX, 10.5, 0))
a = T('S25', 'nggak') - .06; SH(S['S25'], a, (.55, 2.9, 1.25), (-.45, 7.2, .92), (.45, 3.1, 1.22), (-.15, 7.2, .92), 8); SH(a, S['S26'], (1.9, 5.15, .95), (-.35, 6.95, .86), (2.1, 5.1, .95), (.05, 6.95, .86), 5.6)
SH(S['S26'], S['S27'], (.1, -9.2, 1.0), (.05, .8, .35), (.1, -10.4, 1.1), (.05, .8, .15)); SH(S['S27'], DUR + .1, (-.28, -2.45, 1.18), (-.28, .65, .98), (-.28, -2.25, 1.18), (-.28, .65, .98), 5.6)
dof_keys(FOC); open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'urut', CUTS == sorted(CUTS))
UTAMA = [o for o in bpy.data.objects if o.name.startswith(('LR_', 'NAT_', 'GD_'))]; _pas = {}
LAMPU = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.name.startswith('LGT_api')]
def lokasi(t):
    t += 1e-4; tx_ = S['S24'] <= t < S['S25']
    if _pas.get('t') != tx_:
        _pas['t'] = tx_
        for o in TXS: o.hide_render = not tx_
        for o in UTAMA: o.hide_render = tx_
    for o in LAMPU: o.hide_render = o.data.energy < .01
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '0.05'))
if __name__ == '__main__': render_main()
