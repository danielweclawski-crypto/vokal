"""Prüft die Lernreihenfolge nach der Regel vom 19.12.2026 (Daniel):
Kein Wort und keine Form darf abgefragt werden, bevor sie gezeigt wurde.

Abgefragt ist, was man selbst wissen muss: die Lösung einer Lücke, die richtige Antwort einer Auswahl und die ganze Lösung
einer Übersetzung. Geprüft werden Grammatik-Übungen, Mischrunden und Kapitel-Abschlusstests.

Als gezeigt gilt, was in der Lektionsreihenfolge (Dialog → Neue Wörter → Grammatik) vorher kam:
  - Wortkarten (spanisch und Beispielsatz) bis einschließlich der eigenen Lektion,
  - Dialogzeilen bis einschließlich der eigenen Lektion,
  - Beispielsätze der Grammatik bis einschließlich des eigenen Themas.
Steht ein Wort nur in einer Erklärungstabelle (z. B. »11 once · 12 doce …«), zählt das nicht als gelernt.
Ausnahmen: Verbformen (aus den Verbtabellen), deren Grundform schon gezeigt wurde, oder die die Erklärung selbst zeigt,
dazu Formen eines gezeigten Worts (Mehrzahl, männlich/weiblich), kleine Funktionswörter und Eigennamen.

Aufruf: python3 werkzeuge/pruefe_reihenfolge.py [inhalte/spanisch/kurs.json] [--alle]
Ausgabe: je Niveau die Zahl der Fundstellen, dann die Fundstellen. Rückgabewert 1, wenn es Fundstellen gibt."""
import json, re, sys, unicodedata, collections

pfad = next((a for a in sys.argv[1:] if not a.startswith("--")), "inhalte/spanisch/kurs.json")
k = json.load(open(pfad, encoding="utf-8"))
W = {w["id"]: w for w in k["woerter"]}
G = {g["id"]: g for g in k["grammatik"]}

def ohne_akzent(t):
    t = unicodedata.normalize("NFD", t)
    return "".join(c for c in t if unicodedata.category(c) != "Mn" or c == "\u0303")  # ñ bleibt
def woerter(text, eigennamen=False):
    """Kleingeschriebene Wörter ohne Klammerinhalt. Mit eigennamen=True auch die groß geschriebenen Wörter mitten im Satz."""
    text = re.sub(r"\([^)]*\)", " ", str(text or ""))
    aus, namen = [], set()
    for satz in re.split(r"[.!?¿¡:;\n«»\"]", text):
        for i, roh in enumerate(re.findall(r"[A-Za-zÁÉÍÓÚÑÜÄÖáéíóúñüäöß]+", satz)):
            if i > 0 and roh[0].isupper(): namen.add(roh.lower())
            aus.append(unicodedata.normalize("NFC", roh.lower()))
    return (aus, namen) if eigennamen else aus

FUNKTION = set("""el la los las lo un una unos unas al del de a en con sin por para que y e o u ni pero si no sí muy más menos
me te se nos le les mi mis tu tus su sus yo tú él ella usted nosotros nosotras ellos ellas ustedes ti mí conmigo contigo
este esta estos estas esto ese esa esos esas eso aquel aquella aquellos aquellas aquello qué quién quiénes cuál cuáles
cómo dónde adónde cuándo cuánto cuánta cuántos cuántas como donde cuando ya también tampoco""".split())

# Verbformen → Grundform (aus den Verbtabellen)
FORM = collections.defaultdict(set)
for v in k.get("verbtabellen", {}).get("verben", []):
    for zeit, formen in v.items():
        if isinstance(formen, list) and formen and all(isinstance(x, str) for x in formen) and zeit not in ("art", "abw"):
            for f in formen:
                for t in woerter(f): FORM[t].add(v["inf"])
        elif isinstance(formen, str) and zeit not in ("inf", "de"):
            for t in woerter(formen): FORM[t].add(v["inf"])

