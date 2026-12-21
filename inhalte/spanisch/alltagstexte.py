"""Alltagstexte lesen (Idee 6, 2026-12-21): Speisekarte, Fahrplan, Schild, Kassenbon, Chat, Aushang.

Jeder Text wird frei, sobald die Lektion in "nach" geschafft ist, und nutzt nur Wörter, die bis dahin gezeigt wurden
(geprüft mit werkzeuge/pruefe_reihenfolge.py). Zahlen, Preise und Uhrzeiten stehen in Ziffern.
"namen" sind Eigennamen (Orte, Personen, Geschäfte), die nicht als Wortschatz zählen.
Die Fragen sind auf Deutsch und prüfen das Verstehen, ohne Note. "richtig" ist der Index in "optionen".

Arten und Inhalt:
  schild       schilder: [[Text, Pfeil]]
  speisekarte  kopf, gruppen: [{name, posten: [[Gericht, Preis]]}], fuss
  fahrplan     kopf, spalten, zeilen, fuss
  bon          kopf, posten: [[Ware, Menge, Preis]], summe: [Text, Betrag], zeilen (Zahlung), fuss
  chat         name, nachrichten: [["sie"|"ich", Text]]
  aushang      kopf, zeilen
"uebersetzung": [[spanisch, deutsch]] für die Zeilen, die nach dem Antworten auf Wunsch übersetzt erscheinen.
"""

