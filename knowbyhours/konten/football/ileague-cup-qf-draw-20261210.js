// Hasil drawing perempat final I.League Cup 2026/27 (konten tim Indonesia -> bahasa Indonesia, tema indo).
// Bagan: grafik resmi @ileague.id (Des 2026). Pasangan 12 besar (12-13 Jan 2027): CNN Indonesia + Bola.com/RCTI+.
// Persib & Borneo FC langsung ke 8 besar (wakil AFC). Perempat final akhir Januari 2027 (sumber beda: 29-31 / 30-31 Jan).
// Logo: dipotong dari grafik resmi I.League (versi terbaru), bahan/football/crest/id/.
const C = 'bahan/football/crest/id/';
const t = (name, f) => ({ name, crest: C + f + '.png' });
module.exports = { theme: 'indo', lang: 'id',
  teams: { BOR: t('Borneo FC', 'borneo'), PSM: t('PSM', 'psm'), BHY: t('Bhayangkara', 'bhayangkara'), PSJ: t('Persija', 'persija'),
           BAL: t('Bali United', 'baliutd'), ARE: t('Arema FC', 'arema'), DEW: t('Dewa United', 'dewa'), KEN: t('Kendal Tornado', 'kendal'),
           JAV: t('Java United', 'javautd'), PSB: t('Persib', 'persib'), PKD: t('Persikad', 'persikad'), PSK: t('Persik', 'persik'),
           MAD: t('Madura United', 'madura'), GRY: t('Garudayaksa', 'garudayaksa') },
  slides: [
    { layout: 'bracket', kick: 'I.LEAGUE CUP 2026/27', title: 'Drawing <span class="hl">perempat final</span>',
      info: 'Persib & Borneo FC langsung ke 8 besar. Lawan mereka ditentukan di babak 12 besar, 12–13 Januari 2027.',
      ties: [{ label: 'Perempat final 1', a: ['BOR'], b: ['PSM', 'BHY'] }, { label: 'Perempat final 2', a: ['PSJ', 'BAL'], b: ['ARE', 'DEW'] },
             { label: 'Perempat final 3', a: ['KEN', 'JAV'], b: ['PSB'] }, { label: 'Perempat final 4', a: ['PKD', 'PSK'], b: ['MAD', 'GRY'] }],
      sf: ['SEMIFINAL 1', 'SEMIFINAL 2'], src: 'Sumber: I.League (@ileague.id), CNN Indonesia' },
    { layout: 'ask', kick: 'JADI', title: 'Siapa juara <span class="hl">I.League Cup?</span>', options: ['PERSIB', 'BORNEO FC', 'PERSIJA', 'TIM LAIN'] },
  ] };
