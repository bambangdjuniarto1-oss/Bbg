// MATCH RESULT — skor akhir + momen kunci + statistik. Data FIKTIF.
module.exports = { theme: 'hasil', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'score', photo: null, credit: 'Foto: situs resmi klub', comp: 'LIGA CONTOH · PEKAN 15', status: 'FULL TIME',
    title: 'Tertinggal 0-2, <span class="hl">menang 3-2</span>', home: 'GAR', away: 'RJW', score: [3, 2],
    goals: [["R. Saputra 61'", "D. Wibowo 78'", "R. Saputra 90+3'"], ["M. Hakim 12'", "A. Lubis 34'"]],
    info: 'Stadion Contoh · Sabtu, 6 Des 2026 · 21.00 WIB' },
  { layout: 'timeline', kick: 'JALANNYA LAGA', title: 'Comeback <span class="hl">dalam 30 menit</span>', items: [
    ["12'", 'goal', 'M. Hakim membuka skor untuk Rajawali'],
    ["34'", 'goal', 'A. Lubis menggandakan keunggulan tamu'],
    ["HT", 'ht', 'Garuda 0-2 Rajawali'],
    ["61'", 'goal', 'R. Saputra memperkecil lewat sundulan'],
    ["70'", 'red', 'Bek Rajawali kartu merah'],
    ["78'", 'goal', 'D. Wibowo menyamakan skor'],
    ["90+3'", 'goal', 'R. Saputra jadi penentu kemenangan']], src: 'Sumber: contoh data fiktif' },
  { layout: 'stats', kick: 'STATISTIK', title: 'Garuda <span class="hl">menguasai laga</span>', home: 'GAR', away: 'RJW', rows: [
    ['Penguasaan bola', 62, 38, '%'], ['Tembakan', 19, 8], ['Tepat sasaran', 8, 3], ['xG', 2.4, 1.1], ['Sepak pojok', 9, 2], ['Pelanggaran', 10, 14]], src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Man of <span class="hl">the match?</span>', options: ['SAPUTRA', 'WIBOWO', 'KIPER'] },
 ] };
