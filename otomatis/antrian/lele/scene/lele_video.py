"""lele_video.py - wann.jelasin: ternak lele (Wann gaya mainan).
Set utama halaman belakang x=0, kolam dibelah x=XA, tenda pecel lele x=XT."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
exec(open(os.path.join(HERE, 'kebun_base.py'), encoding='utf8').read())
XT = 300.0; T_ = T; w_ = T_
M_drt = tex_mat('tanah_kebun', (0.40, 0.25, 0.14), (0.25, 0.15, 0.08), 0.95, 4.0, 0.6)
M_leA = tex_mat('lele_atas', (0.075, 0.082, 0.115), (0.035, 0.038, 0.058), 0.36, 9.0, 0.05, spec=0.6); M_leB = new_mat('lele_perut', (0.60, 0.56, 0.50), 0.4, spec=0.5); M_leS = new_mat('lele_sirip', (0.13, 0.10, 0.15), 0.45, spec=0.4)
M_mtP = new_mat('mata_putih', (0.96, 0.96, 0.93), 0.25, spec=0.6); M_hit = new_mat('hitam', (0.012, 0.012, 0.015), 0.15, spec=0.8); M_mul = new_mat('mulut_dalam', (0.25, 0.03, 0.04), 0.6)
M_gor = tex_mat('lele_goreng', (0.72, 0.36, 0.08), (0.42, 0.17, 0.03), 0.4, 9.0, 0.5, spec=0.6); M_gorB = tex_mat('lele_gorengB', (0.85, 0.52, 0.17), (0.62, 0.30, 0.06), 0.4, 9.0, 0.4, spec=0.6)
M_trp = tex_mat('terpal', (0.08, 0.30, 0.68), (0.06, 0.24, 0.58), 0.45, 6.0, 0.12); M_trpO = tex_mat('terpal_oranye', (0.93, 0.42, 0.08), (0.80, 0.33, 0.05), 0.45, 6.0, 0.12); M_kwt = new_mat('kawat', (0.55, 0.57, 0.60), 0.4, spec=0.6)
M_air = new_mat('air_kolam', (0.13, 0.50, 0.58), 0.10, spec=0.7, alpha=0.24); M_drop = new_mat('air_tetes', (0.50, 0.80, 1.0), 0.15, emit=0.25, spec=0.7)
M_airX = new_mat('air_belah', (0.16, 0.55, 0.70), 0.6, spec=0.0, alpha=0.10)
M_airB = new_mat('air_belakang', (0.22, 0.66, 0.80), 0.7, spec=0.0, alpha=0.90); M_airY = new_mat('air_atas', (0.16, 0.55, 0.70), 0.08, spec=0.8, alpha=0.50)
M_pel = new_mat('pelet', (0.50, 0.29, 0.12), 0.8); M_bsk = new_mat('pelet_busuk', (0.50, 0.29, 0.12), 0.8); M_bau = new_mat('bau', (0.45, 0.62, 0.10), 0.9, alpha=0.42, emit=0.1); M_gel = new_mat('gelembung', (0.80, 0.95, 1.0), 0.1, emit=0.15, spec=0.9, alpha=0.55)
M_emas = new_mat('ikan_mas', (0.95, 0.38, 0.05), 0.35, spec=0.6); M_emasS = new_mat('ikan_mas_sirip', (1.0, 0.62, 0.16), 0.4)
M_org = new_mat('organ', (0.95, 0.12, 0.14), 0.4, emit=0.55); M_orgD = new_mat('organ_dasar', (0.22, 0.03, 0.05), 0.6); M_kun = new_mat('kuning_sorot', (1.0, 0.80, 0.10), 0.5, emit=0.9)
M_hitE = new_mat('ember_hitam', (0.035, 0.035, 0.045), 0.35, spec=0.5); M_mrh = new_mat('merah', (0.82, 0.08, 0.07), 0.5); M_krem = new_mat('krem', (0.95, 0.90, 0.78), 0.7); M_nasi = new_mat('nasi', (0.95, 0.94, 0.89), 0.8); M_tmr = new_mat('daun_hijau', (0.22, 0.55, 0.12), 0.5)
M_batu = tex_mat('batu_cobek', (0.20, 0.20, 0.21), (0.12, 0.12, 0.13), 0.85, 20.0, 0.3); M_smM = tex_mat('sambal_mentah', (0.90, 0.14, 0.05), (0.72, 0.07, 0.03), 0.4, 30.0, 0.6, spec=0.6); M_smG = tex_mat('sambal_goreng', (0.46, 0.085, 0.025), (0.28, 0.04, 0.012), 0.35, 30.0, 0.6, spec=0.7)
M_tbj = tex_mat('papan_tulis', (0.07, 0.16, 0.12), (0.05, 0.12, 0.09), 0.8, 5.0, 0.05); M_kpr = new_mat('kapur', (0.95, 0.95, 0.92), 0.8, emit=0.15); M_kmk = new_mat('minyak', (0.85, 0.52, 0.08), 0.12, spec=0.8, alpha=0.9); M_wjn = new_mat('wajan', (0.05, 0.05, 0.055), 0.3, spec=0.7)

# ================================================================ lele (kepala ke +X, panjang 1)
def tbm(bm, pts, r0, r1, mi, seg=6):
    P = [Vector(p) for p in pts]; n = len(P); pr = None
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); ref = Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0)); u = d.cross(ref).normalized(); v = d.cross(u); r_ = r0 + (r1 - r0) * i / (n - 1)
        rg = [bm.verts.new(p + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r_) for k in range(seg)]
        if pr:
            for k in range(seg): f = bm.faces.new((pr[k], pr[(k + 1) % seg], rg[(k + 1) % seg], rg[k])); f.smooth = True; f.material_index = mi
        pr = rg
    bm.faces.new(pr).material_index = mi
def lele_mesh(name, phase=0.0, goreng=False, per=.62):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); seg = 20
    prof = [(0, .030, .014, -.006), (.012, .058, .026, -.005), (.04, .080, .040, -.002), (.09, .096, .053, 0), (.16, .100, .062, .002), (.24, .092, .070, .003), (.34, .078, .074, .002), (.46, .064, .068, 0), (.58, .050, .058, 0), (.70, .036, .047, 0), (.82, .023, .036, 0), (.93, .012, .028, 0)]
    prev = None
    for u, w, h, zc in prof:
        rg = [bm.verts.new((.5 - u, w * math.cos(2 * math.pi * k / seg), zc + h * math.sin(2 * math.pi * k / seg) * (1.0 if math.sin(2 * math.pi * k / seg) > 0 else 1.05))) for k in range(seg)]
        if prev:
            for k in range(seg): f = bm.faces.new((prev[k], prev[(k + 1) % seg], rg[(k + 1) % seg], rg[k])); f.smooth = True; f.material_index = 1 if math.sin(2 * math.pi * (k + .5) / seg) < -.45 else 0
        else: f = bm.faces.new(rg[::-1]); f.material_index = 0
        prev = rg
    bm.faces.new(prev).material_index = 0
    def sirip(top, bot, m=2):
        n = len(top); a = [bm.verts.new(p) for p in top]; b = [bm.verts.new(p) for p in bot]
        for i in range(n - 1): f = bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])); f.material_index = m; f.smooth = True
    U = [.30 + .06 * i for i in range(11)]; hh = lambda u: next(h0 + (h1 - h0) * (u - u0) / (u1 - u0) for (u0, _, h0, _), (u1, _, h1, _) in zip(prof, prof[1:]) if u0 <= u <= u1)
    sirip([(.5 - u, 0, hh(u) + .040 * min(1, (i + .6) / 2.2) + .004 * math.sin(i * 2.4)) for i, u in enumerate(U)], [(.5 - u, 0, hh(u) - .012) for u in U])
    U2 = U[3:]; sirip([(.5 - u, 0, -hh(u) - .034 * min(1, (i + .6) / 2) - .004 * math.sin(i * 2.4)) for i, u in enumerate(U2)], [(.5 - u, 0, -hh(u) + .012) for u in U2])
    c = bm.verts.new((-.41, 0, 0)); fan = [bm.verts.new((-.42 - .135 * math.cos(a), 0, .075 * math.sin(a) / math.sin(1.25))) for a in [-1.25 + .3125 * i for i in range(9)]]
    for a, b in zip(fan, fan[1:]): f = bm.faces.new((c, a, b)); f.material_index = 2; f.smooth = True
    for s in (-1, 1):
        a = [bm.verts.new(p) for p in ((.30, s * .085, -.03), (.25, s * .165, -.055), (.19, s * .160, -.052), (.22, s * .080, -.035))]; f = bm.faces.new(a if s > 0 else a[::-1]); f.material_index = 2; f.smooth = True
        if not goreng:
            for y0, z0, dx, dy, dz in ((.060, .010, .10, .155, .055), (.045, -.012, .14, .085, -.045), (.025, -.020, .09, .045, -.095)): tbm(bm, [(.478 + (.5 * dx) * q * (1 - .55 * q) * 2, s * (y0 + dy * q), z0 + dz * q - .03 * q * q) for q in [i / 7 for i in range(8)]], .0052, .0016, 2)
        for r_, x, y, z_, mi in ((.030, .385, .066, .034, 3), (.0185, .395, .083, .037, 4), (.0062, .404, .097, .045, 3)):
            b0 = len(bm.faces); bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=10, radius=r_, matrix=Matrix.Translation((x, s * y, z_))); bm.faces.ensure_lookup_table()
            for f in bm.faces[b0:]: f.material_index = mi; f.smooth = True
    tbm(bm, [(.440 + .050 * math.cos(a), .072 * math.sin(a), -.012 - .005 * math.cos(a)) for a in [-1.35 + .27 * i for i in range(11)]], .0042, .0042, 4)
    bm.normal_update(); bm.to_mesh(me); bm.free()
    for m in ((M_gor, M_gorB, M_gor, M_krem, M_hit) if goreng else (M_leA, M_leB, M_leS, M_mtP, M_hit)): me.materials.append(m)
    if goreng: return me
    o = bpy.data.objects.new(name + '_k', me); col.objects.link(o); o.shape_key_add(name='Basis')
    for nm, ph in (('A', 0.0), ('B', math.pi / 2)):
        kb = o.shape_key_add(name=nm); kb.slider_min = -1
        for d, v in zip(kb.data, me.vertices): u = .5 - v.co.x; am = .012 + .085 * max(0, u - .12) ** 1.4; d.co = v.co + Vector((0, am * math.sin(5.2 * u + ph), 0))
        for i in range(9): kb.value = (math.cos if nm == 'A' else lambda q: -math.sin(q))(2 * math.pi * i / 8 + phase); kb.keyframe_insert('value', frame=1 + per * FPS * i / 8)
    for fc in fcurves_of(me.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        fc.modifiers.new('CYCLES')
    col.objects.unlink(o); return me
ME_L = [lele_mesh(f'lele{i}', i * 2.1, per=.62 + .07 * i) for i in range(3)]; ME_G = lele_mesh('lele_goreng', goreng=True)
def inst(name, me, loc=(0, 0, 0), s=1.0, rz=0.0, parent=None): o = link(bpy.data.objects.new(name, me), None, parent); o.location = loc; o.scale = (s, s, s); o.rotation_euler = (0, 0, rz); return o
_nl = [0]
def lele(name, s=.36, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    g = empty(name, loc, parent); g.rotation_euler = tuple(R(v) for v in rot); _nl[0] += 1; inst(name + '_m', ME_L[_nl[0] % 3], (0, 0, 0), s, 0, g); return g
def mangap(g, s, pts):
    """mulut gelap di ujung kepala; pts = [(t, buka 0..1)]"""
    m = sphere(g.name + '_mul', (.470 * s, 0, -.012 * s), .055 * s, M_mul, sx=.55, seg=20, parent=g)
    for t, v in pts: key(m, 'scale', t, (max(v, .02),) * 3 if v else Z, ip='SINE')
    return m
def pindah(g, pts, ip='SINE'):
    for t, p, r_ in pts: key(g, 'location', t, tuple(p), ip=ip); key(g, 'rotation_euler', t, tuple(R(v) for v in r_), ip=ip)
def ciprat(t, o_, n=16, v=1.9, sp=.8, r=.022, seed=1, m=None, life=.62):
    random.seed(seed)
    for i in range(n):
        a = random.uniform(0, 6.28); vx, vy, vz = sp * random.uniform(.3, 1) * math.cos(a), sp * random.uniform(.3, 1) * math.sin(a), v * random.uniform(.55, 1); d = sphere('CPR', tuple(o_), r * random.uniform(.6, 1.3), m or M_drop, seg=8); d.visible_shadow = False
        for k in range(7): u = life * k / 6; key(d, 'location', t + u, (o_[0] + vx * u, o_[1] + vy * u, o_[2] + vz * u - 4.9 * u * u), ip='LINEAR')
        show(d, t, t + life)
def riak(t, x, y, z_, r1=.35, n=2, par=None):
    for k in range(n):
        o = cyl('RIAK', (x, y, z_), .10, .004, M_drop, seg=28, parent=par); o.visible_shadow = False; t0 = t + .16 * k; key(o, 'scale', 0, Z, ip='CONSTANT'); key(o, 'scale', t0, (.4, .4, 1), ip='SINE'); key(o, 'scale', t0 + .5, (r1 * 10, r1 * 10, .2), ip='SINE'); key(o, 'scale', t0 + .52, Z, ip='CONSTANT')

# ================================================================ SET UTAMA: halaman belakang
rumah(-2.9, 9.6); rumah(7.6, 12.5, 5.0)
for i in range(118): cyl('ENV_pagar', (-9 + i * .155, 7.8, 0), .045, 1.05 + .08 * math.sin(i * 1.7), M_bamboo, seg=8, smooth=True)
for z_ in (.3, .8): c_ = cyl('ENV_pagarh', (-9, 7.74, z_), .032, 18.3, M_bamboo, seg=8); c_.rotation_euler = (0, R(90), 0)
tube('ENV_jemur', [(1.6, 7.2, 1.75), (3.1, 7.2, 1.66), (4.6, 7.2, 1.75)], .01, M_kabel)
for x in (1.6, 4.6): cyl('ENV_jemurt', (x, 7.2, 0), .035, 1.78, M_bamboo, seg=8)
for i in range(4): rbox('ENV_kain', (.52, .02, .62), (2.0 + i * .68, 7.2, 1.38), M_kain[i % 3], None, .01)
for f, x, y, r_, s in (('CommonTree_1', -7.6, 9.2, 1.0, 1.0), ('CommonTree_3', 5.6, 10.0, .3, .95), ('CommonTree_5', -5.2, 15, 2.2, 1.25), ('CommonTree_2', 2.6, 16, .6, 1.35), ('CommonTree_4', 9.4, 9.2, 1.4, .9), ('CommonTree_5', -11, 14, .2, 1.3), ('CommonTree_1', 12, 17, .7, 1.4), ('CommonTree_3', -1.0, 18, 2.7, 1.4), ('CommonTree_2', -14, 8, 1.7, 1.1), ('CommonTree_4', 14, 10, 2.1, 1.1),
                       ('CommonTree_2', -4.6, 5.6, .4, .62), ('Bush_Common', -5.4, 7.3, 1.1, .6), ('Bush_Common_Flowers', .6, 7.3, .4, .55), ('Bush_Common', 5.4, 7.0, 2.3, .65), ('Bush_Common_Flowers', -6.4, 5.5, .8, .6), ('Bush_Common', 6.3, 4.0, 1.9, .6), ('Rock_Medium_2', 4.4, 1.2, .7, .4), ('Rock_Medium_2', -4.2, 2.6, 2.0, .3)): nat(f, (x, y, 0), r_, s)
P1 = Vector((.75, 1.05, 0)); P2 = Vector((-1.35, 1.75, 0)); PX = [Vector((2.95, 2.9, 0)), Vector((.55, 3.9, 0)), Vector((-3.5, 3.9, 0))]
def rumput(cx, n, x0, x1, y0, y1, bebas=(), z0=0):
    for i in range(n):
        x = random.uniform(x0, x1); y = random.uniform(y0, y1)
        if any((x - a) ** 2 + (y - b) ** 2 < c * c for a, b, c in bebas): continue
        dkt = y < .3; bg_ = not dkt and random.random() < .12
        nat(random.choice(('Flower_3_Group', 'Flower_4_Group')) if bg_ else random.choice(('Grass_Common_Short', 'Grass_Common_Short', 'Clover_1', 'Clover_2')), (cx + x, y, z0), random.uniform(0, 6.28), random.uniform(.13, .19) if bg_ or dkt else random.uniform(.18, .30))
random.seed(11); rumput(0, 330, -5.6, 5.6, -2.8, 7.2, [(p.x, p.y, 1.16) for p in [P1, P2] + PX] + [(.32, -.85, .4), (1.95, .25, .4)])
rbox('ENV_rak', (1.1, .4, .05), (-4.6, 7.0, .8), M_tbl2); [rbox('ENV_rakk', (.05, .05, .8), (-4.6 + dx, 7.0 + dy, .4), M_tbl2) for dx in (-.5, .5) for dy in (-.15, .15)]; ember('ENV_ember', (-4.85, 7.0, .83), M_mrh, .12, .2); ember('ENV_ember2', (-4.4, 7.0, .83), M_trp, .11, .18)

HX, HY, DLM = .92, .76, .72
def se(a, hx=1.0, hy=1.0, e=.62):
    c, q = math.cos(a), math.sin(a); return hx * math.copysign(abs(c) ** e, c), hy * math.copysign(abs(q) ** e, q)
M_drt2 = tex_mat('tanah_dalam', (0.33, 0.19, 0.10), (0.20, 0.11, 0.055), 0.95, 5.0, 0.8)
def tanah(name, lubang):
    """rumput selebar halaman, bolong di tiap kolam"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); PH = (1.02, .90); xs = sorted({-70, 70} | {round(p.x + d * PH[0], 4) for p in lubang for d in (-1, 1)}); ys = sorted({-12, 90} | {round(p.y + d * PH[1], 4) for p in lubang for d in (-1, 1)})
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if any(abs(cx - p.x) < PH[0] and abs(cy - p.y) < PH[1] for p in lubang): continue
            bm.faces.new([bm.verts.new((x, y, 0)) for x, y in ((xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1]))])
    ca = math.atan2(PH[1], PH[0]); A = sorted([2 * math.pi * k / 48 for k in range(48)] + [ca, math.pi - ca, math.pi + ca, 2 * math.pi - ca])
    for p in lubang:
        o_, i_ = [], []
        for a in A:
            c, q = math.cos(a), math.sin(a); k = min(PH[0] / max(abs(c), 1e-9), PH[1] / max(abs(q), 1e-9)); x, y = se(a, HX, HY); o_.append(bm.verts.new((p.x + k * c, p.y + k * q, 0))); i_.append(bm.verts.new((p.x + x, p.y + y, 0)))
        for k in range(len(A)): k2 = (k + 1) % len(A); bm.faces.new((o_[k], o_[k2], i_[k2], i_[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); [f.normal_flip() for f in bm.faces if f.normal.z < 0]; bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), M_grs)
