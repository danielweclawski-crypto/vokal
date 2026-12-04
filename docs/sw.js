// Vokal Service Worker: hält die App offline verfügbar. Keine App-Logik.
// Netz zuerst (immer die neueste Version), Zwischenspeicher nur ohne Internet.
const CACHE = "vokal-59e49958";
const DATEIEN = ["./", "./index.html", "./manifest.webmanifest", "./icon-180.png", "./icon-512.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => Promise.all(DATEIEN.map(d => fetch(d, { cache: "no-store" }).then(a => c.put(d, a))))).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request, { cache: "no-store" }).then(a => {
    if (a.ok) { const kopie = a.clone(); caches.open(CACHE).then(c => c.put(e.request, kopie)); }
    return a;
  }).catch(() => caches.match(e.request, { ignoreSearch: true }).then(t => t || caches.match("./index.html"))));
});
