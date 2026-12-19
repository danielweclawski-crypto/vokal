// Vokal Service Worker: hält die App offline verfügbar. Keine App-Logik.
// Netz zuerst (immer die neueste Version), Zwischenspeicher nur ohne Internet.
const CACHE = "vokal-2098d791";
const DATEIEN = ["./", "./index.html", "./manifest.webmanifest", "./icon-180.png", "./icon-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => Promise.all(DATEIEN.map(d => fetch(d, { cache: "no-store" }).then(a => c.put(d, a))))).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });
// Bei schwachem Netz (Hotel-WLAN, Bus) nicht ewig warten: nach 3 Sekunden die gespeicherte Fassung zeigen, falls vorhanden.
// Die Antwort aus dem Netz landet trotzdem im Zwischenspeicher und gilt beim nächsten Start.
const WARTEN_MS = 3000;
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  const gespeichert = () => caches.match(e.request, { ignoreSearch: true });
  const netz = fetch(e.request, { cache: "no-store" }).then(a => {
    if (a.ok) { const kopie = a.clone(); caches.open(CACHE).then(c => c.put(e.request, kopie)); }
    return a;
  });
  e.respondWith(new Promise(fertig => {
    let erledigt = false;
    const nimm = a => { if (!erledigt && a) { erledigt = true; fertig(a); } };
    const uhr = setTimeout(() => gespeichert().then(nimm), WARTEN_MS);
    netz.then(a => { clearTimeout(uhr); nimm(a); })
      .catch(() => { clearTimeout(uhr); gespeichert().then(t => t || caches.match("./index.html")).then(t => nimm(t || Response.error())); });
  }));
  e.waitUntil(netz.catch(() => {}));
});
