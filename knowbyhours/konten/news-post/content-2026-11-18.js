const D = '18 NOV 2026';
module.exports = { posts: [
  // 1 — CAROUSEL · POLITIK
  { type: 'carousel', folder: '01_Carousel_Wapres-Mundur', slides: [
    { layout: 'cover', tag: 'POLITIK', date: D, deco: '?', headline: 'Wapres mundur. <span class="hl">Terus siapa</span> <span class="hl">yang gantiin?</span>' },
    { layout: 'text', kick: 'YANG TERJADI', title: 'Gibran resmi <span class="hl">ajukan mundur</span>', body: ['Gibran Rakabuming Raka mengajukan pengunduran diri dari jabatan Wakil Presiden di tengah polemik soal keabsahan ijazahnya.', 'Suratnya sudah diterima Presiden Prabowo dan diserahkan ke pimpinan MPR pada <b>12 November 2026</b>.'], src: 'CNN Indonesia, Suara.com' },
    { layout: 'text', kick: 'ATURANNYA', title: 'Sudah ada di <span class="hl">UUD 1945</span>', quote: '“Dalam hal terjadi kekosongan Wakil Presiden, selambat-lambatnya dalam waktu enam puluh hari, MPR menyelenggarakan sidang untuk memilih Wakil Presiden dari dua calon yang diusulkan oleh Presiden.”', cite: 'Pasal 8 ayat (2) UUD 1945', src: 'UUD 1945' },
    { layout: 'text', kick: 'KENAPA HARUS DUA NAMA?', title: 'Presiden <span class="hl">nggak bisa</span> langsung nunjuk', body: ['Prabowo wajib mengajukan <b>dua calon</b>. Yang memilih satu di antaranya adalah MPR lewat sidang paripurna.'], quote: '“Namanya harus dua, sesuai dengan Undang-Undang Dasar.”', cite: 'Ahmad Muzani, Ketua MPR', src: 'Tribunnews, IDN Times' },
    { layout: 'timeline', kick: 'LINIMASA', title: 'Dari surat mundur <span class="hl">ke wapres baru</span>', items: [
      ['12 NOV', 'Surat pengunduran diri diserahkan ke pimpinan MPR.'],
      ['± 25 NOV', 'Batas Prabowo menyerahkan dua nama calon (14 hari sebelum sidang).'],
      ['9 DES', 'Sidang paripurna MPR memilih wapres baru. Awalnya 2 Desember, lalu diundur.', true],
      ['11 JAN 2027', 'Batas 60 hari menurut UUD, dihitung dari 12 November.']],
      note: 'Batas 60 hari adalah hitungan KnowByHours.', src: 'Hukumonline, Maklumat.id' },
    { layout: 'text', dark: true, kick: 'PERNAH TERJADI', title: 'Bung Hatta mundur <span class="hl">tahun 1956</span>', body: ['Mohammad Hatta berhenti jadi wakil presiden pada <b>1 Desember 1956</b> karena berbeda pandangan dengan Soekarno.', 'Setelah itu kursi wapres kosong lebih dari 16 tahun. Waktu itu belum ada aturan 60 hari. Aturan itu baru masuk lewat amandemen UUD 1945.'], src: 'Good News From Indonesia, Tirto' },
    { layout: 'cta' },
  ] },
  // 2 — CAROUSEL · ENTERTAINMENT
  { type: 'carousel', folder: '02_Carousel_BTS-GBK', slides: [
    { layout: 'cover', tag: 'ENTERTAINMENT', date: D, deco: 'Rp', headline: 'BTS 3 hari di GBK. <span class="hl">Beneran bawa</span> <span class="hl">Rp600 miliar?</span>' },
    { layout: 'text', kick: 'JADWALNYA', title: '26, 27, dan <span class="hl">29 Desember 2026</span>', body: ['BTS World Tour “Arirang” digelar tiga hari di Stadion Utama Gelora Bung Karno, Jakarta.', 'Menurut Gubernur Jakarta Pramono Anung, <b>seluruh tiketnya sudah habis terjual.</b>'], src: 'Kompas, VOI' },
    { layout: 'number', kick: 'ANGKA PEMPROV DKI', num: 'Rp600 M+', body: ['Proyeksi perputaran uang di Jakarta selama konser. Hitungannya mencakup tiket, pajak, hotel, sampai belanja penonton.'], src: 'Kompas, Antara' },
    { layout: 'number', kick: 'ANGKA KEMENPAR', num: 'Rp158,31 M', ns: 150, body: ['Proyeksi belanja <b>wisatawan mancanegara saja</b>, dengan perkiraan 180.000 penonton.'], src: 'Investortrust' },
    { layout: 'text', kick: 'JADI MANA YANG BENAR?', title: 'Dua-duanya <span class="hl">masih tebakan</span>', body: ['Keduanya proyeksi sebelum acara, dan yang dihitung beda.', 'Rp600 miliar juga bukan pendapatan pemerintah atau untung promotor. Itu perkiraan total uang yang berputar. Angka sebenarnya baru bisa dihitung setelah konser selesai.'] },
    { layout: 'bars', kick: 'SEBAGAI PEMBANDING', title: 'Konser besar <span class="hl">di Jakarta</span>', items: [
      ['The Weeknd + Pestapora', 300, '± Rp300 M'], ['Konser Ye', 600, 'Rp450–600 M'], ['BTS (proyeksi)', 660, '> Rp600 M', true]],
      note: 'Semua angka menurut Gubernur Pramono Anung.', src: 'VOI, Suara.com' },
    { layout: 'cta' },
  ] },
  // 3 — SINGLE · FAKTA
  { type: 'single', folder: '03_Single_Fakta-Hatta', slug: 'KBH_Fakta-Hatta', slides: [
    { layout: 'single', tag: 'FAKTA UNIK', date: D, headline: 'Sebelum Gibran, cuma <span class="hl">satu wapres</span> yang pernah mundur.', sub: 'Mohammad Hatta · 1 Desember 1956', points: ['Alasannya: beda pandangan dengan Presiden Soekarno.', 'Setelah itu, Indonesia tanpa wakil presiden lebih dari 16 tahun.'], src: 'Good News From Indonesia, Tirto' },
  ] },
  // 4 — SINGLE · WAWASAN
  { type: 'single', folder: '04_Single_Rupiah-Rekor', slug: 'KBH_Rupiah-Rekor', slides: [
    { layout: 'single', tag: 'WAWASAN', date: D, hs: 100, headline: 'Rupiah tembus <span class="hl">Rp18.200-an</span> per dolar AS.', sub: 'Rekor terlemah sepanjang sejarah, dan terus diperbarui sejak 12 November.', points: ['Kata BI: pasar memperkirakan suku bunga AS naik lagi mulai Desember.', 'BI sudah intervensi di pasar valas dan membeli SBN.', 'Cadangan devisa masih US$146,8 miliar (akhir Oktober).'], src: 'CNBC Indonesia, Katadata, Kontan' },
  ] },
  // 5 — VIDEO · Rupiah
  { type: 'video', folder: '05_Video_Rupiah', slug: 'KBH_Video_Rupiah',
    cover: { tag: 'WAWASAN', date: D, deco: '$', headline: 'Rupiah melemah. <span class="hl">Ngaruh ke kita?</span>', swipe: false },
    scenes: [
      { t: 3.2, kick: 'WAWASAN', text: 'Rupiah lagi <hl>rekor terlemah.</hl>', ts: 120 },
      { t: 4, big: 'Rp18.200+', text: 'per dolar AS', ts: 80, small: 'Sejak 12 November 2026, rekornya terus diperbarui.' },
      { t: 4.2, text: 'Pemicunya, <hl>kata BI:</hl>', ts: 96, small: 'Pasar memperkirakan suku bunga Amerika naik lagi, mulai Desember sampai 2027.' },
      { t: 4, text: 'Dolar jadi <hl>lebih menarik.</hl>', ts: 100, small: 'Uang investor pindah ke aset dolar. Permintaan dolar naik, rupiah melemah.' },
      { t: 4.6, kick: 'YANG BIASANYA KERASA', text: 'Barang impor & gadget <hl>lebih mahal.</hl>', ts: 92, small: 'Liburan dan kuliah ke luar negeri juga ikut lebih mahal.' },
      { t: 4.2, kick: 'YANG DIUNTUNGKAN', text: 'Eksportir & <hl>turis asing.</hl>', ts: 100, small: 'BI sudah intervensi. Cadangan devisa masih US$146,8 miliar.', src: 'CNBC Indonesia, Katadata' },
      { t: 3, end: true },
    ] },
  // 6 — VIDEO · Wapres
  { type: 'video', folder: '06_Video_Wapres-Timeline', slug: 'KBH_Video_Wapres-Timeline',
    cover: { tag: 'POLITIK', date: D, deco: '?', headline: 'Wapres mundur. <span class="hl">Ini yang terjadi selanjutnya.</span>', swipe: false },
    scenes: [
      { t: 3.2, kick: 'POLITIK', text: 'Wapres mundur. <hl>Terus gimana?</hl>', ts: 116 },
      { t: 3.8, big: '12 NOV', text: 'Gibran serahkan surat <hl>pengunduran diri.</hl>', ts: 84 },
      { t: 4.4, big: '60 HARI', text: 'Batas MPR memilih <hl>wapres baru.</hl>', ts: 84, small: 'Pasal 8 ayat (2) UUD 1945.' },
      { t: 4.2, big: '± 25 NOV', bs: 180, text: 'Prabowo serahkan <hl>2 nama calon.</hl>', ts: 84, small: 'Presiden nggak bisa langsung nunjuk satu orang.' },
      { t: 4, big: '9 DES', text: 'MPR pilih <hl>satu dari dua.</hl>', ts: 90, small: 'Awalnya dijadwalkan 2 Desember.' },
      { t: 4.4, kick: 'TERAKHIR KALI?', text: 'Bung Hatta, <hl>1 Desember 1956.</hl>', ts: 96, small: 'Setelah itu kursi wapres kosong lebih dari 16 tahun.', src: 'Hukumonline, IDN Times, Tirto' },
      { t: 3, end: true },
    ] },
  // STORIES
  { type: 'story', folder: '07_Story', slides: [
    { layout: 'storyPost', imgFrom: '01_Carousel_Wapres-Mundur/IG-FB_1080x1350/slide-01.png', cta: 'CEK DI FEED' },
    { layout: 'storyQuiz', tag: 'KUIS', q: 'Sebelum Gibran, <span class="hl">berapa wapres</span> yang pernah mundur?', hint: 'Jawabannya ada di feed kami hari ini.' },
    { layout: 'storyPost', imgFrom: '02_Carousel_BTS-GBK/IG-FB_1080x1350/slide-01.png', cta: 'BACA SAMPAI HABIS' },
  ] },
] };
