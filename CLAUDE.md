# KnowByHours — brief kerja untuk Claude

Repo ini berisi mesin pembuat konten KnowByHours (folder `knowbyhours/`). Baca `knowbyhours/README.md` untuk perintah render. Brief ini berisi aturan tetap dari pemilik akun. Ikuti semuanya tanpa perlu diingatkan lagi.

> **Akun Priden Blue (khusus Persib Bandung):** kalau user minta konten Priden/PRDN/Persib, ikuti `PRIDEN.md`.

## Cara kerja

- **Kerja sesuai perintah saja.** Jangan bikin atau kirim konten otomatis, dan jangan bikin jadwal otomatis.
- **Preview dulu.** Kirim hasil (PNG/MP4 + caption) sebagai preview di chat. Upload ke Google Drive hanya setelah user bilang **"kirim"**.
- Topik yang berbeda = konten yang berbeda (folder sendiri).
- Bahasa ke user: santai, "gue/lo", singkat dan jelas.

## Identitas "Stabilo"

- Warna: hitam `#0B0B0C`, kuning `#FFE14D`, putih, abu `#8A8A8F`. Font Anton (judul) + Archivo (teks).
- Kata kunci di judul diberi highlight kuning (`<span class="hl">`).
- Simbol K, wordmark KNOWBYHOURS dengan kata KNOW di-highlight. Komponen ada di `knowbyhours/stabilo/gen.js` (`sym`, `wm`, `lockup`).
- Template favorit user: **Feature** (`stabilo/feature.js`). Warna latar mengikuti topik, kuning tetap aksen, cover harus framing-nya rapi (wajah tidak terpotong, judul tidak menabrak frame).
- Tanpa label kategori.

## Aturan konten

- Suara copywriter manusia, jangan terdengar seperti AI. Nada caption mengikuti topik.
- Setiap post punya **hook** dan **CTA**.
- Fakta minimal dikonfirmasi **2 sumber**. Tulis sumber di caption.
- Foto terang, sumber minimal 720p, output 1080. Jangan pakai foto arsip untuk peristiwa terkini.
- **Dilarang:** foto/video Getty, Shutterstock, iStock, AFP, Reuters, AP, dan gambar AI.
- Kredit foto/video ditulis **di gambar dan di caption**.
- Tersangka pidana: wajah ditutup hitam dan nama ditulis inisial.
- Reels harus **video asli dengan suara asli**, bukan grafis animasi.

## Ukuran & format

| Output | Ukuran |
|---|---|
| IG/FB | 1080x1350 PNG |
| TikTok | 1080x1920 PNG |
| Video/Reels | 1080x1920, 30fps, HEVC (`libx265`, `-tag:v hvc1`), **maks 3 MB** (naikkan `crf` kalau lebih) |

Reels layar penuh dengan bubble hook di detik awal: `stabilo/reel-full.js` (lihat contoh `konten/reel/reel-full-jokowi.js`). Bubble jangan menutupi wajah; kalau perlu taruh di bawah wajah dengan `tail:'up'`.

## Google Drive

- Folder induk: **"KnowByHours – Konten Harian"** (cari dengan nama). Di dalamnya ada folder per hari, misalnya `2026-12-04 Jumat`.
- Satu subfolder per konten, **tanpa ZIP**.
- Nama file: `IG-FB_slide-01.png`, `TikTok_slide-01.png`, `IG-FB_COVER.png`, `TikTok_COVER.png`, video `Reels_1080x1920.mp4`.
- Caption dalam Google Doc berjudul `00 CAPTION & JADWAL — <judul>` (upload teks `text/plain` supaya jadi Google Doc).
- Upload file biner lewat konektor Drive: taruh file di scratchpad lalu pakai referensi `sha256:<hash>:<path absolut>` dengan `disableConversionToGoogleType: true`.

## Catatan teknis

