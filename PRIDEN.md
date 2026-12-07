# Priden Blue (PRDN) — brief kerja untuk Claude

Akun **Priden Blue** isinya khusus **Persib Bandung**. Mesin dan alurnya sama dengan KnowByHours Football (baca juga `CLAUDE.md` bagian "Cara kerja", "Aturan konten", "Ukuran & format", dan "Catatan teknis"). Semua aturan di sana tetap berlaku, kecuali yang ditimpa di bawah ini.

## Cara kerja (sama seperti room KnowByHours)

- Kerja sesuai perintah saja. Jangan bikin/kirim konten otomatis, jangan bikin jadwal otomatis.
- **Preview dulu** di chat (PNG/MP4 + caption). Upload ke Drive hanya setelah user bilang **"kirim"**. Posting hanya setelah user bilang **"post"/"posting"**.
- Satu topik = satu konten (folder sendiri).
- Ngobrol ke user: santai, "gue/lo", singkat.

## Fokus konten

- Hanya Persib Bandung: hasil laga, jadwal (jam WIB), klasemen, transfer/rumor, statistik, quote pelatih/pemain, latihan, Bobotoh, Persib di AFC.
- Lawan Persib boleh tampil, tapi sudut pandangnya selalu Persib.
- **Bahasa Indonesia** (teks di gambar, caption, CTA, bubble Reels). Nada boleh lebih fans/Bobotoh, tapi tetap rapi dan faktual.

## Identitas PRDN

- Warna: biru Persib `#123C8C` (terang `#1D55B8`, gelap `#08204F`), putih sebagai aksen. Latar biru dengan **grid gelap** seperti logo.
- Wordmark: **PRDN** tebal + **BLUE.** kecil di kiri bawah. Komponen di `knowbyhours/stabilo/brands.js` (`priden.mark`, `priden.grid`, `priden.logo`, `priden.cta`).
- Kata kunci judul tetap di-highlight (`<span class="hl">`), di brand ini highlight-nya kotak **putih** dengan teks biru.
- Tanpa label kategori.

## Template

- Pakai `knowbyhours/stabilo/football.js` dengan **`brand: 'priden', theme: 'priden'`** di config. Bahasa otomatis `id`.
- Semua layout football bisa dipakai: `coverFull`, `scoreFull`, `split`, `record`, `stats`, `timeline`, `transfer`, `fixtures`, `table`, `player`, `quote`, `facts`, `ask`, dll.
- Contoh: `knowbyhours/konten/priden/contoh-skor.js` (data fiktif).
- Config konten taruh di `knowbyhours/konten/priden/`. Render:
  `node stabilo/football.js konten/priden/<file>.js hasil/priden-<slug>` (dari folder `knowbyhours/`).
- Reels: `stabilo/reel-full.js` (video asli + suara asli, bubble hook bahasa Indonesia, maks 3 MB HEVC).
- Logo klub wajib logo resmi (CDN ESPN `https://a.espncdn.com/i/teamlogos/soccer/500/<id>.png` kalau ada, atau logo resmi klub/liga). Simpan di `knowbyhours/bahan/football/crest/`.

## Sumber & foto

- Fakta minimal **2 sumber**, tulis di caption. Prioritas: situs/akun resmi Persib (persib.co.id, IG @persib), situs/akun resmi liga dan PSSI, AFC, lalu media yang bisa diakses.
- Foto: resmi Persib/liga/federasi (kredit ke mereka), Wikimedia Commons, atau frame dari video resmi. Kredit **di gambar dan di caption**.
- **Dilarang:** Getty, Shutterstock, iStock, AFP, Reuters, AP, gambar AI. Jangan pakai foto arsip untuk peristiwa terkini.
- Jangan minta allowlist untuk megapolitan.kompas.com dan detik.com. Jangan tembus proteksi bot situs mana pun.

## Caption

- Hook di awal, CTA di akhir, sumber + kredit foto ditulis.
- Hashtag: ikut keputusan user (default **tanpa hashtag** seperti akun football, sampai user bilang lain).

## Google Drive

- Folder induk: **"Priden Blue – Konten Harian"** (cari dengan nama; kalau belum ada, buat sejajar folder KnowByHours). Di dalamnya folder per hari (mis. `2026-12-07 Senin`), lalu subfolder per konten (mis. `01 Carousel – Persib 3-0 Lawan`). Tanpa ZIP.
- Nama file & doc caption sama seperti KnowByHours (`IG-FB_slide-01.png`, `TikTok_slide-01.png`, `Reels_1080x1920.mp4`, `00 CAPTION & JADWAL — <judul>`).

## Posting Instagram

- Lewat konektor Windsor.ai (connector `instagram`), **akun Priden Blue** (bukan akun knowbyhours.football `17841413804917319`). Cek akun yang tersambung lewat `get_connectors`; kalau akun Priden belum ada, minta user menyambungkannya dulu.
- Alur sama dengan football: preview → JPEG `IG_post_slide-XX.jpg` → upload Drive + share "anyone with link" (izin user) → `create_carousel_post`/`create_image_post`/`create_video_post` dengan URL `https://drive.google.com/uc?export=download&id=<ID>` → cek `media_permalink` → tandai doc "SUDAH DIPOSTING".

## Yang masih perlu diisi user

- Handle IG asli (sementara `@pridenblue` di `brands.js` dan `handle` di config).
- Akun IG Priden di Windsor.ai.
