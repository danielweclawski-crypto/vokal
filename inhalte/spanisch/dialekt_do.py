# Zusatzpaket »Dominikanisch«: optional, standardmäßig aus.
# Wird nur gelernt und angezeigt, wenn es in den Einstellungen eingeschaltet ist.
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location("teil1", pathlib.Path(__file__).with_name("teil1.py"))
_t1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_t1)
W, D = _t1.W, _t1.D

def DW(id, es, de, wortart, bsp_es, bsp_de, standard, genus=None, notiz=None):
    w = W(id, es, de, wortart, bsp_es, bsp_de, genus=genus, notiz=notiz)
    w["standard"] = standard
    return w

WOERTER = [
    DW("do-w01", "¿Qué lo que?", "Was geht? / Wie läuft's?", "wendung", "¡Hey! ¿Qué lo que?", "Hey! Was geht?", "¿Qué tal?",
       notiz="Sehr locker, nur unter Freunden. In Nachrichten oft »klk«. Antwort z. B.: »Tranquilo.«"),
    DW("do-w02", "mi pana", "mein Kumpel", "wendung", "Él es mi pana.", "Er ist mein Kumpel.", "mi amigo"),
    DW("do-w03", "¡Dale!", "Okay! / Los! / Abgemacht!", "wendung", "Nos vemos a las ocho. – ¡Dale!", "Wir sehen uns um acht. – Abgemacht!", "¡De acuerdo!"),
    DW("do-w04", "ahorita", "gleich / irgendwann bald", "adverb", "Ahorita vengo.", "Ich komme gleich.", "ahora mismo / más tarde",
       notiz="Dehnbar: kann in fünf Minuten oder in zwei Stunden heißen."),
    DW("do-w05", "a la orden", "gern geschehen / zu Diensten", "wendung", "Gracias. – A la orden.", "Danke. – Gern geschehen.", "de nada"),
    DW("do-w06", "chévere", "toll / cool", "adjektiv", "¡La fiesta está chévere!", "Die Party ist super!", "genial"),
    DW("do-w07", "nítido", "super / bestens", "adjektiv", "¿Cómo está todo? – ¡Nítido!", "Wie läuft alles? – Bestens!", "perfecto"),
    DW("do-w08", "tato", "alles klar / in Ordnung", "wendung", "Nos vemos a las ocho. – Tato.", "Wir sehen uns um acht. – Alles klar.", "todo bien",
       notiz="Zusammengezogen aus »todo está«."),
    DW("do-w09", "la guagua", "der Bus", "nomen", "La guagua para Samaná sale a las diez.", "Der Bus nach Samaná fährt um zehn.", "el autobús", genus="f"),
    DW("do-w10", "el motoconcho", "das Motorradtaxi", "nomen", "Tomamos un motoconcho al pueblo.", "Wir nehmen ein Motorradtaxi ins Dorf.", "el mototaxi", genus="m"),
    DW("do-w11", "el concho", "das Sammeltaxi", "nomen", "El concho pasa por la calle principal.", "Das Sammeltaxi fährt über die Hauptstraße.", "el taxi colectivo", genus="m"),
    DW("do-w12", "la yipeta", "der Geländewagen / SUV", "nomen", "Tiene una yipeta nueva.", "Er hat einen neuen Geländewagen.", "el todoterreno", genus="f", notiz="Von »Jeep«."),
    DW("do-w13", "el colmado", "der kleine Laden an der Ecke", "nomen", "Voy al colmado a comprar agua.", "Ich gehe zum Laden, Wasser kaufen.", "la tienda", genus="m",
       notiz="Laden und Treffpunkt in einem, oft mit Musik und Plastikstühlen davor."),
    DW("do-w14", "la funda", "die Tüte", "nomen", "¿Me da una funda?", "Geben Sie mir eine Tüte?", "la bolsa", genus="f"),
    DW("do-w15", "un chin", "ein kleines bisschen", "wendung", "Dame un chin de agua.", "Gib mir ein kleines bisschen Wasser.", "un poquito"),
    DW("do-w16", "los cuartos", "das Geld", "nomen", "No tengo cuartos.", "Ich habe kein Geld.", "el dinero", genus="m"),
    DW("do-w17", "la chinola", "die Maracuja", "nomen", "Un jugo de chinola, por favor.", "Einen Maracujasaft, bitte.", "el maracuyá", genus="f"),
    DW("do-w18", "las habichuelas", "die Bohnen", "nomen", "Arroz con habichuelas, por favor.", "Reis mit Bohnen, bitte.", "los frijoles", genus="f"),
    DW("do-w19", "la bandera dominicana", "das dominikanische Nationalgericht", "nomen", "Hoy comemos la bandera dominicana.", "Heute essen wir das Nationalgericht.", "arroz, frijoles y carne", genus="f",
       notiz="Reis, Bohnen, Fleisch und Salat. Wörtlich: die dominikanische Flagge."),
    DW("do-w20", "el mangú", "das Kochbananenpüree", "nomen", "En el desayuno como mangú.", "Zum Frühstück esse ich Mangú.", "puré de plátano", genus="m",
       notiz="Typisches Frühstück mit Zwiebeln, Salami, Käse und Ei."),
    DW("do-w21", "el guineo", "die Banane", "nomen", "Un guineo maduro, por favor.", "Eine reife Banane, bitte.", "el plátano / la banana", genus="m",
       notiz="Die süße Banane. el plátano ist in der DR die Kochbanane."),
    DW("do-w22", "la lechoza", "die Papaya", "nomen", "El jugo de lechoza es muy rico.", "Papayasaft ist sehr lecker.", "la papaya", genus="f"),
    DW("do-w23", "la vaina", "das Ding / die Sache", "nomen", "¿Qué es esa vaina?", "Was ist das für ein Ding?", "la cosa", genus="f", notiz="Allzweckwort, sehr umgangssprachlich."),
    DW("do-w24", "¡Qué vaina!", "So ein Mist! / Na so was!", "wendung", "Se fue la luz otra vez. ¡Qué vaina!", "Schon wieder kein Strom. So ein Mist!", "¡Qué mala suerte!"),
    DW("do-w25", "jevi", "cool / klasse", "adjektiv", "¡Qué jevi tu sombrero!", "Cooler Hut!", "genial", notiz="Von engl. »heavy«."),
    DW("do-w26", "el tíguere", "das Schlitzohr / der Lebenskünstler", "nomen", "Ese tipo es un tíguere.", "Der Typ ist ein Schlitzohr.", "el pícaro", genus="m",
       notiz="Kann bewundernd oder warnend gemeint sein."),
    DW("do-w27", "guapo / guapa", "wütend, schlecht gelaunt", "adjektiv", "No le hables, está guapo.", "Sprich ihn nicht an, er ist sauer.", "enojado",
       notiz="Achtung: Im Standardspanisch heißt guapo »hübsch«."),
    DW("do-w28", "chulo / chula", "schön / niedlich", "adjektiv", "¡Qué chulo tu sombrero!", "Wie schön dein Hut ist!", "bonito"),
    DW("do-w29", "el zafacón", "der Mülleimer", "nomen", "Bótalo en el zafacón.", "Wirf es in den Mülleimer.", "la papelera / el basurero", genus="m"),
]

