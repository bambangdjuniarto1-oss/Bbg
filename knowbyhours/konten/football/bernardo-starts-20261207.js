// Bernardo Silva: Real Madrid have won every game he has started this season; the 4 games without a win, he started on the bench.
// Sources: Madrid Universal, Defensa Central, Roundtable (Dec 2026). Exact number of starts differs between sources -> not stated.
// Athletic 1-1 Real Madrid (Sun 6 Dec, San Mamés) confirmed via ESPN. Photo: realmadrid.com (LaLiga MD1 vs Real Sociedad).
const P = 'bahan/football/bernardo/', C = 'bahan/football/crest/';
module.exports = { theme: { base: 'laliga', deep: '#1b1446', mid: '#33287e', dark: '#0b0824', tint: '#E4E0F7', pattern: 'rays' },
  teams: { BET: { name: 'Real Betis', crest: C + 'betis.png' }, ATM: { name: 'Atlético Madrid', crest: C + 'atletico.png' },
           ALA: { name: 'Alavés', crest: C + 'alaves.png' }, ATH: { name: 'Athletic Club', crest: C + 'athletic.png' } },
  slides: [
    { layout: 'coverFull', photo: P + 'action.jpg', pos: '48% 0%', credit: 'Photo: Real Madrid',
      kick: 'Real Madrid · 2026-27', title: 'When Bernardo starts, <span class="hl" style="white-space:nowrap">Madrid win</span>',
      sub: 'Every game they haven’t won this season, he began on the bench.' },
    { layout: 'record', kick: 'THE 4 GAMES WITHOUT A WIN', title: 'All with Bernardo <span class="hl">on the bench</span>', items: [
      ['BET', 'L', 'LaLiga'], ['ATM', 'L', 'LaLiga'], ['ALA', 'L', 'LaLiga'], ['ATH', 'D', '1-1 at San Mamés, Sun 6 Dec']],
      foot: 'In every match he has started: a Madrid win.', src: 'Sources: Madrid Universal, Defensa Central, Roundtable' },
    { layout: 'ask', kick: 'SO', title: 'Should Mourinho <span class="hl">start him every week?</span>', ts: 86, options: ['YES', 'NOT ALWAYS', 'COINCIDENCE'] },
  ] };