def dinding(name, prof, m, parent, n=64, goyang=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); prev = None
    for dx, z_ in prof:
        rg = []
        for k in range(n): a = 2 * math.pi * k / n; x, y = se(a, HX + dx, HY + dx) if HY + dx > .05 else (0.02 * math.cos(a), .02 * math.sin(a)); w = 1 + goyang * math.sin(k * 2.6) + goyang * math.sin(k * 1.1); rg.append(bm.verts.new((x * w, y * w, z_)))
        if prev:
            for k in range(n): bm.faces.new((prev[k], prev[(k + 1) % n], rg[(k + 1) % n], rg[k])).smooth = True
        prev = rg
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, parent)
def kolam(name, c, r_=.86, h=DLM, m=None, t0=None, air=.60, isi=8, sz=(.34, .44), seed=1, tisi=None):
    """kolam galian: tanah dilubangi, dilapis terpal, pinggirnya ditindih bata. z lokal .72 = permukaan tanah"""
    g = empty(name, (c[0], c[1], -h + .012)); m = m or M_trp
    dinding(name + '_w', ((.115, h + .004), (.06, h + .012), (.0, h + .012), (-.025, h - .02), (-.07, h * .5), (-.11, .05), (-.16, .012), (-.9, .012)), m, g, goyang=.006); random.seed(seed + 90)
    for k in range(13):
        a = 2 * math.pi * (k + .3 * random.random()) / 13; x, y = se(a, HX + .075, HY + .075); o = rbox(name + '_bt', (.17, .085, .055), (0, 0, 0), M_btb, g, .01); o.location = (x, y, h + .035); o.rotation_euler = (0, 0, a + R(90) + random.uniform(-.25, .25))
    a_ = empty(name + '_airp', (0, 0, air), g); w_ = dinding(name + '_air', ((-.045, 0), (-.9, 0)), M_air, a_); w_.visible_shadow = False
    random.seed(seed); fs = []
    for i in range(isi):
        rr = r_ * (.30 + .48 * ((i * .618) % 1)); a0 = 2.4 * i; dr = 1 if i % 3 else -1; w = random.uniform(26, 46) * dr; p = empty(name + '_p', (0, 0, air - .045 - .05 * random.random()), g); f = lele(name + '_l', random.uniform(*sz), (rr, 0, 0), (0, 0, 90 * dr + random.uniform(-8, 8)), p); key(p, 'rotation_euler', 0, (0, 0, a0), ip='LINEAR'); key(p, 'rotation_euler', DUR, (0, 0, a0 + R(w * DUR)), ip='LINEAR'); fs.append(p)
        if tisi is not None: onoff(p, tisi + .07 * i)
    return g, a_, fs

