#!/bin/bash
# simpan hasil tahap $1 untuk job $2 dengan status $3, supaya sesi Claude bisa baca
set -e
echo "{\"tahap\": \"$1\", \"status\": \"$3\", \"run\": \"$GITHUB_RUN_ID\", \"commit\": \"$GITHUB_SHA\"}" > "$2/status_$1.json"
rm -f "$2"/vo_raw.wav "$2"/vo_t*.wav "$2"/vo_proc.wav
git config user.name otomatis; git config user.email otomatis@users.noreply.github.com
git add "$2"; git commit -qm "$1 $(basename "$2"): $3"
for i in 1 2 3 4; do git fetch -q --unshallow origin otomatis 2>/dev/null || true; git pull -q --rebase origin otomatis && git push -q origin HEAD:otomatis && exit 0; sleep 5; done; exit 1
