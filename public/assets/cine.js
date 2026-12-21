/* Exodus — accueil « cinématique » : vitrine épinglée, phrase qui s'allume,
   processus horizontal, lumière qui suit la souris. Aucune dépendance. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var ease = function (x) { return 1 - Math.pow(1 - x, 3); };
  function progress(el) {
    var r = el.getBoundingClientRect(), h = el.offsetHeight - innerHeight;
    return h > 0 ? clamp(-r.top / h, 0, 1) : 0;
  }

  /* Héros : la lumière suit la souris */
  var hero = $(".cine-hero .room");
  if (hero && !reduce) {
    window.addEventListener("pointermove", function (e) {
      hero.style.setProperty("--mx", (e.clientX / innerWidth * 100).toFixed(1) + "%");
      hero.style.setProperty("--my", (e.clientY / innerHeight * 100).toFixed(1) + "%");
    }, { passive: true });
  }

  /* Vitrine : l'ordinateur s'ouvre, une scène par couleur */
  var show = $(".show");
  var scenes = [], cur = -1;
  if (show) {
    scenes = $$("[data-scene]", show).map(function (s) {
      return { glow: s.dataset.glow, word: s.dataset.word, step: s.innerHTML.split("|")[0], title: s.innerHTML.split("|")[1], code: s.dataset.code };
    });
  }
  var lid = $(".lid"), word = $(".show-word"), stepEl = $(".show-step"), titleEl = $(".show-title"), pre = $(".code pre"), fname = $(".code .fname"), phone = $(".phone-m");
  var demos = $$(".laptop > .lid .demo"), pdemos = $$(".phone-m .demo"), dots = $$(".dots-nav i");
  function hl(code) {
    return code.replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/(\/\/[^\n]*)/g, '<span class="c">$1</span>')
      .replace(/\b(const|await|animate|addEventListener|export|scan|if|return|new)\b/g, '<span class="k">$1</span>');
  }
  function setScene(i) {
    if (i === cur) return; cur = i;
    var s = scenes[i];
    show.style.setProperty("--glow", s.glow);
    word.textContent = s.word;
    stepEl.textContent = s.step; titleEl.innerHTML = s.title;
    demos.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    pdemos.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    dots.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    if (fname) fname.textContent = s.code.split("\n")[0];
  }
  function frameShow() {
    if (!show) return;
    var p = progress(show);
    var open = reduce ? 1 : ease(clamp(p / 0.12, 0, 1));
    lid.style.setProperty("--open", (-88 * (1 - open)).toFixed(2) + "deg");
    var sp = clamp((p - 0.1) / 0.88, 0, 0.9999);
    var i = Math.floor(sp * scenes.length);
    setScene(i);
    var local = sp * scenes.length - i;
    word.style.transform = "translateX(" + (8 - local * 60).toFixed(2) + "%)";
    phone.style.setProperty("--po", clamp((p - 0.13) / 0.06, 0, 1).toFixed(2));
    phone.style.setProperty("--py", ((1 - clamp((p - 0.13) / 0.08, 0, 1)) * 40).toFixed(1) + "%");
    var lines = scenes[i].code.split("\n").slice(1).join("\n");
    var n = reduce ? lines.length : Math.round(clamp(local / 0.6, 0, 1) * lines.length);
    pre.innerHTML = hl(lines.slice(0, n)) + (n < lines.length ? '<span class="k">▍</span>' : "");
  }

  /* Phrase qui s'allume mot par mot */
  var man = $(".manifest p"), words = [];
  if (man) {
    var html = "";
    man.innerHTML.split(/(<em>.*?<\/em>|\s+)/).forEach(function (t) {
      if (!t) return;
      if (/^\s+$/.test(t)) { html += " "; return; }
      if (t.indexOf("<em>") === 0) t.replace(/<\/?em>/g, "").split(" ").forEach(function (w, k, a) { html += '<span class="hot">' + w + "</span>" + (k < a.length - 1 ? " " : ""); });
      else html += "<span>" + t + "</span>";
    });
    man.innerHTML = html;
    words = $$("span", man);
  }
  function frameMan() {
    if (!man) return;
    var r = man.getBoundingClientRect();
    var p = clamp((innerHeight * 0.85 - r.top) / (r.height + innerHeight * 0.35), 0, 1);
    var n = reduce ? words.length : Math.round(p * words.length * 1.05);
    words.forEach(function (w, k) { w.classList.toggle("lit", k < n); });
  }

  /* Processus : défilement horizontal */
  var proc = $(".proc"), track = $(".proc-track");
  function frameProc() {
    if (!proc || !track) return;
    var p = progress(proc);
    var max = track.scrollWidth - innerWidth;
    track.style.transform = "translateX(" + (-p * Math.max(0, max)).toFixed(1) + "px)";
  }

  var ticking = false;
  function frame() { ticking = false; frameShow(); frameMan(); frameProc(); }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  frame();

  /* Cartes en verre : légère inclinaison sous la souris */
  if (!reduce && matchMedia("(hover: hover)").matches) {
    $$(".gcard").forEach(function (c) {
      c.addEventListener("pointermove", function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        c.style.transform = "perspective(900px) rotateY(" + (x * 8).toFixed(2) + "deg) rotateX(" + (-y * 8).toFixed(2) + "deg) translateY(-4px)";
      });
      c.addEventListener("pointerleave", function () { c.style.transform = ""; });
    });
  }
})();