# ================================================================ waktu penting
T_LMP = T_('S01', 'lempar'); T_K2 = T_('S01', 'kamu', 2); T_GD1 = T_('S02', 'makin'); T_EMB = T_('S02', 'embernya'); T_SMP = T_('S02', 'sempit'); T_KLM = T_('S03', 'kolam'); T_MRH = T_('S03', 'Murah'); T_MUT = T_('S03', 'muat')
T_KSH = T_('S04', 'kasih'); T_BSK = T_('S05', 'busuk'); T_KRH = T_('S06', 'keruh'); T_BAU = T_('S06', 'bau'); T_LL7 = T_('S07', 'Tapi'); T_ALT = T_('S08', 'alat'); T_NAI = T_('S09', 'naik'); T_UDR = T_('S09', 'udara'); T_TRN = T_('S09', 'turun')
T_MTI = T_('S10', 'mati'); T_BUG = T_('S11', 'buang'); T_ISI = T_('S11', 'terus'); T_HIT = T_('S12', 'Tapi'); T_BKR = T_('S13', 'berkurang'); T_TNY = T_('S14', 'Ternyata'); T_YGD = T_('S14', 'gede'); T_MKN = T_('S14', 'makan'); T_KCL = T_('S14', 'kecil'); T_KNB = T_('S15', 'Namanya')
T_PSH = T_('S16', 'pisahin'); T_G16 = T_('S16', 'Yang'); T_K16 = T_('S16', 'yang', 2); T_LCN = T_('S19', 'licin'); T_PLG = T_('S20', 'Plung'); T_LPS = T_('S20', 'Lepas'); T_TND = T_('S21', 'tenda'); T_DGR = T_('S21', 'Digoreng'); T_NAS = T_('S21', 'pakai'); T_TLS = T_('S23', 'Tulis')
# --- ember awal
EB = Vector((.32, -.85, 0)); GE = empty('EMBER1', tuple(EB)); cyl('EM_b', (0, 0, 0), .17, .32, M_hitE, seg=32, r2=.215, parent=GE, smooth=True); cyl('EM_r', (0, 0, .305), .228, .025, M_hitE, seg=32, parent=GE, smooth=True); ew = cyl('EM_a', (0, 0, .327), .200, .008, M_air, seg=32, parent=GE); ew.visible_shadow = False
tube('EM_g', [(-.22, 0, .30), (-.20, -.10, .17), (0, -.235, .11), (.20, -.10, .17), (.22, 0, .30)], .008, M_kwt, parent=GE); spans(GE, [(0, S['S03'])])
for i in range(16): t = T_GD1 + .16 * i; key(GE, 'rotation_euler', t, (R(2.2 * (-1) ** i), R(3.0 * (-1) ** (i // 2)), 0), ip='SINE')
key(GE, 'rotation_euler', 0, (0, 0, 0), ip='CONSTANT'); key(GE, 'rotation_euler', T_GD1 - .1, (0, 0, 0), ip='SINE')
T_LEP = T_LMP + .16; T_MSK = T_LEP + .62; LT = lele('LELE_T', .46); p0 = Vector((-.42, -1.18, .98)); p1 = EB + Vector((0, 0, .34))
for i in range(11): u = i / 10; q = p0 + (p1 - p0) * u + Vector((0, 0, 4 * .62 * u * (1 - u))); key(LT, 'location', T_LEP + .62 * u, tuple(q), ip='LINEAR'); key(LT, 'rotation_euler', T_LEP + .62 * u, (0, R(-70 + 150 * u), 0), ip='LINEAR')
spans(LT, [(T_LEP, T_MSK)]); ciprat(T_MSK, EB + Vector((0, 0, .34)), 20, 2.2, .7)
LE = lele('LELE_E', .42, tuple(EB + Vector((-.03, -.03, .10))), (0, -86, 0)); LE2 = lele('LELE_E2', .40, tuple(EB + Vector((.09, .06, .06))), (0, -87, 140)); spans(LE, [(T_MSK + .2, S['S03'])]); spans(LE2, [(T_GD1 + .25, S['S03'])])
for t, z_ in ((T_MSK + .2, -.12), (T_K2 - .1, -.10), (T_K2 + .18, .30), (T_K2 + .55, .26), (T_K2 + .9, .29), (S['S02'], .27), (T_GD1, .28), (T_EMB, .30), (T_SMP, .36), (S['S03'], .36)): key(LE, 'location', t, tuple(EB + Vector((-.03, -.03, z_))), ip='SINE')
key(LE2, 'location', T_GD1 + .25, tuple(EB + Vector((.055, .04, -.05))), ip='SINE'); key(LE2, 'location', T_GD1 + .55, tuple(EB + Vector((.055, .04, .33))), ip='SINE')
for g, b_ in ((bpy.data.objects['LELE_E_m'], .42), (bpy.data.objects['LELE_E2_m'], .40)):
    for t, s in ((0, 1), (T_GD1 - .05, 1), (T_GD1 + .18, 1.30), (T_GD1 + .30, 1.24), (T_('S02', 'gede'), 1.24), (T_('S02', 'gede') + .2, 1.62), (T_('S02', 'gede') + .34, 1.55), (T_SMP - .1, 1.55), (T_SMP + .15, 1.85), (T_SMP + .3, 1.78)): key(g, 'scale', t, (b_ * s,) * 3, ip='SINE')
ciprat(T_('S02', 'gede') + .1, EB + Vector((0, 0, .36)), 14, 1.6, .9, seed=5); ciprat(T_SMP, EB + Vector((0, 0, .36)), 18, 1.9, 1.0, seed=6)
# --- kolam di halaman
M_bsk2 = new_mat('besi_pacul', (.30, .31, .34), .55, spec=.4); M_btb = tex_mat('bata', (0.62, 0.25, 0.14), (0.46, 0.17, 0.09), 0.9, 14.0, 0.3)
T_TPL = T_('S03', 'terpal'); T_AIR = T_TPL + .42; S3 = S['S03']; S16 = S['S16'] - .001; S18 = S['S18'] - .001
for n_, l_, a_, b_ in (('TANAH0', [], 0, S3), ('TANAH1', [P1], S3, S16), ('TANAH2', [P1, P2], S16, S18), ('TANAH3', [P1, P2] + PX, S18, DUR + 1)): o_ = tanah(n_, l_); [key(o_, 'location', t_, (0, 0, z_), ip='CONSTANT') for t_, z_ in ((0, 0 if a_ == 0 else -60), (max(a_, .001), 0), (b_, -60))]
K1, A1, F1s = kolam('KOLAM1', P1, isi=12, sz=(.42, .54), seed=2, tisi=T_AIR + .45)
def pasang(K, c, t):                                                       # terpal digelar rata, lalu turun ke lubang
    top = .012; hidden_until(K, t - .16)
    for tt, f, w in ((t - .16, .03, 1.04), (t, .03, 1.04), (t + .26, 1.05, 1.0), (t + .38, 1.0, 1.0)): key(K, 'scale', tt, (w, w, f), ip='SINE'); key(K, 'location', tt, (c.x, c.y, top - DLM * f), ip='SINE')
pasang(K1, P1, T_TPL)
key(A1, 'location', 0, (0, 0, .03), ip='CONSTANT'); key(A1, 'location', T_AIR, (0, 0, .03), ip='SINE'); key(A1, 'location', T_AIR + .62, (0, 0, .60), ip='SINE'); puffs('FX_k1', T_TPL + .22, (P1.x, P1.y - .85, .05), M_dust, 10, .2, .7, .05, .9)
def lubang(name, c, pts):                                                  # dinding tanah, makin dalem tiap cangkulan
    g = empty(name, (c.x, c.y, 0)); dinding(name + '_t', ((.004, 0), (-.03, -.30), (-.04, -.76), (-.9, -.78)), M_drt, g, goyang=.012)
    for t, f in pts: key(g, 'scale', t, (1, 1, f), ip='SINE')
    return g
GLI = [S3 + .30 + .44 * k for k in range(4)]; GLI = [t for t in GLI if t < T_TPL - .22]
L1 = lubang('LUBANG1', P1, [(S3, .22)] + [q for k, t in enumerate(GLI) for q in ((t - .02, .22 + .78 * k / len(GLI)), (t + .14, .22 + .78 * (k + 1) / len(GLI)))]); hidden_until(L1, S3)
GD = empty('GUNDUK', (P1.x + 1.30, P1.y - .80, 0)); random.seed(8); [sphere('GD_t', (.20 * math.cos(i * 1.9) * (i > 0), .13 * math.sin(i * 1.9) * (i > 0), .02), (.24, .17, .16, .15, .18, .14)[i], M_drt, sz=.62, seg=18, parent=GD) for i in range(6)]
hidden_until(GD, S3)
for k, t in enumerate([S3] + GLI): f = .45 + .55 * k / len(GLI); key(GD, 'scale', t + (.16 if k else 0), (f,) * 3, ip='SINE')
for i, t in enumerate(GLI): puffs(f'FX_gl{i}', t, (P1.x - .35, P1.y - .55, .02), M_dust, 7, .22, .6, .045, .35); ciprat(t, (P1.x - .35, P1.y - .55, .02), 12, 2.3, 1.2, .030, 70 + i, m=M_drt, life=.55)
K2, A2, F2s = kolam('KOLAM2', P2, m=M_trpO, isi=14, sz=(.24, .30), seed=4, tisi=T_PSH + .30); pasang(K2, P2, T_PSH - .10); key(A2, 'location', 0, (0, 0, .03), ip='CONSTANT'); key(A2, 'location', T_PSH + .10, (0, 0, .03), ip='SINE'); key(A2, 'location', T_PSH + .55, (0, 0, .60), ip='SINE'); hidden_until(lubang('LUBANG2', P2, [(S16, 1)]), S16)
for i, p in enumerate(PX): g, *_ = kolam(f'KOLAM{i + 3}', p, m=(M_trp, M_trpO, M_trp)[i], isi=7, seed=9 + i); spans(g, [(S18, DUR + 1)])
def papan(name, body, x, y, w=.62, size=.15, sp=None, rz=0, h=1.02, m=M_krem, ink=None):
    g = empty(name, (x, y, 0)); g.rotation_euler = (0, 0, R(rz)); cyl(name + '_t', (0, .03, 0), .024, h, M_kayu, seg=10, parent=g); rbox(name + '_p', (w, .04, .27), (0, 0, h - .02), M_tbl2, g, .012); rbox(name + '_q', (w - .05, .01, .22), (0, -.022, h - .02), m, g, .004); text(name + '_x', body, (0, -.032, h - .025), size, ink or M_mrh, parent=g)
    if sp: spans(g, sp)
    return g
papan('PP_GEDE', 'GEDE', P1.x + .45, P1.y + .95, sp=[(S['S16'], S['S22'])], rz=-4, h=.60); papan('PP_KECIL', 'KECIL', P2.x - .30, P2.y + .95, sp=[(T_PSH, S['S22'])], rz=5, h=.60)

# ================================================================ XA: kolam dibelah
XAx = XA; RA, HA = .98, .80
ZT = HA - .012
def tanah_belah():
    n = 40; bw = [(XA + se(math.pi * k / n, RA + .012, (RA + .012) * .86)[0], se(math.pi * k / n, 1, (RA + .012) * .86)[1]) for k in range(n + 1)]; me = bpy.data.meshes.new('XA_rumput'); bm = bmesh.new()
    luar = [(XA + 60 * math.cos(math.pi * k / n), 60 * math.sin(math.pi * k / n)) for k in range(n + 1)]; a = [bm.verts.new((x, y, ZT)) for x, y in luar]; b = [bm.verts.new((x, y, ZT)) for x, y in bw]
    for k in range(n): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    bm.to_mesh(me); bm.free(); link(bpy.data.objects.new('XA_rumput', me), M_grs)
    for m, z0, z1, y_ in ((M_grs, ZT - .045, ZT + .004, -.014), (M_drt, ZT - .34, ZT - .045, 0), (M_drt2, -9, ZT - .34, .004)):
        for x0, x1 in ((XA - 60, XA - RA - .012), (XA + RA + .012, XA + 60)): box('XA_muka', x0, x1, y_, .05, z0, z1, m)
    box('XA_mukab', XA - RA - .012, XA + RA + .012, .004, .05, -9, .006, M_drt2); random.seed(31)
    for i in range(46):
        x = random.uniform(-2.3, 2.3); z = random.uniform(-1.7, ZT - .16)
        if abs(x) < RA + .12 and z > -.12: continue
        sphere('XA_batu', (XA + x, .02, z), random.uniform(.022, .062), M_btk if i % 3 else M_drt, sx=random.uniform(1.0, 1.6), sy=.7, sz=random.uniform(.7, 1.0), seg=12)
    for i in range(9): x = (-1.9, -1.55, -1.28, 1.25, 1.6, 1.95, -2.2, 2.25, 1.42)[i]; tube('XA_akar', [(XA + x + .035 * math.sin(k * 1.7 + i), -.012, ZT - .04 - .055 * k) for k in range(5)], .006, M_kayu)
M_btk = tex_mat('batu_tanah', (0.52, 0.48, 0.42), (0.36, 0.32, 0.27), 0.9, 8.0, 0.3); tanah_belah()
for i in range(90): cyl('XA_pagar', (XA - 7 + i * .155, 6.6, ZT), .045, 1.05 + .08 * math.sin(i * 1.7), M_bamboo, seg=8, smooth=True)
for i, (x, y, s) in enumerate(((-3.6, 8, .9), (3.4, 9, 1.0), (.6, 13, 1.3), (7, 12, 1.3), (-7.4, 12, 1.3), (-1.8, 15, 1.4))): nat(f'CommonTree_{1 + i % 5}', (XA + x, y, ZT), i * 1.0, s)
for i, (x, y) in enumerate(((-2.4, 5.6), (2.3, 5.8), (4.2, 5.2))): nat('Bush_Common', (XA + x, y, ZT), i, .6)
random.seed(23); rumput(XA, 110, -3.2, 3.2, .12, 5.8, ((0, .3, 1.35),), ZT)
def separuh(name, r_, z0, z1, m, parent=None, seg=40, tutup=False):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); a = [bm.verts.new((*se(math.pi * k / seg, r_, r_ * .86), z0)) for k in range(seg + 1)]
    if tutup: bm.faces.new(a)
    else:
        b = [bm.verts.new((*se(math.pi * k / seg, r_, r_ * .86), z1)) for k in range(seg + 1)]
        for k in range(seg): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k])).smooth = True
    bm.to_mesh(me); bm.free(); return link(bpy.data.objects.new(name, me), m, parent)
