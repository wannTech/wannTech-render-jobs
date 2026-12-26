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
