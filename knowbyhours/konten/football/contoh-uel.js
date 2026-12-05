// EUROPA LEAGUE — theme 'uel'. Sample: fixtures (WIB, change with tz). FICTIONAL data.
module.exports = { theme: 'uel', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'fixtures', kick: 'EUROPA LEAGUE · MATCHDAY 6', title: 'Tonight’s <span class="hl">fixtures</span>', items: [
    ['tgl', 'THURSDAY 11 DEC · FRIDAY EARLY HOURS'],
    ['00.45', 'HRM', 'KCL', 'League phase'], ['00.45', 'BDK', 'MRK', 'League phase'],
    ['03.00', 'RJW', 'GAR', 'Decider'], ['03.00', 'BTC', 'ELG', 'League phase']], src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Which one <span class="hl">are you watching?</span>', options: ['RJW vs GAR', 'BTC vs ELG', 'GOING TO BED'] },
 ] };
