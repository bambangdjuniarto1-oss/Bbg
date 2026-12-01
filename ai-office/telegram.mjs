// Integrasi Telegram, diatur dari Pengaturan > Telegram. Dari grup/chat Telegram kamu bisa:
// - kirim brief/topik (teks biasa, atau "Nama Klien: isi brief")
// - menerima laporan tim + album slide + caption, lalu menekan ✅ Setuju / ✏️ Revisi / ❌ Batal
// - membalas pesan hasil untuk minta revisi
// - mengirim foto sebagai bahan (disimpan ke folder bahan/ klien)
// - perintah: /status /batal /tim /bantuan
// Hanya chat dengan ID yang ditentukan yang dilayani, supaya orang lain tidak bisa memerintah tim kamu.
import fs from "node:fs/promises";
import path from "node:path";
import { ambil } from "./settings.mjs";
import { CLIENTS_DIR, slugify, batalkan, sedangSibuk, sedangMenunggu } from "./orchestrator.mjs";

// Alamat API Telegram (bisa diganti untuk pengujian lewat variabel TELEGRAM_API_BASE)
const BASE = process.env.TELEGRAM_API_BASE || "https://api.telegram.org";
let generasi = 0;
let pasang = false;
let ctxApp = null; // { terimaBrief, bus, ambilStatus }

// ---------- helper API ----------
const t = () => ambil().telegram;
const api = (method, body, token = t().token) =>
  fetch(`${BASE}/bot${token}/${method}`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(body),
  }).then((r) => r.json());

async function apiForm(method, form, token = t().token) {
  const r = await fetch(`${BASE}/bot${token}/${method}`, { method: "POST", body: form });
  return r.json();
}

const kirim = (text, extra = {}) =>
  api("sendMessage", { chat_id: t().chatId, text: String(text).slice(0, 4000), ...extra }).catch((e) => {
    console.error("[telegram] gagal kirim:", e.message);
    return {};
  });

async function kirimPanjang(text) {
  const s = String(text);
  for (let i = 0; i < s.length; i += 3900) await kirim(s.slice(i, i + 3900));
}

export async function tesTelegram({ token, chatId }) {
  const me = await api("getMe", {}, token);
  if (!me.ok) throw new Error(`Token ditolak Telegram: ${me.description ?? "tidak valid"}`);
  const res = await api("sendMessage", { chat_id: chatId, text: "✅ Kantor Virtual AI tersambung ke chat ini. Ketik /bantuan untuk melihat cara pakai." }, token);
  if (!res.ok) throw new Error(`Bot @${me.result.username} tidak bisa mengirim ke chat ${chatId}: ${res.description}`);
  return `Bot @${me.result.username} tersambung`;
}

// ---------- state pekerjaan ----------
let job = null; // { slug, klienNama, render }
const pesanHasil = new Map(); // message_id -> { slug, klienNama } (untuk balasan revisi)
const ingat = (id, data) => {
  if (!id) return;
  pesanHasil.set(id, data);
  if (pesanHasil.size > 200) pesanHasil.delete(pesanHasil.keys().next().value);
};

const BANTUAN = `🤖 Cara pakai Kantor Virtual AI:
• Kirim topik/brief sebagai pesan biasa. Contoh:
  Kasus siswi SMA Malang, fokus perkembangan terbaru
  (atau "Nama Klien: isi brief" untuk klien lain)
• Kirim foto dengan keterangan, misalnya "pakai buat cover". Foto disimpan sebagai bahan.
• Setelah hasil masuk: tekan ✅ Setuju, ✏️ Revisi, atau ❌ Batal. Bisa juga langsung membalas pesan hasil dengan catatan revisi.
• /status: lihat siapa yang sedang bekerja
• /batal: hentikan pekerjaan yang sedang berjalan
• /tim: daftar anggota tim`;

function namaAgent(id) {
  const tim = ambil().tim;
  const a = [tim.orchestrator, ...tim.anggota].find((x) => x.id === id);
  return a ? `${a.nama} · ${a.jabatan}` : id;
}

