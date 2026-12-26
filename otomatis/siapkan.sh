#!/bin/bash
# siapkan.sh <folder_job>: isi scene/ dengan kit + scene contoh terbaru (walet)
set -e
R=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$1/scene"; [ -z "$(ls -A "$1/scene")" ] || { echo "scene/ sudah ada isinya"; exit 1; }
cp -r "$R/otomatis/antrian/walet/scene/." "$1/scene/"; cd "$1/scene"; mv walet_video.py contoh.py
sed -i "s/^NAME=.*/NAME=$(basename "$(dirname "$PWD")")/; s/^SCENE=.*/SCENE=video.py/" job.env; : > cuts.txt; : > labels.txt
echo "siap: tulis video.py, cuts.txt, labels.txt; hapus contoh.py kalau selesai"
