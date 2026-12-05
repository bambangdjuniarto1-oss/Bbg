// Man Utd 3-1 Coventry — Premier League, Sat 5 Dec 2026, Old Trafford (kickoff delayed to 16.37 GMT by fan protests).
// Facts: ESPN/PA report + beIN, NBC Sports. Cunha 8' 10' (both assisted by Fernandes), Fernandes 30', Rudoni 53' pen.
// Pochettino's first PL win, ends 11-match league run without a win; United 18th, 11 pts (ESPN table).
// Photo: official Premier League Instagram post (@premierleague), cropped from user screenshot.
const P = 'bahan/football/mu-coventry/';
module.exports = { theme: { base: 'epl', deep: '#3d0a0f', mid: '#7a1420', dark: '#1c0306', tint: '#F8DDE0', pattern: 'grid' },
  teams: { MUN: { name: 'Man United', crest: 'bahan/football/crest/manutd.png' }, COV: { name: 'Coventry', crest: 'bahan/football/crest/coventry.png' } },
  slides: [
    { layout: 'scoreFull', photo: P + 'cunha_pl.jpg', pos: '4% 20%', credit: 'Photo: Premier League (Instagram @premierleague)',
      title: 'Protests outside, <span class="hl" style="white-space:nowrap">a win inside</span>',
      comp: 'Premier League', home: 'MUN', away: 'COV', score: [3, 1],
      events: [[['M. Cunha', "8'"], ['M. Cunha', "10'"], ['B. Fernandes', "30'"]], [['J. Rudoni', "53'", 'pen']]],
      info: 'Old Trafford · Sat, 5 Dec 2026' },
  ] };
