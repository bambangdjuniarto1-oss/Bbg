// TIM INDONESIA — bahasa Indonesia (tema 'indo' otomatis lang:'id'). Data FIKTIF.
// Klub Indonesia di kompetisi lain (mis. AFC): pakai tema kompetisinya + lang:'id'.
module.exports = { theme: 'indo', teams: { ...require('./_tim-contoh.js'),
    IDN: { name: 'Indonesia', color: '#C8102E', color2: '#FFFFFF' }, LWN: { name: 'Lawan FC', color: '#1D428A', color2: '#FFFFFF' } },
 slides: [
  { layout: 'score', photo: null, credit: 'Foto: situs resmi PSSI', comp: 'LAGA CONTOH · GRUP A', status: 'FULL TIME',
    title: 'Garuda <span class="hl">menang di kandang</span>', home: 'IDN', away: 'LWN', score: [2, 1],
    goals: [["Pemain A 23'", "Pemain B 81'"], ["Pemain C 55'"]], info: 'Stadion Contoh · Selasa, 9 Des 2026 · 19.30 WIB' },
  { layout: 'stats', kick: 'STATISTIK', title: 'Lebih <span class="hl">tajam</span>', home: 'IDN', away: 'LWN', rows: [
    ['Penguasaan bola', 48, 52, '%'], ['Tembakan', 14, 9], ['Tepat sasaran', 6, 3], ['Sepak pojok', 7, 4]], src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Pemain <span class="hl">terbaik?</span>', options: ['PEMAIN A', 'PEMAIN B', 'KIPER'] },
 ] };
