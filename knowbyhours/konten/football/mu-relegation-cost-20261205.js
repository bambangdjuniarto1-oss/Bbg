// Man United relegation cost — English. Data per 5 Dec 2026.
// Cost estimate: Kieran Maguire (football finance expert), reported by Express Gazette, Foot Mercato, Daily Sports, Footeo, Al Jazeera (3–4 Dec 2026).
// Table: ESPN Premier League standings (13 games played).
const P = 'bahan/football/mu-relegation/';
module.exports = { theme: { base: 'epl', deep: '#3a0a0e', mid: '#6e1219', dark: '#1a0306', tint: '#F6DCDF', pattern: 'grid' },
  teams: {
    COV: { name: 'Coventry City', color: '#6CB4EE', color2: '#0B0B0C' }, NFO: { name: 'Nottingham Forest', color: '#DD0000', color2: '#FFFFFF' },
    FUL: { name: 'Fulham', color: '#FFFFFF', color2: '#0B0B0C' }, IPS: { name: 'Ipswich Town', color: '#0044A9', color2: '#FFFFFF' },
    SUN: { name: 'Sunderland', color: '#EB172B', color2: '#FFFFFF' }, MUN: { name: 'Man United', color: '#DA291C', color2: '#FBE122' },
    CRY: { name: 'Crystal Palace', color: '#1B458F', color2: '#C4122E' } },
  slides: [
    { layout: 'coverFull', photo: P + 'oldtrafford.jpg', pos: 'center', credit: 'Photo: Arne Müseler / Wikimedia Commons (CC BY-SA 3.0 DE)',
      kick: 'Premier League · 19th after 13 games', title: 'Going down could cost United <span class="hl">£350m</span>',
      sub: 'That’s the estimate from football finance expert Kieran Maguire.' },
    { layout: 'facts', kick: 'WHERE THE MONEY GOES', title: 'A <span class="hl">£300–350m</span> hole', items: [
      ['£140–150M', 'Less TV money, even after a parachute payment of around £49m'],
      ['£150–160M', 'Less commercial income as sponsors pay less'],
      ['~£50M', 'Less matchday revenue'],
      ['50%', 'How much Adidas can cut its kit payments in a relegation season']],
      src: 'Source: Kieran Maguire via Express Gazette, Foot Mercato, Daily Sports' },
    { layout: 'table', kick: 'PREMIER LEAGUE · AFTER 13 GAMES', title: 'Four points from <span class="hl">safety</span>', hi: ['MUN'],
      zones: { 18: 'deg', 19: 'deg', 20: 'deg' }, legend: [['deg', 'Relegation zone']],
      rows: [[14, 'COV', 13, 5, 0, 8, '-9', 15], [15, 'NFO', 13, 3, 4, 6, '-5', 13], [16, 'FUL', 13, 2, 6, 5, '-3', 12], [17, 'IPS', 13, 3, 3, 7, '-9', 12],
        [18, 'SUN', 13, 2, 3, 8, '-12', 9], [19, 'MUN', 13, 1, 5, 7, '-14', 8], [20, 'CRY', 13, 2, 1, 10, '-17', 7]],
      src: 'Source: ESPN, Premier League standings (5 Dec 2026)' },
    { layout: 'ask', kick: 'SO', title: 'Will United <span class="hl">go down?</span>', body: 'There are still 25 games to play. Is this a blip or the real thing?', options: ['YES', 'NO CHANCE', 'TOO EARLY'] },
  ] };
