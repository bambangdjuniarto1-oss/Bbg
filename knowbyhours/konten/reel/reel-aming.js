const D='bahan/dl/ffi/';
const A={file:D+'ffi2.mp4',crop:'720:480:0:152',fit:1.2};
module.exports={
  audio:true,
  hook:'Menang Piala Citra, Aming <span class="hl">titip pesan soal badak</span>', hookSize:76,
  credit:'Video: YouTube Festival Film Indonesia',
  footer:'Malam Piala Citra FFI 2026 · Jumat 20/11/2026',
  segments:[
    {...A,s:0,d:14.6},{...A,s:24.9,d:5.3},{...A,s:30.8,d:6.2},
    {file:D+'ffi5.mp4',s:0,d:7.2,crop:'720:525:0:135',fit:1.2},
  ],
  tags:[
    {a:0,b:26.1,name:'Aming',role:'Pemeran Pendukung Pria Terbaik'},
    {a:26.1,b:33.3,name:'Meriam Bellina',role:'Pemeran Utama Perempuan Terbaik'},
  ],
  captions:[
    {a:0,b:4.6,text:'“Yang pasti, piala ini saya dedikasikan',size:56},
    {a:4.6,b:8.0,text:'buat mereka yang <span class="hl">terpinggirkan,</span>',size:60},
    {a:8.0,b:10.3,text:'buat mereka yang sering disalahpahami,',size:58},
    {a:10.3,b:14.6,text:'dan buat para <span class="hl">penghuni hutan yang terbakar.</span>',size:58},
    {a:14.6,b:19.9,text:'Untuk Indonesia yang lebih baik dan masa depan anak-anak kita.',size:54},
    {a:19.9,b:22.1,text:'Dan satu lagi...',size:64},
    {a:22.1,b:26.1,text:'<span class="hl">Jangan pindahin badak dari Ujung Kulon.”</span>',size:62},
    {a:26.1,b:28.4,text:'“Thank you so much. Salam damai.',size:58},
    {a:28.4,b:33.3,text:'Damai di hati, damai di bumi. <span class="hl">Indonesia sehat.”</span>',size:58},
  ],
  endText:'PIDATO SIAPA<br>YANG PALING NGENA?', crf:31,
};