# Eigennamen: im ganzen Kurs groß geschrieben mitten im Satz
NAMEN = set()
def namen_sammeln(o):
    if isinstance(o, dict): [namen_sammeln(v) for v in o.values()]
    elif isinstance(o, list): [namen_sammeln(v) for v in o]
    elif isinstance(o, str): NAMEN.update(woerter(o, True)[1])
namen_sammeln(k["kapitel"]); namen_sammeln(k["grammatik"])
NAMEN -= FUNKTION

def form_von(t, bekannt):
    """Ist t eine Form (Mehrzahl, Geschlecht, Verkleinerung) eines bekannten Worts?"""
    a = ohne_akzent(t)
    kand = {a}
    for end, ersatz in (("es", ""), ("s", ""), ("a", "o"), ("as", "o"), ("as", "os"), ("os", "o"), ("o", "a"), ("ces", "z")):
        if a.endswith(end) and len(a) > len(end) + 2: kand.add(a[: -len(end)] + ersatz)
    return any(x in bekannt for x in kand)

# Alle spanischen Wörter des Kurses: damit erkennt die Prüfung deutsche Antwortmöglichkeiten
SPANISCH = set()
for w in k["woerter"]: SPANISCH.update(woerter(w["es"])); SPANISCH.update(woerter((w.get("beispiel") or {}).get("es", "")))
for kap in k["kapitel"]:
    for l in kap["lektionen"]:
        for z in l.get("dialog", []): SPANISCH.update(woerter(z.get("es", "")))
SPANISCH.update(FORM)
DEUTSCH = set("der die das den dem des ist sind war nicht und ich du wir ihr ein eine einen einem jemanden jemand von zu zum auf bei sehr man als sich wurde hat haben wird ging sah gleich beides oder".split())
def spanisch(o):
    t = woerter(o)
    if not t or re.search(r"[äöüß]", o.lower()) or any(x in DEUTSCH for x in t): return False
    return sum(x in SPANISCH or x in FUNKTION for x in t) / len(t) >= 0.5

KLITIKA = re.compile(r"(?:me|te|se|nos|os|le|les|lo|la|los|las)(?:lo|la|los|las|le|les)?$")
def stamm_bekannt(t, infinitive):
    """t ist eine Verbform (auch mit angehängtem Pronomen) eines bekannten Verbs: gleicher Stamm, auch mit e→ie, o→ue, e→i."""
    a = ohne_akzent(t)
    kand = {a}
    m = KLITIKA.search(a)
    if m and len(a) - len(m.group(0)) >= 3: kand.add(a[: m.start()])
    for inf in infinitive:
        st = ohne_akzent(inf)[:-2]
        if len(st) < 3: continue
        varianten = {st, st.replace("e", "ie", 1), st.replace("o", "ue", 1), st.replace("e", "i", 1), st.replace("u", "ue", 1),
                     st[:-1] + "qu" if st.endswith("c") else st, st[:-1] + "gu" if st.endswith("g") else st, st[:-1] + "c" if st.endswith("z") else st}
        if any(x.startswith(v) for x in kand for v in varianten): return True
    return False
GRUNDFORM_VON = collections.defaultdict(set)   # Verbform → Grundformen, auch mit Pronomen dran
for f, infs in FORM.items(): GRUNDFORM_VON[ohne_akzent(f)] |= infs
def verb_gezeigt(t, bekannt):
    """t ist eine Form eines Verbs, von dem schon eine andere Form gezeigt wurde (gusta → haya gustado)."""
    a = ohne_akzent(t); kand = {a}
    m = KLITIKA.search(a)
    if m and len(a) - len(m.group(0)) >= 2: kand.add(a[: m.start()])
    for x in kand:
        if x in bekannt: return True
        for inf in GRUNDFORM_VON.get(x, ()):
            if ohne_akzent(inf) in bekannt or any(ohne_akzent(f) in bekannt for f, i in FORM.items() if inf in i): return True
    return False
