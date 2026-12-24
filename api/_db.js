// Base de données Neon (Postgres) — enregistre les demandes de devis et
// les candidatures partenaires. Fichier préfixé « _ » : pas une route.
//
// Connexion : DATABASE_URL (ou POSTGRES_URL), fournie par Neon / l'intégration
// Vercel. Sans connexion, le site fonctionne quand même (courriel seulement).
// Les tables sont créées automatiquement au premier enregistrement.
import pg from "pg";

const url = process.env.DATABASE_URL || process.env.POSTGRES_URL || "";
export const dbActive = Boolean(url);

let pool;
let pret;

function db() {
  if (!pool) pool = new pg.Pool({ connectionString: url, max: 3, idleTimeoutMillis: 10_000 });
  return pool;
}

const SCHEMA = `
CREATE TABLE IF NOT EXISTS demandes_devis (
  id             SERIAL PRIMARY KEY,
  cree_le        TIMESTAMPTZ NOT NULL DEFAULT now(),
  statut         TEXT NOT NULL DEFAULT 'nouveau',
  type           TEXT,
  services       TEXT,
  date_evenement TEXT,
  lieu           TEXT,
  invites        TEXT,
  budget         TEXT,
  nom            TEXT,
  courriel       TEXT,
  telephone      TEXT,
  contact        TEXT,
  message        TEXT
);
CREATE TABLE IF NOT EXISTS partenaires (
  id         SERIAL PRIMARY KEY,
  cree_le    TIMESTAMPTZ NOT NULL DEFAULT now(),
  statut     TEXT NOT NULL DEFAULT 'nouveau',
  entreprise TEXT,
  nom        TEXT,
  domaine    TEXT,
  ville      TEXT,
  courriel   TEXT,
  telephone  TEXT,
  lien       TEXT,
  message    TEXT
);
CREATE TABLE IF NOT EXISTS avis (
  id           SERIAL PRIMARY KEY,
  cree_le      TIMESTAMPTZ NOT NULL DEFAULT now(),
  statut       TEXT NOT NULL DEFAULT 'nouveau',
  nom          TEXT,
  organisation TEXT,
  note         INTEGER,
  message      TEXT,
  courriel     TEXT,
  langue       TEXT
);
CREATE TABLE IF NOT EXISTS visites (
  jour     DATE NOT NULL,
  page     TEXT NOT NULL,
  source   TEXT NOT NULL,
  pays     TEXT NOT NULL,
  appareil TEXT NOT NULL,
  visites  INTEGER NOT NULL DEFAULT 0,
  vues     INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (jour, page, source, pays, appareil)
);`;

export const TABLES = {
  devis: { nom: "demandes_devis", colonnes: ["type", "services", "date_evenement", "lieu", "invites", "budget", "nom", "courriel", "telephone", "contact", "message"] },
  partenaires: { nom: "partenaires", colonnes: ["entreprise", "nom", "domaine", "ville", "courriel", "telephone", "lien", "message"] },
  avis: { nom: "avis", colonnes: ["nom", "organisation", "note", "message", "courriel", "langue"] },
};
// « publie » ne concerne que les avis : seuls ceux-là apparaissent sur le site.
export const STATUTS = ["nouveau", "en_cours", "traite", "archive", "publie"];

async function preparer() {
  if (!pret) pret = db().query(SCHEMA).catch((e) => { pret = null; throw e; });
  return pret;
}

// Enregistre une ligne ; renvoie son id, ou null si la base est absente ou en erreur.
export async function enregistrer(cle, valeurs) {
  if (!dbActive) return null;
  const t = TABLES[cle];
  try {
    await preparer();
    const cols = t.colonnes;
    const r = await db().query(
      `INSERT INTO ${t.nom} (${cols.join(", ")}) VALUES (${cols.map((_, i) => "$" + (i + 1)).join(", ")}) RETURNING id`,
      cols.map((c) => valeurs[c] ?? null),
    );
    return r.rows[0].id;
  } catch (e) {
    console.error(`Enregistrement impossible dans ${t.nom} :`, e.message);
    return null;
  }
}

export async function lister(cle) {
  await preparer();
  const r = await db().query(`SELECT * FROM ${TABLES[cle].nom} ORDER BY cree_le DESC LIMIT 1000`);
  return r.rows;
}

export async function changerStatut(cle, id, statut) {
  await preparer();
  const r = await db().query(`UPDATE ${TABLES[cle].nom} SET statut = $1 WHERE id = $2`, [statut, id]);
  return r.rowCount;
}

// Avis publiés (affichés sur le site) : jamais le courriel.
export async function avisPublies() {
  if (!dbActive) return [];
  await preparer();
  const r = await db().query(
    "SELECT id, cree_le, nom, organisation, note, message FROM avis WHERE statut = 'publie' ORDER BY cree_le DESC LIMIT 30",
  );
  return r.rows;
}

// Compteur de visites maison : aucun témoin, aucune adresse IP enregistrée.
// Une ligne par jour (heure de Moncton), page, source, pays et appareil.
export async function compterVisite({ page, source, pays, appareil, nouvelle }) {
  if (!dbActive) return;
  await preparer();
  await db().query(
    `INSERT INTO visites (jour, page, source, pays, appareil, visites, vues)
     VALUES ((now() AT TIME ZONE 'America/Moncton')::date, $1, $2, $3, $4, $5, 1)
     ON CONFLICT (jour, page, source, pays, appareil)
     DO UPDATE SET visites = visites.visites + EXCLUDED.visites, vues = visites.vues + 1`,
    [page, source, pays, appareil, nouvelle ? 1 : 0],
  );
}

export async function statsVisites() {
  await preparer();
  const q = (sql) => db().query(sql).then((r) => r.rows);
  const AUJ = "(now() AT TIME ZONE 'America/Moncton')::date";
  const somme = "COALESCE(SUM(visites),0)::int AS visites, COALESCE(SUM(vues),0)::int AS vues";
  const top = (col) =>
    q(`SELECT ${col} AS nom, ${somme} FROM visites WHERE jour > ${AUJ} - 30 GROUP BY ${col} ORDER BY visites DESC, vues DESC LIMIT 10`);
  const [totaux] = await q(`SELECT
      COALESCE(SUM(visites) FILTER (WHERE jour = ${AUJ}),0)::int AS aujourdhui,
      COALESCE(SUM(visites) FILTER (WHERE jour = ${AUJ} - 1),0)::int AS hier,
      COALESCE(SUM(visites) FILTER (WHERE jour > ${AUJ} - 7),0)::int AS sept_jours,
      COALESCE(SUM(visites) FILTER (WHERE jour > ${AUJ} - 30),0)::int AS trente_jours,
      COALESCE(SUM(visites),0)::int AS total,
      COALESCE(SUM(vues) FILTER (WHERE jour > ${AUJ} - 30),0)::int AS vues_30,
      MIN(jour) AS depuis
    FROM visites`);
  const jours = await q(`SELECT to_char(d, 'YYYY-MM-DD') AS jour, COALESCE(SUM(v.visites),0)::int AS visites
    FROM generate_series(${AUJ} - 13, ${AUJ}, interval '1 day') d
    LEFT JOIN visites v ON v.jour = d::date GROUP BY d ORDER BY d`);
  const [pages, sources, pays, appareils] = await Promise.all([top("page"), top("source"), top("pays"), top("appareil")]);
  return { totaux, jours, pages, sources, pays, appareils };
}
