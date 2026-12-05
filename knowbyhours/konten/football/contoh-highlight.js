// HIGHLIGHT PERTANDINGAN (carousel). Untuk video, pakai reel-highlight-contoh.js. Data FIKTIF.
module.exports = { theme: 'epl', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'coverFull', photo: null, credit: 'Foto: situs resmi klub', chip: 'HIGHLIGHT', kick: 'GARUDA FC 3-2 RAJAWALI UTD', title: '5 momen yang <span class="hl">bikin laga ini gila</span>' },
  { layout: 'timeline', kick: 'MOMEN KUNCI', title: 'Dari <span class="hl">0-2 ke 3-2</span>', items: [
    ["34'", 'goal', 'Rajawali unggul dua gol'], ["61'", 'goal', 'Sundulan Saputra memantik comeback'],
    ["70'", 'red', 'Kartu merah ubah jalannya laga'], ["85'", 'var', 'Penalti dianulir VAR'], ["90+3'", 'goal', 'Gol kemenangan di detik akhir']], src: 'Sumber: contoh data fiktif' },
  { layout: 'quote', photo: null, credit: 'Foto: tangkapan layar konpers resmi klub', quote: 'Babak kedua, <span class="hl">mereka pemain yang berbeda.</span>', name: 'Pelatih Garuda FC', role: 'Usai laga', src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Gol <span class="hl">terbaik?</span>', options: ["61'", "78'", "90+3'"] },
 ] };