// ---------- hasil: album slide + caption + tombol ----------
async function kirimHasil(ev) {
  const j = job;
  if (!j || j.slug !== ev.klien) return;
  const root = path.join(CLIENTS_DIR, j.slug);
  if (j.render?.ig?.length) {
    const fotos = j.render.ig.slice(0, 10);
    const form = new FormData();
    form.append("chat_id", t().chatId);
    form.append("media", JSON.stringify(fotos.map((_, i) => ({
      type: "photo",
      media: `attach://f${i}`,
      ...(i === 0 ? { caption: `🖼 ${j.klienNama} · ${fotos.length} slide IG/FB (versi TikTok ikut tersimpan)` } : {}),
    }))));
    for (const [i, rel] of fotos.entries()) {
      const buf = await fs.readFile(path.join(root, rel));
      form.append(`f${i}`, new Blob([buf], { type: "image/png" }), path.basename(rel));
    }
    const r = await apiForm("sendMediaGroup", form).catch((e) => ({ ok: false, description: e.message }));
    if (!r.ok) await kirim(`⚠️ Gagal mengirim album slide: ${r.description ?? "tidak diketahui"}`);
    else for (const m of r.result ?? []) ingat(m.message_id, j);
  }
  const caption = await fs.readFile(path.join(root, "output", "caption.md"), "utf8").catch(() => "");
  if (caption) await kirimPanjang(`📝 CAPTION & JADWAL\n\n${caption}`);
  const r = await kirim(`Hasil untuk ${j.klienNama} siap. Mau diapakan?`, {
    reply_markup: {
      inline_keyboard: [[
        { text: "✅ Setuju", callback_data: `ok:${j.slug}` },
        { text: "✏️ Revisi", callback_data: `rev:${j.slug}` },
        { text: "❌ Batal", callback_data: `x:${j.slug}` },
      ]],
    },
  });
  ingat(r.result?.message_id, j);
}

