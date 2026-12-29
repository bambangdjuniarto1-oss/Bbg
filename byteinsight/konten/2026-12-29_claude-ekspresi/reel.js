// Tools AI: Claude + Blender MCP + ElevenCreative MCP ngarahin ekspresi wajah video AI (Seedance).
// Sumber video: ElevenLabs (bahan/v2/src.mp4). Crop = area 2 panel saja, judul bawaan ElevenLabs dibuang.
const box = (t0, t1, kick, text, size = 37) => ({ t0, t1, kick, text, top: 250, minW: 960, size });
module.exports = {
  segments: [{ file: 'bahan/v2/src.mp4', s: 0, d: 30.9, crop: '614:784:52:318' }],
  frame: { y: 585, w: 860 },
  look: 'simple', wmTop: 150, credit: 'Video: ElevenLabs',
  notes: [
    box(0, 7, 'Coba lihat', 'Ekspresi wajah di video AI ini diarahin Claude, <span class="hl">titik demi titik.</span>', 42),
    box(7, 15, 'Caranya', 'Claude bikin wajah 3D di Blender lewat Blender MCP, lalu ngatur ekspresinya di situ.'),
    box(15, 23.5, 'Lalu', 'Video rig itu dikasih ke Claude. Dia nulis prompt Seedance per detik, lalu videonya dibuat lewat ElevenCreative MCP.'),
    box(23.5, 30.9, 'Kenapa penting', 'Ekspresi bisa diatur presisi, nggak cuma <span class="hl" style="white-space:nowrap">untung-untungan</span> <span class="hl">prompt.</span>'),
  ],
  endText: 'Bakal kamu<br><span class="hl">coba?</span>',
  crf: 32,
};
