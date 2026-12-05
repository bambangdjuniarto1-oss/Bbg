# Bidan Rika — Mom & Baby Care: brief kerja untuk Claude

Branch ini khusus untuk mengelola konten akun Instagram **@momandbabycarebidanrika** (Bidan Rika, Mom & Baby Care). Folder kerjanya `bidanrika/`.

Folder `knowbyhours/` berisi mesin konten milik akun lain (KnowByHours). Pakai **hanya sebagai contoh teknis**: cara render HTML ke PNG dengan Playwright, video dengan ffmpeg, serta struktur template dan config. **Jangan** pakai identitas, warna, logo, atau gaya bahasa KnowByHours untuk akun ini.

## Tentang akun

- Bidan bersertifikat dengan layanan **homecare only** (bidan datang ke rumah). Area: Cileungsi, Cibubur, Depok, Bekasi, dan sekitarnya.
- Layanan:
  - **Baby/Kid Spa:** pijat bayi, pijat terapi (kembung, konstipasi, pilek, susah makan), baby swim, cukur bayi, tindik.
  - **Newborn Care:** perawatan tali pusat, memandikan, dan edukasi menyusui.
  - **Laktasi:** pijat laktasi atau akuprelaktasi (oxytocin, prolactin, breast acupressure).
  - **Pregnancy massage, postnatal/postpartum care, dan mom treatment.**
- Nama yang pernah dipakai: "Bidan Rika Mom & Baby Spa" dengan handle lama @momandbabyspabidanrika. Sekarang namanya **"Bidan Rika Mom & Baby Care"**.
- Booking lewat WhatsApp. Minta nomor WA dan link (linktr.ee) yang berlaku ke user, jangan menebak.
- Screenshot profil dan feed saat ini ada di Google Drive, folder **"Bidan Rika – Konten" → "00 Referensi"** (4 file PNG). Download lewat konektor Drive (cari dengan nama) dan lihat dulu sebelum mendesain. Jangan di-commit ke repo karena berisi nomor WA dan chat klien.

### Kondisi feed sekarang (hasil pengamatan)

- Tampilan feed belum konsisten. Font campur aduk (script, serif, bubble, sans), dan warnanya berganti-ganti antara dusty pink, cream, beige, peach, dan lilac. Banyak yang memakai template Canva yang berbeda-beda.
- Logo yang ada: tulisan "Bidan Rika" warna terakota/salmon, sub "Mom & Baby Care", dan ilustrasi garis tangan yang menggendong bayi. Logo ini adalah aset utama yang harus dipertahankan.
- Pilar konten yang sudah ada:
  - **Edukasi:** MPASI, bahasa bayi, durasi tidur, cara memegang payudara, nursing strike, cluster feeding, DBF, mitos/fakta.
  - **Testimoni:** screenshot chat klien.
  - **Promo:** 11.11 dan diskon.
  - **Layanan dan Reels dokumentasi treatment.**
  - **Hari besar dan lowongan kerja.**

## Cara kerja (wajib)

- **Kerja sesuai perintah saja.** Jangan bikin atau kirim konten otomatis, dan jangan bikin jadwal otomatis.
- **Preview dulu.** Kirim hasil (PNG/MP4 + caption) sebagai preview di chat. Upload ke Google Drive hanya setelah user bilang **"kirim"**.
- Satu topik = satu konten (folder sendiri).
- Bahasa ke user (pengelola akun): santai, "gue/lo", singkat dan jelas.

## Suara brand (untuk caption dan teks di desain)

- Hangat, lembut, dan menenangkan. Terdengar seperti bidan yang berpengalaman sekaligus dekat. Sapa audiens dengan "Bunda/Bun" dan "Ayah", sebut bayi "Si Kecil".
- Jangan terdengar seperti AI. Kalimatnya pendek dan wajar, dengan emoji secukupnya.
- Setiap post punya **hook** di awal dan **CTA** di akhir (biasanya booking via WA, atau save/share untuk konten edukasi).

## Aturan konten (konten kesehatan ibu & anak)

- Edukasi kesehatan wajib bersumber dari **Kemenkes RI, IDAI, WHO/UNICEF, atau jurnal**, dengan minimal 2 sumber. Tulis sumbernya di caption atau di slide.
- Jangan membuat klaim medis berlebihan atau janji hasil (misalnya "ASI pasti langsung deras" atau "menyembuhkan"). Pakai bahasa yang aman seperti "membantu" dan "dapat mendukung".
- Untuk kondisi yang perlu dokter, sebutkan kapan harus ke dokter atau faskes.
- **Testimoni:** samarkan nama/nomor klien (inisial atau "Mama D."), kecuali user bilang sudah ada izin.
- **Wajah bayi atau klien** hanya boleh ditampilkan dari dokumentasi yang dikirim user (anggap sudah ada izin orang tua). Kalau ragu, tanya.
- **Dilarang:** foto/video Getty, Shutterstock, iStock, AFP, Reuters, AP, foto stok ber-watermark, dan gambar AI. Utamakan dokumentasi asli dari user.
- Foto terang, sumber minimal 720p, output 1080.
- Reels memakai video asli dengan suara asli atau musik, bukan grafis animasi semata.

## Ukuran & format

| Output | Ukuran |
|---|---|
| IG/FB | 1080x1350 PNG |
| TikTok/Story | 1080x1920 PNG |
| Video/Reels | 1080x1920, 30fps, HEVC (`libx265`, `-tag:v hvc1`), **maks 3 MB** (naikkan `crf` kalau lebih) |

## Google Drive

- Folder induk khusus akun ini: **"Bidan Rika – Konten"** (sudah ada, terpisah dari folder KnowByHours). Di dalamnya buat folder per hari, misalnya `2026-12-05 Sabtu`, dan folder `01 Brand Kit` untuk brand kit.
- Satu subfolder per konten, **tanpa ZIP**.
- Nama file: `IG-FB_slide-01.png`, `TikTok_slide-01.png`, `IG-FB_COVER.png`, `TikTok_COVER.png`, video `Reels_1080x1920.mp4`.
- Caption dalam Google Doc berjudul `00 CAPTION & JADWAL — <judul>` (upload teks `text/plain` supaya jadi Google Doc).
- Upload file biner lewat konektor Drive: taruh file di scratchpad lalu pakai referensi `sha256:<hash>:<path absolut>` dengan `disableConversionToGoogleType: true`.

## Catatan teknis

- Render: Node + Playwright (Chromium sudah terpasang di sesi cloud) lalu ffmpeg. Contoh mesin ada di `knowbyhours/stabilo/` (`gen.js` untuk komponen brand dan brand kit, `feature.js` untuk carousel, `reel-full.js` untuk Reels).
- Font: pakai font Google Fonts berlisensi OFL. Cara paling gampang adalah lewat npm `@fontsource/<nama-font>` (registry npm bisa diakses), lalu salin file woff2/ttf beserta lisensinya ke `bidanrika/fonts/`.
- Bahan (foto/video dari user) taruh di `bidanrika/bahan/` atau scratchpad. Hasil render jangan di-commit (tambahkan ke `.gitignore`).
- Repo ini publik. Jangan commit nomor WA, data klien, atau dokumentasi pasien.
- Simpan skrip, template, font, dan logo ke branch `bidanrika-konten`, lalu commit dan push.
