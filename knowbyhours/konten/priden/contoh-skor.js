// CONTOH Priden Blue (Persib) — data FIKTIF, cuma buat lihat tampilan brand.
// node stabilo/football.js konten/priden/contoh-skor.js hasil/priden-contoh
module.exports = { brand: 'priden', theme: 'priden',
  teams: { PSB: { name: 'Persib', color: '#123C8C', color2: '#FFFFFF' }, LWN: { name: 'Lawan FC', color: '#C8102E', color2: '#FFFFFF' } },
  slides: [
    { layout: 'scoreFull', photo: null, credit: 'Foto: Persib (Instagram @persib)', title: 'Maung Bandung <span class="hl">pesta gol</span>',
      comp: 'Super League · Pekan 15', home: 'PSB', away: 'LWN', score: [3, 0],
      events: [[['Pemain A', "12'"], ['Pemain B', "55'"], ['Pemain A', "80'"]], []], info: 'GBLA · Sabtu, 12 Des 2026 · 19.00 WIB' },
    { layout: 'facts', kick: 'FAKTA LAGA', title: 'Bobotoh <span class="hl">puas</span>', items: [
      ['3', 'Gol tanpa balas'], ['5', 'Kemenangan beruntun'], ['1', 'Posisi klasemen sementara']], src: 'Sumber: contoh data fiktif' },
    { layout: 'ask', kick: 'JADI', title: 'Man of <span class="hl">the match?</span>', options: ['PEMAIN A', 'PEMAIN B', 'KIPER'] },
  ] };
