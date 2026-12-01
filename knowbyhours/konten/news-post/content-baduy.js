const H = 'bahan/photos/hd/';
module.exports = { posts: [
  { type: 'carousel', folder: '07_Carousel_Kebakaran-Baduy-Luar', slides: [
    { layout: 'news', photo: H + 'baduy_kejadian.jpg', pos: '45% 50%', credit: 'Foto: dok. istimewa via detikcom', hs: 86, swipe: true,
      title: 'Api datang <span class="hl">saat Baduy tidur</span>', sub: 'Puluhan rumah di Kampung Cipaler, Baduy Luar, hangus Kamis malam. Tidak ada korban jiwa', src: 'ANTARA, detikcom, Liputan6' },
    { layout: 'number', kick: 'DATA SEMENTARA KEPALA DESA KANEKES', num: '35 BANGUNAN', ns: 150, body: ['<b>21 rumah</b> rata dengan tanah, <b>11 rumah</b> rusak, <b>2 leuit</b> (lumbung padi), dan <b>1 saung lisung</b>.', 'Puluhan keluarga kehilangan tempat tinggal. Angkanya masih bisa berubah.'], src: 'ANTARA, Radar Banten' },
    { layout: 'timeline', kick: 'MALAM ITU', title: 'Cepat, <span class="hl">dan gelap</span>', items: [
      ['± 23.30 WIB', 'Api muncul waktu sebagian besar warga sudah tidur. Dugaan awal dari atap atau tungku masak salah satu rumah.'],
      ['MENJALAR', 'Rumah dari kayu dan bambu, atapnya jerami. Api gampang pindah dari rumah ke rumah.'],
      ['TANPA DAMKAR', 'Mobil pemadam nggak bisa masuk kampung. Warga madamin api pakai air sungai, gotong royong.', true]],
      note: 'Penyebab pastinya masih diselidiki polisi.', src: 'Liputan6, detikcom, Kompas' },
    { layout: 'text', kick: 'YANG IKUT HANGUS', title: 'Bukan cuma <span class="hl">rumah</span>', body: ['Dua leuit ikut terbakar. Leuit itu lumbung padi, tempat warga Baduy menyimpan cadangan makan keluarga.', 'Kata Kepala Desa Kanekes, bahan makanan dan pakaian warga juga habis. Sekarang korban numpang di rumah kerabat, sebagian tidur di tenda.'], src: 'ANTARA' },
    { layout: 'text', dark: true, kick: 'MAU BANTU?', title: 'Lewat jalur <span class="hl">yang jelas</span>', body: ['BPBD Lebak dan Pemprov Banten sudah turun menyiapkan bantuan.', 'Kalau mau donasi, cek dulu siapa penggalangnya. Musibah kayak gini sering dimanfaatkan buat donasi bodong.', 'Kirim doa buat warga Cipaler di kolom komentar.'], src: 'Liputan6, ANTARA' },
    { layout: 'cta' } ] },
] };
