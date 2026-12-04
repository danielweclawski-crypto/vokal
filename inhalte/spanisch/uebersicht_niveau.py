"""Erzeugt <niveau>/UEBERSICHT.md aus kurs.json (vorher baue_kurs.py laufen lassen).
Aufruf: python3 inhalte/spanisch/uebersicht_niveau.py a2
Hängt <niveau>/hinweise.md an, falls vorhanden (Auffälliges, Unsicheres)."""
import json, pathlib, sys
hier = pathlib.Path(__file__).parent
niv = sys.argv[1].lower()
k = json.loads((hier / "kurs.json").read_text(encoding="utf-8"))
W = {w["id"]: w for w in k["woerter"]}
G = {g["id"]: g for g in k["grammatik"]}
kap = [c for c in k["kapitel"] if c["id"].startswith(niv + "k")]
gr = [g for g in k["grammatik"] if g["id"].startswith(niv + "g")]
nw = sum(1 for w in W if w.startswith(niv + "w"))
o = [f"# Kursübersicht: Spanisch {niv.upper()}", "",
     f"{len(kap)} Kapitel · {sum(len(c['lektionen']) for c in kap)} Lektionen · {nw} Wörter und Wendungen · "
     f"{len(gr)} Grammatikthemen · {sum(len(g['uebungen']) for g in gr)} Grammatikübungen · "
     f"{sum(len(c.get('abschlusstest', [])) for c in kap)} Abschlussfragen", "",
     "Lateinamerikanisches Standardspanisch. Regionale Varianten stehen nur als Hinweis in den Notizen, Dialekte bleiben Zusatzpakete.", "",
     f"Quelltext: `inhalte/spanisch/{niv}/` (teil1.py fügt die Dateien zusammen, `baue_kurs.py` liest sie ein).", ""]
for c in kap:
    o += [f"## {c['titel']}", "", c["beschreibung"], "", f"> {c['kultur']}", ""]
    for l in c["lektionen"]:
        g = G.get(l.get("grammatik"))
        o += [f"### {l['titel']}" + (f" · Grammatik: {g['titel']}" if g else ""), "",
              ", ".join(f"*{W[w]['es']}* ({W[w]['de']})" for w in l["woerter"]), ""]
    o += [f"*Abschlusstest: {len(c.get('abschlusstest', []))} Fragen*", ""]
o += ["## Grammatik", ""] + [f"- **{g['title'] if 'title' in g else g['titel']}** – {g['kurz']}" for g in gr] + [""]
for name, titel, feld in (("aussprache", "Aussprache und Hören", "titel"), ("mischrunden", "Mischrunden", "titel"), ("bruecken", "Wortbrücken", "muster")):
    o += [f"## {titel}", ""] + [f"- {x[feld]}" for x in k.get(name, []) if x["id"].startswith(niv)] + [""]
hinweise = hier / niv / "hinweise.md"
if hinweise.exists():
    o += [hinweise.read_text(encoding="utf-8").strip(), ""]
(hier / niv / "UEBERSICHT.md").write_text("\n".join(o) + "\n", encoding="utf-8")
print(f"{niv}/UEBERSICHT.md geschrieben.")