GX = empty('XA_kolam', (XA, 0, 0)); me = bpy.data.meshes.new('XA_flap'); bm = bmesh.new(); ra_ = [[bm.verts.new((*se(math.pi * k / 40, RA + d, RA * .86 + d), HA + z)) for k in range(41)] for d, z in ((0, .004), (.13, .0))]; [bm.faces.new((ra_[0][k], ra_[1][k], ra_[1][k + 1], ra_[0][k + 1])) for k in range(40)]; bm.to_mesh(me); bm.free(); link(bpy.data.objects.new('XA_flap', me), M_trp, GX); random.seed(5)
for k in range(9): a = math.pi * (k + .5) / 9; o = rbox('XA_bata', (.17, .085, .055), (0, 0, 0), M_btb, GX, .01); o.location = (*se(a, RA + .09, RA * .86 + .09), HA + .03); o.rotation_euler = (0, 0, a + R(90) + random.uniform(-.2, .2))
o = separuh('XA_dinding', RA, 0, HA, M_trp, GX); o.modifiers.new('s', 'SOLIDIFY').thickness = .022; separuh('XA_dasar', RA, .018, 0, M_trp, GX, tutup=True)
tube('XA_bibir', [(*se(math.pi * k / 24, RA * 1.01, RA * .87), HA) for k in range(25)], .024, M_trp, parent=GX); [box('XA_tepi', s * RA - .018, s * RA + .018, -.012, .02, 0, HA, M_krem, parent=GX) for s in (-1, 1)]; box('XA_tepib', -RA, RA, -.014, .02, 0, .022, M_krem, parent=GX)
WF = box('XA_airdepan', -RA + .02, RA - .02, .004, .010, .02, 1.02, M_airX, parent=GX); WT = separuh('XA_airatas', RA - .02, 0, 0, M_airY, GX, tutup=True); WB = separuh('XA_airblk', RA - .06, .02, 1.02, M_airB, GX); FL = separuh('XA_dasarair', RA - .05, .026, 0, M_airB, GX, tutup=True); FL.visible_shadow = False
for o in (WF, WT, WB): o.visible_shadow = False
def muka(pts):
    for t, z_ in pts: key(WF, 'scale', t, (1, 1, z_ - .02), ip='SINE'); key(WB, 'scale', t, (1, 1, z_ - .02), ip='SINE'); key(WT, 'location', t, (0, 0, z_), ip='SINE')
muka([(0, .66), (T_BUG - .05, .66), (T_ISI - .1, .36), (T_('S11', 'isi') - .1, .36), (T_('S11', 'baru') + .25, .66)])
JRN = ((.22, .66, .80), (.52, .54, .20), (.42, .36, .11), (.21, .185, .06))
def warna(pts):
    for m, k in ((M_airX, .10), (M_airY, .45), (M_airB, .92)):
        b = bsdf_of(m)
        for t, c, a in pts: b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Base Color'].keyframe_insert('default_value', frame=fr(t)); b.inputs['Alpha'].default_value = min(.95, k * a if m is not M_airB else k); b.inputs['Alpha'].keyframe_insert('default_value', frame=fr(t))
warna([(0, JRN[0], 1), (T_BSK, JRN[0], 1), (S['S06'], JRN[1], 1.3), (T_KRH + .5, JRN[2], 1.9), (S['S10'], JRN[2], 1.9), (T_('S10', 'kotor'), JRN[3], 2.4), (T_ISI, JRN[3], 2.2), (T_('S11', 'baru') + .3, JRN[0], 1), (S['S14'], (.17, .50, .68), 1), (DUR, (.17, .50, .68), 1)])
# penghuni: berenang bolak-balik
def renang(g, t0, t1, x0, x1, y, z0, z1, seed, v=.42):
    random.seed(seed); t = t0; x = random.uniform(x0, x1); d = 1 if random.random() < .5 else -1; hd_ = 0 if d > 0 else 180; ps = [(t, (x, y, random.uniform(z0, z1)), hd_)]
    while t < t1:
        nx = random.uniform(x1 - .25, x1) if d > 0 else random.uniform(x0, x0 + .25); dt = max(.7, abs(nx - x) / v); t += dt; ps.append((t, (nx, y + random.uniform(-.04, .04), random.uniform(z0, z1)), hd_)); d = -d; hd_ = hd_ - 180 if hd_ > 90 else hd_ - 180 if random.random() < 0 else (180 if hd_ == 0 else 0); t += .42; ps.append((t, (nx + .03 * d, y, ps[-1][1][2]), hd_)); x = nx
    for t, p, h in ps: key(g, 'location', t, tuple(p), ip='SINE'); key(g, 'rotation_euler', t, (0, 0, R(-h)), ip='SINE')
GA = [lele(f'XA_L{i}', (.50, .45, .52, .42, .47, .44)[i], parent=GX) for i in range(6)]
for i, g in enumerate(GA): renang(g, S['S04'], S['S10'], -.72, .72, (.16, .30, .42, .24, .56, .36)[i], (.12, .30, .22, .40, .34, .16)[i], (.24, .42, .36, .52, .48, .30)[i], i + 3); spans(g, [(S['S04'], S['S07']), (S['S09'], S['S10'])] if i > 0 else [(S['S04'], S['S07'])])
# pelet
random.seed(8); T_PL = S['S05'] - .02
for i in range(46):
    x, y = random.gauss(0, .30), random.uniform(.10, .55); x = max(-.8, min(.8, x)); d = sphere('XA_plt', (0, 0, 0), random.uniform(.013, .020), M_bsk, seg=10, parent=GX); t0 = T_PL + random.uniform(-.2, .75); zb = .035 + .035 * max(0, 1 - abs(x) / .35) * random.random()
    for t, p in ((t0, (x * .8, y, .95)), (t0 + .22, (x * .85, y, .66)), (t0 + .55, (x * .9 + .03, y, .45)), (t0 + 1.25, (x, y, zb))): key(d, 'location', t, p, ip='SINE' if t > t0 + .2 else 'LINEAR')
    show(d, max(0, t0), T_BUG + .4 + .02 * (i % 20))
b = bsdf_of(M_bsk).inputs['Base Color']
for t, c in ((T_BSK - .1, (.50, .29, .12)), (T_BSK + .6, (.24, .30, .06))): b.default_value = (*c, 1); b.keyframe_insert('default_value', frame=fr(t))
def gelembung(t0, t1, n, x0, x1, y, zb, zt, m=None, r0=.010, r1=.022, seed=1, v=.35, par=None):
    random.seed(seed)
    for i in range(n):
        x, yy = random.uniform(x0, x1), y + random.uniform(-.05, .1); d = sphere('GLB', (0, 0, 0), random.uniform(r0, r1), m or M_gel, seg=10, parent=par); d.visible_shadow = False; t = t0 + (t1 - t0) * i / n; L_ = (zt - zb) / v
        for k in range(6): u = k / 5; key(d, 'location', t + L_ * u, (x + .02 * math.sin(k * 2 + i), yy, zb + (zt - zb) * u), ip='LINEAR')
        show(d, t, t + L_)
gelembung(T_BSK, S['S07'] - 1.5, 26, -.45, .45, .2, .06, .64, M_bau, .012, .026, 4, .4, GX); gelembung(S['S06'], S['S07'] - .5, 22, -.7, .7, .4, .70, 1.45, M_bau, .035, .070, 5, .55, GX)
# S07: ikan mas nyerah, lele santai
IM = empty('XA_mas', (-.35, .16, .60), GX); sphere('IM_b', (0, 0, 0), .115, M_emas, sx=1.45, sy=.55, sz=1.0, seg=26, parent=IM); e_ = prism('IM_e', [(-.15, 0), (-.30, .10), (-.26, 0), (-.30, -.10)], -.008, .008, M_emasS, IM); prism('IM_s', [(.05, .10), (-.03, .165), (-.10, .08)], -.006, .006, M_emasS, IM)
sphere('IM_m', (.095, -.045, .028), .030, M_mtP, sy=.5, seg=16, parent=IM)
for a in (45, -45): rbox('IM_x', (.044, .006, .010), (.095, -.063, .028), M_hit, IM, .002).rotation_euler = (0, R(a), 0)
spans(IM, [(S['S07'], S['S08'])])
for t, z_, rz in ((S['S07'], .40, 0), (T_('S07', 'mungkin'), .46, 25), (T_('S07', 'nyerah') + .15, .625, 172), (T_LL7, .62, 184), (T_LL7 + .7, .63, 176), (S['S08'], .62, 184)): key(IM, 'location', t, (-.30, .16, z_), ip='SINE'); key(IM, 'rotation_euler', t, (0, R(rz), 0), ip='SINE')
LK = lele('XA_keren', .95, (0, 0, 0), parent=GX); spans(LK, [(S['S07'], S['S08'])]); pindah(LK, [(S['S07'], (1.55, .50, .26), (0, 0, 180)), (T_LL7 - .25, (1.35, .50, .26), (0, 0, 180)), (T_LL7 + .35, (.22, .42, .30), (0, 4, 236)), (T_('S07', 'santai') + .2, (.16, .40, .33), (0, -4, 242)), (S['S08'], (.13, .40, .31), (0, 0, 238))])
for s in (-1, 1): q = sphere('XA_kcm', (.455 * .95, s * .040, .060), .040, M_hit, sx=.22, sz=.72, seg=20, parent=LK)
tube('XA_kcg', [(.45 * .95, -.085, .070), (.462 * .95, 0, .072), (.45 * .95, .085, .070)], .006, M_hit, parent=LK)
# S08: alat napas tambahan
LO = lele('XA_organ', 1.35, (-.22, .20, .33), (0, 0, 14), GX); spans(LO, [(S['S08'], S['S09'])]); pindah(LO, [(S['S08'], (-.30, .22, .33), (0, 0, 8)), (S['S09'], (-.24, .22, .345), (0, 0, 16))])
OG = empty('OG', (.245 * 1.35, -.090 * 1.35, .012 * 1.35), LO); OG.rotation_euler = (0, 0, R(-6)); sphere('OG_d', (0, .012, 0), .090, M_orgD, sx=1.15, sy=.22, sz=.80, seg=30, parent=OG); ring = tube('OG_r', [(.106 * math.cos(a), -.008, .074 * math.sin(a)) for a in [2 * math.pi * i / 28 for i in range(29)]], .0075, M_kun, parent=OG)
random.seed(5); bm = bmesh.new()
for bx in (-.045, .035):
    for i in range(9): a = R(-10 + 25 * i); l1 = random.uniform(.030, .042); q = Vector((bx + l1 * math.cos(a), -.016, -.020 + l1 * math.sin(a) + .018)); tbm(bm, [(bx, -.012, -.045), (bx + (q.x - bx) * .4, -.016, (q.z - .045) * .5), tuple(q)], .0065, .0040, 0, 6); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.0095, matrix=Matrix.Translation(q))
me = bpy.data.meshes.new('coral'); bm.to_mesh(me); bm.free(); og = link(bpy.data.objects.new('OG_c', me), M_org, OG); hidden_until(OG, T_ALT - .25); key(OG, 'scale', T_ALT - .25, (.05,) * 3, ip='SINE'); key(OG, 'scale', T_ALT + .10, (1.12,) * 3, ip='SINE'); key(OG, 'scale', T_ALT + .24, (1,) * 3, ip='CONSTANT')
for i in range(12): key(og, 'scale', T_ALT + .24 + .22 * i, (1.07,) * 3 if i % 2 else (.96,) * 3, ip='SINE')
for k in range(4): tube('OG_i', [(.36 - .035 * k, -.120, .02), (.345 - .035 * k, -.128, -.02), (.355 - .035 * k, -.118, -.055)], .004, M_orgD, parent=LO)
# S09: naik ambil udara
LN = lele('XA_naik', .80, (0, 0, 0), parent=GX); spans(LN, [(S['S09'], S['S10'])]); mg = mangap(LN, .80, [(0, .15), (T_UDR - .35, .15), (T_UDR - .1, 1.0), (T_UDR + .22, 1.0), (T_UDR + .4, .15)])
pindah(LN, [(S['S09'], (-.35, .20, .20), (0, 0, 0)), (T_NAI - .1, (-.22, .20, .22), (0, -12, 0)), (T_('S09', 'ambil'), (.02, .20, .42), (0, -52, 0)), (T_UDR, (.05, .20, .47), (0, -58, 0)), (T_UDR + .3, (.06, .20, .455), (0, -54, 0)), (T_TRN + .1, (.16, .20, .42), (0, 8, 0)), (T_TRN + .55, (.34, .20, .24), (0, 22, 0)), (S['S10'], (.48, .20, .17), (0, 6, 0))])
riak(T_UDR - .1, .24, .22, .665, .22, 3, GX); ciprat(T_UDR - .08, (XA + .24, .22, .68), 9, 1.0, .4, .012, 9); gelembung(T_TRN, T_TRN + .8, 9, .30, .45, .16, .40, .64, None, .010, .020, 6, .4, GX)
# S10: lemes
GS = [lele(f'XA_S{i}', (.62, .46, .50, .44)[i], parent=GX) for i in range(4)]
for i, g in enumerate(GS):
    x, y, z_ = ((-.18, .14, .34), (.42, .26, .46), (-.52, .36, .22), (.30, .40, .18))[i]; spans(g, [(S['S10'], T_('S11', 'isi') - .05)]); d = 180 if i % 2 else 0
    pindah(g, [(S['S10'], (x, y, z_), (0, 0, d)), (T_('S10', 'kotor'), (x + .04, y, z_ + .03), (25, 6, d)), (T_MTI - .2, (x + .02, y, min(.56, z_ + .10)), (85, 8, d + 8)), (S['S11'], (x + .03, y, min(.58, z_ + .13)), (120, 4, d + 10)), (T_ISI, (x + .02, y, .16 + .05 * i), (70, 4, d)), (T_('S11', 'isi'), (x, y, .17 + .04 * i), (30, 0, d))])
