# Tim riset
**Nerima:** `topik.json`, `evaluasi.md`, `pantau/`
**Nyerahin:** `antrian/<slug>/riset.md`

Kumpulkan minimal 20 kandidat dari SEMUA sumber ini (browser cloud, tanpa login; WebSearch kalau halaman nggak kebuka):
- TikTok: `tiktok.com/tag/<kata>`: carakerja, animasi, kokbisa, faktaunik, 3danimation, howitworks. View/like dibaca di halaman videonya.
- Instagram: `instagram.com/explore/tags/<kata>/` (view kelihatan di grid).
- Facebook: `facebook.com/hashtag/<kata>` (tanpa login cuma beberapa post; pakai seadanya + WebSearch).
- YouTube: hasil pencarian + tab Shorts, Indonesia dan Inggris (view + umur video kelihatan).
- Google Trends Indonesia, berita, dan musim/kejadian minggu ini. Pertanyaan orang di kolom komentar kalau kebaca.
Tag umum banyak berisi topik kerjaan/karier: buang yang bukan cara kerja/cara bikin benda.
Catat per kandidat: judul, link, platform, view, umur (hari). JANGAN ngarang angka; yang nggak kelihatan tulis null.

Coret dulu kalau: ada di `topik.json` (`sudah`/`ditolak`) atau intinya sama; berbahaya (senjata, narkoba, dll.); fakta nggak bisa dicek dari 2 sumber; nggak bisa digambar 3D.
Nilai 100 poin:
| Nilai | Poin | Cara lihat |
|---|---|---|
| Momentum | 25 | view per hari; video 30 hari terakhir lebih berat dari video lama |
| Terbukti di banyak tempat | 10 | rame di 2+ platform atau 2+ akun berbeda |
| Dekat sama orang Indonesia | 15 | benda dipakai/dilihat sehari-hari |
| Kuat di 3D | 15 | ada bagian dalam yang bisa dibelah, ada momen dramatis |
| Bikin penasaran | 20 | bisa jadi pertanyaan aneh 3-6 kata dari hal sehari-hari ("Bensinnya kok bisa berhenti sendiri?"). Cuma "cara kerja X" = 0 |
| Mancing komentar | 15 | orang punya pengalaman, selera, atau kebanggaan daerah soal ini. Tulis pertanyaan pemancingnya; susah dibikin = 0 |
Bonus/potongan maks 10 dari data performa video sendiri kalau tersedia.
Ambil nilai tertinggi, minimal 65. Kalau nggak ada, pakai `cadangan`. Simpan 5 besar ke `cadangan`.
Yang diambil dari video orang cuma TOPIKNYA. Naskah, gambar, urutan cerita, dan karakter bikin sendiri.
Tulis `antrian/<slug>/riset.md`: 5 besar + nilai + link + alasan pemenang, dan tabel klaim-sumber.

Tulis juga di `riset.md`:
- `Judul:` 2 pilihan judul cover, bentuk pertanyaan.
- `Pola:` coba-gagal (default) atau duel.
- `Uji:` satu hal yang dites di video ini, beda dari video sebelumnya.

Kalau `topik.json` punya `berikutnya` yang nggak kosong: pakai topik pertamanya, lewati pencarian kandidat, tetap cari fakta dan sumber. Setelah videonya jadi, hapus topik itu dari `berikutnya`. Topik di situ sudah disetujui Wann, jadi aturan variasi di bawah nggak berlaku.
Kandidat lain dicek dulu: ada minimal 4 fakta "hah, serius?" yang ada sumbernya, dan bendanya bisa kelihatan berubah terus (lihat `resep.md`).

Variasi: jangan ambil kategori yang sama dua kali berturut-turut (tanaman, hewan, bangunan, kendaraan, alat rumah, makanan, tubuh). Tanaman maks 1 dari 4 video.

