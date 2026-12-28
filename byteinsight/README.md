# Byte Insight: mesin konten

Identitas **Newsroom** buat @ai.byteinsight (IG, TikTok, Threads, FB), media teknologi & AI.

| Token | HEX | Pakai buat |
|---|---|---|
| Paper | `#F3F1EC` | latar utama terang |
| Ink | `#0E0E10` | teks & latar gelap |
| Electric | `#1F4BFF` | aksen utama, highlight, piksel logo |
| Signal | `#FF5A1F` | breaking / label BARU (secukupnya) |
| Stone | `#E6E2D8` | panel di latar terang |
| Grey | `#5E5C57` | teks sekunder |

Font (OFL, ada di `fonts/` + lisensinya): **Bricolage Grotesque** (judul), **IBM Plex Sans** (isi), **IBM Plex Mono** (label/sumber).

## Isi folder

| File | Isi |
|---|---|
| `engine/brand.js` | warna, font, logo (mark, lockup, stacked, watermark), komponen dasar |
| `engine/templates.js` | layout: `cover`, `isi`, `explainer`, `berita`, `banding`, `tips`, `quote`, `cta`, `reelcover` |
| `engine/post.js` | render carousel → `IG-FB_slide-01.png` (1080x1350) + `TikTok_slide-01.png` (1080x1920) |
| `engine/reel.js` | Reels 1080x1920 30fps HEVC (`hvc1`), video + suara asli, bubble hook / kotak caption, end card |
| `engine/brandkit.js` | generate ulang seluruh brand kit |
| `konten/contoh/` | contoh config |
| `brand-kit/01_Logo/` | semua file logo (PNG cutout/latar, SVG ikon, foto profil, watermark) |

Jalankan dari folder `byteinsight/`. Bahan (foto/video) taruh di `bahan/`, hasil di `hasil/`. Dua folder ini nggak di-commit.

```bash
node engine/brandkit.js hasil/brand-kit                         # brand kit lengkap
node engine/post.js konten/contoh/semua-template.js hasil/tes   # carousel
node engine/reel.js konten/contoh/reel.js hasil/reel.mp4         # Reels
```

### Config carousel
`{ slides:[{layout, theme:'paper'|'ink'|'blue'|'signal', ...}], noCTA, ctaQ, caption }`. Slide CTA otomatis ditambah di akhir (matikan pakai `noCTA:true`). `file:'COVER'` → `IG-FB_COVER.png`. Highlight kata kunci pakai `<span class="hl">…</span>`. Foto: `img:'bahan/x.jpg'`, kredit wajib di `credit` (tampil di gambar) dan di caption.

### Config Reels
`{ segments:[{file,s,d,crop}], credit, look:'top'|'simple', bubble:{style:'bubble'|'box', kick, text, until:5|'all', top, tail:'up', tailX, minW}, endText|null, crf }`. Maks 3 MB: kalau lebih, naikkan `crf` (32→36) atau potong segmen.

### Zona aman
Feed: margin 72. TikTok/Story: atas 210, bawah 380, kanan 140. Cover Reels: teks di tengah 1080x1440 (grid IG 3:4).

### Series tetap
Byte Brief (berita singkat) · Kenapa Penting? (explainer) · Tools Minggu Ini · Coba Langsung (Reels demo) · Adu Spek · Cek Fakta Tekno · Aman Digital
