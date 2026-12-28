// Peta AI: gunung es tools AI, dari Pemula sampai "AI lo sendiri".
const LV = ['PEMULA', 'PRAKTISI', 'EXPERT', 'DASAR'];
module.exports = {
  ctaTheme: 'ink',
  slides: [
    { layout: 'gunung', no: 'PETA AI · 01', headline: 'Kebanyakan orang<br>cuma tahu <span class="hl">ChatGPT</span>', levels: LV,
      tools: [
        { k: 'chatgpt', name: 'ChatGPT', role: 'buat semuanya', lv: 0, side: 'r' },
        { k: 'claude', name: 'Claude', role: 'buat mikir', lv: 1, side: 'l' }, { k: 'cursor', name: 'Cursor', role: 'buat ngoding', lv: 1, side: 'l' },
        { k: 'notion', name: 'Notion AI', role: 'buat ngatur kerja', lv: 1, side: 'l' }, { k: 'n8n', name: 'n8n', role: 'buat otomasi', lv: 1, side: 'l' },
        { k: 'notebooklm', name: 'NotebookLM', role: 'buat riset', lv: 1, side: 'r' }, { k: 'v0', name: 'v0', role: 'buat bikin tampilan', lv: 1, side: 'r' },
        { k: 'manus', name: 'Manus', role: 'buat ngerjain tugas', lv: 1, side: 'r' }, { k: 'higgsfield', name: 'Higgsfield', role: 'buat video', lv: 1, side: 'r' },
        { k: 'claudecode', name: 'Claude Code', role: 'buat bikin produk', lv: 2, side: 'l' }, { k: 'mcp', name: 'MCP', role: 'buat nyambungin', lv: 2, side: 'l' },
        { k: 'ollama', name: 'Ollama', role: 'buat model lokal', lv: 2, side: 'l' },
        { k: 'hermes', name: 'Hermes Agent', role: 'buat bikin agent', lv: 2, side: 'r' }, { k: 'opencode', name: 'OpenCode', role: 'buat ngoding', lv: 2, side: 'r' },
        { k: 'comfyui', name: 'ComfyUI', role: 'buat bikin gambar', lv: 2, side: 'r' },
        { k: 'sendiri', name: 'AI lo sendiri', role: 'privasi + praktis', lv: 3, side: 'r' },
      ] },
    { layout: 'level', lv: 0, title: 'Level 1: <span class="hl">Pemula</span>', dek: 'Pucuk gunung es. Yang keliatan sama semua orang.',
      cards: [{ k: 'chatgpt', name: 'ChatGPT', role: 'buat semuanya', desc: 'Nanya, bikin caption, nulis email, sampai curhat. Semuanya ke satu tempat.' }],
      sections: [{ k: 'CIRI-CIRINYA', items: ['Apa-apa ditanyain ke satu chatbot', 'Jawabannya oke, tapi gitu-gitu aja', 'Bolak-balik copy-paste ke aplikasi lain'] },
        { k: 'NGGAK SALAH KOK', text: '<b style="color:#fff">Semua orang mulai dari sini.</b> Masalahnya, banyak yang berhenti di sini dan ngira AI cuma segini. Padahal ini baru pucuknya.' }],
      callout: { a: 'Naik level kalau', b: 'lo mulai mentok sama jawabannya' } },
    { layout: 'level', lv: 1, kick: 'LEVEL 2 · 1/2', title: 'Level 2: <span class="hl">Praktisi</span>', dek: 'Mulai pakai tool yang beda buat kerjaan yang beda.',
      cards: [
        { k: 'claude', name: 'Claude', role: 'buat mikir', desc: 'Enak diajak mikir panjang. Kasih draf proposal lo, dia bantu cari bolongnya di mana.' },
        { k: 'cursor', name: 'Cursor', role: 'buat ngoding', desc: 'Editor kode yang ada AI-nya. Lo bilang mau ngubah apa, dia yang nulis kodenya.' },
        { k: 'notion', name: 'Notion AI', role: 'buat ngatur kerja', desc: 'AI di dalam catatan lo. Hasil meeting tinggal diringkas, langsung jadi to-do.' },
        { k: 'n8n', name: 'n8n', role: 'buat otomasi', desc: 'Nyambungin aplikasi biar jalan sendiri. Ada DM masuk, otomatis kecatat di spreadsheet.' }] },
    { layout: 'level', lv: 1, kick: 'LEVEL 2 · 2/2', title: 'Level 2: <span class="hl">Praktisi</span>', dek: 'Masih level yang sama, beda kerjaan.',
      cards: [
        { k: 'notebooklm', name: 'NotebookLM', role: 'buat riset', desc: 'Upload PDF, link, atau video. Lo nanya, dia jawab cuma dari bahan yang lo kasih.' },
        { k: 'v0', name: 'v0', role: 'buat bikin tampilan', desc: 'Ketik mau halaman website kayak gimana, dia bikinin tampilannya.' },
        { k: 'manus', name: 'Manus', role: 'buat ngerjain tugas', desc: 'Lo kasih tugas, dia buka browser sendiri, nyari, terus balikin hasil jadinya.' },
        { k: 'higgsfield', name: 'Higgsfield', role: 'buat video', desc: 'Bikin video dari gambar atau prompt. Banyak dipakai buat konten dan iklan.' }] },
    { layout: 'level', lv: 2, kick: 'LEVEL 3 · 1/2', title: 'Level 3: <span class="hl">Expert</span>', dek: 'Biasanya cuma dipakai orang yang udah ngulik.',
      cards: [
        { k: 'claudecode', name: 'Claude Code', role: 'buat bikin produk', desc: 'AI yang kerja langsung di folder project lo. Baca kode, nulis, ngetes, sampai beres.' },
        { k: 'mcp', name: 'MCP', role: 'buat nyambungin', desc: 'Standar terbuka biar AI bisa nyambung ke aplikasi dan data lo: Drive, kalender, database.' },
        { k: 'ollama', name: 'Ollama', role: 'buat model lokal', desc: 'Jalanin model AI open-source di laptop sendiri. Bisa jalan tanpa internet.' }],
      callout: { a: 'Cocok kalau', b: 'lo pengen AI ikut kerja, bukan cuma ngobrol' } },
    { layout: 'level', lv: 2, kick: 'LEVEL 3 · 2/2', title: 'Level 3: <span class="hl">Expert</span>', dek: 'Masih level yang sama, lebih dalam lagi.',
      cards: [
        { k: 'hermes', name: 'Hermes Agent', role: 'buat bikin agent', desc: 'Agent open-source dari Nous Research. Memorinya disimpan di mesin lo, makin lama makin ngerti kebiasaan lo.' },
        { k: 'opencode', name: 'OpenCode', role: 'buat ngoding', desc: 'Mirip Claude Code, tapi open-source. Bisa pakai model AI mana aja, termasuk yang lokal.' },
        { k: 'comfyui', name: 'ComfyUI', role: 'buat bikin gambar', desc: 'Bikin gambar atau video pakai alur yang lo susun sendiri, kayak nyusun lego. Bisa diatur detail banget.' }],
      callout: { a: 'Cocok kalau', b: 'lo suka ngulik dan nggak takut setting' } },
    { layout: 'level', lv: 3, title: 'Dasar: <span class="hl">AI lo sendiri</span>', dek: 'Paling bawah. Paling sedikit yang sampai sini.',
      cards: [{ k: 'sendiri', name: 'AI lo sendiri', role: 'buat privasi + praktis', desc: 'AI yang jalan di tempat lo sendiri dan udah ngerti cara kerja lo.' }],
      sections: [{ k: 'BENTUKNYA KAYAK GINI', items: ['Model AI jalan di laptop atau server lo', 'Nyambung ke file dan aplikasi yang lo pakai', 'Ngerjain tugas rutin tanpa disuruh ulang'] },
        { k: 'KENAPA INI DASARNYA', text: '<b style="color:#fff">Datanya nggak keluar ke mana-mana.</b> Contoh: semua catatan klien ada di laptop, lo tinggal nanya "klien mana yang belum gue follow up minggu ini?". Nggak perlu upload apa-apa.' }],
      callout: { a: 'Pakai ini kalau', b: 'data lo sensitif' } },
  ],
  caption: `Lo ada di level mana?

Kebanyakan orang berhenti di ChatGPT dan ngira AI cuma segitu. Padahal di bawahnya ada tools buat riset, ngoding, bikin video, sampai AI yang jalan di laptop lo sendiri.

Simpan dulu biar nggak lupa. Terus komen level lo: 1, 2, 3, atau DASAR 👇

Logo milik masing-masing perusahaan.

#ByteInsight #AI #AITools #ProduktifPakaiAI #TeknologiAI`,
};