LEKTIONEN = [
    {"id": "do-l1", "titel": "Begrüßen und Zustimmen", "grammatik": None, "woerter": ["do-w01", "do-w02", "do-w03", "do-w04", "do-w05", "do-w06", "do-w07", "do-w08"],
     "dialog": D(("Luis", "¡Klk, Daniel! ¿Qué lo que?", "Hey Daniel! Was geht?"), ("Daniel", "Tranquilo, mi pana. ¿Y tú?", "Entspannt, Kumpel. Und du?"),
                 ("Luis", "Nítido. ¿Vamos a la playa ahorita?", "Bestens. Gehen wir gleich an den Strand?"), ("Daniel", "¡Dale! ¡Qué chévere!", "Okay! Wie cool!"),
                 ("Luis", "Tato. Nos vemos.", "Alles klar. Bis gleich.")),
     "sprechen": ["¿Qué lo que?", "¡Dale!", "Tato."]},
    {"id": "do-l2", "titel": "Unterwegs auf Dominikanisch", "grammatik": None, "woerter": ["do-w09", "do-w10", "do-w11", "do-w12"],
     "dialog": D(("Daniel", "Buenas. ¿Dónde para la guagua para Samaná?", "Hallo. Wo hält der Bus nach Samaná?"),
                 ("Señor", "Ahí en la esquina. O coge un concho hasta el centro.", "Da an der Ecke. Oder nimm ein Sammeltaxi bis ins Zentrum."),
                 ("Daniel", "¿Y un motoconcho a la playa?", "Und ein Motorradtaxi zum Strand?"), ("Señor", "Cien pesos. Pero acuerda el precio antes.", "Hundert Pesos. Aber mach den Preis vorher aus.")),
     "sprechen": ["¿Dónde para la guagua?", "Un motoconcho a la playa, por favor."]},
    {"id": "do-l3", "titel": "Im Colmado und beim Essen", "grammatik": None, "woerter": ["do-w13", "do-w14", "do-w15", "do-w16", "do-w17", "do-w18", "do-w19", "do-w20", "do-w21", "do-w22"],
     "dialog": D(("Daniel", "Buenas. Dos guineos y un jugo de chinola.", "Hallo. Zwei Bananen und einen Maracujasaft."),
                 ("Colmadero", "Aquí tiene. ¿Una funda?", "Bitte. Eine Tüte?"), ("Daniel", "Sí, gracias. ¿Y dónde como una buena bandera?", "Ja, danke. Und wo esse ich eine gute Bandera?"),
                 ("Colmadero", "En el comedor de doña Ana. Arroz, habichuelas y pollo. Y mañana, mangú.", "Im Lokal von Doña Ana. Reis, Bohnen und Hähnchen. Und morgen früh Mangú."),
                 ("Daniel", "¡Nítido! ¿Cuánto es?", "Bestens! Was macht das?")),
     "sprechen": ["Un jugo de chinola.", "¿Una funda?", "Arroz con habichuelas."]},
    {"id": "do-l4", "titel": "Umgangssprache verstehen", "grammatik": None, "woerter": ["do-w23", "do-w24", "do-w25", "do-w26", "do-w27", "do-w28", "do-w29"],
     "dialog": D(("Luis", "¿Y esa vaina?", "Und was ist das für ein Ding?"), ("Daniel", "Un sombrero nuevo.", "Ein neuer Hut."),
                 ("Luis", "¡Qué jevi! Muy chulo.", "Wie cool! Sehr schön."), ("Daniel", "Pero el vendedor estaba guapo…", "Aber der Verkäufer war sauer …"),
                 ("Luis", "Ja, ese es un tíguere. ¡Qué vaina!", "Ha, der ist ein Schlitzohr. So ein Ding!")),
     "sprechen": ["¡Qué vaina!", "¡Qué jevi!"],
     "notiz": "Diese Wörter musst du nicht aktiv benutzen. Wenn du sie verstehst, verstehst du den Alltag."},
]

