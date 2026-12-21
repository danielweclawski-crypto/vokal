"""Baut kurs.json für den Spanischkurs aus den Teil-Dateien."""
import json, pathlib, importlib.util, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
hier = pathlib.Path(__file__).parent
kurs = {
    "meta": {"id": "es", "name": "Spanisch", "sprache": "es",
             "stimmen": ["es-MX", "es-US", "es-419", "es-ES"],
             "sonderzeichen": ["á", "é", "í", "ó", "ú", "ñ", "ü", "¿", "¡"],
             "version": 1,
             # Erstkontakt: erklärt ein Zeichen oder einen Begriff, sobald er zum ersten Mal auf dem Bildschirm steht
             # (muster = regulärer Ausdruck über den spanischen Text). Reihenfolge = Vorrang.
             "erstkontakt": [
                 {"id": "frage", "muster": "¿", "titel": "Das umgedrehte Fragezeichen ¿",
                  "text": "Spanische Fragen beginnen mit ¿ und enden mit ?. So sieht man schon am Anfang, dass eine Frage kommt, und hebt beim Lesen die Stimme. Beim Tippen musst du ¿ nie setzen.",
                  "beispiel": "¿Cómo está usted?"},
                 {"id": "akzent", "muster": "[áéíóú]", "titel": "Der Strich über dem Vokal",
                  "text": "Der Akzentstrich zeigt, welche Silbe betont wird: ca-FÉ, a-QUÍ. Bei neuen Wörtern zählt er beim Tippen noch nicht, du sollst ihn erst einmal sehen. Bei Wörtern, die du sicher kannst, achtet Vokal später darauf.",
                  "beispiel": "café", "mehr": "a02"},
                 {"id": "ausruf", "muster": "¡", "titel": "Das umgedrehte Ausrufezeichen ¡",
                  "text": "Wie bei Fragen: ¡ steht am Anfang, ! am Ende. Tippen musst du ¡ nie.",
                  "beispiel": "¡Buen viaje!"},
                 {"id": "enye", "muster": "ñ", "titel": "Der Buchstabe ñ",
                  "text": "ñ ist ein eigener Buchstabe und klingt wie nj in Champagner. Tippst du bei neuen Wörtern n statt ñ, zählt es trotzdem.",
                  "beispiel": "mañana", "mehr": "a08"},
             ]},
    "kapitel": [], "woerter": [], "grammatik": [], "aussprache": [], "spickzettel": [],
    "mischrunden": [], "bruecken": [], "stolperfallen": [],
}
# Niveaus: A1 liegt direkt hier (teil*.py), weitere Niveaus in Unterordnern a2/, b1/, b2/, c1/, c2/ mit gleichem Aufbau.
# Jedes Kapitel bekommt das Niveau seines Ordners. IDs müssen über alle Niveaus eindeutig sein.
NIVEAU_ORDNER = [("A1", hier)] + [(n.upper(), hier / n) for n in ("a2", "b1", "b2", "c1", "c2")]
module = []
for niveau, ordner in NIVEAU_ORDNER:
    if not ordner.is_dir(): continue
    for teil in sorted(ordner.glob("teil*.py")):
        spec = importlib.util.spec_from_file_location(f"{niveau}_{teil.stem}", teil)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); module.append(m)
        for kap in getattr(m, "KAPITEL", []): kap.setdefault("niveau", niveau)
        for name in ("woerter", "grammatik", "kapitel", "aussprache", "spickzettel", "mischrunden", "bruecken", "stolperfallen"):
            kurs[name] += getattr(m, name.upper(), [])
for art, liste in (("Wort", kurs["woerter"]), ("Grammatik", kurs["grammatik"]), ("Kapitel", kurs["kapitel"]),
                   ("Lektion", [l for k in kurs["kapitel"] for l in k["lektionen"]])):
    ids = [x["id"] for x in liste]; doppelt = {i for i in ids if ids.count(i) > 1}
    assert not doppelt, f"{art}-IDs doppelt: {sorted(doppelt)[:10]}"
kap = {k["id"]: k for k in kurs["kapitel"]}
gr = {g["id"]: g for g in kurs["grammatik"]}
for m in module:
    for kid, lektionen in getattr(m, "KAPITEL_ERGAENZUNG", {}).items():
        kap[kid]["lektionen"] += lektionen
    for gid, (frage, optionen, richtig) in getattr(m, "DENKFRAGEN", {}).items():
        gr[gid]["denkfrage"] = {"frage": frage, "optionen": optionen, "richtig": richtig}
# Ergänzungen nach der Regel „nichts abfragen, was noch nicht gezeigt wurde“ (2026-12-19)
spec = importlib.util.spec_from_file_location("ergaenzungen", hier / "ergaenzungen.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.anwenden(kurs)
ids = [w["id"] for w in kurs["woerter"]]; assert len(ids) == len(set(ids)), "Wort-IDs doppelt nach Ergänzungen"
# Geschichten zum Hören und Lesen
spec = importlib.util.spec_from_file_location("geschichten", hier / "geschichten.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["grundwoerter"] = m.GRUNDWOERTER
kurs["geschichten"] = [{**g, "saetze": [{"es": es, "de": de} for es, de in g["saetze"]],
                        "fragen": [{"frage": f, "optionen": o, "richtig": r} for f, o, r in g["fragen"]]} for g in m.GESCHICHTEN]
# Reise-Rollenspiele (fester Teil des Kurses, in der Bibliothek)
spec = importlib.util.spec_from_file_location("rollenspiele", hier / "rollenspiele.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["rollenspiele"] = [m.PAKET]
# Verbtabellen zum Nachschlagen
spec = importlib.util.spec_from_file_location("verben", hier / "verben.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["verbtabellen"] = m.tabellen()
# Ideenrunde 2026-12-21: Alltagstexte, Durchsagen, Zeitstrahl, Wortfamilien, markiertes Wort im Beispielsatz
def lade(name):
    s = importlib.util.spec_from_file_location(name, hier / f"{name}.py"); mm = importlib.util.module_from_spec(s); s.loader.exec_module(mm); return mm
lids = {l["id"] for k in kurs["kapitel"] for l in k["lektionen"]}
kurs["alltagstexte"] = lade("alltagstexte").ALLTAGSTEXTE
kurs["durchsagen"] = lade("durchsagen").DURCHSAGEN
for x in kurs["alltagstexte"] + kurs["durchsagen"]:
    assert x["nach"] in lids, f"{x['id']}: unbekannte Lektion {x['nach']}"
    for f in x["fragen"]: assert 0 <= f["richtig"] < len(f["optionen"]), f"{x['id']}: richtig außerhalb"
for gid, z in lade("zeitstrahl").ZEITSTRAHL.items():
    assert gid in gr, f"Zeitstrahl: unbekanntes Thema {gid}"; gr[gid]["zeitstrahl"] = z
nach_es = {}
for w in kurs["woerter"]: nach_es.setdefault(w["es"], []).append(w["id"])
kurs["familien"] = []
for fam in lade("wortfamilien").FAMILIEN:
    fehlt = [e for e in fam if e not in nach_es]; assert not fehlt, f"Wortfamilie: nicht im Wortschatz: {fehlt}"
    kurs["familien"].append([i for e in fam for i in nach_es[e]])
import beispiel_markieren
beispiel_markieren.markieren(kurs)
(hier / "kurs.json").write_text(json.dumps(kurs, ensure_ascii=False, indent=1), encoding="utf-8")
