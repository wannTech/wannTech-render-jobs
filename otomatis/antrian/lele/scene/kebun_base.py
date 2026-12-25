"""kebun_base.py - bagian yang dipakai ulang dari video buah naga: helper, bahan, langit siang-malam, alam, rumah, Wann + pose."""
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import FPS, OFFSET, WORDS, DUR
os.environ.setdefault('WJ_VIEW', 'Standard'); os.environ.setdefault('WJ_WORLD', '0.6')
for _f in ('explainer_kit.py', 'scene_extras.py', 'wj_extras.py'): exec(open(os.path.join(HERE, _f), encoding='utf8').read())
R = math.radians
TK = {'sc': sc, 'fr': fr, 'FPS': FPS, 'HERE': HERE, 'FACE': HERE + '/face/', '__name__': 'toy'}
exec(compile(open(os.path.join(HERE, 'toy_kit.py'), encoding='utf8').read(), 'toy_kit.py', 'exec'), TK)
NAT = os.environ.get('WJ_ASSETS', '/workspace/assets') + '/nature/glTF/'
from mathutils import Matrix
XJ, XG, XA = 300.0, 600.0, -300.0
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 24)}; E = {k: T(k, end=True) for k in S}
F1 = 1.0 / FPS
def onoff(o, t0, t1=None):
    s = tuple(o.scale); hidden_until(o, t0); key(o, 'scale', max(t0, 0), s, ip='CONSTANT')
    if t1 is not None: key(o, 'scale', t1, Z, ip='CONSTANT')
def spans(o, sp):
    s = tuple(o.scale)
    if sp[0][0] > 0.02: key(o, 'scale', 0.0, Z, ip='CONSTANT')
    for a, b in sp: key(o, 'scale', max(a, 0), s, ip='CONSTANT'); key(o, 'scale', b, Z, ip='CONSTANT')
def keyd(d, path, pts, ip='SINE'):
    for t, v in pts: key(d, path, t, v, ip=ip)
def kin(sock, pts, ip='LINEAR'):
    nt_ = sock.id_data
    for t, v in pts: key_input(sock, t, v)
    for fc in fcurves_of(nt_):
        for kp in fc.keyframe_points: kp.interpolation = ip if ip else kp.interpolation
def puffs(prefix, t0, origin, m, n=9, rise=0.35, life=0.9, r=0.06, spread=0.35, seed=3):
    random.seed(seed)
    if m is M_dust: n = int(n * 1.8); r *= .8
    for i in range(n):
        a = 2 * math.pi * i / n + random.uniform(-.3, .3); o = Vector(origin)
        d = sphere(f'{prefix}{i}', tuple(o), r, m, seg=12); d.visible_shadow = False
        e_ = o + Vector((math.cos(a) * spread, math.sin(a) * spread, rise * random.uniform(.4, 1)))
        key(d, 'location', t0, tuple(o), ip='SINE', ease='EASE_OUT'); key(d, 'location', t0 + life, tuple(e_), ip='LINEAR')
        key(d, 'scale', 0.0, Z, ip='CONSTANT'); key(d, 'scale', t0, (.5, .5, .5), ip='SINE', ease='EASE_OUT'); key(d, 'scale', t0 + life * .45, (1.7, 1.7, 1.7), ip='SINE'); key(d, 'scale', t0 + life, Z, ip='CONSTANT')
