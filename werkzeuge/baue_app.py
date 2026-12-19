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
// Bei schwachem Netz (Hotel-WLAN, Bus) nicht ewig warten: nach 3 Sekunden die gespeicherte Fassung zeigen, falls vorhanden.
// Die Antwort aus dem Netz landet trotzdem im Zwischenspeicher und gilt beim nächsten Start.
const WARTEN_MS = 3000;
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  const gespeichert = () => caches.match(e.request, {{ ignoreSearch: true }});
  const netz = fetch(e.request, {{ cache: "no-store" }}).then(a => {{
    if (a.ok) {{ const kopie = a.clone(); caches.open(CACHE).then(c => c.put(e.request, kopie)); }}
    return a;
  }});
  e.respondWith(new Promise(fertig => {{
    let erledigt = false;
    const nimm = a => {{ if (!erledigt && a) {{ erledigt = true; fertig(a); }} }};
    const uhr = setTimeout(() => gespeichert().then(nimm), WARTEN_MS);
    netz.then(a => {{ clearTimeout(uhr); nimm(a); }})
      .catch(() => {{ clearTimeout(uhr); gespeichert().then(t => t || caches.match("./index.html")).then(t => nimm(t || Response.error())); }});
  }}));
  e.waitUntil(netz.catch(() => {{}}));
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

# Tägliche Kalender-Erinnerung (ohne Server): je Uhrzeit eine .ics mit 7 wöchentlichen Terminen,
# jeder Wochentag mit eigenem ruhigen spanischen Satz. Kalendername mit Uhrzeit („Vokal 19:00“), damit ein altes Abo leicht zu finden ist. Ortszeit ohne Zeitzone („floating“), Hinweis zur Startzeit.
SAETZE = [
    ("Poco a poco se va lejos.", "Schritt für Schritt kommt man weit."),
    ("Cada día aprendo algo nuevo.", "Jeden Tag lerne ich etwas Neues."),
    ("Paso a paso.", "Schritt für Schritt."),
    ("Más vale poco que nada.", "Wenig ist besser als nichts."),
    ("Despacio, pero seguro.", "Langsam, aber sicher."),
    ("El español te espera.", "Das Spanische wartet auf dich."),
    ("Diez minutos también cuentan.", "Zehn Minuten zählen auch."),
]
erinn = ziel / "erinnerung"; erinn.mkdir(exist_ok=True)
for std in range(6, 23):
    for minute in (0, 30):
        hhmm = f"{std:02d}{minute:02d}"
        ev = []
        for i, (es, de) in enumerate(SAETZE):   # 2026-11-30 ist ein Montag
            tag = f"202611{30:02d}" if i == 0 else f"202612{i:02d}"
            ev.append("\r\n".join([
                "BEGIN:VEVENT", f"UID:vokal-erinnerung-{hhmm}-{i}@vokal", "DTSTAMP:20261205T000000Z",
                f"DTSTART:{tag}T{hhmm}00", "DURATION:PT15M", "RRULE:FREQ=WEEKLY",
                f"SUMMARY:Vokal · {es}", f"DESCRIPTION:{de}\\nWenn du heute schon geübt hast\\, ist alles gut. Sonst reichen ein paar Minuten.\\nhttps://danielweclawski-crypto.github.io/vokal/",
                "URL:https://danielweclawski-crypto.github.io/vokal/", "TRANSP:TRANSPARENT",
                "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{es}", "TRIGGER:PT0M", "END:VALARM", "END:VEVENT"]))
        def falten(z):   # RFC 5545: Zeilen höchstens 75 Bytes, Fortsetzung mit Leerzeichen
            aus, b = [], z.encode("utf-8")
            while len(b) > 75:
                n = 75 if not aus else 74
                while (b[n] & 0xC0) == 0x80: n -= 1
                aus.append(b[:n].decode("utf-8")); b = b[n:]
            aus.append(b.decode("utf-8")); return "\r\n ".join(aus)
        ev = ["\r\n".join(falten(z) for z in e.split("\r\n")) for e in ev]
        ics = "\r\n".join(["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Vokal//Erinnerung//DE", "CALSCALE:GREGORIAN", f"X-WR-CALNAME:Vokal {std}:{minute:02d}", "REFRESH-INTERVAL;VALUE=DURATION:P1W", "X-PUBLISHED-TTL:P1W", *ev, "END:VCALENDAR"]) + "\r\n"
        (erinn / f"{hhmm}.ics").write_text(ics, encoding="utf-8", newline="")
