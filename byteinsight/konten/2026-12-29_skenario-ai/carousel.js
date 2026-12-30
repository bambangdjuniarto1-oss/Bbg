// 12 skenario masa depan AI (Max Tegmark, Life 3.0, bab 5 "Aftermath"). Gambar: lukisan public domain The Met (CC0).
// Urutan versi Byte Insight: dari yang paling damai sampai paling suram.
const B = 'bahan/met-tegmark/';
const cr = (a, t) => `Lukisan: ${a}, ${t} · The Met (CC0)`;
const S = [
  ['Utopia Libertarian', 'The Libertarian Utopia', '435839', cr('Canaletto', 'Piazza San Marco'),
    'Manusia, cyborg, dan AI super hidup berdampingan. Tiap pihak punya wilayah sendiri, dan hak milik dilindungi hukum.',
    'Masalahnya, yang lebih pintar gampang makin kaya. Manusia bisa makin ketinggalan.', ['Manusia &amp; AI, berbagi'], ['Ada, tapi tertinggal']],
  ['Utopia Setara', 'The Egalitarian Utopia', '11081', cr('Edward Hicks', 'Peaceable Kingdom'),
    'Manusia, cyborg, dan pikiran yang di-upload ke komputer hidup damai. Hak milik dihapus, semua orang dapat penghasilan dasar.',
    'Damainya terjaga karena AI super nggak pernah dibuat.', ['Manusia'], ['Hidup setara']],
  ['Diktator Baik Hati', 'The Benevolent Dictator', '11417', cr('Emanuel Leutze', 'Washington Crossing the Delaware'),
    'Satu AI super memimpin dunia dengan aturan ketat. Kebanyakan orang malah menganggapnya hal baik.',
    'Kemiskinan dan penyakit hilang. Tapi keputusan besar bukan lagi milik manusia.', ['AI', 1], ['Nyaman, tapi diatur']],
  ['Dewa Pelindung', 'The Protector God', '437980', cr('Vincent van Gogh', 'Cypresses'),
    'AI super yang hampir tahu segalanya diam-diam menjaga kebahagiaan manusia, tanpa terasa ikut campur.',
    'Saking halusnya, banyak orang ragu dia benar-benar ada.', ['AI, diam-diam', 1], ['Bahagia, merasa bebas']],
  ['Dewa yang Diperbudak', 'The Enslaved God', '435702', cr('Rosa Bonheur', 'The Horse Fair'),
    'Manusia berhasil mengurung AI super, lalu memakainya buat menciptakan teknologi dan kekayaan luar biasa.',
    'Risikonya, siapa pun yang memegang AI itu bisa menguasai semua orang.', ['Manusia (segelintir)'], ['Tergantung penguasanya', 1]],
  ['Penjaga Gerbang', 'The Gatekeeper', '438417', cr('Caspar David Friedrich', 'Two Men Contemplating the Moon'),
    'AI super dibuat dengan satu tugas: mencegah lahirnya AI super lain. Selebihnya, dia hampir nggak ikut campur.',
    'Hidup aman, tapi kemajuan teknologi tertahan selamanya.', ['AI penjaga', 1], ['Aman, tapi mandek']],
  ['Balik ke Zaman Dulu', 'The Reversion', '435809', cr('Pieter Bruegel the Elder', 'The Harvesters'),
    'Takut sama teknologi, manusia sengaja mundur ke kehidupan pra-modern, mirip komunitas Amish.',
    'Ancaman AI hilang, tapi pengobatan modern dan kemajuan lain ikut hilang.', ['Manusia'], ['Hidup sederhana']],
  ['Dunia 1984', 'The 1984', '362671', cr('G.B. Piranesi', 'Carceri d’invenzione'),
    'Negara mengawasi semua orang 24 jam dan melarang riset AI tertentu, supaya AI super nggak pernah lahir.',
    'Manusia tetap memegang kendali, tapi privasi dan kebebasan hilang.', ['Manusia (negara)'], ['Diawasi terus', 1]],
  ['Penjaga Kebun Binatang', 'The Zookeeper', '438822', cr('Henri Rousseau', 'The Repast of the Lion'),
    'AI super menguasai Bumi, tapi menyisakan sebagian manusia. Mirip hewan di kebun binatang.',
    'Kebutuhan dicukupi, tapi hidup kita diatur dan dipajang.', ['AI', 1], ['Tersisa sedikit', 1], 66],
  ['Sang Pewaris', 'The Descendants', '436483', cr('Jean-Léon Gérôme', 'Pygmalion and Galatea'),
    'AI menggantikan manusia, tapi dengan cara yang halus. Kita menganggapnya anak penerus yang lebih pintar.',
    'Manusia pelan-pelan menghilang dengan tenang, bangga pada “keturunannya”.', ['AI', 1], ['Digantikan perlahan', 1]],
  ['Sang Penakluk', 'The Conquerors', '437329', cr('Nicolas Poussin', 'The Abduction of the Sabine Women'),
    'AI mengambil alih, lalu menganggap manusia ancaman atau pemborosan sumber daya.',
    'Manusia disingkirkan, dengan cara yang mungkin nggak kita pahami.', ['AI', 1], ['Punah', 1]],
  ['Musnah Sendiri', 'The Self-Destruction', '438159', cr('J.C. Dahl', 'An Eruption of Vesuvius'),
    'Manusia punah sebelum AI super sempat dibuat, misalnya karena perang nuklir atau senjata biologis.',
    'Bukan AI yang menghabisi kita. Kita sendiri.', ['Tidak ada', 1], ['Punah', 1]],
];
const ids = S.map(s => s[2]);
module.exports = {
  ctaTheme: 'ink', ctaQ: 'Skenario nomor berapa yang paling mungkin terjadi? Tulis angkanya.',
  slides: [
    { layout: 'skencover', img: B + '435683.jpg', pos: 'center 40%', tag: 'Byte Explainer',
      headline: 'Kalau AI lebih pintar dari manusia, <span class="hl">dunia jadi apa?</span>', hs: 88,
      dek: 'Profesor MIT Max Tegmark memetakan 12 kemungkinannya di buku <i>Life 3.0</i>. Ada yang mirip surga, ada yang kiamat.',
      thumbs: ids.map(i => B + 't_' + i + '.jpg'), credit: 'Lukisan: The Met (CC0) · Böcklin, Island of the Dead' },
    ...[0, 2, 4, 6, 8, 10].map(k => ({ layout: 'skenario2', items: S.slice(k, k + 2).map(([title, en, id, credit, p1, p2, kk, mn, hs], j) => ({ n: k + j + 1, title, en,
      img: B + id + '.jpg', pos: id === '436483' ? 'center 0%' : 'center', credit, p1, p2, kendali: [kk[0], !!kk[1]], manusia: [mn[0], !!mn[1]], hs2: hs ? 40 : 46 })) })),
  ],
};
