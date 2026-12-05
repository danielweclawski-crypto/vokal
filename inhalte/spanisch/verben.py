# Verbtabellen zum Nachschlagen (lateinamerikanisches Standardspanisch: ustedes statt vosotros).
# Die Formen werden aus Regeln plus ausdrücklichen Ausnahmen erzeugt und beim Bau in kurs.json geschrieben.
# Jede Abweichung vom reinen Muster wird markiert, damit die App sie hervorheben kann.

PERSONEN = ["yo", "tú", "él / ella / usted", "nosotros", "ellos / ellas / ustedes"]
ZEITEN = [
    ("presente", "Presente", "Gegenwart: was jetzt oder regelmäßig passiert."),
    ("indefinido", "Pretérito indefinido", "Abgeschlossene Vergangenheit: ayer, el año pasado, una vez."),
    ("imperfecto", "Imperfecto", "Vergangenheit als Hintergrund und Gewohnheit: antes, siempre, cuando era niño."),
    ("perfecto", "Pretérito perfecto", "he + Partizip: hoy, ya, todavía no. In Lateinamerika seltener als das Indefinido."),
    ("futuro", "Futuro", "Zukunft und Vermutung. Im Alltag oft auch: voy a + Infinitiv."),
    ("condicional", "Condicional", "würde: Wünsche, Höflichkeit, Bedingungen (me gustaría, podría)."),
    ("subjuntivo", "Presente de subjuntivo", "Nach quiero que, ojalá, para que, cuando (Zukunft)."),
    ("subj_imperfecto", "Imperfecto de subjuntivo", "Si tuviera …, quería que … Die Form auf -se (tuviese) gilt genauso."),
]
PRON_REFL = ["me", "te", "se", "nos", "se"]
HABER = ["he", "has", "ha", "hemos", "han"]

STARK, SCHWACH = "aeoáéó", "iuíúü"
AKZENT = str.maketrans("aeiou", "áéíóú")
OHNE = str.maketrans("áéíóú", "aeiou")


def kerne(w):
    """Vokalkerne (Silben) eines Wortes als Liste von (start, ende)."""
    w = w.lower(); res = []; i = 0
    while i < len(w):
        c = w[i]
        if c in STARK + SCHWACH:
            # stummes u in que/qui/gue/gui
            if c == "u" and i > 0 and w[i - 1] in "qg" and i + 1 < len(w) and w[i + 1] in "eiéí":
                i += 1; continue
            j = i + 1
            while j < len(w) and w[j] in STARK + SCHWACH:
                # zwei starke Vokale = Hiat, neue Silbe; akzentuiertes schwaches = Hiat
                if (w[j] in STARK and w[j - 1] in STARK) or w[j] in "íú" or w[j - 1] in "íú":
                    break
                j += 1
            res.append((i, j)); i = j
        else:
            i += 1
    return res


def mit_klitikon(form, klitikon):
    """levanta + te -> levántate; pon + te -> ponte."""
    if any(c in form for c in "áéíóú"):
        return form + klitikon
    k = kerne(form)
    if len(k) < 2 and len(klitikon) <= 3:
        return form + klitikon
    # Betonte Silbe der Grundform (endet auf Vokal, n, s -> vorletzte, sonst letzte)
    idx = len(k) - 2 if form[-1] in "aeiouns" and len(k) >= 2 else len(k) - 1
    s, e = k[idx]; teil = form[s:e]
    stark = [i for i, c in enumerate(teil) if c in STARK]
    pos = s + (stark[0] if stark else len(teil) - 1)
    return form[:pos] + form[pos].translate(AKZENT) + form[pos + 1:] + klitikon


