const H = 'bahan/photos/hd/';
const nw = s => `<span style="white-space:nowrap">${s}</span>`;
module.exports = { posts: [
  { type: 'single', folder: '01 Reel – Kebakaran Pabrik Permen Cikande', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_fam.jpg', pos: 'center 40%', credit: 'Foto: tangkapan layar video ANTARA', hs: 80,
      title: '24 kantong jenazah dari <span class="hl">pabrik permen di Cikande</span>', sub: 'Pencarian korban kebakaran PT Fonusa Agung Mulia berlanjut Senin. Puluhan karyawan dilaporkan hilang', src: 'ANTARA, CNN Indonesia, detikcom, RRI' } ] },
  { type: 'carousel', folder: '02 Carousel – UMP 2027 Jakarta vs Daerah', slides: [
    { layout: 'news', photo: H + 'd23_ump_jabar.jpg', pos: 'center 35%', credit: 'Foto: ANTARA/Ricky Prayoga', hs: 80, swipe: true,
      title: `UMP Jakarta vs Jateng: <span class="hl">beda ${nw('Rp3,48 juta')}</span>`, sub: 'Daftar UMP 2027 yang sudah ditetapkan. Kenaikan tertinggi justru di Bali, 42 persen', src: 'ANTARA, Kontan, CNBC Indonesia' },
    { layout: 'bars', kick: 'UMP 2027 DI PULAU JAWA', title: 'Jakarta <span class="hl">jauh di atas</span>', items: [
      ['DKI Jakarta', 6136941, 'Rp6,14 jt', true], ['Jawa Barat', 3000000, 'Rp3,00 jt'], ['Jawa Timur', 2730000, 'Rp2,73 jt'], ['DI Yogyakarta', 2725000, 'Rp2,72 jt'], ['Jawa Tengah', 2655454, 'Rp2,66 jt']],
      note: 'Jakarta Rp6.136.941 · Jateng Rp2.655.454. Selisihnya Rp3.481.487 per bulan.', src: 'ANTARA, Kontan, Merah Putih' },
    { layout: 'bars', kick: 'NAIK BERAPA PERSEN?', title: 'Yang naik paling tinggi <span class="hl">bukan Jakarta</span>', items: [
      ['Bali', 42.15, '42,15%', true], ['Jawa Barat', 29.44, '29,44%'], ['Jawa Tengah', 14.10, '14,10%'], ['DI Yogyakarta', 12.72, '12,72%'], ['Jawa Timur', 11.57, '11,57%'], ['DKI Jakarta', 7.10, '7,10%']],
      note: 'Kenaikan dibanding UMP 2026.', src: 'CNBC Indonesia, Katadata, Kontan, ANTARA' },
    { layout: 'text', kick: 'BALI', title: `Naik <span class="hl">${nw('Rp1,35 juta')}</span> sekaligus`, body: ['UMP Bali 2027 jadi <b>Rp4.559.287</b>, dari Rp3.207.459. Berlaku mulai 1 Januari 2027.', 'Gubernur Wayan Koster mengikuti rekomendasi Dewan Pengupahan dan permintaan serikat pekerja agar upah dihitung dari kebutuhan hidup layak (KHL).'], src: 'CNBC Indonesia, Katadata, Liputan6' },
    { layout: 'text', kick: 'JANGAN SALAH BACA', title: 'UMP itu <span class="hl">batas bawah</span>', body: ['UMP adalah jaring pengaman di tingkat provinsi. Di banyak kota dan kabupaten, yang dipakai adalah UMK yang biasanya lebih tinggi.', 'Contohnya Jawa Barat: UMP Rp3 juta, tapi Pemprov menegaskan angka itu tidak berlaku di daerah yang upah minimumnya sudah di atas Rp3 juta.'], src: 'ANTARA' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'UMP di tempat lo <span class="hl">naik berapa?</span>', body: ['Cukup buat biaya hidup di kota lo, atau masih jauh?', 'Tulis provinsi dan pendapat lo di komentar.'] },
    { layout: 'cta' } ] },
  { type: 'single', folder: '03 Single – Persib Menang dengan 10 Pemain', slug: 'Persib-Comeback', slides: [
    { layout: 'news', photo: H + 'd23_persib.jpg', pos: 'center 40%', credit: 'Foto: ANTARA/HO-Persib', hs: 88,
      title: 'Main 10 orang, <span class="hl">Persib tetap menang</span>', sub: 'Tertinggal 0-1, Peralta dan Menalo balikkan skor jadi 2-1 atas Bali United di GBLA', src: 'ANTARA, Kompas, detikcom' } ] },
  { type: 'single', folder: '04 Single – Leo Daniel Runner-up Hong Kong Open', slug: 'Leo-Daniel-Runner-up', slides: [
    { layout: 'news', photo: H + 'd23_leodan_pbsi.jpg', pos: 'center 30%', credit: 'Foto: dok. PP PBSI via IDN Times', hs: 90,
      title: 'Hampir. <span class="hl">Leo/Daniel runner-up.</span>', sub: 'Kalah 19-21, 18-21 dari Man Wei Chong/Tee Kai Wun (Malaysia) di final Hong Kong Open 2026', src: 'Medcom, IDN Times, iNews' } ] },
  { type: 'carousel', folder: '05 Carousel – Selebrasi Lintas Agama Timnas U-17', slides: [
    { layout: 'news', photo: H + 'd23_u17b.jpg', pos: 'center 40%', credit: 'Foto: ANTARA/HO-PSSI', hs: 84, swipe: true,
      title: 'Satu gol, <span class="hl">doa <span style="white-space:nowrap">beda-beda</span> agama</span>', sub: 'Selebrasi Timnas U-17 usai menang 4-0 atas Afghanistan viral dan dipuji warganet dunia', src: 'detikcom, VIVA, Warta Ekonomi' },
    { layout: 'text', kick: 'YANG VIRAL', title: 'Selebrasi <span class="hl">lintas agama</span>', body: ['Para pemain merayakan gol dengan gerakan doa dari agama masing-masing. Videonya diunggah akun X Troll Football, lalu ramai dibagikan.', 'Majesta, pencetak gol pembuka asal Bali, berdoa dengan sikap khas umat Hindu di dekat tiang korner.'], src: 'detikcom, VIVA' },
    { layout: 'text', kick: 'KATA WARGANET DUNIA', title: 'Pujian dari <span class="hl">mana-mana</span>', body: ['Komentar pujian datang dari berbagai negara, termasuk warganet berbahasa Jepang dan Prancis.', 'Banyak yang menyorot Indonesia sebagai negara tempat pemeluk Islam, Kristen, Hindu, Buddha, dan agama lain hidup berdampingan.'], src: 'detikcom, Warta Ekonomi' },
    { layout: 'timeline', kick: 'DI LAPANGAN', title: 'Hasilnya <span class="hl">juga keren</span>', items: [
      ['4-0', 'Menang atas Afghanistan di Stadion Thuwunna, Yangon, Myanmar, 17 November.'],
      ['Lolos', 'Juara Grup A dan dapat tiket ke Piala Asia U-17 2027 di Uzbekistan.', true],
      ['Tanpa kalah', 'Tutup kualifikasi dengan 3 menang dan 1 seri.']], note: 'Sumber: ANTARA, Good News From Indonesia' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Bhinneka <span class="hl">versi lapangan bola</span>', body: ['Tag temen yang langsung merinding pas lihat videonya.', 'Atau tulis pemain U-17 favorit lo di komentar.'] },
    { layout: 'cta' } ] },
  { type: 'single', folder: '06 Single – MCR Balik ke Jakarta Setelah 18 Tahun', slug: 'MCR-Jakarta', slides: [
    { layout: 'news', photo: H + 'd23_mcr.jpg', pos: 'center 40%', credit: 'Foto: Medcom/Basuki R', hs: 86,
      title: '18 tahun nunggu, <span class="hl">MCR balik ke Jakarta</span>', sub: 'My Chemical Romance bawakan The Black Parade di JIS, Minggu malam. Terakhir manggung di Jakarta tahun 2008', src: 'Medcom, IDN Times, ANTARA' } ] },
] };
