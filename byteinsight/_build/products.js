// Isi panduan PDF untuk tiap produk BYTE INSIGHT.
// Ubah teks di sini, lalu jalankan: node byteinsight/_build/build.js

const BRAND = {
  name: 'BYTE.INSIGHT',
  handle: '@byteinsight', // GANTI dengan handle IG/TikTok kamu
  // Link unduhan file prompt (Google Drive, Lynk.id, dll). Kosongkan kalau file .txt dikirim langsung.
  downloadUrl: '',
};

const PRODUCTS = [
  {
    slug: '01_Scene-Decoder',
    code: 'BI-01',
    title: 'Scene Decoder',
    subtitle: 'Reference Photo → Scene Replication Prompt',
    command: 'DECODE SCENE',
    need: 'Satu foto referensi adegan yang ingin ditiru, dan foto produkmu sendiri.',
    promptFile: 'BYTE-INSIGHT_Scene-Decoder_System-Prompt.txt',
    about: [
      'Scene Decoder adalah system prompt yang membedah satu foto referensi (iklan, campaign, editorial, atau foto lifestyle) lalu mengubahnya jadi blueprint teks super detail.',
      'Kamu tinggal ganti produknya dengan produkmu sendiri. Hasil akhirnya punya set, sudut kamera, lighting, warna, dan mood yang sama dengan referensi, tapi produknya 100% milikmu.',
      'Ini bukan AI yang "terinspirasi" lalu bikin adegan baru. Tugasnya mereplikasi adegan, dan satu-satunya yang berubah adalah produknya.',
    ],
    edge: [
      ['12 layer analisis', 'Frame, kamera, komposisi, cahaya, bayangan, warna, set, atmosfer, talent, optik, finishing, dan posisi produk.'],
      ['Angka, bukan kata sifat', 'Lensa dalam mm, arah cahaya pakai posisi jam, suhu warna dalam Kelvin, warna dalam HEX, posisi produk dalam % frame.'],
      ['5 blok output', 'Laporan analisis, Master Prompt, Negative Prompt, Quick Prompt (≤700 karakter), dan Fix Commands.'],
      ['Fix Commands', 'Kalimat koreksi siap tempel kalau hasil generate melenceng, dibuat khusus untuk adegan itu.'],
    ],
    steps: [
      ['Pasang prompt', 'Buka chat baru di ChatGPT, Claude, atau Gemini. Tempel seluruh isi file prompt (dari === START === sampai === END ===), lalu kirim.'],
      ['Upload referensi', 'Upload foto referensi yang adegannya ingin kamu tiru, lalu ketik DECODE SCENE. Tambahkan rasio kalau perlu, misalnya DECODE SCENE 4:5.'],
      ['Terima 5 blok', 'AI mengirim [A] Laporan, [B] Master Prompt, [C] Negative Prompt, [D] Quick Prompt, dan [E] Fix Commands.'],
      ['Generate gambar', 'Buka chat BARU di Nano Banana / Gemini Image / ChatGPT Image. Lampirkan HANYA foto produkmu (tanpa foto referensi). Tempel blok [B], lalu tambahkan "Avoid: " diikuti blok [C].'],
      ['Koreksi kalau perlu', 'Kalau cahaya, skala, atau warna meleset, kirim satu baris dari blok [E] di chat yang sama.'],
    ],
    chatDemo: { user: 'DECODE SCENE 4:5', file: 'referensi-campaign.jpg' },
    outputs: [
      ['[A]', 'Scene Decode Report', 'Analisis 12 layer dalam bahasamu'],
      ['[B]', 'Master Prompt', 'Prompt utama, bahasa Inggris'],
      ['[C]', 'Negative Prompt', 'Hal yang harus dihindari'],
      ['[D]', 'Quick Prompt', 'Versi ringkas ≤700 karakter'],
      ['[E]', 'Fix Commands', 'Kalimat koreksi siap tempel'],
    ],
    notes: [
      'Hasil paling stabil di image model yang bisa membaca foto lampiran, seperti Nano Banana (Gemini Image) atau ChatGPT Image. Pakai resolusi 2K–4K kalau tersedia.',
      'Pilih foto referensi yang tajam dan adegannya terlihat jelas. Makin jelas referensinya, makin akurat blueprint-nya.',
      'Foto produkmu sebaiknya memperlihatkan bentuk produk secara utuh, dengan cahaya merata dan tanpa banyak pantulan.',
      'Sudut foto produkmu sebaiknya mirip dengan sudut produk di referensi (depan, 3/4, atau atas). Ini sangat membantu konsistensi.',
      'Generate 3–4 kali lalu pilih yang terbaik. Image model selalu punya variasi.',
      'Kalau ada orang di referensi, prompt hanya mengambil pose dan gaya, bukan wajah atau identitasnya. Ini disengaja supaya aman dipakai komersial.',
      'Cocok untuk fashion, skincare, makanan & minuman, gadget, aksesori, dan produk rumah tangga.',
    ],
  },
  {
    slug: '02_Studio-Packshot',
    code: 'BI-02',
    title: 'Studio Packshot',
    subtitle: 'Phone Photo → Premium Catalogue Prompt',
    command: 'PACKSHOT',
    need: 'Foto produk fashion dari HP, sebaiknya seluruh bentuk produk terlihat.',
    promptFile: 'BYTE-INSIGHT_Studio-Packshot_System-Prompt.txt',
    about: [
      'Studio Packshot adalah system prompt yang mengubah foto produk fashion hasil kamera HP menjadi prompt foto katalog studio kelas e-commerce premium.',
      'AI-nya membedah produk secara forensik: jenis, potongan, bahan, warna (HEX), posisi dan ukuran sablon atau logo, jahitan, sampai trim. Hasilnya 4 prompt komposisi siap pakai.',
      'Yang dirombak hanya cara memotretnya: kamera, cahaya, background, dan framing. Produknya tetap sama persis seperti aslinya.',
    ],
    edge: [
      ['4 komposisi', 'Flat-lay, Folded, Ghost Mannequin, dan Hanger. Pilih satu untuk tiap generate.'],
      ['Product DNA 10 poin', 'Termasuk daftar bagian yang tidak terlihat di foto supaya AI tidak mengarang detail.'],
      ['Risk Points', 'Mendeteksi detail yang rawan salah (teks kecil, jumlah kancing, garis) dan mengunci detail itu di prompt.'],
      ['Background custom', 'Putih (default), abu muda, beige, atau kode HEX warna brand kamu.'],
    ],
    steps: [
      ['Pasang prompt', 'Buka chat baru di ChatGPT, Claude, atau Gemini. Tempel seluruh isi file prompt (dari === START === sampai === END ===), lalu kirim.'],
      ['Upload foto produk', 'Upload foto produkmu (boleh lebih dari satu sudut), lalu ketik PACKSHOT. Opsional: PACKSHOT 1:1 white atau PACKSHOT 4:5 #EDE8E0.'],
      ['Terima hasil', 'AI mengirim [A] Product DNA, [B] 4 prompt komposisi (B1–B4), [C] Negative Prompt, dan [D] Fix Commands.'],
      ['Generate gambar', 'Buka chat BARU di Nano Banana / Gemini Image / ChatGPT Image. Lampirkan foto produk yang sama, tempel SATU prompt dari B1–B4, lalu tambahkan "Avoid: " diikuti blok [C].'],
      ['Koreksi kalau perlu', 'Kalau warna bergeser atau logo berubah, kirim satu baris dari blok [D] di chat yang sama.'],
    ],
    chatDemo: { user: 'PACKSHOT 4:5 white', file: 'hoodie-foto-hp.jpg' },
    outputs: [
      ['[A]', 'Product DNA', 'Analisis 10 poin dalam bahasamu'],
      ['[B1–B4]', 'Composition Prompts', 'Flat-lay · Folded · Ghost · Hanger'],
      ['[C]', 'Negative Prompt', 'Hal yang harus dihindari'],
      ['[D]', 'Fix Commands', 'Kalimat koreksi siap tempel'],
    ],
    notes: [
      'Hasil paling maksimal di Nano Banana (Gemini Image) atau ChatGPT Image. Pakai resolusi 2K–4K kalau ingin di-crop untuk marketplace.',
      'Foto produk dengan seluruh bentuk terlihat (tidak terpotong) memberi hasil paling konsisten. Tambahkan foto detail logo atau label kalau ada.',
      'Default rasio 4:5. Tambahkan 1:1 untuk Shopee/Tokopedia, atau 3:4 untuk katalog.',
      'Generate beberapa kali per komposisi, lalu pilih yang paling sesuai dengan produk asli.',
      'Selalu cek ulang logo dan teks di hasil akhir sebelum dipakai jualan. Kalau ada yang berubah, pakai Fix Commands.',
      'Cocok untuk kaos, hoodie, sweater, kemeja, jaket, celana, jeans, dress, dan outerwear.',
    ],
  },
];

module.exports = { BRAND, PRODUCTS };
