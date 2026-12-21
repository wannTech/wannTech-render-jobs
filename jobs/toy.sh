#!/bin/bash
# contoh 5 detik Wann gaya mainan: unduh aset + Blender, render EEVEE, encode, autostop setelah diunduh
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
J=/workspace/toy; mkdir -p $J /workspace/assets; cd $J
curl -sfL $RAW/jobs/toy.tar.gz -o toy.tgz && tar xzf toy.tgz || { st "ERROR toy tar"; exit 1; }
if [ ! -d /workspace/assets/nature/glTF ]; then
  curl -sfL -A Mozilla/5.0 https://opengameart.org/sites/default/files/stylized_nature_megakitstandard.zip -o /workspace/nat.zip && unzip -q -o /workspace/nat.zip -d /workspace/assets/nature
fi
st "aset $(ls /workspace/assets/nature/glTF | wc -l)"
if [ ! -x /workspace/bl53/blender ]; then
  V=$(curl -fsSL https://download.blender.org/release/Blender5.3/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
  curl -fsSL https://download.blender.org/release/Blender5.3/$V | tar xJ -C /workspace && mv /workspace/blender-5.3*-linux-x64 /workspace/bl53
fi
st "blender ok"; rm -rf frames; mkdir frames
WJ_GPU=1 WJ_ASSETS=/workspace/assets /workspace/bl53/blender -b --python-exit-code 1 --python toy_scene.py -- anim $J/frames 1080 1920 64 > $WWW/toy.log 2>&1 || { st "ERROR render"; tail -30 $WWW/toy.log > $WWW/toy_err.txt; }
st "frames $(ls frames | wc -l)"
ffmpeg -v error -y -framerate 30 -i frames/f_%04d.png -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -movflags +faststart $WWW/toy.mp4
for f in 0030 0075 0110 0140; do cp frames/f_$f.png $WWW/toy_$f.png 2>/dev/null; done
st "TOY DONE"
for i in $(seq 1 40); do grep -q 'GET /toy.mp4 HTTP/1.[01]" 200' /workspace/http.log 2>/dev/null && { sleep 60; break; }; sleep 30; done
st "AUTOSTOP"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1
