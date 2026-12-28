// Contoh Reels: ganti file ke video asli lo di bahan/. node engine/reel.js konten/contoh/reel.js hasil/reel.mp4
module.exports = {
  segments: [{ file: 'bahan/video.mp4', s: 0, d: 20 }],
  credit: 'Video: Byte Insight',
  bubble: { kick: 'Coba Langsung', text: 'Fitur ini <span class="hl">beneran</span> berguna?', until: 4, top: 1000, tail: 'up', tailX: 420 },
  crf: 32,
};
// Gaya kotak caption sepanjang video:
// look:'simple', bubble:{style:'box', until:'all', kick:'Byte Brief', text:'…', minW:800, top:1080}, endText:null