/* ── Lady K animée : fait coucou et guide vers le contact ── */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* Lady K : fait coucou et guide vers le contact */
  var lk = document.querySelector(".ladyk");
  if (!lk) return;
  var en = document.documentElement.lang.indexOf("en") === 0;
  var bub = lk.querySelector(".bub"), txt = lk.querySelector(".bub span"), cta = lk.querySelector(".bub a");
  var MSG = {
    hero: en ? "Hi! I'm Lady K. Scroll down, I'll show you around." : "Coucou ! Moi, c'est Lady K. Descendez, je vous fais visiter.",
    vitrine: en ? "Look: every site gets its own colours." : "Regardez : chaque site a ses couleurs.",
    "me-it": en ? "Websites, systems, cybersecurity: we do it all, no jargon." : "Sites, systèmes, cybersécurité : on fait tout, sans jargon.",
    "a-propos": en ? "100% custom. Never copy-paste." : "100 % sur mesure. Jamais de copier-coller.",
    contact: en ? "Right here! Tell me about your project." : "C'est ici ! Parlez-moi de votre projet."
  };
  var closed = false;
  try { closed = sessionStorage.getItem("ladyk-off") === "1"; } catch (e) {}
  if (closed) { lk.hidden = true; return; }
  var current = "";
  function say(k) {
    if (!MSG[k] || k === current) return;
    current = k;
    bub.classList.add("hide");
    setTimeout(function () {
      txt.textContent = MSG[k];
      cta.hidden = k === "contact";
      bub.classList.remove("hide");
      clearTimeout(say.t);
      say.t = setTimeout(function () { bub.classList.add("hide"); }, 5000);
      lk.classList.add("talk");
      clearTimeout(say.w);
      say.w = setTimeout(function () { lk.classList.remove("talk"); }, 1800);
    }, 280);
  }
  setTimeout(function () { lk.classList.add("on"); say("hero"); }, 2600);
  var secs = ["vitrine", "me-it", "a-propos", "contact"].map(function (id) { return document.getElementById(id); }).filter(Boolean);
  window.addEventListener("scroll", function () {
    var mid = innerHeight * 0.5, k = scrollY < innerHeight * 0.6 ? "hero" : "";
    secs.forEach(function (s) { var r = s.getBoundingClientRect(); if (r.top < mid && r.bottom > mid) k = s.id; });
    if (k) say(k);
  }, { passive: true });
  lk.querySelector(".fig").addEventListener("click", function () { bub.classList.remove("hide"); var c = document.getElementById("contact"); if (c) c.scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); });
  lk.querySelector(".x").addEventListener("click", function () { lk.classList.add("gone"); try { sessionStorage.setItem("ladyk-off", "1"); } catch (e) {} });
})();

/* Offre du 21 au 26 décembre : disparaît automatiquement après le 26 */
(function () {
  if (new Date() < new Date(2026, 11, 27)) return;
  document.querySelectorAll("[data-offer]").forEach(function (el) { el.remove(); });
  document.querySelectorAll("#d-besoin option").forEach(function (o) { if (/21.26/.test(o.textContent)) o.remove(); });
})();

/* Tarifs : devise choisie selon le visiteur, modifiable */
(function () {
  var out = document.querySelector("[data-price]"); if (!out) return;
  var en = document.documentElement.lang.indexOf("en") === 0;
  var P = en
    ? { xof: "100,000 FCFA", eur: "€250", cad: "CA$400", usd: "US$300" }
    : { xof: "100\u00a0000\u00a0FCFA", eur: "250\u00a0€", cad: "400\u00a0$\u00a0CA", usd: "300\u00a0$\u00a0US" };
  var btns = document.querySelectorAll("[data-cur]");
  function set(c) {
    out.textContent = P[c];
    btns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.cur === c ? "true" : "false"); });
    try { localStorage.setItem("exodus-cur", c); } catch (e) {}
  }
  var c = null;
  try { c = localStorage.getItem("exodus-cur"); } catch (e) {}
  if (!P[c]) {
    var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
    var langs = (navigator.languages || [navigator.language || ""]).join(",");
    var ca = /^America\/(Toronto|Montreal|Vancouver|Edmonton|Winnipeg|Regina|Halifax|Moncton|St_Johns|Glace_Bay|Goose_Bay|Whitehorse|Yellowknife|Iqaluit|Dawson_Creek|Swift_Current|Nipigon|Thunder_Bay)/.test(tz);
    c = /^Africa\//.test(tz) ? "xof" : /^Europe\//.test(tz) ? "eur" : ca ? "cad" : /^(America|Pacific\/Honolulu)/.test(tz) && /-US\b/.test(langs) ? "usd" : "cad";
  }
  btns.forEach(function (b) { b.addEventListener("click", function () { set(b.dataset.cur); }); });
  set(c);
})();
