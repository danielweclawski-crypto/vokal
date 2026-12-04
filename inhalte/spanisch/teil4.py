# Ergänzungen aus der Recherche (konzept/recherche-ideen.md):
# Dominikanisch im Alltag, Denkfragen vor Grammatik, Mischrunden, Wortbrücken, Stolperfallen.
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location("teil1", pathlib.Path(__file__).with_name("teil1.py"))
_t1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_t1)
W, G, L, A, U, B, D = _t1.W, _t1.G, _t1.L, _t1.A, _t1.U, _t1.B, _t1.D

WOERTER = [
    W("w253", "la yipeta", "der Geländewagen / SUV", "nomen", "Tiene una yipeta nueva.", "Er hat einen neuen Geländewagen.", genus="f", notiz="Von »Jeep«.", dom=True),
    W("w254", "el zafacón", "der Mülleimer", "nomen", "Bótalo en el zafacón.", "Wirf es in den Mülleimer.", genus="m", notiz="Standard: la papelera / el basurero.", dom=True),
    W("w255", "el guineo", "die Banane", "nomen", "Un guineo maduro, por favor.", "Eine reife Banane, bitte.", genus="m",
      notiz="Die süße Banane. el plátano ist in der DR die Kochbanane.", dom=True),
    W("w256", "la lechoza", "die Papaya", "nomen", "El jugo de lechoza es muy rico.", "Papayasaft ist sehr lecker.", genus="f", notiz="Standard: la papaya.", dom=True),
    W("w257", "¡Qué vaina!", "So ein Mist! / Na so was!", "wendung", "Se fue la luz otra vez. ¡Qué vaina!", "Schon wieder kein Strom. So ein Mist!", dom=True),
    W("w258", "nítido", "super / bestens", "adjektiv", "¿Cómo está todo? – ¡Nítido!", "Wie läuft alles? – Bestens!", dom=True),
    W("w259", "tato", "alles klar / in Ordnung", "wendung", "Nos vemos a las ocho. – Tato.", "Wir sehen uns um acht. – Alles klar.",
      notiz="Zusammengezogen aus »todo está«.", dom=True),
    W("w260", "los cuartos", "das Geld", "nomen", "No tengo cuartos.", "Ich habe kein Geld.", genus="m", notiz="Umgangssprachlich. Standard: el dinero.", dom=True),
    W("w261", "el tíguere", "das Schlitzohr / der Lebenskünstler", "nomen", "Ese tipo es un tíguere.", "Der Typ ist ein Schlitzohr.", genus="m",
      notiz="Jemand, der sich clever durchschlägt. Kann bewundernd oder warnend gemeint sein.", dom=True),
    W("w262", "guapo / guapa (DR)", "wütend, schlecht gelaunt", "adjektiv", "No le hables, está guapo.", "Sprich ihn nicht an, er ist sauer.",
      notiz="Achtung: In Spanien heißt guapo »hübsch«. In der DR meist »wütend«.", dom=True),
    W("w263", "chulo / chula", "schön / niedlich", "adjektiv", "¡Qué chulo tu sombrero!", "Wie schön dein Hut ist!", dom=True),
]

KAPITEL_ERGAENZUNG = {
    "k10": [
        {"id": "k10l4", "titel": "Dominikanisch im Alltag", "grammatik": None,
         "woerter": ["w253", "w254", "w255", "w256", "w257", "w258", "w259", "w260", "w261", "w262", "w263"],
         "dialog": D(("Luis", "¡Klk, Daniel! ¿Cómo tú 'tá?", "Hey Daniel! Wie geht's dir?"),
                     ("Daniel", "Tranquilo. Pero se fue la luz en el hotel.", "Entspannt. Aber im Hotel ist der Strom weg."),
                     ("Luis", "¡Qué vaina! Ven, vamo' pa'l colmado.", "So ein Mist! Komm, wir gehen zum Colmado."),
                     ("Daniel", "Dale. ¿Tienen jugo de lechoza?", "Okay. Haben die Papayasaft?"),
                     ("Luis", "Seguro. Y guineos también. To' 'ta bien, mi pana.", "Klar. Und Bananen auch. Alles gut, Kumpel."),
                     ("Daniel", "¡Nítido!", "Bestens!")),
         "sprechen": ["¡Qué vaina!", "¡Nítido!", "Tato."],
         "notiz": "Diese Wörter musst du nicht aktiv benutzen. Wenn du sie verstehst, verstehst du den Alltag. Benutzt du sie doch, freuen sich die meisten."},
    ]
}

