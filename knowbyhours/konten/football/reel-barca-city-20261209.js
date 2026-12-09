// Reels analisa: Barça 2-1 Man City (UCL, 8 Dec 2026) — Fermín López 34'. Fan footage from the stands, original crowd sound.
// Step 1: python3 tools/analisa.py konten/football/analisa-barca-city-20261209.json hasil/barca-city-analisa.mp4
// Step 2: node stabilo/reel-full.js konten/football/reel-barca-city-20261209.js hasil/reel-barca-city.mp4
module.exports = { tag: 'FOOTBALL', handle: '@knowbyhours.football',
  segments: [{ file: 'hasil/barca-city-analisa.mp4', s: 0, d: 23.75 }],
  credit: 'Video: fan footage via Instagram',
  bubble: { kick: 'UCL · Barça 2-1 Man City', text: 'Watch Fermín <span class="hl">ghost into the box</span>', size: 66, until: 3.6, top: 220, tail: 'down', tailX: 140 },
  endText: 'FOLLOW<br>FOR MORE FOOTBALL',
  bright: 0, crf: 37 };
