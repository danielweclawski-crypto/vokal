"""Markiert das Lernwort im Beispielsatz (Idee 3, 2026-12-21).

Für jedes Wort mit Beispielsatz wird beispiel["hl"] = [[start, ende], …] gesetzt (Zeichenpositionen im Satz).
Gefunden werden die Form selbst, Mehrzahl und weibliche/männliche Form, alle Verbformen aus den Verbtabellen
und regelmäßige Formen über den Stamm (auch e→ie, o→ue, e→i). Bei Wendungen zuerst die ganze Wendung.
Was nicht sicher gefunden wird, bleibt unmarkiert (lieber nichts als etwas Falsches).
"""
import re, unicodedata

FUNKTION = set("el la los las lo un una unos unas al del de a en con sin por para que y e o u ni se me te le nos les mi tu su".split())
WORT = re.compile(r"[A-Za-zÁÉÍÓÚÑÜáéíóúñü]+")

def oa(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn" or c == "\u0303")

def varianten(es):
    """Spanische Varianten eines Eintrags als Wortlisten, ohne Artikel, Satzzeichen, Klammern und Auslassungen."""
    aus = []
    for v in es.split(" / "):
        v = re.sub(r"\([^)]*\)|…|\.\.\.", " ", v)
        toks = [oa(x) for x in WORT.findall(v)]
        while toks and toks[0] in ("el", "la", "los", "las") and len(toks) > 1: toks = toks[1:]
        if toks: aus.append(toks)
    return aus

def formen_nomen(t):
    f = {t, t + "s", t + "es"}
    if t.endswith("z"): f.add(t[:-1] + "ces")
    for a, b in (("o", "a"), ("a", "o"), ("os", "as"), ("as", "os")):
        if t.endswith(a): f.add(t[: -len(a)] + b); f.add(t[: -len(a)] + b + "s")
    if t.endswith("on"): f.add(t[:-2] + "ones")
    return f

def markieren(kurs):
    formen = {}
    for v in kurs.get("verbtabellen", {}).get("verben", []):
        fs = formen.setdefault(oa(v["inf"]), set())
        for z, x in v.items():
            if z in ("inf", "de", "art", "abw"): continue
            for f in (x if isinstance(x, list) else [x]):
                if isinstance(f, str):
                    for t in WORT.findall(f): fs.add(oa(t))
    gesamt = 0
    for w in kurs["woerter"]:
        b = w.get("beispiel")
        if not b or not b.get("es"): continue
        satz = b["es"]; toks = [(m.start(), m.end(), oa(m.group())) for m in WORT.finditer(satz)]
        spans = set()
        for var in varianten(w["es"]):
            # ganze Wendung am Stück
            n = len(var)
            if n > 1:
                for i in range(len(toks) - n + 1):
                    if [x[2] for x in toks[i:i + n]] == var: spans.add((toks[i][0], toks[i + n - 1][1]))
                if spans: continue
            inhalt = [t for t in var if t not in FUNKTION] or var
            for j, t in enumerate(inhalt):
                kand = formen_nomen(t)
                inf = re.sub(r"(se|le|les|lo|la|me|te|nos)+$", "", t)
                verbisch = inf in formen or re.search(r"(ar|er|ir)$", inf) and len(inf) >= 4 and (
                    w.get("wortart") == "verb" or inf in formen or (n > 1 and j == 0 and t == var[0]))
                staemme = set()
                if verbisch:
                    kand |= {f for f in formen.get(inf, set()) if len(f) > 2 and f not in FUNKTION and f != "no"} | {inf}
                    st = inf[:-2]
                    if len(st) >= 3:
                        staemme = {st}
                        for a, b2 in (("e", "ie"), ("o", "ue"), ("e", "i"), ("u", "ue")):
                            i = st.rfind(a)
                            if i >= 0: staemme.add(st[:i] + b2 + st[i + 1:])
                        for a, b2 in (("c", "qu"), ("g", "gu"), ("z", "c"), ("c", "zc"), ("g", "j"), ("c", "j")):
                            if st.endswith(a): staemme |= {s[: -1] + b2 for s in list(staemme)}
                for (a, e, x) in toks:
                    if x in kand: spans.add((a, e)); continue
                    if any(x.startswith(s) and len(x) - len(s) <= 8 for s in staemme): spans.add((a, e))
        if spans:
            b["hl"] = sorted([list(s) for s in spans]); gesamt += 1
        else:
            b.pop("hl", None)
    return gesamt
