# BYTE INSIGHT — Produk Prompt AI

| Folder | Produk | Perintah | Isi yang dikirim ke pembeli |
|---|---|---|---|
| `01_Scene-Decoder/` | **Scene Decoder**: foto referensi → prompt untuk meniru adegannya dengan produk sendiri | `DECODE SCENE` | `.pdf` panduan + `.txt` prompt |
| `02_Studio-Packshot/` | **Studio Packshot**: foto produk fashion dari HP → 4 prompt foto katalog (flat-lay, folded, ghost mannequin, hanger) | `PACKSHOT` | `.pdf` panduan + `.txt` prompt |

File `.md` adalah sumber utama. File `.txt` dan `.pdf` dibuat otomatis dari file itu.

## Mengubah lalu build ulang

1. Ubah prompt di file `.md` (hanya teks di antara `=== START ===` dan `=== END ===` yang masuk ke `.txt`).
2. Ubah teks panduan, handle, dan link unduhan di `_build/products.js` (`BRAND.handle`, `BRAND.downloadUrl`).
3. Opsional: taruh 2–4 contoh hasil (`.jpg`/`.png`) di `<produk>/contoh/`, maka halaman "Contoh Hasil" otomatis ditambahkan.
4. Jalankan dari root repo:

```bash
node byteinsight/_build/build.js
```

Butuh Node.js dan Playwright (Chromium), serta font Inter dan JetBrains Mono.

Teks untuk etalase jualan ada di `LISTING.md`.