AUSSPRACHE = [
    {"id": "do-a1", "titel": "Dominikanisch verstehen", "text": "Im dominikanischen Alltag wird schnell gesprochen und viel verschluckt. Das s am Silben- oder Wortende fällt oft weg. »para« wird zu »pa'«. Aus -ado wird -ao. Im Norden (Cibao) klingt r oder l am Silbenende manchmal wie i: »poique« statt »porque«. Fragen behalten oft das Pronomen vor dem Verb: »¿Qué tú quieres?«. Du musst das nicht nachmachen, aber erkennen.",
     "beispiele": ["¿Cómo tú estás?", "Vamos para la playa.", "Estoy cansado.", "porque"],
     "hoeren": [["¿Cómo tú 'tá?", "¿Cómo estás?"], ["Vamo' pa' la playa.", "Vamos para la playa."], ["Toy cansao.", "Estoy cansado."],
                ["El pescao 'tá rico.", "El pescado está rico."], ["¿Qué tú quieres?", "¿Qué quieres?"], ["To' 'ta bien.", "Todo está bien."], ["Yo no voy no.", "No voy."]]},
]

DIALEKT = {
    "id": "do", "name": "Dominikanisch", "land": "Dominikanische Republik",
    "beschreibung": "Ausdrücke, die man in der Dominikanischen Republik ständig hört, und wie man dort spricht. Ergänzt das Standardspanisch, ersetzt es nicht.",
    "woerter": WOERTER, "lektionen": LEKTIONEN, "aussprache": AUSSPRACHE,
    "stolperfallen": [{"titel": "Dominikanisch: andere Bedeutung", "eintraege": [["guapo", "in der DR meist wütend, im Standard hübsch"], ["el plátano", "in der DR die Kochbanane, die süße Banane heißt guineo"]]}],
}
