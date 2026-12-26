# Tim produksi
**Nerima:** `script.txt`, `words.json`
**Nyerahin:** `scene/` + `sheet.jpg`

Isi `antrian/<slug>/scene/`: scene .py, job.env, cuts.txt, labels.txt, dan file kit. Contoh terbaru: `antrian/walet/scene/`. Jangan taruh words.json di folder scene.
Aturan visual: skill 1C + `kit/wann_toy/README.md`. Jalankan `scene_check.py`.
Sampel: `render.json` = `{"mode":"sampel","detik":[1,5,9]}` (maks 24) lalu push. Hasil `sheet.jpg`.

Mulai dari `bash otomatis/siapkan.sh <folder_job>` (menyalin kit + scene contoh). Scene contoh cuma buat dilihat cara nulisnya: ganti lokasi, benda, dan aksi sesuai topik.
Sebelum push jalankan `python3 otomatis/cek.py scene <folder_job>` sampai LOLOS.
