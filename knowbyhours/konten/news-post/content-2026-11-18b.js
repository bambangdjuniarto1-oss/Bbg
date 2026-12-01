const D = '18 NOV 2026';
const PH = 'bahan/photos/';
module.exports = { posts: [
  // 1 — POLITIK · single foto
  { type: 'single', folder: '01_Single_Politik_Prabowo-APEC', slug: 'KBH_Prabowo-APEC', slides: [
    { layout: 'photoSingle', imgFile: PH + 'shenzhen.jpg', pos: 'center 40%', tag: 'POLITIK', date: D, hs: 84,
      headline: 'Prabowo di Shenzhen. <span class="hl">Ini agendanya di KTT APEC.</span>',
      points: [['18 NOV', 'Tiba di Shenzhen setelah rangkaian KTT ASEAN di Manila, lalu hadir di APEC CEO Summit.'],
               ['19 NOV', 'Pertemuan utama para pemimpin ekonomi APEC.'],
               ['DIBAWA RI', 'Ketahanan kawasan, ketahanan pangan dan energi, serta perdagangan yang inklusif.'],
               ['BILATERAL', 'Dijadwalkan bertemu Xi Jinping, salah satunya membahas CEPA Indonesia–China.']],
      src: 'Antara, IDX Channel, VOI', credit: 'Andreas Bunen / Wikimedia Commons (CC BY 3.0)' },
  ] },
  // 2 — EKONOMI · single grafis
  { type: 'single', folder: '02_Single_Ekonomi_Cabai-Rawit', slug: 'KBH_Cabai-Rawit', slides: [
    { layout: 'single', tag: 'EKONOMI', date: D, hs: 104, headline: 'Cabai rawit merah tembus <span class="hl">Rp100 ribu/kg.</span>',
      sub: 'Hampir dua kali harga acuan pemerintah, Rp57 ribu/kg.',
      points: ['Data harga pangan BI, 17 November: rata-rata Rp100.150/kg.', 'Ada pencatatan PIHPS di hari yang sama yang menyentuh Rp150 ribu/kg.', 'Salah satu pemicunya: pasokan yang tidak merata antardaerah.'],
      src: 'Medcom, Mediakompeten, Harian Jogja' },
  ] },
  // 3 — FENOMENA SOSIAL · carousel
  { type: 'carousel', folder: '03_Carousel_Sosial_Stop-the-Wedding', slides: [
    { layout: 'cover', tag: 'FENOMENA SOSIAL', date: D, deco: '!', headline: 'Lagi rame <span class="hl">“Stop the Wedding”.</span> Ini tren apa sih?' },
    { layout: 'text', kick: 'ASALNYA', title: 'Dari lagu <span class="hl">Ashe</span>', body: ['“Stop the Wedding!” dirilis 7 Agustus 2026 sebagai single utama album <b>The Girl of Your Dreams</b>.', 'Ashe menulis lagu ini dari pengalaman pernikahan pertamanya.'], src: 'Bustle, Yahoo Entertainment' },
    { layout: 'text', kick: 'ISINYA APA?', title: 'Cerita kenapa <span class="hl">nggak jadi</span>', body: ['Orang-orang membagikan foto atau video hubungan lama mereka, dengan lagu ini sebagai latar.', 'Alasannya macam-macam: diselingkuhi, tekanan emosional, sampai firasat yang nggak enak. Di Indonesia, banyak yang ikut membagikan tangkapan layar chat yang penuh red flag.'], src: 'Yahoo Lifestyle, Inquirer, informasi.com' },
    { layout: 'text', kick: 'KATA PAKAR', title: 'Masuk akal, <span class="hl">asal nggak kebablasan</span>', body: ['Pakar hukum keluarga Islam UMM, <b>Agus Supriadi</b>, menilai tren ini rasional karena menyorot risiko pernikahan yang rawan KDRT dan perselingkuhan.', 'Tapi ia mengingatkan, jangan sampai tren ini bikin orang kehilangan keinginan untuk menikah sama sekali.'], src: 'Malang Post, UMM' },
    { layout: 'text', dark: true, kick: 'JADI', title: 'Ini soal <span class="hl">berani berhenti</span>', body: ['Yang dirayakan di tren ini bukan batal nikahnya, tapi keberanian buat mundur sebelum terlambat.', 'Kamu pernah lihat red flag tapi tetap jalan terus?'] },
    { layout: 'cta' },
  ] },
  // 4 — BUDAYA · carousel
  { type: 'carousel', folder: '04_Carousel_Budaya_Sarung', slides: [
    { layout: 'cover', tag: 'BUDAYA', date: D, pattern: 'sarung', headline: 'Sarung bukan cuma <span class="hl">buat ke masjid</span> lagi.' },
    { layout: 'text', kick: 'YANG TERJADI', title: 'Sarong Street <span class="hl">Festival 2026</span>', body: ['Digelar 15 November di area Car Free Day Rasuna Said, Jakarta, dan dibuka Menteri Perindustrian Muhammad Sarmuji.', 'Sekitar <b>2.000 warga</b> datang pakai sarung. Banyak yang memadukannya dengan baju olahraga.'], src: 'Matrasnews, Warta Ekonomi' },
    { layout: 'text', kick: 'TARGETNYA', title: 'Anak muda jadi <span class="hl">pasar baru</span>', body: ['Pemerintah ingin sarung lepas dari citra pakaian ibadah dan jadi pakaian sehari-hari.', 'Pelaku industri didorong berinovasi di desain dan kualitas, supaya bisa bersaing sampai pasar global.'], src: 'Koran Jakarta, Industry.co.id' },
    { layout: 'number', kick: 'INDUSTRI FESYEN & KRIYA', num: '4,93%', body: ['Pertumbuhan sektor fesyen dan kriya sepanjang 2025, naik dari 2,43% di 2024.', 'Investasinya mencapai <b>Rp14,21 triliun</b> di kuartal I 2026.'], src: 'VOI, RRI (data Kemenperin)' },
    { layout: 'text', kick: 'IDE GAYA', title: 'Sarung buat <span class="hl">nongkrong</span>', body: ['<b>Bawahan:</b> sarung polos atau kotak-kotak, kaos putih, sneakers.', '<b>Outer:</b> lilit di pinggang di atas celana panjang.', '<b>Selempang:</b> sampirkan di bahu waktu cuaca dingin.', 'Kamu berani coba yang mana?'] },
    { layout: 'cta' },
  ] },
  // 5 — LIFESTYLE · video
  { type: 'video', folder: '05_Video_Lifestyle_Social-Fitness', slug: 'KBH_Video_Social-Fitness',
    cover: { tag: 'LIFESTYLE', date: D, deco: '44', headline: 'Olahraga sekarang <span class="hl">buat cari temen?</span>', swipe: false },
    scenes: [
      { t: 3.2, kick: 'LIFESTYLE', text: 'Olahraga sekarang <hl>buat cari temen.</hl>', ts: 112 },
      { t: 4.4, big: '44%', text: 'Gen Z olahraga khusus <hl>buat bersosialisasi.</hl>', ts: 84, small: 'Gen Z Fitness Pulse Report 2025, The Gym Group (Inggris).' },
      { t: 4, text: 'Lari, padel, mini soccer, <hl>yoga.</hl>', ts: 100, small: 'Olahraga yang lagi rame dipilih Gen Z di Indonesia.' },
      { t: 4.4, big: '1 DARI 5', bs: 190, text: 'Gen Z pernah <hl>cinlok</hl> di komunitas olahraga.', ts: 84, small: 'Data dikutip detikHealth.' },
      { t: 4, text: 'Namanya <hl>social fitness.</hl>', ts: 110, small: 'Keringat jadi alasan buat ketemu orang, bukan cuma buat badan.', src: 'The Gym Group, detikHealth, Strava' },
      { t: 3.6, kick: 'KAMU TIM MANA?', text: 'Lari pagi, padel, <hl>atau rebahan?</hl>', ts: 104 },
      { t: 3, end: true },
    ] },
  // 6 — ENTERTAINMENT · video
  { type: 'video', folder: '06_Video_Entertainment_Laut-Bercerita', slug: 'KBH_Video_Laut-Bercerita',
    cover: { tag: 'ENTERTAINMENT', date: D, deco: '1JT', headline: '<span class="hl">Laut Bercerita</span> tembus sejuta penonton.', swipe: false },
    scenes: [
      { t: 3.4, kick: 'ENTERTAINMENT', text: '<hl>Laut Bercerita</hl> tembus 1 juta penonton.', ts: 104 },
      { t: 4.2, big: '11 HARI', text: 'Sejak tayang <hl>29 Oktober 2026.</hl>', ts: 86, small: 'Data Cinepoint: 1.015.775 penonton di hari ke-11.' },
      { t: 4, big: '#20', text: 'Film Indonesia ke-20 yang <hl>tembus sejuta</hl> tahun ini.', ts: 84 },
      { t: 4.4, text: 'Diangkat dari novel <hl>Leila S. Chudori.</hl>', ts: 96, small: 'Disutradarai Yosep Anggi Noen, berlatar akhir masa Orde Baru.' },
      { t: 4.6, big: '± 55 JUTA', bs: 170, text: 'Penonton film Indonesia tahun ini. <hl>Tahun lalu ± 82 juta.</hl>', ts: 76, small: 'Jumlah penonton bioskop lokal sedang turun.', src: 'Kompas, Medcom, Bisnis.com' },
      { t: 3.6, kick: 'UDAH NONTON?', text: 'Tulis <hl>satu kata</hl> buat film ini.', ts: 108 },
      { t: 3, end: true },
    ] },
  // STORIES
  { type: 'story', folder: '07_Story', slides: [
    { layout: 'storyPost', imgFrom: '03_Carousel_Sosial_Stop-the-Wedding/IG-FB_1080x1350/slide-01.png', cta: 'CEK DI FEED' },
    { layout: 'storyQuiz', tag: 'POLLING', q: 'Kamu tim olahraga <span class="hl">bareng</span> atau <span class="hl">sendiri?</span>', hint: 'Jawab di polling, hasilnya kami share besok.' },
    { layout: 'storyPost', imgFrom: '04_Carousel_Budaya_Sarung/IG-FB_1080x1350/slide-01.png', cta: 'BACA SAMPAI HABIS' },
  ] },
] };
