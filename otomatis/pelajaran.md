# Pelajaran (dibaca semua tim sebelum kerja)
Terakhir diperbarui: 28 Des 2026. Status: DUGAAN / TERBUKTI / GUGUR (artinya ada di tim/8-evaluasi.md).

| Status | Pelajaran | Bukti |
|---|---|---|
| DUGAAN | Judul cover berupa pertanyaan aneh dari hal sehari-hari narik penonton | FB 28 Des 2026: AnatomiBenda "Tiga benih ini jangan ditanam barengan" 9,4 jt dan "Kok nggak tumbuh-tumbuh?" 3,1 jt; HOWCOME "Main HP di mobil bikin mual?" 1,5 jt. Umur video nggak kelihatan |
| DUGAAN | Duel dua tokoh itu bumbu, bukan penentu | AnatomiBenda, cover dengan dua tokoh: 576 rb, 84 rb, 4,8 rb, di bawah dua video teratasnya |
| DUGAAN | Coba-gagal-coba lagi dengan masalah yang kerasa di badan enak diikuti | HOWCOME "Kok airnya naik sendiri?" 422 rb |
| DUGAAN | Tempo santai 2-2,4 kata/detik, gambar ganti tiap 2-3 detik | Diukur dari 2 video di atas (sawah dan pompa air) |
| DUGAAN | Like banyak belum tentu komentar banyak; pertanyaan tebakan lemah | AnatomiBenda sawah: 7,3 rb like, 40 komentar |
| DUGAAN | Topik yang orang punya pengalaman sendiri kuat di Facebook | wann.jelasin buah naga: sekitar 409 rb view di hari pertama (info Wann) |

## Keputusan Wann
- Jangan tanaman terus.
- Cover wajib ada di tiap video.
- Alur dan narasi video sawah (AnatomiBenda) dan pompa air (HOWCOME) dia suka. Yang diambil polanya, bukan kalimat, tokoh, atau topiknya.

## GUGUR
Belum ada.
- 29 Des 2026: render toilet-pesawat dapat mesin yang nggak pakai kartu grafis, 2,5 jam cuma 116 frame, $0,50. Pengaman pertama (cek /dev/dri di awal pod.sh) SALAH: 19 mesin ditolak semua, $0,39 kebuang tanpa satu frame. Sudah dicabut. Yang dipakai: berhenti kalau 7 menit belum 40 frame. Pengaman baru wajib dites di mode sampel dulu sebelum render penuh.
- 29 Des 2026: render toilet-pesawat macet di 1177/2463 frame setelah 32 menit, nggak ada yang nyimpen, $0,42 hilang. Sekarang pod.sh: 5 menit nggak nambah frame = matiin dan ulang, kalau nyangkut langsung simpan cicilan. Status GitHub 'in_progress' BUKAN bukti render jalan: jumlah frame cuma kelihatan di log langkah Render di RunPod.
