# Kapitel 1 bis 3 des Spanischkurses: Wörter, Grammatik, Lektionen.
# Erzeugt mit baue_kurs.py die Datei kurs.json.

def W(id, es, de, wortart, bsp_es, bsp_de, genus=None, notiz=None):
    w = {"id": id, "es": es, "de": de, "wortart": wortart,
         "beispiel": {"es": bsp_es, "de": bsp_de}}
    if genus: w["genus"] = genus
    if notiz: w["notiz"] = notiz
    return w

WOERTER = [
    # Kapitel 1: Hallo und Vorstellen
    W("w001", "hola", "hallo", "wendung", "Hola, ¿cómo estás?", "Hallo, wie geht's dir?", notiz="Das h wird nie gesprochen: »ola«."),
    W("w002", "buenos días", "guten Morgen / guten Tag", "wendung", "Buenos días, señora.", "Guten Morgen, gnädige Frau.", notiz="Bis etwa 12 Uhr mittags."),
    W("w003", "buenas tardes", "guten Tag / guten Nachmittag", "wendung", "Buenas tardes, ¿cómo está usted?", "Guten Tag, wie geht es Ihnen?", notiz="Von mittags bis zum Einbruch der Dunkelheit."),
    W("w004", "buenas noches", "guten Abend / gute Nacht", "wendung", "Buenas noches, hasta mañana.", "Gute Nacht, bis morgen.", notiz="Gilt als Begrüßung und als Abschied."),
    W("w005", "¿Cómo estás?", "Wie geht es dir?", "wendung", "Hola, Ana. ¿Cómo estás?", "Hallo, Ana. Wie geht es dir?"),
    W("w006", "bien", "gut", "adverb", "Estoy bien, gracias.", "Mir geht es gut, danke."),
    W("w007", "gracias", "danke", "wendung", "Muchas gracias por todo.", "Vielen Dank für alles."),
    W("w008", "¿Y tú?", "Und du?", "wendung", "Estoy bien. ¿Y tú?", "Mir geht's gut. Und dir?"),
    W("w009", "adiós", "tschüss / auf Wiedersehen", "wendung", "Adiós, ¡que te vaya bien!", "Tschüss, mach's gut!"),
    W("w010", "hasta luego", "bis später", "wendung", "Hasta luego, nos vemos.", "Bis später, wir sehen uns."),
    W("w011", "¿Cómo está usted?", "Wie geht es Ihnen?", "wendung", "Buenos días, señor. ¿Cómo está usted?", "Guten Morgen. Wie geht es Ihnen?", notiz="Höfliche Form, siehe Grammatik tú und usted."),
    W("w012", "me llamo", "ich heiße", "wendung", "Me llamo Daniel.", "Ich heiße Daniel."),
    W("w013", "¿Cómo te llamas?", "Wie heißt du?", "wendung", "Hola, ¿cómo te llamas?", "Hallo, wie heißt du?"),
    W("w014", "mucho gusto", "freut mich", "wendung", "Me llamo Carmen. – Mucho gusto.", "Ich heiße Carmen. – Freut mich."),
    W("w015", "yo", "ich", "pronomen", "Yo soy Daniel.", "Ich bin Daniel.", notiz="Wird meist weggelassen, weil die Verbform schon zeigt, wer gemeint ist."),
    W("w016", "tú", "du", "pronomen", "¿Tú eres de aquí?", "Bist du von hier?", notiz="Mit Akzent: tú = du. Ohne Akzent: tu = dein."),
    W("w017", "usted", "Sie (eine Person)", "pronomen", "¿Usted es el señor Pérez?", "Sind Sie Herr Pérez?", notiz="Das Verb hat dieselbe Form wie bei »er/sie«: usted es."),
    W("w018", "ser", "sein (Wesen, Herkunft, Beruf)", "verb", "Soy alemán.", "Ich bin Deutscher.", notiz="Die Formen folgen keinem festen Muster (unregelmäßig): soy, eres, es, somos, son."),
    W("w019", "de", "aus / von", "praeposition", "Soy de Alemania.", "Ich komme aus Deutschland."),
    W("w020", "¿De dónde eres?", "Woher kommst du?", "wendung", "¿De dónde eres? – Soy de Berlín.", "Woher kommst du? – Aus Berlin."),
    W("w021", "Alemania", "Deutschland", "nomen", "Vivo en Alemania.", "Ich wohne in Deutschland.", genus="f"),
    W("w022", "alemán / alemana", "Deutscher / Deutsche", "adjektiv", "Mi amiga es alemana.", "Meine Freundin ist Deutsche.", notiz="Nationalitäten werden kleingeschrieben."),
    W("w023", "el señor", "der Herr", "nomen", "El señor García es muy amable.", "Herr García ist sehr freundlich.", genus="m"),
    W("w024", "la señora", "die Frau / gnädige Frau", "nomen", "Buenos días, señora.", "Guten Tag (zu einer Frau).", genus="f"),
    W("w025", "el amigo / la amiga", "der Freund / die Freundin", "nomen", "Ella es mi amiga.", "Sie ist meine Freundin.", genus="m/f", notiz="Gemeint ist Freundschaft, nicht Partnerschaft."),
    W("w026", "sí", "ja", "adverb", "Sí, soy de Alemania.", "Ja, ich komme aus Deutschland.", notiz="Mit Akzent: sí = ja. Ohne: si = wenn/ob."),
    W("w027", "no", "nein / nicht", "adverb", "No, no soy de aquí.", "Nein, ich bin nicht von hier.", notiz="Verneinung steht direkt vor dem Verb."),
    W("w028", "por favor", "bitte", "wendung", "Un café, por favor.", "Einen Kaffee, bitte."),
    W("w029", "de nada", "gern geschehen", "wendung", "Gracias. – De nada.", "Danke. – Gern geschehen."),
    W("w030", "perdón", "Entschuldigung", "wendung", "Perdón, ¿habla usted inglés?", "Entschuldigung, sprechen Sie Englisch?"),
    W("w031", "el compañero / la compañera", "der Kollege / die Kollegin, der Begleiter", "nomen", "Él es mi compañero de viaje.", "Er ist mein Reisebegleiter.", genus="m/f"),
    W("w032", "aquí", "hier", "adverb", "¿Eres de aquí?", "Bist du von hier?"),

    # Kapitel 2: Ankommen
    W("w033", "el aeropuerto", "der Flughafen", "nomen", "El aeropuerto está lejos.", "Der Flughafen ist weit weg.", genus="m"),
    W("w034", "el pasaporte", "der Reisepass", "nomen", "Aquí está mi pasaporte.", "Hier ist mein Reisepass.", genus="m"),
    W("w035", "la maleta", "der Koffer", "nomen", "¿Dónde está mi maleta?", "Wo ist mein Koffer?", genus="f"),
    W("w036", "el taxi", "das Taxi", "nomen", "Necesito un taxi.", "Ich brauche ein Taxi.", genus="m"),
    W("w037", "el hotel", "das Hotel", "nomen", "El hotel está cerca de la playa.", "Das Hotel ist in der Nähe des Strandes.", genus="m", notiz="Das h ist stumm: »otél«."),
    W("w038", "la habitación", "das Zimmer", "nomen", "La habitación es grande.", "Das Zimmer ist groß.", genus="f"),
    W("w039", "la reserva", "die Reservierung", "nomen", "Tengo una reserva a nombre de Daniel.", "Ich habe eine Reservierung auf den Namen Daniel.", genus="f"),
    W("w040", "la llave", "der Schlüssel", "nomen", "Aquí tiene la llave.", "Hier haben Sie den Schlüssel.", genus="f"),
    W("w041", "estar", "sein (Ort, Zustand)", "verb", "Estoy en el hotel.", "Ich bin im Hotel.", notiz="Unregelmäßig: estoy, estás, está, estamos, están."),
    W("w042", "¿Dónde está…?", "Wo ist …?", "wendung", "¿Dónde está la salida?", "Wo ist der Ausgang?"),
    W("w043", "la salida", "der Ausgang / die Abfahrt", "nomen", "La salida está a la derecha.", "Der Ausgang ist rechts.", genus="f"),
    W("w044", "el baño", "die Toilette / das Bad", "nomen", "Perdón, ¿dónde está el baño?", "Entschuldigung, wo ist die Toilette?", genus="m"),
    W("w045", "hay", "es gibt / gibt es", "verb", "¿Hay wifi en el hotel?", "Gibt es WLAN im Hotel?", notiz="Unveränderlich, gilt für Einzahl und Mehrzahl."),
    W("w046", "el agua", "das Wasser", "nomen", "¿Hay agua fría?", "Gibt es kaltes Wasser?", genus="f",
      notiz="Weiblich, steht aber mit »el«, weil es mit einem betonten a beginnt: el agua fría."),
    W("w047", "cansado / cansada", "müde", "adjektiv", "Estoy muy cansado del viaje.", "Ich bin sehr müde von der Reise."),
    W("w048", "muy", "sehr", "adverb", "El viaje es muy largo.", "Die Reise ist sehr lang."),
    W("w049", "grande", "groß", "adjektiv", "La maleta es grande.", "Der Koffer ist groß."),
    W("w050", "pequeño / pequeña", "klein", "adjektiv", "La habitación es pequeña.", "Das Zimmer ist klein."),
    W("w051", "uno, dos, tres", "eins, zwei, drei", "zahl", "Tengo dos maletas.", "Ich habe zwei Koffer.", notiz="uno wird vor männlichen Hauptwörtern zu un: un taxi."),
    W("w052", "cuatro, cinco, seis", "vier, fünf, sechs", "zahl", "Son cinco personas.", "Es sind fünf Personen."),
    W("w053", "siete, ocho, nueve, diez", "sieben, acht, neun, zehn", "zahl", "La habitación ocho, por favor.", "Zimmer acht, bitte."),
    W("w054", "¿Cuánto cuesta?", "Wie viel kostet das?", "wendung", "¿Cuánto cuesta el taxi al hotel?", "Wie viel kostet das Taxi zum Hotel?"),
    W("w055", "el peso", "der Peso", "nomen", "Son quinientos pesos.", "Das macht fünfhundert Pesos.", genus="m", notiz="Peso heißt die Währung zum Beispiel in Mexiko, Kolumbien, Chile, Argentinien und der Dominikanischen Republik. Andere Länder haben eigene Namen, etwa Sol (Peru) oder Quetzal (Guatemala)."),
    W("w056", "el dólar", "der Dollar", "nomen", "¿Aceptan dólares?", "Nehmen Sie Dollar?", genus="m"),
    W("w057", "tengo", "ich habe", "verb", "Tengo una reserva.", "Ich habe eine Reservierung.", notiz="Form von tener (haben)."),
    W("w058", "necesito", "ich brauche", "verb", "Necesito ayuda, por favor.", "Ich brauche bitte Hilfe."),
    W("w059", "la playa", "der Strand", "nomen", "La playa está muy cerca.", "Der Strand ist ganz in der Nähe.", genus="f"),
    W("w060", "cerca", "nah / in der Nähe", "adverb", "¿Está cerca el hotel?", "Ist das Hotel in der Nähe?", notiz="cerca de = in der Nähe von"),
    W("w061", "lejos", "weit weg", "adverb", "No, está lejos.", "Nein, es ist weit weg."),
    W("w062", "el aire acondicionado", "die Klimaanlage", "nomen", "El aire acondicionado no funciona.", "Die Klimaanlage funktioniert nicht.", genus="m"),
    W("w063", "¿A qué hora…?", "Um wie viel Uhr …?", "wendung", "¿A qué hora es el desayuno?", "Um wie viel Uhr ist das Frühstück?"),
    W("w064", "el desayuno", "das Frühstück", "nomen", "El desayuno es a las siete.", "Das Frühstück ist um sieben.", genus="m"),

    # Kapitel 3: Unterwegs
    W("w065", "el autobús", "der Bus", "nomen", "El autobús para Cartagena sale a las ocho.", "Der Bus nach Cartagena fährt um acht.", genus="m",
      notiz="Überall verständlich. Regional gibt es eigene Wörter, siehe Zusatzpakete."),
    W("w066", "el mototaxi", "das Motorradtaxi", "nomen", "Tomamos un mototaxi al pueblo.", "Wir nehmen ein Motorradtaxi ins Dorf.", genus="m",
      notiz="Preis immer vor der Fahrt ausmachen."),
    W("w067", "el taxi colectivo", "das Sammeltaxi", "nomen", "El taxi colectivo pasa por la calle principal.", "Das Sammeltaxi fährt über die Hauptstraße.", genus="m",
      notiz="Auto mit fester Route, das unterwegs Leute ein- und aussteigen lässt."),
    W("w068", "la calle", "die Straße", "nomen", "¿Cómo se llama esta calle?", "Wie heißt diese Straße?", genus="f"),
    W("w069", "a la derecha", "rechts", "wendung", "El banco está a la derecha.", "Die Bank ist rechts."),
    W("w070", "a la izquierda", "links", "wendung", "Gire a la izquierda.", "Biegen Sie links ab."),
    W("w071", "derecho / recto", "geradeaus", "adverb", "Siga derecho dos cuadras.", "Gehen Sie zwei Blocks geradeaus.", notiz="In Lateinamerika meist »derecho«, in Spanien »recto«."),
    W("w072", "la cuadra", "der Häuserblock", "nomen", "Está a tres cuadras de aquí.", "Es ist drei Blocks von hier.", genus="f", notiz="Typische Entfernungsangabe in Lateinamerika."),
    W("w073", "ir", "gehen / fahren", "verb", "Voy al centro.", "Ich gehe/fahre ins Zentrum.", notiz="Unregelmäßig: voy, vas, va, vamos, van."),
    W("w074", "¿Cómo llego a…?", "Wie komme ich zu …?", "wendung", "¿Cómo llego a la playa?", "Wie komme ich zum Strand?"),
    W("w075", "el centro", "das Zentrum", "nomen", "El hotel está en el centro.", "Das Hotel ist im Zentrum.", genus="m"),
    W("w076", "la parada", "die Haltestelle", "nomen", "¿Dónde está la parada del autobús?", "Wo ist die Bushaltestelle?", genus="f"),
    W("w077", "el boleto / el pasaje", "die Fahrkarte", "nomen", "Un boleto para Cusco, por favor.", "Eine Fahrkarte nach Cusco, bitte.", genus="m", notiz="In Spanien: el billete. »El billete« heißt in Lateinamerika der Geldschein."),
    W("w078", "tomar", "nehmen", "verb", "Tomo el autobús todos los días.", "Ich nehme jeden Tag den Bus.", notiz="Regelmäßig auf -ar: folgt dem Standardmuster (siehe Grammatik)."),
    W("w079", "hablar", "sprechen", "verb", "Hablo un poco de español.", "Ich spreche ein bisschen Spanisch.", notiz="Regelmäßig auf -ar: hablo, hablas, habla, hablamos, hablan."),
    W("w080", "un poco", "ein bisschen", "wendung", "Hablo un poco de español.", "Ich spreche ein bisschen Spanisch."),
    W("w081", "un poquito", "ein kleines bisschen", "wendung", "Un poquito de agua, por favor.", "Ein kleines bisschen Wasser, bitte."),
    W("w082", "despacio", "langsam", "adverb", "Más despacio, por favor.", "Langsamer, bitte."),
    W("w083", "No entiendo.", "Ich verstehe nicht.", "wendung", "Perdón, no entiendo.", "Entschuldigung, ich verstehe nicht."),
    W("w084", "¿Puede repetir?", "Können Sie das wiederholen?", "wendung", "¿Puede repetir, por favor?", "Können Sie das bitte wiederholen?"),
    W("w085", "parar", "anhalten", "verb", "¿Puede parar aquí, por favor?", "Können Sie bitte hier anhalten?", notiz="Regelmäßig auf -ar."),
    W("w086", "llegar", "ankommen", "verb", "¿A qué hora llegamos?", "Um wie viel Uhr kommen wir an?", notiz="Regelmäßig auf -ar."),
    W("w087", "buscar", "suchen", "verb", "Busco la parada.", "Ich suche die Haltestelle.", notiz="Regelmäßig auf -ar."),
    W("w088", "¿Dónde?", "Wo?", "fragewort", "¿Dónde vives?", "Wo wohnst du?"),
    W("w089", "¿Cuándo?", "Wann?", "fragewort", "¿Cuándo sale el autobús?", "Wann fährt der Bus ab?"),
    W("w090", "¿Qué?", "Was?", "fragewort", "¿Qué buscas?", "Was suchst du?"),
    W("w091", "¿Cuánto?", "Wie viel?", "fragewort", "¿Cuánto es?", "Wie viel macht das?"),
    W("w092", "el pueblo", "das Dorf / der Ort", "nomen", "El pueblo es muy bonito.", "Das Dorf ist sehr schön.", genus="m"),
]

