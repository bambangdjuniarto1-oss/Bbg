// Valverde extends Real Madrid contract to 30 June 2031 (announced Fri 4 Dec 2026). English, no hashtags.
// Facts: Real Madrid official statement (realmadrid.com, 04-12-2026) + ESPN. Photo: realmadrid.com (ND_ALEGRIA-VALVERDE). "Third-highest paid" claim NOT used (only one report, not confirmed).
const P = 'bahan/football/valverde/';
module.exports = { theme: { base: 'laliga', deep: '#1b1446', mid: '#33287e', dark: '#0b0824', tint: '#E4E0F7', pattern: 'rays' },
  slides: [
    { layout: 'coverFull', photo: P + 'action.jpg', pos: '57% 20%', credit: 'Photo: Real Madrid',
      kick: 'Real Madrid · Official', title: 'Captain Fede, <span class="hl" style="white-space:nowrap">locked in</span> <span class="hl" style="white-space:nowrap">until 2031</span>',
      sub: 'The club confirmed the new deal on Friday.' },
    { layout: 'facts', kick: 'BY THE NUMBERS', title: 'Nine seasons <span class="hl">in white</span>', items: [
      ['2031', 'New contract runs until 30 June 2031'],
      ['391', 'Appearances since arriving from Peñarol in 2016, aged 18'],
      ['45', 'Goals for Real Madrid'],
      ['14', 'Trophies, including two Champions Leagues and three La Liga titles']],
      src: 'Source: Real Madrid official statement, ESPN' },
    { layout: 'ask', kick: 'SO', title: 'Where should <span class="hl">Fede play?</span>', body: 'Mourinho has used him at right-back again this season. Valverde says he’s enjoying it.', options: ['MIDFIELD', 'RIGHT-BACK', 'ANYWHERE'] },
  ] };
