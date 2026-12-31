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