- Render: Node + Playwright (Chromium sudah terpasang di sesi cloud) lalu ffmpeg. Jalankan dari folder `knowbyhours/`.
- Bahan (foto/video sumber) taruh di `knowbyhours/bahan/` atau scratchpad. Hasil render jangan di-commit (sudah di `.gitignore`).
- Link Instagram dari user: ambil kode post-nya (`curl -sIL` link `/share/`), lalu `yt-dlp --write-info-json "https://www.instagram.com/reel/<KODE>/"`. Pakai format `/reel/`; `/share/` dan `/p/` sering dialihkan ke login. Coba ulang beberapa kali sebelum minta file ke user.
- Transkripsi: `tools/sttw.py` (faster-whisper `medium`). Model di-download sekali ke scratchpad; pakai `HF_HUB_DISABLE_XET=1`.
- Banyak situs berita lokal diblokir proxy. Jangan minta tambah allowlist untuk megapolitan.kompas.com dan detik.com (sudah ditolak user). Pakai sumber lain yang bisa diakses.
- Simpan perubahan skrip/template ke branch `knowbyhours-konten`, lalu commit dan push.

## Akun knowbyhours.football (info bola seluruh dunia)

- Identitas tetap Stabilo, dengan tag **FOOTBALL** di logo.
- **Konten dalam bahasa Inggris** (teks di gambar, caption, CTA, bubble Reels), **kecuali konten tentang tim Indonesia** (Timnas, klub liga Indonesia, termasuk saat main di AFC): pakai bahasa Indonesia (`lang:'id'`; tema `indo` otomatis). Ngobrol ke user tetap bahasa Indonesia santai.
- Template: `stabilo/football.js` (contoh per topik di `konten/football/`).
- Format yang direncanakan: Skor Akhir, Transfer, Jadwal (jam WIB), Klasemen, Statistik, Quote pelatih/pemain.
- Foto pertandingan kebanyakan milik Getty/AFP/Reuters/AP, dan itu dilarang. Pakai foto resmi klub/liga/federasi (kredit ke mereka), Wikimedia Commons, atau frame dari video resmi klub.
- Reels: hindari cuplikan siaran TV (rawan klaim hak cipta). Pakai konferensi pers, video akun resmi klub/pemain (dengan kredit), latihan, atau perkenalan pemain.
- Konten football disimpan di folder Drive terpisah: **"KnowByHours Football – Konten Harian"** (sejajar dengan folder akun utama). Strukturnya sama: folder per hari, lalu subfolder per konten (mis. `01 Carousel – Toulouse 0-2 PSG`).
- Catatan: `read_file_content` Drive kadang salah menampilkan emoji (jadi "ð") dan memotong akhir teks. Cek isi Google Doc pakai `download_file_content` (export `text/plain`), jangan upload ulang.
- **Logo klub wajib logo resmi**, jangan lingkaran kode. Ambil dari CDN ESPN: `https://a.espncdn.com/i/teamlogos/soccer/500/<id>.png` (PNG transparan 500px; id klub ada di URL logo pada halaman laga ESPN). Simpan di `bahan/football/crest/`, pakai lewat `teams: {KODE: {name, crest}}`. **Klub Indonesia:** logo ESPN banyak versi lama (Borneo, PSM, Arema, Persib) → pakai logo terbaru dari grafik resmi liga/klub, simpan di `bahan/football/crest/id/`.
- **Caption football tanpa hashtag.**
- **Posting ke Instagram @knowbyhours.football** lewat konektor Windsor.ai (connector `instagram`, akun `17841413804917319`, aksi `create_carousel_post` / `create_image_post` / `create_video_post`). Posting hanya kalau user bilang "post"/"posting" untuk konten itu. Alurnya:
  1. Preview dulu di chat.
  2. Konversi slide IG-FB ke JPEG (`IG_post_slide-XX.jpg`, Instagram wajib JPEG, maks 8 MB).
  3. Upload JPEG ke subfolder konten di Drive, lalu share "anyone with link" (reader).
  4. Posting dengan URL `https://drive.google.com/uc?export=download&id=<ID>`.
     Reels: upload `Reels_1080x1920.mp4` + `Reels_COVER.jpg` (thumbnail 9:16, JPEG), share dua-duanya, lalu `create_video_post` dengan `video_url`, `cover_url`, `share_to_feed: true`.
  5. Cek permalink lewat `get_data` (field `media_id`, `media_permalink`), lalu arsipkan PNG + doc caption (tandai "SUDAH DIPOSTING" + link).

