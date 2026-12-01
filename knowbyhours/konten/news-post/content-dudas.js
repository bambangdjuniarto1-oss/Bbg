const H = 'bahan/photos/hd/';
const CR = 'Foto: Serambinews.com';
module.exports = { posts: [
  { type: 'carousel', folder: '02_Carousel_TheDudas-GayoLues', slides: [
    { layout: 'news', photo: H + 'bawa-bantuan-18112026.jpg', pos: 'center 30%', credit: CR, hs: 84, swipe: true,
      title: 'Dari polemik <span class="hl">ke Gayo Lues</span>', sub: 'Raffi, Ariel, Desta, dan Gading turun ke lokasi banjir. Bawa bantuan Rp6,5 miliar', src: 'Serambinews, VIVA' },
    { layout: 'news', photo: H + 'Raffi-Ahmad-di-Galus-18112026.jpg', pos: 'center 35%', credit: CR, hs: 80, swipe: true,
      title: '9 jam <span class="hl">perjalanan darat</span>', sub: 'Lewat titik longsor dan jalan yang tergerus. Rabu (18/11) mereka disambut Wakil Bupati Gayo Lues, H Maliki', src: 'Serambinews' },
    { layout: 'number', kick: 'YANG DIBANGUN DI GAYO LUES', num: 'Rp6,5 M', body: ['<b>Rp5 miliar</b> untuk jembatan sepanjang ±220 meter di Rerebe, Kecamatan Tripe Jaya.', '<b>Rp1,5 miliar</b> untuk tanggul ±150 meter di Sungai Badak, Kecamatan Dabun Gelang.'], src: 'Serambinews, VIVA' },
    { layout: 'text', kick: 'DARI MANA UANGNYA?', title: 'Total <span class="hl">Rp15 miliar</span>', body: ['Dananya dari uang pribadi Raffi, ditambah seluruh honor Ariel, Desta, dan Gading dari proyek KKP.', 'Setelah Gayo Lues, giliran Pidie Jaya. Rencananya tanggul senilai Rp5 miliar.'], src: 'ANTARA, VIVA' },
    { layout: 'text', kick: 'KENAPA JADI SOROTAN', title: 'Berawal dari <span class="hl">temuan ICW</span>', body: ['ICW menyoroti kontrak publikasi sekitar <b>Rp14,7 miliar</b> antara RANS dan dua kementerian.', 'Raffi lalu minta maaf dan menyatakan siap diperiksa BPK. Desta minta publik ikut memantau: <b>“Tolong dikawal.”</b>'], src: 'Kompas, Warta Ekonomi, VIVA' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Tulus atau <span class="hl">tebus dosa?</span>', body: ['Dua-duanya bisa sama-sama benar. Yang pasti, jembatan dan tanggul itu memang dibutuhkan warga.', 'Sekarang tinggal dikawal sampai benar-benar jadi. Menurut lo gimana?'] },
    { layout: 'cta' } ] },
] };
