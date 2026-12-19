# Ergänzungen vom 19.12.2026 nach der Regel „Kein Wort und keine Form wird abgefragt, bevor sie gezeigt wurde“.
# NEU: Wörter, die Übungen, Tests oder Dialoge brauchten, die es aber nicht als Karte gab (Lektion, Wort).
# VERSCHIEBEN: Wörter, die es gab, aber erst in einer späteren Lektion. Sie kommen in die Lektion, die sie zuerst braucht.
# baue_kurs.py hängt die Wörter an die Wortliste der Lektion an. Prüfen: python3 werkzeuge/pruefe_reihenfolge.py

def W(id, es, de, wortart, bsp_es, bsp_de, genus=None, notiz=None):
    w = {"id": id, "es": es, "de": de, "wortart": wortart, "beispiel": {"es": bsp_es, "de": bsp_de}}
    if genus: w["genus"] = genus
    if notiz: w["notiz"] = notiz
    return w

NEU = [
    # A1
    ("k02l2", W("z001", "once, doce, trece", "elf, zwölf, dreizehn", "zahl", "La habitación doce, por favor.", "Zimmer zwölf, bitte.")),
    ("k02l2", W("z002", "catorce, quince, dieciséis", "vierzehn, fünfzehn, sechzehn", "zahl", "El taxi llega en quince minutos.", "Das Taxi kommt in fünfzehn Minuten.")),
    ("k02l2", W("z003", "diecisiete, dieciocho, diecinueve, veinte", "siebzehn, achtzehn, neunzehn, zwanzig", "zahl", "Son veinte pesos.", "Das macht zwanzig Pesos.",
                notiz="Von 16 bis 19 wird zusammengeschrieben: dieci + Zahl (dieciséis, diecisiete …).")),
    ("k03l2", W("z004", "el tren", "der Zug", "nomen", "El tren sale a las ocho.", "Der Zug fährt um acht ab.", genus="m")),
    ("k04l1", W("z005", "la leche", "die Milch", "nomen", "Un café con leche, por favor.", "Einen Milchkaffee, bitte.", genus="f")),
    ("k04l2", W("z006", "el vino", "der Wein", "nomen", "¿Te gusta el vino tinto?", "Magst du Rotwein?", genus="m")),
    ("k05l2", W("z040", "ciento, trescientos, cuatrocientos", "hundert…, dreihundert, vierhundert", "zahl", "Son ciento veinte pesos.", "Das macht hundertzwanzig Pesos.",
                notiz="Genau 100 heißt cien, ab 101 ciento: ciento uno, ciento veinte.")),
    ("k05l2", W("z041", "seiscientos, setecientos, ochocientos, novecientos", "sechshundert, siebenhundert, achthundert, neunhundert", "zahl", "El hotel cuesta setecientos pesos.", "Das Hotel kostet siebenhundert Pesos.",
                notiz="Unregelmäßig: quinientos (500), setecientos (700), novecientos (900).")),
    ("k06l1", W("z007", "martes, miércoles, jueves", "Dienstag, Mittwoch, Donnerstag", "wendung", "El jueves voy al museo.", "Am Donnerstag gehe ich ins Museum.",
                notiz="Wochentage stehen mit el und ohne »am«: el martes = am Dienstag.")),
    ("k06l1", W("z008", "viernes, sábado, domingo", "Freitag, Samstag, Sonntag", "wendung", "El sábado hay una fiesta.", "Am Samstag gibt es eine Party.")),
    ("k09l3", W("z009", "Tengo hambre.", "Ich habe Hunger.", "wendung", "Tengo hambre. ¿Comemos algo?", "Ich habe Hunger. Essen wir etwas?",
                notiz="Wie Tengo sed: Auf Spanisch »hat« man Hunger.")),
    ("k10l2", W("z010", "un momento", "einen Moment", "wendung", "Un momento, por favor.", "Einen Moment, bitte.")),
    # A2
    ("a2k02l3", W("z011", "el restaurante", "das Restaurant", "nomen", "El restaurante de la esquina es muy bueno.", "Das Restaurant an der Ecke ist sehr gut.", genus="m")),
    ("a2k05l3", W("z012", "el dolor", "der Schmerz", "nomen", "Tengo dolor de cabeza.", "Ich habe Kopfschmerzen.", genus="m")),
    ("a2k06l1", W("z013", "cerrar", "schließen / zumachen", "verb", "La tienda cierra a las siete.", "Der Laden schließt um sieben.",
                  notiz="e → ie: cierro, cierras, cierra, cerramos, cierran.")),
    ("a2k06l1", W("z014", "oír", "hören", "verb", "No te oigo bien.", "Ich höre dich nicht gut.", notiz="Unregelmäßig: oigo, oyes, oye, oímos, oyen.")),
    ("a2k07l3", W("z015", "vender", "verkaufen", "verb", "Aquí venden cocos fríos.", "Hier verkaufen sie kalte Kokosnüsse.")),
    ("a2k08l1", W("z016", "el pan", "das Brot", "nomen", "En el desayuno como pan con queso.", "Zum Frühstück esse ich Brot mit Käse.", genus="m")),
    ("a2k08l1", W("z017", "delante de", "vor (räumlich)", "wendung", "Te espero delante del hotel.", "Ich warte vor dem Hotel auf dich.", notiz="Gegenteil: detrás de (hinter).")),
    ("a2k09l3", W("z018", "aburrido / aburrida", "langweilig / gelangweilt", "adjektiv", "La película es muy aburrida.", "Der Film ist sehr langweilig.",
                  notiz="ser aburrido = langweilig sein, estar aburrido = sich langweilen.")),
    # B1
    ("b1k02l2", W("z019", "el arquitecto / la arquitecta", "der Architekt / die Architektin", "nomen", "La arquitecta diseñó el puente.", "Die Architektin hat die Brücke entworfen.", genus="m/f")),
    ("b1k02l2", W("z020", "diseñar", "entwerfen / gestalten", "verb", "¿Quién diseñó este edificio?", "Wer hat dieses Gebäude entworfen?")),
    ("b1k06l2", W("z021", "cuidarse", "auf sich aufpassen", "verb", "Cuídate mucho.", "Pass gut auf dich auf.", notiz="Zum Abschied oft: ¡Cuídate!")),
    ("b1k07l3", W("z022", "el huésped / la huésped", "der Gast (im Hotel)", "nomen", "El hotel tiene cien huéspedes.", "Das Hotel hat hundert Gäste.", notiz="Mehrzahl: los huéspedes.", genus="m/f")),
    ("b1k08l3", W("z023", "guapo / guapa", "gut aussehend / hübsch", "adjektiv", "¡Qué guapa estás hoy!", "Wie hübsch du heute aussiehst!")),
    ("b1k08l3", W("z024", "el concierto", "das Konzert", "nomen", "El concierto es en el parque.", "Das Konzert findet im Park statt.", genus="m")),
    # B2
    ("b2k03l3", W("z025", "mantener", "beibehalten / bewahren", "verb", "Hay que mantener la calma.", "Man muss Ruhe bewahren.", notiz="Wie tener: mantengo, mantienes …")),
    ("b2k03l3", W("z026", "la medianoche", "die Mitternacht", "nomen", "Llegamos a medianoche.", "Wir kamen um Mitternacht an.", genus="f")),
    ("b2k08l1", W("z027", "evidente", "offensichtlich", "adjektiv", "Es evidente que está cansado.", "Es ist offensichtlich, dass er müde ist.")),
    ("b2k08l1", W("z028", "mentir", "lügen", "verb", "No me mientas.", "Lüg mich nicht an.", notiz="e → ie: miento, mientes, miente …")),
    ("b2k09l3", W("z029", "el príncipe / la princesa", "der Prinz / die Prinzessin", "nomen", "La princesa vivía en un castillo.", "Die Prinzessin lebte in einem Schloss.", genus="m/f")),
    # C1
    ("c1k02l3", W("z030", "aumentar", "steigen / erhöhen", "verb", "Los precios aumentaron un diez por ciento.", "Die Preise sind um zehn Prozent gestiegen.")),
    ("c1k03l3", W("z031", "el acusado / la acusada", "der / die Angeklagte", "nomen", "El acusado negó los hechos.", "Der Angeklagte bestritt die Tat.", genus="m/f")),
    ("c1k04l3", W("z032", "perezoso / perezosa", "faul", "adjektiv", "No seas perezoso.", "Sei nicht faul.", notiz="Umgangssprachlich auch: flojo, vago.")),
    ("c1k08l3", W("z033", "naranja", "orange (Farbe)", "adjektiv", "Llevaba una camiseta naranja.", "Er trug ein oranges T-Shirt.", notiz="Als Farbe unveränderlich: camisetas naranja.")),
    ("c1k09l3", W("z034", "satisfactorio / satisfactoria", "zufriedenstellend", "adjektiv", "El resultado fue muy satisfactorio.", "Das Ergebnis war sehr zufriedenstellend.")),
    # C2
    ("c2k01l2", W("z035", "producirse", "geschehen / zustande kommen", "verb", "Se produjo un accidente en la carretera.", "Auf der Straße kam es zu einem Unfall.", notiz="Unregelmäßig im Indefinido: se produjo.")),
    ("c2k03l3", W("z036", "el tesorero / la tesorera", "der Kassenwart / die Kassenwartin", "nomen", "La tesorera presentó las cuentas.", "Die Kassenwartin legte die Abrechnung vor.", genus="m/f")),
    ("c2k05l1", W("z037", "sobrevalorado / sobrevalorada", "überbewertet", "adjektiv", "Ese restaurante está sobrevalorado.", "Das Restaurant ist überbewertet.")),
    ("c2k10l2", W("z038", "la ciudadanía", "die Bürgerschaft / die Staatsbürgerschaft", "nomen", "La ciudadanía exige respuestas.", "Die Bürgerschaft verlangt Antworten.", genus="f")),
    ("c2k10l3", W("z039", "la intención", "die Absicht", "nomen", "No fue mi intención ofenderte.", "Es war nicht meine Absicht, dich zu kränken.", genus="f")),
]

VERSCHIEBEN = {
    "w165": "k06l1",      # la fiesta: Übung in k06l1 (vorher k06l3)
    "a2w320": "k08l2",    # la entrada: Übung »hay que pagar la entrada« in k08l2 (vorher A2)
    "a2w266": "a2k03l3",  # regalar
    "a2w302": "a2k03l3",  # decir
    "a2w410": "a2k05l3",  # mandar
    "b1w029": "a2k10l3",  # mientras (vorher B1)
    "c2w150": "b1k04l2",  # desconfiado (vorher C2)
    "b2w105": "b2k03l1",  # robar
}

def anwenden(kurs):
    lek = {l["id"]: l for k in kurs["kapitel"] for l in k["lektionen"]}
    for wid, ziel in VERSCHIEBEN.items():
        for l in lek.values():
            if wid in l["woerter"]: l["woerter"].remove(wid)
        lek[ziel]["woerter"].append(wid)
    for ziel, w in NEU:
        kurs["woerter"].append(w); lek[ziel]["woerter"].append(w["id"])