# S11: pipa buang & selang isi
PB_ = tube('XA_pbuang', [(-.70, .30, .08), (-.74, .33, .55), (-.82, .36, .92), (-.98, .38, 1.02), (-1.16, .38, .98), (-1.28, .37, .88)], .036, M_krem, parent=GX); spans(PB_, [(S['S10'], S['S12'])]); M_brk = new_mat('air_kotor', (.27, .22, .06), .2, spec=.6)
flow('XA_buang', [(XA - 1.28, .37, .88), (XA - 1.36, .36, .80), (XA - 1.8, .34, .80), (XA - 2.6, .32, .80)], T_BUG - .1, T_ISI + .1, 1.7, .055, .036, M_brk); gn = cyl('XA_gnang', (XA - 1.95, .42, ZT + .002), .38, .008, M_brk, seg=30); hidden_until(gn, T_BUG); key(gn, 'scale', T_BUG, (.1, .1, 1), ip='SINE'); key(gn, 'scale', T_ISI, (1, .6, 1), ip='CONSTANT'); key(gn, 'scale', S['S12'], Z, ip='CONSTANT')
SL = tube('XA_selang', [(2.6, 1.6, .81), (1.7, 1.35, .82), (1.15, 1.05, .98), (.85, .75, 1.14), (.68, .55, 1.10), (.58, .46, .98)], .030, M_mrh, parent=GX); spans(SL, [(T_ISI - .1, S['S12'])])
flow('XA_isi', [(XA + .58, .46, .97), (XA + .53, .42, .86), (XA + .50, .40, .68), (XA + .49, .39, .40)], T_('S11', 'isi') - .25, S['S12'], 1.9, .045, .032, M_drop); 
for k in range(5): riak(T_('S11', 'isi') + .3 * k, .50, .40, .50 + .03 * k, .20, 1, GX)
gelembung(T_('S11', 'isi'), S['S12'], 16, .35, .62, .3, .20, .55, None, .010, .022, 12, .5, GX)
GH = [lele(f'XA_H{i}', (.52, .44, .47, .42, .38, .40, .36, .38)[i], parent=GX) for i in range(8)]                        # sehat (S11 akhir - S12)
for i, g in enumerate(GH): renang(g, T_('S11', 'isi') - .1, S['S14'], -.70, .70, (.14, .28, .40, .22, .54, .34, .18, .46)[i], (.14, .30, .20, .40, .32, .16, .46, .24)[i], (.26, .44, .36, .54, .46, .30, .56, .40)[i], i + 30, .52); spans(g, [(T_('S11', 'isi') - .05, S['S14'] if i < 5 else T_BKR - .15)])
PT = empty('XA_ptulis', (XA - 1.42, .28, ZT)); PT.rotation_euler = (0, 0, R(12)); [cyl('PT_k', (dx, .03, 0), .02, .95, M_kayu, seg=8, parent=PT) for dx in (-.20, .20)]; rbox('PT_f', (.60, .04, .50), (0, 0, .78), M_kayu, PT, .012); rbox('PT_b', (.53, .012, .43), (0, -.018, .78), M_tbj, PT, .004); text('PT_l', 'LELE', (0, -.028, .90), .11, M_kpr, parent=PT)
a_ = text('PT_a', '20', (0, -.028, .70), .19, M_kpr, parent=PT); spans(a_, [(0, T_BKR - .1)]); a_ = text('PT_c', '14', (0, -.028, .70), .19, M_mrh, parent=PT); spans(a_, [(T_BKR - .1, DUR)]); spans(PT, [(S['S12'], S['S16'])])
# S14-S15: yang gede makan yang kecil
BS = lele('XA_BOS', 1.18, (0, 0, 0), parent=GX); spans(BS, [(S['S14'], S['S16'])]); KC = lele('XA_KCL', .30, (0, 0, 0), parent=GX); KC2 = lele('XA_KCL2', .27, (0, 0, 0), parent=GX); T_CH = T_KCL - .02
mb = mangap(BS, 1.18, [(0, .12), (T_MKN - .05, .12), (T_MKN + .22, 1.25), (T_CH - .02, 1.35), (T_CH + .08, .10), (S['S15'], .10)])
pindah(BS, [(S['S14'], (-1.75, .52, .30), (0, 0, 0)), (T_TNY - .1, (-1.55, .50, .30), (0, 0, 0)), (T_YGD, (-.66, .34, .32), (0, 0, -6)), (T_MKN, (-.50, .30, .33), (0, -3, -4)), (T_CH, (-.12, .28, .36), (0, -6, -2)), (T_CH + .3, (-.06, .28, .35), (0, 2, 0)), (S['S15'] - F1, (-.05, .28, .34), (0, 0, -4)), (S['S15'], (-.02, .42, .33), (0, 0, -58)), (T_('S15', 'temennya'), (0, .42, .35), (0, -5, -66)), (T_KNB, (.02, .42, .33), (0, 2, -60)), (S['S16'], (.02, .42, .34), (0, -3, -66))])
pindah(KC, [(S['S14'], (.10, .22, .34), (0, 0, 180)), (T_TNY, (0, .22, .38), (0, 0, 180)), (T_YGD - .1, (.05, .24, .37), (0, 0, 180)), (T_YGD + .18, (.10, .25, .37), (0, 0, 0)), (T_MKN + .1, (.34, .27, .38), (0, 0, 0)), (T_CH, (.50, .28, .35), (0, 6, 0))]); spans(KC, [(S['S14'], T_CH)]); pindah(KC2, [(S['S14'], (.52, .40, .24), (0, 0, 180)), (T_YGD, (.42, .40, .25), (0, 0, 180)), (T_YGD + .3, (.50, .40, .24), (0, 0, 0)), (T_MKN + .4, (1.30, .45, .30), (0, 0, 0))]); spans(KC2, [(S['S14'], T_MKN + .4)])
gelembung(T_CH, T_CH + .5, 12, .38, .58, .20, .36, .64, None, .012, .028, 21, .45, GX); pr = sphere('XA_perut', (.05, 0, -.050), .115, M_leA, sx=1.75, sy=.78, sz=.62, seg=24, parent=BS); hidden_until(pr, T_CH); key(pr, 'scale', T_CH + .05, (.2,) * 3, ip='SINE'); key(pr, 'scale', T_CH + .4, (1.08,) * 3, ip='SINE'); key(pr, 'scale', T_CH + .55, (1,) * 3, ip='SINE')
gelembung(T_('S15', 'sendiri') + .1, T_('S15', 'sendiri') + .5, 5, .18, .24, .05, .42, .64, None, .016, .030, 22, .4, GX)

# ================================================================ XT: tenda pecel lele malam
box('XT_tanah', XT - 60, XT + 60, -14, 70, -.4, 0, tex_mat('aspal', (.13, .13, .15), (.08, .08, .10), .85, 9.0, .3)); box('XT_trotoar', XT - 30, XT + 30, 2.6, 4.2, 0, .13, M_beton); box('XT_tembok', XT - 30, XT + 30, 6.0, 6.3, 0, 2.4, M_putih)
prism_yz('XT_atap', [(-1.0, 2.16), (2.5, 2.62), (2.5, 2.66), (-1.0, 2.20)], XT - 2.2, XT + 2.2, M_trp); [cyl('XT_tiang', (XT + x, y, 0), .032, 2.2 + (.42 if y > 1 else 0), M_kwt, seg=10) for x in (-2.1, 2.1) for y in (-.95, 2.4)]
box('XT_spandB', XT - 2.2, XT + 2.2, 2.42, 2.45, .5, 2.55, M_trpO); box('XT_spand', XT - 2.15, XT + 2.15, -1.03, -1.01, 1.72, 2.17, M_krem); text('XT_tx', 'PECEL LELE', (XT, -1.045, 1.93), .36, M_mrh)
rbox('XT_meja', (2.5, .72, .05), (XT, .15, .72), M_tbl2, None, .012); box('XT_taplak', XT - 1.26, XT + 1.26, -.225, -.215, .28, .74, M_trpO); box('XT_taplakA', XT - 1.26, XT + 1.26, -.225, .52, .742, .752, M_trpO); [rbox('XT_kaki', (.06, .06, .7), (XT + x, y, .35), M_tbl2, None, .01) for x in (-1.15, 1.15) for y in (-.12, .42)]
KP = empty('XT_kompor', (XT + .72, .10, .752)); rbox('KP_b', (.50, .40, .09), (0, 0, .045), M_kwt, KP, .012); w = sphere('KP_w', (0, 0, .29), .24, M_wjn, sz=.62, seg=36, parent=KP); bm = bmesh.new(); bm.from_mesh(w.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .012], context='VERTS'); bm.to_mesh(w.data); bm.free(); w.modifiers.new('s', 'SOLIDIFY').thickness = .012
[cyl('KP_g', (s * .25, 0, .285), .022, .03, M_wjn, seg=12, parent=KP) for s in (-1, 1)]; cyl('KP_m', (0, 0, .245), .205, .006, M_kmk, seg=36, parent=KP); M_api = new_mat('api', (.15, .45, 1.0), .5, emit=3.0); [cyl('KP_a', (.09 * math.cos(a), .09 * math.sin(a), .09), .014, .05, M_api, seg=8, r2=.002, parent=KP) for a in [i * .785 for i in range(8)]]
for i, (x, y, r_) in enumerate(((-.03, -.06, 12), (.03, .06, -168))):
    g = empty('KP_l', (x, y, .262), KP); g.rotation_euler = (R(78), 0, R(r_)); inst('KP_lm', ME_G, (0, 0, 0), .34, 0, g); [key(g, 'location', S['S21'] + .18 * k, (x + .004 * (-1) ** k, y, .262 + .006 * (k % 2)), ip='SINE') for k in range(34)]
random.seed(4)
for i in range(60):
    a, r_ = random.uniform(0, 6.28), random.uniform(.03, .18); d = sphere('KP_gb', (r_ * math.cos(a), r_ * math.sin(a), .250), random.uniform(.006, .013), M_kmk, seg=8, parent=KP); t = S['S21'] + random.uniform(0, .4)
    while t < S['S22']: key(d, 'scale', t, (.2,) * 3, ip='SINE'); key(d, 'scale', t + .16, (1.2,) * 3, ip='SINE'); key(d, 'scale', t + .2, (.05,) * 3, ip='CONSTANT'); t += .3 + .2 * random.random()
M_uap = new_mat('uap', (.92, .92, .95), 1.0, alpha=.16)
def cobek(name, loc, m, s=1.0, sp=None):
    g = empty(name, loc); cyl(name + '_b', (0, 0, 0), .085, .055, M_batu, seg=30, r2=.125, parent=g, smooth=True); cyl(name + '_i', (0, 0, .050), .108, .008, m, seg=30, parent=g); sphere(name + '_s', (0, 0, .052), .088, m, sz=.32, seg=24, parent=g); c_ = capsule_mesh(name + '_u', .020, .17, M_batu, g); c_.location = (.075, .02, .115); c_.rotation_euler = (R(-15), R(50), 0); random.seed(3)
    for i in range(12): a, q = random.uniform(0, 6.28), random.uniform(.02, .07); sphere(name + '_c', (q * math.cos(a), q * math.sin(a), .078 - q * .25), .008, M_tmr if (m is M_smM and i % 2) else M_krem, sx=1.5, seg=8, parent=g)
    g.scale = (s,) * 3
    if sp: spans(g, sp)
    return g
