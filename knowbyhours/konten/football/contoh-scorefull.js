// MATCH RESULT gaya scorecard (foto pemain penuh + papan skor). Data ASLI laga lama, hanya untuk contoh layout.
// Brøndby 3-0 Silkeborg, Superliga Denmark matchday 1, 20 Jul 2025 (ESPN, FOX Sports).
// Foto: Wikimedia Commons "Filip Bundgaard celebrating goal.jpg", vilfortpark.dk, CC BY-SA 4.0.
module.exports = { theme: { base: 'seriea', deep: '#0a1d45', mid: '#163a80', dark: '#050e24', tint: '#DCE5F7', pattern: 'grid' },
  teams: { BIF: { name: 'Brøndby', color: '#FFD200', color2: '#0B2A6B' }, SIF: { name: 'Silkeborg', color: '#D71920', color2: '#FFFFFF' } },
  slides: [
    { layout: 'scoreFull', photo: 'bahan/football/bundgaard.jpg', pos: '42% 34%', zoom: 1.45,
      credit: 'Photo: vilfortpark.dk / Wikimedia Commons (CC BY-SA 4.0)',
      title: 'Bundgaard <span class="hl">double</span> gets Brøndby rolling',
      comp: 'Danish Superliga · Matchday 1', home: 'BIF', away: 'SIF', score: [3, 0],
      events: [[['F. Bundgaard', "23'"], ['F. Bundgaard', "61'"], ['N. Vallys', "86'"]], []],
      info: 'Brøndby Stadion · Sun, 20 Jul 2025 · Att. 21,523' },
  ] };
