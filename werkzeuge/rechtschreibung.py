#!/usr/bin/env python3
"""Rechtschreibprüfung aller spanischen Kurstexte mit hunspell (es_MX + es_DO).
Voraussetzung: apt-get install hunspell hunspell-es. Aufruf aus einem beliebigen Verzeichnis.
Schreibt flag.txt und flag.json (unbekannte Wortformen mit Fundstelle) ins aktuelle Verzeichnis. Treffer von Hand beurteilen."""
import json,re,sys,collections,subprocess
k=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','inhalte','spanisch','kurs.json')))
E=[]  # (text, src)
def add(t,src):
    if isinstance(t,str) and t.strip(): E.append((t,src))
ital=re.compile(r'\*+([^*]+?)\*+')
def addital(t,src):
    if isinstance(t,str):
        for m in ital.findall(t): E.append((m,src+"*"))
for kap in k['kapitel']:
    niv=kap.get('niveau','')
    for l in kap['lektionen']:
        for d in l.get('dialog',[]): add(d['es'],f"{niv} {l['id']} dialog")
        for s in l.get('sprechen',[]): add(s,f"{niv} {l['id']} sprechen")
        addital(l.get('notiz'),f"{niv} {l['id']} notiz")
    for u in kap.get('abschlusstest',[]):
        add(u.get('satz'),f"{niv} {kap['id']} test satz")
        for x in u.get('loesung',[]): add(x,f"{niv} {kap['id']} test loesung")
        for x in u.get('optionen',[]): add(x,f"{niv} {kap['id']} test opt")
    addital(kap.get('kultur'),f"{niv} {kap['id']} kultur")
for w in k['woerter']:
    add(w['es'],f"wort {w['id']}"); add(w['beispiel']['es'],f"wort {w['id']} bsp"); addital(w.get('notiz'),f"wort {w['id']} notiz")
    if w.get('notiz'): 
        for m in re.findall(r'(?:Spanien|Lateinamerika|Mexiko|auch|oft|Mehrzahl)[^:]*:\s*([^.»]+)',w['notiz']): E.append((m,f"wort {w['id']} notiz:"))
for g in k['grammatik']:
    for b in g['beispiele']: add(b['es'],f"gram {g['id']} bsp")
    addital(g['erklaerung'],f"gram {g['id']} erkl")
    for t in g.get('typische_fehler',[]): addital(t,f"gram {g['id']} FEHLER")
    for u in g.get('uebungen',[]):
        add(u.get('satz'),f"gram {g['id']} satz")
        for x in u.get('loesung',[]): add(x,f"gram {g['id']} loesung")
        for x in u.get('optionen',[]): add(x,f"gram {g['id']} opt")
    if g.get('denkfrage'):
        for x in g['denkfrage'].get('optionen',[]): add(x,f"gram {g['id']} denkopt")
for a in k['aussprache']:
    for x in a['beispiele']: add(x,f"auss {a['id']}")
for s in k['spickzettel']:
    for x in s['saetze']: add(x[0],f"spick {s['situation']}")
for m in k['mischrunden']:
    for u in m['uebungen']:
        add(u.get('satz'),f"misch {m['id']}")
        for x in u.get('loesung',[]): add(x,f"misch {m['id']} loesung")
        for x in u.get('optionen',[]): add(x,f"misch {m['id']} opt")
for b in k['bruecken']:
    for x in b['beispiele']: add(x[-1],f"bruecke {b['id']}")
for s in k['stolperfallen']:
    for x in s['eintraege']: add(x[0],f"stolper {s['titel']}"); addital(x[-1],f"stolper {s['titel']} erkl")
for g in k['geschichten']:
    for s in g['saetze']: add(s['es'],f"gesch {g['id']}")
    for x in g['glossar']: add(x,f"gesch {g['id']} glossar")
for r in k['rollenspiele']:
    for sz in r['szenen']:
        for st in sz['schritte']:
            add(st.get('es'),f"rolle {sz['id']}")
            for o in st.get('optionen',[]): add(o['es'],f"rolle {sz['id']} opt")
        for x in sz.get('saetze',[]): add(x[0],f"rolle {sz['id']} saetze")
        for x in sz.get('vor_ort',[]): add(x[0],f"rolle {sz['id']} vor_ort")
for v in k['verbtabellen']['verben']:
    for key in ['inf','ger','part']: add(v[key],f"verb {v['inf']}")
    for key in ['presente','indefinido','imperfecto','futuro','condicional','perfecto','subjuntivo','subj_imperfecto','imp']:
        for x in v.get(key,[]): add(x,f"verb {v['inf']} {key}")
print(len(E),"Texte",file=sys.stderr)
tok=re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+")
occ=collections.defaultdict(list)
for t,src in E:
    t2=re.sub(r'\([^)]*\)','',t)  # German hints in parens
    for w in tok.findall(t2): occ[w].append((src,t))
words=sorted(occ)
def bad(d):
    r=subprocess.run(["hunspell","-d",d,"-l"],input="\n".join(words),capture_output=True,text=True)
    return set(r.stdout.split())
mx=bad("es_MX"); es=bad("es_ES"); do=bad("es_DO")
flag=sorted(mx & do)   # unknown in both LatAm dicts
print(len(words),"Wortformen; unbekannt in es_MX und es_DO:",len(flag),file=sys.stderr)
with open('flag.txt','w') as f:
    for w in sorted(flag,key=lambda w:(-len(occ[w]),w.lower())):
        srcs=occ[w]
        f.write(f"{w}\t{len(srcs)}\t{'ES-ok' if w not in es else ''}\t{srcs[0][0]}\t{srcs[0][1][:90]}\n")
json.dump({w:occ[w] for w in flag},open('flag.json','w'),ensure_ascii=False)