PR = empty('XT_piring', (XT - .22, .02, .755)); cyl('PR_p', (0, 0, 0), .14, .022, M_krem, seg=40, r2=.215, parent=PR, smooth=True); s_ = sphere('PR_n', (-.075, .055, .022), .098, M_nasi, sz=.80, seg=28, parent=PR); random.seed(6)
for i in range(70): a, z_ = random.uniform(0, 6.28), random.uniform(0, .95); q = math.sqrt(1 - z_ * z_); o = sphere('PR_b', (-.075 + .097 * q * math.cos(a), .055 + .097 * q * math.sin(a), .022 + .078 * z_), .0075, M_nasi, sx=1.7, seg=8, parent=PR); o.rotation_euler = (random.random() * 3, random.random() * 3, a)
g = empty('PR_l', (.055, -.055, .062), PR); g.rotation_euler = (R(80), 0, R(24)); inst('PR_lm', ME_G, (0, 0, 0), .35, 0, g); [cyl('PR_t', (.115 + .018 * i, .095 - .01 * i, .024 + .008 * i), .034, .008, M_tmr, seg=20, parent=PR) for i in range(3)]; cobek('XT_cobek', (XT - .62, .05, .752), M_smM, .95)
for i, x in enumerate((-1.3, 0, 1.3)): cyl('XT_kbl', (XT + x, .3, 1.98), .006, .26, M_kabel, seg=6); sphere('XT_blb', (XT + x, .3, 1.95), .055, new_mat('bohlam_nyala', (1, .80, .45), .3, emit=7.0) if i == 0 else bpy.data.materials['bohlam_nyala'], sz=1.2, seg=16); lit(f'LGT_xt{i}', (XT + x, .1, 1.80), 26, 0, [(S['S21'], S['S22'])], shadow=(i == 1), rad=.12)
lit('LGT_xtd', (XT + .1, -2.6, 1.9), 62, 0, [(S['S21'], S['S22'])], color=(1, .80, .55), rad=.5); random.seed(12)
for i in range(26): o = sphere('XT_lampu', (XT + random.uniform(-14, 14), random.uniform(18, 34), random.uniform(1.0, 7)), random.uniform(.10, .22), bpy.data.materials['bohlam_nyala'], seg=8); o.visible_shadow = False
for x in (-3.4, 3.3): nat('CommonTree_2', (XT + x, 7.4, 0), x, 1.0)

