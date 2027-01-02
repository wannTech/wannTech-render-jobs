# Tim QC
**Nerima:** `sheet.jpg`, `cek.jpg`, `script.txt`
**Nyerahin:** `qc.md`: LOLOS atau TOLAK + alasan

Tolak kalau: muka/badan rusak, objek tembus atau melayang, tulisan salah, lokasi nggak kebaca, klaim tanpa sumber, gambar nggak cocok sama kalimat.
Tolak juga kalau melanggar `resep.md`: 3 detik pertama Wann cuma berdiri, latar atau sudut mirip lebih dari 10 detik, kejutan kurang dari 4 atau jaraknya lebih dari sekitar 10 detik, penutup lebih dari 5 detik. Ini dicek dari naskah dan pratinjau gratis, SEBELUM sampel berbayar.
Maks 1 putaran perbaikan. Masih jelek = STOP, jangan render penuh, laporkan alasannya.
`"tahap"` di `mode.json`: `cek_wann` = kirim sampel ke Wann dan tunggu oke; `otomatis` = lanjut sendiri.
Sekarang `otomatis` (diputuskan Wann 26 Des 2026): Wann cuma nerima video jadi, jadi QC harus galak. Ragu = TOLAK.
Sebelum render penuh, hitung biaya dari `biaya.json`: kalau sisa budget nggak cukup, ringankan adegan dulu.
Lolos: `render.json` = `{"mode":"penuh"}` lalu push. Setelah jadi, periksa `cek.jpg`.

## Cek akhir (wajib dicatat di `qc.md`, bagian "Video final")
- Frame tepat di tiap potongan kamera: nggak boleh buram.
- `cek.jpg`: awal, tiap pergantian adegan, dan kartu penutup.
- Video: 1080x1920, 30 fps, jumlah frame sesuai log, ada suara.
- `cover.jpg`: 1080x1920, judul sama persis dengan `judul.txt`, kebaca di ukuran kecil, nggak nutupin muka, nggak ada caption yang kebawa, dan jawabannya ada di video.
- Naskah: ada tokoh yang bereaksi, ada misteri yang ditahan, penutup nyambung ke awal.
Cover jelek = bikin ulang cover saja, nggak perlu render ulang.
