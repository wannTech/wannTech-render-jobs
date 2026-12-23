#!/bin/bash
# Jalan di dalam pod RunPod. Hasil + status disajikan di port 8888; pod dihapus oleh render.py.
W=/workspace; WWW=$W/www; mkdir -p $WWW $W/assets; cd $WWW && nohup python3 -m http.server 8888 >$W/http.log 2>&1 &
sleep 1; st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }; gagal(){ st "GAGAL $*"; exit 1; }
st "mulai $WJ_MODE $WJ_SLUG"; nvidia-smi --query-gpu=name --format=csv,noheader >> $WWW/status.txt
apt-get update -qq && apt-get install -y -qq ffmpeg git unzip xz-utils libxi6 libxkbcommon0 libsm6 libxrender1 libgl1 libegl1 >/dev/null 2>&1
python3 -c 'import PIL, numpy' 2>/dev/null || pip install -q --break-system-packages pillow numpy >/dev/null 2>&1 || pip install -q pillow numpy >/dev/null 2>&1
mkdir -p $W/repo && curl -sfL --retry 5 https://codeload.github.com/wannTech/wannTech-render-jobs/tar.gz/$WJ_SHA | tar xz -C $W/repo --strip-components=1 || gagal "unduh repo"
J=$W/job; cp -r $W/repo/otomatis/antrian/$WJ_SLUG $J; cp -r $J/scene/. $J/ || gagal "folder scene kosong"; cd $J
ffmpeg -v error -y -i vo_proc.mp3 -ar 48000 -ac 1 vo_proc.wav || gagal "suara"
curl -sfL --retry 3 -A Mozilla/5.0 https://opengameart.org/sites/default/files/stylized_nature_megakitstandard.zip -o $W/nat.zip && unzip -q -o $W/nat.zip -d $W/assets/nature || gagal "aset"
V=$(curl -fsSL https://download.blender.org/release/Blender5.3/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
curl -fsSL --retry 3 https://download.blender.org/release/Blender5.3/$V | tar xJ -C $W && mv $W/blender-5.3*-linux-x64 $W/bl53 || gagal "blender"
export WJ_ASSETS=$W/assets KIT_ENGINE=EEVEE KIT_DEVICE=GPU KIT_FMT=PNG KIT_PERSIST=1 WJ_VIEW=Standard
SCENE=$(grep '^SCENE=' job.env | cut -d= -f2); SPP=$(grep '^SPP=' job.env | cut -d= -f2); B="$W/bl53/blender -b --python-exit-code 1 --python $SCENE --"
st "siap"
lembar(){ python3 - "$1" "$2" <<'PY'
import glob, sys
from PIL import Image
fs = sorted(glob.glob(sys.argv[1])); fs = fs if len(fs) <= 24 else [fs[int(i * (len(fs) - 1) / 23)] for i in range(24)]
S = Image.new('RGB', (6 * 270, -(-len(fs) // 6) * 480))
for i, f in enumerate(fs): S.paste(Image.open(f).convert('RGB').resize((270, 480)), (i % 6 * 270, i // 6 * 480))
S.save(sys.argv[2], quality=88)
PY
}
if [ "$WJ_MODE" = sampel ]; then
  $B still 1080 1920 $SPP $J/stills $WJ_DETIK > $WWW/render1.log 2>&1 && lembar "$J/stills/t_*.png" $WWW/sheet.jpg && st "SELESAI sampel" || gagal "sampel"
  exit
fi
LAST=$(python3 kitjob.py | cut -d' ' -f2); mkdir -p frames; PS=""; S=$(date +%s)
sisa(){ echo $(( WJ_BATAS - 720 - $(date +%s) )); }   # 12 menit terakhir buat finishing + unduh
for k in $(seq 1 $WJ_K); do timeout $(sisa) $B anim 1080 1920 $SPP $J/frames $k $LAST $WJ_K > $WWW/render$k.log 2>&1 & PS="$PS $!"; done
( while true; do echo "$(ls frames | wc -l)/$LAST frame, $(( $(date +%s)-S )) dtk" > $WWW/progress.txt; sleep 15; done ) & P=$!
wait $PS; find frames -size -20k -delete
[ "$(ls frames | wc -l)" -lt "$LAST" ] && [ $(sisa) -gt 60 ] && timeout $(sisa) $B anim 1080 1920 $SPP $J/frames 1 $LAST 1 >> $WWW/render1.log 2>&1
kill $P; N=$(ls frames | wc -l); [ "$N" -ge "$LAST" ] || gagal "cuma $N/$LAST frame"
st "render beres $N frame"
ffmpeg -y -v error -framerate 30 -i frames/f_%05d.png -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart master.mp4 \
 && python3 finish.py master.mp4 final.mp4 >> $WWW/status.txt 2>&1 && mkdir -p cek && ffmpeg -v error -y -i final.mp4 -vf fps=1/4 cek/c_%03d.jpg && lembar "cek/c_*.jpg" cek.jpg \
 && mv master.mp4 final.mp4 cek.jpg $WWW/ && st "SELESAI penuh" || gagal "finishing"
