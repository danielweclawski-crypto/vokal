"""Baut kurs.json für den Spanischkurs aus den Teil-Dateien."""
import json, pathlib, importlib.util
hier = pathlib.Path(__file__).parent
kurs = {
    "meta": {"id": "es", "name": "Spanisch", "sprache": "es",
             "stimmen": ["es-MX", "es-US", "es-419", "es-ES"],
             "sonderzeichen": ["á", "é", "í", "ó", "ú", "ñ", "ü", "¿", "¡"],
             "version": 1},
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
# Geschichten zum Hören und Lesen
spec = importlib.util.spec_from_file_location("geschichten", hier / "geschichten.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["grundwoerter"] = m.GRUNDWOERTER
kurs["geschichten"] = [{**g, "saetze": [{"es": es, "de": de} for es, de in g["saetze"]],
                        "fragen": [{"frage": f, "optionen": o, "richtig": r} for f, o, r in g["fragen"]]} for g in m.GESCHICHTEN]
kurs["dialekte"] = []
for datei in sorted(hier.glob("dialekt_*.py")):
    spec = importlib.util.spec_from_file_location(datei.stem, datei)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    kurs["dialekte"].append(m.DIALEKT)
# Reise-Rollenspiele (optionales Zusatzpaket, standardmäßig aus)
spec = importlib.util.spec_from_file_location("rollenspiele_do", hier / "rollenspiele_do.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["rollenspiele"] = [m.PAKET]
# Verbtabellen zum Nachschlagen
spec = importlib.util.spec_from_file_location("verben", hier / "verben.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
kurs["verbtabellen"] = m.tabellen()
(hier / "kurs.json").write_text(json.dumps(kurs, ensure_ascii=False, indent=1), encoding="utf-8")
