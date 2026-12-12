// Transfermarkt Bundesliga market value update (10 Dec 2026): Olise first Bundesliga player valued at €200M; Musiala -€30M to €50M.
// Sources: Transfermarkt official IG graphic (FC Bayern changes + Bundesliga squad values) + Bulinews + 90min.de.
// Photo: Bryan Berlin / Wikimedia Commons (CC BY-SA 4.0), France v Senegal, 16 June 2026. Crests: ESPN CDN.
const C = 'bahan/football/crest/';
const t = (name, f) => ({ name, crest: C + f + '.png' });
module.exports = { theme: 'bundes',
  teams: { FCB: t('FC Bayern', 'bayern'), BVB: t('Dortmund', 'dortmund'), RBL: t('RB Leipzig', 'leipzig'), B04: t('Leverkusen', 'leverkusen'),
           VFB: t('Stuttgart', 'stuttgart'), SGE: t('Frankfurt', 'frankfurt'), TSG: t('Hoffenheim', 'hoffenheim'), SCF: t('Freiburg', 'freiburg'),
           FCA: t('Augsburg', 'augsburg'), KOE: t('Köln', 'koln') },
  slides: [
    { layout: 'coverFull', photo: 'bahan/football/olise/olise.jpg', pos: '50% 10%', credit: 'Photo: Bryan Berlin / Wikimedia Commons (CC BY-SA 4.0)',
      kick: 'Transfermarkt · December update', title: 'Olise is now worth <span class="hl" style="white-space:nowrap">€200M</span>',
      sub: 'The first Bundesliga player ever valued that high. Musiala went the other way.' },
    { layout: 'values', kick: 'FC BAYERN · RISERS', title: 'Who <span class="hl">went up</span>', hi: [0], rows: [
      { name: 'Michael Olise', sub: 'France', chg: '+€20M', val: '€200M' }, { name: 'Tom Bischof', sub: 'Germany', chg: '+€15M', val: '€60M' },
      { name: 'Aleksandar Pavlović', sub: 'Germany', chg: '+€10M', val: '€100M' }, { name: 'Jonas Urbig', sub: 'Germany', chg: '+€4M', val: '€22M' },
      { name: 'Binder', sub: 'Germany', chg: '+€2.5M', val: '€4M' }, { name: 'Codjo-Evora', sub: 'France', chg: '+€1.8M', val: '€2M' }],
      src: 'Source: Transfermarkt (Dec 2026)' },
    { layout: 'values', kick: 'FC BAYERN · FALLERS', title: 'Who <span class="hl">went down</span>', hi: [0], rows: [
      { name: 'Jamal Musiala', sub: 'Germany', chg: '-€30M', val: '€50M' }, { name: 'Jonathan Tah', sub: 'Germany', chg: '-€6M', val: '€22M' },
      { name: 'Luis Díaz', sub: 'Colombia', chg: '-€5M', val: '€65M' }, { name: 'Joshua Kimmich', sub: 'Germany', chg: '-€5M', val: '€30M' },
      { name: 'Hiroki Ito', sub: 'Japan', chg: '-€3M', val: '€15M' }, { name: 'Serge Gnabry', sub: 'Germany', chg: '-€3M', val: '€15M' },
      { name: 'Kim Min-jae', sub: 'South Korea', chg: '-€2M', val: '€18M' }],
      src: 'Source: Transfermarkt (Dec 2026)' },
    { layout: 'values', kick: 'BUNDESLIGA · SQUAD VALUES', title: 'Bayern are in <span class="hl">their own league</span>', rank: true, hi: [0],
      cols: ['CLUB', 'CHANGE', 'SQUAD VALUE'], rows: [
      { crest: 'FCB', chg: '+€1M', val: '€1.04B' }, { crest: 'BVB', chg: '+€33M', val: '€619M' }, { crest: 'RBL', chg: '+€41M', val: '€556M' },
      { crest: 'B04', chg: '+€13M', val: '€533M' }, { crest: 'VFB', chg: '-€21M', val: '€376M' }, { crest: 'SGE', chg: '+€9M', val: '€302M' },
      { crest: 'TSG', chg: '-€13M', val: '€271M' }, { crest: 'SCF', chg: '+€12M', val: '€255M' }, { crest: 'FCA', chg: '+€3M', val: '€195M' },
      { crest: 'KOE', chg: '+€6M', val: '€164M' }],
      src: 'Source: Transfermarkt (Dec 2026) · top 10 of 18' },
    { layout: 'ask', kick: 'SO', title: 'Is Olise really worth <span class="hl">€200M?</span>', options: ['YES', 'TOO HIGH', 'TOO LOW'] },
  ] };
