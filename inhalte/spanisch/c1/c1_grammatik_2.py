# C1 Grammatik, Themen 16 bis 30 (Kapitel 6 bis 10).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g16", "Gefühl im Pronomen: no me llores, se me fue la mano", "Der Dativ der Anteilnahme und feste Wendungen mit se.",
      "Spanisch packt Gefühl und Beteiligung oft in ein kleines Pronomen:\n\n"
      "**Dativ der Anteilnahme (dativo ético):** Die sprechende Person zeigt, dass es sie emotional betrifft.\n- *¡No **me** llores!* – Wein mir doch nicht!\n- *El niño no **me** come nada.* – Das Kind isst mir nichts.\n- *Cuída**me** a mi hija.* – Pass mir gut auf meine Tochter auf.\n\n"
      "Sehr umgangssprachlich und warm, typisch für Eltern und Großeltern. Du musst es verstehen, selbst benutzt du es sparsam.\n\n"
      "**Feste Wendungen mit se + Dativ (ungewollt):**\n- *irse la mano* – es übertreiben: *Se me fue la mano con el picante.*\n- *irse el santo al cielo* – den Faden verlieren\n- *pasarse algo* – etwas vergessen / vorbeigehen: *Se me pasó llamarte.*\n- *hacerse tarde* – spät werden: *Se nos hizo tarde.*\n- *antojarse* – Lust bekommen: *Se me antojó un helado.*",
      [("¡No me llores, mi amor!", "Wein mir doch nicht, Schatz!"), ("Se me fue la mano con el ajo.", "Ich habe es mit dem Knoblauch übertrieben."),
       ("Se me pasó tu cumpleaños.", "Ich habe deinen Geburtstag verschwitzt."), ("Se nos hizo tarde hablando.", "Beim Reden ist es spät geworden.")],
      [L("Se me fue la ___ con la sal.", "mano", "irse la mano.", de="Ich habe es mit dem Salz übertrieben."),
       L("Perdón, se me fue el santo al ___.", "cielo", "irse el santo al cielo.", de="Entschuldigung, ich habe den Faden verloren."),
       L("Se nos ___ (hacer) tarde.", "hizo", "hacerse tarde.", de="Es ist spät für uns geworden."),
       L("Se me ___ (antojar) un mango.", "antojó", "antojarse.", de="Ich bekam Lust auf eine Mango."),
       L("¡No ___ llores! (mir zuliebe)", "me", "Dativ der Anteilnahme.", de="Wein mir doch nicht!"),
       A("»El niño no me come.« bedeutet …", ["Das Kind isst (mir) nichts.", "Das Kind isst mich nicht."], 0, "Anteilnahme der Mutter."),
       U("Ich habe vergessen, dich anzurufen.", ["Se me pasó llamarte.", "Se me olvidó llamarte."], "pasarse / olvidarse."),
       B("Ich habe es mit dem Zucker übertrieben.", ["Se", "me", "fue", "la", "mano", "con", "el", "azúcar."], "irse la mano.")],
      typische_fehler=["Den Dativ der Anteilnahme wörtlich übersetzen – er hat keine eigene Bedeutung, nur Gefühl."]),

    G("g17", "Wie man etwas wird: convertirse en, llegar a ser, acabar + Gerundio", "Veränderungen genauer benennen.",
      "Auf B1 hast du *ponerse, volverse, hacerse, quedarse* gelernt. Für C1 kommen dazu:\n\n"
      "| Verb | Bedeutung | Beispiel |\n|---|---|---|\n| **convertirse en** + Nomen | sich verwandeln, zu etwas werden (radikal) | *El pueblo se convirtió en una ciudad.* |\n"
      "| **llegar a ser** | es bis zu … bringen (nach langem Weg) | *Llegó a ser presidenta.* |\n| **acabar / terminar** + Gerundio | am Ende … (oft ungeplant) | *Acabó viviendo en Madrid.* |\n"
      "| **acabar / terminar de** + Nomen | als … enden | *Terminó de camarero.* |\n| **transformarse en** | sich umwandeln | |\n| **pasar a ser** | (sachlich) werden | *Pasó a ser director.* |\n\n"
      "Übersicht aller »werden«:\n- Gefühl, kurz: *ponerse* (nervioso)\n- Charakter: *volverse* (desconfiado)\n- eigene Anstrengung: *hacerse* (médico, rico)\n- Ergebnis/Verlust: *quedarse* (ciego, sin trabajo)\n- Verwandlung: *convertirse en*\n- langer Weg: *llegar a ser*",
      [("El antiguo convento se convirtió en hotel.", "Das alte Kloster wurde zum Hotel."), ("Llegó a ser una escritora famosa.", "Sie brachte es zu einer berühmten Schriftstellerin."),
       ("Vino por un mes y acabó quedándose diez años.", "Er kam für einen Monat und blieb am Ende zehn Jahre."), ("Con los años se volvió más tranquilo.", "Mit den Jahren wurde er ruhiger.")],
      [L("La casa se ___ en un museo. (verwandelte)", "convirtió", "convertirse en.", de="Das Haus wurde zum Museum."),
       L("Llegó ___ ser ministro.", "a", "llegar a ser.", de="Er brachte es bis zum Minister."),
       L("Acabó ___ (trabajar) en un hotel.", "trabajando", "acabar + Gerundio.", de="Am Ende arbeitete er in einem Hotel."),
       L("Se ___ nervioso antes del examen. (wurde)", "puso", "kurzer Zustand → ponerse.", de="Er wurde vor der Prüfung nervös."),
       L("Después del accidente se ___ ciego.", "quedó", "Verlust → quedarse.", de="Nach dem Unfall erblindete er."),
       A("»Sie ist Anwältin geworden.« (durch Studium)", ["Se hizo abogada.", "Se puso abogada."], 0, "eigene Anstrengung → hacerse."),
       U("Am Ende haben wir zu Hause gegessen.", ["Acabamos comiendo en casa.", "Terminamos comiendo en casa."], "acabar + Gerundio."),
       B("Die Stadt wurde zu einem Touristenziel.", ["La", "ciudad", "se", "convirtió", "en", "un", "destino", "turístico."], "convertirse en.")],
      typische_fehler=["*Se convirtió médico* – mit Präposition: **se convirtió en**; für Berufe besser **se hizo médico**."]),

    G("g18", "Abschwächen und Ironie", "No está mal, medio raro, un poquito – wie man Kritik verpackt.",
      "Direkte Kritik wirkt in Lateinamerika schnell hart. Man **schwächt ab** und spielt mit Ironie:\n\n"
      "**Abschwächen:**\n- Verneinung des Gegenteils (Litotes): *No está mal.* = Es ist gut. *No es muy simpático.* = Er ist unsympathisch.\n- Diminutiv: *un poquito caro, un problemita*\n- *medio* + Adjektiv: *Es medio raro.*\n- Konditional und Fragen: *¿No sería mejor …?* *¿Y si lo hacemos así?*\n- *como que*: *Como que no me convence.* – Irgendwie überzeugt es mich nicht.\n\n"
      "**Ironie erkennen:** Übertriebenes Lob in unpassender Lage, gedehnter Tonfall: *¡Qué puntual!* zu jemandem, der eine Stunde zu spät kommt.\n\n"
      "**Indirekte Kritik (indirectas):** *Algunos llegan cuando quieren…* – gemeint ist eine bestimmte Person.\n\n"
      "Tipp: Wer Kritik ohne Umschweife hören will, sagt: *Dímelo sin rodeos.*",
      [("La comida no está nada mal.", "Das Essen ist gar nicht schlecht."), ("Es medio caro, ¿no te parece?", "Es ist irgendwie teuer, findest du nicht?"),
       ("¿No sería mejor salir más temprano?", "Wäre es nicht besser, früher loszufahren?"), ("¡Qué puntual eres! (ironisch)", "Wie pünktlich du bist!")],
      [L("No está ___ mal. (gar nicht)", "nada", "no está nada mal = gut.", de="Es ist gar nicht schlecht."),
       L("¿No ___ (ser) mejor esperar?", "sería", "Konditional zum Abschwächen.", de="Wäre es nicht besser zu warten?"),
       L("Es ___ raro, ¿no? (irgendwie)", "medio", "medio + Adjektiv.", de="Das ist irgendwie seltsam, oder?"),
       L("Como ___ no me convence. (irgendwie)", "que", "como que.", de="Irgendwie überzeugt es mich nicht."),
       L("Te lo digo sin ___.", "rodeos", "sin rodeos.", de="Ich sage es dir ohne Umschweife."),
       A("»No es muy listo.« bedeutet meist …", ["Er ist nicht klug.", "Er ist sehr klug."], 0, "Litotes."),
       A("Jemand kommt eine Stunde zu spät. »¡Qué puntual!« ist …", ["ironisch", "ein Lob"], 0, "Ironie."),
       B("Wäre es nicht besser, ein Taxi zu nehmen?", ["¿No", "sería", "mejor", "tomar", "un", "taxi?"], "Konditional.")],
      typische_fehler=["Kritik wie im Deutschen direkt formulieren – auf Spanisch wirkt *Esto está mal* schnell verletzend. Besser: *Esto se podría mejorar.*"]),

    G("g19", "Literarische Zeiten erkennen", "pretérito anterior, historisches Präsens, -se-Formen.",
      "In Romanen und älteren Texten triffst du Formen, die im Alltag selten sind. Du musst sie **verstehen**, nicht aktiv benutzen:\n\n"
      "**pretérito anterior**: *hubo* + Partizip – nach *apenas, cuando, en cuanto, una vez que*, für eine Handlung direkt davor:\n- *Apenas **hubo terminado**, se marchó.* – Kaum hatte er geendet, ging er.\n- Heute sagt man: *Apenas terminó, se fue.*\n\n"
      "**Historisches Präsens**: lebendige Erzählung von Vergangenem: *En 1844, Duarte **proclama** la independencia.*\n\n"
      "**-se-Formen des Subjuntivo**: *hablase, tuviese, fuese* = *hablara, tuviera, fuera*. Häufig in Spanien und in der Literatur.\n\n"
      "**Konditional mit -ra**: In der Literatur steht *hubiera* oder sogar *quisiera, debiera* für den Konditional: *Debiera usted saberlo.* = *Debería usted saberlo.*\n\n"
      "**futuro de subjuntivo** (*fuere, hubiere*): nur in Gesetzen und Sprichwörtern: *Adonde fueres, haz lo que vieres.* – Wo du hingehst, tu, was du siehst.",
      [("Apenas hubo salido el sol, partieron.", "Kaum war die Sonne aufgegangen, brachen sie auf."), ("Si tuviese tiempo, lo haría.", "Hätte ich Zeit, würde ich es tun."),
       ("En 1492 llega Colón a la isla.", "1492 kommt Kolumbus auf die Insel."), ("Adonde fueres, haz lo que vieres.", "Andere Länder, andere Sitten.")],
      [L("hablase = ___ (gleiche Bedeutung, -ra-Form)", "hablara", "-se = -ra.", de="dass er spräche"),
       L("tuviese = ___", "tuviera", "-se = -ra.", de="dass er hätte"),
       L("Apenas hubo ___ (terminar), se fue.", "terminado", "hubo + Partizip.", de="Kaum hatte er geendet, ging er."),
       L("Apenas hubo terminado = Apenas ___ (terminar), se fue. (heute)", "terminó", "heute indefinido.", de="Kaum war er fertig, ging er."),
       A("»Adonde fueres, haz lo que vieres« bedeutet …", ["Andere Länder, andere Sitten.", "Wer zuletzt lacht, lacht am besten."], 0, "Sprichwort."),
       A("»En 1844 Duarte proclama la independencia.« Welche Zeit?", ["historisches Präsens", "Futur"], 0, "Präsens für Vergangenes."),
       A("»Debiera usted saberlo« entspricht …", ["Debería usted saberlo.", "Debe usted saberlo ayer."], 0, "-ra als Konditional."),
       B("Hätte er Zeit, würde er kommen.", ["Si", "tuviese", "tiempo,", "vendría."], "-se-Form.")],
      typische_fehler=["*hubo terminado* im Gespräch verwenden – klingt altmodisch. Im Alltag: **terminó** oder **había terminado**."]),

    G("g20", "Wortstellung und Hervorhebung", "El libro lo compré yo – Thema nach vorn, Neues nach hinten.",
      "Die spanische Wortstellung ist freier als die deutsche. Grundregel: **Bekanntes vorne, Neues und Wichtiges hinten.**\n\n"
      "**Objekt nach vorn + Pronomen (Topikalisierung):** Wird ein direktes Objekt an den Anfang gestellt, muss es mit einem Pronomen wiederholt werden:\n"
      "- ***El libro lo** compré yo.* – Das Buch habe ICH gekauft.\n- ***A Carmen la** vi ayer.* – Carmen habe ich gestern gesehen.\n- ***Las llaves** no **las** encuentro.*\n\n"
      "**Subjekt nach hinten:** betont das Subjekt oder stellt es als neu vor: *Llegó **el tren**. Lo hizo **mi hermano**.*\n\n"
      "**Inversion in der Literatur:** Adjektiv vor dem Nomen wirkt poetisch oder wertend: *la **blanca** arena, un **triste** final*. Manche Adjektive ändern dabei die Bedeutung:\n"
      "- *un hombre **pobre*** (arm) – *un **pobre** hombre* (bedauernswert)\n- *un amigo **viejo*** (alt) – *un **viejo** amigo* (langjährig)\n- *una casa **grande*** (groß) – *una **gran** casa* (großartig)",
      [("La cena la preparo yo.", "Das Abendessen mache ICH."), ("A tu hermano lo conocí en la playa.", "Deinen Bruder habe ich am Strand kennengelernt."),
       ("Es un viejo amigo de la familia.", "Er ist ein langjähriger Freund der Familie."), ("¡Pobre hombre! Lo perdió todo.", "Der Arme! Er hat alles verloren.")],
      [L("El café ___ preparo yo.", "lo", "Objekt vorn → Pronomen.", de="Den Kaffee mache ICH."),
       L("A Ana ___ vi ayer.", "la", "a Ana → la.", de="Ana habe ich gestern gesehen."),
       L("Las fotos no ___ encuentro.", "las", "las fotos → las.", de="Die Fotos finde ich nicht."),
       L("Es un ___ amigo: nos conocemos desde niños.", "viejo", "langjährig → viejo vor dem Nomen.", de="Er ist ein alter Freund: Wir kennen uns seit Kindertagen."),
       L("Es una ___ ciudad. (großartig)", "gran", "gran vor dem Nomen.", de="Es ist eine großartige Stadt."),
       A("»un hombre pobre« heißt …", ["ein armer (mittelloser) Mann", "ein bedauernswerter Mann"], 0, "nach dem Nomen: wörtlich."),
       A("Was ist richtig?", ["La carta la escribí yo.", "La carta escribí yo."], 0, "Pronomen ist Pflicht."),
       B("Die Rechnung bezahle ich.", ["La", "cuenta", "la", "pago", "yo."], "Topikalisierung.")],
      typische_fehler=["*El libro compré yo* – das vorangestellte Objekt braucht das Pronomen: **El libro lo compré yo**."]),

    G("g21", "Gehobene Relativsätze: el cual, quien, cuanto", "Präzise verbinden in Texten.",
      "Für anspruchsvolle Texte gibt es neben *que* weitere Relativwörter:\n\n"
      "| | Gebrauch | Beispiel |\n|---|---|---|\n| **el cual / la cual / los cuales** | nach längeren Präpositionen, bei Mehrdeutigkeit, schriftlich | *La casa, **en la cual** nació, …* / *según el cual, debajo del cual* |\n"
      "| **quien / quienes** | Personen, nach Präposition oder in Einschüben | *La autora, **a quien** admiro, …* |\n| **quien** (ohne Bezugswort) | wer | ***Quien** busca, encuentra.* |\n"
      "| **cuanto / cuanta / cuantos** | alles, was | *Le dio **cuanto** tenía.* |\n| **lo cual** | bezieht sich auf den ganzen Satz | *Llegó tarde, **lo cual** me molestó.* |\n| **cuyo / cuya** | dessen / deren | *el autor **cuyas** novelas …* |\n\n"
      "*el cual* klärt Mehrdeutigkeit: *La madre de Luis, **la cual** vive en Santiago, …* – eindeutig die Mutter.\n\nNach kurzen Präpositionen (*en, con, de*) reicht im Alltag *el que*: *la casa en la que vivo*.",
      [("El informe, según el cual la economía crece, fue criticado.", "Der Bericht, laut dem die Wirtschaft wächst, wurde kritisiert."), ("La poeta, a quien todos admiran, vive en el exilio.", "Die Dichterin, die alle bewundern, lebt im Exil."),
       ("Le contó cuanto sabía.", "Er erzählte ihm alles, was er wusste."), ("Perdió el vuelo, lo cual le costó caro.", "Er verpasste den Flug, was ihn teuer zu stehen kam.")],
      [L("El árbol, debajo del ___ nos sentamos, era enorme.", "cual", "lange Präposition → del cual.", de="Der Baum, unter dem wir saßen, war riesig."),
       L("La profesora, a ___ conocí ayer, es muy amable.", "quien", "Person nach a → quien.", de="Die Lehrerin, die ich gestern kennengelernt habe, ist sehr nett."),
       L("___ busca, encuentra.", "Quien", "quien = wer.", de="Wer sucht, der findet."),
       L("Le dio ___ tenía. (alles, was)", "cuanto", "cuanto = alles, was.", de="Er gab ihm alles, was er hatte."),
       L("No vino, lo ___ me sorprendió.", "cual", "lo cual = was (ganzer Satz).", de="Er kam nicht, was mich überraschte."),
       L("Es un autor ___ obras conozco bien. (dessen)", "cuyas", "cuyas passt zu obras.", de="Er ist ein Autor, dessen Werke ich gut kenne."),
       A("»die Gründe, aus denen er ging«", ["las razones por las cuales se fue", "las razones por que se fue"], 0, "por las cuales."),
       B("Er kam spät, was mich ärgerte.", ["Llegó", "tarde,", "lo", "cual", "me", "molestó."], "lo cual.")],
      typische_fehler=["*el autor cuyo novelas* – cuyo passt sich an das Folgende an: **cuyas novelas**."]),

    G("g22", "Texte gliedern: en primer lugar, cabe destacar, en definitiva", "Aufbau eines Essays oder einer Stellungnahme.",
      "Ein guter argumentativer Text hat eine klare Struktur. Diese Ausdrücke helfen:\n\n"
      "**Einleiten:** *En este texto se analiza … / Cabe preguntarse si … / Hoy en día se debate …*\n\n"
      "**Ordnen:** *En primer lugar … En segundo lugar … Por último …* / *Por un lado … por otro …*\n\n"
      "**Hervorheben:** *Cabe destacar que … / Hay que subrayar que … / Es importante señalar que …*\n\n"
      "**Beispiele:** *Por ejemplo, … / Tal es el caso de … / Basta pensar en …*\n\n"
      "**Einschränken:** *Ahora bien, … / No obstante, … / Hasta cierto punto …*\n\n"
      "**Präzisieren:** *Es decir, … / Dicho de otro modo, … / En lo que respecta a …*\n\n"
      "**Schließen:** *En definitiva, … / En conclusión, … / A modo de conclusión, … / Por todo ello, …*\n\n"
      "**Ahora bien** ist ein typisches Signal für eine Wendung im Argument: *El turismo crea empleo. **Ahora bien**, ¿a qué precio?*",
      [("En primer lugar, conviene definir el problema.", "Zunächst sollte man das Problem bestimmen."), ("Cabe destacar que las cifras han mejorado.", "Hervorzuheben ist, dass sich die Zahlen verbessert haben."),
       ("Ahora bien, no todos se benefician.", "Allerdings profitieren nicht alle."), ("En definitiva, se necesita más inversión.", "Letztlich braucht es mehr Investitionen.")],
      [L("En primer ___, quiero agradecer su presencia.", "lugar", "en primer lugar.", de="Zunächst möchte ich Ihnen für Ihr Kommen danken."),
       L("Cabe ___ que la situación es grave. (hervorheben)", "destacar", "cabe destacar.", de="Hervorzuheben ist, dass die Lage ernst ist."),
       L("Ahora ___, hay que considerar los costos.", "bien", "ahora bien = allerdings.", de="Allerdings muss man die Kosten bedenken."),
       L("En ___, la propuesta es razonable. (letztlich)", "definitiva", "en definitiva.", de="Letztlich ist der Vorschlag vernünftig."),
       L("Dicho de otro ___, no hay dinero.", "modo", "dicho de otro modo.", de="Anders gesagt: Es gibt kein Geld."),
       A("Was signalisiert eine Gegenposition?", ["Ahora bien, …", "En primer lugar, …"], 0, "ahora bien."),
       A("Was passt an den Schluss?", ["En conclusión, …", "Por un lado, …"], 0, "Schlussformel."),
       B("Was die Bildung betrifft, fehlt Geld.", ["En", "lo", "que", "respecta", "a", "la", "educación,", "falta", "dinero."], "en lo que respecta a.")],
      typische_fehler=["*En primer lugar* ohne *en segundo lugar* – wer zählt, sollte weiterzählen oder mit *por último* schließen."]),

    G("g23", "Was auch immer: pase lo que pase, digan lo que digan", "Verallgemeinernde Wiederholungsformeln mit Subjuntivo.",
      "Eine typisch spanische Konstruktion wiederholt das Verb im Subjuntivo: **Verb + lo que / como / donde + Verb**.\n\n"
      "| Formel | Bedeutung |\n|---|---|\n| *pase lo que pase* | was auch passiert |\n| *sea como sea* | wie dem auch sei |\n| *digan lo que digan* | egal, was sie sagen |\n| *cueste lo que cueste* | koste es, was es wolle |\n| *venga quien venga* | egal, wer kommt |\n| *vayas donde vayas* | wohin du auch gehst |\n| *hagas lo que hagas* | was du auch tust |\n\n"
      "In der Vergangenheit mit imperfecto de subjuntivo: *Pasara lo que pasara, siempre me apoyó.*\n\n"
      "**Weitere verallgemeinernde Formen:** *quieras o no* (ob du willst oder nicht), *dondequiera que, comoquiera que, quienquiera que, cualquiera que* + Subjuntivo.",
      [("Pase lo que pase, estaré a tu lado.", "Was auch passiert, ich bin an deiner Seite."), ("Digan lo que digan, yo confío en él.", "Egal, was sie sagen, ich vertraue ihm."),
       ("Vayas donde vayas, lleva agua.", "Wohin du auch gehst, nimm Wasser mit."), ("Pasara lo que pasara, nunca se rindió.", "Was auch geschah, er gab nie auf.")],
      [L("Pase lo que ___, te ayudo.", "pase", "Verb wiederholen.", de="Was auch passiert, ich helfe dir."),
       L("Sea como ___, hay que decidir.", "sea", "sea como sea.", de="Wie dem auch sei, man muss entscheiden."),
       L("Digan lo que ___, me quedo.", "digan", "digan lo que digan.", de="Egal, was sie sagen, ich bleibe."),
       L("Hagas lo que ___, hazlo con cariño.", "hagas", "hagas lo que hagas.", de="Was du auch tust, tu es mit Liebe."),
       L("Pasara lo que ___, siempre sonreía.", "pasara", "Vergangenheit.", de="Was auch geschah, er lächelte immer."),
       A("»koste es, was es wolle«", ["cueste lo que cueste", "cuesta lo que cuesta"], 0, "Subjuntivo."),
       U("Ob du willst oder nicht, du musst kommen.", ["Quieras o no, tienes que venir.", "Quieras o no quieras, tienes que venir.", "Quieras o no, debes venir."], "quieras o no."),
       B("Wer auch kommt, er ist willkommen.", ["Venga", "quien", "venga,", "es", "bienvenido."], "venga quien venga.")],
      typische_fehler=["*pasa lo que pasa* – die Formel braucht den Subjuntivo: **pase lo que pase**."]),

    G("g24", "Verneinen mit Nachdruck: ni siquiera, en absoluto, no … sino", "Feine Abstufungen beim Neinsagen.",
      "**Verstärkte Verneinung:**\n- *ni siquiera* – nicht einmal: ***Ni siquiera** me saludó.* / *No me saludó **ni siquiera**.*\n- *en absoluto* – ganz und gar nicht (allein auch als Antwort: *—¿Te molesta? —**En absoluto**.*)\n- *de ningún modo / de ninguna manera* – auf keinen Fall\n- *ni mucho menos* – bei Weitem nicht\n- *ni por asomo* – nicht im Entferntesten\n- *para nada* – überhaupt nicht (umgangssprachlich)\n\n"
      "**Doppelte Verneinung:** Steht das Negationswort hinter dem Verb, braucht es *no* davor: *No vino **nadie**.* – aber: ***Nadie** vino.*\n\n"
      "**no … sino (que):** nicht …, sondern (Korrektur):\n- vor Nomen/Adjektiv: *No es rojo **sino** naranja.*\n- vor Verb mit neuem Satz: *No lo compró, **sino que** lo alquiló.*\n- **no solo … sino también**: nicht nur …, sondern auch\n\n**apenas** – kaum: *Apenas hay agua.* Am Satzanfang auch: sobald (*Apenas llegó, se durmió*).",
      [("Ni siquiera me dio las gracias.", "Er hat sich nicht einmal bedankt."), ("—¿Te importa? —En absoluto.", "Macht es dir etwas aus? – Überhaupt nicht."),
       ("No es un problema económico, sino político.", "Es ist kein wirtschaftliches, sondern ein politisches Problem."), ("No se quejó, sino que buscó una solución.", "Er beschwerte sich nicht, sondern suchte eine Lösung.")],
      [L("Ni ___ me llamó. (nicht einmal)", "siquiera", "ni siquiera.", de="Er hat mich nicht einmal angerufen."),
       L("No es caro, ___ barato.", "sino", "no … sino + Adjektiv.", de="Es ist nicht teuer, sondern billig."),
       L("No lo vendió, sino ___ lo regaló.", "que", "sino que + Satz.", de="Er hat es nicht verkauft, sondern verschenkt."),
       L("No solo es bonito, sino ___ práctico.", "también", "no solo … sino también.", de="Es ist nicht nur schön, sondern auch praktisch."),
       L("___ hay tiempo. (kaum)", "Apenas", "apenas = kaum.", de="Es gibt kaum Zeit."),
       A("»Macht es dir etwas aus?« – »Überhaupt nicht.«", ["En absoluto.", "Absolutamente."], 0, "En absoluto als Verneinung."),
       A("Was ist richtig?", ["No vino nadie.", "Vino nadie."], 0, "Negationswort hinter dem Verb → no davor."),
       B("Es ist bei Weitem nicht gelöst.", ["No", "está", "resuelto,", "ni", "mucho", "menos."], "ni mucho menos.")],
      typische_fehler=["*No es rojo pero naranja* – Korrektur nach Verneinung: **sino**.", "*Absolutamente* als Nein – das heißt »absolut ja«. Nein: **en absoluto**."]),

    G("g25", "Redewendungen mit Körperteilen", "tomar el pelo, meter la pata, costar un ojo de la cara.",
      "Viele spanische Redewendungen arbeiten mit dem Körper. Wörtlich übersetzt ergeben sie keinen Sinn – man lernt sie als Ganzes:\n\n"
      "| Wendung | wörtlich | Bedeutung |\n|---|---|---|\n| *tomar el pelo* | das Haar nehmen | auf den Arm nehmen |\n| *costar un ojo de la cara* | ein Auge aus dem Gesicht kosten | sehr teuer sein |\n"
      "| *no tener pelos en la lengua* | keine Haare auf der Zunge | kein Blatt vor den Mund nehmen |\n| *meter la pata* | die Pfote reinstecken | ins Fettnäpfchen treten |\n| *ser uña y carne* | Nagel und Fleisch | unzertrennlich |\n"
      "| *estar hasta las narices* | bis zur Nase stehen | die Nase voll haben |\n| *echar en cara* | ins Gesicht werfen | vorwerfen |\n| *no pegar ojo* | kein Auge kleben | kein Auge zutun |\n| *con el corazón en la mano* | mit dem Herzen in der Hand | ganz ehrlich |\n| *dar la espalda* | den Rücken geben | den Rücken kehren |\n\n"
      "Manche entsprechen fast dem Deutschen (*no pegar ojo, dar la espalda*), andere ganz anders. Achte auf das Verb: Es wird konjugiert, der Rest bleibt fest: *Me **tomaste** el pelo.*",
      [("¿Me estás tomando el pelo?", "Nimmst du mich auf den Arm?"), ("Metí la pata con mi suegra.", "Ich bin bei meiner Schwiegermutter ins Fettnäpfchen getreten."),
       ("El vestido me costó un ojo de la cara.", "Das Kleid hat mich ein Vermögen gekostet."), ("Ella no tiene pelos en la lengua.", "Sie nimmt kein Blatt vor den Mund.")],
      [L("¡No me tomes el ___!", "pelo", "tomar el pelo.", de="Nimm mich nicht auf den Arm!"),
       L("Ayer metí la ___.", "pata", "meter la pata.", de="Gestern bin ich ins Fettnäpfchen getreten."),
       L("Cuesta un ___ de la cara.", "ojo", "un ojo de la cara.", de="Es kostet ein Vermögen."),
       L("Estoy hasta las ___ del tráfico.", "narices", "estar hasta las narices.", de="Ich habe die Nase voll vom Verkehr."),
       L("No pegué ___ en toda la noche.", "ojo", "no pegar ojo.", de="Ich habe die ganze Nacht kein Auge zugetan."),
       A("»Sie sind ein Herz und eine Seele.«", ["Son uña y carne.", "Son corazón y alma."], 0, "uña y carne."),
       A("»Er nimmt kein Blatt vor den Mund.«", ["No tiene pelos en la lengua.", "No tiene hojas en la boca."], 0, "pelos en la lengua."),
       B("Er wirft mir immer meine Fehler vor.", ["Siempre", "me", "echa", "en", "cara", "mis", "errores."], "echar en cara.")],
      typische_fehler=["Deutsche Redewendungen wörtlich übersetzen (*tengo la nariz llena*) – das versteht niemand. Richtig: **estoy hasta las narices**."]),

    G("g26", "Feste Verbindungen: llevar a cabo, tener en cuenta", "Kollokationen – Verb und Nomen, die zusammengehören.",
      "Viele Nomen verlangen ein bestimmtes Verb. Diese **Kollokationen** machen dein Spanisch idiomatisch:\n\n"
      "| Spanisch | Deutsch | nicht |\n|---|---|---|\n| *tomar una decisión* | eine Entscheidung treffen | ~~hacer~~ |\n| *llevar a cabo* | durchführen | |\n| *poner en marcha* | in Gang setzen | |\n| *tener en cuenta* | berücksichtigen | |\n"
      "| *prestar atención* | Aufmerksamkeit schenken | ~~dar~~ |\n| *correr un riesgo* | ein Risiko eingehen | ~~ir~~ |\n| *hacer hincapié en* | betonen | |\n| *dar a conocer* | bekanntgeben | |\n| *poner de manifiesto* | deutlich machen | |\n| *sacar provecho* | Nutzen ziehen | |\n| *tomar medidas* | Maßnahmen ergreifen | ~~hacer~~ |\n| *dar por sentado* | als selbstverständlich ansehen | |\n| *hacer una pregunta* | eine Frage stellen | ~~poner~~ |\n| *cometer un error* | einen Fehler machen | (auch hacer) |\n\n"
      "Tipp: Lerne Nomen immer mit ihrem Verb, nicht allein.",
      [("Hay que tomar una decisión hoy.", "Wir müssen heute eine Entscheidung treffen."), ("El proyecto se llevó a cabo en dos años.", "Das Projekt wurde in zwei Jahren durchgeführt."),
       ("Ten en cuenta que llueve mucho en mayo.", "Bedenke, dass es im Mai viel regnet."), ("El informe hace hincapié en la prevención.", "Der Bericht betont die Vorbeugung.")],
      [L("Hay que ___ una decisión.", "tomar", "tomar una decisión.", de="Man muss eine Entscheidung treffen."),
       L("Llevaron a ___ el proyecto.", "cabo", "llevar a cabo.", de="Sie führten das Projekt durch."),
       L("Ten en ___ el horario.", "cuenta", "tener en cuenta.", de="Berücksichtige den Fahrplan."),
       L("___ atención, por favor.", "Presten", "prestar atención (ustedes).", de="Passen Sie bitte auf."),
       L("El gobierno ___ medidas. (ergriff)", "tomó", "tomar medidas.", de="Die Regierung ergriff Maßnahmen."),
       L("Pusieron en ___ un nuevo plan.", "marcha", "poner en marcha.", de="Sie haben einen neuen Plan in Gang gesetzt."),
       A("»ein Risiko eingehen«", ["correr un riesgo", "ir un riesgo", "hacer un riesgo"], 0, "correr."),
       B("Sie gaben die Ergebnisse bekannt.", ["Dieron", "a", "conocer", "los", "resultados."], "dar a conocer.")],
      typische_fehler=["*hacer una decisión* – auf Spanisch trifft man sie: **tomar una decisión**."]),

    G("g27", "Verstärken in der Umgangssprache", "requete-, súper, de lo más, la mar de, a más no poder.",
      "Die gesprochene Sprache verstärkt gern:\n\n"
      "| Mittel | Beispiel | Bedeutung |\n|---|---|---|\n| **-ísimo** | *buenísimo, riquísimo* | sehr (neutral) |\n| **súper** + Adj. | *súper caro* | total |\n| **re- / requete-** | *requetebién, rebueno* | super (umgangssprachlich, regional) |\n"
      "| **de lo más** + Adj. | *de lo más simpático* | äußerst |\n| **la mar de** | *la mar de bien* | sehr |\n| **un montón (de)** | *me gusta un montón* | sehr viel |\n| **a más no poder** | *comimos a más no poder* | bis zum Gehtnichtmehr |\n| **¡Qué + Adj./Nomen!** | *¡Qué calor!* | Was für … |\n| **lo + Adj. + que** | *lo bonito que es* | wie … |\n\n"
      "**Abschwächende Gegenstücke:** *un poco, algo, medio, más bien*.\n\n"
      "**Zurückweisen mit Nachdruck:** *¡Qué va!* (ach was), *¡Ni de broma!* (nicht im Traum), *¡Ni loco!* (auf keinen Fall).\n\nDiese Formen passen ins Gespräch unter Bekannten, nicht in formelle Texte.",
      [("La fiesta estuvo de lo más divertida.", "Die Party war äußerst lustig."), ("Lo pasamos la mar de bien.", "Wir hatten es richtig schön."),
       ("Me gusta un montón.", "Es gefällt mir total."), ("—¿Vienes al karaoke? —¡Ni loco!", "Kommst du zum Karaoke? – Auf keinen Fall!")],
      [L("bueno → ___ (sehr gut)", "buenísimo", "-ísimo.", de="sehr gut"),
       L("Fue una noche de lo ___ agradable.", "más", "de lo más + Adjektiv.", de="Es war ein äußerst angenehmer Abend."),
       L("Lo pasamos la ___ de bien.", "mar", "la mar de.", de="Wir hatten es sehr schön."),
       L("Tengo un ___ de trabajo.", "montón", "un montón de.", de="Ich habe jede Menge Arbeit."),
       L("—¿Estás cansado? —¡Qué ___!", "va", "¡Qué va!", de="Bist du müde? – Ach was!"),
       A("Was passt in eine formelle E-Mail?", ["muy satisfactorio", "requetebién"], 0, "Umgangssprache meiden."),
       U("Wir haben gegessen bis zum Gehtnichtmehr.", ["Comimos a más no poder."], "a más no poder."),
       B("Er ist total nett.", ["Es", "súper", "simpático."], "súper + Adjektiv.")],
      typische_fehler=["*muy buenísimo* – doppelt verstärkt. Entweder **muy bueno** oder **buenísimo**."]),

    G("g28", "Vos verstehen: der Voseo", "¿Vos sabés? – Wie man in Argentinien und Mittelamerika duzt.",
      "In Argentinien, Uruguay, Paraguay, großen Teilen Mittelamerikas und Teilen Kolumbiens sagt man statt *tú* **vos**. Du lernst es **zum Verstehen** – sprechen wirst du weiter *tú*.\n\n"
      "**Präsens:** Betonung auf der Endung, kein Stammwechsel:\n| tú | vos |\n|---|---|\n| hablas | habl**ás** |\n| comes | com**és** |\n| vives | viv**ís** |\n| quieres | quer**és** |\n| puedes | pod**és** |\n| eres | **sos** |\n| tienes | ten**és** |\n\n"
      "**Imperativ:** Infinitiv ohne -r, mit Akzent: *¡hablá!, ¡comé!, ¡vení!, ¡decime!, ¡mirá!*\n\n"
      "**Pronomen:** Subjekt und nach Präposition *vos* (*para vos, con vos*), Objekt und Reflexiv bleiben **te**: *Vos te llamás Ana.* Possessiv bleibt *tu*.\n\n"
      "In anderen Zeiten (indefinido, imperfecto, Futur) meist wie bei tú. Statt *vosotros* sagt ganz Lateinamerika *ustedes*.",
      [("¿Vos sabés dónde queda el banco?", "Weißt du, wo die Bank ist?"), ("¿De dónde sos?", "Woher kommst du?"),
       ("¡Vení, mirá esto!", "Komm, schau dir das an!"), ("¿Querés un mate?", "Willst du einen Mate?")],
      [L("vos sabés = tú ___", "sabes", "vos → tú.", de="du weißt"),
       L("vos sos = tú ___", "eres", "sos = eres.", de="du bist"),
       L("vos querés = tú ___", "quieres", "kein Stammwechsel bei vos.", de="du willst"),
       L("¡Vení! = ¡___! (tú)", "Ven", "Imperativ.", de="Komm!"),
       L("Vos ___ llamás Luis. (Reflexivpronomen)", "te", "Reflexiv bleibt te.", de="Du heißt Luis."),
       A("Wo ist der Voseo besonders verbreitet?", ["Argentinien und Uruguay", "Spanien und Mexiko-Stadt"], 0, "Río de la Plata."),
       A("»¿Tenés tiempo?« heißt …", ["Hast du Zeit?", "Habt ihr Zeit?"], 0, "vos tenés = tú tienes."),
       B("Woher kommst du? (voseo)", ["¿De", "dónde", "sos?"], "sos.")],
      typische_fehler=["*vos tienés* – vos hat keinen Stammwechsel: **vos tenés**."]),

    G("g29", "Ein Spanisch, viele Wörter: regionale Unterschiede", "carro, coche, auto – und wie man sich zurechtfindet.",
      "Das Spanische ist überall verständlich, aber der Alltagswortschatz unterscheidet sich. Dieser Kurs lehrt **lateinamerikanisches Standardspanisch**. Hier ein Überblick zum Erkennen:\n\n"
      "| Deutsch | Karibik | Mexiko | Río de la Plata | Spanien |\n|---|---|---|---|---|\n| Auto | carro | carro | auto | coche |\n| Bus | guagua | camión | colectivo | autobús |\n| Handy | celular | celular | celular | móvil |\n"
      "| Wohnung | apartamento | departamento | departamento | piso |\n| Saft | jugo | jugo | jugo | zumo |\n| toll | chévere | padre / chido | genial / bárbaro | guay |\n| Geld (umg.) | cuarto(s) | lana | plata | pasta |\n\n"
      "**Vorsicht:** Manche Wörter sind in einem Land harmlos und anderswo anstößig. *coger* heißt in Spanien »nehmen«, in vielen Ländern Lateinamerikas ist es vulgär. Sicher: *tomar* (el autobús).\n\n"
      "**Strategie:** Im Zweifel das neutralste Wort wählen (*autobús, celular, tomar*) und offen fragen: *¿Cómo se dice aquí …?*",
      [("En México el autobús se llama camión.", "In Mexiko heißt der Bus camión."), ("En Argentina dicen auto y no carro.", "In Argentinien sagt man auto und nicht carro."),
       ("¿Cómo se dice aquí «celular»?", "Wie sagt man hier »Handy«?"), ("Mejor di «tomar el autobús».", "Sag lieber »tomar el autobús«.")],
      [L("En España, el celular se llama ___.", "móvil", "Spanien: móvil.", de="In Spanien heißt das Handy móvil."),
       L("En el Caribe, el bus se llama ___.", "guagua", "Karibik: guagua.", de="In der Karibik heißt der Bus guagua."),
       L("En Argentina, el autobús es el ___.", "colectivo", "Río de la Plata: colectivo.", de="In Argentinien ist der Bus el colectivo."),
       L("¿Cómo se ___ aquí «jugo»?", "dice", "¿Cómo se dice …?", de="Wie sagt man hier »Saft«?"),
       A("Welches Verb ist überall sicher für »den Bus nehmen«?", ["tomar", "coger"], 0, "coger ist in vielen Ländern vulgär."),
       A("»¡Qué padre!« hört man vor allem in …", ["Mexiko", "Argentinien"], 0, "padre = toll (Mexiko)."),
       U("Wie sagt man hier »Avocado«?", ["¿Cómo se dice aquí «aguacate»?", "¿Cómo se dice aquí «avocado»?"], "¿Cómo se dice …?"),
       B("In Mexiko sagt man departamento.", ["En", "México", "dicen", "departamento."], "regional.")],
      typische_fehler=["*coger el autobús* in Lateinamerika – kann vulgär verstanden werden. Sicher: **tomar el autobús**."]),

    G("g30", "Präpositionen mit Feingefühl: ante, frente a, mediante, a raíz de", "Gehobene Präpositionen für Texte.",
      "Neben den Grundpräpositionen gibt es gehobene, die Texte präziser machen:\n\n"
      "| Präposition | Bedeutung | Beispiel |\n|---|---|---|\n| **ante** | vor (Person, Instanz), angesichts | *ante el juez; ante la crisis* |\n| **frente a** | gegenüber, angesichts, im Gegensatz zu | *frente al mar; frente a la crisis* |\n"
      "| **bajo** | unter (übertragen) | *bajo presión; bajo ningún concepto* |\n| **mediante** | mittels | *mediante transferencia* |\n| **tras** | nach (zeitlich), hinter | *tras la reunión* |\n| **salvo / excepto** | außer | *todos salvo él* |\n"
      "| **a raíz de** | infolge | *a raíz del huracán* |\n| **en torno a** | um … herum, bezüglich | *en torno a las diez; el debate en torno a …* |\n| **de cara a** | im Hinblick auf | *de cara al verano* |\n| **con respecto a / respecto de** | bezüglich | |\n| **a falta de** | mangels | *a falta de datos* |\n\n"
      "Unterschied **ante / delante de**: *delante de* ist räumlich (*delante de la casa*), *ante* eher übertragen oder formell (*ante la ley*).",
      [("Ante la crisis, el gobierno tomó medidas.", "Angesichts der Krise ergriff die Regierung Maßnahmen."), ("Se paga mediante transferencia bancaria.", "Man zahlt per Banküberweisung."),
       ("A raíz del huracán, muchas familias se mudaron.", "Infolge des Hurrikans zogen viele Familien um."), ("Todos aprobaron salvo uno.", "Alle bestanden außer einem.")],
      [L("Todos son iguales ___ la ley.", "ante", "ante = vor (übertragen).", de="Vor dem Gesetz sind alle gleich."),
       L("El hotel está ___ al mar.", "frente", "frente a = gegenüber.", de="Das Hotel liegt gegenüber dem Meer."),
       L("Trabaja ___ mucha presión.", "bajo", "bajo presión.", de="Er arbeitet unter großem Druck."),
       L("Se paga ___ tarjeta. (mittels)", "mediante", "mediante.", de="Man bezahlt per Karte."),
       L("A ___ del accidente, cambió la ley.", "raíz", "a raíz de = infolge.", de="Infolge des Unfalls wurde das Gesetz geändert."),
       L("De ___ a las elecciones, todos prometen.", "cara", "de cara a.", de="Im Hinblick auf die Wahlen versprechen alle etwas."),
       A("»vor dem Haus« (räumlich)", ["delante de la casa", "ante la casa"], 0, "räumlich: delante de."),
       B("Unter keinen Umständen.", ["Bajo", "ningún", "concepto."], "bajo übertragen.")],
      typische_fehler=["*ante la casa* für räumlich »vor« – im Alltag: **delante de la casa**."]),
]
