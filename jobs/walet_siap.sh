# dipakai walet_tes.sh & walet_full.sh: siapkan aset, Blender, folder job
st(){ echo "$(date -u +%H:%M:%S) $*" >> $WWW/status.txt; }
J=/workspace/walet; mkdir -p $J /workspace/assets; cd $J
curl -sfL $RAW/jobs/walet.tar.gz -o walet.tgz && tar xzf walet.tgz || { st "ERROR walet tar"; exit 1; }
curl -sfL $RAW/audio/walet.mp3 -o vo.mp3 && ffmpeg -v error -y -i vo.mp3 -ar 48000 -ac 1 vo_proc.wav || { st "ERROR suara"; exit 1; }
if [ ! -d /workspace/assets/nature/glTF ]; then
  curl -sfL -A Mozilla/5.0 https://opengameart.org/sites/default/files/stylized_nature_megakitstandard.zip -o /workspace/nat.zip && unzip -q -o /workspace/nat.zip -d /workspace/assets/nature
fi
st "aset $(ls /workspace/assets/nature/glTF 2>/dev/null | wc -l)"
pip install -q pillow numpy >/dev/null 2>&1 || pip install -q --break-system-packages pillow numpy >/dev/null 2>&1
if [ ! -x /workspace/bl53/blender ]; then
  V=$(curl -fsSL https://download.blender.org/release/Blender5.3/ | grep -o 'blender-5\.3\.[0-9]*-linux-x64\.tar\.xz' | sort -V | tail -1)
  curl -fsSL https://download.blender.org/release/Blender5.3/$V | tar xJ -C /workspace && mv /workspace/blender-5.3*-linux-x64 /workspace/bl53 || { st "ERROR blender"; exit 1; }
fi
export WJ_ASSETS=/workspace/assets KIT_ENGINE=EEVEE KIT_DEVICE=GPU KIT_PERSIST=1 WJ_VIEW=Standard
# pengaman biaya: pod mati paling lambat 120 menit sejak job walet pertama (batas $1)
if [ ! -f /workspace/walet_t0 ]; then
  date +%s > /workspace/walet_t0
  ( sleep 7200; st "BATAS WAKTU"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1 ) &
fi
END=$(( $(cat /workspace/walet_t0) + 7200 ))
