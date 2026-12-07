// Serie A: Lazio unbeaten and 3 points clear after Matchday 14; Roma, Inter, Milan all on 33.
// Table: ESPN Serie A standings (7 Dec 2026) + Champions TV (@championstv.ieg) graphic — identical.
// Milan 1-0 Parma (Jashari overhead, 5th straight win) — ESPN/PA, 6 Dec 2026.
// Photo: Wikimedia Commons, "Lazio-Cagliari Serie A 3 Nov 2025 3" by Fra Casa (CC BY 4.0). Crests: ESPN CDN.
const C = 'bahan/football/crest/';
module.exports = { theme: 'seriea',
  teams: { LAZ: { name: 'Lazio', crest: C + 'lazio.png' }, ROM: { name: 'Roma', crest: C + 'roma.png' },
           INT: { name: 'Inter', crest: C + 'inter.png' }, MIL: { name: 'AC Milan', crest: C + 'milan.png' }, COM: { name: 'Como', crest: C + 'como.png' } },
  slides: [
    { layout: 'coverFull', photo: 'bahan/football/serie-a/Lazio-Cagliari_Serie_A_3_Nov_2025_3.jpg', pos: '50% 90%', zoom: 2.3, credit: 'Photo: Fra Casa / Wikimedia Commons (CC BY 4.0)',
      kick: 'Serie A · after Matchday 14', title: 'Four teams, <span class="hl" style="white-space:nowrap">three points</span>',
      sub: 'Lazio are still unbeaten at the top. Roma, Inter and Milan are all stuck on 33.' },
    { layout: 'table', kick: 'SERIE A · TOP 5', title: 'Three points, <span class="hl">three chasers</span>', hi: ['LAZ'],
      zones: { 1: 'ucl', 2: 'ucl', 3: 'ucl', 4: 'ucl', 5: 'uel' }, legend: [['ucl', 'Champions League places'], ['uel', 'Europa League']],
      rows: [[1, 'LAZ', 14, 11, 3, 0, '+20', 36], [2, 'ROM', 14, 10, 3, 1, '+28', 33], [3, 'INT', 14, 10, 3, 1, '+19', 33],
             [4, 'MIL', 14, 10, 3, 1, '+16', 33], [5, 'COM', 14, 9, 2, 3, '+11', 29]],
      src: 'Source: ESPN, Serie A standings (7 Dec 2026)' },
    { layout: 'ask', kick: 'SO', title: 'Who wins <span class="hl">the Scudetto?</span>', options: ['LAZIO', 'ROMA', 'INTER', 'MILAN'] },
  ] };