# B3: eine Denkfrage vor der Erklärung. Wird nicht bewertet.
DENKFRAGEN = {
    "g01": ("Du sprichst eine ältere Dame im Hotel an. Was meinst du: duzen oder siezen?", ["duzen (tú)", "siezen (usted)"], 1),
    "g02": ("»Ich komme aus Deutschland.« Welches Wort für »sein« passt wohl?", ["soy", "estoy"], 0),
    "g03": ("»playa« heißt Strand. Was meinst du: el playa oder la playa?", ["el playa", "la playa"], 1),
    "g04": ("Du bist müde. Was meinst du: soy cansado oder estoy cansado?", ["soy cansado", "estoy cansado"], 1),
    "g05": ("Du willst wissen, ob es WLAN gibt. ¿___ wifi?", ["Hay", "Está"], 0),
    "g06": ("Ein Koffer heißt maleta. Wie heißen wohl zwei Koffer?", ["dos maleta", "dos maletas", "dos maletes"], 1),
    "g08": ("hablar heißt sprechen. Wenn »hablo« »ich spreche« heißt, was heißt dann »hablas«?", ["du sprichst", "wir sprechen"], 0),
    "g12": ("Was meinst du, wie man »Ich mag Kaffee« sagt?", ["Yo gusto el café.", "Me gusta el café."], 1),
    "g13": ("»como« heißt »ich esse«. Was heißt wohl »comes«?", ["du isst", "er isst"], 0),
    "g16": ("»las ocho y media«: Wie spät ist es?", ["7:30", "8:30"], 1),
    "g17": ("»Voy a comer.« Wann wird gegessen?", ["gleich / bald", "gestern"], 0),
    "g21": ("Dir ist heiß. Was meinst du?", ["Estoy caliente.", "Tengo calor."], 1),
    "g25": ("Was meinst du: »Me duele la cabeza« bedeutet …", ["Ich habe Kopfschmerzen.", "Mein Kopf ist groß."], 0),
    "g27": ("»llego« heißt »ich komme an«. Was heißt wohl »llegué«?", ["ich kam an", "ich werde ankommen"], 0),
}

# B2: gemischte Runden für leicht verwechselbare Dinge. Erscheinen, sobald alle genannten Themen gelernt sind.
MISCHRUNDEN = [
    {"id": "m01", "titel": "ser oder estar?", "nach": ["g02", "g04"],
     "erkennen": "ser: was jemand oder etwas IST (Herkunft, Name, Beruf, Eigenschaft). estar: WO etwas ist und WIE es gerade ist.",
     "uebungen": [
        L("Carmen ___ dominicana.", "es", "Nationalität → ser.", de="Carmen ist Dominikanerin."),
        L("Carmen ___ en la playa.", "está", "Ort → estar.", de="Carmen ist am Strand."),
        L("La comida ___ muy rica hoy.", "está", "Wie es gerade schmeckt → estar.", de="Das Essen ist heute sehr lecker."),
        L("Yo ___ alemán.", "soy", "Herkunft → ser.", de="Ich bin Deutscher."),
        L("¿Dónde ___ el hotel?", "está", "Ort → estar.", de="Wo ist das Hotel?"),
        L("Nosotros ___ amigos.", "somos", "Beziehung, dauerhaft → ser.", de="Wir sind Freunde."),
        L("Ella ___ muy cansada.", "está", "Zustand → estar.", de="Sie ist sehr müde."),
     ]},
    {"id": "m02", "titel": "ser, estar oder hay?", "nach": ["g02", "g04", "g05"],
     "erkennen": "hay: OB es etwas gibt. estar: WO ein bestimmtes Ding ist. ser: was etwas IST.",
     "uebungen": [
        L("¿___ un cajero por aquí?", "Hay", "Ob es einen gibt → hay.", de="Gibt es hier einen Geldautomaten?"),
        L("¿Dónde ___ el cajero?", "está", "Wo ein bestimmter ist → estar.", de="Wo ist der Geldautomat?"),
        L("El cajero ___ nuevo.", "es", "Eigenschaft → ser.", de="Der Geldautomat ist neu."),
        L("En el hotel ___ dos piscinas.", "hay", "Es gibt zwei → hay (auch bei Mehrzahl).", de="Im Hotel gibt es zwei Pools."),
     ]},
    {"id": "m03", "titel": "tener oder estar?", "nach": ["g04", "g11", "g21"],
     "erkennen": "Hunger, Durst, Hitze, Kälte, Angst und Alter HAT man (tener). Müde, krank, glücklich IST man (estar).",
     "uebungen": [
        L("___ hambre. (ich)", "Tengo", "Hunger hat man → tener.", de="Ich habe Hunger."),
        L("___ cansado. (ich)", "Estoy", "Müde ist man → estar.", de="Ich bin müde."),
        L("___ calor. (ich)", "Tengo", "Hitze hat man → tener.", de="Mir ist heiß."),
        L("Tengo cuarenta ___.", "años", "Alter mit tener + años.", de="Ich bin vierzig Jahre alt."),
        L("Mi amigo ___ enfermo.", "está", "Krank ist man → estar.", de="Mein Freund ist krank."),
     ]},
    {"id": "m04", "titel": "gustar oder querer?", "nach": ["g11", "g12"],
     "erkennen": "gustar: was man generell MAG (»mir gefällt«). querer: was man jetzt WILL oder bestellt.",
     "uebungen": [
        L("Me ___ la bachata.", "gusta", "Generell mögen → gustar.", de="Ich mag Bachata."),
        L("___ un jugo, por favor. (ich)", "Quiero", "Bestellen → querer.", de="Ich möchte einen Saft, bitte."),
        L("¿Te ___ los plátanos?", "gustan", "Mögen, Mehrzahl → gustan.", de="Magst du Kochbananen?"),
        L("¿Qué ___ comer hoy? (du)", "quieres", "Wollen → querer.", de="Was willst du heute essen?"),
     ]},
]

