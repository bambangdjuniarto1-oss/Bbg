const V='bahan/vids/fam.mp4';
const nw=s=>`<span class="hl" style="white-space:nowrap">${s}</span>`;
module.exports={
  audio:true,
  hook:`24 kantong jenazah dari <span class="hl">pabrik permen di Cikande</span>`, hookSize:74,
  credit:'Video: ANTARA',
  footer:'Kawasan Industri Pancatama, Cikande, Serang · 22/11/2026',
  segments:[
    {file:V,s:4.5,d:3.5},
    {file:V,s:16.3,d:25.0},
    {file:V,s:74.6,d:13.0},
  ],
  captions:[
    {a:0,b:3.5,text:'Sabtu sore (21/11), pabrik PT Fonusa Agung Mulia <span class="hl">terbakar</span>',size:56},
    {a:3.5,b:6.1,text:'Pencarian korban dihentikan sementara Minggu malam',size:58},
    {a:6.1,b:13.4,text:`Sampai Minggu sore, ${nw('24 kantong jenazah')} dievakuasi ke RS Bhayangkara`,size:56},
    {a:13.4,b:20.9,text:'Lokasi masih didinginkan. Evakuasi malam hari terlalu berisiko',size:56},
    {a:20.9,b:28.5,text:`Bangunan ${nw('rawan runtuh')}, udara pengap, titik api masih terlihat`,size:56},
    {a:28.5,b:34.8,text:'Bupati Serang Ratu Rachmatuzakiyah meninjau lokasi',size:58},
    {a:34.8,b:41.5,text:'Pemkab siap bantu keluarga, <span class="hl">dari ambulans sampai peti jenazah</span>',size:54},
  ],
  endText:'DOAKAN PARA KORBAN<br>DAN KELUARGANYA', crf:39, bright:0.03,
};
