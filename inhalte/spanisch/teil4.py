# Ergänzungen aus der Recherche (konzept/recherche-ideen.md):
# Denkfragen vor Grammatik, Mischrunden, Wortbrücken, Stolperfallen.
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location("teil1", pathlib.Path(__file__).with_name("teil1.py"))
_t1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_t1)
W, G, L, A, U, B, D = _t1.W, _t1.G, _t1.L, _t1.A, _t1.U, _t1.B, _t1.D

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
    {"id": "m01", "titel": "Zweimal »sein«: ser oder estar?", "nach": ["g02", "g04"],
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
    {"id": "m02", "titel": "»sein« oder »es gibt«: ser, estar, hay?", "nach": ["g02", "g04", "g05"],
     "erkennen": "hay: OB es etwas gibt. estar: WO ein bestimmtes Ding ist. ser: was etwas IST.",
     "uebungen": [
        L("¿___ un cajero por aquí?", "Hay", "Ob es einen gibt → hay.", de="Gibt es hier einen Geldautomaten?"),
        L("¿Dónde ___ el cajero?", "está", "Wo ein bestimmter ist → estar.", de="Wo ist der Geldautomat?"),
        L("El cajero ___ nuevo.", "es", "Eigenschaft → ser.", de="Der Geldautomat ist neu."),
        L("En el hotel ___ dos piscinas.", "hay", "Es gibt zwei → hay (auch bei Mehrzahl).", de="Im Hotel gibt es zwei Pools."),
     ]},
    {"id": "m03", "titel": "»haben« oder »sein«: tener oder estar?", "nach": ["g04", "g11", "g21"],
     "erkennen": "Hunger, Durst, Hitze, Kälte, Angst und Alter HAT man (tener). Müde, krank, glücklich IST man (estar).",
     "uebungen": [
        L("___ hambre. (ich)", "Tengo", "Hunger hat man → tener.", de="Ich habe Hunger."),
        L("___ cansado. (ich)", "Estoy", "Müde ist man → estar.", de="Ich bin müde."),
        L("___ calor. (ich)", "Tengo", "Hitze hat man → tener.", de="Mir ist heiß."),
        L("Tengo cuarenta ___.", "años", "Alter mit tener + años.", de="Ich bin vierzig Jahre alt."),
        L("Mi amigo ___ enfermo.", "está", "Krank ist man → estar.", de="Mein Freund ist krank."),
     ]},
    {"id": "m04", "titel": "»mögen« oder »wollen«: gustar oder querer?", "nach": ["g11", "g12"],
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
    ]},
    {"titel": "Typische Fehler", "eintraege": [
        ["Soy cansado", "→ Estoy cansado. Zustand braucht estar."],
        ["Soy cuarenta años", "→ Tengo cuarenta años. Alter mit tener."],
        ["Yo gusto el café", "→ Me gusta el café. Wörtlich: Mir gefällt der Kaffee."],
        ["Veo mi hermana", "→ Veo a mi hermana. Wenn man eine bestimmte Person sieht oder trifft, steht a davor."],
        ["No veo nadie", "→ No veo a nadie. Die doppelte Verneinung ist im Spanischen richtig."],
        ["el playa, la problema", "→ la playa, el problema. Das Geschlecht passt nicht immer zur Endung."],
        ["Estoy caliente", "→ Tengo calor. »Estoy caliente« hat eine sexuelle Bedeutung."],
    ]},
    {"titel": "Hören: pero oder perro?", "eintraege": [
        ["pero / perro", "aber / Hund"], ["caro / carro", "teuer / Auto"], ["para / parra", "für / Weinrebe"], ["cero / cerro", "null / Hügel"],
    ]},
]
