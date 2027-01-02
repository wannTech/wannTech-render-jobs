#!/usr/bin/env python3
"""cek.py naskah|scene <folder_job> - gerbang otomatis sebelum pindah tim"""
import json, os, re, sys
m, J = sys.argv[1], sys.argv[2].rstrip('/'); E = []; W = []
if m == 'naskah':
    f = J + ('/draf.txt' if os.path.exists(J + '/draf.txt') else '/script.txt'); L = [l.strip() for l in open(f, encoding='utf8') if l.strip()]
    if any(not re.fullmatch(r'S\d\d\|\S.*', l) for l in L): sys.exit('TOLAK: format harus S01|kalimat')
    T = [l.split('|', 1)[1] for l in L]; A = ' '.join(T); n = len(A.split())
    if [l[:3] for l in L] != ['S%02d' % (i + 1) for i in range(len(L))]: E.append('nomor S harus urut')
    if not 170 <= n <= 235: E.append(f'jumlah kata {n}, harus 170-235')
    if re.search(r'\d|[%&/$]', A): E.append('angka/simbol harus ditulis pakai huruf')
    if not T[0].startswith('Kalau kamu'): E.append('hook harus mulai "Kalau kamu"')
    akhir = ' '.join(T[-3:]); q = re.findall(r'[^.?!]*\?', akhir)
    if not akhir.endswith('Tulis di komentar.') or not q: E.append('penutup harus pertanyaan pemancing + "Tulis di komentar."')
    elif len(q[-1].split()) > 14: E.append('pertanyaan pemancing kepanjangan, maks 14 kata')
    if 'mau kita bongkar apa' in akhir: E.append('jangan pakai penutup lama')
    if sum(t.startswith('Tapi') for t in T) < 4: E.append('putaran "Tapi" kurang dari 4')
    i = A.rfind('Selamat'); tu = len(A[i:].split()) if i >= 0 else 0
    if i < 0: E.append('penutup "Selamat, kamu udah bikin ..." nggak ada')
    elif tu > 14: E.append(f'penutup {tu} kata, maks 14 (sekitar 5 detik, lihat resep.md)')
    if len(re.findall(r'\b(ternyata|soalnya|padahal|justru)\b', A, re.I)) < 3: W.append('kata ternyata/soalnya/padahal/justru kurang dari 3: cek kejutannya cukup (resep.md)')
    W += [f'{l[:3]} panjang ({len(t.split())} kata)' for l, t in zip(L, T) if len(t.split()) > 17]
    try: D = [x.strip() for x in open(J + '/judul.txt', encoding='utf8') if x.strip()]
    except FileNotFoundError: D = []
    if len(D) != 2: E.append('judul.txt harus tepat 2 baris')
    elif not 3 <= len(' '.join(D).split()) <= 6 or not D[1].endswith('?'): E.append('judul cover harus 3-6 kata dan diakhiri tanda tanya')
    print(n, 'kata, perkiraan', round(n / 2.45), 'detik')
else:
    S = J + '/scene'; env = dict(l.strip().split('=', 1) for l in open(S + '/job.env') if '=' in l)
    for f in (env.get('SCENE', '?'), 'kitjob.py', 'finish.py', 'cuts.txt', 'labels.txt', 'Baloo2.ttf'):
        if not os.path.exists(f'{S}/{f}'): E.append('nggak ada ' + f)
    for f in ('words.json', 'script.txt', 'contoh.py'):
        if os.path.exists(f'{S}/{f}'): E.append(f'hapus {f} dari scene/')
    if not os.path.exists(J + '/words.json') or not os.path.exists(J + '/vo_proc.mp3'): E.append('suara belum jadi')
    if not E:
        dur = json.load(open(J + '/words.json'))['dur']; ws = {(w[0], re.sub('[^a-z]', '', w[1].lower())) for w in json.load(open(J + '/words.json'))['words']}
        compile(open(f"{S}/{env['SCENE']}", encoding='utf8').read(), env['SCENE'], 'exec')
        c = [float(x) for x in open(S + '/cuts.txt').read().split()]
        if c != sorted(c) or not c or c[-1] > dur + 4: E.append('cuts.txt kosong/nggak urut/lewat durasi')
        elif len(c) / dur * 60 < 18: E.append(f'cut cuma {len(c) / dur * 60:.0f} per menit')
        for l in open(S + '/labels.txt', encoding='utf8').read().splitlines():
            k = l.split('|')[0].split()
            if len(k) != 2 or (k[0], re.sub('[^a-z]', '', k[1].lower())) not in ws: E.append('label nggak ketemu di suara: ' + l)
for x in W: print('catatan:', x)
print('TOLAK: ' + '; '.join(E) if E else 'LOLOS'); sys.exit(bool(E))
