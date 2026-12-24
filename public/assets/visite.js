/* Compteur de visites Exodus : une visite = une session de navigation (sessionStorage), sans témoin. */
(function () {
  try {
    if (/^\/admin/.test(location.pathname) || navigator.webdriver) return;
    var n = 0;
    try { if (!sessionStorage.getItem("ex-v")) { sessionStorage.setItem("ex-v", "1"); n = 1; } } catch (e) { n = 1; }
    var q = new URLSearchParams(location.search);
    var src = q.get("src") || q.get("utm_source") || "";
    if (src) { try { sessionStorage.setItem("ex-src", src); } catch (e) {} }
    else { try { src = sessionStorage.getItem("ex-src") || ""; } catch (e) {} }
    var ref = "";
    try { if (n) sessionStorage.setItem("ex-ref", document.referrer || ""); ref = sessionStorage.getItem("ex-ref") || ""; } catch (e) { ref = document.referrer; }
    var corps = JSON.stringify({ p: location.pathname, r: ref, s: src, n: n });
    if (!(navigator.sendBeacon && navigator.sendBeacon("/api/visite", new Blob([corps], { type: "application/json" }))))
      fetch("/api/visite", { method: "POST", headers: { "Content-Type": "application/json" }, body: corps, keepalive: true });
  } catch (e) {}
})();