def zahlwort(t, bekannt):
    """Zusammengesetzte Zahlen aus gezeigten Teilen: veintiséis = veinti + seis."""
    a = ohne_akzent(t)
    for vor in ("veinti", "dieci"):
        if a.startswith(vor) and a[len(vor):] in bekannt: return True
    return False
def ableitung_bekannt(t, bekannt):
    """Abgeleitete Formen, um die es im Thema geht: -mente, -ísimo, -ito/-ita, Partizip auf -ado/-ido."""
    a = ohne_akzent(t)
    for vor in ("re", "des", "sobre", "in", "im"):
        if a.startswith(vor) and len(a) - len(vor) >= 4 and (a[len(vor):] in bekannt or form_von(a[len(vor):], bekannt) or verb_gezeigt(a[len(vor):], bekannt)): return True
    if a + "o" in bekannt or a + "de" in bekannt: return True   # buen → bueno, gran → grande
    for end, basis in (("amente", "o"), ("mente", ""), ("isimo", "o"), ("isima", "o"), ("isimos", "o"), ("isimas", "o"),
                       ("isima", "e"), ("isimo", "e"), ("ito", "o"), ("ita", "a"), ("itos", "os"), ("itas", "as"), ("cito", ""), ("cita", "")):
        if a.endswith(end) and len(a) - len(end) >= 3:
            b = a[: -len(end)] + basis
            if b in bekannt or b + "e" in bekannt or form_von(b, bekannt): return True
    return False

def abgefragt(u):
    """Liste der Texte, deren Wörter man selbst wissen muss."""
    if u["typ"] == "luecke": return [u["loesung"][0]] if u.get("loesung") else []
    if u["typ"] == "auswahl":
        o = u["optionen"][u["richtig"]]
        return [o] if spanisch(o) else []
    if u["typ"] == "uebersetzen": lo = u.get("loesung"); return [lo[0] if isinstance(lo, list) else lo]
    return []   # Satzbau: die Bausteine stehen auf dem Bildschirm

gezeigt = set()           # Wörter (ohne Akzent), gezeigt als Karte, Dialog oder Beispielsatz
grundformen = set()       # Infinitive, die schon gezeigt wurden
erklaert = set()          # Verbformen und Funktionswörter aus Erklärungen
funde = []
def lerne(text):
    for t in woerter(text):
        gezeigt.add(ohne_akzent(t))
        if re.search(r"(ar|er|ir|arse|erse|irse)$", t): grundformen.add(t.removesuffix("se"))
def pruefe(u, wo, niveau, gid):
    fehlend = []
    hinweis = set(t for x in re.findall(r"\(([^)]*)\)", u.get("satz", "")) for t in woerter(x))   # z. B. (caminar)
    infinitive = grundformen | {t for t in hinweis if re.search(r"(ar|er|ir)$", t)}
    for text in abgefragt(u):
        for t in woerter(text):
            a = ohne_akzent(t)
            if a in gezeigt or t in FUNKTION or t in NAMEN or form_von(t, gezeigt): continue
            if FORM.get(t) and (FORM[t] & infinitive or t in erklaert): continue
            basis = gezeigt | {ohne_akzent(x) for x in hinweis} | {ohne_akzent(x) for x in woerter(re.sub(r"_+", " ", u.get("satz", "")))}
            if t in hinweis or stamm_bekannt(t, infinitive) or ableitung_bekannt(t, basis) or verb_gezeigt(t, basis) or zahlwort(t, gezeigt): continue
            fehlend.append(t)
    if fehlend:
        frage = u.get("satz") or u.get("frage") or u.get("de") or ""
        funde.append((niveau, wo, gid, sorted(set(fehlend)), frage))

