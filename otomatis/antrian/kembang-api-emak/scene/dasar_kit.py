"""dasar_kit.py - fungsi umum (dari lift/scene/video.py)"""
if not os.path.exists(HERE + '/words.json'): os.environ.setdefault('WORDS_JSON', '../words.json')
os.environ.setdefault('WJ_VIEW', 'Standard'); os.environ.setdefault('WJ_WORLD', '0.6')
for _f in ('explainer_kit.py', 'scene_extras.py', 'wj_extras.py'): inc(_f, globals())
from mathutils import Matrix, Euler
R = math.radians
TK = {'sc': sc, 'fr': fr, 'FPS': FPS, 'HERE': HERE, 'FACE': HERE + '/face/', '__name__': 'toy'}; inc('toy_kit.py', TK)
NAT = os.environ.get('WJ_ASSETS', '/workspace/assets') + '/nature/glTF/'; _tpl = {}; inc('nat_kit.py', globals())
S = {f'S{i:02d}': T(f'S{i:02d}') for i in range(1, 1 + len({w[0] for w in WORDS}))}; E = {k: T(k, end=True) for k in S}; F1 = 1.0 / FPS; END = DUR + 1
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