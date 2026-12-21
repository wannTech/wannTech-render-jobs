#!/bin/bash
# Dipanggil runner: bash job.sh "<trigger>". Trigger: "prep <nama> <url_mp3>" atau "render <nama>".
set -o pipefail
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
read -r MODE NAME URL X <<< "$1"
# Matikan pod sendiri: tunggu file hasil diunduh (GET .. 200 di log http), maks 20 menit, lalu stop (bukan terminate).
autostop(){
  for i in $(seq 1 40); do ok=1
    for f in "$@"; do grep -q "GET /$f HTTP/1.[01]\" 200" /workspace/http.log 2>/dev/null || ok=0; done
    [ $ok = 1 ] && { st "AUTOSTOP diunduh, stop 60 dtk lagi"; sleep 60; break; }; sleep 30
  done
  st "AUTOSTOP stop pod $RUNPOD_POD_ID"
  runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1 || \
  curl -s -H "Content-Type: application/json" -H "Authorization: Bearer $RUNPOD_API_KEY" https://api.runpod.io/graphql \
    -d "{\"query\":\"mutation { podStop(input: {podId: \\\"$RUNPOD_POD_ID\\\"}) { id desiredStatus } }\"}" >> $WWW/status.txt 2>&1
}
J=/workspace/jobs/$NAME; mkdir -p $J; cd $J
if [ "$MODE" = prep ]; then
  curl -sfL "$URL" -o vo.mp3 || { st "ERROR unduh VO"; exit 1; }
  cp vo.mp3 $WWW/vo.mp3
  pip install -q faster-whisper >/dev/null 2>&1 || pip install -q --break-system-packages faster-whisper >/dev/null 2>&1
  python3 - <<'PY' && cp vo.srt $WWW/vo.srt && st "PREP DONE"
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cuda", compute_type="float16")
import subprocess, numpy as np
pcm = subprocess.run(["ffmpeg","-v","error","-i","vo.mp3","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32)/32768.0
segs, _ = m.transcribe(audio, language="id", word_timestamps=True, vad_filter=False)
f = lambda t: "%02d:%02d:%02d,%03d" % (t//3600, t%3600//60, int(t%60), int(round((t-int(t))*1000)) % 1000)
out = []; i = 0
for s in segs:
    for w in s.words:
        i += 1; out.append(f"{i}\n{f(w.start)} --> {f(w.end)}\n{w.word.strip()}\n")
open("vo.srt", "w").write("\n".join(out))
PY
elif [ "$MODE" = sh ]; then                                     # sh <nama>: jalankan jobs/<nama>.sh (unduh aset dll.), hasil di $WWW
  curl -sfL $RAW/jobs/$NAME.sh -o /workspace/$NAME.sh && WWW=$WWW RAW=$RAW bash /workspace/$NAME.sh
elif [ "$MODE" = stills ]; then                                 # stills <nama> <t1,t2,...>: cek tampilan di GPU, lembar kontak di /sheet.jpg
  curl -sfL $RAW/jobs/$NAME.tar.gz -o job.tgz && tar -xzf job.tgz || { st "ERROR unduh job"; exit 1; }
  pip install -q pillow numpy >/dev/null 2>&1 || pip install -q --break-system-packages pillow numpy >/dev/null 2>&1
  if [ ! -x /workspace/bl53/blender ]; then
    V=$(curl -fsSL https://download.blender.org/release/Blender5.3/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
    curl -fsSL https://download.blender.org/release/Blender5.3/$V | tar xJ -C /workspace && mv /workspace/blender-5.3*-linux-x64 /workspace/bl53 || { st "ERROR blender"; exit 1; }
  fi
  SCENE=$(grep '^SCENE=' job.env | cut -d= -f2); SPP=$(grep '^SPP=' job.env | cut -d= -f2)
  ENGINE=$(grep '^ENGINE=' job.env | cut -d= -f2); [ -z "$ENGINE" ] && ENGINE=CYCLES
  rm -rf $J/stills; S=$(date +%s)
  KIT_ENGINE=$ENGINE KIT_DEVICE=GPU KIT_FMT=PNG /workspace/bl53/blender -b --python-exit-code 1 --python $SCENE -- still 1080 1920 $SPP $J/stills ${URL//,/ } > $WWW/stills.log 2>&1
  python3 - "$J/stills" "$WWW" <<'PY'
import sys, glob, os
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/t_*.png')); W = 270; H = 480; cols = 6; rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * W, rows * (H + 20)), (20, 20, 20)); d = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); x = (i % cols) * W; y = (i // cols) * (H + 20)
    S.paste(im.resize((W, H)), (x, y + 20)); d.text((x + 4, y + 4), os.path.basename(f)[2:7].lstrip('0') + 'cs', fill=(255, 255, 0))
    im.resize((540, 960)).save(os.path.join(sys.argv[2], 'still_' + os.path.basename(f)[2:7] + '.jpg'), quality=88)
S.save(os.path.join(sys.argv[2], 'sheet.jpg'), quality=88)
PY
  st "STILLS DONE $(ls $J/stills | wc -l) $(( $(date +%s)-S ))s"
  ( sleep 1500; tail -n 1 $WWW/status.txt | grep -q "STILLS DONE" && { st "IDLE STOP"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1; } ) &   # pod nganggur 25 menit -> stop
elif [ "$MODE" = render ]; then
  curl -sfL $RAW/jobs/$NAME.tar.gz -o job.tgz && tar -xzf job.tgz || { st "ERROR unduh job"; exit 1; }
  pip install -q pillow numpy >/dev/null 2>&1 || pip install -q --break-system-packages pillow numpy >/dev/null 2>&1
  if [ ! -x /workspace/bl53/blender ]; then
    V=$(curl -fsSL https://download.blender.org/release/Blender5.3/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
    curl -fsSL https://download.blender.org/release/Blender5.3/$V | tar xJ -C /workspace && mv /workspace/blender-5.3*-linux-x64 /workspace/bl53 || { st "ERROR blender"; exit 1; }
  fi
  st "blender $(ls /workspace/bl53/blender >/dev/null && echo ok)"
  SCENE=$(grep '^SCENE=' job.env | cut -d= -f2); SPP=$(grep '^SPP=' job.env | cut -d= -f2)
  ENGINE=$(grep '^ENGINE=' job.env | cut -d= -f2); [ -z "$ENGINE" ] && ENGINE=CYCLES; st "engine $ENGINE"
  LAST=$(python3 -c 'from kitjob import LAST; print(LAST)'); [ -n "$URL" ] && LAST=$URL   # render <nama> <jumlah_frame> = tes pendek
  FR=$J/frames; rm -rf $FR; mkdir -p $FR; S=$(date +%s)
  KIT_ENGINE=$ENGINE KIT_DEVICE=GPU KIT_FMT=PNG KIT_PERSIST=1 /workspace/bl53/blender -b --python-exit-code 1 --python $SCENE -- anim 1080 1920 $SPP $FR 1 $LAST 1 > $WWW/render.log 2>&1 &
  P=$!
  while kill -0 $P 2>/dev/null; do echo "$(ls $FR | wc -l)/$LAST frame, $(( $(date +%s)-S ))s" > $WWW/progress.txt; sleep 15; done
  N=$(ls $FR | wc -l); st "render $N/$LAST frame $(( $(date +%s)-S ))s"
  cp $FR/f_00001.png $WWW/sample_first.png 2>/dev/null
  grep -m1 "GPU device\|ENGINE" $WWW/render.log >> $WWW/status.txt
  for k in 0.15 0.5 0.85; do i=$(python3 -c "print('%05d' % max(1,int($N*$k)))"); cp $FR/f_$i.png $WWW/sample_$k.png 2>/dev/null; done
  if [ -n "$URL" ]; then
    ffmpeg -y -v error -framerate 30 -i $FR/f_%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 $WWW/test.mp4 && st "TEST DONE $N frame" || st "ERROR test"
    autostop test.mp4
  else
    [ "$N" -ge "$LAST" ] && python3 captions.py clean $FR $WWW/master.mp4 && st "RENDER DONE $NAME" || { st "ERROR render $NAME"; autostop __tunggu_20_menit__; exit 1; }
    if [ -f vo_proc_url.txt ]; then                              # VO sudah diproses (words.json dari ASR): langsung finishing
      curl -sfL "$(cat vo_proc_url.txt)" -o vo_proc.mp3 && ffmpeg -y -v error -i vo_proc.mp3 -ar 48000 -ac 1 vo_proc.wav \
        && python3 finish.py $WWW/master.mp4 $WWW/final.mp4 > $WWW/finish.log 2>&1 && st "FINAL DONE $NAME" || st "ERROR finish $NAME"
      autostop final.mp4 master.mp4
    elif [ -f vo_url.txt ]; then                                   # finishing di pod: VO + caption + kartu penutup
      curl -sfL "$(cat vo_url.txt)" -o vo.mp3 && cp words.json words.keep && python3 srt_words.py vo.mp3 vo.srt script.txt > $WWW/srt_words.log 2>&1 \
        && cp words.keep words.json && python3 finish.py $WWW/master.mp4 $WWW/final.mp4 > $WWW/finish.log 2>&1 && st "FINAL DONE $NAME" || st "ERROR finish $NAME"
      autostop final.mp4 master.mp4
    else
      autostop master.mp4
    fi
  fi
fi
