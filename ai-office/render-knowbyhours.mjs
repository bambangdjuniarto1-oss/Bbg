// Alat render carousel KnowByHours untuk agent: config slide (JSON) -> PNG IG/FB 1080x1350 & TikTok 1080x1920,
// memakai mesin "Stabilo" di folder ../knowbyhours (dari sesi pembuat konten KnowByHours).
import fs from "node:fs/promises";
import path from "node:path";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const MESIN = path.resolve(here, "..", "knowbyhours", "stabilo", "feature.js");
const LAYOUT = ["cover", "story", "facts", "quotes", "note", "ask"];
const POLA = ["waves", "veins", "dots", "grid", "rays"];
const BINGKAI = ["arch", "drop", "circle", "leaf", "blob"];
const HEX = /^#[0-9a-fA-F]{6}$/;

export const PANDUAN_RENDER = `
Alat render_carousel (template Feature KnowByHours, identitas "Stabilo": kuning #FFE14D + hitam):
- Panggil render_carousel dengan "nama" (slug pendek, contoh "kasus-malang") dan "config_json" (JSON string).
- config: { "theme": {"deep","mid","dark","tint" (warna hex), "pattern": waves|veins|dots|grid|rays, "frame": arch|drop|circle|leaf|blob}, "slides": [...] }
  Warna latar mengikuti topik (contoh: kriminal/duka abu gelap #20232a/#3b404b/#0c0d10, tint #D6D9E0; alam hijau; politik biru tua). Kuning selalu jadi aksen.
- Layout slide (5–8 slide, slide CTA "Udah tahu?" ditambahkan otomatis):
  * cover  {layout,photo,pos,credit,kick,title,hs}   -> WAJIB photo (path di folder klien, contoh "bahan/foto.jpg")
  * story  {layout,photo,pos,credit,kick,title,body,src} -> WAJIB photo
  * facts  {layout,kick,title,items:[["LABEL","isi"],...],src}   (3–4 item)
  * quotes {layout,kick,title,items:[["“kutipan”","Nama, jabatan"],...],src}
  * note   {layout,kick,title,ts,big?,paras:["paragraf",...],src}  (big = angka besar opsional, contoh "15 tahun")
  * ask    {layout,kick,title,body,options:["Pilihan A","Pilihan B"]}
- kick = label kecil HURUF BESAR (tempat/waktu/konteks). title = judul pendek; sorot kata kunci dengan <span class="hl">...</span>.
- src = "Sumber: A, B". Kredit foto: "Foto: ...". Hanya tag <span class="hl">, <br>, <b>, <i> yang diizinkan.
- Kalau tidak ada foto di folder bahan/, JANGAN pakai cover/story: buka dengan layout note (pakai "big" untuk angka/fakta mencolok).
- Tersangka/pelaku pidana: tulis inisial. Hasil: output/carousel/<nama>/IG-FB_1080x1350 dan TikTok_1080x1920.`;

// Hanya izinkan tag teks sederhana di judul/isi; buang atribut berbahaya.
function bersihHtml(s) {
  return String(s ?? "")
    .replace(/<(?!\/?(span|br|b|i|em|strong)\b)[^>]*>/gi, "")
    .replace(/\son\w+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, "")
    .replace(/<span(?![^>]*class="hl")[^>]*>/gi, "<span>")
    .replace(/javascript:/gi, "")
    .slice(0, 1200);
}
const teks = (s, n = 400) => bersihHtml(s).slice(0, n);

