#!/bin/bash
# naga_full versi paralel: 4 proses Blender, frame dibagi selang-seling. Pengaman: pod mati paling lambat 03:27 UTC 23 Des 2026.
curl -sfL $RAW/jobs/naga_siap.sh -o /workspace/siap.sh && . /workspace/siap.sh
K=4; END=$(date -u -d '2026-12-23 03:27:00' +%s)
( sleep $(( END-$(date +%s) )); st "BATAS WAKTU"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1 ) &
st "naga_full mulai paralel $K"; rm -rf frames; mkdir frames; S=$(date +%s); LAST=$(python3 kitjob.py | cut -d' ' -f2)
nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader -l 20 > $WWW/gpu.txt 2>&1 & G=$!
LIM=$(( END-600-$(date +%s) )); PS=""
for k in $(seq 1 $K); do
  timeout $LIM /workspace/bl53/blender -b --python-exit-code 1 --python naga_video.py -- anim 1080 1920 48 $J/frames $k $LAST $K > $WWW/render$k.log 2>&1 & PS="$PS $!"
done
( while true; do echo "$(ls frames | wc -l)/$LAST frame, $(( $(date +%s)-S ))s, load $(cut -d' ' -f1 /proc/loadavg)" > $WWW/progress.txt; sleep 15; done ) & W=$!
wait $PS
find frames -size -20k -delete
N=$(ls frames | wc -l); st "render $N/$LAST frame $(( $(date +%s)-S ))s"
if [ "$N" -lt "$LAST" ]; then LIM=$(( END-420-$(date +%s) )); [ $LIM -gt 60 ] && timeout $LIM /workspace/bl53/blender -b --python-exit-code 1 --python naga_video.py -- anim 1080 1920 48 $J/frames 1 $LAST 1 > $WWW/render5.log 2>&1; N=$(ls frames | wc -l); st "susulan $N/$LAST"; fi
kill $W $G
if [ "$N" -ge "$LAST" ]; then
  ffmpeg -y -v error -framerate 30 -i frames/f_%05d.png -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $WWW/master.mp4 \
   && python3 finish.py $WWW/master.mp4 $WWW/final.mp4 >> $WWW/status.txt 2>&1 && st "FINAL DONE" || st "ERROR finish"
else tail -30 $WWW/render1.log > $WWW/err.txt; st "ERROR render"; fi
for i in $(seq 1 40); do [ -f $WWW/../selesai ] && break; grep -q 'GET /final.mp4 HTTP/1.[01]" 200' /workspace/http.log 2>/dev/null && { sleep 240; break; }; sleep 30; done
st "AUTOSTOP"; runpodctl stop pod "$RUNPOD_POD_ID" >> $WWW/status.txt 2>&1
