import json,re,unicodedata
"""Prüft die Lernreihenfolge: Kommt in einer Grammatikübung ein spanisches Wort vor, das bis dahin (Wörter der bisherigen
Lektionen plus der eigenen Lektion, dazu die Beispiele der Grammatik) nicht eingeführt wurde? Aufruf: python3 werkzeuge/pruefe_reihenfolge.py inhalte/spanisch/kurs.json
Ausgabe: je Niveau Zahl geprüfter und auffälliger Übungen, dazu die Fundstellen. Nur Hinweise, kein Abbruch."""
import sys, collections
k=json.load(open(sys.argv[1] if len(sys.argv)>1 else "inhalte/spanisch/kurs.json"))
def nrm(t):
    for e in ("es","s"):
        if len(t)>4 and t.endswith(e): t=t[:-len(e)]; break
    return t[:-1]+"o" if len(t)>3 and t[-1] in "ae" else t
def tok(t):
    t=unicodedata.normalize("NFD",(t or "").lower()); t="".join(c for c in t if unicodedata.category(c)!="Mn"); return [nrm(x) for x in re.findall(r"[a-z]+",t)]
W={w["id"]:w for w in k["woerter"]}; G={g["id"]:g for g in k["grammatik"]}
def wtok(w): 
    s=set(tok(W[w]["es"]))
    if W[w].get("beispiel"): s|=set(tok(W[w]["beispiel"]["es"]))
    return s
lekt=[dict(l, _niv=c.get("niveau","A1")) for c in k["kapitel"] if not c.get("dialekt") for l in c["lektionen"] if not l.get("dialekt")]
wl={}
for i,l in enumerate(lekt):
    for w in l["woerter"]:
        for t in set(tok(W[w]["es"])): wl.setdefault(t,[]).append((i,w))
def spanisch(u):
    t=[]
    if u["typ"]=="luecke": t.append(re.sub(r"\(.*?\)","",u["satz"]))
    if u["typ"]=="auswahl" and "»" not in u["frage"]: t+= [o for o in u["optionen"] if re.search(r"[¿¡]|^[a-zA-Z ]+$",o)]
    if u["typ"] in ("uebersetzen","bauen"):
        lo=u.get("loesung")
        if isinstance(lo,list): t+=[x for x in lo if isinstance(x,str)]
        elif isinstance(lo,str): t.append(lo)
        if u["typ"]=="bauen": t+=u.get("woerter",[])
    return t
known=set(); plan={}; rest=[]; moved_into={}
for i,l in enumerate(lekt):
    kn=set(known)
    for w in l["woerter"]: kn|=wtok(w)
    g=G.get(l.get("grammatik"))
    if g:
        kn|=set(tok(g["erklaerung"]))
        for b in g["beispiele"]: kn|=set(tok(b["es"]))
        for u in g["uebungen"]:
            k5={x[:5] for x in kn if len(x)>=5}
            for t in sorted(set(x for s in spanisch(u) for x in tok(s))):
                if t in kn or (len(t)>=5 and t[:5] in k5): continue   # bekannt oder gebeugte Form eines bekannten Worts
                cand=[(j,w) for j,w in wl.get(t,[]) if j>i and w not in plan]
                if cand:
                    j,w=min(cand); plan[w]=(lekt[j]["id"],l["id"],t); kn|=wtok(w)
                else: rest.append((l["id"],g["id"],u["typ"],t,u.get("satz") or u.get("frage") or u.get("de")))
    for w in l["woerter"]: known|=wtok(w)
    for w,(von,nach,t) in plan.items():
        if nach==l["id"]: known|=wtok(w)
print("Hinweis: Übungen mit Wörtern, die bis dahin nicht eingeführt wurden (je Niveau):")
niv={l["id"]:l["_niv"] for l in lekt}
gesamt=collections.Counter(); auf=collections.Counter()
for l in lekt:
    g=G.get(l.get("grammatik"))
    if g: gesamt[l["_niv"]]+=len(g["uebungen"])
for r in rest+[(w[1],"-","-",w[2],"verschiebbar") for w in plan.values()]: auf[niv[r[0]]]+=1
for n in gesamt: print(f"  {n}: {auf[n]} Fundstellen bei {gesamt[n]} Übungen")
for r in rest[:40]: print("  ",r)
