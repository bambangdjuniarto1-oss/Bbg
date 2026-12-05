// NEWS FOOTBALL — general news (sackings, injuries, bans, etc). FICTIONAL data.
module.exports = { theme: 'news', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'coverFull', photo: null, credit: 'Photo: official club website', chip: 'BREAKING', kick: 'SAMPLE LEAGUE · MATCHWEEK 15', title: 'Five games without a win, <span class="hl">the manager is out</span>' },
  { layout: 'facts', kick: 'WHAT WE KNOW', title: 'Why was <span class="hl">he sacked?</span>', items: [
    ['5 GAMES', 'Without a win, including back-to-back home defeats'],
    ['14TH', 'Down from 6th at the start of the season'],
    ['18 MONTHS', 'His time in charge since being appointed last season'],
    ['INTERIM', 'The assistant coach takes over until a successor is named']], src: 'Source: sample data (fictional)' },
  { layout: 'note', kick: 'STILL UNCLEAR', title: 'Who <span class="hl">replaces him?</span>', paras: ['The club has not named anyone yet. Only list candidates confirmed by at least two reliable outlets.', 'If it is still a rumour, say so clearly.'], src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Right <span class="hl">call?</span>', body: 'Sack him now, or should he have been given until the end of the season?', options: ['RIGHT CALL', 'TOO SOON', 'TOO LATE'] },
 ] };
