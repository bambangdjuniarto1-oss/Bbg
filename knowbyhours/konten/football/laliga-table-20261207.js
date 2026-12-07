// LaLiga: Barcelona 8 points clear after Real Madrid's 1-1 draw at Athletic (Sun 6 Dec 2026).
// Table: ESPN LaLiga standings (7 Dec 2026). Barca 16 played 45 pts; Real Madrid 16/37; Atlético 15/34; Betis 15/30.
// Photo: FC Barcelona official gallery vs Celta (fcbarcelona.com, 5 Dec). Crests: ESPN CDN.
const C = 'bahan/football/crest/';
module.exports = { theme: { base: 'laliga', deep: '#0b1a4a', mid: '#1c2f86', dark: '#050c26', tint: '#DEE4F8', pattern: 'grid' },
  teams: { BAR: { name: 'Barcelona', crest: C + 'barcelona.png' }, RMA: { name: 'Real Madrid', crest: C + 'realmadrid.png' },
           ATM: { name: 'Atlético Madrid', crest: C + 'atletico.png' }, BET: { name: 'Real Betis', crest: C + 'betis.png' } },
  slides: [
    { layout: 'coverFull', photo: 'bahan/football/barca-celta/raphinha2.jpg', pos: '55% 20%', credit: 'Photo: FC Barcelona',
      kick: 'LaLiga · after Matchday 16', title: 'Barça are <span class="hl" style="white-space:nowrap">8 points clear</span>',
      sub: 'Real Madrid dropped points again with a 1-1 draw at Athletic Club.' },
    { layout: 'table', kick: 'LALIGA · TOP 4', title: 'The gap <span class="hl">at the top</span>', hi: ['BAR'],
      zones: { 1: 'ucl', 2: 'ucl', 3: 'ucl', 4: 'ucl' }, legend: [['ucl', 'Champions League places']],
      rows: [[1, 'BAR', 16, 15, 0, 1, '+44', 45], [2, 'RMA', 16, 12, 1, 3, '+25', 37], [3, 'ATM', 15, 11, 1, 3, '+15', 34], [4, 'BET', 15, 9, 3, 3, '+5', 30]],
      src: 'Source: ESPN, LaLiga standings (7 Dec 2026)' },
    { layout: 'ask', kick: 'SO', title: 'Is the title race <span class="hl">already over?</span>', ts: 86, options: ['IT’S OVER', 'NOT YET', 'MADRID WILL COME BACK'] },
  ] };
