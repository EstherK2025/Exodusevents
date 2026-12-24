// Compteur de visites (POST /api/visite) appelé par /assets/visite.js.
// Enregistre seulement : la page, la source (réseau ou site d'origine), le pays
// (fourni par Vercel), le type d'appareil. Pas de témoin, pas d'adresse IP.
import { lireCorps, texte } from "./_mail.js";
import { dbActive, compterVisite } from "./_db.js";

const ROBOT = /bot|crawl|spider|slurp|preview|facebookexternalhit|whatsapp\/|headless|lighthouse|vercel/i;
const RESEAUX = [
  ["instagram", /instagram/], ["facebook", /facebook|fb\.|messenger/], ["tiktok", /tiktok/],
  ["snapchat", /snapchat/], ["whatsapp", /whatsapp|wa\.me/], ["linkedin", /linkedin|lnkd/],
  ["google", /google\./], ["bing", /bing\./], ["youtube", /youtube|youtu\.be/],
];

function source(src, ref) {
  const s = texte(src, 30).toLowerCase().replace(/[^a-z0-9_-]/g, "");
  if (s) return s;
  let hote = "";
  try { hote = new URL(texte(ref, 300)).hostname.replace(/^www\./, ""); } catch { return "direct"; }
  if (!hote || /exoduseagency\.ca$|vercel\.app$|localhost/.test(hote)) return "direct";
  for (const [nom, re] of RESEAUX) if (re.test(hote)) return nom;
  return hote.slice(0, 60);
}

export default async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") return res.status(405).end();
  const ua = String(req.headers["user-agent"] || "");
  const b = lireCorps(req);
  if (!dbActive || !b || ROBOT.test(ua)) return res.status(204).end();
  let page = texte(b.p, 80).split(/[?#]/)[0].replace(/\.html$/, "") || "/";
  if (!page.startsWith("/") || /^\/(admin|api)/.test(page)) return res.status(204).end();
  if (page.length > 1) page = page.replace(/\/$/, "");
  try {
    await compterVisite({
      page,
      source: source(b.s, b.r),
      pays: texte(req.headers["x-vercel-ip-country"], 2).toUpperCase() || "??",
      appareil: /ipad|tablet/i.test(ua) ? "tablette" : /mobi|android|iphone/i.test(ua) ? "mobile" : "ordinateur",
      nouvelle: b.n === 1,
    });
  } catch (e) {
    console.error("Compteur de visites :", e.message);
  }
  return res.status(204).end();
}