## Channel yang dipantau
Daftarnya di `pantau/channel.json` (dari Wann). Jalan sendiri di GitHub Actions, nggak butuh browser atau login:
- `pantau/daftar/<nama>.json`: video terakhir, view, umur, dan `kali_median` (berapa kali lipat dari biasanya channel itu). Bandingkan pakai `kali_median`, bukan view mentah, karena ukuran channel beda.
- `pantau/bedah/<id>.json`: hook, alur, tempo, visual, penutup, dan pola tiap video. Ditulis Gemini: hitungan tempo dan ganti gambar cuma perkiraan.

Cara pakai tiap riset:
1. Kalau `dicatat` di `pantau/daftar/` lebih dari 3 hari lalu, ganti `diminta` di `pantau/channel.json` jadi tanggal hari ini, commit, push. Maks 1x sehari. Tunggu sampai `commit` di `status_pantau.json` sama dengan commit lo, paling lama 15 menit; jatah gratis Gemini 20 permintaan per hari per model, jadi jangan diulang-ulang; belum selesai = pakai catatan lama dan tulis di riset.md. Status failure bisa berarti cuma sebagian yang gagal: baca `log_pantau.txt`.
2. Lihat video dengan `kali_median` 2 ke atas DAN yang di bawah 0,3. Cari bedanya, jangan cuma lihat yang rame.
3. Pola yang muncul di minimal 2 video boleh ditambah ke `pelajaran.md` sebagai DUGAAN, lengkap dengan angka dan contoh yang membantah kalau ada. Nggak boleh TERBUKTI dari channel orang.
4. Di `riset.md` tulis `Inspirasi:` ID video, pola yang dipakai, dan apa yang dibikin beda.
Topik yang persis sama dengan video mereka dicoret. Isi `jangan_ditiru` wajib dihindari. Kalimat, tokoh, urutan adegan, dan ajakan penutup mereka jangan disalin.
Wann kirim link channel YouTube baru: tambah satu baris di `channel`. TikTok/FB/IG nggak bisa lewat sini, minta file video atau screenshot.

Baca `pelajaran.md` dan `evaluasi.md` dulu: naikkan nilai topik yang polanya terbukti rame di channel sendiri.

## Catatan uji coba 23 Des 2026
- YouTube paling bisa diandalkan. Kata kunci yang jalan: `"you just built" engineering explained #shorts`. Kata "animasi 3d" / "cara kerja" malah ngasih tutorial bikin video. Buang semua video tutorial/monetisasi.
- Cari juga per benda: `how <benda> works #shorts`, `cara kerja <benda> #shorts`.
- Hemat: setelah buka halaman, baca pakai snapshot `find: "views ·"`.
- Instagram kadang terbuka, kadang minta login. Kalau minta login, lewati dan catat; jangan maksa.
- TikTok: halaman tag kebaca tapi tanpa view. Buka halaman videonya buat lihat angka.
- WAJIB tiap hari buka semua: YouTube, TikTok, Facebook, Google Trends, WebSearch; Instagram kalau kebuka. Di riset.md tulis status tiap sumber: kebaca / gagal.
- TikTok: view nggak tampil tanpa login. Pakai like, simpan, share, umur, lalu bandingkan dengan jumlah follower akunnya. Like jauh di atas biasanya = kuat.
- Facebook tanpa login: 1 post teratas per tag. Buka banyak tag: howitworks, carakerja, construction, engineering, teknologi, faktaunik, kokbisa. Reaksi = angka patokan.
- Google Trends: `trends.google.com/trending?geo=ID&hours=168`. Isinya kebanyakan bola dan artis; ambil yang bisa jadi "cara kerja" (gempa, banjir, mudik, kereta, listrik), lalu cari beritanya buat tahu sebabnya.
- Topik bencana: cara kerja dan cara aman saja, jangan menakut-nakuti atau menunggangi korban.
- Nilai topik yang buktinya cuma 1 platform maksimal 5 di "terbukti di banyak tempat".
