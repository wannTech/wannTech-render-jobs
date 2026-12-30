#!/usr/bin/env python3
"""render.py - tim render: sewa pod RunPod, tunggu hasil, unduh, hapus pod.
  python3 render.py jalan <folder_job> <sha>     |     python3 render.py bersih <folder_job>
Pengaman biaya: batas harga/jam, batas budget per video (biaya.json), stopAt di RunPod, dan pod selalu dihapus di akhir."""
import datetime as dt, json, os, re, sys, time, urllib.error, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(HERE + '/config.json', encoding='utf8'))['render']
API = os.environ.get('RUNPOD_BASE', 'https://api.runpod.io'); PROXY = os.environ.get('POD_PROXY', 'https://{id}-8888.proxy.runpod.net'); JEDA = float(os.environ.get('JEDA', '20'))
REPO = 'wannTech/wannTech-render-jobs'
def api(m, path, body=None):
    rq = urllib.request.Request(API + path, None if body is None else json.dumps(body).encode(), {'Authorization': 'Bearer ' + os.environ['RUNPOD_API_KEY'].strip(), 'Content-Type': 'application/json', 'User-Agent': 'wj-otomatis'}, method=m)
    try:
        with urllib.request.urlopen(rq, timeout=90) as r: b = r.read(); return r.status, (json.loads(b) if b else {})
    except urllib.error.HTTPError as e: return e.code, {'detail': e.read()[:400].decode('utf8', 'replace')}
def ambil(pid, f, out=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(PROXY.format(id=pid) + '/' + f, headers={'User-Agent': 'Mozilla/5.0'}), timeout=600 if out else 20) as r:
            if not out: return r.read().decode('utf8', 'replace')
            n = 0
            with open(out, 'wb') as g:
                while b := r.read(1 << 20): g.write(b); n += len(b)
            if n != int(r.headers.get('Content-Length', n)): raise OSError('unduhan kepotong')
            return n
    except (urllib.error.URLError, OSError):
        return None
def hapus(pid):
    for _ in range(8):
        try: s, _b = api('DELETE', '/v2/pods/' + pid)
        except OSError: s = 0
        if s in (204, 404): print('pod', pid, 'dihapus'); return True
        time.sleep(min(JEDA, 15))
    print('::error::POD', pid, 'BELUM KEHAPUS, cek konsol RunPod'); return False
def nama(job): return f"wj-{os.path.basename(job)}-{os.environ.get('GITHUB_RUN_ID', 'lokal')}"
def bersih(job):
    ok = True; s, d = api('GET', '/v2/pods')
    if s != 200: print('::error::nggak bisa cek daftar pod, HTTP', s); return False
    rows = d if isinstance(d, list) else next((v for v in d.values() if isinstance(v, list)), [])
    for p in rows:
        if p.get('name') == nama(job): ok = hapus(p['id']) and ok
    return ok
