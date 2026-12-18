#!/bin/bash
# Auto render: dipanggil sebagai start command pod RunPod.
W=/workspace; WWW=$W/www; mkdir -p $WWW $W/frames
cd $WWW && nohup python3 -m http.server 8888 >/dev/null 2>&1 &
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
exec > >(tee -a $WWW/log.txt) 2>&1
st "start"; nvidia-smi --query-gpu=name,driver_version --format=csv,noheader >> $WWW/status.txt
REPO=https://raw.githubusercontent.com/wannTech/wannTech-render-jobs/main
curl -sfL $REPO/job.py -o $W/job.py || { st "ERROR: gagal ambil job.py"; sleep infinity; }
apt-get update -qq && apt-get install -y -qq ffmpeg libxi6 libxkbcommon0 libsm6 libxrender1 libgl1 >/dev/null
st "deps ok"
if [ ! -x $W/blender/blender ]; then
  curl -sfL https://download.blender.org/release/Blender4.2/blender-4.2.5-linux-x64.tar.xz | tar xJ -C $W && mv $W/blender-4.2.5-linux-x64 $W/blender
fi
st "blender ok"
$W/blender/blender -b -P $W/job.py -a 2>&1 | grep --line-buffered -E "GPUs|NO GPU|Fra:|Error" | while read l; do echo "$l" > $WWW/progress.txt; case "$l" in *GPUs*|*"NO GPU"*|*Error*) st "$l";; esac; done
st "render selesai"
ffmpeg -y -loglevel error -framerate 24 -i $W/frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 $WWW/result.mp4 && st "DONE result.mp4" || st "ERROR ffmpeg"
sleep infinity