class V:
    def __init__(self, inf, de, **kw):
        self.refl = inf.endswith("se") and inf[:-2][-2:] in ("ar", "er", "ir", "ír")
        self.inf = inf[:-2] if self.refl else inf
        self.anzeige = inf
        self.de = de
        self.kw = kw

    # --- Hilfen
    def typ(self):
        return "ir" if self.inf.endswith(("ir", "ír")) else self.inf[-2:]

    def stamm(self):
        return self.inf[:-2]

    def regel(self):
        """Reines Muster ohne Ausnahmen, ohne Schreibänderungen (zum Markieren)."""
        st, t = self.stamm(), self.typ()
        ar = t == "ar"
        z = {
            "presente": [st + e for e in (["o", "as", "a", "amos", "an"] if ar else ["o", "es", "e", "emos" if t == "er" else "imos", "en"])],
            "indefinido": [st + e for e in (["é", "aste", "ó", "amos", "aron"] if ar else ["í", "iste", "ió", "imos", "ieron"])],
            "imperfecto": [st + e for e in (["aba", "abas", "aba", "ábamos", "aban"] if ar else ["ía", "ías", "ía", "íamos", "ían"])],
            "futuro": [self.inf.translate(OHNE) + e for e in ["é", "ás", "á", "emos", "án"]],
            "condicional": [self.inf.translate(OHNE) + e for e in ["ía", "ías", "ía", "íamos", "ían"]],
            "subjuntivo": [st + e for e in (["e", "es", "e", "emos", "en"] if ar else ["a", "as", "a", "amos", "an"])],
        }
        b = st + ("a" if ar else "ie")
        z["subj_imperfecto"] = [b + "ra", b + "ras", b + "ra", b[:-1] + b[-1].translate(AKZENT) + "ramos", b + "ran"]
        z["part"] = st + ("ado" if ar else "ido")
        z["ger"] = st + ("ando" if ar else "iendo")
        z["imp"] = [z["presente"][2], "no " + z["subjuntivo"][1], z["subjuntivo"][2], z["subjuntivo"][4]]
        z["perfecto"] = [h + " " + z["part"] for h in HABER]
        return z

    def formen(self):
        kw, st, t = self.kw, self.stamm(), self.typ()
        ar, er = t == "ar", t == "er"
        wechsel = kw.get("wechsel")  # "ie", "ue", "i", "u-ue" (jugar)
        akz = kw.get("akzent")       # envío, continúo, prohíbo, reúno

        def stammwechsel(s):
            if wechsel == "ie":
                i = s.rfind("e"); return s[:i] + "ie" + s[i + 1:]
            if wechsel == "ue":
                i = s.rfind("o"); return s[:i] + "ue" + s[i + 1:]
            if wechsel == "u-ue":
                i = s.rfind("u"); return s[:i] + "ue" + s[i + 1:]
            if wechsel == "i":
                i = s.rfind("e"); return s[:i] + "i" + s[i + 1:]
            if akz:
                i = max(s.rfind("i"), s.rfind("u")); return s[:i] + s[i].translate(AKZENT) + s[i + 1:]
            return s

        def schwach(s):
            """-ir-Verben: e->i, o->u in schwachen Formen (sintió, durmió, sintamos)."""
            if t != "ir" or not wechsel: return s
            if wechsel in ("ie", "i"):
                i = s.rfind("e"); return s[:i] + "i" + s[i + 1:]
            if wechsel == "ue":
                i = s.rfind("o"); return s[:i] + "u" + s[i + 1:]
            return s

        def vor_e(s):  # Schreibung vor e/é (nur -ar)
            if s.endswith("c"): return s[:-1] + "qu"
            if s.endswith("gu"): return s[:-2] + "gü"
            if s.endswith("g"): return s + "u"
            if s.endswith("z"): return s[:-1] + "c"
            return s

        def vor_ao(s):  # Schreibung vor a/o (-er/-ir)
            if kw.get("zc"): return s[:-1] + "zc"
            if s.endswith("gu") and t == "ir" and self.inf.endswith("guir"): return s[:-2] + "g"
            if s.endswith("g"): return s[:-1] + "j"
            if s.endswith("c") and not ar: return s[:-1] + "z"
            return s

        uir = self.inf.endswith("uir") and not self.inf.endswith("guir")
        vokalstamm = (not ar) and (st[-1:] in ("a", "e", "o") or uir)   # leer, caer, oír, construir

        # Presente
        if ar:
            endungen = ["o", "as", "a", "amos", "an"]
        else:
            endungen = ["o", "es", "e", "emos" if er else "imos", "en"]
        pres = []
        for i, e in enumerate(endungen):
            s = st if i == 3 else stammwechsel(st)
            if uir and i != 3: s = s + "y"
            if i == 0 and not ar and not uir: s = vor_ao(s) if not wechsel else vor_ao(s)
            pres.append(s + e)
        yo = kw.get("yo")
        if yo: pres[0] = yo
        pres = kw.get("presente", pres)

        # Indefinido
        stark = kw.get("pret")  # starker Stamm: tuv, pud, dij ...
        if stark:
            j = stark.endswith("j")
            ind = [stark + "e", stark + "iste", stark + ("o" if not stark.endswith("c") else ""), stark + "imos", stark + ("eron" if j else "ieron")]
            if stark.endswith("c"):  # hic -> hizo
                ind[2] = stark[:-1] + "zo"
        elif ar:
            ind = [vor_e(st) + "é", st + "aste", st + "ó", st + "amos", st + "aron"]
        elif vokalstamm:
            if uir:
                ind = [st + "í", st + "iste", st + "yó", st + "imos", st + "yeron"]
            else:
                ind = [st + "í", st + "íste", st + "yó", st + "ímos", st + "yeron"]
        else:
            ind = [st + "í", st + "iste", schwach(st) + "ió", st + "imos", schwach(st) + "ieron"]
        ind = kw.get("indefinido", ind)

        # Imperfecto
        if ar:
            imp = [st + e for e in ["aba", "abas", "aba", "ábamos", "aban"]]
        else:
            imp = [st + e for e in ["ía", "ías", "ía", "íamos", "ían"]]
        imp = kw.get("imperfecto", imp)

        # Futuro / Condicional
        fs = kw.get("fut", self.inf.translate(OHNE))
        fut = [fs + e for e in ["é", "ás", "á", "emos", "án"]]
        cond = [fs + e for e in ["ía", "ías", "ía", "íamos", "ían"]]

        # Subjuntivo presente: vom yo-Stamm
        if ar:
            sub = []
            for i, e in enumerate(["e", "es", "e", "emos", "en"]):
                s = st if i == 3 else stammwechsel(st)
                sub.append(vor_e(s) + e)
        else:
            yostamm = pres[0][:-1]
            if akz:
                sub = [(st if i == 3 else yostamm) + e for i, e in enumerate(["a", "as", "a", "amos", "an"])]
            elif wechsel and not yo:
                sub = []
                for i, e in enumerate(["a", "as", "a", "amos", "an"]):
                    if i == 3:
                        s = schwach(st) if t == "ir" else st
                        s = vor_ao(s) if s.endswith(("g", "c", "gu")) or kw.get("zc") else s
                    else:
                        s = yostamm
                    sub.append(s + e)
            else:
                sub = [yostamm + e for e in ["a", "as", "a", "amos", "an"]]
        sub = kw.get("subjuntivo", sub)

        # Imperfecto de subjuntivo aus 3. Pl. Indefinido
        b = ind[4][:-3]
        si = [b + "ra", b + "ras", b + "ra", b[:-1] + b[-1].translate(AKZENT) + "ramos", b + "ran"]

        part = kw.get("part")
        if not part:
            if ar: part = st + "ado"
            elif vokalstamm and not uir: part = st + "ído"
            else: part = st + "ido"
        if kw.get("ger"):
            ger = kw["ger"]
        elif ar:
            ger = st + "ando"
        elif vokalstamm:
            ger = st + "yendo"
        else:
            ger = schwach(st) + "iendo"

        tu = kw.get("imp_tu", pres[2])
        impv = [tu, "no " + sub[1], sub[2], sub[4]]

        z = {"presente": pres, "indefinido": ind, "imperfecto": imp, "futuro": fut, "condicional": cond,
             "subjuntivo": sub, "subj_imperfecto": si, "part": part, "ger": ger, "imp": impv,
             "perfecto": [h + " " + part for h in HABER]}
        for weg in kw.get("ohne", []):
            z.pop(weg, None)
        return z

    def daten(self):
        z, r = self.formen(), self.regel()
        abw = []
        for k, v in z.items():
            if isinstance(v, list):
                for i, f in enumerate(v):
                    if k in r and r[k][i] != f: abw.append(f"{k}{i}")
            elif k in r and r[k] != v:
                abw.append(k)
        # Reflexiv: Pronomen davor, beim bejahten Imperativ und Gerundium angehängt
        if self.refl:
            for k in ("presente", "indefinido", "imperfecto", "futuro", "condicional", "subjuntivo", "subj_imperfecto", "perfecto"):
                if k in z: z[k] = [p + " " + f for p, f in zip(PRON_REFL, z[k])]
            if "imp" in z:
                tu, neg, ud, uds = z["imp"]
                z["imp"] = [mit_klitikon(tu, "te"), "no te " + neg[3:], mit_klitikon(ud, "se"), mit_klitikon(uds, "se")]
            z["ger"] = mit_klitikon(z["ger"], "se")
        kw = self.kw; art = []
        uir = self.inf.endswith("uir") and not self.inf.endswith("guir")
        if any(k in kw for k in ("presente", "indefinido", "imperfecto", "subjuntivo", "yo", "pret", "fut", "imp_tu")) or kw.get("zc") or uir \
                or (self.typ() != "ar" and self.stamm()[-1:] in ("a", "e", "o")):
            art.append("unregelmäßig")
        w = kw.get("wechsel")
        if w: art.append({"ie": "e → ie", "ue": "o → ue", "i": "e → i", "u-ue": "u → ue"}[w])
        if kw.get("akzent"): art.append("Akzent: " + ("ú" if "ú" in z["presente"][0] else "í"))
        if kw.get("part") and "part" in abw and "unregelmäßig" not in art: art.append("Partizip unregelmäßig")
        if not art: art.append("Schreibung ändert sich" if abw else "regelmäßig")
        d = {"inf": self.anzeige, "de": self.de, "art": art, "abw": abw, **z}
        if self.kw.get("notiz"): d["notiz"] = self.kw["notiz"]
        return d


