// RUMOR TRANSFER — status: RUMOR / NEGOSIASI / HERE WE GO / RESMI. Data FIKTIF.
module.exports = { theme: 'transfer', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'transfer', photo: null, credit: 'Foto: situs resmi klub', kick: 'RUMOR TRANSFER', title: 'Saputra <span class="hl">ke Banteng City?</span>',
    from: 'GAR', to: 'BTC', status: 'NEGOSIASI',
    details: [['POSISI', 'Penyerang'], ['USIA', '24 tahun'], ['NILAI', '€45 juta'], ['KONTRAK', 'S.d. 2029']],
    note: 'Kedua klub dikabarkan sudah bertemu. Belum ada kesepakatan.', src: 'Sumber: contoh data fiktif' },
  { layout: 'facts', kick: 'KATA SIAPA?', title: 'Seberapa <span class="hl">bisa dipercaya?</span>', items: [
    ['SUMBER A', 'Jurnalis transfer, rekam jejak tinggi (tier 1)'],
    ['SUMBER B', 'Media lokal kota klub (tier 2)'],
    ['KLUB', 'Belum ada pernyataan resmi']], src: 'Sumber: contoh data fiktif' },
  { layout: 'quote', photo: null, credit: 'Foto: tangkapan layar konpers resmi klub', quote: 'Dia pemain kami. <span class="hl">Saya tidak mau menjualnya.</span>', name: 'Pelatih Garuda FC', role: 'Konferensi pers, Jumat (5/12)', src: 'Sumber: contoh data fiktif' },
  { layout: 'ask', kick: 'JADI', title: 'Bakal <span class="hl">jadi?</span>', options: ['JADI', 'CUMA RUMOR', 'TUNGGU JANUARI'] },
 ] };