# ================================================================ bahan
M_grs = tex_mat('kebun_rumput', (0.34, 0.52, 0.13), (0.20, 0.38, 0.07), 0.95, 1.6, 0.25)
M_bed = tex_mat('bedeng', (0.36, 0.22, 0.12), (0.22, 0.13, 0.07), 0.95, 5.0, 0.6)
M_stem = tex_mat('batang_naga', (0.20, 0.50, 0.13), (0.11, 0.36, 0.08), 0.42, 7.0, 0.12, spec=0.45)
M_stemB = tex_mat('batang_naga_jauh', (0.17, 0.43, 0.12), (0.10, 0.31, 0.08), 0.6, 3.0, 0.05)
M_root = new_mat('akar_naga', (0.80, 0.62, 0.36), 0.7)
M_kayu = tex_mat('tiang_kayu', (0.50, 0.33, 0.18), (0.34, 0.21, 0.11), 0.8, 9.0, 0.3, 'wave')
M_retak = new_mat('serat_patah', (0.88, 0.70, 0.44), 0.8)
M_beton = tex_mat('tiang_beton', (0.66, 0.65, 0.62), (0.50, 0.49, 0.47), 0.9, 14.0, 0.25)
M_besi = tex_mat('besi_ring', (0.30, 0.20, 0.16), (0.20, 0.13, 0.11), 0.45, 18.0, 0.15, metal=0.6)
M_dust = new_mat('debu', (0.50, 0.36, 0.24), 1.0, alpha=0.38)
M_pet = new_mat('kelopak', (0.98, 0.97, 0.90), 0.5, emit=0.05); M_sep = new_mat('kelopak_luar', (0.72, 0.80, 0.36), 0.55)
M_pist = new_mat('putik', (1.0, 0.78, 0.12), 0.5, emit=0.25)
M_kulit = new_mat('kulit_buah', (0.86, 0.06, 0.25), 0.4, spec=0.5); M_sisik = new_mat('sisik_buah', (0.55, 0.72, 0.20), 0.5)
M_kulitR = new_mat('kulit_buah_matang', (0.86, 0.06, 0.25), 0.4, spec=0.5); M_sisikR = new_mat('sisik_matang', (0.62, 0.70, 0.22), 0.5)
M_daging = new_mat('daging_buah', (0.86, 0.83, 0.83), 0.4, spec=0.5); M_biji = new_mat('biji', (0.03, 0.03, 0.04), 0.3)
M_kuas = new_mat('kuas_bulu', (0.95, 0.88, 0.70), 0.8); M_kuasG = new_mat('kuas_gagang', (0.85, 0.20, 0.15), 0.4)
M_capil = tex_mat('caping', (0.86, 0.71, 0.42), (0.68, 0.52, 0.27), 0.75, 26.0, 0.25, 'wave')
M_boot = new_mat('bot', (0.10, 0.32, 0.20), 0.35, spec=0.5)
M_bulb = new_mat('bohlam', (1.0, 0.80, 0.42), 0.3, emit=0.0); M_kabel = new_mat('kabel', (0.05, 0.05, 0.06), 0.6)
M_cahG = new_mat('ring_siang', (1.0, 0.76, 0.10), 0.5, emit=0.9); M_malG = new_mat('ring_malam', (0.05, 0.08, 0.30), 0.5, emit=0.5)
M_moon = new_mat('bulan', (0.95, 0.95, 0.85), 0.8, emit=2.2); M_star = new_mat('bintang', (1, 1, 1), 0.8, emit=2.5)
M_putih = new_mat('dinding_putih', (0.93, 0.88, 0.77), 0.85); M_gen = tex_mat('genteng_kebun', (0.70, 0.24, 0.14), (0.52, 0.16, 0.10), 0.7, 7.0, 0.35, 'brick')
M_blade = new_mat('pisau', (0.85, 0.86, 0.88), 0.2, spec=0.8)
M_kain = [new_mat('kain%d' % i, c, 0.85) for i, c in enumerate([(0.90, 0.35, 0.30), (0.95, 0.93, 0.88), (0.25, 0.55, 0.75)])]
# ================================================================ langit, matahari, siang-malam
STAGE = {
 'siang': dict(top=(0.10, 0.36, 0.86), hor=(0.72, 0.86, 0.98), aw=(1, 1, 1), gr=(0.30, 0.45, 0.14), bg=0.62, sc_=(1.0, 0.92, 0.78), se=3.5, az=36, el=46, fe=55, fc=(0.85, 0.92, 1.0)),
 'terik': dict(top=(0.12, 0.40, 0.86), hor=(0.95, 0.90, 0.74), aw=(1, 1, 1), gr=(0.42, 0.45, 0.18), bg=0.62, sc_=(1.0, 0.88, 0.66), se=3.8, az=20, el=58, fe=50, fc=(1.0, 0.95, 0.85)),
 'pagi': dict(top=(0.22, 0.42, 0.80), hor=(1.0, 0.80, 0.62), aw=(1, .88, .78), gr=(0.30, 0.40, 0.16), bg=0.60, sc_=(1.0, 0.80, 0.56), se=3.0, az=-48, el=22, fe=45, fc=(0.90, 0.90, 1.0)),
 'malam': dict(top=(0.010, 0.022, 0.09), hor=(0.035, 0.075, 0.20), aw=(0.05, 0.08, 0.17), gr=(0.01, 0.025, 0.03), bg=0.85, sc_=(0.55, 0.70, 1.0), se=1.25, az=-34, el=44, fe=20, fc=(0.55, 0.70, 1.0)),
 'senja': dict(top=(0.10, 0.12, 0.36), hor=(0.95, 0.40, 0.20), aw=(1.0, 0.48, 0.34), gr=(0.10, 0.10, 0.08), bg=0.62, sc_=(1.0, 0.52, 0.28), se=1.5, az=62, el=10, fe=18, fc=(0.75, 0.70, 1.0)),
 'emas': dict(top=(0.24, 0.40, 0.75), hor=(1.0, 0.70, 0.42), aw=(1.0, .82, .66), gr=(0.32, 0.34, 0.14), bg=0.62, sc_=(1.0, 0.70, 0.42), se=3.4, az=46, el=24, fe=50, fc=(0.95, 0.88, 0.95)),
}
fill_d = bpy.data.lights.new('LGT_fill', 'AREA'); fill_d.size = 4.0; fill = bpy.data.objects.new('LGT_fill', fill_d); col.objects.link(fill)
fill.parent = cam; fill.location = (-1.6, 1.2, 0.6); fill.rotation_euler = (R(-14), R(-22), 0)
sun_d.angle = R(3)
def sdir(az, el):
    a, e = R(az), R(el); return Vector((-math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e))).to_track_quat('-Z', 'Y').to_euler()
