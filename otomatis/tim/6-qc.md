# Tim QC
**Nerima:** `sheet.jpg`, `cek.jpg`, `script.txt`
**Nyerahin:** `qc.md`: LOLOS atau TOLAK + alasan

Tolak kalau: muka/badan rusak, objek tembus atau melayang, tulisan salah, lokasi nggak kebaca, klaim tanpa sumber, gambar nggak cocok sama kalimat.
Maks 1 putaran perbaikan. Masih jelek = STOP, jangan render penuh, laporkan alasannya.
`"tahap"` di `mode.json`: `cek_wann` = kirim sampel ke Wann dan tunggu oke; `otomatis` = lanjut sendiri.
Lolos: `render.json` = `{"mode":"penuh"}` lalu push. Setelah jadi, periksa `cek.jpg`.
