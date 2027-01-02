# Pelajaran (dibaca semua tim sebelum kerja)
Terakhir diperbarui: 2 Jan 2027. Status: DUGAAN / TERBUKTI / GUGUR (artinya ada di tim/8-evaluasi.md).

| Status | Pelajaran | Bukti |
|---|---|---|
| DUGAAN | Judul cover berupa pertanyaan aneh dari hal sehari-hari narik penonton | FB 28 Des 2026: AnatomiBenda "Tiga benih ini jangan ditanam barengan" 9,4 jt dan "Kok nggak tumbuh-tumbuh?" 3,1 jt; HOWCOME "Main HP di mobil bikin mual?" 1,5 jt. Umur video nggak kelihatan |
| DUGAAN | Duel dua tokoh itu bumbu, bukan penentu | AnatomiBenda, cover dengan dua tokoh: 576 rb, 84 rb, 4,8 rb, di bawah dua video teratasnya |
| DUGAAN | Coba-gagal-coba lagi dengan masalah yang kerasa di badan enak diikuti | HOWCOME "Kok airnya naik sendiri?" 422 rb |
| DUGAAN | Tempo santai 2-2,4 kata/detik, gambar ganti tiap 2-3 detik | Diukur dari 2 video di atas (sawah dan pompa air) |
| DUGAAN | Like banyak belum tentu komentar banyak; pertanyaan tebakan lemah | AnatomiBenda sawah: 7,3 rb like, 40 komentar |
| DUGAAN | Topik yang orang punya pengalaman sendiri kuat di Facebook | wann.jelasin buah naga: sekitar 409 rb view di hari pertama (info Wann) |
| DUGAAN | "Kamu bikin/ubah tempat sendiri" jauh lebih rame dari judul "Kenapa X?" | HOWCOME YouTube, 20 video, 2 Jan 2027: 9 video bikin/ubah tempat median 9,8 jt (kolam 20 meter 19,5 jt, kampung anti zombie 18,5 jt, hutan mini 15,2 jt, kamar kos 13,8 jt); 5 video "Kenapa" median 1,2 jt. Yang membantah: bunker 1,2 jt, dapur sempit 1,2 jt (baru 2 hari), "Kenapa Keran Bisa Netes" 35 jt (video lama) |
| DUGAAN | Ukuran yang nggak masuk akal di judul bikin penasaran, tapi cepat basi kalau diulang | AnatomiBenda: tanah 1 meter 5,3 jt, seukuran parkiran 1,9 jt (1,2 jt di hari pertama), 6x10 dan 2x2 baru 250 rb dan 199 rb di 0-1 hari |
| DUGAAN | Formula judul "Pemuda ini ..., hasilnya begini" nggak stabil | AnatomiBenda: sawah retak 2,1 jt, tapi cabai ke ayam 217 rb, kepala ikan 15 rb, tendang pepaya 15 rb |
| DUGAAN | Coba, gagal, benerin, muncul masalah baru: 4-6 putaran, ditutup contoh nyata atau candaan | Hasil bedah: HOWCOME keran 35 jt, gedung pantai 27 jt, rumah lubang tanah 21 jt; AnatomiBenda udang 1 jt |
| DUGAAN | Tanaman paling kuat di Facebook, di akun sendiri dan di AnatomiBenda | Sendiri: buah naga 2,3 jt, durian 31 rb, 7 video lain 3-7 rb. AnatomiBenda Facebook: 12 video tanaman median 532 rb (terendah 93 rb), rumah 253 rb, hewan 109 rb. Di YouTube polanya beda: pakai data Facebook buat Facebook |
| DUGAAN | Judul cover belum kelihatan nambah view | FB 2 Jan 2027: 3 video berjudul 3-6 rb, 3 video tanpa judul sebelumnya 6-7 rb. Video berjudul lebih baru, jadi belum adil |
| DUGAAN | Yang bikin Facebook nyebarin: ditonton sampai 1 menit, disukai, dibagikan. Bukan jumlah komentar | 4 video sendiri: buah naga/durian/lele/toilet nonton 1 menit 39/33/29/16%, tanggapan 3,5/2,0/1,1/0,6%; komentar malah kebalik 0,03/0,07/0,11/0,16% |
| DUGAAN | Penonton pergi pas "Selamat, kamu udah bikin...". Penutup + pertanyaan maksimal sekitar 5 detik | Retensi buah naga, durian, lele jatuh mulai detik 75an, padahal masih sisa 8-10 detik |
| DUGAAN | Tiap 8-10 detik butuh fakta "hah, serius?"; bagian yang gampang ditebak bikin orang pergi. Benda utamanya juga harus kelihatan berubah tiap 5-10 detik, jangan sudut dan latar yang sama terus (bedah di evaluasi.md) | Lele turun di detik 5-11, durian di 21-29; buah naga (kaktus, mekar malam, lampu) paling rata |

