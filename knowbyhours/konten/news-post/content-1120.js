const H = 'bahan/photos/hd/';
module.exports = { posts: [
  { type: 'single', folder: '01_Reel_Korupsi-KBS', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_kbs.jpg', pos: 'center 45%', credit: 'Foto: tangkapan layar video ANTARA', hs: 86,
      title: 'Uang kebun binatang <span class="hl">dikorupsi lagi</span>', sub: '4 tersangka baru kasus KBS ditahan, salah satunya advokat. Kerugian negara ditaksir Rp3,2 miliar', src: 'ANTARA, WartaTransparansi, CNN Indonesia' } ] },
  { type: 'single', folder: '02_Reel_Kepiting-Merah', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_kepiting.jpg', pos: 'center 55%', credit: 'Foto: tangkapan layar video ANADOLU via ANTARA', hs: 88,
      title: 'Jalan ditutup <span class="hl">demi kepiting</span>', sub: 'Lebih dari 100 juta kepiting merah turun ke laut di Christmas Island, cuma ±350 km dari Pulau Jawa', src: 'ANTARA, Euronews, AAP' } ] },
  { type: 'carousel', folder: '03_Carousel_BI-Rate-6-Persen', slides: [
    { layout: 'news', photo: H + 'bi_ant.jpg', pos: 'center 40%', credit: 'Foto: ANTARA FOTO/M Risyal Hidayat', hs: 84, swipe: true,
      title: 'BI Rate naik. <span class="hl">Cicilan lo gimana?</span>', sub: 'Suku bunga acuan jadi 6%, naik untuk ketiga kalinya tahun ini', src: 'ANTARA, CNBC Indonesia, Bisnis' },
    { layout: 'text', kick: 'YANG DIPUTUSKAN', title: 'Naik ke <span class="hl">6,00%</span>', body: ['Rapat Dewan Gubernur BI, Rabu (18/11), menaikkan BI Rate 25 basis poin, dari 5,75% jadi <b>6,00%</b>.', 'Ini kenaikan ketiga di 2026. Sejak Mei, totalnya sudah naik <b>1,25 poin persen</b>.'], src: 'ANTARA, CNBC Indonesia' },
    { layout: 'text', kick: 'KENAPA NAIK?', title: 'Demi <span class="hl">rupiah</span>', body: ['BI menyebutnya langkah antisipasi. Bank sentral AS diperkirakan menaikkan suku bunga lagi pada Desember.', 'Kalau bunga di Indonesia tidak ikut naik, dana investor bisa kabur ke dolar dan rupiah makin tertekan.'], src: 'ANTARA, Bisnis' },
    { layout: 'number', kick: 'SIMULASI: KPR RP500 JUTA, TENOR 20 TAHUN', num: '+Rp406 rb', ns: 150, body: ['Kalau bunga KPR floating ikut naik penuh 1,25 poin (8,75% → 10%), cicilan naik dari ±Rp4,42 juta jadi ±<b>Rp4,83 juta per bulan</b>.', 'Itu sekitar <b>Rp4,9 juta setahun</b>. Hitungan KnowByHours. Kenaikan bunga tiap bank bisa berbeda.'] },
    { layout: 'text', kick: 'SIAPA KENA, SIAPA UNTUNG', title: 'Dua sisi <span class="hl">yang sama</span>', body: ['<b>Kena:</b> pemilik KPR atau kredit berbunga mengambang, dan yang mau ambil kredit baru.', '<b>Untung:</b> penabung deposito, karena bunga simpanan biasanya ikut naik.', 'Perbanas mengingatkan, dampaknya ke tiap bank tidak seragam.'], src: 'ANTARA' },
    { layout: 'text', dark: true, kick: 'YANG BISA LO CEK SEKARANG', title: 'Jangan <span class="hl">kaget belakangan</span>', body: ['Cek jenis bunga KPR lo: fixed atau floating, dan masa fixed-nya habis kapan.', 'Mau ambil kredit? Bandingkan bunga beberapa bank dulu. Lo tim cicilan atau tim deposito?'] },
    { layout: 'cta' } ] },
  { type: 'single', folder: '04_Single_Persib-6-0', slug: 'Persib-6-0', slides: [
    { layout: 'news', photo: H + 'persib_idn.jpg', pos: 'center 35%', credit: 'Foto: Dok. Persib via IDN Times', hs: 96,
      title: '6-0. <span class="hl">GBLA pesta.</span>', sub: 'Persib bantai Shan United. Balsa Sekulic dua gol. Maung kini 6 poin, sama dengan JDT di puncak Grup B', src: 'CNN Indonesia, ANTARA, Bola.com' } ] },
  { type: 'single', folder: '05_Single_GTA-VI-Rilis', slug: 'GTA-VI-Rilis', slides: [
    { layout: 'news', photo: H + 'gta.jpg', pos: 'center 30%', credit: 'Foto: Rockstar Games', hs: 80,
      title: 'Nunggu 13 tahun, <span class="hl">harganya naik</span>', sub: 'GTA VI rilis 19/11. Di PS Store Indonesia sekarang Rp1.321.000, naik dari harga pre-order Rp1,19 juta. Ukurannya 212 GB', src: 'CNN Indonesia, Kompas, detikINET' } ] },
  { type: 'carousel', folder: '06_Carousel_Puputan-Margarana', slides: [
    { layout: 'news', photo: H + 'marga_adat.jpg', pos: 'center 40%', credit: 'Foto arsip 2019: ANTARA FOTO/Nyoman Hendra Wibowo', hs: 76, swipe: true,
      title: 'Wajah di Rp50 ribu lo <span class="hl">gugur hari ini, 80 tahun lalu</span>', sub: '20 November 1946, Puputan Margarana di Tabanan, Bali', src: 'ANTARA, Tirto, Bisnis' },
    { layout: 'text', kick: 'APA ITU PUPUTAN?', title: 'Perang <span class="hl">sampai habis</span>', body: ['Puputan berasal dari kata Bali <b>puput</b>, artinya habis atau tuntas.', 'Maknanya bertempur sampai titik darah penghabisan, tanpa menyerah. Ini bukan puputan pertama di Bali, tapi jadi yang paling dikenang dalam perang kemerdekaan.'], src: 'Tirto' },
    { layout: 'timeline', kick: 'YANG TERJADI', title: 'Desa Marga, <span class="hl">20 Nov 1946</span>', items: [
      ['PEMICU', 'Pasukan Ngurah Rai merebut senjata dari pos NICA di Tabanan.'],
      ['20 NOV', 'Belanda mengepung Desa Marga dengan pasukan besar, dibantu pesawat.'],
      ['AKHIRNYA', 'I Gusti Ngurah Rai dan sekitar 96 anggota pasukannya gugur. Mereka menolak menyerah.', true]],
      note: 'Jumlah pasukan berbeda antarsumber, tapi semua sepakat: kalah jumlah jauh.', src: 'Bisnis, Tirto, Wikipedia' },
    { layout: 'text', kick: 'WARISANNYA', title: 'Ada di <span class="hl">sekitar lo</span>', body: ['Taman Pujaan Bangsa Margarana di Tabanan mengenang <b>1.372 pahlawan</b> pasukan Ciung Wanara.', 'Namanya jadi nama bandara internasional Bali, dan wajahnya ada di uang kertas <b>Rp50.000</b>.'], src: 'ANTARA, Bank Indonesia' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Cek <span class="hl">dompet lo</span>', body: ['Kalau ada lembaran Rp50 ribu, itu wajah orang yang memilih gugur daripada menyerah.', 'Share ke temen yang belum tahu cerita ini.'] },
    { layout: 'cta' } ] },
] };
