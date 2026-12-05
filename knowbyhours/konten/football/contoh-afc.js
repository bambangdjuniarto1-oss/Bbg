// AFC — tema 'afc'. Contoh: klasemen grup + statistik pemain. Data FIKTIF.
module.exports = { theme: 'afc', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'table', kick: 'AFC CHAMPIONS LEAGUE TWO · GRUP H', title: 'Peluang <span class="hl">lolos</span> masih terbuka', hi: ['GAR'],
    zones: { 1: 'ucl', 2: 'ucl', 4: 'deg' }, legend: [['ucl', 'Lolos ke 16 besar'], ['deg', 'Tersingkir']],
    rows: [[1, 'HRM', 5, 4, 0, 1, '+6', 12], [2, 'GAR', 5, 3, 1, 1, '+3', 10], [3, 'KCL', 5, 1, 1, 3, '-3', 4], [4, 'MRK', 5, 0, 2, 3, '-6', 2]],
    src: 'Sumber: contoh data fiktif' },
  { layout: 'player', photo: null, credit: 'Foto: situs resmi klub', kick: 'TOP SKOR GRUP H', title: 'R. <span class="hl">Saputra</span>', sub: 'Penyerang Garuda FC',
    items: [['5', 'Gol'], ['2', 'Assist'], ['412', 'Menit main'], ['82%', 'Akurasi umpan']], src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Garuda <span class="hl">lolos?</span>', options: ['LOLOS', 'BERAT', 'TERGANTUNG'] },
 ] };
