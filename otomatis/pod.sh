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
# unduhan Blender dulu putus 2x di tengah jalan (30-31 Des 2026): simpan ke file, sambung dari titik putus, maks 6 percobaan
BU=${WJ_BLURL:-https://download.blender.org/release/Blender5.3}; BOK=""
for i in 1 2 3 4 5 6; do
  [ -n "$V" ] || V=$(curl -fsSL -m 60 $BU/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
  if [ -n "$V" ]; then curl -fsSL -C - --connect-timeout 20 --speed-limit 50000 --speed-time 30 $BU/$V -o $W/bl.tar.xz; R=$?
    if [ $R = 0 ]; then tar xJf $W/bl.tar.xz -C $W && mv $W/blender-5.3*-linux-x64 $W/bl53 && { BOK=1; break; }; rm -rf $W/bl.tar.xz $W/blender-5.3*-linux-x64; fi
  else R=daftar; fi
  st "blender percobaan $i gagal (kode $R)"; sleep ${WJ_JEDABL:-5}
done
rm -f $W/bl.tar.xz; [ -n "$BOK" ] || gagal "blender"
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
# cicilan: frame dari render sebelumnya yang kehabisan waktu (dipakai cuma kalau adegannya persis sama)
SIDIK=$(cd $J/scene && find . -type f ! -name '*.pyc' | LC_ALL=C sort | xargs md5sum | md5sum | cut -c1-12)
if [ -f cicil.txt ] && [ "$(head -1 cicil.txt)" = "$SIDIK" ]; then
  mkdir -p cic && curl -sfL --retry 5 https://github.com/wannTech/wannTech-render-jobs/releases/download/video-$WJ_SLUG/$WJ_SLUG-cicil.mp4 -o cic.mp4 && ffmpeg -v error -y -i cic.mp4 -pix_fmt rgb24 cic/%05d.png \
    && [ "$(ls cic | wc -l)" = "$(tail -n +2 cicil.txt | wc -l)" ] && { i=0; tail -n +2 cicil.txt | while read -r f; do i=$((i+1)); mv cic/$(printf %05d $i).png frames/$f; done; }
  st "nerusin cicilan $(ls frames | wc -l)/$LAST frame"
fi
# pakai.txt (sidik adegan + daftar frame): ambil frame yang masih bagus dari video polos render sebelumnya di Release, sisanya dirender
if [ -f pakai.txt ] && [ "$(head -1 pakai.txt)" = "$SIDIK" ]; then
  mkdir -p pol && curl -sfL --retry 5 https://github.com/wannTech/wannTech-render-jobs/releases/download/video-$WJ_SLUG/$WJ_SLUG-polos.mp4 -o pol.mp4 \
    && ffmpeg -v error -y -i pol.mp4 -vf scale=in_color_matrix=bt709:in_range=tv,format=rgb24 -compression_level 1 pol/f_%05d.png && [ "$(ls pol | wc -l)" = "$LAST" ] || gagal "frame lama"
  tail -n +2 pakai.txt | while read -r f; do [ -f frames/$f ] || mv pol/$f frames/$f; done; rm -rf pol pol.mp4
  st "pakai frame lama $(ls frames | wc -l)/$LAST"
fi
sisa(){ echo $(( WJ_BATAS - 720 - $(date +%s) )); }   # 12 menit terakhir buat finishing + unduh
( while true; do echo "$(ls frames | wc -l)/$LAST frame, $(( $(date +%s)-S )) dtk" > $WWW/progress.txt; sleep 15; done ) & P=$!
# tiap ronde dijaga: 5 menit nggak nambah frame = macet, matiin prosesnya terus ulang dari frame terakhir. Dua ronde tanpa hasil = simpan yang ada.
KOSONG=0
for ronde in 1 2 3 4 5; do
  N0=$(ls frames | wc -l); [ "$N0" -ge "$LAST" ] && break; [ $(sisa) -gt 60 ] || break
  PS=""; for k in $(seq 1 $WJ_K); do timeout $(sisa) $B anim 1080 1920 $SPP $J/frames $k $LAST $WJ_K >> $WWW/render$k.log 2>&1 & PS="$PS $!"; done
  A=$N0; TA=$(date +%s); T0=$TA
  while kill -0 $PS 2>/dev/null; do
    sleep ${WJ_TIK:-10}; N=$(ls frames | wc -l); D=$(date +%s); [ "$N" -gt "$A" ] && { A=$N; TA=$D; }
    if [ $ronde = 1 ] && [ $((D-T0)) -gt ${WJ_LAMBAT:-420} ] && [ $((N-N0)) -lt 40 ] && [ "$N" -lt "$LAST" ]; then pkill -9 -f bl53; gagal "mesin lambat, push render.json lagi"; fi
    [ $((D-TA)) -gt ${WJ_MACET:-300} ] && { st "macet di $N/$LAST, ulang"; pkill -9 -f bl53; sleep 3; break; }
  done
  for i in 1 2 3 4 5 6 7 8 9 10; do kill -0 $PS 2>/dev/null || break; sleep 1; done   # jangan `wait`: proses yang nyangkut di driver nggak mati walau -9, dulu bikin 1177 frame hilang
  if kill -0 $PS 2>/dev/null; then st "proses nyangkut di kartu grafis, simpan yang ada"; break; fi
  find frames -size -${WJ_MINK:-20}k -delete
  [ "$(ls frames | wc -l)" -gt "$N0" ] && KOSONG=0 || KOSONG=$((KOSONG+1)); [ $KOSONG -ge 2 ] && break
done
kill $P; N=$(ls frames | wc -l); if [ "$N" -lt "$LAST" ]; then
  [ "$N" -ge 30 ] || gagal "cuma $N/$LAST frame"
  { echo "$SIDIK"; ls frames; } > $WWW/cicil.txt; mkdir -p urut; i=0; for f in $(ls frames); do i=$((i+1)); ln -sf $J/frames/$f urut/$(printf %05d $i).png; done
  ffmpeg -v error -y -framerate 30 -i urut/%05d.png -c:v libx264rgb -crf 8 -preset veryfast $WWW/cicil.mp4 && st "SEBAGIAN $N/$LAST" || gagal "cuma $N/$LAST frame"
  exit
fi
st "render beres $N frame"
ffmpeg -y -v error -framerate 30 -i frames/f_%05d.png -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart master.mp4 \
 && python3 finish.py master.mp4 final.mp4 >> $WWW/status.txt 2>&1 && mkdir -p cek && ffmpeg -v error -y -i final.mp4 -vf fps=1/4 cek/c_%03d.jpg && lembar "cek/c_*.jpg" cek.jpg \
 && mv master.mp4 final.mp4 cek.jpg $WWW/ && st "SELESAI penuh" || gagal "finishing"
