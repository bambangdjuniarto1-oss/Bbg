// MATCH HIGHLIGHTS (carousel). For video, use reel-highlight-contoh.js. FICTIONAL data.
module.exports = { theme: 'epl', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'coverFull', photo: null, credit: 'Photo: official club website', chip: 'HIGHLIGHTS', kick: 'GARUDA FC 3-2 RAJAWALI UTD', title: '5 moments that <span class="hl">made this game wild</span>' },
  { layout: 'timeline', kick: 'KEY MOMENTS', title: 'From <span class="hl">0-2 to 3-2</span>', items: [
    ["34'", 'goal', 'Rajawali go two up'], ["61'", 'goal', 'Saputra’s header sparks the comeback'],
    ["70'", 'red', 'A red card changes the game'], ["85'", 'var', 'Penalty overturned by VAR'], ["90+3'", 'goal', 'Winner in stoppage time']], src: 'Source: sample data (fictional)' },
  { layout: 'quote', photo: null, credit: 'Photo: screenshot of official club press conference', quote: 'In the second half, <span class="hl">they were different players.</span>', name: 'Garuda FC head coach', role: 'After the match', src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Best <span class="hl">goal?</span>', options: ["61'", "78'", "90+3'"] },
 ] };
