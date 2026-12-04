"""Baut die auslieferbare App nach docs/ (GitHub Pages).

docs/index.html  App mit eingebetteten Kursdaten
docs/sw.js       Service Worker für Offline-Start
docs/manifest.webmanifest, docs/icon-*.png
"""
import json, hashlib, pathlib, sys
from PIL import Image, ImageDraw, ImageFont
wurzel = pathlib.Path(__file__).resolve().parent.parent
ziel = wurzel / "docs"; ziel.mkdir(exist_ok=True)
vorlage = (wurzel / "app" / "vokal.html").read_text(encoding="utf-8")
kurs = json.loads((wurzel / "inhalte" / "spanisch" / "kurs.json").read_text(encoding="utf-8"))
daten = json.dumps(kurs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
assert "/*KURSDATEN*/null" in vorlage
import datetime
version = hashlib.sha1((vorlage + daten).encode()).hexdigest()[:8]
stand = datetime.datetime.now().strftime("%d.%m.%Y")
html = vorlage.replace("/*KURSDATEN*/null", daten).replace("__APP_VERSION__", f"{stand} ({version})")
(ziel / "index.html").write_text(html, encoding="utf-8")

(ziel / "sw.js").write_text(f"""// Vokal Service Worker: hält die App offline verfügbar. Keine App-Logik.
// Netz zuerst (immer die neueste Version), Zwischenspeicher nur ohne Internet.
const CACHE = "vokal-{version}";
const DATEIEN = ["./", "./index.html", "./manifest.webmanifest", "./icon-180.png", "./icon-512.png"];
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => Promise.all(DATEIEN.map(d => fetch(d, {{ cache: "no-store" }}).then(a => c.put(d, a))))).then(() => self.skipWaiting())); }});
self.addEventListener("activate", e => {{ e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n !== CACHE).map(n => caches.delete(n)))).then(() => self.clients.claim())); }});
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request, {{ cache: "no-store" }}).then(a => {{
    if (a.ok) {{ const kopie = a.clone(); caches.open(CACHE).then(c => c.put(e.request, kopie)); }}
    return a;
  }}).catch(() => caches.match(e.request, {{ ignoreSearch: true }}).then(t => t || caches.match("./index.html"))));
}});
""", encoding="utf-8")

(ziel / "manifest.webmanifest").write_text(json.dumps({
    "name": "Vokal", "short_name": "Vokal", "lang": "de", "start_url": "./", "scope": "./",
    "display": "standalone", "background_color": "#f4f0e8", "theme_color": "#f4f0e8",
    "icons": [{"src": "icon-180.png", "sizes": "180x180", "type": "image/png"},
              {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]
}, ensure_ascii=False, indent=1), encoding="utf-8")

def icon(groesse):
    # ruhiger Verlauf von hellem zu dunklem Petrol, Serifen-V, kleiner warmer Punkt
    oben, unten = (58, 133, 128), (24, 74, 70)
    b = Image.new("RGB", (groesse, groesse))
    px = b.load()
    for y in range(groesse):
        for x in range(groesse):
            f = (x + y) / (2 * (groesse - 1))
            px[x, y] = tuple(int(o + (u - o) * f) for o, u in zip(oben, unten))
    d = ImageDraw.Draw(b)
    schrift = None
    for kandidat in ("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"):
        if pathlib.Path(kandidat).exists(): schrift = ImageFont.truetype(kandidat, int(groesse * 0.62)); break
    schrift = schrift or ImageFont.load_default()
    d.text((groesse / 2, groesse * 0.50), "V", fill="#f6f1e8", font=schrift, anchor="mm")
    r = groesse * 0.045
    d.ellipse((groesse * 0.74 - r, groesse * 0.74 - r, groesse * 0.74 + r, groesse * 0.74 + r), fill="#e39a6c")
    return b
icon(180).save(ziel / "icon-180.png"); icon(512).save(ziel / "icon-512.png")
(ziel / ".nojekyll").write_text("")
print(f"docs/ gebaut, Version {version}, index.html {len(html)//1024} KB")
