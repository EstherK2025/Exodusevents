/* Page Lady K : animations du portfolio */
(function () {
  var root = document.querySelector(".pf");
  if (!root) return;
  var calme = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var souris = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* Nom : lettres qui montent une à une */
  root.querySelectorAll(".pf-split").forEach(function (el, n) {
    var txt = el.textContent; el.textContent = "";
    txt.split("").forEach(function (c, i) {
      var s = document.createElement("span");
      s.textContent = c; s.style.setProperty("--i", i + n * 5);
      el.appendChild(s);
    });
  });
  requestAnimationFrame(function () { root.classList.add("pf-go"); });

  /* Phrase d'accroche : les mots se colorent pendant le défilement */
  var phrase = root.querySelector(".pf-statement"), mots = [];
  if (phrase) {
    var t = phrase.textContent.trim().split(/\s+/); phrase.textContent = "";
    t.forEach(function (w) { var s = document.createElement("span"); s.textContent = w + " "; phrase.appendChild(s); mots.push(s); });
  }

  /* Compteurs */
  function compter(el) {
    var cible = el.textContent, parts = cible.match(/\d+/g);
    if (!parts || calme) return;
    var debut = null, duree = 1400;
    function pas(ts) {
      if (!debut) debut = ts;
      var p = Math.min(1, (ts - debut) / duree), e = 1 - Math.pow(1 - p, 3), k = 0;
      el.textContent = cible.replace(/\d+/g, function () { return Math.round(+parts[k++] * e); });
      if (p < 1) requestAnimationFrame(pas); else el.textContent = cible;
    }
    requestAnimationFrame(pas);
  }
  var nums = root.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { compter(e.target); io.unobserve(e.target); } });
    }, { threshold: 0.6 });
    nums.forEach(function (n) { io.observe(n); });
  }

  /* Défilement : barre de progression, phrase, fil du parcours, portrait */
  var barre = root.querySelector(".pf-progress i"), fil = root.querySelector(".pf-path"), portrait = root.querySelector(".pf-portrait");
  var attente = false;
  function maj() {
    attente = false;
    var h = document.documentElement, vh = innerHeight;
    if (barre) barre.style.transform = "scaleX(" + (h.scrollTop / Math.max(1, h.scrollHeight - vh)) + ")";
    if (phrase) {
      var r = phrase.getBoundingClientRect(), p = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      var on = Math.round(Math.max(0, Math.min(1, p)) * mots.length);
      mots.forEach(function (m, i) { m.classList.toggle("on", i < on); });
    }
    if (fil) {
      var f = fil.getBoundingClientRect();
      fil.style.setProperty("--p", Math.max(0, Math.min(1, (vh * 0.7 - f.top) / f.height)));
    }
    if (portrait && !calme) portrait.style.setProperty("--y", Math.min(scrollY, 600) * 0.12 + "px");
  }
  addEventListener("scroll", function () { if (!attente) { attente = true; requestAnimationFrame(maj); } }, { passive: true });
  addEventListener("resize", maj);
  maj();

  /* Effet 3D : la carte suit la souris */
  if (souris && !calme) {
    root.querySelectorAll(".pf-tilt").forEach(function (el) {
      el.addEventListener("pointermove", function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty("--rx", (-y * 10).toFixed(2) + "deg");
        el.style.setProperty("--ry", (x * 12).toFixed(2) + "deg");
        el.style.setProperty("--mx", (x + 0.5) * 100 + "%");
        el.style.setProperty("--my", (y + 0.5) * 100 + "%");
        el.classList.add("is-tilt");
      });
      el.addEventListener("pointerleave", function () {
        el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg"); el.classList.remove("is-tilt");
      });
    });
    /* Boutons aimantés */
    root.querySelectorAll(".pf-mag").forEach(function (b) {
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = "translate(" + ((e.clientX - r.left - r.width / 2) * 0.25) + "px," + ((e.clientY - r.top - r.height / 2) * 0.35) + "px)";
      });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });
  }

  /* Oui / Non : le Non s'enfuit, le Oui montre le courriel */
  var zone = document.getElementById("pf-yn"), non = document.getElementById("pf-non"), oui = document.getElementById("pf-oui");
  var mail = document.getElementById("pf-mail"), copie = document.getElementById("pf-copy");
  if (zone && non && oui) {
    var fuir = function (e) {
      if (e && e.cancelable) e.preventDefault();
      var z = zone.getBoundingClientRect(), b = non.getBoundingClientRect(), o = oui.getBoundingClientRect(), x, y, n = 0;
      do {
        x = Math.random() * (z.width - b.width); y = Math.random() * (z.height - b.height); n++;
      } while (n < 60 && ((Math.abs(z.left + x - o.left) < b.width + 20 && Math.abs(z.top + y - o.top) < b.height + 20) || Math.hypot(z.left + x - b.left, z.top + y - b.top) < 110));
      non.style.left = x + "px"; non.style.top = y + "px";
    };
    ["pointerenter", "pointerdown", "touchstart", "click", "focus"].forEach(function (ev) { non.addEventListener(ev, fuir, { passive: false }); });
    zone.addEventListener("pointermove", function (e) {
      var b = non.getBoundingClientRect();
      if (Math.abs(e.clientX - (b.left + b.width / 2)) < b.width / 2 + 40 && Math.abs(e.clientY - (b.top + b.height / 2)) < b.height / 2 + 40) fuir();
    });
    oui.addEventListener("click", function () {
      zone.hidden = true; mail.hidden = false;
      var a = mail.querySelector("a"); if (a) a.focus();
    });
  }
  if (copie) copie.addEventListener("click", function () {
    var ok = function () { copie.textContent = root.dataset.copied; setTimeout(function () { copie.textContent = root.dataset.copy; }, 2000); };
    if (navigator.clipboard) navigator.clipboard.writeText("contact@exoduseagency.ca").then(ok, function () {});
  });
})();
