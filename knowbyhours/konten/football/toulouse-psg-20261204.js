// Toulouse 0-2 PSG — Ligue 1 Matchday 13, Fri 4 Dec 2026, Stadium de Toulouse.
// Facts: ESPN/PA match report + PSG official match report (psg.fr). Mayulu sent off 64' (second yellow).
// Photo: official PSG gallery (psg.fr diaporama #020). Crests: psg.fr match centre.
const P = 'bahan/football/toulouse-psg/';
module.exports = { theme: { base: 'ligue1', deep: '#0a1a3d', mid: '#16306e', dark: '#040b1f', tint: '#DCE4F6', pattern: 'grid' },
  teams: { TFC: { name: 'Toulouse', crest: P + 'toulouse.png' }, PSG: { name: 'Paris SG', crest: P + 'psg.png' } },
  slides: [
    { layout: 'scoreFull', photo: P + 'ferran_020.jpg', pos: '50% 38%', zoom: 1.25,
      credit: 'Photo: Paris Saint-Germain / psg.fr',
      title: 'Ten men, <span class="hl">ten straight wins</span>',
      comp: 'Ligue 1 · Matchday 13', home: 'TFC', away: 'PSG', score: [0, 2],
      events: [[], [['M. McKenzie', "15'", 'og'], ['F. Torres', "30'"], ['S. Mayulu', "64'", 'red']]],
      info: 'Stadium de Toulouse · Friday, 4 Dec 2026' },
  ] };
