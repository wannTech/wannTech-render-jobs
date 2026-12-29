# Tim suara (mesin GitHub Actions)
**Nerima:** `script.txt`
**Nyerahin:** `vo_proc.mp3`, `words.json`

Hasil: `words.json`, `vo_proc.mp3`, `log_suara.txt`, `status_suara.json`. Tunggu status `success`. Kalau gagal, baca log dan perbaiki maks 1x.

## Aturan suara (dari Wann, 29 Des 2026)
- **1 video = 1 suara.** Satu narator dari awal sampai akhir, termasuk pas tokoh lain ngomong.
- Selalu Charon, sesuai `config.json`. Jangan ganti suara atau `gaya` tanpa izin Wann.
- Suara dibuat sekali jalan untuk seluruh naskah. Kalau harus diulang, ulang semuanya. Jangan tambal satu kalimat, nanti nadanya beda.
- Kalau `asr_proc.json` beda sama naskah, ganti katanya pakai yang lebih gampang diucapin (minta tim naskah dan fakta), lalu ulang maks 1x, sebelum adegan dibuat.
- Kata yang masih meragukan ditulis di `qc.md` bareng detiknya, dan dikirim ke Wann buat didengerin.
