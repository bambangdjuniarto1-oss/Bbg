# BAD HEAVEN — brief kerja untuk Claude

Branch ini khusus untuk **BAD HEAVEN**, brand fashion streetwear lokal. Tugasnya membuat brand kit dan aset yang dipakai seterusnya: sosial media, marketplace, label produk, hangtag, dan packaging. Folder kerjanya `badheaven/`.

Folder `knowbyhours/` berisi mesin konten milik akun lain (KnowByHours). Pakai **hanya sebagai contoh teknis**: render HTML ke PNG dengan Playwright, video dengan ffmpeg, serta struktur template dan config. **Jangan** pakai identitas, warna, logo, atau gaya bahasa KnowByHours untuk brand ini.

## Cara kerja (wajib)

- **Kerja sesuai perintah saja.** Jangan bikin atau kirim konten otomatis, dan jangan bikin jadwal otomatis.
- **Preview dulu.** Kirim hasil (PNG/PDF/MP4 + caption) sebagai preview di chat. Upload ke Google Drive hanya setelah user bilang **"kirim"**.
- Kalau ada keputusan desain yang penting (palet, font, arah logo), kasih 2–3 opsi dalam bentuk gambar biar user tinggal pilih.
- Bahasa ke user: santai, "gue/lo", singkat dan jelas.

## Referensi dari user

Semua referensi ada di Google Drive, folder **"Bad Heaven – Brand Kit" → "00 Referensi"**. Download lewat konektor Drive (cari dengan nama). Jangan di-commit ke repo, karena repo ini publik dan desain produk belum tentu boleh tersebar.

| File | Isi |
|---|---|
| `01-logo-wordmark.jpg` | Wordmark yang sudah ada: **BAD** di atas **HEAVEN**, sans-serif sangat tebal dan rapat, hitam di atas putih. Ini aset utama, pertahankan. |
| `02`–`06` mockup | Desain kaos yang sudah ada, bisa boxy tee hitam atau crop tee putih. Desainnya: "BAD HEAVEN / Berlin, Nov 1989 — When walls fall, paradise begins" (foto dalam kotak, judul condensed tebal putih), "PARADISE" (serif merah + keranjang belanja berisi uang dan senjata, logo BAD HEAVEN gaya graffiti merah), "Bad Heaven" script maroon dengan pria berkepala TV, dan BAD HEAVEN bertekstur grunge dengan pistol. |
| `07`–`10` photoshoot | Foto produk asli: model berhijab dengan outfit serba hitam di depan dinding tekstur gelap, kaos "ROT IN YOUR OWN PARADISE" digantung di dinding beton dengan **railing oranye**, dan kaos Berlin di lantai atau tangga beton. Suasananya gelap, moody, dan industrial. |

### Karakter brand (hasil pengamatan)

- Tema besar: **"paradise/heaven" yang ironis dan gelap**. Tagline yang sudah dipakai: "Rot in your own paradise", "When walls fall, paradise begins", "Paradise".
- Gaya: streetwear grafis, boxy dan oversized, crop tee, monokrom hitam-putih, aksen merah darah/maroon pada grafis. Di foto, aksen **oranye safety** (railing) dan beton abu-abu muncul berulang dan bisa jadi ciri visual.
- Foto produk: low-key, kontras tinggi, beton, tangga, lantai, flat lay, dan street. Konsisten dan bukan foto studio terang.
- Label leher di mockup masih pakai label vendor blank. Brand butuh label sendiri.

## Yang perlu dibuat (brand kit lengkap)

1. **Fondasi:**
   - Logo: wordmark utama (stack), versi satu baris, monogram atau ikon "BH" untuk foto profil dan favicon, versi putih dan hitam, plus aturan clear space dan ukuran minimum.
   - Palet HEX + CMYK untuk cetak.
   - Tipografi: font Google Fonts berlisensi OFL. Bisa didapat lewat npm `@fontsource/<nama-font>`.
   - Elemen grafis: tekstur grunge/beton, garis, frame foto ala poster/zine.
   - Gaya foto dan tone of voice.
2. **Sosial media:**
   - **Instagram:** foto profil, post 1080x1350, carousel, story/Reels 1080x1920, cover highlight.
   - **Facebook:** foto profil, cover 1640x624 (aman di mobile).
   - **Threads:** post gambar 1080x1350.
   - **TikTok:** foto profil, cover video 1080x1920.
   - Template yang bisa dipakai ulang: new drop/coming soon, product feature, lookbook, size chart, restock, sold out, promo, UGC/testimoni, giveaway, quote/tagline.
