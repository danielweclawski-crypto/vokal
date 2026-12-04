"""Prüft die Kursdaten auf Vollständigkeit und Verweise."""
import json, sys
p = sys.argv[1]
k = json.load(open(p, encoding="utf-8"))
for d in k.get("dialekte", []):
    k["woerter"] = k["woerter"] + d["woerter"]
    k["kapitel"] = k["kapitel"] + [{"id": d["id"], "lektionen": d["lektionen"]}]
fehler = []
wids = [w["id"] for w in k["woerter"]]
gids = [g["id"] for g in k["grammatik"]]
for liste, name in ((wids, "Wort"), (gids, "Grammatik")):
    doppelt = {x for x in liste if liste.count(x) > 1}
    if doppelt: fehler.append(f"{name}-IDs doppelt: {doppelt}")
es_doppelt = {}
for w in k["woerter"]:
    for f in ("id", "es", "de", "wortart", "beispiel"):
        if f not in w: fehler.append(f"{w.get('id')}: Feld {f} fehlt")
    if w.get("wortart") == "nomen" and w.get("genus") not in ("m", "f", "m/f"):
        fehler.append(f"{w['id']}: Nomen ohne Genus")
    es_doppelt.setdefault(w["es"], []).append(w["id"])
for es, ids in es_doppelt.items():
    if len(ids) > 1: fehler.append(f"Spanisch doppelt: {es} {ids}")
benutzt = set()
for kap in k["kapitel"]:
    for l in kap["lektionen"]:
        for wid in l["woerter"]:
            if wid not in wids: fehler.append(f"{l['id']}: unbekanntes Wort {wid}")
            if wid in benutzt: fehler.append(f"{l['id']}: Wort {wid} schon in früherer Lektion")
            benutzt.add(wid)
        if l.get("grammatik") and l["grammatik"] not in gids:
            fehler.append(f"{l['id']}: unbekannte Grammatik {l['grammatik']}")
        if not l.get("dialog"): fehler.append(f"{l['id']}: kein Dialog")
ungenutzt = set(wids) - benutzt
if ungenutzt: fehler.append(f"Wörter keiner Lektion zugeordnet: {sorted(ungenutzt)}")
for g in k["grammatik"]:
    for u in g["uebungen"]:
        if u["typ"] not in ("luecke", "auswahl", "uebersetzen", "bauen"):
            fehler.append(f"{g['id']}: unbekannter Übungstyp {u['typ']}")
        if u["typ"] == "luecke" and u["satz"].count("___") != 1:
            fehler.append(f"{g['id']}: Lücke fehlt in '{u['satz']}'")
print(f"Dialektpakete: {[d['name'] for d in k.get('dialekte', [])]}")
print(f"{len(k['kapitel'])} Kapitel, {sum(len(x['lektionen']) for x in k['kapitel'])} Lektionen, "
      f"{len(wids)} Wörter, {len(gids)} Grammatikthemen, "
      f"{sum(len(g['uebungen']) for g in k['grammatik'])} Übungen")
print("\n".join(fehler) if fehler else "Keine Fehler.")
sys.exit(1 if fehler else 0)
