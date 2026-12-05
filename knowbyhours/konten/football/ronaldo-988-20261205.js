// Ronaldo 988th career goal — Al Nassr 1-0 Al Qadsiah, Saudi Pro League, Fri 4 Dec 2026 (Alawwal Park, Riyadh).
// Facts: ESPN/PA, World Soccer Talk, Bolavip, Nacionale. Header from João Félix corner just after the hour; 10th league goal of the season.
// Image: frame from Instagram reel @433 x @spl_ (Saudi Pro League) at 22.6s, unedited.
const P = 'bahan/football/ronaldo/';
module.exports = { theme: { base: 'news', deep: '#0d1f4a', mid: '#1b3a85', dark: '#060f26', tint: '#DFE6F8', pattern: 'dots' },
  slides: [
    { layout: 'coverFull', photo: P + 'f_22.6.png', pos: 'center 22%', noSwipe: true,
      credit: 'Video: Instagram @spl_ x @433',
      kick: 'Al Nassr 1-0 Al Qadsiah · Saudi Pro League', title: 'Goal 988. <span class="hl" style="white-space:nowrap">Just 12 to go.</span>',
      sub: 'A header from a João Félix corner, and Ronaldo is one step closer to 1,000 career goals at 41.',
      meter: { value: 988, max: 1000, label: 'Career goals', ticks: 10 } },
  ], noCTA: true };