3. **Marketplace (TikTok Shop seller & Shopee seller):**
   - Logo toko.
   - Banner atau dekorasi toko.
   - Template foto produk 1:1 (minimal 1080x1080): foto utama bersih, detail, size chart, dan info bahan/care.
   - Banner promo (campaign 12.12 dan sejenisnya).
   - **Cek spesifikasi ukuran terbaru dari pusat bantuan seller masing-masing sebelum membuat. Jangan menebak.**
4. **Label & cetak** (file siap cetak: PDF 300 dpi, CMYK, bleed 3 mm, beserta PNG preview):
   - Label leher (woven atau sablon dalam).
   - Label ukuran.
   - Care label (bahan, cara cuci, made in Indonesia).
   - **Hangtag** depan-belakang (lengkap dengan lubang tali, nama produk, ukuran, harga, barcode/QR placeholder).
   - Stiker segel.
   - Kartu terima kasih.
   - Desain polymailer/kantong packaging.
   - Kartu nama.
5. **Brand guideline:** halaman HTML → PNG/PDF yang merangkum semua aturan di atas, plus mockup penerapan (kaos, hangtag, feed IG 9 grid, halaman toko).

## Aturan konten

- Caption: suara streetwear yang percaya diri, singkat, sedikit gelap dan ironis sesuai tema "paradise". Tagline boleh bahasa Inggris, caption bahasa Indonesia santai (konfirmasi gaya ke user). Setiap post punya **hook** dan **CTA** (cek link di bio, checkout di TikTok Shop/Shopee, DM).
- Jangan terdengar seperti AI. Jangan pakai foto stok ber-watermark atau foto milik brand lain. Utamakan foto asli dari user.
- **Perhatian kebijakan platform:** beberapa desain memakai gambar senjata api dan uang. Iklan Meta, TikTok Shop, dan Shopee bisa membatasi atau menolak konten bergambar senjata. Untuk listing marketplace dan iklan, siapkan versi foto atau thumbnail yang aman (misalnya tampak belakang, detail, atau crop), lalu ingatkan user. Jangan menambah elemen kekerasan baru di aset brand.
- Data yang belum diketahui (handle akun, harga, bahan kaos, gramasi, ukuran, kontak) **ditanyakan ke user** dan jangan dikarang. Pakai placeholder yang jelas, misalnya `[HARGA]`.

## Ukuran & format

| Output | Ukuran |
|---|---|
| IG/FB/Threads feed | 1080x1350 PNG |
| Story/Reels/TikTok | 1080x1920 PNG |
| Marketplace produk | 1:1, minimal 1080x1080 |
| Video | 1080x1920, 30fps, HEVC (`libx265`, `-tag:v hvc1`), maksimal 3 MB |
| Cetak | PDF 300 dpi, CMYK, bleed 3 mm, beserta PNG preview |

## Google Drive

- Folder induk: **"Bad Heaven – Brand Kit"** (sudah ada, terpisah dari folder KnowByHours).
- Susunan folder: `00 Referensi` (sudah ada), `01 Logo`, `02 Warna & Font`, `03 Sosial Media`, `04 Marketplace`, `05 Label & Hangtag`, `06 Packaging`, `07 Brand Guideline`, `08 Template`. Untuk konten harian berikutnya, pakai folder per hari, misalnya `2026-12-13 Minggu`, dengan satu subfolder per konten.
- **Tanpa ZIP.** Nama file jelas, misalnya `IG-FB_slide-01.png`, `TikTok_slide-01.png`, `Hangtag_depan.pdf`.
- Caption dalam Google Doc berjudul `00 CAPTION & JADWAL — <judul>` (upload teks `text/plain` supaya jadi Google Doc).
- Upload file biner lewat konektor Drive: taruh file di scratchpad lalu pakai referensi `sha256:<hash>:<path absolut>` dengan `disableConversionToGoogleType: true`.

## Catatan teknis

- Render: Node + Playwright (Chromium sudah terpasang di sesi cloud) lalu ffmpeg. Contoh mesin ada di `knowbyhours/stabilo/` (`gen.js` untuk brand kit, `feature.js` untuk carousel, `reel-full.js` untuk Reels). PDF cetak bisa dibuat dengan `page.pdf()` dari Playwright pada ukuran mm yang tepat. Untuk CMYK, catat nilai CMYK di guideline dan beri tahu user bahwa file perlu dicek di percetakan.
- Wordmark yang ada perlu dibuat ulang jadi vektor (SVG) yang bersih. Cocokkan dengan font OFL yang paling mirip, lalu sesuaikan jarak hurufnya supaya rapat seperti aslinya. Tunjukkan perbandingan dengan logo asli ke user, dan minta file logo asli (AI/SVG/PDF) kalau ada.
- Bahan dari user taruh di scratchpad atau `badheaven/bahan/` (masukkan ke `.gitignore`). Hasil render jangan di-commit.
- Simpan skrip, template, font, dan logo SVG ke branch `badheaven-brand`, lalu commit dan push.