stand = {}   # Lektion → (gezeigt, grundformen, Niveau) nach ihrem Ende
misch = {m["id"]: m for m in k.get("mischrunden", [])}
fertige_themen = set(); misch_erledigt = set()
for kap in k["kapitel"]:
    niv = kap.get("niveau", "A1")
    for l in kap["lektionen"]:
        for z in l.get("dialog", []): lerne(z.get("es", ""))
        for wid in l.get("woerter", []):
            w = W[wid]; lerne(w["es"]); lerne((w.get("beispiel") or {}).get("es", ""))
        g = G.get(l.get("grammatik"))
        if g:
            for b in g.get("beispiele", []): lerne(b["es"])
            for t in woerter(g.get("erklaerung", "")):
                if t in FORM or t in FUNKTION: erklaert.add(t)
            for i, u in enumerate(g["uebungen"]): pruefe(u, f"{l['id']} Übung {i + 1}", niv, g["id"])
            fertige_themen.add(g["id"])
        for mid, m in misch.items():
            if mid not in misch_erledigt and all(n in fertige_themen for n in m["nach"]):
                misch_erledigt.add(mid)
                for i, u in enumerate(m["uebungen"]): pruefe(u, f"Mischrunde {mid} Aufgabe {i + 1} (nach {l['id']})", niv, mid)
        for s in l.get("sprechen", []): lerne(s)
        stand[l["id"]] = (set(gezeigt), set(grundformen), niv)
    for i, u in enumerate(kap.get("abschlusstest") or []): pruefe(u, f"{kap['id']} Abschlusstest {i + 1}", niv, "test")

# Lesen und Hören (2026-12-21): Alltagstexte und Durchsagen dürfen nur Wörter enthalten, die bis zu ihrer Lektion gezeigt wurden.
def texte_von(x):
    t = []
    for a in ("kopf", "fuss", "text"): t.append(x.get(a, ""))
    t += [s[0] for s in x.get("schilder", [])] + x.get("zeilen", []) if x.get("art") != "bon" else [s[0] for s in x.get("schilder", [])]
    if x.get("art") == "bon": t += [p[0] for p in x.get("posten", [])] + [x["summe"][0]] + [z[0] for z in x.get("zeilen", [])]
    for g in x.get("gruppen", []): t += [g["name"]] + [p[0] for p in g["posten"]]
    t += x.get("spalten", []) + [m[1] for m in x.get("nachrichten", [])] + [u[0] for u in x.get("uebersetzung", [])]
    return [s if not isinstance(s, list) else " ".join(map(str, s)) for s in t]
for x in k.get("alltagstexte", []) + k.get("durchsagen", []):
    gez, grund, niv = stand[x["nach"]]
    erlaubt = {ohne_akzent(n.lower()) for n in x.get("namen", [])}
    fehlend = []
    for text in texte_von(x):
        for t in woerter(text.lower()):
            a = ohne_akzent(t)
            if a in gez or a in erlaubt or t in FUNKTION or form_von(t, gez) or zahlwort(t, gez): continue
            if FORM.get(t) and FORM[t] & grund: continue
            if stamm_bekannt(t, grund) or verb_gezeigt(t, gez) or ableitung_bekannt(t, gez): continue
            fehlend.append(t)
    if fehlend: funde.append((niv, f"{x['id']} ({'Durchsage' if 'ort' in x else 'Alltagstext'}, nach {x['nach']})", "lesen", sorted(set(fehlend)), x.get("titel") or x.get("ort")))

zahl = collections.Counter(f[0] for f in funde)
print("Abgefragt, bevor gezeigt (Regel vom 19.12.2026):")
for n in ["A1", "A2", "B1", "B2", "C1", "C2"]: print(f"  {n}: {zahl[n]} Fundstellen")
for f in (funde if "--alle" in sys.argv else funde[:60]):
    print(f"  {f[0]} {f[1]} [{f[2]}] fehlt: {', '.join(f[3])}  –  {f[4]}")
if len(funde) > 60 and "--alle" not in sys.argv: print(f"  … und {len(funde) - 60} weitere (--alle zeigt alle)")
sys.exit(1 if funde else 0)
