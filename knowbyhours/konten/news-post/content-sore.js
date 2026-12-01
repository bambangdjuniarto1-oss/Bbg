const D='18 NOV 2026', PH='bahan/photos/';
module.exports = { posts: [
 { type:'carousel', folder:'01_Carousel_Ekonomi_BI-Rate-6persen', slides: [
   { layout:'cover', tag:'EKONOMI', date:D, headline:'x' },
   { layout:'text', kick:'YANG DIPUTUSKAN', title:'Naik 25 bps <span class="hl">jadi 6%</span>', body:['Diputuskan dalam Rapat Dewan Gubernur BI 17–18 November 2026 dan diumumkan Gubernur BI <b>Destry Damayanti</b>.','Ikut naik: Deposit Facility jadi 5,25% dan Lending Facility jadi 6,75%.'], src:'CNN Indonesia, Kompas' },
   { layout:'number', kick:'SEPANJANG 2026', num:'4,75% → 6%', ns:130, body:['BI sudah menaikkan bunga di Mei dan Juni (total 100 bps), lalu sekarang di November.','Padahal median survei Bloomberg terhadap 32 ekonom memperkirakan BI menahan di 5,75%.'], src:'CNN Indonesia, Bloomberg Technoz' },
   { layout:'text', kick:'KENAPA NAIK?', title:'Buat <span class="hl">nahan rupiah</span>', body:['Rupiah lagi di titik terlemahnya sepanjang sejarah, di atas Rp18.200 per dolar AS.','Kata BI, kenaikan ini juga langkah antisipasi supaya inflasi 2026–2027 tetap di sasaran 2,5 ± 1%.'], src:'CNN Indonesia, Infobank' },
   { layout:'text', dark:true, kick:'EFEKNYA KE KAMU', title:'Yang <span class="hl">biasanya</span> kerasa', body:['<b>Cicilan bunga mengambang</b> (KPR, kredit) bisa ikut naik setelah bank menyesuaikan.','<b>Kredit baru</b> seperti KPR dan kendaraan cenderung lebih mahal.','<b>Bunga deposito</b> berpotensi naik. Kabar baik buat yang nabung.','Dampaknya tidak langsung dan tergantung kebijakan tiap bank.'] },
   { layout:'cta' },
 ] },
 { type:'video', folder:'04_Video_Entertainment_IShowSpeed', slug:'KBH_Video_IShowSpeed',
   cover:{ tag:'ENTERTAINMENT', date:D, headline:'x', swipe:false },
   scenes:[
    { t:3.4, img:PH+'speed.jpg', credit:'Foto: Dok. IShowSpeed', kick:'BERITA LUCU', text:'IShowSpeed makin jago <hl>bahasa Indonesia.</hl>', ts:100 },
    { t:4.6, big:'3× JUARA', bs:180, text:'Pidato Streamer of the Year <hl>full bahasa Indonesia.</hl>', ts:80, small:'“Aku mulai dari nol. Cuma anak kecil dengan mimpi besar.”' },
    { t:4, text:'Nyapa Barack Obama: <hl>“apa kabar?”</hl>', ts:96, small:'Katanya, ia belajar bahasa Indonesia dari film.' },
    { t:4, text:'Teriak <hl>“santai!”</hl> pas mabar lawan Kvaratskhelia.', ts:92, small:'Pemain PSG itu sampai kebingungan.' },
    { t:5, kick:'SALAH KAPRAH', text:'Dia kira “minggir lu miskin” artinya <hl>“santai, bro”.</hl>', ts:84, small:'Padahal itu bahasa gaul buat nyuruh orang minggir sambil ngatain.', src:'CNN Indonesia, detikEdu, IDN Times' },
    { t:3.6, kick:'GILIRAN KAMU', text:'Kata apa lagi yang <hl>harus diajarin</hl> ke Speed?', ts:96 },
    { t:3, end:true },
   ] },
] };
