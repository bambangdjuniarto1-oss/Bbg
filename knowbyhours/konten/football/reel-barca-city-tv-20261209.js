// Reels analisa (versi siaran TV, tanpa suara — musik ditambah manual di app IG): Barça 2-1 Man City, Fermín 34' diving header.
// Step 1: python3 tools/analisa.py konten/football/analisa-barca-city-tv-20261209.json hasil/barca-city-tv-analisa.mp4
// Step 2: node stabilo/reel-full.js konten/football/reel-barca-city-tv-20261209.js hasil/reel-barca-city-tv.mp4
module.exports = { tag: 'FOOTBALL', handle: '@knowbyhours.football',
  segments: [{ file: 'hasil/barca-city-tv-analisa.mp4', s: 0, d: 17.13 }],
  credit: 'Video: via x.com/marfawe',
  bubble: { kick: 'UCL · Barça 2-1 Man City', text: 'Fermín’s <span class="hl">diving header</span> vs City', size: 70, until: 3.5, top: 190, tail: 'down', tailX: 460 },
  endText: 'FOLLOW<br>FOR MORE FOOTBALL',
  bright: 0, crf: 34 };
