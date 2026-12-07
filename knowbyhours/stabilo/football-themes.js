// Preset warna latar per kompetisi/topik untuk knowbyhours.football.
// Kuning #FFE14D tetap aksen brand; warna latar yang mengikuti topik.
// Pakai di config: theme:'ucl'  atau  theme:{...preset, pattern:'dots'} untuk override.
module.exports = {
  news:     { deep: '#1d2026', mid: '#343a45', dark: '#0b0c0f', tint: '#D9DDE5', pattern: 'grid',  frame: 'arch' },   // News Football umum
  hasil:    { deep: '#0f2a1c', mid: '#1c4a32', dark: '#06140d', tint: '#DDF0E4', pattern: 'pitch', frame: 'arch' },   // Skor akhir (hijau lapangan)
  transfer: { deep: '#2a1240', mid: '#4a2270', dark: '#14081f', tint: '#EBE0F6', pattern: 'rays',  frame: 'arch' },   // Rumor/resmi transfer
  ucl:      { deep: '#0b1640', mid: '#1a2c78', dark: '#050a22', tint: '#DFE5FA', pattern: 'stars', frame: 'arch' },   // Liga Champions
  uel:      { deep: '#3a1a05', mid: '#7a3a0a', dark: '#1a0b02', tint: '#F8E6D6', pattern: 'rays',  frame: 'arch' },   // Liga Europa (oranye gelap)
  uecl:     { deep: '#0a3324', mid: '#11604a', dark: '#041910', tint: '#D8F3E8', pattern: 'grid',  frame: 'arch' },   // Conference League
  afc:      { deep: '#06303a', mid: '#0d5a6b', dark: '#02171c', tint: '#D6EEF2', pattern: 'waves', frame: 'arch' },   // AFC (Champions League Elite/Two, Piala Asia)
  epl:      { deep: '#2b0a3d', mid: '#4d1670', dark: '#14041d', tint: '#EEDDF7', pattern: 'grid',  frame: 'arch' },   // Premier League
  laliga:   { deep: '#3d0a12', mid: '#741523', dark: '#1c0408', tint: '#F7DDE1', pattern: 'grid',  frame: 'arch' },   // La Liga
  seriea:   { deep: '#062544', mid: '#0d457a', dark: '#021221', tint: '#D9E8F7', pattern: 'grid',  frame: 'arch' },   // Serie A
  bundes:   { deep: '#3a0606', mid: '#6e0d0d', dark: '#1a0202', tint: '#F6DADA', pattern: 'grid',  frame: 'arch' },   // Bundesliga
  ligue1:   { deep: '#0e1a2b', mid: '#22344f', dark: '#060b13', tint: '#DCE3EE', pattern: 'grid',  frame: 'arch' },   // Ligue 1
  priden:   { deep: '#123C8C', mid: '#1D55B8', dark: '#08204F', tint: '#DCE6FA', pattern: 'priden', frame: 'arch' },   // Priden Blue (Persib)
  indo:     { deep: '#3b0a0a', mid: '#7a1414', dark: '#1a0303', tint: '#F8DCDC', pattern: 'pitch', frame: 'arch' },   // Timnas / liga Indonesia
};