// Salin hasil ke folder arsip (misalnya folder Google Drive di laptop) dengan struktur tanggal/nomor judul.
async function arsipkan(slug, klienNama) {
  const tujuanInduk = t().arsipFolder;
  const root = path.join(CLIENTS_DIR, slug);
  if (!tujuanInduk) return { ok: false, alasan: "Folder arsip belum diisi" };
  const tgl = new Date().toLocaleDateString("sv-SE", { timeZone: "Asia/Jakarta" }); // YYYY-MM-DD
  const folderTgl = path.join(tujuanInduk, tgl);
  await fs.mkdir(folderTgl, { recursive: true });
  const ada = (await fs.readdir(folderTgl).catch(() => [])).filter((n) => /^\d{2} /.test(n)).length;
  const tujuan = path.join(folderTgl, `${String(ada + 1).padStart(2, "0")} Carousel – ${klienNama}`.replace(/[\\/:*?"<>|]/g, "-"));
  await fs.mkdir(tujuan, { recursive: true });
  let n = 0;
  const carouselDir = path.join(root, "output", "carousel");
  for (const c of await fs.readdir(carouselDir).catch(() => [])) {
    for (const [sub, awalan] of [["IG-FB_1080x1350", "IG-FB"], ["TikTok_1080x1920", "TikTok"]]) {
      for (const f of (await fs.readdir(path.join(carouselDir, c, sub)).catch(() => [])).filter((x) => x.endsWith(".png"))) {
        await fs.copyFile(path.join(carouselDir, c, sub, f), path.join(tujuan, `${awalan}_${f}`));
        n++;
      }
    }
  }
  for (const [asal, nama] of [["caption.md", "00 CAPTION & JADWAL.md"], ["naskah.md", "naskah.md"], ["cek-fakta.md", "cek-fakta.md"], ["riset.md", "riset.md"]]) {
    await fs.copyFile(path.join(root, "output", asal), path.join(tujuan, nama)).then(() => n++).catch(() => {});
  }
  return { ok: true, tujuan, n };
}

// ---------- pesan masuk ----------
async function tanganiPesan(m) {
  const teks = (m.text ?? m.caption ?? "").trim();

  // foto bahan
  const foto = m.photo?.at(-1) ?? (m.document?.mime_type?.startsWith("image/") ? m.document : null);
  if (foto) return simpanFoto(m, foto, teks);
  if (!teks) return;

  // perintah
  const cmd = teks.match(/^\/(\w+)(@\w+)?\s*(.*)$/s);
  if (cmd && !["brief"].includes(cmd[1].toLowerCase())) {
    const c = cmd[1].toLowerCase();
    if (c === "start" || c === "bantuan" || c === "help") return kirim(BANTUAN);
    if (c === "batal") return kirim(batalkan() ? "⛔ Oke, tim dihentikan setelah langkah yang sedang berjalan." : "Tidak ada pekerjaan yang sedang berjalan.");
    if (c === "status") {
      const st = ctxApp.ambilStatus();
      const aktif = Object.entries(st).filter(([, s]) => s.status !== "idle");
      return kirim(aktif.length
        ? `⏳ Sedang bekerja:\n${aktif.map(([id, s]) => `• ${namaAgent(id)}: ${s.aktivitas || "bekerja"}`).join("\n")}`
        : "😴 Semua anggota tim sedang santai. Kirim topik untuk mulai.");
    }
    if (c === "tim") {
      const tim = ambil().tim;
      return kirim(`👥 Tim:\n• ${tim.orchestrator.nama} · ${tim.orchestrator.jabatan} (bos)\n${tim.anggota.map((a) => `• ${a.nama} · ${a.jabatan}`).join("\n")}`);
    }
    return kirim("Perintah tidak dikenal. Ketik /bantuan.");
  }
  const isiBrief = teks.replace(/^\/brief(@\w+)?\s*/i, "");

  // revisi: membalas pesan hasil / pesan permintaan revisi
  const dibalas = m.reply_to_message?.message_id && pesanHasil.get(m.reply_to_message.message_id);
  if (dibalas?.jawab) {
    try {
      await ctxApp.terimaBrief({ klien: dibalas.klienNama, brief: isiBrief });
      return kirim("👍 Jawaban diterima, tim lanjut bekerja.");
    } catch (err) {
      return kirim(`⚠️ ${err.message}`);
    }
  }
  if (dibalas) {
    try {
      await ctxApp.terimaBrief({
        klien: dibalas.klienNama,
        brief: `REVISI dari CEO: ${isiBrief}\n\nPekerjaan sebelumnya ada di folder klien (output/riset.md, output/naskah.md, output/caption.md, output/carousel/). Perbaiki sesuai catatan, render ulang bila slide berubah, lalu laporkan apa saja yang diubah.`,
      });
      return kirim("✏️ Catatan revisi diterima, tim mulai memperbaiki.");
    } catch (err) {
      return kirim(`⚠️ ${err.message}`);
    }
  }

  // brief baru: "Nama Klien: isi" atau langsung topik (klien bawaan)
  const i = isiBrief.indexOf(":");
  const awalan = i > 0 ? isiBrief.slice(0, i).trim() : "";
  const pakaiAwalan = awalan && awalan.length <= 40 && !/^(topik|brief|tema|judul|isu|berita)$/i.test(awalan);
  const klien = pakaiAwalan ? awalan : sedangMenunggu()?.klien || t().klienDefault || "KnowByHours";
  const brief = pakaiAwalan ? isiBrief.slice(i + 1).trim() : isiBrief;
  try {
    await ctxApp.terimaBrief({ klien, brief });
  } catch (err) {
    kirim(`⚠️ ${err.message}`);
  }
}

async function simpanFoto(m, foto, keterangan) {
  try {
    const info = await api("getFile", { file_id: foto.file_id });
    if (!info.ok) throw new Error(info.description);
    const res = await fetch(`${BASE}/file/bot${t().token}/${info.result.file_path}`);
    if (!res.ok) throw new Error(`unduh gagal (HTTP ${res.status})`);
    const buf = Buffer.from(await res.arrayBuffer());
    const klienNama = job?.klienNama || t().klienDefault || "KnowByHours";
    const slug = slugify(klienNama);
    const dir = path.join(CLIENTS_DIR, slug, "bahan");
    await fs.mkdir(dir, { recursive: true });
    const stamp = new Date().toISOString().replace(/[-:T]/g, "").slice(0, 14);
    const ext = path.extname(info.result.file_path) || ".jpg";
    const nama = `tg-${stamp}${ext}`;
    await fs.writeFile(path.join(dir, nama), buf);
    if (keterangan) await fs.writeFile(path.join(dir, nama.replace(/\.\w+$/, ".txt")), keterangan, "utf8");
    kirim(`📷 Foto disimpan sebagai bahan/${nama} untuk ${klienNama}.${keterangan ? ` Keterangan: "${keterangan}"` : ""}\nTim akan memakainya di brief berikutnya.`);
  } catch (err) {
    kirim(`⚠️ Gagal menyimpan foto: ${err.message}`);
  }
}

async function tanganiTombol(q) {
  if (String(q.message?.chat?.id) !== String(t().chatId)) return;
  const [aksi, slug] = String(q.data ?? "").split(":");
  const data = pesanHasil.get(q.message.message_id) ?? { slug, klienNama: job?.slug === slug ? job.klienNama : slug };
  await api("answerCallbackQuery", { callback_query_id: q.id }).catch(() => {});
  const tandai = (label) =>
    api("editMessageText", { chat_id: t().chatId, message_id: q.message.message_id, text: `${q.message.text}\n\n${label}` }).catch(() => {});

  if (aksi === "ok") {
    const a = await arsipkan(data.slug, data.klienNama).catch((e) => ({ ok: false, alasan: e.message }));
    await tandai(a.ok ? `✅ Disetujui · ${a.n} file disalin ke ${a.tujuan}` : `✅ Disetujui · file ada di laptop: clients/${data.slug}/output/`);
    if (!a.ok && a.alasan === "Folder arsip belum diisi") kirim("💡 Isi \"Folder arsip\" di Pengaturan → Telegram (misalnya folder Google Drive di laptop) supaya hasil yang disetujui otomatis tersalin ke Drive.");
    else if (!a.ok) kirim(`⚠️ Gagal menyalin ke arsip: ${a.alasan}`);
  } else if (aksi === "rev") {
    await tandai("✏️ Minta revisi");
    const r = await kirim(`✏️ Tulis catatan revisi untuk ${data.klienNama} dengan MEMBALAS pesan ini.`, { reply_markup: { force_reply: true } });
    ingat(r.result?.message_id, data);
  } else if (aksi === "x") {
    await tandai("❌ Dibatalkan, tidak dipakai");
  }
}

// ---------- pasang & polling ----------
// Panggil saat aplikasi mulai dan setiap kali pengaturan Telegram disimpan.
export function aturTelegram({ terimaBrief, bus, ambilStatus }) {
  ctxApp = { terimaBrief, bus, ambilStatus: ambilStatus ?? (() => ({})) };
  const gen = ++generasi; // menghentikan loop polling lama
  const { aktif, token, chatId } = t();

  if (!pasang) {
    pasang = true;
    bus.on("event", (ev) => {
      const s = t();
      if (!s.aktif || !s.token || !s.chatId) return;
      if (ev.type === "brief") job = { slug: ev.slug, klienNama: ev.klien, render: null };
      if (ev.type === "render" && job && ev.klien === job.slug) job.render = ev;
      if (ev.type === "chat") kirim(`[${namaAgent(ev.from)}]\n${ev.text}`);
      if (ev.type === "pertanyaan") {
        kirim(`❓ ${ev.dari} menunggu jawabanmu. Balas pesan ini (atau kirim pesan biasa) untuk menjawab, lalu tim langsung lanjut bekerja.`, { reply_markup: { force_reply: true } })
          .then((r) => ingat(r.result?.message_id, { slug: ev.klien, klienNama: ev.klienNama, jawab: true }));
      }
      if (ev.type === "selesai" && !ev.error && !ev.bertanya) kirimHasil(ev).catch((e) => console.error("[telegram] kirim hasil:", e.message));
    });
  }

  if (!aktif || !token || !chatId) {
    console.log("   Telegram: nonaktif (atur di Pengaturan > Telegram)");
    return;
  }
  console.log("   Telegram: aktif");
  api("setMyCommands", {
    commands: [
      { command: "status", description: "Siapa yang sedang bekerja" },
      { command: "batal", description: "Hentikan pekerjaan yang berjalan" },
      { command: "tim", description: "Daftar anggota tim" },
      { command: "bantuan", description: "Cara pakai" },
    ],
  }).catch(() => {});

  let offset = 0;
  const poll = async () => {
    if (gen !== generasi) return;
    try {
      const res = await api("getUpdates", { offset, timeout: 25, allowed_updates: ["message", "callback_query"] });
      if (gen !== generasi) return;
      for (const u of res.result ?? []) {
        offset = u.update_id + 1;
        if (u.callback_query) await tanganiTombol(u.callback_query);
        else if (u.message && String(u.message.chat.id) === String(chatId)) await tanganiPesan(u.message);
      }
    } catch (err) {
      console.error("[telegram]", err.message);
      await new Promise((r) => setTimeout(r, 5000));
    }
    setImmediate(poll);
  };
  poll();
}

export const telegramSibuk = () => sedangSibuk();