ALLTAGSTEXTE = [
    {
        "id": "t01", "art": "schild", "titel": "Schilder am Flughafen", "nach": "k02l2",
        "schilder": [["SALIDA", "→"], ["BAÑOS", "←"], ["TAXI", "↑"], ["PASAPORTES", "←"]],
        "uebersetzung": [["Salida", "Ausgang"], ["Baños", "Toiletten"], ["Taxi", "Taxi"], ["Pasaportes", "Passkontrolle (Pässe)"]],
        "fragen": [
            {"frage": "Du suchst die Toilette. Wohin gehst du?", "optionen": ["nach links", "nach rechts", "geradeaus"], "richtig": 0},
            {"frage": "Wo geht es zum Taxi?", "optionen": ["geradeaus", "nach links", "nach rechts"], "richtig": 0},
        ],
    },
    {
        "id": "t02", "art": "speisekarte", "titel": "Die Karte im einfachen Lokal", "nach": "k04l3",
        "kopf": "Comedor Doña Ana", "namen": ["Doña", "Ana"],
        "gruppen": [
            {"name": "Desayuno", "posten": [["Huevos con arroz", "$90"], ["Plátano con huevo", "$80"]]},
            {"name": "Plato del día", "posten": [["Pollo con arroz y frijoles", "$180"], ["Pescado con plátano", "$220"]]},
            {"name": "Para beber", "posten": [["Agua sin gas", "$30"], ["Jugo de maracuyá", "$50"], ["Café", "$35"], ["Cerveza", "$90"]]},
        ],
        "fuss": "Hay comida vegetariana.",
        "uebersetzung": [["Desayuno", "Frühstück"], ["Plato del día", "Tagesgericht"], ["Pollo con arroz y frijoles", "Hähnchen mit Reis und Bohnen"],
                         ["Pescado con plátano", "Fisch mit Kochbanane"], ["Para beber", "Zum Trinken"], ["Hay comida vegetariana.", "Es gibt vegetarisches Essen."]],
        "fragen": [
            {"frage": "Was kostet ein Maracuja-Saft?", "optionen": ["50 Pesos", "35 Pesos", "90 Pesos"], "richtig": 0},
            {"frage": "Was gibt es zum Fisch?", "optionen": ["Kochbanane", "Reis und Bohnen", "Eier"], "richtig": 0},
            {"frage": "Kann man hier vegetarisch essen?", "optionen": ["Ja", "Nein", "Nur zum Frühstück"], "richtig": 0},
        ],
    },
    {
        "id": "t03", "art": "bon", "titel": "Ein Kassenbon", "nach": "k05l2",
        "kopf": "Tienda El Pueblo", "namen": ["Pueblo"],
        "posten": [["Agua (botella)", "2", "$50"], ["Café", "1", "$120"], ["Leche", "1", "$45"], ["Bolsa", "1", "$5"]],
        "summe": ["Pagar", "$220"],
        "zeilen": [["Efectivo", "$500"], ["Cambio", "$280"]],
        "fuss": "¡Gracias!",
        "uebersetzung": [["Agua (botella)", "Wasser (Flasche)"], ["Bolsa", "Tüte"], ["Pagar", "Zu zahlen"], ["Efectivo", "Bargeld"], ["Cambio", "Wechselgeld"]],
        "fragen": [
            {"frage": "Wie viel hat der Einkauf gekostet?", "optionen": ["220 Pesos", "500 Pesos", "280 Pesos"], "richtig": 0},
            {"frage": "Wie wurde bezahlt?", "optionen": ["bar", "mit Karte", "gar nicht"], "richtig": 0},
            {"frage": "Wie viel Wechselgeld gab es zurück?", "optionen": ["280 Pesos", "220 Pesos", "50 Pesos"], "richtig": 0},
        ],
    },
    {
        "id": "t04", "art": "fahrplan", "titel": "Ein Busfahrplan", "nach": "k06l1",
        "kopf": "Parada Centro · Autobús a la playa",
        "spalten": ["Número", "Sale", "Llega"],
        "zeilen": [["12", "7:30", "8:15"], ["12", "9:00", "9:45"], ["7", "10:30", "12:00"], ["12", "13:00", "13:45"]],
        "fuss": "Sábado y domingo: no hay autobús 7.",
        "uebersetzung": [["Parada Centro · Autobús a la playa", "Haltestelle Zentrum · Bus zum Strand"], ["Número / Sale / Llega", "Nummer / fährt ab / kommt an"],
                         ["Sábado y domingo: no hay autobús 7.", "Samstag und Sonntag: Bus 7 fährt nicht."]],
        "fragen": [
            {"frage": "Du nimmst den Bus um 9:00 Uhr. Wann bist du am Strand?", "optionen": ["um 9:45", "um 8:15", "um 12:00"], "richtig": 0},
            {"frage": "Fährt die Linie 7 am Sonntag?", "optionen": ["Nein", "Ja", "Nur am Vormittag"], "richtig": 0},
        ],
    },
    {
        "id": "t05", "art": "chat", "titel": "Eine Nachricht von Ana", "nach": "k06l3",
        "name": "Ana", "namen": ["Ana", "Sol"],
        "nachrichten": [
            ["sie", "¡Hola! ¿Quedamos mañana?"],
            ["ich", "¡Claro! ¿A qué hora?"],
            ["sie", "¿A las 7, en el centro? Hay una fiesta."],
            ["ich", "¡De acuerdo! ¿Dónde?"],
            ["sie", "En la calle Sol, número 12. ¡Nos vemos!"],
        ],
        "uebersetzung": [["¿Quedamos mañana?", "Treffen wir uns morgen?"], ["¿A las 7, en el centro? Hay una fiesta.", "Um 7, im Zentrum? Es gibt ein Fest."],
                         ["En la calle Sol, número 12.", "In der Calle Sol, Nummer 12."]],
        "fragen": [
            {"frage": "Wann trefft ihr euch?", "optionen": ["morgen um 7", "heute um 7", "morgen um 12"], "richtig": 0},
            {"frage": "Warum trefft ihr euch?", "optionen": ["Es gibt ein Fest.", "Ana hat Geburtstag.", "Ihr geht an den Strand."], "richtig": 0},
        ],
    },
    {
        "id": "t06", "art": "schild", "titel": "Schilder am Strand", "nach": "k09l3",
        "schilder": [["¡CUIDADO! MAR FUERTE", ""], ["AGUA NO POTABLE", ""], ["FARMACIA 24 HORAS", "→"], ["HOSPITAL · 5 MINUTOS", "←"]],
        "uebersetzung": [["¡Cuidado! Mar fuerte.", "Vorsicht! Starke See."], ["Agua no potable", "Kein Trinkwasser"],
                         ["Farmacia 24 horas", "Apotheke, 24 Stunden geöffnet"], ["Hospital · 5 minutos", "Krankenhaus · 5 Minuten"]],
        "fragen": [
            {"frage": "Kann man das Wasser hier trinken?", "optionen": ["Nein", "Ja", "Nur abgekocht"], "richtig": 0},
            {"frage": "Hat die Apotheke nachts offen?", "optionen": ["Ja, rund um die Uhr", "Nein", "Nur am Wochenende"], "richtig": 0},
        ],
    },
    {
        "id": "t07", "art": "aushang", "titel": "Ein Aushang im Hotel", "nach": "k10l1",
        "kopf": "Hotel Las Palmas", "namen": ["Palmas"],
        "zeilen": ["Hoy hay un problema con el agua.", "No hay agua de 10:00 a 12:00.", "El desayuno es de 7:00 a 10:00.", "Lo siento. Gracias."],
        "uebersetzung": [["Hoy hay un problema con el agua.", "Heute gibt es ein Problem mit dem Wasser."], ["No hay agua de 10:00 a 12:00.", "Von 10 bis 12 Uhr gibt es kein Wasser."],
                         ["El desayuno es de 7:00 a 10:00.", "Frühstück gibt es von 7 bis 10 Uhr."], ["Lo siento. Gracias.", "Es tut mir leid. Danke."]],
        "fragen": [
            {"frage": "Wann gibt es kein Wasser?", "optionen": ["von 10 bis 12 Uhr", "von 7 bis 10 Uhr", "den ganzen Tag"], "richtig": 0},
            {"frage": "Kannst du um 9:30 Uhr frühstücken?", "optionen": ["Ja", "Nein", "Nur Kaffee"], "richtig": 0},
        ],
    },
    {
        "id": "t08", "art": "aushang", "titel": "Eine Wohnungsanzeige", "nach": "a2k02l1",
        "kopf": "Se alquila apartamento",
        "zeilen": ["Cerca de la playa, en un barrio tranquilo.", "2 dormitorios, cocina y sala con balcón.", "Piscina. Muy limpio.", "$1.200 la semana.", "Llamar al 555 30 12."],
        "uebersetzung": [["Se alquila apartamento", "Wohnung zu vermieten"], ["Cerca de la playa, en un barrio tranquilo.", "Nah am Strand, in einer ruhigen Gegend."],
                         ["2 dormitorios, cocina y sala con balcón.", "2 Schlafzimmer, Küche und Wohnzimmer mit Balkon."], ["Piscina. Muy limpio.", "Pool. Sehr sauber."],
                         ["$1.200 la semana.", "1.200 Pesos pro Woche."], ["Llamar al 555 30 12.", "Anrufen unter 555 30 12."]],
        "fragen": [
            {"frage": "Wie viele Schlafzimmer hat die Wohnung?", "optionen": ["2", "1", "3"], "richtig": 0},
            {"frage": "Was kostet sie?", "optionen": ["1.200 Pesos pro Woche", "1.200 Pesos pro Monat", "120 Pesos pro Tag"], "richtig": 0},
            {"frage": "Wie ist die Gegend?", "optionen": ["ruhig", "laut", "gefährlich"], "richtig": 0},
        ],
    },
    {
        "id": "t09", "art": "aushang", "titel": "Ein Rezept", "nach": "a2k03l2",
        "kopf": "Receta: arroz con pollo",
        "zeilen": ["1 kilo de pollo, 1 libra de arroz, 1 cebolla, ajo, sal y aceite.", "Primero: cortar la cebolla y el ajo.", "Después: freír el pollo con aceite.",
                   "Añadir la cebolla, el ajo, el arroz y agua.", "Hervir 20 minutos."],
        "uebersetzung": [["Receta: arroz con pollo", "Rezept: Reis mit Hähnchen"], ["Primero: cortar la cebolla y el ajo.", "Zuerst: Zwiebel und Knoblauch schneiden."],
                         ["Después: freír el pollo con aceite.", "Danach: das Hähnchen in Öl braten."], ["Añadir la cebolla, el ajo, el arroz y agua.", "Zwiebel, Knoblauch, Reis und Wasser dazugeben."],
                         ["Hervir 20 minutos.", "20 Minuten kochen."]],
        "fragen": [
            {"frage": "Was macht man zuerst?", "optionen": ["Zwiebel und Knoblauch schneiden", "Das Hähnchen braten", "Wasser kochen"], "richtig": 0},
            {"frage": "Wie lange kocht alles zum Schluss?", "optionen": ["20 Minuten", "1 Stunde", "10 Minuten"], "richtig": 0},
        ],
    },
    {
        "id": "t10", "art": "schild", "titel": "Schilder im Nationalpark", "nach": "a2k07l3",
        "schilder": [["PARQUE NACIONAL · HORARIO 8:00 – 17:00", ""], ["PROHIBIDO TIRAR BASURA", ""], ["NO SE PERMITE NADAR EN EL RÍO", ""], ["SE PUEDE SACAR FOTOS", ""], ["CUEVA · SENDERO", "→"]],
        "uebersetzung": [["Parque nacional · Horario 8:00 – 17:00", "Nationalpark · Öffnungszeiten 8 bis 17 Uhr"], ["Prohibido tirar basura", "Müll wegwerfen verboten"],
                         ["No se permite nadar en el río", "Schwimmen im Fluss nicht erlaubt"], ["Se puede sacar fotos", "Fotografieren erlaubt"], ["Cueva · Sendero", "Höhle · Wanderweg"]],
        "fragen": [
            {"frage": "Darf man im Fluss schwimmen?", "optionen": ["Nein", "Ja", "Nur am Morgen"], "richtig": 0},
            {"frage": "Bis wann ist der Park offen?", "optionen": ["bis 17 Uhr", "bis 8 Uhr", "rund um die Uhr"], "richtig": 0},
            {"frage": "Darfst du Fotos machen?", "optionen": ["Ja", "Nein", "Nur ohne Blitz"], "richtig": 0},
        ],
    },
]