# ================================================================ WANN: alat & aksi
POS['nungguB'] = dict(POS['nungguB'], spine=(14, 0, 0), neck=(2, 11, 0))
POS.update({
 'lemparA': dict(shR=(-30, -8, 0), elR=(-60, 0, 0), shL=(-20, 26, 0), elL=(-50, 0, 0), spine=(8, 0, 0), hipL=(-20, 0, 0), knL=(30, 0, 0)),
 'lemparB': dict(shR=(-112, -10, 0), elR=(-8, 0, 0), shL=(-10, 40, 0), elL=(-30, 0, 0), spine=(-3, 0, -8)),
 'jongkokA': dict(shL=(-52, 10, 0), shR=(-52, -10, 0), elL=(-60, 0, 0), elR=(-60, 0, 0), spine=(10, 0, 0), hipL=(-78, 8, 0), hipR=(-78, -8, 0), knL=(112, 0, 0), knR=(112, 0, 0), pz=-.17),
 'cklA': dict(spine=(-4, 0, 0), shL=(-140, -8, 0), shR=(-130, 10, 0), elL=(-30, 0, 0), elR=(-35, 0, 0)),
 'cklB': dict(spine=(26, 0, 0), shL=(-66, -8, 0), shR=(-58, 10, 0), elL=(-12, 0, 0), elR=(-16, 0, 0), hipL=(-22, 0, 0), knL=(28, 0, 0)),
 'tebarA': dict(shR=(-40, -50, 0), elR=(-95, 0, 0), shL=(-52, -8, 0), elL=(-70, 0, 0), spine=(-2, 0, -8)),
 'tebarB': dict(shR=(-88, -34, 0), elR=(-14, 0, 0), shL=(-52, -8, 0), elL=(-70, 0, 0), spine=(8, 0, 8)),
 'bau': dict(shR=(-72, 26, 0), elR=(-122, 0, 0), shL=(-40, 74, 0), elL=(-40, 0, 0), spine=(-10, 0, 0), neck=(-6, 9, 0)),
 'ngintip': dict(shL=(-62, 16, 0), shR=(-62, -16, 0), elL=(-40, 0, 0), elR=(-40, 0, 0), spine=(20, 0, 0), neck=(6, 0, 0)),
 'selang': dict(shR=(-74, 20, 0), elR=(-30, 0, 0), shL=(-66, -20, 0), elL=(-52, 0, 0), spine=(8, 0, 0)),
 'hitungA': dict(shR=(-74, -22, 0), elR=(-22, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(12, 0, 0), neck=(6, 8, 0)),
 'hitungB': dict(shR=(-74, 14, 0), elR=(-22, 0, 0), shL=(8, 38, 0), elL=(-10, -88, 0), spine=(12, 0, 0), neck=(6, -8, 0)),
 'serokA': dict(shR=(-70, 10, 0), elR=(-40, 0, 0), shL=(-62, -18, 0), elL=(-50, 0, 0), spine=(6, 0, 0)),
 'serokB': dict(shR=(-84, 10, 0), elR=(-34, 0, 0), shL=(-44, -18, 0), elL=(-30, 0, 0), spine=(18, 0, 0)),
 'pegang': dict(shR=(-64, 12, 0), elR=(-54, 0, 0), shL=(-64, -12, 0), elL=(-54, 0, 0), spine=(-6, 0, 0)),
 'pegangB': dict(shR=(-92, 8, 0), elR=(-40, 0, 0), shL=(-48, -14, 0), elL=(-62, 0, 0), spine=(-8, 5, 0), neck=(0, -8, 0)),
 'pegangC': dict(shR=(-48, 14, 0), elR=(-62, 0, 0), shL=(-92, -8, 0), elL=(-40, 0, 0), spine=(-8, -5, 0), neck=(0, 8, 0)),
 'makan1': dict(shR=(-66, 20, 0), elR=(-112, 0, 0), shL=(-44, 0, 0), elL=(-52, 0, 0), spine=(8, 0, 0)),
})
LW = lele('W_lele1', .46, (0, -.02, -.10), (0, 60, 90)); LW.parent = J['handR']; spans(LW, [(0, T_LEP)])
cut(0, 'lemparA', (-.55, -.92), 24); eye(0, 'senang'); go(T_LMP - .20, 'lemparA', .1); go(T_LMP, 'lemparB', .17); eye(T_LMP + .3, 'buka')
cut(T_K2 - .08, 'jongkokA', (.05, -.30), 10); eye(T_K2 - .08, 'senang')
cut(S['S02'], 'heran', (-.45, -.55), 14); eye(S['S02'], 'buka'); go(T_('S02', 'gede') + .1, 'kaget', .2); eye(T_('S02', 'gede') + .1, 'kaget'); cut(T_EMB - .06, 'heran', (-.30, -.30), 12); eye(T_EMB - .06, 'kaget'); go(T_SMP, 'kaget', .2)
CK = cangkul('W_ckl'); [o_.data.materials.clear() or o_.data.materials.append(M_bsk2) for o_ in bpy.data.objects if o_.name.startswith('W_ckl_mata')]; CK.scale = (.85,) * 3; hold(CK, J, 'R', (0, -.03, .16), (-18, 0, 0)); spans(CK, [(S3, T_TPL - .16)])
cut(S3, 'cklA', (P1.x - .72, P1.y - 1.12), 32); eye(S3, 'buka'); [(go(t - .17, 'cklB', .17), go(t + .06, 'cklA', .18)) for t in GLI]; go(T_TPL - .16, 'pamer', .16); eye(T_TPL - .1, 'senang'); go(T_AIR, 'sorak', .22); cut(T_MRH - .08, 'pinggang', (-.48, -.25), 8); eye(T_MRH - .08, 'senang'); cut(T_MUT - .06, 'diri', (0, 45), 0)
BKP = empty('W_bakul'); cyl('W_bk', (0, 0, -.06), .085, .12, M_mrh, seg=24, r2=.115, parent=BKP, smooth=True); cyl('W_bt', (0, 0, .045), .106, .012, M_pel, seg=24, parent=BKP); BKP.parent = J['spine']; BKP.location = (.13, -.27, .12); spans(BKP, [(S['S04'], S['S05']), (S['S17'], S['S18'])])
def sebar(t0, a, b, n, seed):
    random.seed(seed)
    for i in range(n):
        d = sphere('PLT', a, .016, M_pel, seg=8); t = t0 + random.uniform(0, .14); e_ = (b[0] + random.uniform(-.34, .34), b[1] + random.uniform(-.34, .34), b[2]); dd = .48
        for k in range(6): u = k / 5; key(d, 'location', t + dd * u, (a[0] + (e_[0] - a[0]) * u, a[1] + (e_[1] - a[1]) * u, a[2] + (e_[2] - a[2]) * u + 4 * .22 * u * (1 - u)), ip='LINEAR')
        show(d, t, t + dd)
cut(S['S04'], 'tebarA', (-.42, .15), 42); eye(S['S04'], 'senang'); t = S['S04'] + .18; k = 0
while t < S['S05'] - .3: go(t, 'tebarB', .16); sebar(t + .10, (-.12, -.02, .98), (P1.x, P1.y - .05, -.10), 14, k); go(t + .38, 'tebarA', .2); t += .72; k += 1
for i in range(5): ciprat(S['S04'] + .55 + .3 * i, (P1.x + .3 * math.sin(i * 2), P1.y - .1 + .25 * math.cos(i * 3), -.08), 8, 1.1, .4, .013, i)
WB_ = (XA + .02, 1.33); ZB = ZT - .002; _cut0, _go0 = cut, go            # di tanah: duduk di pinggir kolam
def ddk(p): return dict(POS[p], hipL=(-86, 24, 0), hipR=(-86, -24, 0), knL=(118, 0, 0), knR=(118, 0, 0), pz=-.36)
def cut(t, p, xy, head=0, z=0.0): _cut0(t, ddk(p), xy, head, z)
def go(t, p, d=.24): _go0(t, ddk(p), d)
cut(S['S05'], 'ngintip', WB_, 0, ZB); eye(S['S05'], 'buka'); go(T_BSK - .1, 'heran', .3); eye(T_BSK, 'kaget')
cut(S['S06'], 'ngintip', WB_, 0, ZB); eye(S['S06'], 'kaget'); go(T_BAU - .28, 'bau', .22); eye(T_BAU - .1, 'merem'); mouth(T_BAU, S['S07'], 'datar')
cut(S['S07'], 'heran', WB_, 0, ZB); eye(S['S07'], 'kaget'); go(T_LL7 + .1, 'pinggang', .3); eye(T_LL7 + .1, 'buka'); cut(S['S08'], 'ngintip', (XA + .55, 1.36), 0, ZB); eye(S['S08'], 'buka')
cut(S['S09'], 'ngintip', WB_, 0, ZB); eye(S['S09'], 'buka'); go(T_UDR, 'pamer', .25); eye(T_UDR, 'senang'); cut(S['S10'], 'ngintip', WB_, 0, ZB); eye(S['S10'], 'buka'); go(T_('S10', 'bisa'), 'kaget', .2); eye(T_('S10', 'bisa'), 'kaget')
cut(S['S11'], 'pinggang', (XA - .55, 1.30), 0, ZB); eye(S['S11'], 'buka'); go(T_BUG, 'tunjuk', .25); cut(T_ISI - .1, 'selang', (XA + .55, 1.34), 0, ZB); eye(T_ISI - .1, 'senang')
cut(S['S12'], 'pamer', WB_, 0, ZB); eye(S['S12'], 'senang'); go(T_HIT, 'hitungA', .25); eye(T_HIT, 'buka'); t = T_('S12', 'kamu'); k = 0
while t < S['S13'] - .25: go(t, 'hitungB' if k % 2 == 0 else 'hitungA', .24); t += .30; k += 1
cut(S['S13'], 'kaget', (XA - .30, 1.34), 6, ZB); eye(S['S13'], 'kaget'); go(T_BKR + .3, 'heran', .3); mouth(T_BKR + .5, S['S14'], 'o')
cut(S['S14'], 'pinggang', WB_, 0, ZB); eye(S['S14'], 'kiri'); headk([(S['S14'], (0, 0, 12)), (T_('S14', 'dicuri') + .1, (0, 0, 12)), (T_('S14', 'orang'), (0, 0, -12)), (T_TNY - .1, (0, 0, -6))]); go(T_TNY - .05, 'ngintip', .25); eye(T_TNY - .05, 'buka'); go(T_CH - .05, 'kaget', .15); eye(T_CH - .05, 'kaget'); mouth(T_CH, S['S15'], 'o')
cut(S['S15'], 'kaget', WB_, 0, ZB); eye(S['S15'], 'kaget'); go(T_KNB - .1, 'jelasin', .3); eye(T_KNB, 'buka')
cut, go = _cut0, _go0
SRK = empty('W_serok'); cyl('W_sg', (0, 0, -.62), .014, .80, M_bamboo, seg=10, parent=SRK); tube('W_sr', [(.13 * math.cos(a), 0, -.75 + .13 * math.sin(a)) for a in [2 * math.pi * i / 24 for i in range(25)]], .010, M_kwt, parent=SRK); M_jrg = new_mat('jaring', (.20, .75, .45), .8, alpha=.55); q = sphere('W_sj', (0, .02, -.75), .125, M_jrg, sy=1.1, seg=20, parent=SRK); hold(SRK, J, 'R', (0, -.03, .10), (-22, 0, 0)); spans(SRK, [(S['S16'], T_G16 - .06), (T_K16 - .06, S['S17']), (S['S18'], S['S19'])])
cut(S['S16'], 'serokA', (-.32, .05), 6); eye(S['S16'], 'buka'); go(T_PSH, 'pamer', .25); eye(T_PSH, 'senang'); cut(T_G16 - .06, 'pinggang', (P1.x - .46, P1.y - 1.15), 24); eye(T_G16 - .06, 'senang'); go(T_G16 + .3, 'pamer', .25); cut(T_K16 - .06, 'serokB', (P2.x + .62, P2.y - 1.15), -20); eye(T_K16 - .06, 'senang'); go(T_K16 + .5, 'serokA', .3)
cut(S['S17'], 'tebarA', (-.42, .15), 42); eye(S['S17'], 'senang'); go(S['S17'] + .22, 'tebarB', .16); sebar(S['S17'] + .32, (-.12, -.02, .98), (P1.x, P1.y - .05, -.10), 16, 30); go(S['S17'] + .72, 'tebarA', .2); go(S['S17'] + 1.0, 'tebarB', .16); sebar(S['S17'] + 1.1, (-.12, -.02, .98), (P1.x, P1.y - .05, -.10), 16, 31)
cut(S['S18'], 'nunggu', (-.55, .10), 14, .0); eye(S['S18'], 'merem'); BKU = empty('BANGKU', (-.55, .10, 0)); cyl('BK_a', (0, 0, .235), .15, .035, M_tbl2, seg=24, parent=BKU); [cyl('BK_k', (.10 * math.cos(a), .10 * math.sin(a), 0), .017, .24, M_tbl2, seg=8, parent=BKU) for a in (0, 2.1, 4.2)]; T_PN = T_('S18', 'lelenya'); spans(BKU, [(S['S18'], T_PN - .06)]); cut(T_PN - .06, 'serokA', (-.40, -.05), 20); eye(T_PN - .06, 'senang'); go(T_('S18', 'panen') - .1, 'sorak', .22)
for i in range(3):                                                         # lele loncat waktu siap panen
    g = lele(f'LONCAT{i}', .52); t0 = T_PN + .15 + .42 * i; a = Vector((P1.x - .35 + .3 * i, P1.y - .05 * i, -.12)); b = a + Vector((.42 * (-1) ** i, -.05, 0))
    for k in range(8): u = k / 7; q = a + (b - a) * u + Vector((0, 0, 4 * .85 * u * (1 - u))); key(g, 'location', t0 + .55 * u, tuple(q), ip='LINEAR'); key(g, 'rotation_euler', t0 + .55 * u, (0, R(-62 + 124 * u), R(0 if i % 2 == 0 else 180)), ip='LINEAR')
    show(g, t0, t0 + .55); ciprat(t0, a + Vector((0, 0, .06)), 9, 1.3, .5, .016, 40 + i); ciprat(t0 + .55, b + Vector((0, 0, .06)), 12, 1.5, .6, .016, 50 + i)
# S19-S20: licin
XC, YC = -.42, -.55; cut(S['S19'], 'pegang', (XC, YC), 8); eye(S['S19'], 'senang'); LG = lele('LICIN', .62, (0, 0, 0)); T_JP = T_PLG - .42; spans(LG, [(S['S19'], T_PLG)])
hc = Vector((XC + .03, YC - .36, .86)); pts = [(S['S19'], (0, 0, 0), (0, -4, 6)), (T_('S19', 'ditangkep') + .2, (0, 0, .01), (0, 4, 4))]; t = T_LCN - .1; k = 0
while t < T_JP - .1: go(t, 'pegangB' if k % 2 == 0 else 'pegangC', .13); pts.append((t + .12, ((-.10 if k % 2 else .10), -.02, .10 if k % 2 == 0 else .03), (0, (-34 if k % 2 == 0 else 30), 8 * (-1) ** k))); t += .20; k += 1
for t, d, r_ in pts: key(LG, 'location', t, tuple(hc + Vector(d)), ip='SINE'); key(LG, 'rotation_euler', t, tuple(R(v) for v in r_), ip='SINE')
eye(T_LCN - .05, 'kaget'); mouth(T_LCN + .5, T_PLG, 'o'); pj = hc + Vector((0, 0, .10)); pk = Vector((P1.x - .10, P1.y - .20, -.10)); go(T_JP, 'kaget', .15)
for i in range(9): u = i / 8; q = pj + (pk - pj) * u + Vector((0, 0, 4 * .52 * u * (1 - u))); key(LG, 'location', T_JP + .42 * u, tuple(q), ip='LINEAR'); key(LG, 'rotation_euler', T_JP + .42 * u, (0, R(-60 + 130 * u), R(40)), ip='LINEAR')
ciprat(T_PLG, pk + Vector((0, 0, .03)), 34, 3.0, 1.15, .026, 61, life=.8); riak(T_PLG, pk.x, pk.y, -.085, .5, 3); cut(T_LPS - .06, 'heran', (XC + .05, YC), 4); eye(T_LPS - .06, 'merem'); eye(T_LPS + .35, 'kaget'); mouth(T_LPS + .7, S['S21'], 'datar')
random.seed(7)
for i in range(14):                                                        # basah kuyup
    x = random.uniform(-.27, .27); d = sphere('W_tts', (0, 0, 0), random.uniform(.010, .017), M_drop, sz=1.4, seg=8, parent=J['spine']); t0 = T_LPS - .05 + random.uniform(0, .7); key(d, 'location', t0, (x, -.24, random.uniform(.40, .75)), ip='SINE', ease='EASE_IN'); key(d, 'location', t0 + .55, (x * 1.1, -.26, -.35), ip='LINEAR'); show(d, t0, t0 + .55)
# S21 tenda
cut(S['S21'], 'sorak', (XT - .12, .85), 0); eye(S['S21'], 'senang'); cut(T_DGR - .06, 'pinggang', (XT + .47, .92), 0); eye(T_DGR - .06, 'buka'); cut(T_NAS - .06, 'makan1', (XT - .20, .80), 0); eye(T_NAS - .06, 'senang'); go(T_('S21', 'anget'), 'sorak', .25)
# S22-S23
cut(S['S22'], 'sorak', (-.45, -1.15), 4); eye(S['S22'], 'senang'); go(T_('S22', 'bikin'), 'pamer', .3); go(T_('S22', 'lele') - .05, 'sorak', .22)
MJ = empty('MEJA', (.02, -1.55, 0)); rbox('MJ_a', (1.24, .36, .05), (0, 0, .42), M_tbl2, MJ, .012); [rbox('MJ_k', (.05, .05, .41), (x, y, .205), M_tbl2, MJ, .008) for x in (-.54, .54) for y in (-.12, .12)]; spans(MJ, [(S['S23'], DUR + 1)])
C1 = cobek('CBK_M', (-.40, -1.56, .445), M_smM, 1.25, [(S['S23'], DUR + 1)]); C2 = cobek('CBK_G', (.44, -1.56, .445), M_smG, 1.25, [(S['S23'], DUR + 1)])
TM, TG = T_('S23', 'mentah'), T_('S23', 'goreng'); PM = papan('PP_M', 'MENTAH', -.62, -1.18, .70, .145, h=1.34, rz=4); PG_ = papan('PP_G', 'GORENG', .66, -1.18, .70, .145, h=1.34, rz=-4, m=M_kun)
for g, t in ((PM, TM), (PG_, TG)):
    hidden_until(g, S['S23']); key(g, 'location', S['S23'], (g.location.x, g.location.y, -.45), ip='CONSTANT'); key(g, 'scale', S['S23'], (1, 1, 1), ip='CONSTANT'); z0 = g.location.copy(); key(g, 'location', t - .25, (z0.x, z0.y, -1.6), ip='SINE'); key(g, 'location', S['S23'], (z0.x, z0.y, -1.6), ip='CONSTANT'); key(g, 'location', t + .02, (z0.x, z0.y, .06), ip='SINE'); key(g, 'location', t + .14, (z0.x, z0.y, 0), ip='CONSTANT')
cut(S['S23'], 'jelasin', (.02, -1.05), 0); eye(S['S23'], 'buka'); go(TM - .15, 'tunjuk', .22); eye(TM - .1, 'kiri'); go(TG - .2, 'heran', .22); eye(TG - .1, 'buka'); t = T_TLS - .05; eye(t, 'senang'); go(t, 'dadah1', .25); t += .3; k = 0
while t < DUR: raw(t, 'dadah2' if k % 2 == 0 else 'dadah1'); t += .32; k += 1
spans(HAT, [(0, S['S21']), (S['S22'], DUR + 1)]); spans(SNT, [(DUR + 2, DUR + 3)]); key(sl, 'energy', 0, 0.0, ip='CONSTANT')
# mulut ikut kata, kedip, napas
VO = {'a': 'buka', 'e': 'buka', 'i': 'lebar', 'o': 'o', 'u': 'o'}; ev = [(0.0, 'senyum')]
for sid, w_, a, b in WORDS:
    v = [ch for ch in w_.lower() if ch in VO]; a += OFFSET; b += OFFSET; n = max(1, len(v)); d = (b - a) / n
    for i, ch in enumerate(v): ev += [(a + i * d, VO[ch]), (a + (i + .72) * d, 'senyum')]
for a, b, n in MUTE: ev = [e_ for e_ in ev if not a <= e_[0] < b] + [(a, n), (b, 'senyum')]
last = None
for t, n in sorted(ev):
    if n != last: TK['face_set'](FC_, 'mulut', t, 'mulut_' + n); last = n
EYES.sort(); t = 1.3; random.seed(6)
while t < DUR - 1:
    cur = [n for a, n in EYES if a <= t][-1]; nx = min([a for a, n in EYES if a > t] + [DUR])
    if cur == 'buka' and nx - t > .2: TK['face_set'](FC_, 'mata', t, 'mata_merem'); TK['face_set'](FC_, 'mata', t + .10, 'mata_buka')
    t += random.uniform(2.0, 3.6)
t = 0.0; k = 0
while t < DUR: v = .014 * (k % 2); key(J['spine'], 'scale', t, (1 - v, 1 - v, 1 + v), ip='SINE'); t += .7; k += 1

# ================================================================ waktu siang-malam
stage(0, 'siang'); stage(S['S03'], 'siang', az=24); stage(S['S05'], 'siang', az=30, el=52, fe=70); stage(S['S12'], 'pagi', az=-30, el=34, fe=62); stage(S['S14'], 'emas', az=30, el=40, se=2.6, fe=60); stage(S['S16'], 'siang', az=26); stage(S['S18'], 'pagi', ip='LINEAR'); stage(S['S18'] + .55, 'siang', ip='LINEAR', az=0, el=60); stage(S['S18'] + 1.05, 'emas', ip='LINEAR'); stage(T_PN - .06, 'siang', az=28); stage(S['S21'], 'malam', se=.9, fe=34); stage(S['S22'], 'emas', se=3.8, fe=80, bg=.78, el=30)
apply_stage()

# ================================================================ kamera
FOC = []; CUTS = []
def SH(t0, t1, c, g, c2=None, g2=None, fs=None):
    c2 = c2 or c; g2 = g2 or g; cam_key(t0, (c, g), 'SINE', 'EASE_IN_OUT'); cam_key(t1 - F1, (c2, g2), 'CONSTANT'); FOC.append((t0, (Vector(g) - Vector(c)).length, fs)); CUTS.append(t0)
def X(x, y, z_): return (XA + x, y, z_)
def XTt(x, y, z_): return (XT + x, y, z_)
cam_d.lens = 32; cam_d.clip_start = .03
SH(0, T_K2 - .08, (.10, -3.9, 1.15), (-.12, -.85, .82), (.06, -3.6, 1.10), (-.12, -.85, .80), 5.6)
SH(T_K2 - .08, S['S02'], (.42, -2.55, .92), (.18, -.6, .56), (.38, -2.3, .88), (.18, -.6, .58), 5.6)
SH(S['S02'], T_EMB - .06, (.62, -2.75, 1.05), (.0, -.7, .72), (.58, -2.5, 1.0), (.0, -.7, .74), 5.6)
SH(T_EMB - .06, S['S03'], (.32, -2.75, .92), (.06, -.7, .68), (.30, -2.55, .90), (.07, -.7, .72), 5.6)
SH(S['S03'], T_TPL - .20, (.62, -3.5, 1.75), (.52, .35, .50), (.62, -3.3, 1.72), (.54, .35, .48), 8)
SH(T_TPL - .20, T_MRH - .08, (.56, -2.85, 2.35), (.44, .55, .24), (.56, -2.6, 2.30), (.45, .6, .22), 8)
SH(T_MRH - .08, T_MUT - .06, (.20, -3.0, 1.45), (-.02, .2, .82), (.18, -2.8, 1.42), (-.02, .2, .82), 5.6)
SH(T_MUT - .06, S['S04'], (.75, -.95, 2.15), (.75, .82, -.10), (.75, -.75, 1.98), (.75, .84, -.10), None)
SH(S['S04'], S['S05'], (.42, -3.0, 2.25), (.26, .55, .38), (.40, -2.75, 2.2), (.26, .55, .38), 8)
SH(S['S05'], T_('S05', 'terus') - .05, X(.10, -3.7, .92), X(0, .4, .72), X(.08, -3.4, .90), X(0, .4, .70), 8)
SH(T_('S05', 'terus') - .05, S['S06'], X(.16, -1.75, .42), X(.02, .2, .20), X(.10, -1.50, .36), X(.02, .2, .17), 5.6)
SH(S['S06'], T_BAU - .30, X(.05, -3.4, .90), X(0, .4, .72), X(.05, -3.2, .90), X(0, .4, .74), 8)
SH(T_BAU - .30, S['S07'], X(.10, -2.3, 1.22), X(.02, 1.2, 1.12), X(.08, -2.1, 1.22), X(.02, 1.2, 1.14), 5.6)
SH(S['S07'], T_LL7 - .30, X(-.10, -2.15, .72), X(-.16, .3, .62), X(-.12, -1.95, .70), X(-.20, .3, .60), 5.6)
SH(T_LL7 - .30, S['S08'], X(.05, -2.05, .52), X(.08, .4, .46), X(0, -1.65, .46), X(.02, .4, .42), 5.6)
SH(S['S08'], T_ALT - .28, X(.12, -2.5, .62), X(0, .3, .48), X(.12, -2.3, .60), X(.02, .3, .46), 5.6)
SH(T_ALT - .28, S['S09'], X(.24, -1.55, .52), X(.13, .1, .45), X(.20, -1.28, .50), X(.12, .1, .44), 5.6)
SH(S['S09'], T_NAI - .10, X(.05, -3.1, .80), X(0, .4, .62), X(.05, -2.9, .78), X(0, .4, .60), 8)
SH(T_NAI - .10, T_TRN - .08, X(.22, -1.80, .66), X(.12, .2, .54), X(.20, -1.60, .68), X(.14, .2, .57), 5.6)
SH(T_TRN - .08, S['S10'], X(.10, -2.6, .72), X(.10, .3, .55), X(.10, -2.45, .70), X(.12, .3, .52), 5.6)
SH(S['S10'], T_('S10', 'lele') - .05, X(.05, -3.3, .86), X(0, .4, .66), X(.05, -3.05, .84), X(0, .4, .66), 8)
SH(T_('S10', 'lele') - .05, S['S11'], X(-.05, -1.95, .62), X(.02, .2, .50), X(-.05, -1.75, .62), X(.02, .2, .52), 5.6)
SH(S['S11'], T_ISI - .10, X(-.35, -4.3, 1.05), X(-.42, .3, .66), X(-.35, -4.1, 1.02), X(-.42, .3, .64), 8)
SH(T_ISI - .10, S['S12'], X(.30, -3.3, .95), X(.20, .5, .72), X(.26, -3.05, .92), X(.18, .5, .72), 8)
SH(S['S12'], T_HIT - .05, X(.05, -3.2, .92), X(0, .4, .74), X(.05, -3.0, .90), X(0, .4, .74), 8)
SH(T_HIT - .05, S['S13'], X(-.25, -3.9, 1.05), X(-.38, .4, .76), X(-.25, -3.65, 1.02), X(-.38, .4, .76), 8)
SH(S['S13'], S['S14'], X(-.62, -2.75, 1.15), X(-.72, .7, 1.00), X(-.62, -2.5, 1.15), X(-.72, .7, 1.00), 5.6)
SH(S['S14'], T_TNY - .08, X(.12, -2.2, 1.18), X(.02, 1.2, 1.08), X(.10, -2.0, 1.18), X(.02, 1.2, 1.10), 5.6)
SH(T_TNY - .08, T_MKN - .10, X(.05, -2.75, .72), X(-.05, .3, .56), X(.05, -2.45, .66), X(-.05, .3, .50), 5.6)
SH(T_MKN - .10, S['S15'], X(.16, -1.95, .56), X(.10, .25, .44), X(.14, -1.75, .52), X(.12, .25, .42), 5.6)
SH(S['S15'], T_KNB - .08, X(.10, -2.1, .58), X(.12, .3, .47), X(.08, -1.8, .52), X(.12, .3, .43), 5.6)
SH(T_KNB - .08, S['S16'], X(.12, -3.0, .84), X(.02, .5, .74), X(.10, -2.8, .82), X(.02, .5, .74), 8)
SH(S['S16'], T_G16 - .06, (-.10, -5.0, 1.75), (-.30, .8, .66), (-.10, -4.7, 1.70), (-.30, .8, .66), None)
SH(T_G16 - .06, T_K16 - .06, (P1.x + .10, -2.55, 2.15), (P1.x - .10, P1.y - .4, .30), (P1.x + .08, -2.35, 2.10), (P1.x - .10, P1.y - .4, .30), 8)
SH(T_K16 - .06, S['S17'], (P2.x + .20, P2.y - 3.6, 2.15), (P2.x + .22, P2.y - .4, .30), (P2.x + .20, P2.y - 3.4, 2.10), (P2.x + .22, P2.y - .4, .30), 8)
SH(S['S17'], S['S18'], (.42, -2.8, 2.05), (.26, .55, .42), (.40, -2.55, 2.0), (.26, .55, .42), 8)
SH(S['S18'], T_PN - .06, (.20, -4.6, 1.55), (.0, .9, .72), (.20, -4.4, 1.50), (.0, .9, .72), None)
SH(T_PN - .06, S['S19'], (.35, -3.2, 1.35), (.18, .5, .84), (.33, -3.0, 1.32), (.18, .5, .86), 8)
SH(S['S19'], T_LCN - .15, (XC + .22, YC - 2.55, 1.08), (XC + .04, YC, .92), (XC + .20, YC - 2.35, 1.06), (XC + .04, YC, .94), 5.6)
SH(T_LCN - .15, T_LPS - .06, (.12, -3.9, 1.25), (.02, .1, .88), (.10, -3.7, 1.22), (.04, .1, .86), 8)
SH(T_LPS - .06, S['S21'], (XC + .16, YC - 2.15, 1.10), (XC + .05, YC, .98), (XC + .14, YC - 1.95, 1.10), (XC + .05, YC, 1.0), 5.6)
SH(S['S21'], T_DGR - .06, XTt(.20, -5.6, 1.25), XTt(0, 0, 1.28), XTt(.15, -4.9, 1.20), XTt(0, 0, 1.26), 8)
SH(T_DGR - .06, T_NAS - .06, XTt(.62, -1.15, 1.72), XTt(.70, .12, 1.02), XTt(.64, -1.00, 1.62), XTt(.70, .12, 1.02), 5.6)
SH(T_NAS - .06, S['S22'], XTt(-.12, -1.95, 1.40), XTt(-.20, .35, .96), XTt(-.14, -1.75, 1.36), XTt(-.20, .35, .97), 5.6)
SH(S['S22'], S['S23'], (.25, -5.4, 1.75), (-.10, .6, .85), (.40, -6.0, 2.0), (-.05, .8, .85), None)
SH(S['S23'], T_TLS - .10, (.08, -4.75, 1.30), (.02, -1.3, .90), (.06, -4.5, 1.28), (.02, -1.3, .90), 5.6)
SH(T_TLS - .10, DUR + .1, (.40, -5.0, 1.65), (0, .1, .90), (.70, -7.0, 2.7), (.05, 1.0, .95), None)
dof_keys(FOC)
open(os.path.join(HERE, 'cuts.txt'), 'w').write('\n'.join(f'{c:.3f}' for c in CUTS)); assert all(a < b for a, b in zip(CUTS, CUTS[1:])), [(a, b) for a, b in zip(CUTS, CUTS[1:]) if a >= b]
print('cut', len(CUTS), 'per menit', round(len(CUTS) / DUR * 60, 1), 'terpanjang', max(round(b - a, 2) for a, b in zip(CUTS, CUTS[1:] + [DUR])))
# tiap lokasi punya koleksi sendiri, cuma aktif waktu dipakai kamera
bpy.context.view_layer.update(); LOC = {k: bpy.data.collections.new('LOK_' + k) for k in ('KEBUN', 'BELAH', 'TENDA')}
for c_ in LOC.values(): sc.collection.children.link(c_)
for o in list(bpy.data.objects):
    rt_ = o
    while rt_.parent: rt_ = rt_.parent
    if o.name.startswith('W_') or rt_.name in ('WANN', 'W_rig', 'CAM_main', 'CAM_target', 'LGT_key') or sc.collection not in o.users_collection: continue
    if rt_ is not o: x = rt_.location.x
    elif o.type == 'MESH' and o.animation_data is None: x = sum((Vector(c) for c in o.bound_box), Vector()).x / 8 * o.scale.x + o.location.x
    else: x = o.location.x
    if o.animation_data and rt_ is o:                                       # benda beranimasi: pakai lokasi kunci pertama
        for fc in fcurves_of(o):
            if fc.data_path == 'location' and fc.array_index == 0: x = fc.keyframe_points[0].co.y
    if o.type == 'CURVE' and rt_ is o: x = (o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8)).x
    k = 'BELAH' if x < -150 else 'TENDA' if x > 150 else 'KEBUN'
    sc.collection.objects.unlink(o); LOC[k].objects.link(o)
def lokasi(t):
    t += 1e-4; k = 'BELAH' if S['S05'] <= t < S['S16'] else 'TENDA' if S['S21'] <= t < S['S22'] else 'KEBUN'
    for n_, c_ in LOC.items():
        if c_.hide_render != (n_ != k): c_.hide_render = n_ != k
sc.view_settings.exposure = float(os.environ.get('WJ_EXP', '-0.15'))
render_main()
