"""Hilfsfunktionen für die Niveau-Kurse (A2, B1, B2 …).

Kompakte Schreibweise, damit die Inhalte lesbar bleiben:
- Wörter als Tabelle: »lektion | es | de | wortart [genus] | beispiel_es | beispiel_de | notiz«
  lektion = »3.2« (Kapitel 3, Lektion 2). IDs vergibt baue_niveau.py.
- Dialoge als Zeilen: »Sprecher | es | de«
- Grammatik-IDs schreibt man kurz (»g04«), der Bau setzt das Niveau davor (»a2g04«).
Ergebnis hat dasselbe Format wie inhalte/spanisch/kurs.json (A1).
"""

def woerter(text):
    liste = []
    for zeile in text.strip().splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#"):
            continue
        teile = [t.strip() for t in zeile.split("|")]
        if len(teile) not in (6, 7):
            raise ValueError(f"Wortzeile hat {len(teile)} Spalten: {zeile}")
        lek, es, de, art, bes, bde = teile[:6]
        art = art.split()
        w = {"lektion": lek, "es": es, "de": de, "wortart": art[0], "beispiel": {"es": bes, "de": bde}}
        if len(art) > 1:
            w["genus"] = art[1]
        if len(teile) == 7 and teile[6]:
            w["notiz"] = teile[6]
        liste.append(w)
    return liste

def D(text):
    zeilen = []
    for z in text.strip().splitlines():
        z = z.strip()
        if not z:
            continue
        s, e, d = [t.strip() for t in z.split("|")]
        zeilen.append({"sprecher": s, "es": e, "de": d})
    return zeilen

def G(id, titel, kurz, erklaerung, beispiele, uebungen, typische_fehler=None, denkfrage=None):
    g = {"id": id, "titel": titel, "kurz": kurz, "erklaerung": erklaerung,
         "beispiele": [{"es": e, "de": d} for e, d in beispiele], "uebungen": uebungen}
    if typische_fehler:
        g["typische_fehler"] = typische_fehler
    if denkfrage:
        frage, optionen, richtig = denkfrage
        g["denkfrage"] = {"frage": frage, "optionen": optionen, "richtig": richtig}
    return g

def L(satz, loesung, hinweis, de=None):
    u = {"typ": "luecke", "satz": satz, "loesung": loesung if isinstance(loesung, list) else [loesung], "hinweis": hinweis}
    if de:
        u["de"] = de
    return u

def A(frage, optionen, richtig, hinweis):
    return {"typ": "auswahl", "frage": frage, "optionen": optionen, "richtig": richtig, "hinweis": hinweis}

def U(de, loesung, hinweis):
    return {"typ": "uebersetzen", "de": de, "loesung": loesung if isinstance(loesung, list) else [loesung], "hinweis": hinweis}

def B(de, bausteine, hinweis):
    return {"typ": "bauen", "de": de, "loesung": bausteine, "hinweis": hinweis}

def Lek(nr, titel, grammatik, dialog, sprechen, notiz=None):
    l = {"nr": nr, "titel": titel, "grammatik": grammatik, "dialog": D(dialog), "sprechen": sprechen}
    if notiz:
        l["notiz"] = notiz
    return l

def K(nr, titel, beschreibung, kultur, lektionen, abschlusstest):
    return {"nr": nr, "titel": titel, "beschreibung": beschreibung, "kultur": kultur,
            "lektionen": lektionen, "abschlusstest": abschlusstest}


def fertigstellen(niv, woerter_roh, grammatik, kapitel_roh, aussprache=(), spickzettel=(),
                  mischrunden=(), bruecken=(), stolperfallen=()):
    """Wandelt die kompakten Daten eines Niveaus in die Konstanten um, die baue_kurs.py erwartet.

    IDs bekommen das Niveau als Vorsilbe: a2w001, a2g01, a2k01, a2k01l1, a2a01, a2m01, a2b01.
    Wörter werden über ihre Lektionsnummer (»3.2«) den Lektionen zugeordnet.
    """
    import re

    def gid(kurz):
        return f"{niv}{kurz}" if re.fullmatch(r"g\d\d", kurz) else kurz

    woerter, nach_lektion = [], {}
    for i, w in enumerate(woerter_roh, 1):
        w = dict(w)
        w["id"] = f"{niv}w{i:03}"
        nach_lektion.setdefault(w.pop("lektion"), []).append(w["id"])
        woerter.append(w)

    gr = []
    for g in grammatik:
        g = dict(g)
        g["id"] = gid(g["id"])
        gr.append(g)

    kapitel = []
    for k in sorted(kapitel_roh, key=lambda k: k["nr"]):
        kid = f"{niv}k{k['nr']:02}"
        lek = []
        for l in k["lektionen"]:
            neu = {"id": f"{kid}l{l['nr']}", "titel": l["titel"], "grammatik": gid(l["grammatik"]),
                   "woerter": nach_lektion.pop(f"{k['nr']}.{l['nr']}", []),
                   "dialog": l["dialog"], "sprechen": l["sprechen"]}
            if l.get("notiz"):
                neu["notiz"] = l["notiz"]
            lek.append(neu)
        kapitel.append({"id": kid, "titel": k["titel"], "beschreibung": k["beschreibung"], "kultur": k["kultur"],
                        "lektionen": lek, "abschlusstest": k["abschlusstest"]})
    if nach_lektion:
        raise ValueError(f"{niv}: Wörter mit unbekannter Lektion {sorted(nach_lektion)}")

    def mit_ids(liste, buchstabe):
        aus = []
        for i, x in enumerate(liste, 1):
            x = dict(x)
            x["id"] = f"{niv}{buchstabe}{i:02}"
            if "nach" in x:
                x["nach"] = [gid(n) for n in x["nach"]] if isinstance(x["nach"], list) else gid(x["nach"])
            aus.append({"id": x.pop("id"), **x})
        return aus

    return {"WOERTER": woerter, "GRAMMATIK": gr, "KAPITEL": kapitel,
            "AUSSPRACHE": mit_ids(aussprache, "a"), "SPICKZETTEL": list(spickzettel),
            "MISCHRUNDEN": mit_ids(mischrunden, "m"), "BRUECKEN": mit_ids(bruecken, "b"),
            "STOLPERFALLEN": list(stolperfallen)}
