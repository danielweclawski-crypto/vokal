// Vokal Service Worker: hält die App offline verfügbar. Keine App-Logik.
const CACHE = "vokal-49b30e04c1";
const DATEIEN = ["./", "./index.html", "./manifest.webmanifest", "./icon-180.png", "./icon-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(treffer => {
    const netz = fetch(e.request).then(a => { if (a.ok) { const kopie = a.clone(); caches.open(CACHE).then(c => c.put(e.request, kopie)); } return a; }).catch(() => treffer);
    return treffer || netz;
  }));
});
