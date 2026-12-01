const H = 'bahan/photos/hd/';
module.exports = { posts: [
  { type: 'single', folder: '01_Reel_IShowSpeed-GTA-VI', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_speed.jpg', pos: 'center 40%', credit: 'Foto: tangkapan layar live IShowSpeed / YouTube', hs: 90,
      title: 'Bocah iseng <span class="hl">kena batunya</span>', sub: 'Momen IShowSpeed di GTA VI lagi rame. Tapi soal penonton live, Windah yang pegang rekor', src: 'Streams Charts via VIVA' } ] },
  { type: 'single', folder: '02_Reel_Gua-Air-Masjid-Wakatobi', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_wakatobi.jpg', fit: true, fitTop: 110, inset: H + 'frame_wakatobi_cave.jpg', credit: 'Foto: Instagram @dewode', hs: 84,
      title: 'Di bawah masjid ini <span class="hl">ada gua air</span>', sub: 'Mowuta, Pulau Wangi-Wangi, Wakatobi. Dijelajahi penyelam lewat cave diving', src: 'Radar Solo, detikTravel' } ] },
  { type: 'single', folder: '03_Reel_Kebakaran-Baduy-Luar', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_baduyfire.jpg', pos: 'center 50%', credit: 'Foto: Instagram @jejak_baduy', hs: 92,
      title: 'Baduy Luar <span class="hl">dilalap api</span>', sub: '21 rumah rata dengan tanah di Kampung Cipaler, Lebak. Nggak ada korban jiwa', src: 'ANTARA, detikcom, Kompas' } ] },
  { type: 'carousel', folder: '04_Carousel_Dunkin-5-Outlet', slides: [
    { layout: 'news', photo: H + 'dunkin_store.jpg', pos: 'center 30%', credit: 'Foto: Instagram @dunkin.id', hs: 86, swipe: true,
      title: 'Dunkin’ resmi di Indonesia <span class="hl">cuma tinggal 5</span>', sub: 'Akun resmi @dunkin.id sebut daftar outlet resminya sekarang', src: 'Threads @dunkin.id, kumparan, SWA' },
    { layout: 'text', kick: 'BERAWAL DARI PERTANYAAN NETIZEN', title: 'Dunkin’ tinggal <span class="hl">berapa sih?</span>', body: ['Pertanyaan ini ramai di media sosial. Banyak yang baru sadar gerai Dunkin’ makin susah dicari.', 'Akun resmi <b>@dunkin.id</b> lalu menjawab lewat Threads: outlet resmi Dunkin’ Donuts di Indonesia sekarang ada lima.'], src: 'Threads @dunkin.id' },
    { layout: 'timeline', kick: 'DAFTARNYA', title: 'Ini <span class="hl">5 outlet resminya</span>', items: [
      ['01', 'Puri Indah Mall, Jakarta Barat', true], ['02', 'Pacific Place, Jakarta Selatan'], ['03', 'Summarecon Mall Bekasi'], ['04', 'FX Sudirman, Jakarta Pusat'], ['05', 'Gambir, Jakarta Pusat']],
      note: 'Sumber: balasan akun resmi @dunkin.id di Threads' },
    { layout: 'timeline', kick: 'DARI RATUSAN KE LIMA', title: 'Apa yang <span class="hl">berubah?</span>', items: [
      ['2024', 'Masih tercatat sekitar 170 gerai Dunkin’ di Indonesia.'],
      ['7 Okt 2025', 'Hak master franchise pindah dari PT Dunkindo Lestari ke PT Diamond Donuts Internasional (DDI).', true],
      ['Nov 2026', 'Akun resmi menyebut outlet resminya tinggal lima.']],
      note: 'Sumber: kumparan, SWA, Threads @dunkin.id' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Donat Dunkin’ <span class="hl">favorit lo apa?</span>', body: ['Dulu gerainya gampang ditemui. Sekarang yang resmi tinggal di Jakarta dan Bekasi.', 'Cerita kenangan Dunkin’ lo di komentar. Tag temen yang dulu sering lo traktir donat.'] },
    { layout: 'cta' } ] },
  { type: 'carousel', folder: '05_Carousel_Satpam-PIK', slides: [
    { layout: 'news', photo: H + 'satpam_pik.jpg', pos: '45% 40%', credit: 'Foto: Threads @boz_kims', hs: 82, swipe: true,
      title: 'Satpam nemplok di kap mobil. <span class="hl">Yang nyetir polisi.</span>', sub: 'Polda Metro Jaya jelaskan video viral di PIK, Jakarta Utara', src: 'VIVA, Polda Metro Jaya' },
    { layout: 'timeline', kick: 'KAMIS, 19 NOVEMBER 2026', title: 'Berawal dari <span class="hl">penangkapan narkoba</span>', items: [
      ['16.30 WIB', 'Satresnarkoba Polres Metro Jakbar dan Polsek Cengkareng mengamankan satu orang terduga pengguna narkoba di Kompleks Ambon, Cengkareng.'],
      ['Diserang', 'Sekelompok orang berusaha menyerang petugas. Polisi memilih pergi lewat arah PIK untuk balik ke Polsek.'],
      ['Diteriaki', 'Di jalan, mobil yang mereka tumpangi diteriaki sebagai pelaku tabrak lari.', true],
      ['Di PIK', 'Saat mobil mengarah ke Tol Sedyatmo, seorang sekuriti kawasan PIK mencoba menghentikannya dan naik ke kap mobil.']],
      note: 'Sumber: VIVA, Polda Metro Jaya' },
    { layout: 'text', kick: 'KATA POLISI', title: 'Bukan <span class="hl">tabrak lari</span>', quote: '“Pada saat di perjalanan, mobil anggota diteriaki oleh (sekelompok orang) sebagai pelaku tabrak lari.”', cite: 'Kombes Nasriadi, Kapolres Metro Jakarta Barat, via VIVA', body: ['Di video, mobilnya nggak berlogo polisi. Dari luar, wajar kalau orang nggak tahu siapa yang ada di dalam.'] },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Satpamnya nekat <span class="hl">atau berani?</span>', body: ['Niatnya mau nahan pelaku tabrak lari. Ternyata yang ditahan malah polisi yang lagi menghindari amukan massa.', 'Menurut lo, aksi satpam ini patut diapresiasi atau terlalu bahaya? Tulis di komentar.'] },
    { layout: 'cta' } ] },
] };