NIGHTS = []; _st = []
def stage(t, name, ip='CONSTANT', **kw): _st.append((t, dict(STAGE[name], **kw), ip, name))
def apply_stage():
    _st.sort(key=lambda x: x[0]); socks = (sky.color_ramp.elements[0], sky.color_ramp.elements[1])
    wnt = sc.world.node_tree; prev = None
    for t, d, ip, nm in _st:
        kv = [(socks[0], 'color', (*d['hor'], 1)), (socks[1], 'color', (*d['top'], 1)), (mixc.inputs[7], 'default_value', (*d['aw'], 1)), (mixg.inputs[7], 'default_value', (*d['gr'], 1)), (bg.inputs['Strength'], 'default_value', d['bg'])]
        for o_, p_, v_ in kv: setattr(o_, p_, v_); o_.keyframe_insert(p_, frame=fr(t))
        q = sdir(d['az'], d['el'])
        if prev: q.make_compatible(prev)
        prev = q
        key(sun_d, 'color', t, d['sc_'], ip=ip); key(sun_d, 'energy', t, d['se'], ip=ip); key(sun, 'rotation_euler', t, q, ip=ip); key(fill_d, 'energy', t, d['fe'], ip=ip); key(fill_d, 'color', t, d['fc'], ip=ip)
    for fc in fcurves_of(wnt):
        for kp in fc.keyframe_points:
            for t, d, ip, nm in _st:
                if abs(kp.co.x - fr(t)) < 1e-3: kp.interpolation = ip
    for (t, d, ip, nm), nx in zip(_st, _st[1:] + [(DUR + 1, None, None, None)]):
        if nm == 'malam': NIGHTS.append((t, nx[0]))