export function validasiConfig(cfg, amankanPath, root) {
  if (!cfg || !Array.isArray(cfg.slides) || cfg.slides.length === 0) throw new Error("config.slides wajib berisi minimal 1 slide");
  if (cfg.slides.length > 12) throw new Error("maksimal 12 slide");
  const t = cfg.theme ?? {};
  const theme = {
    deep: HEX.test(t.deep) ? t.deep : "#20232a",
    mid: HEX.test(t.mid) ? t.mid : "#3b404b",
    dark: HEX.test(t.dark) ? t.dark : "#0c0d10",
    tint: HEX.test(t.tint) ? t.tint : "#D6D9E0",
    pattern: POLA.includes(t.pattern) ? t.pattern : "waves",
    frame: BINGKAI.includes(t.frame) ? t.frame : "arch",
  };
  const slides = cfg.slides.map((s, i) => {
    if (!LAYOUT.includes(s.layout)) throw new Error(`slide ${i + 1}: layout "${s.layout}" tidak dikenal (pilih: ${LAYOUT.join(", ")})`);
    const o = { layout: s.layout, kick: teks(s.kick, 80), title: teks(s.title, 300) };
    if (s.layout === "cover" || s.layout === "story") {
      if (!s.photo) throw new Error(`slide ${i + 1}: layout ${s.layout} wajib punya photo. Kalau tidak ada foto, pakai layout note.`);
      o.photo = amankanPath(root, s.photo);
      o.pos = /^[a-z0-9% ]{1,30}$/i.test(s.pos ?? "") ? s.pos : "center";
      o.credit = teks(s.credit, 120);
      if (s.hs) o.hs = Math.min(110, Math.max(50, Number(s.hs) || 86));
    }
    if (s.layout === "story") { o.body = teks(s.body, 600); o.src = teks(s.src, 160); }
    if (s.layout === "facts" || s.layout === "quotes") {
      if (!Array.isArray(s.items) || !s.items.length) throw new Error(`slide ${i + 1}: items wajib diisi`);
      o.items = s.items.slice(0, 5).map((it) => [teks(it?.[0], 220), teks(it?.[1], 220)]);
      o.src = teks(s.src, 160);
    }
    if (s.layout === "note") {
      o.paras = (Array.isArray(s.paras) ? s.paras : []).slice(0, 3).map((p) => teks(p, 500));
      if (s.big) o.big = teks(s.big, 24);
      if (s.ts) o.ts = Math.min(110, Math.max(50, Number(s.ts) || 82));
      if (s.src) o.src = teks(s.src, 160);
    }
    if (s.layout === "ask") {
      o.body = teks(s.body, 300);
      o.options = (Array.isArray(s.options) ? s.options : []).slice(0, 4).map((x) => teks(x, 40));
    }
    return o;
  });
  return { theme, slides, noCTA: Boolean(cfg.noCTA) };
}

export async function renderCarousel({ nama, configJson, root, amankanPath }) {
  const slug = String(nama ?? "carousel").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 40) || "carousel";
  let cfg;
  try {
    cfg = typeof configJson === "string" ? JSON.parse(configJson) : configJson;
  } catch (e) {
    throw new Error(`config_json bukan JSON yang valid: ${e.message}`);
  }
  const bersih = validasiConfig(cfg, amankanPath, root);
  for (const s of bersih.slides) {
    if (s.photo) await fs.access(s.photo).catch(() => { throw new Error(`foto tidak ditemukan: ${path.relative(root, s.photo)}. Cek daftar_file.`); });
  }
  const dir = path.join(root, "output", "carousel", slug);
  await fs.rm(dir, { recursive: true, force: true });
  await fs.mkdir(dir, { recursive: true });
  const fileConfig = path.join(dir, "config.cjs");
  await fs.writeFile(fileConfig, `module.exports = ${JSON.stringify(bersih, null, 1)};\n`, "utf8");

  await new Promise((resolve, reject) => {
    // modul playwright dipasang di ai-office/node_modules; beri tahu mesin render lewat NODE_PATH
    const env = { ...process.env, NODE_PATH: [path.join(here, "node_modules"), process.env.NODE_PATH].filter(Boolean).join(path.delimiter) };
    const p = spawn(process.execPath, [MESIN, fileConfig, dir], { cwd: path.dirname(MESIN), env, stdio: ["ignore", "pipe", "pipe"] });
    let log = "";
    p.stdout.on("data", (d) => (log += d));
    p.stderr.on("data", (d) => (log += d));
    const batas = setTimeout(() => { p.kill("SIGKILL"); reject(new Error("render terlalu lama (lebih dari 4 menit)")); }, 240_000);
    p.on("error", (e) => { clearTimeout(batas); reject(e); });
    p.on("exit", (code) => {
      clearTimeout(batas);
      if (code === 0) return resolve();
      if (/Cannot find module 'playwright'/.test(log)) return reject(new Error("Modul Playwright belum terpasang. Jalankan di folder ai-office: npm install"));
      if (/Executable doesn't exist|playwright install/i.test(log)) return reject(new Error("Browser untuk render belum terpasang. Jalankan di folder ai-office: npm run siapkan-render"));
      reject(new Error(`mesin render gagal: ${log.trim().split("\n").slice(-3).join(" | ").slice(0, 400)}`));
    });
  });

  const hasil = {};
  for (const sub of ["IG-FB_1080x1350", "TikTok_1080x1920"]) {
    const files = (await fs.readdir(path.join(dir, sub)).catch(() => [])).filter((f) => f.endsWith(".png")).sort();
    hasil[sub] = files.map((f) => path.relative(root, path.join(dir, sub, f)).split(path.sep).join("/"));
  }
  return { slug, dir: path.relative(root, dir).split(path.sep).join("/"), ...hasil };
}
