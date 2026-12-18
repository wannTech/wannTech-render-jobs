#!/bin/bash
# Runner v3: tiap 30 detik cek commit terbaru repo (git ls-remote, tanpa cache).
# Kalau isi file "trigger" berubah -> jalankan job.sh dari commit itu. Hasil disajikan di port 8888 (/workspace/www).
W=/workspace; WWW=$W/www; mkdir -p $WWW
cd $WWW && nohup python3 -m http.server 8888 >$W/http.log 2>&1 &
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
exec > >(tee -a $WWW/log.txt) 2>&1
REPO=https://github.com/wannTech/wannTech-render-jobs
st "start"; nvidia-smi --query-gpu=name,driver_version --format=csv,noheader >> $WWW/status.txt
apt-get update -qq && apt-get install -y -qq ffmpeg git libxi6 libxkbcommon0 libsm6 libxrender1 libgl1 libegl1 >/dev/null; st "deps ok"
LAST=""
while true; do
  SHA=$(git ls-remote $REPO HEAD 2>/dev/null | cut -f1)
  if [ -n "$SHA" ]; then
    RAW=https://raw.githubusercontent.com/wannTech/wannTech-render-jobs/$SHA
    T=$(curl -sfL $RAW/trigger || echo "")
    if [ -n "$T" ] && [ "$T" != "$LAST" ]; then
      LAST="$T"; st "JOB $T ($SHA)"
      curl -sfL $RAW/job.sh -o $W/job.sh && (cd $W && RAW=$RAW WWW=$WWW bash $W/job.sh "$T"; st "EXIT $? $T")
    fi
  fi
  sleep 30
done
