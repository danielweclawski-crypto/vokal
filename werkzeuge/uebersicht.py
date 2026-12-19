"""Erzeugt eine lesbare Übersicht der Kursinhalte (Markdown)."""
import json, sys
k = json.load(open(sys.argv[1], encoding="utf-8"))
W = {w["id"]: w for w in k["woerter"]}; G = {g["id"]: g for g in k["grammatik"]}
o = [f"# Kursübersicht: {k['meta']['name']}", "",
     f"{len(k['kapitel'])} Kapitel · {sum(len(c['lektionen']) for c in k['kapitel'])} Lektionen · {len(W)} Wörter und Wendungen · "
     f"{len(G)} Grammatikthemen · {sum(len(g['uebungen']) for g in G.values())} Grammatikübungen · {len(k.get('aussprache', []))} Aussprache-Lektionen", "",
     "Der Kurs lehrt lateinamerikanisches Standardspanisch, mit Reisesituationen für ganz Lateinamerika.", ""]
for c in k["kapitel"]:
    o += [f"## {c['titel']}", "", c["beschreibung"], "", f"> {c['kultur']}", ""]
    for l in c["lektionen"]:
        g = G.get(l.get("grammatik"))
        o.append(f"### {l['titel']}" + (f" · Grammatik: {g['titel']}" if g else ""))
        o.append("")
        o.append(", ".join(f"*{W[w]['es']}* ({W[w]['de']})" for w in l["woerter"]))
        o.append("")
o += ["## Aussprache", ""] + [f"- **{a['titel']}**" for a in k.get("aussprache", [])] + [""]
for p in k.get("rollenspiele", []):
    o += [f"## {p['name']}", "", p["beschreibung"], ""] + [f"- **{x['bereich']}:** {x['titel']}" for x in p["szenen"]] + [""]
o += ["## Reise-Spickzettel", ""] + [f"- **{s['situation']}:** {len(s['saetze'])} Sätze" for s in k.get("spickzettel", [])]
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o) + "\n")
