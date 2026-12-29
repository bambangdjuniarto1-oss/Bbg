// Byte Brief: robot badminton Yulong No. 1 vs Shi Yuqi (Nanjing, 19 Des 2026).
// Video sumber: bahan/robot-badminton/src.mp4 (kredit X/@BADMINTONR45199). Crop = area footage saja, tanpa desain/logo akun lain.
const CROP = '656:364:32:172';
module.exports = {
  segments: [{ file: 'bahan/robot-badminton/src.mp4', s: 0, d: 45.6, crop: CROP }],
  frame: { y: 640 },
  look: 'simple', wmTop: 150, credit: 'Video: X/@BADMINTONR45199',
  head: { kick: 'Byte Brief', text: 'Juara dunia badminton vs robot. Babak pertama: <span class="hl">4–21.</span>', size: 78, top: 240 },
  notes: [
    { t0: 0, t1: 11, kick: 'Siapa lawannya', text: 'Juara dunia asal China, Shi Yuqi, ditantang robot AI bernama Yulong No. 1.', top: 1300, minW: 920, size: 38 },
    { t0: 11, t1: 23, kick: 'Babak pertama', text: 'Pukulan Shi Yuqi banyak yang keluar. Robotnya balikin hampir semua bola: <span class="hl">4–21.</span>', top: 1300, minW: 920, size: 38 },
    { t0: 23, t1: 34, kick: 'Lalu', text: 'Shi Yuqi bangkit dan menang 21–13, lalu <span style="white-space:nowrap">23–21</span> lewat deuce. Skor akhir 2–1.', top: 1300, minW: 920, size: 38 },
    { t0: 34, t1: 45.6, kick: 'Tapi', text: 'Total poinnya robot lebih banyak: <span class="hl">55&nbsp;lawan&nbsp;48.</span>', top: 1300, minW: 920, size: 40 },
  ],
  endText: 'Robot bakal<br><span class="hl">menang penuh?</span>',
  crf: 32,
};
