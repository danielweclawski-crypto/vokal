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
module = []
for teil in sorted(hier.glob("teil*.py")):
    spec = importlib.util.spec_from_file_location(teil.stem, teil)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); module.append(m)
    for name in ("woerter", "grammatik", "kapitel", "aussprache", "spickzettel", "mischrunden", "bruecken", "stolperfallen"):
        kurs[name] += getattr(m, name.upper(), [])
kap = {k["id"]: k for k in kurs["kapitel"]}
gr = {g["id"]: g for g in kurs["grammatik"]}
for m in module:
    for kid, lektionen in getattr(m, "KAPITEL_ERGAENZUNG", {}).items():
        kap[kid]["lektionen"] += lektionen
    for gid, (frage, optionen, richtig) in getattr(m, "DENKFRAGEN", {}).items():
        gr[gid]["denkfrage"] = {"frage": frage, "optionen": optionen, "richtig": richtig}
    if hasattr(m, "DOMINIKANISCH_HOEREN"):
        a = next(x for x in kurs["aussprache"] if x["id"] == "a09")
        a["dominikanisch"] += [[d, s] for d, s, _ in m.DOMINIKANISCH_HOEREN]
(hier / "kurs.json").write_text(json.dumps(kurs, ensure_ascii=False, indent=1), encoding="utf-8")