## Keputusan Wann
- Jangan tanaman terus. Kecuali topik di `berikutnya` pada `topik.json`: kebun vanili disetujui 2 Jan 2027.
- Resep di `resep.md` dipakai di semua video (2 Jan 2027).
- Cover wajib ada di tiap video.
- Alur dan narasi video sawah (AnatomiBenda) dan pompa air (HOWCOME) dia suka. Yang diambil polanya, bukan kalimat, tokoh, atau topiknya.

## GUGUR
Belum ada.
- 29 Des 2026: render toilet-pesawat dapat mesin yang nggak pakai kartu grafis, 2,5 jam cuma 116 frame, $0,50. Pengaman pertama (cek /dev/dri di awal pod.sh) SALAH: 19 mesin ditolak semua, $0,39 kebuang tanpa satu frame. Sudah dicabut. Yang dipakai: berhenti kalau 7 menit belum 40 frame. Pengaman baru wajib dites di mode sampel dulu sebelum render penuh.
- 29 Des 2026: render toilet-pesawat macet di 1177/2463 frame setelah 32 menit, nggak ada yang nyimpen, $0,42 hilang. Sekarang pod.sh: 5 menit nggak nambah frame = matiin dan ulang, kalau nyangkut langsung simpan cicilan. Status GitHub 'in_progress' BUKAN bukti render jalan: jumlah frame cuma kelihatan di log langkah Render di RunPod.
- 31 Des 2026: lift lolos QC sampel, tapi lengan putus dari baju dan lutut nembus rok baru ketahuan di video final. Sampel wajib isi detik GERAK EKSTREM tiap adegan (tangan narik paling bawah, lutut paling tinggi), bukan cuma detik tenang. Pose pegang tali: pakai `genggam2` di `antrian/lift/scene/video.py` (siku nggak masuk badan).
- 31 Des 2026: pratinjau pose gratis di sesi Claude: `pip install bpy==5.3.0`, lalu `KIT_ENGINE=CYCLES KIT_DEVICE=CPU python3 video.py -- still 864 1536 10 <folder> <detik...>` (sekitar 13 detik per gambar). Cek semua pose di sini dulu sebelum bayar sampel.
- 31 Des 2026: unduhan Blender putus 2x di RunPod, sekarang pod.sh nyambung dari titik putus. Potongan kamera di frame bisa geser 1 dari hitungan cuts.txt: kalau render ulang sebagian, lebihin 1-2 frame tiap ujung.
- 31 Des 2026: `bake()` di video.py nimpa kunci lama di jalur yang sama. Jangan `bake(o, 'scale')` sesudah `spans(o)`. Benda yang bisa dipakai lagi: air belah, rumah mengapung, hujan, Pak RT, dan Emak ada di `antrian/rumah-ngapung/scene/` (`dasar_kit.py`, `tokoh_kit.py`). Kalau rumah miring, cek tiang dan benda di dekatnya nggak nembus.
- 2 Jan 2027: RTX A4000 dari RunPod gagal buka kartu grafis (log: EGL_BAD_MATCH), 10 menit 0 frame, $0,042. Ulang dengan `"gpu"` di render.json (4080 SUPER / 3090): lancar.
- 2 Jan 2027: air bergelombang, busa, angin, ban pelampung dihitung tiap frame lewat fungsi `lokasi(t)` di `antrian/kolam-ombak/scene/video.py`. Bisa dipakai lagi buat topik air.
