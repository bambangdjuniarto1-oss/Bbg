// Reels: Ronaldo 988th career goal (Al Nassr 1-0 Al Qadsiah, 4 Dec 2026). Original video + original sound.
// Source: Instagram reel @spl_ x @433. The 433 "988/1000" counter (0–5.33s) removed with ffmpeg delogo:
// ffmpeg -i src.mp4 -vf "delogo=x=90:y=980:w=544:h=140:enable='lt(t,5.34)'" -c:v libx264 -crf 14 -c:a copy clean.mp4
module.exports = { tag: 'FOOTBALL', handle: '@knowbyhours.football',
  segments: [{ file: 'bahan/football/ronaldo/clean.mp4', s: 0, d: 23.9 }],
  credit: 'Video: Instagram @spl_ x @433',
  bubble: { kick: 'Al Nassr 1-0 Al Qadsiah', text: 'Goal <span class="hl">988.</span> Just 12 to go.', size: 76, until: 5, top: 1260, tail: 'up', tailX: 470 },
  endText: 'FOLLOW<br>FOR THE ROAD TO 1,000',
  crf: 39 };
