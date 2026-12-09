// UCL league phase standings after Matchday 6 (9 Dec 2026): Barça and Real Madrid both on 15 pts (Madrid 1 game in hand).
// Sources: ESPN UEFA Champions League standings (9 Dec 2026) + 433 graphic (identical). Top 8 -> round of 16; 9-24 -> knockout play-offs.
// Photo: FC Barcelona official gallery "Photos from the win over Manchester City" (fcbarcelona.com, 8 Dec 2026). Crests: ESPN CDN.
const C = 'bahan/football/crest/';
const t = (name, f) => ({ name, crest: C + f + '.png' });
module.exports = { theme: 'ucl',
  teams: { BAR: t('Barcelona', 'barcelona'), RMA: t('Real Madrid', 'realmadrid'), PSG: t('PSG', 'psg'), COM: t('Como', 'como'),
           LIV: t('Liverpool', 'liverpool'), BET: t('Real Betis', 'betis'), ARS: t('Arsenal', 'arsenal'), SCP: t('Sporting CP', 'sporting'),
           AVL: t('Aston Villa', 'astonvilla'), MCI: t('Man City', 'mancity'), BVB: t('Dortmund', 'dortmund'), GAL: t('Galatasaray', 'galatasaray'),
           INT: t('Inter', 'inter'), CLB: t('Club Brugge', 'brugge'), VIL: t('Villarreal', 'villarreal'), BAY: t('Bayern', 'bayern') },
  slides: [
    { layout: 'coverFull', photo: 'bahan/football/ucl-table/raphinha-42.jpg', pos: '22% 30%', credit: 'Photo: FC Barcelona',
      kick: 'Champions League · after Matchday 6', title: 'El Clásico <span class="hl" style="white-space:nowrap">at the top</span>',
      sub: 'Barça and Real Madrid are level on 15 points. Madrid still have a game in hand.' },
    { layout: 'table', kick: 'UCL · TOP 8', title: 'Straight to <span class="hl">the last 16</span>', hi: ['BAR', 'RMA'],
      zones: { 1: 'ucl', 2: 'ucl', 3: 'ucl', 4: 'ucl', 5: 'ucl', 6: 'ucl', 7: 'ucl', 8: 'ucl' }, legend: [['ucl', 'Round of 16']],
      rows: [[1, 'BAR', 6, 5, 0, 1, '+12', 15], [2, 'RMA', 5, 5, 0, 0, '+10', 15], [3, 'PSG', 6, 4, 2, 0, '+15', 14], [4, 'COM', 5, 4, 0, 1, '+14', 12],
             [5, 'LIV', 5, 4, 0, 1, '+7', 12], [6, 'BET', 5, 4, 0, 1, '+4', 12], [7, 'ARS', 5, 3, 2, 0, '+5', 11], [8, 'SCP', 6, 3, 2, 1, '+4', 11]],
      src: 'Source: ESPN, UCL standings (9 Dec 2026)' },
    { layout: 'table', kick: 'UCL · 9TH-16TH', title: 'Big names in <span class="hl">the play-off zone</span>', hi: ['MCI', 'BAY'],
      zones: { 9: 'po', 10: 'po', 11: 'po', 12: 'po', 13: 'po', 14: 'po', 15: 'po', 16: 'po' }, legend: [['po', 'Knockout play-offs (9th-24th)']],
      rows: [[9, 'AVL', 6, 3, 1, 2, '+5', 10], [10, 'MCI', 6, 3, 1, 2, '+4', 10], [11, 'BVB', 5, 3, 1, 1, '+2', 10], [12, 'GAL', 6, 3, 1, 2, '0', 10],
             [13, 'INT', 5, 3, 0, 2, '+4', 9], [14, 'CLB', 6, 3, 0, 3, '0', 9], [15, 'VIL', 6, 3, 0, 3, '-3', 9], [16, 'BAY', 6, 2, 2, 2, '+4', 8]],
      src: 'Source: ESPN, UCL standings (9 Dec 2026)' },
    { layout: 'ask', kick: 'SO', title: 'Who finishes <span class="hl">top?</span>', options: ['BARÇA', 'REAL MADRID', 'PSG', 'SOMEONE ELSE'] },
  ] };