def G(id, titel, kurz, erklaerung, beispiele, uebungen, typische_fehler=None):
    g = {"id": id, "titel": titel, "kurz": kurz, "erklaerung": erklaerung,
         "beispiele": [{"es": e, "de": d} for e, d in beispiele], "uebungen": uebungen}
    if typische_fehler: g["typische_fehler"] = typische_fehler
    return g

def L(satz, loesung, hinweis, de=None):
    u = {"typ": "luecke", "satz": satz, "loesung": loesung if isinstance(loesung, list) else [loesung], "hinweis": hinweis}
    if de: u["de"] = de
    return u

def A(frage, optionen, richtig, hinweis):
    return {"typ": "auswahl", "frage": frage, "optionen": optionen, "richtig": richtig, "hinweis": hinweis}

def U(de, loesung, hinweis):
    return {"typ": "uebersetzen", "de": de, "loesung": loesung if isinstance(loesung, list) else [loesung], "hinweis": hinweis}

def B(de, bausteine, hinweis):
    return {"typ": "bauen", "de": de, "loesung": bausteine, "hinweis": hinweis}

GRAMMATIK = [
    G("g01", "Du oder Sie: tú und usted", "Wen duzt man, wen siezt man?",
      "Wie im Deutschen gibt es eine vertraute Form (**tú**) und eine höfliche (**usted**).\n\n"
      "Bei **usted** steht das Verb in der 3. Person, also so wie bei »er« oder »sie«: *usted es* (Sie sind), genau wie *él es* (er ist).\n\n"
      "In Lateinamerika wird **usted** häufiger benutzt als in Spanien: gegenüber älteren Menschen, im Hotel, beim Taxifahrer, im Laden. Unter Gleichaltrigen und Freunden sagt man **tú**. Im Zweifel: **usted** – das ist nie unhöflich.\n\n"
      "Die Personalpronomen (*yo, tú, él* …) lässt man meistens weg, weil die Verbform schon zeigt, wer gemeint ist. *Soy Daniel* reicht, *Yo soy Daniel* betont das »ich«.",
      [("¿Cómo estás?", "Wie geht es dir?"), ("¿Cómo está usted?", "Wie geht es Ihnen?"), ("Soy de Alemania.", "Ich komme aus Deutschland.")],
      [A("Du sprichst eine ältere Dame im Hotel an. Was passt?", ["¿Cómo estás?", "¿Cómo está usted?"], 1, "Ältere Menschen und Personal spricht man mit usted an."),
       A("Du triffst einen Gleichaltrigen am Strand. Was passt?", ["¿Cómo te llamas?", "¿Cómo se llama usted?"], 0, "Unter Gleichaltrigen in lockerer Situation: tú."),
       L("¿Usted ___ de aquí?", "es", "Bei usted steht das Verb wie bei er/sie: es.", de="Sind Sie von hier?"),
       L("¿Tú ___ de aquí?", "eres", "Zu tú gehört eres.", de="Bist du von hier?")],
      typische_fehler=["*¿Usted eres…?* – falsch. Zu usted gehört die 3. Person: *¿Usted es…?*",
                       "Immer *yo* vor das Verb zu setzen klingt hölzern. Nur zur Betonung verwenden."]),
    G("g02", "»sein« (ser): wer und was man ist", "ser heißt »sein«. Für Name, Herkunft, Beruf, Nationalität.",
      "*ser* ist die **Grundform** (Infinitiv), so wie das Wort im Wörterbuch steht – genau wie im Deutschen »sein«. Im Satz verändert sich das Verb je nach Person, so wie aus »sein« »ich bin« und »du bist« wird: *soy, eres, es* …\n\n"
      "Man benutzt **ser** für das, was jemand oder etwas *ist*: Name, Herkunft, Nationalität, Beruf, Eigenschaft.\n\n"
      "| | |\n|---|---|\n| yo **soy** | ich bin |\n| tú **eres** | du bist |\n| él / ella / usted **es** | er / sie / Sie ist/sind |\n| nosotros **somos** | wir sind |\n| ellos / ustedes **son** | sie / Sie (Mehrzahl) sind |\n\n"
      "Herkunft: **ser de** + Ort. *Soy de Alemania.* (wörtlich: Ich bin aus Deutschland.)\n\n"
      "Für Ort und Zustand gibt es ein zweites »sein«: **estar**. Das kommt in Kapitel 2.",
      [("Soy Daniel.", "Ich bin Daniel."), ("Soy de Alemania.", "Ich komme aus Deutschland."), ("Ella es mexicana.", "Sie ist Mexikanerin."), ("Somos amigos.", "Wir sind Freunde.")],
      [L("Yo ___ de Alemania.", "soy", "ich → soy", de="Ich komme aus Deutschland."),
       L("¿De dónde ___ tú?", "eres", "du → eres", de="Woher kommst du?"),
       L("Lena ___ alemana.", "es", "eine Person (sie) → es", de="Lena ist Deutsche."),
       L("Nosotros ___ amigos.", "somos", "wir → somos", de="Wir sind Freunde."),
       U("Ich bin Deutscher.", ["Soy alemán.", "Yo soy alemán."], "Nationalität → ser. Kleingeschrieben: alemán."),
       B("Woher kommen Sie?", ["¿De", "dónde", "es", "usted?"], "Das Wörtchen de (»von, aus«) steht am Satzanfang, vor dónde.")],
      typische_fehler=["*¿Dónde eres?* heißt »Wo bist du (deinem Wesen nach)?« – Herkunft fragt man mit **¿De dónde eres?**"]),
    G("g03", "Artikel und Geschlecht", "der, die, ein, eine (el, la, un, una) – und woran man das Geschlecht erkennt.",
      "Jedes Nomen (Hauptwort, z. B. »Koffer«) ist **männlich** oder **weiblich** (ein Neutrum wie »das« gibt es nicht).\n\n"
      "| | bestimmt (der, die) | unbestimmt (ein, eine) |\n|---|---|---|\n| männlich | **el** taxi | **un** taxi |\n| weiblich | **la** playa | **una** playa |\n\n"
      "Faustregeln:\n- Endung **-o** → meist männlich: *el pueblo* (das Dorf)\n- Endung **-a** → meist weiblich: *la maleta* (der Koffer)\n- Endung **-ción** → weiblich: *la habitación* (das Zimmer)\n\n"
      "Das Geschlecht im Deutschen hilft nicht: *der Strand* = **la** playa, *die Straße* = **la** calle, *das Zimmer* = **la** habitación. Darum lernst du jedes Nomen mit Artikel.\n\n"
      "Ausnahmen merkst du dir einzeln, z. B. *el día* (der Tag) oder *la mano* (die Hand).",
      [("el aeropuerto", "der Flughafen"), ("la maleta", "der Koffer"), ("un taxi", "ein Taxi"), ("una habitación", "ein Zimmer")],
      [L("___ maleta es grande.", "La", "maleta endet auf -a → weiblich → la.", de="Der Koffer ist groß."),
       L("___ aeropuerto está lejos.", "El", "aeropuerto endet auf -o → männlich → el.", de="Der Flughafen ist weit weg."),
       L("Tengo ___ reserva.", "una", "reserva ist weiblich → una.", de="Ich habe eine Reservierung."),
       L("Necesito ___ taxi.", "un", "taxi ist männlich → un.", de="Ich brauche ein Taxi."),
       A("Welcher Artikel gehört zu »habitación«?", ["el", "la"], 1, "Wörter auf -ción sind weiblich.")],
      typische_fehler=["Das deutsche Geschlecht übertragen: *el playa* statt **la playa**."]),
    G("g04", "Das zweite »sein« (estar): wo und wie es einem geht", "estar heißt auch »sein«: für Ort und Zustand.",
      "**estar** ist das zweite »sein« im Spanischen. Man benutzt es für:\n- **Ort**: wo etwas oder jemand ist – *Estoy en el hotel.* (Ich bin im Hotel.)\n- **Zustand**: wie es jemandem gerade geht – *Estoy cansado.* (Ich bin müde.)\n\n"
      "| | |\n|---|---|\n| yo **estoy** | ich bin |\n| tú **estás** | du bist |\n| él / ella / usted **está** | er / sie / Sie ist/sind |\n| nosotros **estamos** | wir sind |\n| ellos / ustedes **están** | sie / Sie sind |\n\n"
      "Eselsbrücke: **estar** wie »**St**andort« und »Zu**st**and«.\n\n"
      "Vergleich: *Soy alemán* (Ich bin Deutscher – Herkunft, ser) – *Estoy en Alemania* (Ich bin in Deutschland – Ort, estar).",
      [("Estoy en el aeropuerto.", "Ich bin am Flughafen."), ("¿Cómo estás?", "Wie geht's dir?"), ("El hotel está cerca.", "Das Hotel ist in der Nähe."), ("Estamos cansados.", "Wir sind müde.")],
      [L("Yo ___ en el hotel.", "estoy", "Ort → estar, ich → estoy.", de="Ich bin im Hotel."),
       L("¿Dónde ___ el baño?", "está", "Ort → estar, das Bad (es) → está.", de="Wo ist die Toilette?"),
       L("Nosotros ___ muy cansados.", "estamos", "Zustand → estar, wir → estamos.", de="Wir sind sehr müde."),
       A("Ich bin müde.", ["Soy cansado.", "Estoy cansado."], 1, "Müdigkeit ist ein Zustand → estar."),
       A("Ich bin Deutscher.", ["Soy alemán.", "Estoy alemán."], 0, "Nationalität gehört zum Wesen → ser."),
       A("Das Hotel ist am Strand.", ["El hotel es en la playa.", "El hotel está en la playa."], 1, "Ort → estar.")],
      typische_fehler=["*Soy en el hotel* – für Orte immer **estar**."]),
    G("g05", "»es gibt« (hay)", "Fragen, ob es etwas gibt.",
      "**hay** heißt »es gibt« und ändert sich nie – egal ob eins oder viele.\n\n"
      "- *Hay un problema.* – Es gibt ein Problem.\n- *Hay dos maletas.* – Es gibt zwei Koffer.\n- *¿Hay wifi?* – Gibt es WLAN?\n\n"
      "Unterschied zu **estar**: Mit **hay** fragst du, *ob* es etwas gibt. Mit **estar** fragst du, *wo* ein bestimmtes Ding ist.\n"
      "- *¿Hay un baño aquí?* – Gibt es hier eine Toilette?\n- *¿Dónde está el baño?* – Wo ist die Toilette?\n\n"
      "Nach **hay** steht kein *el/la*, sondern *un/una* oder gar kein Artikel.",
      [("¿Hay agua?", "Gibt es Wasser?"), ("Hay una parada cerca.", "In der Nähe gibt es eine Haltestelle."), ("No hay problema.", "Kein Problem.")],
      [L("¿___ wifi en la habitación?", "Hay", "Ob es etwas gibt → hay.", de="Gibt es WLAN im Zimmer?"),
       A("Gibt es hier eine Toilette?", ["¿Hay un baño aquí?", "¿Está un baño aquí?"], 0, "Frage, ob es etwas gibt → hay."),
       A("Wo ist die Toilette?", ["¿Dónde hay el baño?", "¿Dónde está el baño?"], 1, "Wo ein bestimmtes Ding ist → estar."),
       U("Es gibt kein Wasser.", ["No hay agua."], "Verneinung: no vor hay.")],
      typische_fehler=["*Hay el hotel* – nach hay kein bestimmter Artikel."]),
    G("g06", "Mehrzahl", "Wie aus einem Koffer zwei werden.",
      "- Endet das Wort auf einen **Vokal** (a, e, i, o, u) → **-s**: *maleta → maletas*\n- Endet es auf einen **Konsonanten** (alle anderen Buchstaben, z. B. l, n, r) → **-es**: *hotel → hoteles*, *habitación → habitaciones* (Akzent fällt weg)\n\n"
      "Die Artikel werden mit angepasst: **el → los**, **la → las**, **un → unos**, **una → unas**.\n\n"
      "Adjektive passen sich ebenfalls an: *las maletas grandes* (die großen Koffer), *los hoteles pequeños* (die kleinen Hotels).",
      [("las maletas", "die Koffer"), ("los hoteles", "die Hotels"), ("dos habitaciones", "zwei Zimmer")],
      [L("Tengo dos ___.", "maletas", "Vokal am Ende → -s.", de="Ich habe zwei Koffer."),
       L("Hay muchos ___ en la playa.", "hoteles", "Konsonant am Ende → -es.", de="Es gibt viele Hotels am Strand."),
       L("___ llaves están aquí.", "Las", "la → las.", de="Die Schlüssel sind hier."),
       U("die großen Zimmer", ["las habitaciones grandes"], "Artikel, Nomen und Adjektiv in die Mehrzahl.")]),
    G("g07", "Zahlen 1 bis 20", "Zählen, Zimmernummern, Preise.",
      "1 uno · 2 dos · 3 tres · 4 cuatro · 5 cinco · 6 seis · 7 siete · 8 ocho · 9 nueve · 10 diez\n\n"
      "11 once · 12 doce · 13 trece · 14 catorce · 15 quince · 16 dieciséis · 17 diecisiete · 18 dieciocho · 19 diecinueve · 20 veinte\n\n"
      "**uno** wird vor männlichen Nomen zu **un**, vor weiblichen zu **una**: *un taxi* (ein Taxi), *una noche* (eine Nacht).",
      [("Tengo dos maletas.", "Ich habe zwei Koffer."), ("La habitación doce.", "Zimmer zwölf."), ("Una noche, por favor.", "Eine Nacht, bitte.")],
      [L("Habitación número ___ (8).", "ocho", "8 = ocho"),
       L("Son ___ (15) minutos.", "quince", "15 = quince", de="Es sind fünfzehn Minuten."),
       L("Necesito ___ (1) taxi.", "un", "uno vor männlichem Nomen → un."),
       A("Welche Zahl ist »doce«?", ["2", "12", "20"], 1, "doce = 12, dos = 2, veinte = 20.")]),
    G("g08", "Verben auf -ar in der Gegenwart (Präsens)", "Das Grundmuster der meisten Verben.",
      "Die meisten spanischen Verben enden in der Grundform (Infinitiv, z. B. *hablar* = sprechen) auf **-ar** und folgen einem festen Muster. Man nimmt **-ar** weg und hängt die Endung an:\n\n"
      "| hablar (sprechen) | |\n|---|---|\n| habl**o** | ich spreche |\n| habl**as** | du sprichst |\n| habl**a** | er / sie / Sie spricht/sprechen |\n| habl**amos** | wir sprechen |\n| habl**an** | sie / Sie sprechen |\n\n"
      "Genauso: *tomar* (nehmen), *buscar* (suchen), *llegar* (ankommen), *parar* (anhalten), *necesitar* (brauchen), *llamar* (rufen, anrufen) …\n\n"
      "Die Endung verrät die Person, deshalb fällt *yo, tú* usw. meist weg: *Hablo español* = Ich spreche Spanisch.\n\n"
      "Hinweis: In ganz Lateinamerika gibt es keine eigene »ihr«-Form im Alltag. Für »ihr« sagt man **ustedes** (das höfliche »Sie« für mehrere Personen) mit der *-an*-Form.",
      [("Hablo un poco de español.", "Ich spreche ein bisschen Spanisch."), ("¿Tomas el autobús?", "Nimmst du den Bus?"), ("Llegamos a las ocho.", "Wir kommen um acht an.")],
      [L("Yo ___ (hablar) un poco de español.", "hablo", "ich → -o", de="Ich spreche ein bisschen Spanisch."),
       L("¿Tú ___ (buscar) la parada?", "buscas", "du → -as", de="Suchst du die Haltestelle?"),
       L("El autobús ___ (llegar) a las nueve.", "llega", "er/sie/es → -a", de="Der Bus kommt um neun an."),
       L("Nosotros ___ (tomar) un taxi.", "tomamos", "wir → -amos", de="Wir nehmen ein Taxi."),
       L("¿Ustedes ___ (hablar) inglés?", "hablan", "ustedes → -an", de="Sprecht ihr / Sprechen Sie Englisch?"),
       B("Ich suche den Strand.", ["Busco", "la", "playa."], "yo fällt weg, die Endung -o zeigt »ich«.")]),
    G("g09", "»gehen, fahren« (ir)", "Wohin man geht: ir a = gehen nach / zu.",
      "**ir** heißt »gehen« oder »fahren«. Es ist unregelmäßig und sehr wichtig:\n\n"
      "| | |\n|---|---|\n| **voy** | ich gehe/fahre |\n| **vas** | du gehst |\n| **va** | er / sie / Sie geht |\n| **vamos** | wir gehen |\n| **van** | sie / Sie gehen |\n\n"
      "Das Ziel kommt mit **a**: *Voy a Bogotá.*\n\n"
      "**a + el** verschmilzt zu **al**: *Voy al hotel* (Ich gehe zum Hotel; nicht *a el hotel*). Bei *la* passiert nichts: *Voy a la playa.*\n\n"
      "Spanisch unterscheidet nicht zwischen »gehen« und »fahren« – beides ist **ir**.",
      [("Voy a la playa.", "Ich gehe an den Strand."), ("¿Vas al centro?", "Fährst du ins Zentrum?"), ("¡Vamos!", "Los geht's!")],
      [L("Yo ___ al aeropuerto.", "voy", "ich → voy", de="Ich fahre zum Flughafen."),
       L("¿Adónde ___ tú?", "vas", "du → vas", de="Wohin gehst du?"),
       L("Vamos ___ centro.", "al", "a + el → al", de="Wir gehen ins Zentrum."),
       L("Voy ___ la playa.", "a", "a + la bleibt a la.", de="Ich gehe an den Strand."),
       U("Wir fahren nach Lima.", ["Vamos a Lima."], "wir → vamos, Ziel mit a.")],
      typische_fehler=["*Voy a el hotel* – es muss **al** heißen."]),
    G("g10", "Fragen stellen", "Fragewörter und die umgedrehten Zeichen.",
      "Spanische Fragen beginnen mit **¿** und enden mit **?** – so siehst du beim Vorlesen sofort, dass eine Frage kommt.\n\n"
      "Fragewörter tragen immer einen Akzent:\n- **¿Qué?** – Was?\n- **¿Dónde?** – Wo? / **¿Adónde?** – Wohin? / **¿De dónde?** – Woher?\n- **¿Cuándo?** – Wann?\n- **¿Cuánto?** – Wie viel?\n- **¿Cómo?** – Wie?\n- **¿Quién?** – Wer?\n\n"
      "Ja/Nein-Fragen bilden sich oft nur durch die **Satzmelodie**: *Hablas español.* (Du sprichst Spanisch – Aussage) – *¿Hablas español?* (Sprichst du Spanisch? – Frage, Stimme geht am Ende hoch).",
      [("¿Dónde está la parada?", "Wo ist die Haltestelle?"), ("¿Cuándo sale el autobús?", "Wann fährt der Bus?"), ("¿Hablas inglés?", "Sprichst du Englisch?")],
      [L("¿___ cuesta el boleto?", "Cuánto", "Preis → wie viel → cuánto.", de="Wie viel kostet die Fahrkarte?"),
       L("¿___ está el hotel?", "Dónde", "Ort → wo → dónde.", de="Wo ist das Hotel?"),
       L("¿___ llega el autobús?", "Cuándo", "Zeit → wann → cuándo.", de="Wann kommt der Bus?"),
       L("¿___ es usted? – Soy de Alemania.", "De dónde", "Herkunft → woher → de dónde.", de="Woher kommen Sie?"),
       A("Wohin fährst du?", ["¿Dónde vas?", "¿Adónde vas?"], 1, "Richtung → adónde.")]),
]

