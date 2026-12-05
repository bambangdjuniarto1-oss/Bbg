// Barcelona 4-1 Celta Vigo — LaLiga, Sat 5 Dec 2026, Spotify Camp Nou.
// Facts: ESPN match page + Yahoo/Goal reports. Minutes as in FC Barcelona's official graphic (42' Gavi, 58' Gordon, 68' & 82' Raphinha, 89' Swedberg);
// ESPN lists 57' and 81'. Raphinha (off the bench) reaches 100 Barca goals. Barca 45 pts, 9 clear of Real Madrid (ESPN table).
// Photo: FC Barcelona official gallery (fcbarcelona.com, DAG-079-_M1A3597). Crests: ESPN CDN (83, 85).
const P = 'bahan/football/barca-celta/', C = 'bahan/football/crest/';
module.exports = { theme: { base: 'laliga', deep: '#0b1a4a', mid: '#1c2f86', dark: '#050c26', tint: '#DEE4F8', pattern: 'grid' },
  teams: { BAR: { name: 'Barcelona', crest: C + 'barcelona.png' }, CEL: { name: 'Celta Vigo', crest: C + 'celta.png' } },
  slides: [
    { layout: 'scoreFull', photo: P + 'raphinha.jpg', pos: '40% 15%', credit: 'Photo: FC Barcelona',
      title: 'Off the bench, <span class="hl" style="white-space:nowrap">100 for Barça</span>',
      comp: 'LaLiga', home: 'BAR', away: 'CEL', score: [4, 1],
      events: [[['Gavi', "42'"], ['A. Gordon', "58'"], ['Raphinha', "68'"], ['Raphinha', "82'"]], [['W. Swedberg', "89'"]]],
      info: 'Spotify Camp Nou · Sat, 5 Dec 2026' },
  ] };
