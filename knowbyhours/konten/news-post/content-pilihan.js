const H = 'bahan/photos/hd/';
module.exports = { posts: [
  // Reel covers
  { type: 'single', folder: '01_Reel_UU-Perampasan-Aset', slug: 'COVER_UU-Perampasan-Aset', slides: [
    { layout: 'news', photo: H + 'frame_dpr.jpg', pos: 'center 40%', credit: 'Foto: tangkapan layar video ANTARA', hs: 92,
      title: 'Koruptor, <span class="hl">siap-siap.</span>', sub: '18 tahun ditunda, UU Perampasan Aset akhirnya sah di Paripurna DPR', src: 'ANTARA, detikcom, IDX Channel' } ] },
  { type: 'single', folder: '02_Reel_TheDudas-GayoLues', slug: 'COVER_TheDudas-GayoLues', slides: [
    { layout: 'news', photo: H + 'frame_gayo1.jpg', pos: 'center 60%', credit: 'Foto: tangkapan layar video ANTARA, Gayo Lues', hs: 84,
      title: 'Rp15 miliar <span class="hl">ke Gayo Lues</span>', sub: 'Raffi, Ariel, Desta, dan Gading turun ke lokasi banjir. Tulus atau tebus dosa?', src: 'Pojoksatu, Afu.id, ANTARA' } ] },
  // #3 carousel
  { type: 'carousel', folder: '03_Carousel_Penyadapan-Presiden', slides: [
    { layout: 'news', photo: H + 'listyo_sensor.jpg', fit: true, fitTop: 110, credit: 'Foto: detikcom', hs: 80, swipe: true,
      title: 'Sadap Presiden, <span class="hl">sekarang diusut makar</span>', sub: 'Eks Kapolri LSP dkk. sudah ditahan. Hari ini Bareskrim gelar perkara dugaan makar', src: 'Liputan6, Bisnis, iNews, Tribunnews' },
    { layout: 'text', kick: 'YANG SUDAH TERJADI', title: '4 tersangka, <span class="hl">3 ditahan</span>', body: ['Bareskrim menetapkan empat tersangka kasus penyadapan ilegal terhadap Presiden Prabowo.', 'Tiga di antaranya ditahan di Rutan Mako Brimob: <b>Jenderal LSP</b>, <b>Irjen ASN</b>, dan <b>Irjen EHS</b>.'], src: 'Liputan6' },
    { layout: 'timeline', kick: 'LINIMASA', title: 'Dari penyadapan <span class="hl">ke dugaan makar</span>', items: [
      ['4 NOV', 'Istana menyebut ada dugaan makar di balik penyadapan.'],
      ['12 NOV', 'Polri menyatakan tidak hanya menyelidiki penyadapan, tapi juga dugaan makar.'],
      ['BUKTI AWAL', 'Kabareskrim Komjen Asep Safrudin: bukti permulaan cukup, laporan polisi dugaan makar sudah terbit.'],
      ['19 NOV', 'Gelar perkara dugaan makar, melibatkan Kompolnas dan saksi ahli.', true]],
      src: 'Bisnis, Jawapos, iNews, Tribunnews' },
    { layout: 'text', kick: 'KENAPA INI BESAR', title: 'Makar bukan <span class="hl">pasal biasa</span>', body: ['Penyadapan ilegal itu soal privasi dan penyalahgunaan wewenang. Makar artinya ada dugaan upaya menjatuhkan pemerintahan yang sah. Ancaman hukumannya jauh lebih berat.', 'Polri menegaskan gelar perkara hari ini <b>bukan</b> untuk menetapkan tersangka baru.'], src: 'Tribunnews, Okezone' },
    { layout: 'text', dark: true, kick: 'YANG PERLU DIKAWAL', title: 'Terbuka, <span class="hl">bukan cuma ramai</span>', body: ['Kasus yang menyeret mantan pucuk pimpinan Polri harus diusut terbuka, dari bukti sampai prosesnya.', 'Menurut lo, bakal dibuka setransparan apa?'] },
    { layout: 'cta' } ] },
  // #4 emas
  { type: 'single', folder: '04_Single_Emas-Antam', slug: 'KBH_Emas-Antam', slides: [
    { layout: 'news', photo: H + 'emas.jpg', pos: 'center 45%', credit: 'Foto: ANTARA FOTO/Rivan Awal Lingga', hs: 84,
      title: 'Emas Antam <span class="hl">Rp2,511 juta</span>', sub: 'Turun lagi Rp3.000 hari ini. Sudah Rp478 ribu di bawah rekor Januari (Rp2,989 juta per gram)', src: 'tvOne, ANTARA, IDN Times, Bisnis' } ] },
  // #7 Persib
  { type: 'single', folder: '05_Single_Persib-Shan-United', slug: 'KBH_Persib-Shan-United', slides: [
    { layout: 'news', photo: H + 'persib.jpg', pos: 'center 35%', credit: 'Foto: Bola.com/Erwin Snaz', hs: 92,
      title: 'GBLA, <span class="hl">malam ini.</span>', sub: 'Persib vs Shan United, 19.00 WIB. Pertama kalinya dua klub ini bertemu', src: 'IDN Times, Liga.id, Radar Bogor' } ] },
  // #9 Innova
  { type: 'single', folder: '06_Single_Innova-Jepara', slug: 'KBH_Innova-Jepara', slides: [
    { layout: 'news', photo: H + 'innova.jpg', pos: 'center 30%', credit: 'Foto: CCTV, dok. Tomi via detikcom', hs: 84,
      title: 'Innova-nya <span class="hl">jalan sendiri</span>', sub: 'Mundur ke jalan, lalu balik lagi. Mesin mati, kunci di dalam rumah, rem tangan katanya sudah ditarik', src: 'detikJateng, CNN Indonesia' } ] },
  // #11 petisi
  { type: 'single', folder: '07_Single_Petisi-Ijazah-DPR', slug: 'KBH_Petisi-Ijazah-DPR', slides: [
    { layout: 'news', photo: H + 'dpr.jpg', pos: 'center 40%', credit: 'Foto: ANTARA FOTO/Rivan Awal Lingga', hs: 80,
      title: 'Sekarang giliran <span class="hl">ijazah DPR</span>', sub: 'Petisi minta ijazah seluruh anggota DPR diverifikasi. 98.182 tanda tangan di dua platform per 17/11', src: 'Tribunnews, Kompas, VIVA, Fajar' } ] },
  // #16 gempa
  { type: 'single', folder: '08_Single_Gempa-Ruteng', slug: 'KBH_Gempa-Ruteng', slides: [
    { layout: 'single', hs: 118, headline: 'Ruteng diguncang <span class="hl">M5,8.</span>',
      sub: 'Rabu (18/11), 11.41 WIB · 49 km timur laut Ruteng, NTT · kedalaman 10 km',
      points: ['BMKG: <b>tidak berpotensi tsunami.</b>', 'Tercatat 17 gempa susulan. Belum ada laporan korban jiwa.', 'Gempa dangkal seperti ini terasa kuat di permukaan. Pastikan kamu tahu jalur evakuasi di sekitar rumah.'],
      src: 'BMKG, ANTARA, JPNN' } ] },
] };
