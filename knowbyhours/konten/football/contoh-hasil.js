// MATCH RESULT — final score + key moments + stats. FICTIONAL data.
module.exports = { theme: 'hasil', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'score', photo: null, credit: 'Photo: official club website', comp: 'SAMPLE LEAGUE · MATCHWEEK 15', status: 'FULL TIME',
    title: '2-0 down, <span class="hl">3-2 winners</span>', home: 'GAR', away: 'RJW', score: [3, 2],
    goals: [["R. Saputra 61'", "D. Wibowo 78'", "R. Saputra 90+3'"], ["M. Hakim 12'", "A. Lubis 34'"]],
    info: 'Sample Stadium · Sat, 6 Dec 2026 · 21.00 WIB' },
  { layout: 'timeline', kick: 'HOW IT HAPPENED', title: 'A comeback <span class="hl">in 30 minutes</span>', items: [
    ["12'", 'goal', 'M. Hakim opens the scoring for Rajawali'],
    ["34'", 'goal', 'A. Lubis doubles the visitors’ lead'],
    ["HT", 'ht', 'Garuda 0-2 Rajawali'],
    ["61'", 'goal', 'R. Saputra pulls one back with a header'],
    ["70'", 'red', 'Rajawali defender sent off'],
    ["78'", 'goal', 'D. Wibowo levels it'],
    ["90+3'", 'goal', 'R. Saputra wins it at the death']], src: 'Source: sample data (fictional)' },
  { layout: 'stats', kick: 'MATCH STATS', title: 'Garuda <span class="hl">ran the show</span>', home: 'GAR', away: 'RJW', rows: [
    ['Possession', 62, 38, '%'], ['Shots', 19, 8], ['On target', 8, 3], ['xG', 2.4, 1.1], ['Corners', 9, 2], ['Fouls', 10, 14]], src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Player of <span class="hl">the match?</span>', options: ['SAPUTRA', 'WIBOWO', 'THE KEEPER'] },
 ] };
