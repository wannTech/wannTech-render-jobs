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
