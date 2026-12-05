// UCL — tema 'ucl'. Contoh: hasil + klasemen fase liga. Data FIKTIF.
module.exports = { theme: 'ucl', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'score', photo: null, credit: 'Foto: situs resmi klub', comp: 'LIGA CHAMPIONS · MATCHDAY 6', status: 'FULL TIME',
    title: 'Elang <span class="hl">pesta gol</span> di kandang', home: 'ELG', away: 'MRK', score: [4, 0],
    goals: [["K. Pratama 9'", "K. Pratama 27'", "S. Nugroho 55'", "F. Ramadhan 88'"], []], info: 'Rabu, 10 Des 2026 · 03.00 WIB' },
  { layout: 'table', kick: 'FASE LIGA · 8 BESAR', title: 'Klasemen <span class="hl">sementara</span>', hi: ['ELG'],
    zones: { 1: 'ucl', 2: 'ucl', 3: 'ucl', 4: 'ucl', 5: 'po', 6: 'po', 7: 'po', 8: 'po' },
    legend: [['ucl', 'Lolos langsung 16 besar'], ['po', 'Play-off']],
    rows: [[1, 'ELG', 6, 5, 1, 0, '+14', 16], [2, 'BTC', 6, 5, 0, 1, '+9', 15], [3, 'GAR', 6, 4, 1, 1, '+7', 13], [4, 'HRM', 6, 4, 0, 2, '+5', 12],
      [5, 'RJW', 6, 3, 2, 1, '+4', 11], [6, 'BDK', 6, 3, 1, 2, '+2', 10], [7, 'KCL', 6, 3, 0, 3, '0', 9], [8, 'MRK', 6, 2, 2, 2, '-1', 8]],
    src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Juara UCL <span class="hl">musim ini?</span>', options: ['ELANG', 'BANTENG', 'GARUDA'] },
 ] };
