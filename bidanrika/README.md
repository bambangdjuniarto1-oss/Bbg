# Bidan Rika — Mom & Baby Care · mesin konten

Skrip, template, font, dan logo untuk konten IG/TikTok **@momandbabycarebidanrika**.
Hasil render (PNG/MP4) tidak di-commit, semuanya masuk ke Google Drive folder "Bidan Rika – Konten".

## Identitas singkat

| | |
|---|---|
| Warna (Opsi A, default) | Terakota `#C2735A` · Terakota Tua `#9E5641` · Cream `#FBF5EF` · Blush `#F4E1D8` · Sage `#8FA58C` · Sage Tua `#5C7559` · Cokelat Tua `#3B2A25` |
| Font | **Quicksand** (judul & wordmark) + **Nunito** (teks), keduanya OFL, ada di `fonts/` |
| Logo | Ilustrasi tangan Bunda + tangan Si Kecil, digambar ulang jadi vektor di `mesin/brand.js` (sementara, sampai ada file logo asli) |

Opsi palet lain (B Dusty Rose, C Peach Clay) ada di `PALETTES`. Ganti palet: `PALET=B node brandkit.js`.

## Isi folder

| Path | Isi |
|---|---|
| `mesin/brand.js` | Token warna, cek kontras, font, ilustrasi & logo (utama/horizontal/bulat/putih), ikon layanan, ornamen, pola, placeholder foto |
| `mesin/templates.js` | Layout: `edu_cover`, `edu_isi`, `edu_sumber`, `cta`, `testimoni`, `promo`, `layanan`, `reels_cover`, `story_booking`, `highlight` |
| `mesin/shot.js` | Renderer Playwright (HTML → PNG) |
| `render.js` | Render satu konten dari config JSON |
| `brandkit.js` | Bikin seluruh brand kit + halaman guideline ke `out/brandkit/` |
| `konten/contoh/` | Contoh config tiap template |
| `fonts/` | Quicksand & Nunito (woff2) + lisensi OFL |

## Cara pakai

```bash
cd bidanrika
npm install                 # cuma perlu kalau mau update font
node brandkit.js            # → out/brandkit/
node render.js konten/contoh/edukasi-cukup-asi.json   # → out/contoh-edukasi-cukup-asi/
```

Tiap config menghasilkan `IG-FB_slide-01.png` (1080x1350) dan `TikTok_slide-01.png` (1080x1920).
Slide dengan `"nama": "COVER"` jadi `IG-FB_COVER.png` / `TikTok_COVER.png`. `"ukuran": ["TikTok"]` = hanya 1920.

Format teks di config: `*kata*` di judul → warna terakota; `**tebal**` dan `*miring*` di teks isi.
Foto: isi `"foto": "../../bahan/nama-file.jpg"` (path relatif dari file config). Kosong = placeholder.

## Aturan

- Foto/video hanya dokumentasi asli dari Bidan Rika. Tanpa foto stok, watermark, atau gambar AI.
- Edukasi minimal 2 sumber (Kemenkes, IDAI, WHO/UNICEF, jurnal) → slide `edu_sumber`.
- Testimoni: samarkan nama & nomor klien.
- Jangan commit nomor WA, screenshot, atau data klien. Taruh bahan di `bahan/` (di-ignore).
