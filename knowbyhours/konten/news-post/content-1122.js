const H = 'bahan/photos/hd/';
const nw = s => `<span style="white-space:nowrap">${s}</span>`;
module.exports = { posts: [
  { type: 'single', folder: '01 Reel – Izin RAPP Dicabut', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_rapp_map.jpg', pos: 'center 40%', credit: 'Foto: tangkapan layar video ANTARA', hs: 86,
      title: `${nw('338.536 hektare')} <span class="hl">balik ke negara</span>`, sub: 'Izin konsesi PT RAPP di Riau dicabut. Ada kebun sawit, tambang ilegal, sampai habitat gajah terancam', src: 'ANTARA, CNN Indonesia, Kontan' } ] },
  { type: 'carousel', folder: '02 Carousel – Tank Marinir di Ujung Kulon', slides: [
    { layout: 'news', photo: H + 'd22_tank.jpg', pos: 'center 55%', credit: 'Foto: Dok. Taman Nasional Ujung Kulon via IDN Times', hs: 72, swipe: true,
      title: 'Tank Marinir masuk Ujung Kulon. <span class="hl">Badaknya mau dibawa?</span>', sub: 'Balai TNUK dan Marinir jawab video viral tank amfibi KAPA K-61', src: 'detikcom, IDN Times, Okezone, Kompas TV' },
    { layout: 'text', kick: 'YANG BIKIN RAMAI', title: 'Muncul pas <span class="hl">wacana pindah badak</span>', body: ['Video tank amfibi di Ujung Kulon menyebar beberapa hari setelah muncul wacana memindahkan sebagian badak jawa ke Taman Nasional Alas Purwo, Banyuwangi.', 'Netizen langsung curiga: jangan-jangan tank ini disiapkan buat angkut badak ke luar Ujung Kulon.'], src: 'Kompas TV, Okezone' },
    { layout: 'text', kick: 'PENJELASAN RESMI', title: 'Bukan buat <span class="hl">angkut ke luar</span>', body: ['<b>Balai TNUK:</b> tank KAPA K-61 milik Korps Marinir mendukung penggiringan badak jawa ke JRSCA, area studi dan konservasi yang masih ada di dalam Taman Nasional Ujung Kulon.', '<b>Marinir:</b> penggunaannya tidak terkait rencana relokasi ke Alas Purwo atau kawasan lain di luar Ujung Kulon.'], src: 'detikcom, Okezone, IDN Times' },
    { layout: 'timeline', kick: 'YANG PERLU LO TAHU', title: 'Fakta <span class="hl">singkatnya</span>', items: [
      ['Tank', 'KAPA K-61, kendaraan angkut amfibi Korps Marinir TNI AL.'],
      ['Dasar', 'Kerja sama resmi TNI dan Kementerian Kehutanan untuk pelestarian keanekaragaman hayati.'],
      ['Status', 'Menurut Balai TNUK, belum ada satwa yang diangkut ke luar kawasan Ujung Kulon.', true],
      ['Wacana', 'Kemenhut bilang pemindahan badak ke Alas Purwo masih sebatas wacana.']], note: 'Sumber: detikcom, Okezone, Katadata, Kompas TV' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Badak jawa <span class="hl">tetap di Ujung Kulon?</span>', body: ['Badak jawa cuma tersisa di Ujung Kulon. Aman di rumahnya sendiri, tapi rawan kalau ada bencana besar seperti tsunami.', 'Lo tim tetap di Ujung Kulon atau tim cari habitat kedua? Tulis di komentar.'] },
    { layout: 'cta' } ] },
  { type: 'single', folder: '03 Single – Leo Daniel di Final Hong Kong Open', slug: 'Leo-Daniel-Final', slides: [
    { layout: 'news', photo: H + 'd22_leodaniel.jpg', pos: 'center 30%', credit: 'Foto: Tim Media & Humas PBSI via Medcom', hs: 90,
      title: 'Tinggal satu. <span class="hl">Leo/Daniel di final.</span>', sub: 'Lawan Man Wei Chong/Tee Kai Wun (Malaysia) di final Hong Kong Open hari ini, Minggu 22/11', src: 'Medcom, CNN Indonesia, Republika' } ] },
  { type: 'carousel', folder: '04 Carousel – Jebakan Kerja Rumahan Tenun Tonic', slides: [
    { layout: 'news', photo: H + 'd22_tenun.jpg', pos: 'center 40%', credit: 'Foto: Shonya/detikcom', hs: 74, swipe: true,
      title: 'Kerja rumahan rajut syal. <span class="hl">Ujungnya rugi miliaran.</span>', sub: '95 orang lapor ke Polda Metro Jaya soal dugaan penipuan aplikasi Tenun Tonic', src: 'detikcom, tvOne, Media Indonesia' },
    { layout: 'timeline', kick: 'KRONOLOGINYA', title: 'Dari aplikasi <span class="hl">sampai lapor polisi</span>', items: [
      ['Modus', 'Aplikasi Tenun Tonic menawarkan kerja rumahan sekaligus "investasi" rajut syal.'],
      ['16 Nov', 'Laporan masuk ke Polda Metro Jaya, mewakili 95 korban. Kerugian yang dilaporkan Rp1,9 miliar.', true],
      ['Kalideres', 'Korban mendatangi ruko operasionalnya. Ruko sudah tutup, dan ternyata cuma sewaan.'],
      ['Sekarang', 'Polisi masih menyelidiki. Kabar pemiliknya kabur ke luar negeri belum terkonfirmasi.']], note: 'Sumber: detikcom, tvOne, Media Indonesia' },
    { layout: 'number', kick: 'ANGKA YANG BEREDAR', num: 'Rp200 M?', ns: 180, body: ['Di media sosial beredar klaim kerugian sampai Rp200 miliar. Polisi bilang angka itu belum bisa dipastikan.', 'Yang tercatat di laporan polisi sejauh ini: <b>Rp1,9 miliar</b>.'], src: 'tvOne, Media Indonesia' },
    { layout: 'text', kick: 'BIAR NGGAK KENA', title: 'Tanda kerja rumahan <span class="hl">bodong</span>', body: ['• Disuruh setor uang dulu buat "modal", "deposit", atau naik level.', '• Untung dijanjikan pasti dan cepat, padahal kerjanya gampang banget.', '• Kantor nggak jelas, semua urusan cuma lewat aplikasi atau grup chat.', '• Ragu? Cek dulu ke OJK di kontak 157 sebelum transfer.'] },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Pernah ditawarin <span class="hl">kerja kayak gini?</span>', body: ['Share ke grup keluarga. Yang paling sering kena biasanya yang lagi butuh tambahan pemasukan.', 'Cerita pengalaman lo di komentar biar yang lain ikut waspada.'] },
    { layout: 'cta' } ] },
  { type: 'single', folder: '05 Single – Hamish Daud Jualan Tumbler', slug: 'Hamish-Daud-Tumbler', slides: [
    { layout: 'news', photo: H + 'd22_hamish.jpg', pos: 'center 25%', credit: 'Foto: Instagram @hamishdw via VIVA', hs: 74,
      title: 'Hamish Daud jualan tumbler. <span class="hl">Netizen: asal halal.</span>', sub: 'Klip live TikTok-nya ramai dibahas, komentarnya kebanyakan malah mendukung', src: 'VIVA, Sindonews, Okezone' } ] },
  { type: 'carousel', folder: '06 Carousel – 11 Ruas Tol Gratis Nataru', slides: [
    { layout: 'news', photo: H + 'd22_tol.jpg', pos: 'center 35%', credit: 'Foto: ANTARA/HO-Jasa Marga', hs: 86, swipe: true,
      title: 'Libur Nataru, <span class="hl">11 ruas tol gratis</span>', sub: 'Total 244,95 km di Sumatera, Jawa, dan IKN. Simpan dulu daftarnya.', src: 'Kementerian PU/BPJT via Disway, Okezone, Metro TV' },
    { layout: 'timeline', kick: 'SUMATERA 3 RUAS · KALIMANTAN 1 RUAS', title: 'Sumatera <span class="hl">dan akses IKN</span>', items: [
      ['01', 'Sigli–Banda Aceh, seksi Padang Tiji–Seulimeum'], ['02', 'Rengat–Pekanbaru, segmen Bypass Pekanbaru–IC Siak'], ['03', 'Palembang–Betung, seksi Kramasan–Betung'],
      ['11', 'Akses Tol IKN seksi 3A, 3A2, 3B, 3B2, 5A, 5B, dan Jembatan Pulau Balang', true]], note: 'Sumber: Kementerian PU/BPJT via Disway, Okezone, Metro TV' },
    { layout: 'timeline', kick: 'JAWA · 7 RUAS', title: 'Yang <span class="hl">di Jawa</span>', items: [
      ['04', 'Serang–Panimbang, seksi Rangkasbitung–Cileles'], ['05', 'Kamal–Teluknaga–Rajeg, Ramp 1 JC Sedyatmo'], ['06', 'Ciawi–Sukabumi, seksi Cibadak–Sukabumi Barat'],
      ['07', 'Jakarta–Cikampek II Selatan, seksi Kutanegara–Sadang'], ['08', 'Yogyakarta–Bawen, seksi JC Sleman–SS Banyurejo'], ['09', 'Yogyakarta–Bawen, seksi SS Ambarawa–JC Bawen'], ['10', 'Probolinggo–Banyuwangi, seksi Paiton–Besuki']], note: 'Sumber: Kementerian PU/BPJT via Disway, KilasJatim' },
    { layout: 'text', kick: 'SEBELUM LEWAT', title: 'Cek <span class="hl">aturannya dulu</span>', body: ['• Sebagian besar ruas dibuka dua jalur dua arah, khusus kendaraan Golongan I non-bus.', '• Tanggal bukanya belum seragam, menyesuaikan kondisi lapangan dan kebijakan kepolisian.', '• Pantau info resmi BPJT dan operator tol sebelum berangkat.'], src: 'Disway, Mediakompeten' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Libur akhir tahun <span class="hl">lo ke mana?</span>', body: ['Simpan postingan ini biar nggak lupa pas berangkat.', 'Tag temen yang tiap Nataru pasti lewat tol.'] },
    { layout: 'cta' } ] },
] };
