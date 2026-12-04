"""Baut kurs.json für den Spanischkurs aus den Teil-Dateien."""
import json, pathlib, importlib.util
hier = pathlib.Path(__file__).parent
kurs = {
    "meta": {"id": "es", "name": "Spanisch", "sprache": "es",
             "stimmen": ["es-MX", "es-US", "es-419", "es-ES"],
             "sonderzeichen": ["á", "é", "í", "ó", "ú", "ñ", "ü", "¿", "¡"],
             "version": 1},
    "kapitel": [], "woerter": [], "grammatik": [],
}
for teil in sorted(hier.glob("teil*.py")):
    spec = importlib.util.spec_from_file_location(teil.stem, teil)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    kurs["woerter"] += m.WOERTER; kurs["grammatik"] += m.GRAMMATIK; kurs["kapitel"] += m.KAPITEL
    for extra in ("AUSSPRACHE", "SPICKZETTEL"):
        if hasattr(m, extra): kurs.setdefault(extra.lower(), []).extend(getattr(m, extra))
(hier / "kurs.json").write_text(json.dumps(kurs, ensure_ascii=False, indent=1), encoding="utf-8")