def D(*zeilen):
    return [{"sprecher": s, "es": e, "de": d} for s, e, d in zeilen]

KAPITEL = [
    {"id": "k01", "titel": "Hallo und Vorstellen", "beschreibung": "Begrüßen, sich vorstellen, sagen, woher man kommt.",
     "kultur": "In Lateinamerika begrüßt man sich herzlich und nimmt sich Zeit dafür. Man grüßt beim Betreten eines Ladens, eines Busses oder eines Wartezimmers alle Anwesenden mit »Buenos días« oder »Buenas«. Wer ohne Gruß direkt zur Sache kommt, wirkt unhöflich.",
     "lektionen": [
        {"id": "k01l1", "titel": "Begrüßen", "grammatik": "g01", "woerter": ["w001","w002","w003","w004","w005","w006","w007","w008","w009","w010","w011","w032"],
         "dialog": D(("Rosa", "¡Buenos días!", "Guten Morgen!"), ("Daniel", "Buenos días. ¿Cómo está usted?", "Guten Morgen. Wie geht es Ihnen?"),
                     ("Rosa", "Bien, gracias. ¿Y usted?", "Gut, danke. Und Ihnen?"), ("Daniel", "Muy bien, gracias.", "Sehr gut, danke."),
                     ("Rosa", "¡Hasta luego!", "Bis später!"), ("Daniel", "Adiós, hasta luego.", "Tschüss, bis später.")),
         "sprechen": ["Buenos días.", "¿Cómo está usted?", "Bien, gracias. ¿Y usted?", "Hasta luego."]},
        {"id": "k01l2", "titel": "Sich vorstellen", "grammatik": "g02", "woerter": ["w012","w013","w014","w015","w016","w017","w018","w023","w024","w025","w031","w020"],
         "dialog": D(("Luis", "Hola, me llamo Luis. ¿Cómo te llamas?", "Hallo, ich heiße Luis. Wie heißt du?"), ("Daniel", "Me llamo Daniel. Mucho gusto.", "Ich heiße Daniel. Freut mich."),
                     ("Luis", "Mucho gusto, Daniel. Ella es mi amiga Carmen.", "Freut mich, Daniel. Das ist meine Freundin Carmen."),
                     ("Carmen", "¡Hola, Daniel!", "Hallo, Daniel!"), ("Daniel", "Hola, Carmen. Mucho gusto.", "Hallo, Carmen. Freut mich.")),
         "sprechen": ["Me llamo Daniel.", "¿Cómo te llamas?", "Mucho gusto."]},
        {"id": "k01l3", "titel": "Woher kommst du?", "grammatik": "g03", "woerter": ["w019","w021","w022","w026","w027","w028","w029","w030","w259","w260","w049","w061","w039","w058"],
         "dialog": D(("Carmen", "¿De dónde eres, Daniel?", "Woher kommst du, Daniel?"), ("Daniel", "Soy de Alemania. Soy alemán.", "Ich komme aus Deutschland. Ich bin Deutscher."),
                     ("Carmen", "¡Qué bien! ¿Y hablas español?", "Wie schön! Und sprichst du Spanisch?"), ("Daniel", "Sí, un poco. Perdón, más despacio, por favor.", "Ja, ein bisschen. Entschuldigung, langsamer bitte."),
                     ("Carmen", "¡Claro! No hay problema.", "Klar! Kein Problem."), ("Daniel", "Gracias.", "Danke."), ("Carmen", "De nada.", "Gern geschehen.")),
         "sprechen": ["Soy de Alemania.", "¿De dónde eres?", "Más despacio, por favor."]},
     ]},
    {"id": "k02", "titel": "Ankommen", "beschreibung": "Flughafen, Taxi, Hotel: die ersten Stunden im Land.",
     "kultur": "Taxis am Flughafen haben meist feste Preise, die an einer Tafel aushängen. Frag trotzdem vor dem Einsteigen: »¿Cuánto cuesta al hotel?« (Was kostet es bis zum Hotel?) Viele Preise im Tourismus werden in US-Dollar genannt, im Alltag zahlt man in der Landeswährung (in vielen Ländern Pesos). Die Klimaanlage (»el aire acondicionado«) heißt umgangssprachlich oft einfach »el aire«.",
     "lektionen": [
        {"id": "k02l1", "titel": "Am Flughafen", "grammatik": "g04", "woerter": ["w033","w034","w035","w041","w042","w043","w044","w047","w048","w261","w262","w263"],
         "dialog": D(("Beamter", "Buenas tardes. Su pasaporte, por favor.", "Guten Tag. Ihren Pass, bitte."), ("Daniel", "Aquí está.", "Hier ist er."),
                     ("Beamter", "¿Usted está de vacaciones?", "Sind Sie im Urlaub?"), ("Daniel", "Sí, estoy de vacaciones.", "Ja, ich bin im Urlaub."),
                     ("Beamter", "Bienvenido a México.", "Willkommen in Mexiko."),
                     ("Daniel", "Gracias. Perdón, ¿dónde está la salida?", "Danke. Entschuldigung, wo ist der Ausgang?"),
                     ("Beamter", "Está a la derecha.", "Rechts.")),
         "sprechen": ["Aquí está mi pasaporte.", "¿Dónde está la salida?", "Estoy de vacaciones."]},
        {"id": "k02l2", "titel": "Mit dem Taxi zum Hotel", "grammatik": "g07", "woerter": ["w036","w051","w052","w053","w054","w055","w056","w060","w280","w281"],
         "dialog": D(("Daniel", "Buenas. Necesito un taxi al hotel Playa Bonita.", "Hallo. Ich brauche ein Taxi zum Hotel Playa Bonita."),
                     ("Taxista", "Claro. Está un poco lejos.", "Klar. Das ist ein bisschen weit."), ("Daniel", "¿Cuánto cuesta?", "Wie viel kostet es?"),
                     ("Taxista", "Cuarenta dólares.", "Vierzig Dollar."), ("Daniel", "¿Y en pesos?", "Und in Pesos?"),
                     ("Taxista", "Dos mil cuatrocientos pesos.", "Zweitausendvierhundert Pesos."), ("Daniel", "Está bien. Vamos.", "In Ordnung. Fahren wir.")),
         "sprechen": ["Necesito un taxi.", "¿Cuánto cuesta?", "¿Y en pesos?"]},
        {"id": "k02l3", "titel": "Im Hotel einchecken", "grammatik": "g05", "woerter": ["w037","w038","w040","w045","w046","w050","w057","w059","w062","w063","w064"],
         "dialog": D(("Recepción", "Buenas noches. Bienvenido.", "Guten Abend. Willkommen."), ("Daniel", "Buenas noches. Tengo una reserva a nombre de Daniel.", "Guten Abend. Ich habe eine Reservierung auf den Namen Daniel."),
                     ("Recepción", "Sí, aquí está. La habitación doce. Aquí tiene la llave.", "Ja, hier ist sie. Zimmer zwölf. Hier ist Ihr Schlüssel."),
                     ("Daniel", "Gracias. ¿Hay aire acondicionado en la habitación?", "Danke. Gibt es eine Klimaanlage im Zimmer?"),
                     ("Recepción", "Sí, claro. Y hay wifi.", "Ja, natürlich. Und es gibt WLAN."), ("Daniel", "¿A qué hora es el desayuno?", "Um wie viel Uhr ist das Frühstück?"),
                     ("Recepción", "De siete a diez.", "Von sieben bis zehn.")),
         "sprechen": ["Tengo una reserva.", "¿Hay aire acondicionado?", "¿A qué hora es el desayuno?"]},
     ]},
    {"id": "k03", "titel": "Unterwegs", "beschreibung": "Nach dem Weg fragen, Bus, Sammeltaxi und Motorradtaxi.",
     "kultur": "Busse sind das günstigste Verkehrsmittel. Größere Busunternehmen fahren mit festem Fahrplan zwischen den Städten, kleine Busse halten auf Zuruf. Beim Motorradtaxi und beim Taxi ohne Taxameter wird der Preis vor der Fahrt vereinbart. Wegbeschreibungen werden gern in »cuadras« (Häuserblocks) und mit Orientierungspunkten gegeben: »al lado de la tienda« – neben dem Laden.",
     "lektionen": [
        {"id": "k03l1", "titel": "Nach dem Weg fragen", "grammatik": "g09", "woerter": ["w068","w069","w070","w071","w072","w073","w074","w075","w274"],
         "dialog": D(("Daniel", "Perdón, señora. ¿Cómo llego al centro?", "Entschuldigung. Wie komme ich ins Zentrum?"),
                     ("Señora", "Siga derecho tres cuadras y después a la izquierda.", "Gehen Sie drei Blocks geradeaus und dann links."),
                     ("Daniel", "¿Está lejos?", "Ist es weit?"), ("Señora", "No, está cerca. Cinco minutos.", "Nein, es ist nah. Fünf Minuten."),
                     ("Daniel", "Muchas gracias.", "Vielen Dank."), ("Señora", "De nada.", "Gern geschehen.")),
         "sprechen": ["¿Cómo llego al centro?", "¿Está lejos?", "Muchas gracias."],},
        {"id": "k03l2", "titel": "Mit dem Bus", "grammatik": "g08", "woerter": ["w065","w076","w077","w078","w079","w080","w086","w087","w089","w092"],
         "dialog": D(("Daniel", "Buenas. Busco el autobús para el centro.", "Hallo. Ich suche den Bus ins Zentrum."),
                     ("Señor", "La parada está ahí. El autobús sale a las diez.", "Die Haltestelle ist dort. Der Bus fährt um zehn."),
                     ("Daniel", "¿Cuándo llega al centro?", "Wann kommt er im Zentrum an?"), ("Señor", "Más o menos a la una.", "Ungefähr um eins."),
                     ("Daniel", "Gracias. ¿Y dónde compro el boleto?", "Danke. Und wo kaufe ich die Fahrkarte?"), ("Señor", "En el autobús, con el cobrador.", "Im Bus, beim Kassierer.")),
         "sprechen": ["Busco el autobús para el centro.", "¿Cuándo llega?", "Hablo un poco de español."]},
        {"id": "k03l3", "titel": "Mototaxi und Sammeltaxi", "grammatik": "g10", "woerter": ["w066","w067","w081","w082","w083","w084","w085","w088","w090","w091","w267","w268"],
         "dialog": D(("Daniel", "Perdón, ¿cuánto es a la playa?", "Entschuldigung, wie viel kostet es zum Strand?"),
                     ("Conductor", "Cien pesos.", "Hundert Pesos."), ("Daniel", "Perdón, no entiendo. ¿Puede repetir más despacio?", "Entschuldigung, ich verstehe nicht. Können Sie das langsamer wiederholen?"),
                     ("Conductor", "Cien… pesos.", "Hundert… Pesos."), ("Daniel", "Está bien. Vamos.", "In Ordnung. Los geht's."),
                     ("Daniel", "Aquí. ¿Puede parar aquí, por favor?", "Hier. Können Sie bitte hier anhalten?")),
         "sprechen": ["¿Cuánto es a la playa?", "No entiendo.", "¿Puede repetir, por favor?", "¿Puede parar aquí?"]},
     ]},
]
