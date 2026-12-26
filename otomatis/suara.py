#!/usr/bin/env python3
"""suara.py - tim suara.
  python3 suara.py tts <folder_job>     naskah -> vo_raw.wav (butuh GEMINI_API_KEY)
  python3 suara.py rapi <folder_job>    vo_raw.wav -> vo_proc.wav: volume -14 LUFS, jeda dan tempo TIDAK diubah
  python3 suara.py cek <folder_job>     tolak suara yang melenceng dari naskah (setelah asr.py)"""
import base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request, wave
HERE = os.path.dirname(os.path.abspath(__file__)); CFG = json.load(open(HERE + '/config.json', encoding='utf8'))['suara']
BASE = os.environ.get('GEMINI_BASE', 'https://generativelanguage.googleapis.com/v1beta')
def audisi(d):
    """daftar.json {"teks", "pilihan": [{"nama","voice","gaya"}]} -> <nama>.mp3, dipakai cuma kalau Wann mau milih suara"""
    A = json.load(open(d + '/daftar.json', encoding='utf8')); jadi = 0; key = os.environ['GEMINI_API_KEY'].strip()
    for p in A['pilihan']:
        if not re.fullmatch(r'[a-z0-9-]{2,40}', p['nama']): sys.exit('GAGAL: nama')
        body = {'contents': [{'parts': [{'text': A['teks'], 'speech_metadata': {'style': p['gaya']}}]}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'voice': p['voice']}}}}
        try:
            d_ = json.load(urllib.request.urlopen(urllib.request.Request(f"{BASE}/models/{CFG['model']}:generateContent", json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key}), timeout=300))
            b = base64.b64decode(next(q['inlineData'] for q in d_['candidates'][0]['content']['parts'] if 'inlineData' in q)['data']); open(d + '/vo_raw.wav', 'wb').write(b); rapi(d)
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', d + '/vo_proc.wav', '-b:a', '192k', f"{d}/{p['nama']}.mp3"], check=True); jadi += 1; print('jadi', p['nama'])
        except urllib.error.HTTPError as e: print('percobaan', p['nama'], 'HTTP', e.code, e.read()[:300].decode('utf8', 'replace'))
        except Exception as e: print('percobaan', p['nama'], type(e).__name__)
        time.sleep(22)
    if not jadi: sys.exit('GAGAL: nggak ada suara jadi')
def tts(job):
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    if not key: sys.exit('GAGAL: secret GEMINI_API_KEY belum diisi')
    rows = [l.strip().split('|', 1) for l in open(job + '/script.txt', encoding='utf8') if l.strip()]
    if any(len(r) != 2 or not re.fullmatch(r'S\d+', r[0]) for r in rows): sys.exit('GAGAL: format script.txt harus "S01|kalimat"')
    if re.search(r'\d', ' '.join(r[1] for r in rows)): sys.exit('GAGAL: angka di naskah harus ditulis pakai huruf')
    body = {'contents': [{'parts': [{'text': '\n'.join(r[1] for r in rows), 'speech_metadata': {'style': CFG['gaya']}}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'voice': CFG['voice']}}}}
    for n in range(3):
        try:
            rq = urllib.request.Request(f"{BASE}/models/{CFG['model']}:generateContent", json.dumps(body).encode(), {'Content-Type': 'application/json', 'x-goog-api-key': key})
            d = json.load(urllib.request.urlopen(rq, timeout=300))
            part = next(p['inlineData'] for p in d['candidates'][0]['content']['parts'] if 'inlineData' in p)
            m = re.search(r'rate=(\d+)', part.get('mimeType', '')); pcm = base64.b64decode(part['data'])
            if pcm[:4] == b'RIFF':                                # Gemini 3.8 ngirim WAV utuh, model lama PCM mentah
                open(job + '/vo_raw.wav', 'wb').write(pcm); print('suara jadi (wav)', len(pcm), 'byte'); return
            with wave.open(job + '/vo_raw.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(int(m.group(1)) if m else 24000); w.writeframes(pcm)
            print('suara jadi', round(len(pcm) / 2 / (int(m.group(1)) if m else 24000), 1), 'detik'); return
        except urllib.error.HTTPError as e:
            print('percobaan', n + 1, 'HTTP', e.code, e.read()[:300].decode('utf8', 'replace'))
            if e.code in (400, 401, 403, 404): break
        except (KeyError, IndexError, StopIteration, TimeoutError, urllib.error.URLError) as e: print('percobaan', n + 1, type(e).__name__)
        time.sleep(0 if 'GEMINI_BASE' in os.environ else 40)
    sys.exit('GAGAL: suara nggak jadi')
def rapi(job):
    def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
    r, o = job + '/vo_raw.wav', job + '/vo_proc.wav'; g = -13.0 - lufs(r)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', r, '-af', f'aresample=48000,volume={g:.2f}dB,alimiter=limit=0.84:attack=5:release=50:level=false', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', o], check=True)
    print(f'volume {lufs(o):.1f} LUFS, jeda asli')
def cek(job):
    a = json.load(open(job + '/asr_proc.json')); w = json.load(open(job + '/words.json')); n = len(a['script'])
    cocok = sum(t is not None for t in a['times']) / n; lebih = len(a['asr']) - n; tempo = n / w['dur']
    print(f"cocok {cocok:.0%}, kata lebih {lebih}, durasi {w['dur']} dtk, tempo {tempo:.2f} kata/dtk")
    if cocok < .85 or lebih > max(6, .08 * n): sys.exit('GAGAL: suara nggak sesuai naskah')
    if tempo > 2.6: sys.exit('GAGAL: narasi kecepetan, potong kalimat')
    if not 45 <= w['dur'] <= 110: sys.exit('GAGAL: durasi harus 45-110 detik')
if __name__ == '__main__': {'audisi': audisi, 'tts': tts, 'rapi': rapi, 'cek': cek}[sys.argv[1]](sys.argv[2].rstrip('/'))
