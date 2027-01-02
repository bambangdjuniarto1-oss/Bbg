# KnowByHours — skrip pembuat konten

Skrip, template, font, dan logo untuk membuat konten KnowByHours (identitas "Stabilo": hitam #0B0B0C, kuning #FFE14D, putih, abu #8A8A8F; font Anton + Archivo).
Hasil render (PNG/MP4) tidak disimpan di sini, semuanya ada di Google Drive.

## Isi folder

| Folder | Isi |
|---|---|
| `stabilo/` | Mesin render: `gen.js` (komponen brand + generator brand kit), `post.js` (template berita lama), `news.js`, `feature.js` (template Feature), `feature-pdm.js`, `carvid.js` (slide video carousel), `reel.js` (Reels 1080x1920), `reel-full.js` (Reels layar penuh + bubble hook di awal), `football.js` + `football-themes.js` (akun knowbyhours.football) |
| `stabilo/fonts/` | Anton dan Archivo (TTF/WOFF2) beserta lisensi OFL |
| `tools/` | Skrip bantu Python: unduh video HLS, cari og:image, cari foto Wikimedia Commons, transkripsi Whisper |
| `brand-kit/` | Logo PNG (`01_Logo`), halaman brand kit HTML, dan README brand kit |
| `konten/` | Contoh config tiap konten yang pernah dibuat (berita, feature, reel, carousel video) |

## Persiapan

- Node.js 18+ dan Playwright dengan Chromium (`npm i playwright` lalu `npx playwright install chromium`)
- ffmpeg dengan libx265 (untuk video)
- Python 3 + `faster-whisper` dan `numpy` (hanya untuk transkripsi)

Semua perintah dijalankan dari folder `knowbyhours/`. Foto dan video bahan ditaruh di `bahan/` (folder ini tidak ikut di-commit). Path di config contoh menunjuk ke `bahan/...`, jadi sesuaikan dengan file milikmu.

## Cara menjalankan

Semua perintah render menghasilkan dua versi: `IG-FB_1080x1350/` dan `TikTok_1080x1920/`.

**Carousel template Feature** (warna latar mengikuti topik, kuning tetap jadi aksen):

```bash
node stabilo/feature.js konten/feature/silva/stills.js hasil/silva
```

Layout yang tersedia: `cover`, `story`, `facts`, `quotes`, `note`, `ask`. Tema diatur lewat `theme: {deep, mid, dark, tint, pattern, frame}`. Slide CTA ditambahkan otomatis, kecuali config memakai `noCTA: true`.

**Slide video untuk carousel** (1080x1350, suara asli dan subtitle):

```bash
node stabilo/carvid.js konten/feature/silva/vid.js hasil/silva/IG-FB_slide-02.mp4
```

Naikkan `crf` di config kalau file lebih dari 3 MB.

**Reels** (1080x1920, 30fps, HEVC):

```bash
node stabilo/reel.js konten/reel/reel-fam.js hasil/reel-fam.mp4
```

**Reels layar penuh** (video asli memenuhi layar, bubble hook muncul hanya di detik-detik awal, default 5 detik):

```bash
node stabilo/reel-full.js konten/reel/reel-full-jokowi.js hasil/reel-jokowi.mp4
```

Atur `bubble.until` (detik), `bubble.top` (posisi), `bubble.size`, dan `bubble.tail: 'up'` + `tailX` kalau bubble ditaruh di bawah wajah. Pakai `endText: null` untuk menghapus end card.

Gaya simpel ala kotak caption (watermark kecil di tengah atas, kotak caption tetap sepanjang video, cocok buat nutup teks bawaan video): pakai `look: 'simple'` dan `bubble: {style: 'box', until: 'all', top, minW}`. Contoh: `konten/reel/reel-box-jungkook.js`.

**Football (@knowbyhours.football)** — gaya Feature, logo pakai tag FOOTBALL, CTA ke @knowbyhours.football. Teks default bahasa Inggris (SWIPE, P/W/D/L/GD/PTS, RUMOUR → OFFICIAL, CTA "NOW YOU KNOW."). Konten tim Indonesia pakai `lang:'id'` (GESER, M/MN/S/K/SG/POIN, RUMOR → RESMI, CTA "UDAH TAHU?"); tema `indo` otomatis `id`. Zona waktu jadwal default WIB, ganti dengan `tz`:

```bash
node stabilo/football.js konten/football/contoh-hasil.js hasil/fb-hasil
```

Tema (`theme:'ucl'`) ada di `stabilo/football-themes.js`: `news`, `hasil`, `transfer`, `ucl`, `uel`, `uecl`, `afc`, `epl`, `laliga`, `seriea`, `bundes`, `ligue1`, `indo`. Override sebagian: `theme:{base:'ucl', pattern:'dots'}`.
Tim ditulis sekali di `teams` (kode 3 huruf, `name`, `color`, `color2`, opsional `crest` = logo resmi). Slide tanpa `photo` menampilkan placeholder.

| Layout | Untuk |
|---|---|
| `cover`, `coverFull` | Cover bingkai Feature / foto penuh (opsi `chip`: BREAKING, HIGHLIGHTS, OFFICIAL) |
| `score` | Skor akhir: papan skor, pencetak gol, venue + jam WIB (`pen` untuk adu penalti) |
| `scoreFull` | Skor akhir gaya scorecard: foto pemain penuh + papan skor di bawah, pencetak gol per sisi (`events`, tipe `og`/`pen`/`red`), `zoom` untuk crop rapat. Contoh: `contoh-scorefull.js` |
| `stats` | Statistik laga, bar dua sisi |
| `timeline` | Momen kunci per menit (`goal`, `pen`, `own`, `red`, `yellow`, `var`, `sub`, `miss`, `ht`) |
| `transfer` | Dari → ke, detail, meter status RUMOUR / TALKS / HERE WE GO / OFFICIAL |
| `fixtures` | Jadwal jam WIB (`['tgl','SATURDAY 6 DEC']` untuk judul tanggal) |
| `table` | Klasemen + zona warna (`ucl`, `uel`, `uecl`, `po`, `deg`) dan baris highlight `hi` |
| `player` | Statistik pemain (angka besar 2 kolom) |
| `quote` | Quote pelatih/pemain |
| `facts`, `note`, `ask` | Sama seperti Feature |

Contoh per topik (data fiktif) ada di `konten/football/contoh-*.js`: news, hasil, transfer, ucl, uel, afc, highlight, timnas (bahasa Indonesia). Reels football: `reel-full.js` dengan `tag:'FOOTBALL'` dan `handle` (lihat `konten/football/reel-highlight-contoh.js`).

**Template berita lama** (single dan carousel):

```bash
node stabilo/post.js konten/news-post/content-1123.js hasil/2026-11-23
```

**Membuat ulang semua PNG brand kit** (logo, watermark, banner, elemen grafis):

```bash
node stabilo/gen.js
```

Hasilnya masuk ke `brand-kit/generated/`, atau ke folder di `KBH_BRANDKIT` kalau variabel itu diisi. Untuk satu bagian saja, tambahkan nama bagiannya: `logos`, `watermarks`, `profiles`, `banners`, `templates`, `examples`, `elements`, atau `guide`.

## Skrip bantu (`tools/`)

```bash
python3 tools/hls.py <url-index.m3u8> bahan/video.ts
```

Unduh video HLS (misalnya ANTARA 1080p), lalu jalankan `ffmpeg -i video.ts -c copy video.mp4`.

```bash
python3 tools/sttw.py medium bahan/models bahan/video.mp4
```

Transkripsi bahasa Indonesia dengan timestamp per kata, untuk subtitle. Pakai `sttw_en.py` untuk bahasa Inggris, atau `stt.py` kalau cukup per kalimat.

```bash
python3 tools/ogimg.py <url-artikel>
```

Ambil og:image dan kandidat kredit foto dari sebuah artikel. Kalau perlu foto Wikimedia Commons, pakai `tools/commons.py <kata kunci>`.

## Aturan konten singkat

- Tanpa label kategori. Foto terang, sumber minimal 720p, output 1080.
- Reels harus video asli dengan suara asli, bukan grafis animasi.
- Kredit foto atau video ditulis di gambar dan di caption.
- Tersangka pidana: wajah ditutup dan nama ditulis inisial.
- Ukuran: IG/FB 1080x1350, TikTok 1080x1920, video 1080x1920 30fps HEVC maksimal 3 MB.

## Priden Blue (Persib)

Brand kedua di mesin football: tambahkan `brand: 'priden', theme: 'priden'` di config (bahasa otomatis Indonesia). Komponen brand ada di `stabilo/brands.js`, contoh di `konten/priden/contoh-skor.js`, brief lengkap di `../PRIDEN.md`.

### Reels panel (`stabilo/reel-panel.js`)

Hook di panel atas, video di bawah, plus thumbnail. Cocok buat sumber 4:5 atau klip pendek yang di-loop.

```bash
node stabilo/reel-panel.js konten/reel/reel-panel-speed.js hasil/speed
```