# ================================================================ alam (Quaternius, CC0) dengan cadangan sederhana
_tpl = {}
def nat(f, loc, rot=0.0, s=1.0, tilt=0.0):
    if f not in _tpl:
        if os.path.exists(NAT + f + '.gltf'):
            before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=NAT + f + '.gltf'); new = [o for o in bpy.data.objects if o not in before]; bpy.context.view_layer.update()
            _tpl[f] = [(o.data, o.matrix_world.copy()) for o in new if o.type == 'MESH']
            for o in new: bpy.data.objects.remove(o)
        else:
            h, r_ = (3.2, 1.6) if 'Tree' in f else (0.5, 0.6) if 'Bush' in f else (.12, .3) if 'Rock' in f else (.12, .10)
            me = bpy.data.meshes.new('cad_' + f); bm = bmesh.new()
            for i in range(5): bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r_ * .6, matrix=Matrix.Translation((r_ * .5 * math.cos(i * 1.3), r_ * .5 * math.sin(i * 1.3), h + r_ * .3 * math.sin(i * 2))))
            if 'Tree' in f: bmesh.ops.create_cone(bm, segments=8, radius1=.2, radius2=.14, depth=h, matrix=Matrix.Translation((0, 0, h / 2)))
            bm.to_mesh(me); bm.free(); me.materials.append(M_leafg); _tpl[f] = [(me, Matrix.Identity(4))]
    M_ = Matrix.Translation(loc) @ Matrix.Rotation(rot, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Scale(s, 4); out = []
    for me, mw in _tpl[f]: o = bpy.data.objects.new('NAT_' + f, me); col.objects.link(o); o.matrix_world = M_ @ mw; out.append(o)
    return out
def bed(name, x, y0, y1, w=0.52, h=0.07, seed=1):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); random.seed(seed); n = int((y1 - y0) / .12); prev = None
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n; e_ = .05 * math.sin(i * .7 + seed) + .04 * math.sin(i * .31); ring = []
        for j in range(11):
            v = j / 5 - 1; ring.append(bm.verts.new((x + (w + e_) * v, y, -.01 + h * (1 - abs(v) ** 3) + random.uniform(-.009, .009))))
        if prev:
            for j in range(10): bm.faces.new((prev[j], prev[j + 1], ring[j + 1], ring[j])).smooth = True
        prev = ring
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), M_bed)
def rumah(x, y, w=6.4, d=4.0, h=2.5):
    rbox('ENV_rumah', (w, d, h), (x, y + d / 2, h / 2), M_putih, None, 0.05); prism_yz('ENV_atap', [(y - .7, h - .05), (y + d / 2, h + 1.5), (y + d + .7, h - .05), (y + d / 2, h + 1.32)], x - w / 2 - .5, x + w / 2 + .5, M_gen)
    rbox('ENV_pintu', (.95, .08, 1.9), (x, y - .02, .95), M_kayu); rbox('ENV_alas', (w + .3, .9, .14), (x, y - .4, .07), M_beton)
    for dx in (-2.0, 2.0):
        rbox('ENV_kusen', (1.15, .08, 1.05), (x + dx, y - .02, 1.45), M_kayu); rbox('ENV_kaca', (.98, .08, .88), (x + dx, y - .04, 1.45), M_glassD); rbox('ENV_palang', (.05, .09, .9), (x + dx, y - .05, 1.45), M_kayu)
    for dx in (-3.0, 3.0): cyl('ENV_tiangr', (x + dx, y - .62, 0), .05, h - .1, M_kayu, seg=10)
M_tbl2 = tex_mat('kayu_peti', (0.74, 0.55, 0.34), (0.60, 0.42, 0.24), 0.75, 8.0, 0.15, 'wave')
def lit(name, loc, e, t_on, spans_, shadow=False, color=(1.0, .62, .26), rad=.06):
    ld = bpy.data.lights.new(name, 'POINT'); ld.color = color; ld.shadow_soft_size = rad; ld.use_shadow = shadow; o = bpy.data.objects.new(name, ld); col.objects.link(o); o.location = loc; ld.energy = 0.0
    key(ld, 'energy', 0.0, 0.0, ip='CONSTANT')
    for a, b in spans_: key(ld, 'energy', a, e, ip='CONSTANT'); key(ld, 'energy', b, 0.0, ip='CONSTANT')
    return o
M_gng = tex_mat('gunung', (0.10, 0.15, 0.26), (0.07, 0.10, 0.20), 1.0, .02, .0)
def gunung(x, y, h, r, sd=1):
    me = bpy.data.meshes.new('gunung'); bm = bmesh.new(); random.seed(sd); seg = 40; prev = None; ph = [random.uniform(0, 6) for _ in range(4)]
    for i in range(12):
        u = i / 11; rr = r * (1 - u) ** 1.35 + r * .035; ring = [bm.verts.new((x + rr * (1 + .10 * math.sin(3 * a + ph[0]) + .06 * math.sin(7 * a + ph[1])) * math.cos(a), y + rr * math.sin(a), h * u + h * .03 * math.sin(5 * a + ph[2]) * u)) for a in [2 * math.pi * k / seg for k in range(seg)]]
        if prev:
            for k in range(seg): bm.faces.new((prev[k], prev[(k + 1) % seg], ring[(k + 1) % seg], ring[k])).smooth = True
        prev = ring
    bm.faces.new(prev); bm.to_mesh(me); bm.free(); link(bpy.data.objects.new('ENV_gunung', me), M_gng)
