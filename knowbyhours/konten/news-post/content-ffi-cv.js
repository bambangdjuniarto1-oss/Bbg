const H = 'bahan/photos/hd/';
module.exports = { posts: [
  { type: 'single', folder: 'cv', slug: 'COVER', slides: [
    { layout: 'news', photo: H + 'frame_siera.jpg', pos: 'center 30%', credit: 'Foto: tangkapan layar YouTube Festival Film Indonesia', hs: 88, swipe: true,
      title: 'Naik panggung FFI, <span class="hl">mereka bersuara</span>', sub: '5 pidato paling nyentil di malam Piala Citra 2026. Nyalain suaranya, terus geser.', src: 'ANTARA, Kompas, Medcom' } ] },
  { type: 'single', folder: 'cv', slug: 'Q', slides: [
    { layout: 'timeline', dark: true, kick: 'JAWAB PAKAI NOMOR DI KOMENTAR', title: 'Pidato siapa <span class="hl">paling ngena?</span>', items: [
      ['01', 'Siera Tamihardja, soal penyangkalan pemerkosaan massal 1998'], ['02', 'Wregas Bhanuteja, soal ambisi yang membutakan'],
      ['03', 'Joko Anwar, soal film yang bersuara'], ['04', 'Aming, soal badak Ujung Kulon'], ['05', 'Meriam Bellina, “Indonesia sehat”']] } ] },
  { type: 'single', folder: 'cv', slug: 'CTA', slides: [ { layout: 'cta' } ] },
] };