# B4: Wortbrücken vom Deutschen. Werden als Kasten »Das kannst du schon« beim genannten Thema gezeigt.
BRUECKEN = [
    {"id": "b01", "nach": "g03", "muster": "-tion → -ción", "erklaerung": "Fast alle deutschen Wörter auf -tion gibt es auch im Spanischen, mit -ción. Sie sind immer weiblich.",
     "beispiele": [["Nation", "la nación"], ["Information", "la información"], ["Situation", "la situación"], ["Station", "la estación"], ["Reservierung (Reservation)", "la reservación"]]},
    {"id": "b02", "nach": "g06", "muster": "-tät → -dad", "erklaerung": "Aus -tät wird -dad. Auch diese Wörter sind weiblich.",
     "beispiele": [["Universität", "la universidad"], ["Realität", "la realidad"], ["Qualität", "la calidad"], ["Spezialität", "la especialidad"], ["Identität", "la identidad"]]},
    {"id": "b03", "nach": "g08", "muster": "-ieren → -ar", "erklaerung": "Viele Verben auf -ieren werden zu regelmäßigen Verben auf -ar. Du kannst sie sofort konjugieren.",
     "beispiele": [["telefonieren", "telefonear"], ["organisieren", "organizar"], ["reservieren", "reservar"], ["kontrollieren", "controlar"], ["informieren", "informar"]]},
    {"id": "b04", "nach": "g19", "muster": "-ös → -oso", "erklaerung": "Adjektive auf -ös enden auf -oso (männlich) oder -osa (weiblich).",
     "beispiele": [["nervös", "nervioso"], ["religiös", "religioso"], ["luxuriös", "lujoso"], ["famos", "famoso"], ["generös", "generoso"]]},
    {"id": "b05", "nach": "g13", "muster": "-ik → -ica", "erklaerung": "Wörter auf -ik enden auf -ica und sind weiblich.",
     "beispiele": [["Musik", "la música"], ["Politik", "la política"], ["Klinik", "la clínica"], ["Republik", "la república"], ["Technik", "la técnica"]]},
]

# I2: Stolperfallen für deutsche Lerner. Eigene Seite in der Bibliothek.
STOLPERFALLEN = [
    {"titel": "Falsche Freunde", "eintraege": [
        ["alto", "heißt groß/hoch, nicht »alt« (alt = viejo, mayor)"],
        ["embarazada", "heißt schwanger, nicht »verlegen« (verlegen = tengo vergüenza)"],
        ["la carta", "heißt Brief oder Speisekarte, nicht »Karte« allgemein (Ticket = el boleto, Bankkarte = la tarjeta)"],
        ["el camino", "heißt Weg, nicht »Kamin« (Kamin = la chimenea)"],
        ["el compromiso", "heißt Verpflichtung oder Verlobung, nicht »Kompromiss«"],
        ["guapo (DR)", "heißt in der Dominikanischen Republik meist wütend, nicht »hübsch«"],
    ]},
    {"titel": "Typische Fehler", "eintraege": [
        ["Soy cansado", "→ Estoy cansado. Zustand braucht estar."],
        ["Soy cuarenta años", "→ Tengo cuarenta años. Alter mit tener."],
        ["Yo gusto el café", "→ Me gusta el café. Wörtlich: Mir gefällt der Kaffee."],
        ["Veo mi hermana", "→ Veo a mi hermana. Vor Personen als Objekt steht a."],
        ["No veo nadie", "→ No veo a nadie. Die doppelte Verneinung ist im Spanischen richtig."],
        ["el playa, la problema", "→ la playa, el problema. Das Geschlecht passt nicht immer zur Endung."],
        ["Estoy caliente", "→ Tengo calor. »Estoy caliente« hat eine sexuelle Bedeutung."],
    ]},
    {"titel": "Hören: pero oder perro?", "eintraege": [
        ["pero / perro", "aber / Hund"], ["caro / carro", "teuer / Auto"], ["para / parra", "für / Weinrebe"], ["cero / cerro", "null / Hügel"],
    ]},
]

DOMINIKANISCH_HOEREN = [
    ["Toy cansao.", "Estoy cansado.", "-ado wird zu -ao"],
    ["El pescao 'tá rico.", "El pescado está rico.", "-ado → -ao, est- fällt weg"],
    ["¿Qué tú quieres?", "¿Qué quieres?", "Pronomen bleibt in der Frage vor dem Verb"],
    ["To' 'ta bien.", "Todo está bien.", "Zusammengezogen"],
    ["Yo no voy no.", "No voy.", "Doppelte Verneinung am Satzende, nur verstehen"],
]
