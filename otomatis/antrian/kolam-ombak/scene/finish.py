#!/usr/bin/env python3
"""finish.py - master bersih -> MP4 siap posting: caption 1-3 kata (nambah satu-satu), label pil, kartu penutup, suara.
  python3 finish.py master.mp4 final.mp4      |      python3 finish.py still in.png <detik> out.png"""
import os, re, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kitjob import OFFSET, DUR, WORDS, FPS, LAST
W, H = 1080, 1920; RAW = json.load(open(HERE + '/words.json', encoding='utf8'))['raw_words']; CY, LY = 0.665, 0.165
def font(s, w=700):
    f = ImageFont.truetype(HERE + '/Baloo2.ttf', s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
F1, F2, F3, F4 = font(78), font(54), font(122, 800), font(48, 600)
groups = []; cur = []
for i, (sid, w, a, b) in enumerate(WORDS):
    cur.append(i); nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
    if nxt is None or nxt[0] != sid or re.search(r'[,.!?…]$', RAW[i]) or len(cur) == 3 or F1.getlength(' '.join(RAW[k] for k in cur + [i + 1])) > 880: groups.append(cur); cur = []
clean = lambda s: re.sub(r'[,.!…]+$', '', s).lower().replace('indonesia', 'Indonesia')
CAP = []
for g, h in zip(groups, groups[1:] + [None]):
    end = WORDS[g[-1]][3] + OFFSET + .35
    if h: end = min(end, WORDS[h[0]][2] + OFFSET)
    full = ' '.join(clean(RAW[k]) for k in g)
    for j, k in enumerate(g): CAP.append((WORDS[k][2] + OFFSET, WORDS[g[j + 1]][2] + OFFSET if j + 1 < len(g) else end, ' '.join(clean(RAW[q]) for q in g[:j + 1]), full))
CUTS = [float(x) for x in open(HERE + '/cuts.txt')] + [DUR]
norm = lambda s: re.sub('[^a-z]', '', s.lower()); LAB = []; EN = {}
for x in WORDS: EN[x[0]] = x[3] + OFFSET
for l in open(HERE + '/labels.txt', encoding='utf8'):
    k, t = l.strip().split('|')[:2]; tb = (l.strip().split('|') + ['999'])[2]; sid, w = k.split(); a = next(x[2] for x in WORDS if x[0] == sid and norm(x[1]) == norm(w)) + OFFSET; e = min(max(EN[sid] + .15, a + 1.2), min([v[2] + OFFSET for v in WORDS if v[0] > sid] + [DUR])); e = min(e, float(tb)); LAB.append((a, e, t))
_c = {}
def cap(txt, full):
    if (txt, full) not in _c:
        im = Image.new('RGBA', (W, 180), (0, 0, 0, 0)); x = (W - F1.getlength(full)) / 2; s = im.copy(); ImageDraw.Draw(s).text((x, 94), txt, font=F1, fill=(0, 0, 0, 210), anchor='lm', stroke_width=5, stroke_fill=(0, 0, 0, 210))
        im = s.filter(ImageFilter.GaussianBlur(9)); d = ImageDraw.Draw(im); d.text((x, 90), txt, font=F1, fill=(255, 255, 255, 255), anchor='lm', stroke_width=2, stroke_fill=(20, 20, 24, 200)); _c[(txt, full)] = im
    return _c[(txt, full)]
def pill(t):
    if t not in _c:
        w = int(F2.getlength(t)) + 72; im = Image.new('RGBA', (w * 2, 192), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w * 2 - 1, 191), 96, fill=(18, 26, 48, 232)); im = im.resize((w, 96), Image.LANCZOS); ImageDraw.Draw(im).text((w / 2, 50), t, font=F2, fill=(255, 255, 255, 255), anchor='mm'); _c[t] = im
    return _c[t]
T0 = WORDS[-1][3] + OFFSET + .55
def endcard():
    if 'end' not in _c:
        s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
        for t, f, y in (('wann.jelasin', F3, .235), ('ikuti buat penjelasan lainnya', F4, .295)): d.text((W / 2, H * y + 6), t, font=f, fill=(0, 0, 0, 200), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 200))
        s = s.filter(ImageFilter.GaussianBlur(12)); d = ImageDraw.Draw(s)
        for t, f, y in (('wann.jelasin', F3, .235), ('ikuti buat penjelasan lainnya', F4, .295)): d.text((W / 2, H * y), t, font=f, fill=(255, 255, 255, 255), anchor='mm')
        _c['end'] = s
    return _c['end']
def draw(im, t):
    for a, b, x, full in CAP:
        if a <= t < b: o = cap(x, full); im.paste(o, (0, int(H * CY) - 90), o); break
    for a, b, x in LAB:
        if a <= t < b:
            o = pill(x); k = min(1.0, (t - a) / .16); k = 1 - (1 - k) ** 3; k = .6 + .4 * k
            if k < 1: o = o.resize((int(o.width * k), int(o.height * k)), Image.LANCZOS)
            im.paste(o, ((W - o.width) // 2, int(H * (.335 if x.startswith('Katup') else LY)) - o.height // 2), o)
    if t >= T0:
        k = min(1, (t - T0) / .4); o = endcard(); im = Image.blend(im, Image.new('RGB', im.size), .30 * k); o2 = o.copy(); o2.putalpha(o.getchannel('A').point(lambda v: int(v * k))); im.paste(o2, (0, 0), o2)
    return im
if __name__ == '__main__':
    if sys.argv[1] == 'still': draw(Image.open(sys.argv[2]).convert('RGB').resize((W, H), Image.LANCZOS), float(sys.argv[3])).save(sys.argv[4]); sys.exit()
    if sys.argv[1] == 'list': print(len(CAP), LAB, T0, sorted(round(b - a, 2) for a, b, *_ in CAP)[:6]); sys.exit()
    src, out = sys.argv[1:3]
    r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', 'scale=in_color_matrix=bt709,format=rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', HERE + '/vo_proc.wav', '-af', f'adelay={int(OFFSET * 1000)}:all=1,apad=whole_dur={DUR}', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', str(DUR), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    n = 0
    while True:
        b = r.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        p.stdin.write(draw(Image.frombytes('RGB', (W, H), b), n / FPS).tobytes()); n += 1
    p.stdin.close(); p.wait(); print('FINAL', n, 'frame, harusnya', LAST)
