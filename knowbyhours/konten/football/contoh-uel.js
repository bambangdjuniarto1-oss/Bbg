// LIGA EUROPA — tema 'uel'. Contoh: jadwal (jam WIB). Data FIKTIF.
module.exports = { theme: 'uel', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'fixtures', kick: 'LIGA EUROPA · MATCHDAY 6', title: 'Jadwal <span class="hl">malam ini</span>', items: [
    ['tgl', 'KAMIS, 11 DES · JUMAT DINI HARI'],
    ['00.45', 'HRM', 'KCL', 'Grup fase liga'], ['00.45', 'BDK', 'MRK', 'Grup fase liga'],
    ['03.00', 'RJW', 'GAR', 'Laga penentu'], ['03.00', 'BTC', 'ELG', 'Grup fase liga']], src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Laga mana <span class="hl">yang lo tonton?</span>', options: ['RJW vs GAR', 'BTC vs ELG', 'TIDUR AJA'] },
 ] };
