#!/bin/bash
# tes tampilan + kecepatan di GPU: 12 gambar 1080x1920 + 40 frame. Pod mati sendiri kalau nganggur 25 menit.
curl -sfL $RAW/jobs/walet_siap.sh -o /workspace/siap.sh && . /workspace/siap.sh
rm -rf tes tesa; S=$(date +%s)
/workspace/bl53/blender -b --python-exit-code 1 --python walet_video.py -- still 1080 1920 48 $J/tes 1.2 4.7 14.5 16.0 22.4 25.0 30.6 34.4 46.1 56.05 69.0 72.5 79.0 86.0 > $WWW/tes.log 2>&1 || { st "ERROR tes"; tail -30 $WWW/tes.log > $WWW/err.txt; }
st "gambar $(ls tes | wc -l) $(( $(date +%s)-S ))s"
python3 - "$J/tes" "$WWW" <<'P'
import sys,glob,os
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); S=Image.new('RGB',(7*360,2*640))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); S.paste(im.resize((360,640)),(i%7*360,i//7*640)); im.save(os.path.join(sys.argv[2],os.path.basename(f)[:-4]+'.jpg'),quality=90)
S.save(sys.argv[2]+'/sheet.jpg',quality=85)
P
S=$(date +%s); /workspace/bl53/blender -b --python-exit-code 1 --python walet_video.py -- anim 1080 1920 48 $J/tesa 2360 2399 1 > $WWW/tesa.log 2>&1
st "TES DONE $(ls tesa | wc -l) frame $(( $(date +%s)-S ))s"; grep 'FRAME\|ANIM' $WWW/tesa.log >> $WWW/status.txt
( sleep 1500; grep -q "walet_full" $WWW/status.txt || { st "IDLE STOP"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1; } ) &
