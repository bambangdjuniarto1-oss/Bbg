// REELS football (video asli + suara asli). JANGAN pakai cuplikan siaran TV.
// Sumber aman: video akun resmi klub/liga (dengan kredit), konferensi pers, sesi latihan, perkenalan pemain.
// node stabilo/reel-full.js konten/football/reel-highlight-contoh.js hasil/reel-football.mp4
module.exports = { tag: 'FOOTBALL', handle: '@knowbyhours.football',
  segments: [{ file: 'bahan/football/video-resmi-klub.mp4', s: 0, d: 30 }],
  credit: 'Video: Instagram @officialclubaccount',
  bubble: { kick: 'Post-match press conference', text: 'Coach: <span class="hl">“Second half, different team.”</span>', size: 74, until: 5, top: 1030, tail: 'up', tailX: 440 },
  endText: 'FOLLOW<br>SO YOU NEVER MISS A THING',
  crf: 34 };