PONER = dict(yo="pongo", pret="pus", fut="pondr", part="puesto", imp_tu="pon")
TENER = dict(yo="tengo", wechsel="ie", pret="tuv", fut="tendr", imp_tu="ten")
HACER = dict(yo="hago", pret="hic", fut="har", part="hecho", imp_tu="haz")
VENIR = dict(yo="vengo", wechsel="ie", pret="vin", fut="vendr", imp_tu="ven", ger="viniendo")

VERBEN = [
    # Die wichtigsten unregelmäßigen
    V("ser", "sein (Wesen, Herkunft, Beruf)", presente=["soy", "eres", "es", "somos", "son"], indefinido=["fui", "fuiste", "fue", "fuimos", "fueron"],
      imperfecto=["era", "eras", "era", "éramos", "eran"], subjuntivo=["sea", "seas", "sea", "seamos", "sean"], imp_tu="sé", part="sido", ger="siendo",
      notiz="ser für Wesen, Herkunft, Beruf, Uhrzeit. estar für Ort und Zustand."),
    V("estar", "sein (Ort, Zustand)", presente=["estoy", "estás", "está", "estamos", "están"], pret="estuv",
      subjuntivo=["esté", "estés", "esté", "estemos", "estén"], imp_tu="está"),
    V("tener", "haben", **TENER, notiz="tener que + Infinitiv = müssen: Tengo que irme."),
    V("haber", "haben (Hilfsverb) / es gibt", presente=["he", "has", "ha", "hemos", "han"], pret="hub", fut="habr",
      subjuntivo=["haya", "hayas", "haya", "hayamos", "hayan"], ohne=["imp", "perfecto"],
      notiz="Als „es gibt“ immer hay (hubo, había, habrá, haya). Sonst Hilfsverb: he comido."),
    V("hacer", "machen, tun", **HACER, notiz="Wetter: Hace calor. Zeit: hace dos años = vor zwei Jahren."),
    V("ir", "gehen, fahren", presente=["voy", "vas", "va", "vamos", "van"], indefinido=["fui", "fuiste", "fue", "fuimos", "fueron"],
      imperfecto=["iba", "ibas", "iba", "íbamos", "iban"], subjuntivo=["vaya", "vayas", "vaya", "vayamos", "vayan"], imp_tu="ve", ger="yendo",
      notiz="ir a + Infinitiv = Zukunft: Voy a comer. Das Indefinido ist gleich wie bei ser."),
    V("poder", "können", wechsel="ue", pret="pud", fut="podr", ger="pudiendo", ohne=["imp"]),
    V("decir", "sagen", yo="digo", wechsel="i", pret="dij", fut="dir", part="dicho", imp_tu="di", ger="diciendo"),
    V("dar", "geben", presente=["doy", "das", "da", "damos", "dan"], indefinido=["di", "diste", "dio", "dimos", "dieron"],
      subjuntivo=["dé", "des", "dé", "demos", "den"]),
    V("ver", "sehen", presente=["veo", "ves", "ve", "vemos", "ven"], indefinido=["vi", "viste", "vio", "vimos", "vieron"],
      imperfecto=["veía", "veías", "veía", "veíamos", "veían"], part="visto"),
    V("saber", "wissen, können (gelernt)", yo="sé", pret="sup", fut="sabr", subjuntivo=["sepa", "sepas", "sepa", "sepamos", "sepan"],
      notiz="saber nadar = schwimmen können. Im Indefinido oft: erfahren (Supe la noticia)."),
    V("querer", "wollen, lieben", wechsel="ie", pret="quis", fut="querr", notiz="Höflich: quisiera = ich hätte gern."),
    V("poner", "stellen, legen", **PONER),
    V("venir", "kommen", **VENIR),
    V("salir", "hinausgehen, abfahren", yo="salgo", fut="saldr", imp_tu="sal"),
    V("traer", "bringen", yo="traigo", pret="traj", ger="trayendo", part="traído"),
    V("oír", "hören", presente=["oigo", "oyes", "oye", "oímos", "oyen"], indefinido=["oí", "oíste", "oyó", "oímos", "oyeron"],
      subjuntivo=["oiga", "oigas", "oiga", "oigamos", "oigan"], imperfecto=["oía", "oías", "oía", "oíamos", "oían"],
      fut="oir", ger="oyendo", part="oído", imp_tu="oye", notiz="¡Oiga! ist die höfliche Art, jemanden anzusprechen."),
    V("caer", "fallen", yo="caigo", part="caído"),
    V("conocer", "kennen, kennenlernen", zc=True),
    V("conducir", "fahren (Auto)", zc=True, pret="conduj", notiz="In Lateinamerika sagt man meist manejar."),
    V("andar", "gehen, laufen", pret="anduv"),
    V("seguir", "folgen, weitermachen", wechsel="i"),
    V("dormir", "schlafen", wechsel="ue"),
    V("morir", "sterben", wechsel="ue", part="muerto"),
    V("pedir", "bitten, bestellen", wechsel="i"),
    V("sentir", "fühlen, bedauern", wechsel="ie", notiz="Lo siento = Es tut mir leid."),
    V("reír", "lachen", presente=["río", "ríes", "ríe", "reímos", "ríen"], indefinido=["reí", "reíste", "rio", "reímos", "rieron"],
      subjuntivo=["ría", "rías", "ría", "riamos", "rían"], imperfecto=["reía", "reías", "reía", "reíamos", "reían"],
      fut="reir", part="reído", ger="riendo", imp_tu="ríe"),
    V("freír", "frittieren, braten", presente=["frío", "fríes", "fríe", "freímos", "fríen"], indefinido=["freí", "freíste", "frio", "freímos", "frieron"],
      subjuntivo=["fría", "frías", "fría", "friamos", "frían"], imperfecto=["freía", "freías", "freía", "freíamos", "freían"],
      fut="freir", part="frito", ger="friendo", imp_tu="fríe", notiz="Partizip frito, seltener auch freído."),
    V("leer", "lesen"),
    V("creer", "glauben"),
    V("construir", "bauen"),
    V("destruir", "zerstören"),
    V("huir", "fliehen", indefinido=["hui", "huiste", "huyó", "huimos", "huyeron"]),
    V("elegir", "wählen, aussuchen", wechsel="i"),
    V("jugar", "spielen", wechsel="u-ue"),
    V("suponer", "annehmen, vermuten", **{**PONER, "yo": "supongo", "pret": "supus", "fut": "supondr", "part": "supuesto", "imp_tu": "supón"}),
    V("detener", "anhalten, festnehmen", **{**TENER, "yo": "detengo", "pret": "detuv", "fut": "detendr", "imp_tu": "detén"}),
    V("sostener", "halten, behaupten", **{**TENER, "yo": "sostengo", "pret": "sostuv", "fut": "sostendr", "imp_tu": "sostén"}),
    V("deshacer", "auspacken, rückgängig machen", **{**HACER, "yo": "deshago", "pret": "deshic", "fut": "deshar", "part": "deshecho", "imp_tu": "deshaz"}),
    # Stammwechsel
    V("pensar", "denken", wechsel="ie"),
    V("empezar", "anfangen", wechsel="ie"),
    V("cerrar", "schließen", wechsel="ie"),
    V("entender", "verstehen", wechsel="ie"),
    V("perder", "verlieren, verpassen", wechsel="ie"),
    V("preferir", "lieber mögen", wechsel="ie"),
    V("recomendar", "empfehlen", wechsel="ie"),
    V("negar", "verneinen, abstreiten", wechsel="ie"),
    V("defender", "verteidigen", wechsel="ie"),
    V("sugerir", "vorschlagen", wechsel="ie"),
    V("advertir", "warnen, hinweisen", wechsel="ie"),
    V("encontrar", "finden", wechsel="ue"),
    V("volver", "zurückkehren", wechsel="ue", part="vuelto", notiz="volver a + Infinitiv = etwas wieder tun: Vuelvo a llamar."),
    V("contar", "zählen, erzählen", wechsel="ue"),
    V("recordar", "sich erinnern an", wechsel="ue"),
    V("costar", "kosten", wechsel="ue"),
    V("probar", "probieren", wechsel="ue"),
    V("almorzar", "zu Mittag essen", wechsel="ue"),
    V("devolver", "zurückgeben", wechsel="ue", part="devuelto"),
    V("resolver", "lösen", wechsel="ue", part="resuelto"),
    V("soler", "gewöhnlich tun", wechsel="ue", ohne=["imp", "futuro", "condicional", "indefinido"], notiz="Immer mit Infinitiv: Suelo desayunar a las ocho. Für die Vergangenheit nimmt man das Imperfecto: Solía desayunar a las ocho."),
    V("rogar", "bitten, flehen", wechsel="ue"),
    V("aprobar", "bestehen, genehmigen", wechsel="ue"),
    V("repetir", "wiederholen", wechsel="i"),
    V("servir", "dienen, servieren", wechsel="i"),
    V("conseguir", "erreichen, bekommen", wechsel="i"),
    # Schreibänderungen und Akzente
    V("buscar", "suchen"),
    V("llegar", "ankommen"),
    V("pagar", "bezahlen"),
    V("tocar", "berühren, spielen (Instrument)"),
    V("sacar", "herausnehmen, (Foto) machen"),
    V("explicar", "erklären"),
    V("apagar", "ausschalten"),
    V("cruzar", "überqueren"),
    V("averiguar", "herausfinden"),
    V("proteger", "schützen"),
    V("exigir", "verlangen"),
    V("parecer", "scheinen", zc=True),
    V("agradecer", "danken für", zc=True),
    V("ofrecer", "anbieten", zc=True),
    V("nacer", "geboren werden", zc=True),
    V("crecer", "wachsen", zc=True),
    V("merecer", "verdienen (Lob, Strafe)", zc=True),
    V("desaparecer", "verschwinden", zc=True),
    V("convencer", "überzeugen"),
    V("vencer", "besiegen, ablaufen (Frist)"),
    V("enviar", "schicken", akzent=True),
    V("continuar", "weitermachen", akzent=True),
    V("prohibir", "verbieten", akzent=True),
    # Regelmäßige Vorbilder und häufige Verben
    V("hablar", "sprechen", notiz="Vorbild für alle regelmäßigen Verben auf -ar."),
    V("comer", "essen", notiz="Vorbild für alle regelmäßigen Verben auf -er."),
    V("vivir", "leben, wohnen", notiz="Vorbild für alle regelmäßigen Verben auf -ir."),
    V("tomar", "nehmen, trinken"),
    V("llevar", "tragen, mitnehmen"),
    V("dejar", "lassen"),
    V("pasar", "verbringen, passieren"),
    V("quedar", "bleiben, sich verabreden"),
    V("llamar", "rufen, anrufen"),
    V("necesitar", "brauchen"),
    V("trabajar", "arbeiten"),
    V("estudiar", "lernen, studieren"),
    V("esperar", "warten, hoffen"),
    V("comprar", "kaufen"),
    V("viajar", "reisen"),
    V("ayudar", "helfen"),
    V("cambiar", "wechseln, ändern"),
    V("manejar", "fahren (Auto)"),
    V("terminar", "beenden"),
    V("escuchar", "zuhören"),
    V("mirar", "anschauen"),
    V("ganar", "gewinnen, verdienen"),
    V("olvidar", "vergessen"),
    V("reservar", "reservieren"),
    V("alquilar", "mieten"),
    V("gustar", "gefallen", notiz="Meist: me gusta (eine Sache), me gustan (mehrere). Die Person steht davor: te gusta, le gusta, nos gusta, les gusta."),
    V("beber", "trinken"),
    V("aprender", "lernen"),
    V("correr", "rennen"),
    V("deber", "sollen, müssen, schulden"),
    V("vender", "verkaufen"),
    V("romper", "zerbrechen", part="roto"),
    V("escribir", "schreiben", part="escrito"),
    V("abrir", "öffnen", part="abierto"),
    V("descubrir", "entdecken", part="descubierto"),
    V("recibir", "bekommen"),
    V("subir", "hinaufgehen, einsteigen"),
    V("decidir", "entscheiden"),
    V("compartir", "teilen"),
    # Reflexive Verben
    V("llamarse", "heißen"),
    V("levantarse", "aufstehen"),
    V("ducharse", "duschen"),
    V("bañarse", "baden"),
    V("quedarse", "bleiben"),
    V("acostarse", "schlafen gehen", wechsel="ue"),
    V("despertarse", "aufwachen", wechsel="ie"),
    V("sentarse", "sich setzen", wechsel="ie"),
    V("vestirse", "sich anziehen", wechsel="i"),
    V("sentirse", "sich fühlen", wechsel="ie"),
    V("divertirse", "sich amüsieren", wechsel="ie"),
    V("dormirse", "einschlafen", wechsel="ue"),
    V("despedirse", "sich verabschieden", wechsel="i"),
    V("irse", "weggehen", presente=["voy", "vas", "va", "vamos", "van"], indefinido=["fui", "fuiste", "fue", "fuimos", "fueron"],
      imperfecto=["iba", "ibas", "iba", "íbamos", "iban"], subjuntivo=["vaya", "vayas", "vaya", "vayamos", "vayan"], imp_tu="ve", ger="yendo"),
    V("ponerse", "anziehen, werden", **PONER),
    V("equivocarse", "sich irren"),
    V("preocuparse", "sich Sorgen machen"),
    V("quejarse", "sich beschweren"),
    V("casarse", "heiraten"),
    V("mudarse", "umziehen"),
]


def tabellen():
    return {"personen": PERSONEN, "zeiten": [{"id": i, "name": n, "info": t} for i, n, t in ZEITEN],
            "verben": sorted((v.daten() for v in VERBEN), key=lambda d: d["inf"].replace("í", "i"))}


if __name__ == "__main__":
    import sys
    for v in VERBEN:
        if len(sys.argv) > 1 and v.anzeige not in sys.argv[1:]: continue
        d = v.daten()
        print(f"\n== {d['inf']} ({', '.join(d['art'])})  ger={d['ger']}  part={d['part']}")
        for k, *_ in ZEITEN:
            if k in d: print(f"  {k:16} " + ", ".join(d[k]))
        if "imp" in d: print(f"  {'imp':16} " + ", ".join(d["imp"]))
        print("  abw:", " ".join(d["abw"]))