# ================================================================ WANN
J, FC_ = TK['make_wann'](); hd = J['head']; tpose = TK['POSES']; JN = TK['JN']
bpy.data.objects['W_txt'].visible_shadow = False
HAT = empty('W_caping', (0, .045, .135), hd); HAT.rotation_euler = (R(-15), 0, 0); cyl('W_cap_k', (0, 0, 0), .355, .235, M_capil, seg=40, r2=.012, parent=HAT, smooth=True); cyl('W_cap_t', (0, 0, -.008), .36, .016, M_capil, seg=40, parent=HAT, smooth=True)
for k in 'LR':
    cyl('W_bot' + k, (0, .0, -.0), .088, .15, M_boot, seg=20, r2=.094, parent=J['ft' + k], smooth=True)
    for n in ('W_shoe', 'W_sole'): bpy.data.objects[n + k].data.materials[0] = M_boot
SNT = empty('W_senter', (0, 0, .10), hd); 
tp_ = cyl('W_tali', (0, 0, 0), HR_ := .262, .035, M_kabel, seg=40, parent=SNT, smooth=True); tp_.scale = (1, .96, 1)
M_snt = new_mat('senter', (1, .97, .85), .3, emit=2.5); s_ = cyl('W_snt', (0, -.245, -.012), .040, .05, M_kabel, seg=18, parent=SNT); s_.rotation_euler = (R(90), 0, 0); s_ = cyl('W_sntk', (0, -.293, -.012), .034, .004, M_snt, seg=18, parent=SNT); s_.rotation_euler = (R(90), 0, 0)
sl = bpy.data.lights.new('LGT_senter', 'SPOT'); sl.color = (1, .95, .82); sl.spot_size = R(48); sl.spot_blend = .7; sl.shadow_soft_size = .03; sl.use_custom_distance = False; slo = bpy.data.objects.new('LGT_senter', sl); col.objects.link(slo); slo.parent = SNT; slo.location = (0, -.46, .04); slo.rotation_euler = (R(94), 0, 0)
POS = dict(tpose)
POS.update({
 'pinggang': dict(shL=(8, 38, 0), shR=(8, -38, 0), elL=(-10, -88, 0), elR=(-10, 88, 0), spine=(-4, 0, 0)),
 'potongA': dict(shR=(-95, -14, 0), elR=(-55, 0, 0), shL=(-48, 10, 0), elL=(-28, 0, 0), spine=(8, 0, 0)),
 'potongB': dict(shR=(-52, -6, 0), elR=(-22, 0, 0), shL=(-48, 10, 0), elL=(-28, 0, 0), spine=(14, 0, 0)),
 'tancepA': dict(shL=(-78, -14, 0), shR=(-78, 14, 0), elL=(-22, 0, 0), elR=(-22, 0, 0), spine=(14, 0, 0), hipL=(-62, 0, 0), hipR=(-62, 0, 0), knL=(88, 0, 0), knR=(88, 0, 0), pz=-.13),
 'tancepB': dict(shL=(-56, -14, 0), shR=(-56, 14, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(24, 0, 0), hipL=(-70, 0, 0), hipR=(-70, 0, 0), knL=(100, 0, 0), knR=(100, 0, 0), pz=-.16),
 'heran': dict(shL=(-24, 34, 0), shR=(-24, -34, 0), elL=(-70, -30, 0), elR=(-70, 30, 0), neck=(0, 9, 0)),
 'kaget': dict(shL=(-40, 118, 0), shR=(-40, -118, 0), elL=(-38, 0, 0), elR=(-38, 0, 0), spine=(-9, 0, 0), neck=(-6, 0, 0)),
 'dorongA': dict(shL=(-128, -10, 0), shR=(-128, 10, 0), elL=(-22, 0, 0), elR=(-22, 0, 0), spine=(-4, 0, 0)),
 'dorongB': dict(shL=(-74, -12, 0), shR=(-74, 12, 0), elL=(-22, 0, 0), elR=(-22, 0, 0), spine=(14, 0, 0), hipL=(-26, 0, 0), hipR=(-26, 0, 0), knL=(48, 0, 0), knR=(48, 0, 0), pz=-.045),
 'liatatas': dict(shL=(0, 14, 0), shR=(0, -14, 0), elL=(-14, 0, 0), elR=(-14, 0, 0), neck=(-14, 0, 0), spine=(-5, 0, 0)),
 'sorak': dict(shL=(-12, 158, 0), shR=(-12, -158, 0), elL=(-10, 0, 0), elR=(-10, 0, 0), spine=(-4, 0, 0)),
 'nunggu': dict(shL=(-52, -6, 0), elL=(-128, 0, 0), shR=(-38, -4, 0), elR=(-40, 0, 0), spine=(17, 0, 0), neck=(4, -13, 0), hipL=(-88, 0, 0), hipR=(-88, 0, 0), knL=(88, 0, 0), knR=(88, 0, 0), pz=-.155),
 'nungguB': dict(shL=(-52, -6, 0), elL=(-120, 0, 0), shR=(-24, -4, 0), elR=(-40, 0, 0), spine=(25, 0, 0), neck=(15, 12, 0), hipL=(-88, 0, 0), hipR=(-88, 0, 0), knL=(88, 0, 0), knR=(88, 0, 0), pz=-.155),
 'kuasA': dict(shR=(-86, -10, 0), elR=(-24, 0, 0), shL=(-14, 16, 0), elL=(-30, 0, 0), spine=(5, 0, 0)),
 'kuasB': dict(shR=(-96, 6, 0), elR=(-34, 0, 0), shL=(-14, 16, 0), elL=(-30, 0, 0), spine=(7, 0, 0)),
 'kuasUp': dict(shR=(-62, -46, 0), elR=(-88, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(-3, 0, 0)),
 'pamer': dict(shR=(-62, 14, 0), shL=(-62, -14, 0), elL=(-52, 0, 0), elR=(-52, 0, 0), spine=(-6, 0, 0)),
 'angkat': dict(shR=(-150, 12, 0), shL=(-150, -12, 0), elL=(-22, 0, 0), elR=(-22, 0, 0), spine=(-7, 0, 0)),
 'gantung': dict(shR=(-18, -152, 0), elR=(-8, 0, 0), shL=(-10, 24, 0), elL=(-20, 0, 0), spine=(-6, 0, 0), neck=(-10, 0, 0)),
})
_lp = [None]; _ll = [None]
def raw(t, p, ip='BEZIER'):
    P_ = POS[p] if isinstance(p, str) else p
    for j in JN: TK['key'](J[j], 'rotation_euler', t, tuple(R(v) for v in P_.get(j, (0, 0, 0))), ip)
    TK['key'](J['pelvis'], 'location', t, (0, 0, .47 + P_.get('pz', 0)), ip)
def go(t, p, d=.24):                                                  # gerak halus dari pose terakhir
    raw(t, _lp[0]); raw(t + d, p); _lp[0] = p
def cut(t, p, xy, head=0, z=0.0):                                     # pindah di potongan kamera
    if _lp[0] is not None: raw(t - F1, _lp[0], 'CONSTANT')
    raw(max(t, 0), p); _lp[0] = p; key(J['root'], 'location', max(t, 0), (xy[0], xy[1], z), ip='CONSTANT'); key(J['root'], 'rotation_euler', max(t, 0), (0, 0, R(head)), ip='CONSTANT')
def eye(t, n): TK['face_set'](FC_, 'mata', t, 'mata_' + n); EYES.append((t, n))
EYES = []; MUTE = []                                                   # MUTE: rentang mulut khusus
def mouth(t0, t1, n): MUTE.append((t0, t1, n))
def headk(pts, ip='BEZIER'):
    for t, r_ in pts: TK['key'](hd, 'rotation_euler', t, tuple(R(v) for v in r_), ip)
