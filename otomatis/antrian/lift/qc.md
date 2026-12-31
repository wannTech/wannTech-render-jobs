# QC lift: sampel LOLOS (30 Des 2026, sampel 4), lanjut render penuh
Update: Wann ngasih izin 1 putaran lagi (30 Des 2026, balas "jalanin"): sampel ulang, kalau LOLOS lanjut render penuh, total di bawah $1.
Sampel 3: TOLAK, sisa 1: celah tipis gigi roda dan kait (54.0). Sudut diubah ke 11,2 derajat di scene, dicek di pratinjau gratis, belum dirender asli. Nunggu keputusan Wann.
Wann milih: cek 1 frame detik 54, kalau LOLOS langsung render penuh.
- Naskah: cek.py LOLOS (193 kata, 83,5 detik, 2,31 kata/detik). Fakta: lolos setelah 4 baris diganti.
- Sampel 1: TOLAK, 10 temuan. Sampel 2: TOLAK, 8 beres, sisa 4 masalah (2 di antaranya baru).
- Biaya: $0,078 (2 sampel + 1 mesin rusak). Sisa budget $0,92.

## 4 masalah sampel 2
| Detik | Masalah | Perbaikan di scene |
|---|---|---|
| 16.2, 32.6 | batang rem lepas dari magnet pas listrik nyala | batang dipanjangin, ujungnya tetap di dalam magnet |
| 28.3 | mulut Wann senyum pas listrik mati | mulut "o" |
| 54.0 | kait nggak nahan gigi roda | sudut roda dipasin ke kait, tali kecil ikut berhenti |
| 18.7 | serpihan kelihatan kayak polkadot copot | dihapus |

Keempatnya sudah ditulis di `scene/video.py` dan dicek di pratinjau gratis (`pratinjau_perbaikan2.jpg`), tapi pratinjau itu BUKAN mesin render akhir dan BELUM dinilai tim QC.

## Kalau Wann kasih izin
1. `render.json` = sampel detik 16.2, 18.56, 18.7, 28.3, 32.6, 35.4, 53.6, 54.0. Agen QC terpisah menilai.
2. LOLOS: `{"mode":"penuh","jam":2.6}`. Cukup di sisa budget (2,6 x 0,33 = 0,86).
3. Lanjut cover, cek akhir, kirim, `performa.json`, `topik.json`.

## Suara yang perlu didengar ulang (mesin dengar beda, waktu di file suara)
"besi rel" 0:20, "Emak masih" 0:36, "bajinya ngegigit rel. Krek!" 0:56, "seratus lima puluh" 1:02, "Elisha Otis" 1:03, "Emak manggut-manggut" 1:15, "komentar" 1:23.

# Video final (render penuh 1): TOLAK
Frame hantu di potongan kamera, Emak meluncur turun tangga (78,1), dasar lubang lift berkedip, label nutupin roda (49,6). Semua sudah dibenerin di scene/ dan dicek di pratinjau gratis. Total $0,313. Render penuh 2 (`"jam":2.0`, paling mahal total $0,97) DIIZININ Wann, jalan.
Render penuh 2 GAGAL 2x: (a) unduh Blender gagal, $0,017; (b) 2560/2580 frame lalu mesin nggak bisa dihubungi sampai waktu habis, $0,432 + mesin rusak $0,019. Total $0,781, sisa $0,219. BERHENTI, nunggu izin Wann.
Rencana hemat: pakai 1.668 frame bagus dari render penuh 1 lewat mekanisme cicilan pod.sh, render ulang cuma 912 frame. `{"mode":"penuh","jam":0.65}`, paling mahal $0,2145, total tetap di bawah $1.
Percobaan 3 DIIZININ Wann (hemat, 912 frame). Frame lama diambil dari video polos di Release lewat `pakai.txt`.
Percobaan 3 belum jalan: saldo RunPod habis (HTTP 402), $0 kepakai. Begitu Wann isi saldo dan bilang udah, ubah sedikit isi render.json (jam 0.85, harga 0.25) lalu push. JANGAN bikin suara/adegan baru.
31 Des 2026 pagi (jadwal harian): masih BERHENTI, belum ada kabar Wann soal saldo RunPod, jadi render.json nggak di-push. $0 kepakai hari ini, total tetap $0,781. Dicek gratis: sidik scene = pakai.txt, 1.668 frame lama ada (video polos di Release utuh 2.580 frame), cek.py scene LOLOS.
Percobaan 3 GAGAL (31 Des 10.19 WIB, saldo udah diisi): mesin gagal unduh Blender, sama kayak render 2a. $0,023, total $0,804, sisa $0,196. 0 frame dirender. BERHENTI, nunggu izin Wann.
pod.sh: unduhan Blender sekarang disambung dari titik putus (maks 6x). Dites lokal pakai server tiruan yang mutus 2x: lolos. Belum dites di RunPod.
Kalau Wann kasih izin: `{"mode":"penuh","jam":0.88,"harga":0.22,"gpu":[RTX 3090, 3090 Ti],"ulang":4}`, paling mahal $0,1936, total maks $0,9976.
Percobaan 4 DIIZININ Wann (31 Des 2026, balas "iya").

# Video final (percobaan 4, 31 Des 2026): render JADI 2.580 frame, $0,098, total $0,902. QC: TOLAK
Parah: (1) 0,0-1,7 dan 2,6-4,2 lengan Wann putus dari lengan baju dan tali nembus muka pas narik; (2) 76,7-78,6 (dan kecil di 79,9-80,8) lutut Emak nembus rok. Masalah lama semua beres, sambungan frame lama/baru mulus.
Udah dibenerin di scene/video.py (pose tarikC/tarikD, naikA/naikB) dan dicek di pratinjau gratis Cycles. Belum dirender asli, belum dinilai QC. pakai.txt diperbarui: cuma 196 frame yang perlu dirender (1-51, 78-126, 2301-2359, 2393-2429).
BERHENTI (QC nolak 2x), nunggu keputusan Wann. Sisa budget $0,098 = `"jam":0.44,"harga":0.22` (maks $0,0968), waktunya mepet kalau mesinnya lambat.
Render 196 frame DIIZININ Wann (31 Des 2026, balas "boleh"), batas tetap $1.

# Video final (percobaan 5, 31 Des 2026): LOLOS
196 frame dirender ulang, $0,036, total $0,938. QC agen terpisah: lengan, tali, dan lutut beres; sampul lolos; 1080x1920, 30 fps, 2.580 frame, -15,4 LUFS. Frame 2430 (sisa lutut 1 frame) ditambal lokal dengan salinan frame 2429 lalu finish.py dijalankan ulang: hasilnya `lift-final.mp4`. `lift.mp4` di Release masih punya cacat 1 frame itu.
Minor yang dibiarkan: tali kuning kesannya selip 56-58, label nutupin sebagian tulisan dinding 48-49, keranjang Emak hilang-muncul, Emak balik duduk di lift 81.
