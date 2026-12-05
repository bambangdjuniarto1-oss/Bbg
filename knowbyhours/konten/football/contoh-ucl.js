// UCL — theme 'ucl'. Sample: result + league phase table. FICTIONAL data.
module.exports = { theme: 'ucl', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'score', photo: null, credit: 'Photo: official club website', comp: 'CHAMPIONS LEAGUE · MATCHDAY 6', status: 'FULL TIME',
    title: 'Elang <span class="hl">run riot</span> at home', home: 'ELG', away: 'MRK', score: [4, 0],
    goals: [["K. Pratama 9'", "K. Pratama 27'", "S. Nugroho 55'", "F. Ramadhan 88'"], []], info: 'Wed, 10 Dec 2026 · 03.00 WIB' },
  { layout: 'table', kick: 'LEAGUE PHASE · TOP 8', title: 'The table <span class="hl">right now</span>', hi: ['ELG'],
    zones: { 1: 'ucl', 2: 'ucl', 3: 'ucl', 4: 'ucl', 5: 'po', 6: 'po', 7: 'po', 8: 'po' },
    legend: [['ucl', 'Straight to the round of 16'], ['po', 'Play-offs']],
    rows: [[1, 'ELG', 6, 5, 1, 0, '+14', 16], [2, 'BTC', 6, 5, 0, 1, '+9', 15], [3, 'GAR', 6, 4, 1, 1, '+7', 13], [4, 'HRM', 6, 4, 0, 2, '+5', 12],
      [5, 'RJW', 6, 3, 2, 1, '+4', 11], [6, 'BDK', 6, 3, 1, 2, '+2', 10], [7, 'KCL', 6, 3, 0, 3, '0', 9], [8, 'MRK', 6, 2, 2, 2, '-1', 8]],
    src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Who wins <span class="hl">the UCL?</span>', options: ['ELANG', 'BANTENG', 'GARUDA'] },
 ] };
