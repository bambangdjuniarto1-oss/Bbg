# BAD HEAVEN — brand kit

Skrip, font, dan logo SVG untuk brand kit BAD HEAVEN. Hasil render (PNG/PDF) tidak di-commit; semuanya ke Google Drive "Bad Heaven – Brand Kit".
Foto referensi & desain produk **jangan** di-commit (repo publik) — taruh di `bahan/` (sudah di-.gitignore) atau scratchpad.

## Persiapan
```bash
cd badheaven && npm install && pip install fonttools brotli
```

## Isi
| Path | Isi |
|---|---|
| `logo/` | SVG: wordmark tumpuk, satu baris, monogram BH (tumpuk & sejajar), hitam/putih, opsi foto profil |
| `fonts/` | Anybody (variable, OFL) — font dasar wordmark |
| `tools/wordmark.py` | Bangun outline wordmark dari font variabel (wdth per huruf + spasi optikal) |
| `tools/logo.py` | Generate semua SVG logo → `logo/` |
| `tools/fondasi.js` | Preview fondasi (perbandingan logo, set logo, opsi palet, opsi font) |
| `tools/brand.js` | Data bersama: palet terpilih (C Rust & Ash), @font-face (Anybody + IBM Plex Mono), grain/beton, ikon care, renderJobs |
| `tools/sosmed.js` | 10 template feed 1080x1350 + versi story 1080x1920, carousel 3 slide, 6 highlight cover, foto profil, cover FB, cover TikTok |
| `tools/marketplace.js` | Logo toko, 4 template foto produk 1:1, banner Shopee, banner promo 12.12 |
| `tools/cetak.js` + `tools/cmyk.py` | Label leher/ukuran/care, hangtag, stiker, kartu terima kasih, polymailer, kartu nama → PDF bleed 3 mm, CMYK nilai palet persis + PNG preview 300 dpi |
| `tools/guideline.js` | Brand guideline 11 halaman (PNG + PDF) dengan mockup kaos, hangtag, feed 9 grid, halaman toko |
| `tools/logo-png.js` | Export SVG logo → PNG transparan |
| `tools/shot.js`, `tools/raster.js` | Render HTML/SVG → PNG via Playwright |

## Jalankan (dari folder badheaven/, foto referensi di bahan/)
```bash
python3 tools/logo.py                       # SVG logo
node tools/logo-png.js  out/kit/"01 Logo"
node tools/sosmed.js      bahan out/kit     # 03 Sosial Media
node tools/marketplace.js bahan out/kit     # 04 Marketplace
node tools/cetak.js             out/kit     # 05 Label & Hangtag, 06 Packaging (butuh pip install pikepdf)
node tools/guideline.js   bahan out/kit     # 07 Brand Guideline (jalankan paling akhir)
```
`ONLY=<potongan-nama>` untuk render satu file saja. Data yang belum ada ditulis sebagai `[PLACEHOLDER]` di template — ganti di skrip.

## Spesifikasi marketplace (cek Des 2026, edukasi seller resmi — konfirmasi di panel upload)
- Shopee Dekorasi Toko: banner toko 2:1 2000x1000 / 16:9 2000x1125 / 1:1 2000x2000; banner foto tunggal lebar 1200 (tinggi 100–2200); banner interaktif lebar 1200 (tinggi 100–1200); rangkaian banner lebar 1200 (tinggi 100–900); maks 2 MB JPG/PNG/GIF.
- TikTok Shop: logo toko < 1 MB; foto produk 1:1, min 600x600, maks 10 MB, maks 9 foto. Ukuran banner dekorasi toko belum ditemukan di dokumen resmi.

## Catatan wordmark
Dibuat ulang dari `01-logo-wordmark.jpg` dengan Anybody Black (wght 900): BAD di wdth ≈145, HEAVEN per huruf (H/E/N dicocokkan ke lebar aslinya, N minimal wdth 66 biar diagonal nggak kurus), jarak antarhuruf 0,03 × tinggi huruf. Kemiripan ≈ 84% IoU piksel dengan aslinya. Ganti dengan file asli (AI/SVG/PDF) kalau tersedia.
