// TRANSFER RUMOUR — status: RUMOUR / TALKS / HERE WE GO / OFFICIAL. FICTIONAL data.
module.exports = { theme: 'transfer', teams: require('./_tim-contoh.js'),
 slides: [
  { layout: 'transfer', photo: null, credit: 'Photo: official club website', kick: 'TRANSFER RUMOUR', title: 'Saputra <span class="hl">to Banteng City?</span>',
    from: 'GAR', to: 'BTC', status: 'TALKS',
    details: [['POSITION', 'Striker'], ['AGE', '24'], ['FEE', '€45M'], ['CONTRACT', 'Until 2029']],
    note: 'The two clubs have reportedly met. No agreement yet.', src: 'Source: sample data (fictional)' },
  { layout: 'facts', kick: 'SAYS WHO?', title: 'How <span class="hl">reliable is it?</span>', items: [
    ['SOURCE A', 'Transfer journalist with a strong track record (tier 1)'],
    ['SOURCE B', 'Local media in the club’s city (tier 2)'],
    ['THE CLUB', 'No official statement yet']], src: 'Source: sample data (fictional)' },
  { layout: 'quote', photo: null, credit: 'Photo: screenshot of official club press conference', quote: 'He is our player. <span class="hl">I don’t want to sell him.</span>', name: 'Garuda FC head coach', role: 'Press conference, Friday (5 Dec)', src: 'Source: sample data (fictional)' },
  { layout: 'ask', kick: 'SO', title: 'Will it <span class="hl">happen?</span>', options: ['DONE DEAL', 'JUST A RUMOUR', 'WAIT FOR JANUARY'] },
 ] };
