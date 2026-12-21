"""make_face.py - tekstur muka Wann gaya mainan (dilukis 2D, latar transparan). Lapisan: mata (buka/tutup/senang/kaget),
mulut (senyum/buka/O/datar), dasar (pipi merona). Proyeksi depan: u = 0.5 + x/(2*SPAN), v = 0.5 + z/(2*SPAN)."""
from PIL import Image, ImageDraw, ImageFilter
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'face'; os.makedirs(OUT, exist_ok=True)
N = 1024; SS = 2; S = N * SS
INK = (38, 24, 20, 255); WHITE = (252, 250, 246, 255); IRIS = (74, 42, 22, 255); PUP = (14, 10, 9, 255)
MOUTH = (110, 30, 32, 255); TONGUE = (226, 108, 106, 255); TEETH = (252, 250, 244, 255); BLUSH = (236, 120, 100, 120)
EX = 0.205; EY = 0.565          # posisi mata (u offset, v)
def P(u, v): return (u * S, (1 - v) * S)
def box(u0, v0, u1, v1): x0, y0 = P(u0, v1); x1, y1 = P(u1, v0); return [x0, y0, x1, y1]
def new(): return Image.new('RGBA', (S, S), (0, 0, 0, 0))
def save(im, name): im.resize((N, N), Image.LANCZOS).save(f'{OUT}/{name}.png')
LW = int(0.010 * S)

def brows(d, up=0.0, tilt=0.0, frown=False):
    for s in (-1, 1):
        cu = 0.5 + s * EX; v = EY + 0.165 + up
        pts = []
        for i in range(13):
            t = i / 12; u = cu - 0.085 + 0.17 * t
            dv = 0.018 * (1 - (2 * t - 1) ** 2) + (tilt * (t - 0.5) * s * -1 if True else 0)
            pts.append(P(u, v + dv))
        d.line(pts, fill=INK, width=int(0.022 * S), joint='curve')
        for p in (pts[0], pts[-1]): r = 0.011 * S; d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=INK)

def eyes_open(name, look=(0, 0), big=1.0, up=0.0, tilt=0.0):
    im = new(); d = ImageDraw.Draw(im)
    for s in (-1, 1):
        cu = 0.5 + s * EX; w, h = 0.098 * big, 0.125 * big
        d.ellipse(box(cu - w - 0.006, EY - h - 0.006, cu + w + 0.006, EY + h + 0.006), fill=INK)
        d.ellipse(box(cu - w, EY - h, cu + w, EY + h), fill=WHITE)
        iu, iv = cu + look[0] * 0.022, EY - 0.010 + look[1] * 0.02; ir = 0.070 * big
        d.ellipse(box(iu - ir, iv - ir * 1.12, iu + ir, iv + ir * 1.12), fill=IRIS)
        pr = 0.034 * big; d.ellipse(box(iu - pr, iv - pr * 1.12, iu + pr, iv + pr * 1.12), fill=PUP)
        hr = 0.021 * big; hu, hv = iu - 0.020 * big, iv + 0.030 * big
        d.ellipse(box(hu - hr, hv - hr, hu + hr, hv + hr), fill=(255, 255, 255, 255))
        hr2 = 0.008 * big; d.ellipse(box(iu + 0.020 * big - hr2, iv - 0.026 * big - hr2, iu + 0.020 * big + hr2, iv - 0.026 * big + hr2), fill=(255, 255, 255, 235))
        # kelopak atas tipis
        d.arc(box(cu - w - 0.006, EY - h - 0.006, cu + w + 0.006, EY + h + 0.006), 200, 340, fill=INK, width=int(0.016 * S))
    brows(d, up, tilt); save(im, name)

def eyes_closed(name, happy=False):
    im = new(); d = ImageDraw.Draw(im)
    for s in (-1, 1):
        cu = 0.5 + s * EX
        if happy:   # ^ ^
            d.arc(box(cu - 0.08, EY - 0.09, cu + 0.08, EY + 0.07), 200, 340, fill=INK, width=int(0.022 * S))
        else:       # garis lengkung ke bawah (merem)
            d.arc(box(cu - 0.08, EY - 0.06, cu + 0.08, EY + 0.035), 20, 160, fill=INK, width=int(0.020 * S))
    brows(d, 0.01 if happy else -0.01); save(im, name)

MV = 0.285
def mouth(name, kind):
    im = new(); d = ImageDraw.Draw(im)
    if kind == 'senyum':
        d.arc(box(0.5 - 0.085, MV - 0.030, 0.5 + 0.085, MV + 0.070), 25, 155, fill=INK, width=int(0.018 * S))
    elif kind == 'datar':
        d.line([P(0.47, MV + 0.02), P(0.53, MV + 0.02)], fill=INK, width=int(0.016 * S))
    elif kind in ('buka', 'lebar'):
        h = 0.075 if kind == 'lebar' else 0.050; w = 0.085 if kind == 'lebar' else 0.065
        c = MV + 0.02
        d.chord(box(0.5 - w, c - h, 0.5 + w, c + h), 0, 180, fill=INK)
        d.chord(box(0.5 - w + 0.010, c - h + 0.010, 0.5 + w - 0.010, c + h - 0.010), 0, 180, fill=MOUTH)
        d.ellipse(box(0.5 - w * 0.55, c - h + 0.012, 0.5 + w * 0.55, c - h * 0.35), fill=TONGUE)
        d.rectangle(box(0.5 - w + 0.020, c - 0.020, 0.5 + w - 0.020, c - 0.006), fill=TEETH)
    elif kind == 'o':
        d.ellipse(box(0.5 - 0.040, MV - 0.045, 0.5 + 0.040, MV + 0.040), fill=INK)
        d.ellipse(box(0.5 - 0.030, MV - 0.035, 0.5 + 0.030, MV + 0.030), fill=MOUTH)
        d.ellipse(box(0.5 - 0.020, MV - 0.035, 0.5 + 0.020, MV - 0.008), fill=TONGUE)
    save(im, name)

def base():
    im = new(); d = ImageDraw.Draw(im)
    for s in (-1, 1):
        cu = 0.5 + s * 0.30; d.ellipse(box(cu - 0.065, 0.38 - 0.035, cu + 0.065, 0.38 + 0.035), fill=BLUSH)
    im = im.filter(ImageFilter.GaussianBlur(0.012 * S)); save(im, 'pipi')

eyes_open('mata_buka'); eyes_open('mata_kaget', big=1.12, up=0.03); eyes_open('mata_kiri', look=(-1, 0))
eyes_closed('mata_merem'); eyes_closed('mata_senang', happy=True)
for k in ('senyum', 'datar', 'buka', 'lebar', 'o'): mouth('mulut_' + k, k)
base()
# lembar cek
sheet = Image.new('RGBA', (N * 4 // 4, N // 4 * 3), (200, 150, 110, 255))
names = ['mata_buka', 'mata_kaget', 'mata_merem', 'mata_senang', 'mulut_senyum', 'mulut_buka', 'mulut_lebar', 'mulut_o']
for i, n in enumerate(names):
    t = Image.open(f'{OUT}/{n}.png').resize((N // 4, N // 4)); p = Image.open(f'{OUT}/pipi.png').resize((N // 4, N // 4))
    x, y = (i % 4) * N // 4, (i // 4) * N // 4
    sheet.alpha_composite(p, (x, y)); sheet.alpha_composite(t, (x, y))
sheet.convert('RGB').save(f'{OUT}/_cek.jpg')
