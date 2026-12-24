/* Tableau de bord Exodus Events : lecture des demandes (Neon) via /api/admin. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var KEY = "exodus-admin";
  var pass = "";
  try { pass = sessionStorage.getItem(KEY) || ""; } catch (e) {}
  var tab = "devis", data = { devis: [], partenaires: [], avis: [] }, visites = null;
  var LIB = { nouveau: "Nouveau", en_cours: "En cours", traite: "Traité", archive: "Archivé" };
  var LIB_AVIS = { nouveau: "À approuver", publie: "Publié sur le site", archive: "Refusé / masqué" };
  var CHAMPS = {
    devis: [["type", "Événement"], ["services", "Services"], ["date_evenement", "Date"], ["invites", "Invités"], ["lieu", "Lieu"], ["budget", "Budget"], ["telephone", "Téléphone"], ["contact", "Contact préféré"]],
    partenaires: [["entreprise", "Entreprise"], ["domaine", "Domaine"], ["ville", "Ville"], ["telephone", "Téléphone"], ["lien", "Site / Instagram"]],
    avis: [["note", "Note"], ["organisation", "Organisation"], ["courriel", "Courriel"], ["langue", "Langue"]]
  };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  function api(method, q, body) {
    return fetch("/api/admin" + (q || ""), {
      method: method,
      headers: { Authorization: "Bearer " + pass, "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) { var e = new Error(j.error || "Erreur " + r.status); e.status = r.status; throw e; }
        return j;
      });
    });
  }

  function charger() {
    return Promise.all(["devis", "partenaires", "avis"].map(function (t) {
      return api("GET", "?table=" + t).then(function (j) { data[t] = j.lignes; });
    })).then(function () {
      $("#admin-login").hidden = true;
      $("#admin-app").hidden = false;
      try { sessionStorage.setItem(KEY, pass); } catch (e) {}
      afficher();
      chargerVisites();
    });
  }

  function chargerVisites() {
    return api("GET", "?table=visites").then(function (j) {
      visites = j;
      $('[data-count="visites"]').textContent = j.totaux.aujourdhui ? j.totaux.aujourdhui + " auj." : "";
      if (tab === "visites") afficherVisites();
    }).catch(function (x) { visites = { erreur: x.message }; if (tab === "visites") afficherVisites(); });
  }

  var nomPays = function (c) {
    try { return c && c !== "??" ? new Intl.DisplayNames(["fr"], { type: "region" }).of(c) : "Inconnu"; } catch (e) { return c; }
  };
  var NOMS_SOURCE = { direct: "Accès direct / lien", instagram: "Instagram", facebook: "Facebook", tiktok: "TikTok", snapchat: "Snapchat", whatsapp: "WhatsApp", linkedin: "LinkedIn", google: "Google", bing: "Bing", youtube: "YouTube" };
  var NOMS_PAGE = { "/": "Accueil (FR)", "/en": "Accueil (EN)", "/lady-k": "Portfolio Lady K", "/meet-lady-k": "Portfolio Lady K (EN)", "/confidentialite": "Confidentialité", "/privacy": "Privacy" };

  function bloc(titre, lignes, nom) {
    var max = Math.max.apply(null, lignes.map(function (l) { return l.visites || l.vues; }).concat([1]));
    return '<div class="vst-bloc"><h3>' + titre + "</h3>" + (lignes.length ? lignes.map(function (l) {
      var v = l.visites || l.vues;
      return '<div class="vst-ligne"><span>' + esc(nom(l.nom)) + "</span><b>" + l.visites + ' <small>visite' + (l.visites > 1 ? "s" : "") + " · " + l.vues + " vue" + (l.vues > 1 ? "s" : "") + '</small></b><i style="width:' + Math.round(v / max * 100) + '%"></i></div>';
    }).join("") : '<p class="muted">Pas encore de données.</p>') + "</div>";
  }

  function afficherVisites() {
    var box = $("[data-stats]");
    if (!visites) { box.innerHTML = '<p class="muted">Chargement…</p>'; return; }
    if (visites.erreur) { box.innerHTML = '<p class="form-error">' + esc(visites.erreur) + "</p>"; return; }
    var t = visites.totaux, max = Math.max.apply(null, visites.jours.map(function (j) { return j.visites; }).concat([1]));
    var depuis = t.depuis ? new Date(t.depuis).toLocaleDateString("fr-CA", { dateStyle: "long", timeZone: "UTC" }) : "";
    box.innerHTML =
      '<div class="vst-kpi">' +
      [["Aujourd'hui", t.aujourdhui], ["Hier", t.hier], ["7 derniers jours", t.sept_jours], ["30 derniers jours", t.trente_jours], ["Pages vues (30 j)", t.vues_30], ["Total", t.total]]
        .map(function (k) { return "<div><b>" + k[1].toLocaleString("fr-CA") + "</b><span>" + k[0] + "</span></div>"; }).join("") + "</div>" +
      '<div class="vst-bloc"><h3>Visites des 14 derniers jours</h3><div class="vst-jours">' +
      visites.jours.map(function (j) {
        var d = new Date(j.jour + "T12:00:00");
        return '<div title="' + j.visites + ' visite(s)"><em>' + (j.visites || "") + '</em><i style="height:' + Math.max(2, Math.round(j.visites / max * 100)) + '%"></i><span>' + d.toLocaleDateString("fr-CA", { day: "numeric", month: "short" }).replace(".", "") + "</span></div>";
      }).join("") + "</div></div>" +
      '<div class="vst-grille">' +
      bloc("D'où viennent les visiteurs", visites.sources, function (n) { return NOMS_SOURCE[n] || n; }) +
      bloc("Pays", visites.pays, nomPays) +
      bloc("Pages les plus vues", visites.pages, function (n) { return NOMS_PAGE[n] || n; }) +
      bloc("Appareils", visites.appareils, function (n) { return n.charAt(0).toUpperCase() + n.slice(1); }) +
      "</div>" +
      '<p class="muted vst-note">Une visite = une personne qui arrive sur le site (plusieurs pages vues comptent pour une seule visite). Les 4 tableaux portent sur les 30 derniers jours. Les robots et vos propres passages sur /admin ne sont pas comptés.' + (depuis ? " Compteur actif depuis le " + depuis + "." : "") +
      ' Astuce : ajoutez <code>?src=instagram</code> (ou tiktok, snapchat…) à la fin de vos liens pour savoir quelle publication vous amène des visiteurs.</p>' +
      '<div class="btn-row"><button class="btn btn--ghost" type="button" data-refresh>Actualiser</button></div>';
  }

  function afficher() {
    var v = tab === "visites";
    $("[data-stats]").hidden = !v;
    $("[data-list]").hidden = v;
    $("[data-filters]").hidden = v;
    $("[data-csv]").hidden = v;
    if (v) { afficherVisites(); return; }
    ["devis", "partenaires", "avis"].forEach(function (t) {
      var n = data[t].filter(function (l) { return l.statut === "nouveau"; }).length;
      $('[data-count="' + t + '"]').textContent = n ? n + " nouveau" + (n > 1 ? "x" : "") : "";
    });
    var q = $("[data-search]").value.trim().toLowerCase(), f = $("[data-filter]").value;
    var lignes = data[tab].filter(function (l) {
      return (!f || l.statut === f) && (!q || JSON.stringify(l).toLowerCase().indexOf(q) >= 0);
    });
    var liste = $("[data-list]");
    if (!lignes.length) { liste.innerHTML = '<p class="muted" style="padding:40px 0">Aucune demande pour le moment.</p>'; return; }
    liste.innerHTML = lignes.map(function (l) {
      var titre = tab === "avis" ? "★".repeat(l.note || 0) + " — " + (l.nom || "") : tab === "devis" ? (l.type || "Demande") + " — " + (l.nom || "") : (l.entreprise || "") + " — " + (l.domaine || "");
      var details = CHAMPS[tab].filter(function (c) { return l[c[0]]; })
        .map(function (c) { return "<div><dt>" + c[1] + "</dt><dd>" + esc(l[c[0]]) + "</dd></div>"; }).join("");
      var L = tab === "avis" ? LIB_AVIS : LIB;
      var options = Object.keys(L).map(function (s) { return '<option value="' + s + '"' + (s === l.statut ? " selected" : "") + ">" + L[s] + "</option>"; }).join("");
      return '<article class="admin-card" data-statut="' + esc(l.statut) + '">' +
        '<header><div><small>' + (tab === "devis" ? "D-" : tab === "avis" ? "A-" : "P-") + l.id + " · " + new Date(l.cree_le).toLocaleString("fr-CA", { dateStyle: "medium", timeStyle: "short" }) + "</small>" +
        "<h3>" + esc(titre) + "</h3></div>" +
        '<select data-id="' + l.id + '" aria-label="Statut">' + options + "</select></header>" +
        '<dl class="recap">' + details + "</dl>" +
        (l.message ? '<p class="admin-msg">' + esc(l.message) + "</p>" : "") +
        (l.courriel ? '<div class="btn-row"><a class="link" href="mailto:' + esc(l.courriel) + '">Écrire à ' + esc(l.nom || l.courriel) + " →</a>" +
        (l.telephone ? '<a class="link" href="tel:' + esc(l.telephone) + '">Appeler →</a>' : "") + "</div>" : "") + "</article>";
    }).join("");
  }

  $("#admin-login").addEventListener("submit", function (e) {
    e.preventDefault();
    pass = $("#a-pass").value;
    var err = $("#admin-login .form-error");
    err.textContent = "";
    charger().catch(function (x) { err.textContent = x.message; });
  });
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-tab]");
    if (t) {
      tab = t.getAttribute("data-tab");
      document.querySelectorAll("[data-tab]").forEach(function (b) { b.setAttribute("aria-selected", String(b === t)); });
      afficher();
    }
    if (e.target.closest("[data-logout]")) {
      try { sessionStorage.removeItem(KEY); } catch (x) {}
      location.reload();
    }
    if (e.target.closest("[data-csv]")) exporter();
    if (e.target.closest("[data-refresh]")) { visites = null; afficherVisites(); chargerVisites(); }
  });
  document.addEventListener("change", function (e) {
    var s = e.target.closest("select[data-id]");
    if (s) {
      var id = +s.getAttribute("data-id"), statut = s.value;
      api("POST", "", { table: tab, id: id, statut: statut }).then(function () {
        data[tab].forEach(function (l) { if (l.id === id) l.statut = statut; });
        afficher();
      }).catch(function (x) { $("[data-app-error]").textContent = x.message; });
    }
    if (e.target.matches("[data-filter]")) afficher();
  });
  $("[data-search]").addEventListener("input", afficher);

  function exporter() {
    var lignes = data[tab];
    if (!lignes.length) return;
    var cols = Object.keys(lignes[0]);
    var csv = [cols.join(";")].concat(lignes.map(function (l) {
      return cols.map(function (c) { return '"' + String(l[c] == null ? "" : l[c]).replace(/"/g, '""') + '"'; }).join(";");
    })).join("\r\n");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv;charset=utf-8" }));
    a.download = "exodus-" + tab + "-" + new Date().toISOString().slice(0, 10) + ".csv";
    a.click();
  }

  if (pass) charger().catch(function () { pass = ""; try { sessionStorage.removeItem(KEY); } catch (e) {} });
})();
