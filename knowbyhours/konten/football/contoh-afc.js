// AFC — theme 'afc'. Sample: group table + player stats. FICTIONAL data.
module.exports = { theme: 'afc', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'table', kick: 'AFC CHAMPIONS LEAGUE TWO · GROUP H', title: 'Still <span class="hl">alive</span> in the race', hi: ['GAR'],
    zones: { 1: 'ucl', 2: 'ucl', 4: 'deg' }, legend: [['ucl', 'Through to the round of 16'], ['deg', 'Eliminated']],
    rows: [[1, 'HRM', 5, 4, 0, 1, '+6', 12], [2, 'GAR', 5, 3, 1, 1, '+3', 10], [3, 'KCL', 5, 1, 1, 3, '-3', 4], [4, 'MRK', 5, 0, 2, 3, '-6', 2]],
    src: 'Source: sample data (fictional)' },
  { layout: 'player', photo: null, credit: 'Photo: official club website', kick: 'GROUP H TOP SCORER', title: 'R. <span class="hl">Saputra</span>', sub: 'Garuda FC striker',
    items: [['5', 'Goals'], ['2', 'Assists'], ['412', 'Minutes played'], ['82%', 'Pass accuracy']], src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Will Garuda <span class="hl">go through?</span>', options: ['THROUGH', 'UPHILL', 'DEPENDS'] },
 ] };
