#!/bin/bash
# cari satu folder job yang file $1-nya berubah di commit ini
set -e
mapfile -t F < <(git diff --name-only --diff-filter=AM HEAD^ HEAD -- "otomatis/antrian/*/$1")
[ ${#F[@]} = 1 ] || { echo "GAGAL: harus tepat 1 $1 per commit, ketemu ${#F[@]}"; exit 1; }
J=$(dirname "${F[0]}"); [[ "$(basename "$J")" =~ ^[a-z0-9-]{2,40}$ ]] || { echo "GAGAL: nama folder"; exit 1; }
echo "JOB=$J" >> "$GITHUB_ENV"; echo "job $J"
