#!/bin/bash
# siapkan.sh <folder_job>: isi scene/ dengan kit + scene contoh terbaru (buah naga)
set -e
R=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$1/scene"; [ -z "$(ls -A "$1/scene")" ] || { echo "scene/ sudah ada isinya"; exit 1; }
tar xzf "$R/jobs/naga.tar.gz" -C "$1/scene"; cd "$1/scene"; rm -f words.json script.txt; mv naga_video.py contoh_naga.py
sed -i "s/^NAME=.*/NAME=$(basename "$(dirname "$PWD")")/; s/^SCENE=.*/SCENE=video.py/" job.env; : > cuts.txt; : > labels.txt
echo "siap: tulis video.py, cuts.txt, labels.txt; hapus contoh_naga.py kalau selesai"
