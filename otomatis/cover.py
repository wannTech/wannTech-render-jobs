"""cover.py <video_polos.mp4> <detik> "<baris 1>" "<baris 2>" <keluaran.jpg> [y_judul] - gambar sampul 1080x1920"""
import subprocess, sys, glob
from PIL import Image, ImageDraw, ImageFont
master, t, l1, l2, out = sys.argv[1:6]
top = int(sys.argv[6]) if len(sys.argv) > 6 else 1190
subprocess.run(['ffmpeg','-v','error','-y','-ss',t,'-i',master,'-frames:v','1','cover_raw.png'], check=True)
im = Image.open('cover_raw.png').convert('RGB').resize((1080, 1920))
g = Image.new('L', (1, 1920))
g.putdata([int(min(max((y - top + 190) / 420, 0), 1) * 183) for y in range(1920)])
im.paste((0, 0, 0), (0, 0), g.resize((1080, 1920)))
F = (glob.glob('/usr/share/fonts/**/Anton-Regular.ttf', recursive=True) + glob.glob('**/Baloo2.ttf', recursive=True))[0]
d = ImageDraw.Draw(im); y = top
for text, col, s in ((l1.upper(), (255, 255, 255), 150), (l2.upper(), (255, 212, 40), 190)):
    while ImageFont.truetype(F, s).getlength(text) > 940: s -= 2
    f = ImageFont.truetype(F, s); b = d.textbbox((0, 0), text, font=f)
    x = (1080 - b[2] + b[0]) / 2 - b[0]
    d.text((x + 5, y - b[1] + 7), text, font=f, fill=(0, 0, 0), stroke_width=8, stroke_fill=(0, 0, 0))
    d.text((x, y - b[1]), text, font=f, fill=col, stroke_width=3, stroke_fill=(0, 0, 0))
    y += b[3] - b[1] + 34
im.save(out, quality=94); print(out, im.size, 'judul selesai di y =', y - 34)
