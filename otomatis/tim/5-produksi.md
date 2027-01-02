# Tim produksi
**Nerima:** `script.txt`, `words.json`
**Nyerahin:** `scene/` + `sheet.jpg`, lalu `cover.jpg` setelah video jadi

Isi `antrian/<slug>/scene/`: scene .py, job.env, cuts.txt, labels.txt, dan file kit. Contoh terbaru: `antrian/walet/scene/`. Jangan taruh words.json di folder scene.
Aturan visual: skill 1C + `kit/wann_toy/README.md`. Jalankan `scene_check.py`.
Sampel: `render.json` = `{"mode":"sampel","detik":[1,5,9]}` (maks 24) lalu push. Hasil `sheet.jpg`.

Mulai dari `bash otomatis/siapkan.sh <folder_job>` (menyalin kit + scene contoh). Scene contoh cuma buat dilihat cara nulisnya: ganti lokasi, benda, dan aksi sesuai topik.
Sebelum push jalankan `python3 otomatis/cek.py scene <folder_job>` sampai LOLOS.

## Rencana gambar (sebelum nulis scene)
Ikuti `resep.md`. Tulis di `riset.md` tabel `Gambar:` tiap 5 detik: benda utamanya lagi kayak apa, latar, siang/malam, jauh/dekat. Dua baris berurutan yang kelihatan sama = ganti.
Cek lagi pakai lembar pratinjau 1 gambar tiap 3 detik sebelum bayar sampel.

## Cover (setelah render penuh, gratis)
Cover = gambar sampul terpisah. Jangan tempel judul di awal video: 2 detik pertama tetap hook.
1. Unduh `<slug>-polos.mp4` (tanpa caption) dari Release `video-<slug>`. Jangan commit videonya.
2. Lihat 6-10 frame. Pilih yang keanehannya langsung kelihatan: muka Wann besar atau penampang yang mencolok, nggak blur.
3. `python3 otomatis/cover.py <polos.mp4> <detik> "<baris 1>" "<baris 2>" <folder_job>/cover.jpg [y_judul]`
4. Judul nggak nutupin muka atau benda kunci. Tepi bawah judul di atas y = 1680. Buka hasilnya, cek juga versi kecil lebar 270 px.