def jalan(job, sha):
    if not os.environ.get('RUNPOD_API_KEY', '').strip(): sys.exit('GAGAL: secret RUNPOD_API_KEY belum diisi')
    slug = os.path.basename(job); R = json.load(open(job + '/render.json')); mode = R['mode']
    if not re.fullmatch(r'[a-z0-9-]{2,40}', slug) or mode not in ('sampel', 'penuh') or not re.fullmatch(r'[0-9a-f]{40}', sha): sys.exit('GAGAL: isi render.json/slug salah')
    detik = [str(float(x)) for x in R.get('detik', [])]
    if mode == 'sampel' and not 1 <= len(detik) <= 24: sys.exit('GAGAL: sampel butuh 1-24 titik detik')
    L = job + '/biaya.json'; led = json.load(open(L)) if os.path.exists(L) else []; jam = min(C['jam_' + mode], float(R.get('jam', 99)))
    cap = C.get('budget_khusus', {}).get(slug, C['budget_usd_per_video']); bud = min(cap, float(R.get('budget', cap))); habis = sum(x['usd'] for x in led); hmaks = min(.40, float(R.get('harga', C['harga_maks_per_jam']))); maks = jam * hmaks
    if habis + maks > bud + 1e-9: sys.exit(f"GAGAL: budget. Kepakai ${habis:.2f}, render ini bisa sampai ${maks:.2f}")
    raw = f'https://raw.githubusercontent.com/{REPO}/{sha}/otomatis/pod.sh'; pid = None; t0 = time.time(); harga = 0; err = 'GPU murah lagi kosong semua'
    try:
        antri = time.time() + 60 * min(60, float(R.get('antri_menit', 45))); daftar = [str(g) for g in R.get('gpu', []) if re.fullmatch(r'NVIDIA [\w .]{3,40}', str(g))] + C['gpu']; k = -1
        while True:                                              # GPU kosong semua: tunggu semenit, coba lagi (belum ada pod = belum ada biaya)
            k += 1; g = daftar[k % len(daftar)]
            if k and k % len(daftar) == 0:
                if time.time() > antri: break
                print('GPU kosong semua, coba lagi 60 dtk', flush=True); time.sleep(60)
            stop = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=jam)).strftime('%Y-%m-%dT%H:%M:%SZ'); t0 = time.time()
            s, d = api('POST', '/v2/pods', {'name': nama(job), 'cloud': 'COMMUNITY', 'image': C['image'], 'gpu': {'id': g, 'count': 1}, 'disk': 40, 'ports': ['8888/http'], 'stopAt': stop, 'restarts': {'policy': 'NEVER'},
                'env': {'WJ_SLUG': slug, 'WJ_SHA': sha, 'WJ_MODE': mode, 'WJ_DETIK': ' '.join(detik), 'WJ_K': str(C['proses_paralel']), 'WJ_BATAS': str(int(t0 + jam * 3600))},
                'cmd': ['bash', '-c', f'curl -sfL --retry 5 {raw} -o /tmp/pod.sh && bash /tmp/pod.sh; sleep infinity']})
            if s == 201 and d.get('id'):
                pid = d['id']; harga = d.get('cost') or 0
                if 0 < harga <= hmaks:
                    print('pod', pid, g, f'${harga}/jam', flush=True)
                    while time.time() - t0 < 300 and ambil(pid, 'status.txt') is None: time.sleep(10)
                    if ambil(pid, 'status.txt') is not None: break
                    print('pod nggak hidup 5 menit, ganti mesin', flush=True)         # mesin rusak: hapus, catat biayanya, coba lagi
                    if not hapus(pid): break
                    pid = None; usd = harga * (time.time() - t0) / 3600; led.append({'waktu': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'mode': 'mesin rusak', 'usd': round(usd, 3)}); json.dump(led, open(L, 'w'), indent=1)
                    jam = min(jam, (bud - sum(x['usd'] for x in led)) / hmaks); maks = jam * hmaks; k = -1 if len(led) < 12 else 10 ** 6
                    if jam < .3: err = 'sisa budget nggak cukup'; break
                    rusak = locals().get('rusak', 0) + 1
                    if rusak >= 4: err = '4 mesin berturut-turut nggak hidup, cek pod.sh dulu'; break
                    continue
                print('lewat', g, 'harga', harga); hapus(pid); pid = None; continue
            if k < len(daftar): print(g, 'HTTP', s, d.get('detail', '')[:300])
            if s != 400 and s != 403: err = f'RunPod HTTP {s}'; break
        if not pid: sys.exit('GAGAL: ' + err)
        batas = t0 + jam * 3600 - 60; last = ''; hidup = False; akhir = None; dengar = time.time()
        while time.time() < batas:
            time.sleep(JEDA); st = ambil(pid, 'status.txt')
            if st is None:
                if not hidup and time.time() - t0 > 900: sys.exit('GAGAL: pod nggak nyala dalam 15 menit')
                if hidup and time.time() - dengar > float(os.environ.get('PUTUS', '600')): sys.exit('GAGAL: mesin putus, 10 menit nggak bisa dihubungi')      # jangan bayar mesin yang hasilnya nggak bisa diambil
                continue
            hidup = True; dengar = time.time(); p = (ambil(pid, 'progress.txt') or '').strip(); now = st.strip().splitlines()[-1] + ' | ' + p
            if now != last: print(now, flush=True); last = now
            m = re.search(r'^\S+ (SELESAI|GAGAL|SEBAGIAN)', st, re.M)
            if m: akhir = m.group(1); break
        for f in ('status.txt', 'render1.log'): ambil(pid, f, f'{job}/log_{f}')
        if akhir == 'SEBAGIAN':                                    # waktu habis, frame disimpan: push render.json lagi buat nerusin
            os.makedirs('hasil', exist_ok=True)
            for f, o in (('cicil.mp4', f'hasil/{slug}-cicil.mp4'), ('cicil.txt', job + '/cicil.txt')):
                if not any(ambil(pid, f, o) for _ in range(4)): sys.exit('GAGAL: unduh ' + f)
            print('::warning::BARU SEBAGIAN, push render.json penuh lagi buat nerusin'); return
        if akhir != 'SELESAI': sys.exit('GAGAL: ' + ('waktu habis' if not akhir else 'render di pod error, lihat log'))
        os.makedirs('hasil', exist_ok=True)
        for f, o in ([('sheet.jpg', job + '/sheet.jpg')] if mode == 'sampel' else [('final.mp4', f'hasil/{slug}.mp4'), ('master.mp4', f'hasil/{slug}-polos.mp4'), ('cek.jpg', job + '/cek.jpg')]):
            if not any(ambil(pid, f, o) for _ in range(4)): sys.exit('GAGAL: unduh ' + f)
        print('HASIL AMAN')
    finally:
        if pid:
            ok = hapus(pid); usd = maks if not ok else harga * (time.time() - t0) / 3600
            led.append({'waktu': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'mode': mode, 'usd': round(usd, 3)}); json.dump(led, open(L, 'w'), indent=1); print(f'biaya ±${usd:.3f}')
if __name__ == '__main__':
    j = sys.argv[2].rstrip('/')
    if sys.argv[1] == 'bersih': sys.exit(0 if bersih(j) else 1)
    jalan(j, sys.argv[3])
