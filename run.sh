#!/bin/bash
# Loop: tiap 20 detik cek file "trigger" di repo. Kalau isinya berubah -> render job.py.
W=/workspace; WWW=$W/www; mkdir -p $WWW $W/frames
cd $WWW && nohup python3 -m http.server 8888 >/dev/null 2>&1 &
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
exec > >(tee -a $WWW/log.txt) 2>&1
REPO=https://raw.githubusercontent.com/wannTech/wannTech-render-jobs/main
st "start"; nvidia-smi --query-gpu=name,driver_version --format=csv,noheader >> $WWW/status.txt
ls -l /usr/lib/x86_64-linux-gnu/libcuda* /usr/lib64/libcuda* 2>&1 | head >> $WWW/status.txt
apt-get update -qq && apt-get install -y -qq ffmpeg libxi6 libxkbcommon0 libsm6 libxrender1 libgl1 libegl1 >/dev/null; st "deps ok"
if [ ! -x $W/blender/blender ]; then curl -sfL https://download.blender.org/release/Blender4.2/blender-4.2.5-linux-x64.tar.xz | tar xJ -C $W && mv $W/blender-4.2.5-linux-x64 $W/blender; fi
st "blender ok"
curl -sfL $REPO/diag.py -o $W/diag.py && $W/blender/blender -b -P $W/diag.py 2>&1 | grep -E "DIAG|CUDA|OptiX|cuda" | head -20 >> $WWW/status.txt
LAST=""
while true; do
  T=$(curl -sfL "$REPO/trigger?$(date +%s)" || echo "")
  if [ -n "$T" ] && [ "$T" != "$LAST" ]; then
    LAST="$T"; st "JOB $T"; rm -rf $W/frames/* $WWW/result.mp4 $WWW/progress.txt
    curl -sfL "$REPO/job.py?$(date +%s)" -o $W/job.py || { st "ERROR job.py"; continue; }
    S=$(date +%s)
    $W/blender/blender -b -P $W/job.py -a 2>&1 | grep --line-buffered -E "GPUs|NO GPU|Fra:|Error|DIAG" | while read l; do echo "$l" > $WWW/progress.txt; case "$l" in *GPUs*|*"NO GPU"*|*Error*) st "$l";; esac; done
    st "render selesai $(( $(date +%s)-S ))s"
    ffmpeg -y -loglevel error -framerate 24 -i $W/frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 $WWW/result.mp4 && st "DONE $T" || st "ERROR ffmpeg $T"
  fi
  sleep 20
done
