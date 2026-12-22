#!/bin/bash
# render penuh + caption + suara. Batas keras 150 menit; pod mati sendiri setelah hasil diunduh (maks 20 menit nunggu).
curl -sfL $RAW/jobs/naga_siap.sh -o /workspace/siap.sh && . /workspace/siap.sh
st "naga_full mulai"; rm -rf frames; mkdir frames; S=$(date +%s); LAST=$(python3 kitjob.py | cut -d' ' -f2)
timeout 9000 /workspace/bl53/blender -b --python-exit-code 1 --python naga_video.py -- anim 1080 1920 48 $J/frames 1 $LAST 1 > $WWW/render.log 2>&1 & P=$!
while kill -0 $P 2>/dev/null; do echo "$(ls frames | wc -l)/$LAST frame, $(( $(date +%s)-S ))s" > $WWW/progress.txt; sleep 15; done
N=$(ls frames | wc -l); st "render $N/$LAST frame $(( $(date +%s)-S ))s"
if [ "$N" -ge "$LAST" ]; then
  ffmpeg -y -v error -framerate 30 -i frames/f_%05d.png -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $WWW/master.mp4 \
   && python3 finish.py $WWW/master.mp4 $WWW/final.mp4 >> $WWW/status.txt 2>&1 && st "FINAL DONE" || st "ERROR finish"
else tail -30 $WWW/render.log > $WWW/err.txt; st "ERROR render"; fi
for i in $(seq 1 40); do grep -q 'GET /final.mp4 HTTP/1.[01]" 200' /workspace/http.log 2>/dev/null && { sleep 90; break; }; sleep 30; done
st "AUTOSTOP"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1
