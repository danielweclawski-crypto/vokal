# C2 Grammatik, Themen 16 bis 30 (Kapitel 6 bis 10).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g16", "Fachwörter entschlüsseln: griechische und lateinische Bausteine", "-itis, -algia, hiper-, hipo- und Co.",
      "Medizin, Wissenschaft und Technik bauen Wörter aus festen Bausteinen. Wer sie kennt, versteht neue Fachwörter sofort – und sie sind fast gleich wie im Deutschen.\n\n"
      "| Baustein | Bedeutung | Beispiel |\n|---|---|---|\n| **-itis** | Entzündung | *la gastritis, la otitis, la dermatitis* |\n"
      "| **-algia** | Schmerz | *la neuralgia, la mialgia* |\n| **hiper- / hipo-** | über / unter | *la hipertensión, la hipoglucemia* |\n"
      "| **-logía / -ólogo** | Lehre / Fachmann | *la cardiología, el cardiólogo* |\n| **-patía** | Leiden | *la cardiopatía* |\n"
      "| **-ectomía** | Entfernung | *la apendicectomía* |\n| **cefal-** | Kopf | *la cefalea* |\n| **gastr-** | Magen | *gastrointestinal* |\n\n"
      "Genus: Wörter auf **-itis, -algia, -patía, -logía** sind weiblich. Wörter auf **-ma** aus dem Griechischen oft männlich: *el síntoma, el trauma, el edema*.\n\n"
      "Im Gespräch mit Patienten benutzen Ärzte oft das Alltagswort: *dolor de cabeza* statt *cefalea*.",
      [("El cardiólogo le diagnosticó una cardiopatía leve.", "Der Kardiologe stellte eine leichte Herzerkrankung fest."),
       ("Tiene una otitis; por eso le duele el oído.", "Er hat eine Mittelohrentzündung; deshalb tut ihm das Ohr weh."),
       ("La hipotensión puede causar mareos.", "Niedriger Blutdruck kann Schwindel verursachen."),
       ("El edema bajó con el tratamiento.", "Die Schwellung ging mit der Behandlung zurück.")],
      [L("La ___ es la inflamación del estómago.", "gastritis", "gastr- + -itis.", de="Die Gastritis ist die Entzündung des Magens."),
       L("La presión alta se llama ___.", "hipertensión", "hiper- = über.", de="Hoher Blutdruck heißt Hypertonie."),
       L("El médico del corazón es el ___.", "cardiólogo", "-ólogo.", de="Der Herzarzt ist der Kardiologe."),
       L("La ___ es un dolor de cabeza. (Fachwort)", "cefalea", "cefal- = Kopf.", de="Die Zephalgie ist ein Kopfschmerz."),
       A("Welches Genus hat »otitis«?", ["männlich", "weiblich"], 1, "-itis ist weiblich."),
       A("Welches Genus hat »síntoma«?", ["el", "la"], 0, "-ma aus dem Griechischen."),
       A("»Hipoglucemia« bedeutet …", ["zu wenig Zucker im Blut", "zu viel Zucker im Blut"], 0, "hipo- = unter."),
       U("Er leidet an Bluthochdruck.", ["Padece hipertensión.", "Padece de hipertensión.", "Sufre de hipertensión."], "padecer (de).")],
      typische_fehler=["*la síntoma, la problema* – griechische Wörter auf -ma sind meist männlich: **el síntoma, el problema**."],
      denkfrage=("Was könnte »la neuralgia« sein?", ["ein Nervenschmerz", "eine Nervenentzündung"], 0)),

    G("g17", "se für das Ganze: me comí el pastel, se sabe la lección", "Pronomen, die Vollständigkeit ausdrücken.",
      "Viele Verben bekommen ein *se/me/te* ohne reflexive Bedeutung. Es drückt aus: **ganz und gar, bis zum Ende, mit Genuss**.\n\n"
      "| ohne se | mit se |\n|---|---|\n| *Comí pastel.* (ich aß Kuchen) | *Me comí **el** pastel.* (den ganzen Kuchen) |\n"
      "| *Bebió agua.* | *Se bebió **toda** la botella.* |\n| *Leí el libro.* | *Me leí el libro **en una noche**.* |\n"
      "| *Sé la respuesta.* | *Me sé la lección **de memoria**.* |\n| *Tomé café.* | *Me tomé un cafecito.* (gemütlich) |\n\n"
      "Regel: Das *se* steht fast nur bei einem **bestimmten, abgegrenzten** Objekt (*el pastel, la botella, tres libros*), nicht bei unbestimmten Mengen: *Como pan* – nicht *Me como pan*.\n\n"
      "Ähnlich: *ganarse la vida, aprenderse, creerse, fumarse, recorrerse*.",
      [("Se comió toda la pizza él solo.", "Er hat die ganze Pizza allein gegessen."),
       ("Me sé de memoria todas sus canciones.", "Ich kann alle seine Lieder auswendig."),
       ("Nos recorrimos toda la isla en una semana.", "Wir haben die ganze Insel in einer Woche bereist."),
       ("Tómate el jarabe, todo.", "Nimm den Sirup, alles.")],
      [L("___ comí el pastel entero.", "Me", "ganz → me.", de="Ich habe den ganzen Kuchen gegessen."),
       L("Se ___ (beber) toda la botella. (er, Vergangenheit)", "bebió", "se + bestimmtes Objekt.", de="Er hat die ganze Flasche getrunken."),
       L("¿Te ___ (saber) el poema de memoria?", "sabes", "saberse.", de="Kannst du das Gedicht auswendig?"),
       L("Me ___ (leer) el libro en una noche.", "leí", "leerse.", de="Ich habe das Buch in einer Nacht gelesen."),
       A("Welcher Satz ist natürlich?", ["Me como pan todos los días.", "Como pan todos los días."], 1, "unbestimmte Menge → ohne se."),
       A("»Se ganó la confianza de todos« – das se zeigt …", ["Vollständigkeit / Erfolg", "eine Rückbezüglichkeit"], 0, "ganarse."),
       U("Er verdient sich seinen Lebensunterhalt als Lehrer.", ["Se gana la vida como profesor.", "Se gana la vida de profesor."], "ganarse la vida."),
       B("Wir haben die ganze Stadt zu Fuß abgelaufen.", ["Nos", "recorrimos", "toda", "la", "ciudad", "a", "pie."], "recorrerse.")],
      typische_fehler=["*Me bebo agua* – bei unbestimmter Menge ohne se: **Bebo agua**. Mit Menge: **Me bebo un vaso de agua**."],
      denkfrage=("»Me fumé un cigarrillo« vs. »Fumo« – was betont das me?", ["eine einzelne, abgeschlossene Handlung", "eine Gewohnheit"], 0)),

    G("g18", "Infinitiv mit Zusatzsinn: nada más llegar, con ser rico, ¡a dormir!", "Kurze Formen für Zeit, Einräumung und Aufforderung.",
      "Der Infinitiv mit einer Präposition ersetzt ganze Nebensätze:\n\n"
      "| Form | Bedeutung | Beispiel |\n|---|---|---|\n| **nada más + Inf.** | gleich nachdem | ***Nada más llegar**, me llamó.* – Kaum angekommen, rief er mich an. |\n"
      "| **con + Inf.** | obwohl / trotz (gehoben) | ***Con ser** tan rico, no es feliz.* – Obwohl er so reich ist, … |\n"
      "| **con + Inf.** | wenn nur / es reicht | ***Con decírselo** basta.* – Es reicht, es ihm zu sagen. |\n"
      "| **¡a + Inf.!** | Aufforderung | ***¡A dormir!*** – Ab ins Bett! ***¡A trabajar!*** |\n"
      "| **de + Inf.** | wenn (bekannt aus B2) | ***De seguir así**, …* |\n| **por + Inf.** | noch zu tun | *Quedan tres casas **por pintar**.* |\n\n"
      "Bei *con + Infinitiv* entscheidet der Zusammenhang, ob »obwohl« oder »es reicht« gemeint ist.",
      [("Nada más abrir la puerta, el perro salió corriendo.", "Kaum hatte ich die Tür geöffnet, rannte der Hund hinaus."),
       ("Con ser tan joven, sabe muchísimo.", "Obwohl er so jung ist, weiß er sehr viel."),
       ("¡Niños, a la cama!", "Kinder, ab ins Bett!"),
       ("Me quedan dos capítulos por leer.", "Mir bleiben noch zwei Kapitel zu lesen.")],
      [L("Nada más ___ (despertarse), miró el teléfono.", "despertarse", "nada más + Infinitiv.", de="Kaum aufgewacht, schaute er aufs Handy."),
       L("¡___ comer! La comida está lista.", "A", "Aufforderung.", de="Essen! Das Essen ist fertig."),
       L("Con ___ (ser) tan inteligente, no aprobó.", "ser", "con + Infinitiv = obwohl.", de="Obwohl er so intelligent ist, hat er nicht bestanden."),
       L("Quedan muchos problemas ___ resolver.", "por", "por + Infinitiv = noch zu.", de="Es bleiben viele Probleme zu lösen."),
       L("Con ___ (llamar) una vez, es suficiente.", "llamar", "con = es reicht.", de="Einmal anrufen reicht."),
       A("»Nada más salir el sol, partimos« bedeutet …", ["gleich bei Sonnenaufgang brachen wir auf", "wir brachen nur auf, wenn die Sonne schien"], 0, "gleich nachdem."),
       A("»Con tener dinero no basta« heißt …", ["Geld zu haben reicht nicht.", "Obwohl er Geld hat, reicht es nicht."], 0, "con + Inf. = es reicht (hier verneint)."),
       B("Kaum angekommen, rief sie mich an.", ["Nada", "más", "llegar,", "me", "llamó."], "nada más + Infinitiv.")],
      typische_fehler=["*Nada más que llegó* (umgangssprachlich möglich) – Standard: **nada más llegar** oder **en cuanto llegó**."],
      denkfrage=("»La casa está por limpiar.« Ist sie sauber?", ["nein, sie muss noch geputzt werden", "ja"], 0)),

    G("g19", "Plötzlicher Beginn: echarse a correr, romper a llorar, ponerse a", "Periphrasen für einen Anfang mit Wucht.",
      "Das Spanische hat mehrere Verben, die einen **Beginn** ausdrücken, jeweils mit eigener Färbung:\n\n"
      "| Periphrase | Färbung | Beispiel |\n|---|---|---|\n| **empezar / comenzar a** | neutral | *Empezó a llover.* |\n"
      "| **ponerse a** | sich daranmachen | *Se puso a estudiar.* |\n| **echarse a** | plötzlich (correr, reír, llorar, temblar) | *Se echó a correr.* |\n"
      "| **romper a** | heftig ausbrechend (llorar, reír, hablar) | *Rompió a llorar.* |\n| **estallar en** + Nomen | explodierend | *Estalló en carcajadas.* |\n\n"
      "Für eine **anhaltende** Wirkung danach: **quedarse + Gerundio**: *Se quedó mirando el mar.* – Er blieb stehen und schaute aufs Meer.\n\n"
      "In Literatur und lebendigem Erzählen machen diese Verben den Text bildhaft.",
      [("Al ver la policía, se echó a correr.", "Als er die Polizei sah, rannte er los."),
       ("La niña rompió a llorar.", "Das Mädchen brach in Tränen aus."),
       ("Se puso a escribir sin parar.", "Er fing an, ununterbrochen zu schreiben."),
       ("Se quedó pensando un buen rato.", "Er blieb eine ganze Weile in Gedanken.")],
      [L("Cuando oyó el chiste, se echó ___ reír.", "a", "echarse a.", de="Als er den Witz hörte, brach er in Lachen aus."),
       L("De repente, ___ a llover a cántaros.", ["empezó", "comenzó", "rompió"], "Beginn.", de="Plötzlich fing es an, in Strömen zu regnen."),
       L("Después de cenar, se ___ a leer.", "puso", "ponerse a.", de="Nach dem Abendessen machte er sich ans Lesen."),
       L("Todos ___ en carcajadas.", "estallaron", "estallar en.", de="Alle brachen in schallendes Gelächter aus."),
       L("Se quedó ___ (mirar) por la ventana.", "mirando", "quedarse + Gerundio.", de="Sie blieb am Fenster stehen und schaute hinaus."),
       A("Was passt zu einer plötzlichen Flucht?", ["Se echó a correr.", "Se puso a correr."], 0, "echarse a = plötzlich."),
       A("»Rompió a hablar« sagt man z. B. von …", ["einem Kind, das endlich zu sprechen beginnt", "einem Radiomoderator"], 0, "erstmals, heftig."),
       B("Das Kind brach in Tränen aus.", ["El", "niño", "rompió", "a", "llorar."], "romper a.")],
      typische_fehler=["*Se echó a estudiar* – *echarse a* passt zu plötzlichen Bewegungen und Gefühlen, für Arbeit: **se puso a estudiar**."],
      denkfrage=("Welche Form wirkt am heftigsten?", ["romper a llorar", "empezar a llorar"], 0)),

    G("g20", "le, la, lo: Leísmo, Laísmo und Loísmo erkennen", "Wenn Bücher aus Spanien anders klingen.",
      "Im neutralen lateinamerikanischen Spanisch gilt die Standardregel:\n- **lo / la** = direktes Objekt: *Lo vi. La llamé.*\n- **le** = indirektes Objekt: *Le di el libro.*\n\n"
      "In Teilen Spaniens (und in Literatur von dort) liest du Abweichungen:\n\n"
      "| Erscheinung | Beispiel | Standard | Bewertung |\n|---|---|---|---|\n"
      "| **Leísmo** (Person, männlich) | *A Juan **le** vi.* | *Lo vi.* | von der RAE geduldet |\n"
      "| **Laísmo** | ***La** dije la verdad.* | ***Le** dije …* | gilt als Fehler |\n| **Loísmo** | ***Lo** di un regalo.* | ***Le** di …* | gilt als Fehler |\n\n"
      "In Lateinamerika ist ein **Leísmo aus Höflichkeit** verbreitet: *¿**Le** ayudo, señora?* *Le saluda atentamente.* Mit *usted* klingt *le* respektvoller.\n\n"
      "Du sprichst selbst nach der Standardregel; Abweichungen musst du nur verstehen.",
      [("A tu hermano lo vi ayer.", "Deinen Bruder habe ich gestern gesehen. (Standard)"),
       ("A tu hermano le vi ayer.", "dasselbe, mit Leísmo (Spanien)"),
       ("Le saluda atentamente, …", "Mit freundlichen Grüßen … (Höflichkeits-le)"),
       ("A María le regalé flores.", "Maria habe ich Blumen geschenkt. (Standard: indirekt)")],
      [L("A Pedro ___ vi en el mercado. (Standard)", "lo", "direktes Objekt, männlich.", de="Pedro habe ich auf dem Markt gesehen."),
       L("A Ana ___ dije la verdad. (Standard)", "le", "indirektes Objekt.", de="Ana habe ich die Wahrheit gesagt."),
       L("A mis padres ___ llamo cada domingo.", "los", "direktes Objekt, Mehrzahl.", de="Meine Eltern rufe ich jeden Sonntag an."),
       L("A mi madre ___ compré un regalo.", "le", "indirektes Objekt.", de="Meiner Mutter habe ich ein Geschenk gekauft."),
       A("»La dije que viniera« enthält …", ["Laísmo", "Leísmo"], 0, "la statt le."),
       A("»A Juan le conocí en Madrid« enthält …", ["Leísmo", "Loísmo"], 0, "le statt lo."),
       A("Welche Form benutzt du im neutralen Spanisch?", ["A Juan lo conocí.", "A Juan le conocí."], 0, "Standard: lo."),
       U("Ich habe sie (Maria) gestern gesehen.", ["La vi ayer.", "A María la vi ayer."], "direktes Objekt → la.")],
      typische_fehler=["Leísmo aus spanischen Lehrbüchern übernehmen – in Lateinamerika klingt *le vi* (für *lo vi*) fremd."],
      denkfrage=("Warum sagt ein Verkäufer »¿Le ayudo?« zu einer Kundin?", ["Höflichkeits-le bei usted", "weil ayudar immer le verlangt"], 0)),

    G("g21", "Erlebte Rede und innerer Monolog", "Wie Romane Gedanken zeigen, ohne »dachte er« zu sagen.",
      "Literatur kennt drei Arten, Gedanken wiederzugeben:\n\n"
      "1. **Direkte Rede:** *Pensó: «¿Por qué no me ha llamado?»*\n2. **Indirekte Rede:** *Pensó que por qué no la había llamado.*\n"
      "3. **Erlebte Rede** (*estilo indirecto libre*): *¿Por qué no la había llamado? Seguro que estaba con otra.*\n\n"
      "Kennzeichen der erlebten Rede:\n- dritte Person und Vergangenheit (wie die Erzählung),\n- aber Fragen, Ausrufe und Gefühle der Figur,\n- Futur und Konditional als Vermutung: *¿Estaría enfadado?*\n- kein *pensó que* davor.\n\n"
      "Der **innere Monolog** geht noch weiter: erste Person, Präsens, Gedankensprünge, oft ohne Satzzeichen.\n\n"
      "Für dich als Leser: Wenn plötzlich Fragen und Ausrufe in der Erzählung stehen, spricht meist die Figur.",
      [("Miró el reloj. ¡Las diez ya! ¿Dónde se habría metido?", "Sie schaute auf die Uhr. Schon zehn! Wo mochte er stecken?"),
       ("No, no podía ser. ¿Cómo iba a dejarla así?", "Nein, das konnte nicht sein. Wie sollte er sie so zurücklassen?"),
       ("Pensó que quizá era mejor callar.", "Er dachte, dass es vielleicht besser sei zu schweigen. (indirekt)"),
       ("Mañana, mañana se lo diría todo.", "Morgen, morgen würde er ihr alles sagen.")],
      [A("»¿Y si no volvía nunca? Dios mío.« ist …", ["erlebte Rede", "direkte Rede"], 0, "dritte Person, Vergangenheit, Gefühl."),
       A("»Pensó: «No vuelvo nunca»« ist …", ["direkte Rede", "erlebte Rede"], 0, "mit Doppelpunkt und Anführungszeichen."),
       L("¿Dónde ___ (estar) a esas horas? (Vermutung, Vergangenheit)", "estaría", "Konditional der Vermutung.", de="Wo mochte er um diese Zeit sein?"),
       L("Mañana se lo ___ (decir) todo. (erlebte Rede)", "diría", "Zukunft aus der Vergangenheit.", de="Morgen würde er ihr alles sagen."),
       L("Pensó ___ no valía la pena. (indirekt)", "que", "indirekte Rede.", de="Er dachte, dass es sich nicht lohne."),
       A("Was fehlt in der erlebten Rede typischerweise?", ["»pensó que«", "die Vergangenheit"], 0, "kein Einleitungsverb."),
       U("Wo mochte sie stecken?", ["¿Dónde se habría metido?", "¿Dónde estaría?"], "Konditional der Vermutung."),
       B("Wie sollte er sie verlassen?", ["¿Cómo", "iba", "a", "dejarla?"], "iba a.")],
      typische_fehler=["Erlebte Rede für einen Erzählerkommentar halten – meist spricht die Figur."],
      denkfrage=("»¡Qué tonta había sido!« – wer urteilt?", ["die Figur über sich selbst", "der Erzähler über die Figur"], 0)),

    G("g22", "Ein Wort, zwei Sinne: Polysemie und Wortspiele", "Doppeldeutigkeit verstehen und genießen.",
      "Viele Witze, Schlagzeilen und Werbesprüche leben von Wörtern mit mehreren Bedeutungen:\n\n"
      "| Wort | Bedeutung 1 | Bedeutung 2 |\n|---|---|---|\n| **el banco** | Bank (Geld) | Sitzbank, Fischschwarm |\n"
      "| **la vela** | Kerze | Segel |\n| **la cola** | Schwanz | Warteschlange, Klebstoff |\n| **el gato** | Katze | Wagenheber |\n"
      "| **la capital / el capital** | Hauptstadt | Kapital |\n| **el cura / la cura** | Priester | Heilung |\n| **el orden / la orden** | Ordnung | Befehl, Orden |\n\n"
      "Achte auf das **Genus**: Manche Wörter ändern mit dem Artikel ihre Bedeutung (*el capital – la capital*).\n\n"
      "Typischer Kinderwitz: *–¿Qué le dijo un banco a otro banco? –¡Qué sentado estás!* (Bank zum Sitzen / Geldbank).",
      [("Me senté en un banco del parque.", "Ich setzte mich auf eine Parkbank."),
       ("Hay una cola enorme en el banco.", "In der Bank gibt es eine riesige Schlange."),
       ("Necesito un gato para cambiar la llanta.", "Ich brauche einen Wagenheber, um den Reifen zu wechseln."),
       ("El cura habló de la cura del alma.", "Der Priester sprach von der Heilung der Seele.")],
      [L("Santo Domingo es ___ capital de la República Dominicana.", "la", "Hauptstadt = la capital.", de="Santo Domingo ist die Hauptstadt der Dominikanischen Republik."),
       L("Invirtió todo ___ capital en la empresa.", "el", "Geld = el capital.", de="Er investierte sein ganzes Kapital in die Firma."),
       L("El general dio ___ orden de atacar.", "la", "Befehl = la orden.", de="Der General gab den Befehl zum Angriff."),
       L("Hay que mantener ___ orden en la sala.", "el", "Ordnung = el orden.", de="Man muss im Saal für Ordnung sorgen."),
       A("»Se quedó sin luz y encendió una vela.« – vela heißt hier …", ["Kerze", "Segel"], 0, "ohne Strom."),
       A("»Hice cola dos horas« bedeutet …", ["Ich stand zwei Stunden an.", "Ich habe zwei Stunden geklebt."], 0, "hacer cola."),
       A("»–¿Qué le dijo un banco a otro banco? –¡Qué sentado estás!« Warum ist das lustig?", ["banco = Bank zum Sitzen und Geldinstitut", "weil Banken nicht sprechen"], 0, "Polysemie."),
       U("Der Priester kam ins Krankenhaus.", ["El cura vino al hospital.", "El cura llegó al hospital."], "el cura = Priester.")],
      typische_fehler=["*la orden* (Befehl) und *el orden* (Ordnung) verwechseln."],
      denkfrage=("»La cura del cura« – wie viele Bedeutungen?", ["zwei: Heilung und Priester", "eine"], 0)),

    G("g23", "Groß, klein, abwertend: -ón, -azo, -ucho, -ejo", "Endungen, die Gefühle tragen.",
      "Auf A2 hast du *-ito* als Verkleinerung gelernt. Auf C2 geht es um die **Gefühlsfarbe** von Endungen:\n\n"
      "| Endung | Wirkung | Beispiele |\n|---|---|---|\n| **-ito / -ita** | klein, lieb, höflich | *un cafecito, ahorita* |\n"
      "| **-ón / -ona** | groß, oft spöttisch | *grandullón, solterón, cabezón* |\n| **-azo** | groß, beeindruckend; auch Schlag | *un carrazo, un golazo; un portazo* |\n"
      "| **-ucho / -ucha** | ärmlich, abwertend | *casucha, pueblucho, cuartucho* |\n| **-ejo / -eja** | klein und wertlos | *animalejo, lugarejo* |\n"
      "| **-uzo / -uza** | stark abwertend | *gentuza* |\n\n"
      "In Lateinamerika ist *-ito* besonders häufig und oft reine Freundlichkeit: *¿Me espera un momentito?* *-azo* kann auch Lob sein: *¡Qué partidazo!*\n\n"
      "Achtung: Manche Formen sind eigene Wörter geworden: *el sillón* (Sessel), *la ventanilla* (Schalter), *el cajón* (Schublade).",
      [("Vivían en un cuartucho sin ventanas.", "Sie lebten in einem elenden Zimmer ohne Fenster."),
       ("¡Qué golazo!", "Was für ein Traumtor!"),
       ("Dio un portazo y se fue.", "Er knallte die Tür zu und ging."),
       ("Espérame un momentito.", "Warte einen kleinen Moment auf mich.")],
      [L("Esa casa es una ___ (casa + -ucha).", "casucha", "abwertend.", de="Dieses Haus ist eine Bruchbude."),
       L("Marcó un ___ (gol + -azo).", "golazo", "beeindruckend.", de="Er schoss ein Traumtor."),
       L("Dio un ___ (puerta + -azo) al salir.", "portazo", "Schlag mit der Tür.", de="Beim Hinausgehen knallte er die Tür zu."),
       L("Mi tío es un ___ (soltero + -ón) empedernido.", "solterón", "-ón spöttisch.", de="Mein Onkel ist ein eingefleischter Junggeselle."),
       A("Was ist »el sillón«?", ["ein Sessel", "ein großer Stuhl (abwertend)"], 0, "lexikalisiert."),
       A("»Un pueblucho« klingt …", ["abwertend", "liebevoll"], 0, "-ucho."),
       A("»¡Qué partidazo!« ist …", ["ein Lob", "eine Kritik"], 0, "-azo als Lob."),
       U("Wart mal ein Momentchen.", ["Espera un momentito.", "Espérame un momentito."], "-ito höflich.")],
      typische_fehler=["*-ón* immer als »groß« deuten – *el ratón* (Maus) und *el cajón* (Schublade) sind eigene Wörter."],
      denkfrage=("»Un cochazo« oder »un carrazo« – was meint der Sprecher?", ["ein beeindruckendes Auto", "ein kaputtes Auto"], 0)),

    G("g24", "Sprichwörter richtig einsetzen", "Wie man refranes zitiert, kürzt und anpasst.",
      "Sprichwörter (*refranes*) sind in Lateinamerika lebendig – besonders bei älteren Menschen und auf dem Land. Drei Regeln:\n\n"
      "1. **Einleitung:** *Como dice el refrán, … / Ya lo dice el dicho: … / Bien dicen que …*\n"
      "2. **Kürzen:** Bekannte Sprichwörter werden oft nur halb gesagt: *Camarón que se duerme…* oder *Dime con quién andas…* Der Rest ist klar.\n"
      "3. **Grammatik:** Viele refranes haben altes Satzbau-Muster: *El que (quien) + Verb …*: *El que mucho abarca, poco aprieta.* / *Quien bien te quiere te hará llorar.*\n\n"
      "Typische Struktur: zwei Teile, oft gereimt oder rhythmisch: *Del dicho / al hecho / hay mucho trecho.*\n\n"
      "Vorsicht: Sprichwörter wirken in einer Rede oder E-Mail an Fremde schnell altbacken. Unter Freunden und in der Familie sind sie herzlich.",
      [("Como dice el refrán, no hay mal que por bien no venga.", "Wie das Sprichwort sagt: Alles Schlechte hat auch sein Gutes."),
       ("Bueno, ya sabes: camarón que se duerme…", "Na ja, du weißt ja: Wer schläft, verliert …"),
       ("Más vale tarde que nunca.", "Besser spät als nie."),
       ("Quien mucho abarca, poco aprieta.", "Wer zu viel anpackt, schafft nichts richtig.")],
      [L("Camarón que se duerme, se lo lleva la ___.", "corriente", "Sprichwort ergänzen.", de="Wer schläft, verliert."),
       L("Dime con quién andas y te diré quién ___.", "eres", "Sprichwort ergänzen.", de="Sag mir, mit wem du umgehst, und ich sage dir, wer du bist."),
       L("Del dicho al hecho hay mucho ___.", "trecho", "Reim: hecho – trecho.", de="Versprechen und Halten ist zweierlei."),
       L("En boca cerrada no entran ___.", "moscas", "Sprichwort ergänzen.", de="Schweigen ist Gold."),
       L("Como dice el ___, más vale tarde que nunca.", ["refrán", "dicho"], "Einleitung.", de="Wie das Sprichwort sagt: Besser spät als nie."),
       A("Ein Freund verliert seinen Job und findet danach einen besseren. Was passt?", ["No hay mal que por bien no venga.", "En boca cerrada no entran moscas."], 0, "Gutes im Schlechten."),
       A("Jemand bietet dir ein sicheres Angebot, du hoffst auf ein besseres. Was rät ein Freund?", ["Más vale pájaro en mano que cien volando.", "Camarón que se duerme…"], 0, "lieber das Sichere."),
       B("Besser spät als nie.", ["Más", "vale", "tarde", "que", "nunca."], "Sprichwort.")],
      typische_fehler=["Sprichwörter wörtlich ins Deutsche übersetzen – die Bilder sind andere (Garnele statt Schläfer)."],
      denkfrage=("Warum genügt oft »Dime con quién andas…«?", ["Jeder kennt den Rest.", "Der Rest ist unhöflich."], 0)),

    G("g25", "Wissenschaftlich schreiben: cabe señalar, se observa, parece indicar", "Unpersönlich, vorsichtig, genau.",
      "Wissenschaftliche Texte auf Spanisch haben einen eigenen Stil:\n\n"
      "**1. Unpersönlich:** *se observa, se ha comprobado, se analizaron* statt *yo vi*. Oder Autoren-Plural: *Como hemos visto, …*\n"
      "**2. Vorsichtig (Hedging):** *Los datos **parecen indicar** que … / **Cabría pensar** que … / **Es posible que** + Subjuntivo / en principio, en cierta medida*.\n"
      "**3. Hinweisformeln:** *cabe señalar / conviene destacar / es preciso subrayar que …*\n"
      "**4. Herleitungen:** *se desprende de, de ello se deduce, a la luz de estos resultados*.\n\n"
      "Typische Fehler: zu viel *yo*, zu starke Behauptungen (*demuestra* statt *sugiere*), und Gerundien für Folgen.\n\n"
      "Vergleich: *Demostramos que funciona.* (sehr stark) → *Los resultados sugieren que podría funcionar.* (vorsichtig)",
      [("Cabe señalar que la muestra es reducida.", "Es ist darauf hinzuweisen, dass die Stichprobe klein ist."),
       ("Los datos parecen indicar una tendencia al alza.", "Die Daten scheinen auf einen Aufwärtstrend hinzudeuten."),
       ("De ello se deduce que la hipótesis es correcta.", "Daraus lässt sich schließen, dass die Hypothese stimmt."),
       ("Se analizaron quinientas encuestas.", "Es wurden fünfhundert Fragebögen ausgewertet.")],
      [L("___ señalar que el estudio tiene limitaciones.", "Cabe", "Hinweisformel.", de="Es ist darauf hinzuweisen, dass die Studie Grenzen hat."),
       L("Se ___ (analizar) doscientas muestras.", "analizaron", "se + Plural.", de="Es wurden zweihundert Proben analysiert."),
       L("Es posible que los resultados ___ (variar).", "varíen", "es posible que + Subjuntivo.", de="Es ist möglich, dass die Ergebnisse schwanken."),
       L("De los datos se ___ que hay una relación.", "desprende", "se desprende.", de="Aus den Daten geht hervor, dass es einen Zusammenhang gibt."),
       L("Los resultados parecen ___ un aumento.", "indicar", "Hedging.", de="Die Ergebnisse scheinen auf einen Anstieg hinzuweisen."),
       A("Was klingt wissenschaftlich angemessen?", ["Yo creo que esto es así.", "Los datos sugieren que esto es así."], 1, "unpersönlich, vorsichtig."),
       A("Welches Verb ist vorsichtiger?", ["demostrar", "sugerir"], 1, "sugerir."),
       B("Es ist wichtig hervorzuheben, dass …", ["Conviene", "destacar", "que", "…"], "Hinweisformel.")],
      typische_fehler=["*Se analizó las muestras* – Verb nach der Sache: **se analizaron las muestras**.", "Gerundio für Folgen: *…, causando* → besser **lo que causó**."],
      denkfrage=("Warum schreiben Forscher »los datos sugieren« statt »los datos demuestran«?", ["weil ein Ergebnis selten endgültig ist", "weil demostrar falsch ist"], 0)),

    G("g26", "Referieren: sostener, matizar, refutar – und der richtige Modus", "Andere wiedergeben, genau und fair.",
      "Wer einen Text zusammenfasst, braucht mehr als *dice que*. Jedes Verb zeigt eine Haltung:\n\n"
      "| Verb | Haltung | Modus |\n|---|---|---|\n| **afirmar, sostener, señalar** | behauptet, vertritt | Indikativ |\n"
      "| **admitir, reconocer** | gibt zu | Indikativ |\n| **matizar** | schränkt ein | Indikativ |\n| **postular** | nimmt an | Indikativ |\n"
      "| **negar** | bestreitet | Subjuntivo: *niega que **sea** así* |\n| **dudar** | bezweifelt | Subjuntivo |\n"
      "| **refutar, rebatir** | widerlegt | + Nomen: *refuta la tesis de …* |\n| **sugerir, proponer** (Vorschlag) | schlägt vor | Subjuntivo: *propone que se **revise*** |\n\n"
      "Weitere Formeln: *a juicio de, según, en palabras de, de acuerdo con, para X*.\n\n"
      "Wichtig: *sugerir* als »andeuten« → Indikativ (*sugiere que **hay** un error*), als »vorschlagen« → Subjuntivo (*sugiere que **revisemos***).",
      [("La autora sostiene que la lengua refleja la sociedad.", "Die Autorin vertritt die These, dass die Sprache die Gesellschaft widerspiegelt."),
       ("El ministro negó que hubiera recortes.", "Der Minister bestritt, dass es Kürzungen gebe."),
       ("A juicio de los expertos, el riesgo es bajo.", "Nach Ansicht der Experten ist das Risiko gering."),
       ("Propone que se cree una comisión.", "Er schlägt vor, eine Kommission zu bilden.")],
      [L("El autor ___ que la crisis era evitable. (vertritt)", ["sostiene", "afirma"], "Behauptung, Indikativ.", de="Der Autor vertritt die These, dass die Krise vermeidbar war."),
       L("La empresa niega que ___ (haber) problemas.", "haya", "negar que → Subjuntivo.", de="Das Unternehmen bestreitet, dass es Probleme gibt."),
       L("Reconoce que ___ (cometer, él) un error. (Perfekt)", "ha cometido", "reconocer → Indikativ.", de="Er gibt zu, einen Fehler gemacht zu haben."),
       L("Sugiere que ___ (nosotros, revisar) los datos. (Vorschlag)", "revisemos", "Vorschlag → Subjuntivo.", de="Er schlägt vor, dass wir die Daten überprüfen."),
       L("A ___ de muchos, la ley es injusta.", "juicio", "a juicio de.", de="Nach Ansicht vieler ist das Gesetz ungerecht."),
       A("»El estudio sugiere que hay un error« – sugerir heißt hier …", ["andeuten", "vorschlagen"], 0, "Indikativ → andeuten."),
       A("Welches Verb zeigt, dass jemand eine These widerlegt?", ["refutar", "matizar"], 0, "refutar."),
       B("Der Experte bezweifelt, dass das funktioniert.", ["El", "experto", "duda", "que", "funcione."], "dudar + Subjuntivo.")],
      typische_fehler=["*Niega que es verdad* – richtig: **niega que sea verdad**."],
      denkfrage=("»Matiza que no todos los casos son iguales« – was tut der Autor?", ["Er schränkt eine Aussage ein.", "Er widerlegt alles."], 0)),

    G("g27", "Bezüge im Text: dicho, el citado, este último, respectivamente", "Wiederholungen vermeiden, Klarheit behalten.",
      "Lange Texte verweisen ständig zurück. Das Spanische hat dafür feste Mittel:\n\n"
      "- **dicho / dicha** (vor dem Nomen, ohne Artikel): *Dicho informe se publicó ayer.* – Der genannte Bericht …\n"
      "- **el citado / el mencionado / el referido**: *El citado autor vivió en Cuba.*\n"
      "- **este último / aquel**: *Hablé con Ana y Luis; este último* (= Luis) *no sabía nada.* – Bei zwei Personen: *este* = der zuletzt genannte, *aquel* = der zuerst genannte.\n"
      "- **respectivamente**: *Ana y Luis tienen 20 y 25 años, respectivamente.*\n"
      "- **el susodicho**: besagter (Amtssprache oder scherzhaft).\n- **ambos / sendos**: *ambos países* (beide), *sendos regalos* (je ein Geschenk).\n\n"
      "Stil: *dicho* steht ohne Artikel: ~~*el dicho informe*~~.",
      [("Dicha ley entrará en vigor en enero.", "Das genannte Gesetz tritt im Januar in Kraft."),
       ("Invitamos a Pedro y a Marta; esta última no pudo venir.", "Wir luden Pedro und Marta ein; Letztere konnte nicht kommen."),
       ("Los hermanos ganaron el primer y el segundo premio, respectivamente.", "Die Geschwister gewannen den ersten bzw. den zweiten Preis."),
       ("Ambos autores coinciden en este punto.", "Beide Autoren stimmen in diesem Punkt überein.")],
      [L("___ informe se publicó la semana pasada.", "Dicho", "ohne Artikel.", de="Der genannte Bericht wurde letzte Woche veröffentlicht."),
       L("Hablé con el director y la secretaria; esta ___ me ayudó.", "última", "die zuletzt Genannte.", de="Ich sprach mit dem Direktor und der Sekretärin; Letztere half mir."),
       L("Juan y Ana nacieron en 1990 y 1995, ___.", "respectivamente", "bzw.", de="Juan und Ana wurden 1990 bzw. 1995 geboren."),
       L("___ partidos firmaron el acuerdo.", "Ambos", "beide.", de="Beide Parteien unterzeichneten das Abkommen."),
       L("La ___ ley prohíbe fumar en bares. (genannt)", ["citada", "mencionada", "referida"], "mit Artikel.", de="Das genannte Gesetz verbietet das Rauchen in Bars."),
       A("Welche Form ist richtig?", ["el dicho artículo", "dicho artículo"], 1, "dicho ohne Artikel."),
       A("»Luis y Ana llegaron; aquel venía cansado.« – Wer ist müde?", ["Luis", "Ana"], 0, "aquel = zuerst genannt."),
       B("Beide Länder unterzeichneten den Vertrag.", ["Ambos", "países", "firmaron", "el", "tratado."], "ambos.")],
      typische_fehler=["*el dicho informe* – richtig: **dicho informe** oder **el citado informe**."],
      denkfrage=("»Los niños recibieron sendos regalos.« Wie viele Geschenke?", ["eins pro Kind", "viele für alle zusammen"], 0)),

    G("g28", "Lehnwörter: Genus, Mehrzahl und spanische Alternativen", "el email, los clubes, los mítines.",
      "Das Spanische nimmt viele Wörter aus dem Englischen auf. Dabei stellen sich drei Fragen:\n\n"
      "**1. Genus:** meist männlich (*el email, el software, el selfi*), außer das spanische Wort ist weiblich: *la app* (la aplicación), *la web* (la página web).\n"
      "**2. Mehrzahl:** Endet das Wort auf Konsonant, nimmt es oft **-es**, wenn es eingebürgert ist: *el club – los clubes, el estándar – los estándares, el mitin – los mítines*. Sonst **-s**: *los emails, los récords, los chats*.\n"
      "**3. Alternativen:** Die Akademien empfehlen spanische Wörter, wo es sie gibt: *correo electrónico* (email), *descargar* (bajar), *aparcar/estacionar* (parkear, umgangssprachlich).\n\n"
      "Schreibung: Nicht angepasste Fremdwörter schreibt man kursiv (*software*); angepasste normal mit spanischer Schreibung: *fútbol, béisbol, líder, estrés, mitin, selfi*.\n\n"
      "Ältere Lehnwörter aus indigenen Sprachen: *huracán, canoa, hamaca* (Taíno), *chocolate, tomate, aguacate* (Nahuatl).",
      [("Te mando un correo electrónico con los detalles.", "Ich schicke dir eine E-Mail mit den Details."),
       ("Hubo varios mítines durante la campaña.", "Es gab mehrere Kundgebungen während des Wahlkampfs."),
       ("Descarga la app del banco.", "Lade die App der Bank herunter."),
       ("«Huracán» es una palabra de origen taíno.", "»Huracán« ist ein Wort aus dem Taíno.")],
      [L("En la ciudad hay muchos ___ (club, Mehrzahl) de béisbol.", "clubes", "eingebürgert → -es.", de="In der Stadt gibt es viele Baseballvereine."),
       L("Batió dos ___ (récord, Mehrzahl) mundiales.", "récords", "-s.", de="Er brach zwei Weltrekorde."),
       L("Descárgate ___ app del museo.", "la", "la aplicación → la app.", de="Lade dir die App des Museums herunter."),
       L("Durante la campaña hubo muchos ___ (mitin, Mehrzahl).", "mítines", "Mehrzahl mit Akzent.", de="Während des Wahlkampfs gab es viele Kundgebungen."),
       L("Los dos productos cumplen los ___ (estándar, Mehrzahl) europeos.", "estándares", "-es.", de="Beide Produkte erfüllen die europäischen Standards."),
       A("Woher kommt »hamaca«?", ["aus dem Taíno", "aus dem Englischen"], 0, "indigenes Lehnwort."),
       A("Welche Form empfehlen die Akademien?", ["correo electrónico", "mail"], 0, "spanische Alternative."),
       U("Schick mir eine E-Mail.", ["Mándame un correo.", "Envíame un correo electrónico.", "Mándame un email."], "alle verbreitet.")],
      typische_fehler=["*los clubs* (verbreitet, aber die Akademien empfehlen) **los clubes**.", "*la email* – **el email / el correo**."],
      denkfrage=("Warum heißt es »la app«, aber »el email«?", ["la aplicación ist weiblich", "Zufall"], 0)),

    G("g29", "Normen und Wandel: Rechtschreibreform, Berufsbezeichnungen, inklusive Sprache", "Wie sich Spanisch verändert – und was du davon brauchst.",
      "Spanisch wird von 23 Sprachakademien (zusammen **ASALE**, mit der RAE) gemeinsam beschrieben. Einige Änderungen der letzten Jahre:\n\n"
      "**1. Rechtschreibung (Ortografía 2010):** *guion, truhan* ohne Akzent; *solo* und *este, ese* normalerweise ohne Akzent; *ex* wird zusammengeschrieben (*exmarido*).\n"
      "**2. Berufsbezeichnungen:** Weibliche Formen sind Standard: *la presidenta, la jueza, la médica, la ministra, la abogada*. Wörter auf *-ista* und *-nte* oft gleich: *la periodista, la agente* (aber *la presidenta*, *la clienta*).\n"
      "**3. Inklusive Sprache (umstritten):** Doppelnennung (*todos y todas*, *ciudadanos y ciudadanas*), Sammelwörter (*el profesorado, la ciudadanía*). Formen wie *todes, tod@s, todxs* sieht man in Aktivismus und sozialen Medien; die Akademien lehnen sie ab, das generische Maskulinum gilt dort als inklusiv.\n\n"
      "Für dich: Sammelwörter (*la ciudadanía*) sind elegant und unumstritten. Die anderen Formen solltest du erkennen.",
      [("La presidenta inauguró el congreso.", "Die Präsidentin eröffnete den Kongress."),
       ("Queridos amigos y amigas:", "Liebe Freundinnen und Freunde,"),
       ("El profesorado apoya la reforma.", "Die Lehrerschaft unterstützt die Reform."),
       ("Solo quería saludarte.", "Ich wollte dich nur grüßen. (ohne Akzent)")],
      [L("La ___ (Richterin) dictó sentencia.", "jueza", "weibliche Form.", de="Die Richterin verkündete das Urteil."),
       L("La ___ (Präsidentin) habló en la ONU.", "presidenta", "weibliche Form.", de="Die Präsidentin sprach vor der UNO."),
       L("La ___ (Bürgerschaft) votó en masa.", "ciudadanía", "Sammelwort.", de="Die Bürgerschaft wählte zahlreich."),
       L("El ___ (Lehrerschaft) está en huelga.", "profesorado", "Sammelwort.", de="Die Lehrerschaft streikt."),
       A("Wie schreibt man seit 2010 »guion«?", ["guion", "guión"], 0, "ohne Akzent."),
       A("»Todes« ist …", ["eine umstrittene inklusive Form", "Standardspanisch"], 0, "nur erkennen."),
       A("Welche Form ist Standard?", ["la médica", "la médico"], 0, "beide kommen vor, la médica ist anerkannt."),
       U("Die Ministerin kam zu spät.", ["La ministra llegó tarde."], "weibliche Form.")],
      typische_fehler=["*sólo* mit Akzent ist nicht falsch, aber seit 2010 nicht mehr empfohlen."],
      denkfrage=("Welche inklusive Lösung ist unumstritten?", ["Sammelwörter wie la ciudadanía", "todes"], 0)),

    G("g30", "Dasselbe in drei Registern", "Umgangssprachlich, neutral, gehoben – bewusst wechseln.",
      "Auf C2 beherrschst du nicht nur eine Stilebene, sondern wechselst bewusst. Ein Gedanke, drei Fassungen:\n\n"
      "| umgangssprachlich | neutral | gehoben |\n|---|---|---|\n| *Estoy súper cansado.* | *Estoy muy cansado.* | *Me encuentro sumamente fatigado.* |\n"
      "| *No me da la gana.* | *No quiero.* | *No es mi intención.* |\n| *Esto es un lío.* | *Esto es complicado.* | *Se trata de una cuestión compleja.* |\n"
      "| *¿Qué onda? / ¿Qué lo que?* (regional) | *¿Qué tal?* | *¿Cómo se encuentra usted?* |\n| *Me botaron del trabajo.* | *Me despidieron.* | *Fui desvinculado de la empresa.* |\n\n"
      "Merkmale des gehobenen Registers: Nominalstil, Passiv/se, lange Sätze, gehobene Konnektoren, kein *súper* oder *bien* als Verstärker.\n"
      "Merkmale des umgangssprachlichen: Kurzsätze, Verstärker (*súper, re-, bien*), Gesprächswörter (*o sea, pues*), regionale Wörter.\n\n"
      "Ziel: Für jede Situation das passende Register wählen – mit Freunden locker, bei Behörden gehoben, in Mails neutral.",
      [("Me encuentro sumamente agradecido por su invitación.", "Ich bin Ihnen für Ihre Einladung außerordentlich dankbar."),
       ("¡Gracias mil por invitarme!", "Tausend Dank für die Einladung! (locker)"),
       ("Se trata de un asunto de suma importancia.", "Es handelt sich um eine Angelegenheit von größter Wichtigkeit."),
       ("Esto es un lío.", "Das ist ein Durcheinander. (locker)")],
      [A("Welche Form passt in einen Brief an eine Behörde?", ["Esto es un lío.", "Se trata de una cuestión compleja."], 1, "gehoben."),
       A("»Me botaron del trabajo« ist …", ["umgangssprachlich", "gehoben"], 0, "botar = rauswerfen (umgangssprachlich)."),
       L("Me encuentro ___ cansado. (gehoben: äußerst)", "sumamente", "gehobener Verstärker.", de="Ich bin äußerst müde."),
       L("Se ___ de un asunto delicado. (gehoben)", "trata", "se trata de.", de="Es handelt sich um eine heikle Angelegenheit."),
       L("No es mi ___ molestarle. (gehoben)", "intención", "statt »no quiero«.", de="Es ist nicht meine Absicht, Sie zu stören."),
       A("Welches Wort ist ein umgangssprachlicher Verstärker?", ["súper", "sumamente"], 0, "súper."),
       U("Ich wurde entlassen. (neutral)", ["Me despidieron.", "Me han despedido."], "neutral."),
       B("Es handelt sich um eine Frage von größter Bedeutung.", ["Se", "trata", "de", "una", "cuestión", "de", "suma", "importancia."], "gehoben.")],
      typische_fehler=["Registermix: *Estimado señor: Le escribo porque estoy súper enfadado.* – im Brief: **sumamente molesto**."],
      denkfrage=("Was macht Sprache gehoben?", ["Nominalstil, se-Formen, gehobene Konnektoren", "möglichst viele Fremdwörter"], 0)),
]
