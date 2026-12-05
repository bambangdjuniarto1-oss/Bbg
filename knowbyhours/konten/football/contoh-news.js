// NEWS FOOTBALL — berita umum (pelatih dipecat, cedera, sanksi, dll). Data FIKTIF.
module.exports = { theme: 'news', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'coverFull', photo: null, credit: 'Foto: situs resmi klub', chip: 'BREAKING', kick: 'LIGA CONTOH · PEKAN 15', title: 'Lima laga tanpa menang, <span class="hl">pelatihnya dipecat</span>' },
  { layout: 'facts', kick: 'YANG UDAH PASTI', title: 'Kenapa <span class="hl">dipecat?</span>', items: [
    ['5 LAGA', 'Tanpa kemenangan, termasuk dua kekalahan kandang beruntun'],
    ['PERINGKAT 14', 'Turun dari posisi 6 di awal musim'],
    ['18 BULAN', 'Masa kerjanya sejak ditunjuk musim lalu'],
    ['INTERIM', 'Asisten pelatih memimpin tim sampai pengganti diumumkan']], src: 'Sumber: contoh data fiktif' },
  { layout: 'note', kick: 'YANG BELUM JELAS', title: 'Siapa <span class="hl">penggantinya?</span>', paras: ['Klub belum mengumumkan nama. Tulis hanya kandidat yang sudah dikonfirmasi minimal dua media terpercaya.', 'Kalau masih rumor, sebut terang-terangan bahwa itu rumor.'], src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Keputusan <span class="hl">tepat?</span>', body: 'Pecat sekarang atau harusnya dikasih waktu sampai akhir musim?', options: ['TEPAT', 'TERLALU CEPAT', 'TELAT'] },
 ] };
