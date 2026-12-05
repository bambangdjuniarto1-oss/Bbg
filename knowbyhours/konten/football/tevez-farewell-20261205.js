// Tévez farewell (La Bombonera, Sun 20 Dec 2026): Messi in, Ronaldo out. English.
// Facts: ESPN (2 Dec, Tévez quote via Davoo Xeneize); Goal, ANI, Vanguard (squads released 3–4 Dec: Ronaldo not listed,
// Al Nassr play Saudi Super Cup semi-final same day). Transfermarkt's "CR7 and Messi on the same team" rumour is outdated.
const R = 'bahan/football/ronaldo/', T = 'bahan/football/tevez/', M = 'bahan/football/messi/';
module.exports = { theme: { base: 'news', deep: '#0a2554', mid: '#15408f', dark: '#04122b', tint: '#DFE7F8', pattern: 'rays' },
  slides: [
    { layout: 'split', credit: 'Photos: Bryan Berlin / Wikimedia Commons (CC BY-SA 4.0); video Instagram @spl_ x @433',
      left: { photo: M + 'messi.jpg', pos: 'center 15%', name: 'Lionel Messi', label: 'IN' },
      right: { photo: R + 'f_22.6.png', pos: '85% 12%', zoom: 1.7, name: 'Cristiano Ronaldo', label: 'OUT', out: true },
      kick: 'Carlos Tévez farewell · La Bombonera · 20 Dec', title: 'Messi’s in. <span class="hl" style="white-space:nowrap">Ronaldo’s out.</span>',
      sub: 'The dream team-up at Tévez’s farewell isn’t happening, for now.' },
    { layout: 'facts', kick: 'WHAT WE KNOW', title: 'The farewell, <span class="hl">explained</span>', items: [
      ['SUN 20 DEC', 'Boca Juniors legends vs Carlos Tévez’s Friends at La Bombonera'],
      ['MESSI', 'Confirmed for Tévez’s Friends, with Buffon, Rio Ferdinand and Agüero'],
      ['RONALDO', 'Not in the squad: Al Nassr play the Saudi Super Cup semi-final that day'],
      ['NEVER', 'Times Ronaldo has been to Argentina, according to Tévez']],
      src: 'Sources: ESPN, Goal, ANI, Vanguard' },
    { layout: 'quote', photo: T + 'tevez.jpg', pos: 'center 25%', credit: 'Photo: Agencia de Noticias ANDES / Wikimedia Commons (CC BY-SA 2.0)',
      quote: '“He tells me: ‘Carlos, I need to ask permission.’ <span class="hl">I’d love for him to come.</span>”',
      name: 'Carlos Tévez', role: 'Before the squads were announced (via Davoo Xeneize)', src: 'Source: ESPN' },
    { layout: 'ask', kick: 'SO', title: 'Messi and Ronaldo, <span class="hl">same team?</span>', body: 'Would you still want to see it, even in a farewell game?', options: ['100%', 'ONCE IS ENOUGH', 'NOT NEEDED'] },
  ] };
