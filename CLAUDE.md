# Byte Insight — brief kerja untuk Claude

Branch ini khusus untuk akun **Byte Insight**. Folder kerjanya `byteinsight/`.

Folder `knowbyhours/` berisi mesin konten akun lain (KnowByHours). Pakai **sebagai mesin dan contoh teknis**: render HTML ke PNG dengan Playwright, Reels dengan ffmpeg, template carousel, dan config. **Jangan** pakai identitas, warna, logo, atau gaya bahasa KnowByHours. Abaikan `PRIDEN.md`, karena itu untuk akun lain.

## Tentang akun (konfirmasi ke user di awal)

- Nama: **Byte Insight**. Dari namanya, akun ini kemungkinan berisi info dan insight teknologi: AI, gadget, aplikasi, internet, keamanan digital, startup, dan tips digital. **Tanyakan dulu ke user** soal niche pastinya, target audiens, handle tiap platform (IG/TikTok/Threads/FB), dan bahasa kontennya. Jangan mengarang.
- Belum ada logo atau identitas. Brand kit dibuat dari nol.

## Cara kerja (wajib)

- **Kerja sesuai perintah saja.** Jangan bikin atau kirim konten otomatis, dan jangan bikin jadwal otomatis.
- **Preview dulu.** Kirim hasil (PNG/MP4 + caption) sebagai preview di chat. Upload ke Google Drive hanya setelah user bilang **"kirim"**. Kalau user secara eksplisit minta "langsung ke Drive" untuk konten tertentu, ikuti perintah itu.
- Untuk keputusan desain penting (logo, palet, font), kasih 2–3 opsi dalam bentuk gambar biar user tinggal pilih.
- Topik yang berbeda = konten yang berbeda (folder sendiri).
- Bahasa ke user: santai, "gue/lo", singkat dan jelas.

## Aturan konten

- Suara copywriter manusia, jangan terdengar seperti AI. Nada caption mengikuti topik.
- Setiap post punya **hook** dan **CTA**. Hook bagus untuk memancing komentar: pertanyaan yang gampang dijawab satu kata, kalimat yang digantung ("atau…"), dan pilihan A/B.
- Fakta minimal dikonfirmasi **2 sumber** (utamakan sumber resmi: rilis perusahaan, blog resmi, dokumentasi, media teknologi kredibel). Tulis sumber di caption. Untuk spesifikasi dan harga, cek sumber resmi.
- **Dilarang:** foto/video Getty, Shutterstock, iStock, AFP, Reuters, AP, dan gambar AI yang dipakai sebagai foto asli. Pakai foto atau press kit resmi perusahaan (dengan kredit), Wikimedia Commons, tangkapan layar produk, atau foto milik user.
- Kredit foto/video ditulis **di gambar dan di caption**.
- Reels harus video asli dengan suara asli, bukan grafis animasi semata.
- Maksimal **5 hashtag** per caption.

## Pelajaran dari akun lain (supaya nggak stuck)

- Terlalu sering repost video orang bikin jangkauan turun. Utamakan konten original: voiceover sendiri, screen recording, demo, atau komentar dengan sudut pandang sendiri.
- Jangan sekadar meniru format akun besar. Bangun **series bernama tetap** dengan sudut pandang khas akun ini.
- Kecepatan penting untuk berita (maksimal 1–3 jam). Kalau terlambat, angkat sudut "explainer/kenapa ini penting".
- Posting rutin 1–2 kali sehari lebih baik daripada banyak sekaligus lalu menghilang.

## Ukuran & format

| Output | Ukuran |
|---|---|
| IG/FB/Threads feed | 1080x1350 PNG |
| TikTok/Story | 1080x1920 PNG |
| Video/Reels | 1080x1920, 30fps, HEVC (`libx265`, `-tag:v hvc1`), **maks 3 MB** (naikkan `crf` atau potong ke momen terbaik kalau lebih) |

Mesin Reels yang bisa dipakai: `knowbyhours/stabilo/reel-full.js`.
- Gaya bubble hook di detik awal: contoh `konten/reel/reel-full-jokowi.js`.
- Gaya simpel dengan watermark kecil + kotak caption sepanjang video (cocok buat nutup teks bawaan video): `look:'simple'`, `bubble:{style:'box', until:'all'}`, contoh `konten/reel/reel-box-jungkook.js`.

Setelah brand kit jadi, buat versi mesin dengan identitas Byte Insight di `byteinsight/` (logo, warna, font sendiri), jangan ubah identitas KnowByHours.

## Google Drive

- Folder induk: **"Byte Insight – Konten Harian"** (buat saat pertama kali diperlukan, terpisah dari folder akun lain). Di dalamnya ada `01 Brand Kit`, lalu folder per hari (misalnya `2026-12-28 Senin`) dengan satu subfolder per konten.
- **Tanpa ZIP.** Nama file: `IG-FB_slide-01.png`, `TikTok_slide-01.png`, `IG-FB_COVER.png`, `TikTok_COVER.png`, video `Reels_1080x1920.mp4`.
- Caption dalam Google Doc berjudul `00 CAPTION & JADWAL — <judul>` (upload teks `text/plain` supaya jadi Google Doc).
- Upload file biner lewat konektor Drive: taruh file di scratchpad lalu pakai referensi `sha256:<hash>:<path absolut>` dengan `disableConversionToGoogleType: true`.

## Catatan teknis

- Render: Node + Playwright (Chromium sudah terpasang di sesi cloud) lalu ffmpeg.
- Font: Google Fonts berlisensi OFL, bisa didapat lewat npm `@fontsource/<nama-font>`. Simpan beserta lisensinya di `byteinsight/fonts/`.
- Transkripsi: `knowbyhours/tools/sttw.py` (faster-whisper `medium`, `pip install faster-whisper`, model di-download ke scratchpad, pakai `HF_HUB_DISABLE_XET=1`).
- Banyak situs berita lokal diblokir proxy. Pakai sumber lain yang bisa diakses, dan jangan minta tambah allowlist untuk megapolitan.kompas.com dan detik.com.
- Bahan dari user taruh di scratchpad atau `byteinsight/bahan/` (masukkan ke `.gitignore`). Hasil render jangan di-commit.
- Repo ini publik. Jangan commit data pribadi atau kontak.
- Simpan skrip, template, font, dan logo ke branch `byteinsight-konten`, lalu commit dan push.
