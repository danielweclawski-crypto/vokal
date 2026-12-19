# B1, Kapitel 1 bis 5: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(1, "Früher und heute", "Von der Kindheit erzählen, Früher und Heute vergleichen, eine Geschichte erzählen.",
      "Familie und Herkunft sind wichtige Gesprächsthemen. Viele Menschen in der Karibik sind auf dem Land (»el campo«) aufgewachsen und in die Städte gezogen, viele Familien haben Angehörige in den USA oder Spanien. Fragen nach der Kindheit gelten als freundliches Interesse. Wer von früher erzählt, hört oft: »¡Qué tiempos aquellos!« – Was waren das für Zeiten!",
      [Lek(1, "Als ich ein Kind war", "g01", """
            Ana | Daniel, ¿dónde vivías de niño? | Daniel, wo hast du als Kind gewohnt?
            Daniel | Vivía en un pueblo pequeño cerca de Hamburgo. | Ich wohnte in einem kleinen Dorf in der Nähe von Hamburg.
            Ana | ¿Y cómo era? | Und wie war es?
            Daniel | Era muy tranquilo. Había un lago y mucho campo. | Es war sehr ruhig. Es gab einen See und viel Land.
            Ana | ¿Qué hacías en tu tiempo libre? | Was hast du in deiner Freizeit gemacht?
            Daniel | Jugaba al fútbol con mis amigos e iba en bicicleta a todas partes. | Ich spielte mit meinen Freunden Fußball und fuhr überall mit dem Fahrrad hin.
            Ana | Yo crecí en el campo también. Mi abuela nos contaba historias cada noche. | Ich bin auch auf dem Land aufgewachsen. Meine Großmutter erzählte uns jeden Abend Geschichten.
            Daniel | ¡Qué bonito! ¿Eras una niña traviesa? | Wie schön! Warst du ein freches Mädchen?
            Ana | ¡Muchísimo! | Und wie!
            """, ["De niño vivía en un pueblo.", "Era muy tranquilo.", "Jugaba al fútbol.", "¿Qué hacías en tu tiempo libre?"],
            notiz="»e iba«: Vor Wörtern, die mit i- oder hi- anfangen, wird »y« zu »e«: padres e hijos."),
       Lek(2, "Früher war alles anders", "g02", """
            Luis | Mi abuelo dice que antes la vida era más tranquila. | Mein Großvater sagt, dass das Leben früher ruhiger war.
            Daniel | ¿Por qué? | Warum?
            Luis | En aquella época no había celulares. La gente se visitaba más. | Damals gab es keine Handys. Die Leute besuchten sich öfter.
            Daniel | En Alemania también. Mis padres escribían cartas y escuchaban la radio. | In Deutschland auch. Meine Eltern schrieben Briefe und hörten Radio.
            Luis | Hoy en día todo es más rápido. | Heutzutage ist alles schneller.
            Daniel | Sí, pero antes no podías hablar con tu familia desde otro país. | Ja, aber früher konntest du nicht aus einem anderen Land mit deiner Familie sprechen.
            Luis | Es verdad. Mi abuelo ya no escribe cartas: ¡ahora me manda audios! | Das stimmt. Mein Großvater schreibt keine Briefe mehr: Jetzt schickt er mir Sprachnachrichten!
            """, ["Antes la vida era más tranquila.", "En aquella época no había celulares.", "Hoy en día todo es más rápido.", "Ya no escribe cartas."]),
       Lek(3, "Die Nacht des Stromausfalls", "g03", """
            Carmen | ¿Qué te pasó anoche? Te llamé y no contestaste. | Was war gestern Abend los? Ich habe dich angerufen und du bist nicht rangegangen.
            Daniel | Estaba en la ducha cuando se fue la luz. | Ich war unter der Dusche, als der Strom ausfiel.
            Carmen | ¡Uy! ¿Y qué hiciste? | Oh! Und was hast du gemacht?
            Daniel | Todo estaba oscuro. No encontraba la toalla. Entonces me caí. | Alles war dunkel. Ich fand das Handtuch nicht. Dann bin ich hingefallen.
            Carmen | ¿Te hiciste daño? | Hast du dir wehgetan?
            Daniel | No, solo me asusté. Después busqué una vela y salí al balcón. | Nein, ich habe mich nur erschrocken. Dann habe ich eine Kerze gesucht und bin auf den Balkon gegangen.
            Carmen | ¿Y cómo estaba la calle? | Und wie war es auf der Straße?
            Daniel | Muy bonita. Había luna llena y los vecinos cantaban. | Sehr schön. Es war Vollmond und die Nachbarn sangen.
            """, ["Estaba en la ducha cuando se fue la luz.", "Todo estaba oscuro.", "Me asusté.", "Había luna llena."],
            notiz="»Se fue la luz« heißt wörtlich »Das Licht ist gegangen«: So sagt man Stromausfall im Alltag."),
      ],
      [L("De niño yo ___ (vivir) en el campo.", "vivía", "imperfecto -ir.", de="Als Kind wohnte ich auf dem Land."),
       L("Antes no ___ (haber) internet.", "había", "hay → había.", de="Früher gab es kein Internet."),
       L("Estaba en la playa cuando ___ (empezar) a llover.", "empezó", "Ereignis → indefinido.", de="Ich war am Strand, als es anfing zu regnen."),
       L("Mientras ___ (nosotros, dormir), sonó el teléfono.", "dormíamos", "Hintergrund → imperfecto.", de="Während wir schliefen, klingelte das Telefon."),
       A("»Wir waren fünf Geschwister.«", ["Éramos cinco hermanos.", "Fuimos cinco hermanos."], 0, "Beschreibung → imperfecto."),
       A("»Ich lernte Carmen 2019 kennen.«", ["Conocí a Carmen en 2019.", "Conocía a Carmen en 2019."], 0, "Ereignis → indefinido."),
       U("Früher schrieben wir Briefe.", ["Antes escribíamos cartas."], "Gewohnheit früher → imperfecto."),
       B("Ich wohne nicht mehr bei meinen Eltern.", ["Ya", "no", "vivo", "con", "mis", "padres."], "ya no = nicht mehr.")]),

    K(2, "Geschichten und Nachrichten", "Pannen auf der Reise erzählen, Nachrichten verstehen, über Dauer sprechen.",
      "Die großen Tageszeitungen Lateinamerikas erscheinen online, Nachrichten hört man auch im Radio, im Laden an der Ecke oder im Taxi. Bei Unwetter- oder Erdbebenwarnungen informiert der Zivilschutz (je nach Land »Defensa Civil« oder »Protección Civil«) über Radio und soziale Netzwerke. Für deine Reise wichtig: Fluggesellschaften müssen bei Annullierungen Hilfe leisten, frag am Schalter nach Hotel und Verpflegung.",
      [Lek(1, "Den Flug verpasst", "g04", """
            Luis | ¿Qué tal el viaje a Panamá? | Wie war die Reise nach Panama?
            Daniel | Un desastre. Cuando llegué al aeropuerto, el avión ya había salido. | Eine Katastrophe. Als ich am Flughafen ankam, war das Flugzeug schon weg.
            Luis | ¿Cómo? ¿No habías salido temprano? | Wie bitte? Warst du nicht früh losgefahren?
            Daniel | Sí, pero había un atasco enorme. Estuvimos dos horas parados. | Doch, aber es gab einen riesigen Stau. Wir standen zwei Stunden.
            Luis | ¿Y qué hiciste? | Und was hast du gemacht?
            Daniel | Fui al mostrador de la aerolínea. Ya había perdido la escala, así que me cambiaron el vuelo. | Ich bin zum Schalter der Fluggesellschaft gegangen. Den Anschluss hatte ich schon verpasst, also haben sie mir den Flug umgebucht.
            Luis | ¿Y el equipaje? | Und das Gepäck?
            Daniel | Lo había facturado el día antes. ¡Llegó a Panamá sin mí! | Das hatte ich am Vortag aufgegeben. Es ist ohne mich in Panama angekommen!
            """, ["El avión ya había salido.", "Había un atasco enorme.", "Ya había perdido la escala.", "Lo había facturado el día antes."]),
       Lek(2, "Was in der Zeitung steht", "g05", """
            Carmen | ¿Leíste el periódico hoy? | Hast du heute die Zeitung gelesen?
            Daniel | No. ¿Qué pasó? | Nein. Was ist passiert?
            Carmen | Se anunció el cierre de la carretera del norte por las lluvias. | Die Sperrung der Nordstraße wegen des Regens wurde bekanntgegeben.
            Daniel | ¡Qué pena! Quería ir a Samaná este fin de semana. | Wie schade! Ich wollte dieses Wochenende nach Samaná.
            Carmen | Según el artículo, un puente fue destruido por el agua. | Laut dem Artikel wurde eine Brücke vom Wasser zerstört.
            Daniel | ¿Fue construido hace poco? | Wurde sie erst vor Kurzem gebaut?
            Carmen | No, era muy antiguo. Pero el gobierno dice que se construirá uno nuevo. | Nein, sie war sehr alt. Aber die Regierung sagt, dass eine neue gebaut wird.
            Daniel | Entonces iré en barco. ¡Siempre hay otra forma! | Dann fahre ich mit dem Boot. Es gibt immer einen anderen Weg!
            """, ["¿Qué pasó?", "Según el artículo …", "El puente fue destruido.", "Se construirá uno nuevo."]),
       Lek(3, "Wie lange schon?", "g06", """
            Señora | ¿Usted no es de aquí, verdad? | Sie sind nicht von hier, oder?
            Daniel | No, soy alemán. Pero llevo tres meses en el país. | Nein, ich bin Deutscher. Aber ich bin seit drei Monaten im Land.
            Señora | ¡Habla muy bien! ¿Desde cuándo estudia español? | Sie sprechen sehr gut! Seit wann lernen Sie Spanisch?
            Daniel | Desde hace un año, más o menos. Estudio todos los días. | Seit ungefähr einem Jahr. Ich lerne jeden Tag.
            Señora | Yo viví en Nueva York desde 1990 hasta 2010. | Ich habe von 1990 bis 2010 in New York gelebt.
            Daniel | ¿Y desde cuándo vive aquí otra vez? | Und seit wann wohnen Sie wieder hier?
            Señora | Hace quince años que volví. Ya me jubilé. | Ich bin vor fünfzehn Jahren zurückgekommen. Ich bin schon in Rente.
            Daniel | Y la isla le gusta más, ¿no? | Und die Insel gefällt Ihnen besser, oder?
            Señora | ¡Claro! Aquí hace calor todo el año. | Natürlich! Hier ist es das ganze Jahr warm.
            """, ["Llevo tres meses en el país.", "¿Desde cuándo estudia español?", "Desde hace un año.", "Hace quince años que volví."]),
      ],
      [L("Cuando llegué, el avión ya ___ salido.", "había", "pluscuamperfecto.", de="Als ich ankam, war das Flugzeug schon gestartet."),
       L("El puente fue ___ (construir) en 1990.", "construido", "Passiv: ser + Partizip.", de="Die Brücke wurde 1990 gebaut."),
       L("Vivo aquí ___ hace dos años.", "desde", "desde hace + Zeitraum.", de="Ich wohne seit zwei Jahren hier."),
       L("___ (yo, llevar) media hora esperando.", "Llevo", "llevar + Zeit + -ando.", de="Ich warte seit einer halben Stunde."),
       A("»Die Sperrung wurde angekündigt.«", ["Se anunció el cierre.", "Se anunciaron el cierre."], 0, "Einzahl → anunció."),
       A("»Seit März«", ["desde marzo", "desde hace marzo"], 0, "Zeitpunkt → desde."),
       U("Ich hatte die Bordkarte schon ausgedruckt.", ["Ya había impreso la tarjeta de embarque.", "Ya había imprimido la tarjeta de embarque."], "había + Partizip (impreso)."),
       B("Laut der Zeitung regnet es morgen.", ["Según", "el", "periódico,", "mañana", "llueve."], "según = laut.")]),

    K(3, "Wünsche und Pläne", "Hoffnungen und Ziele ausdrücken, gratulieren, Wünsche an andere richten.",
      "Glückwünsche werden großzügig verteilt: zum Geburtstag, zur Hochzeit, zur bestandenen Prüfung, zum neuen Job. »¡Felicidades!« passt fast immer. Viele Gespräche enden mit einem Segenswunsch wie »Que Dios te bendiga« oder »Si Dios quiere« (so Gott will), auch bei nicht besonders religiösen Menschen. Man antwortet einfach mit »Amén« oder »Igualmente«.",
      [Lek(1, "Meine Ziele", "g07", """
            Profesora | Daniel, ¿cuál es tu meta con el español? | Daniel, was ist dein Ziel mit Spanisch?
            Daniel | Quiero hablar con fluidez. Mi sueño es vivir un año en Latinoamérica. | Ich möchte fließend sprechen. Mein Traum ist es, ein Jahr in Lateinamerika zu leben.
            Profesora | ¡Qué bien! Espero que lo logres. | Wie schön! Ich hoffe, du schaffst es.
            Daniel | Gracias. En junio tengo un examen. | Danke. Im Juni habe ich eine Prüfung.
            Profesora | Estoy segura de que vas a aprobar. Pero es importante que practiques todos los días. | Ich bin sicher, dass du bestehst. Aber es ist wichtig, dass du jeden Tag übst.
            Daniel | Lo intento. ¿Me recomienda algún libro? | Ich versuche es. Empfehlen Sie mir ein Buch?
            Profesora | Sí, te lo escribo. Y te deseo mucha suerte. | Ja, ich schreibe es dir auf. Und ich wünsche dir viel Glück.
            """, ["Mi meta es hablar con fluidez.", "Espero que lo logres.", "Es importante que practiques.", "Te deseo mucha suerte."]),
       Lek(2, "Eine Hochzeit", "g08", """
            Carmen | ¡Daniel! ¡Mi hermana se casa en diciembre! | Daniel! Meine Schwester heiratet im Dezember!
            Daniel | ¡Felicidades! ¿Dónde es la boda? | Herzlichen Glückwunsch! Wo ist die Hochzeit?
            Carmen | En la playa. Ojalá no llueva. | Am Strand. Hoffentlich regnet es nicht.
            Daniel | En diciembre casi no llueve. ¡Ojalá sea un día perfecto! | Im Dezember regnet es kaum. Hoffentlich wird es ein perfekter Tag!
            Carmen | Y hay más: ¡está embarazada! Mi madre va a ser abuela. | Und es gibt noch mehr: Sie ist schwanger! Meine Mutter wird Großmutter.
            Daniel | ¡Qué alegría! Espero que todo vaya bien. | Wie schön! Ich hoffe, dass alles gut geht.
            Carmen | Gracias. Quiero que vengas a la boda. ¿Podrás? | Danke. Ich möchte, dass du zur Hochzeit kommst. Wirst du können?
            Daniel | ¡Ojalá pueda! Haré todo lo posible. | Hoffentlich kann ich! Ich tue alles, was möglich ist.
            """, ["¡Felicidades!", "Ojalá no llueva.", "Espero que todo vaya bien.", "¡Ojalá pueda!"]),
       Lek(3, "Ratschläge vor der Reise", "g09", """
            Luis | Entonces, ¿vas a recorrer el sur? | Du willst also den Süden bereisen?
            Daniel | Sí. ¿Qué me recomiendas? | Ja. Was empfiehlst du mir?
            Luis | Te recomiendo que visites Barahona. Es preciosa y no hay muchos turistas. | Ich empfehle dir, Barahona zu besuchen. Es ist wunderschön und es gibt nicht viele Touristen.
            Daniel | ¿Algo más? | Sonst noch etwas?
            Luis | Te sugiero que alquiles un carro. Los autobuses no van a todas partes. | Ich schlage vor, dass du ein Auto mietest. Die Busse fahren nicht überall hin.
            Daniel | ¿Y dónde duermo? | Und wo schlafe ich?
            Luis | Mi tía tiene una casita allí. Insiste en que te quedes con ella. | Meine Tante hat dort ein kleines Haus. Sie besteht darauf, dass du bei ihr wohnst.
            Daniel | ¡Qué amable! Pero no quiero que se moleste. | Wie nett! Aber ich möchte nicht, dass sie sich Mühe macht.
            Luis | Al contrario, ¡quiere que le cuentes de Alemania! | Im Gegenteil, sie will, dass du ihr von Deutschland erzählst!
            """, ["¿Qué me recomiendas?", "Te recomiendo que visites …", "Te sugiero que alquiles un carro.", "No quiero que se moleste."]),
      ],
      [L("Espero que ___ (tú, aprobar) el examen.", "apruebes", "esperar que + Subjuntivo.", de="Ich hoffe, du bestehst die Prüfung."),
       L("Ojalá ___ (hacer) sol mañana.", "haga", "ojalá + Subjuntivo.", de="Hoffentlich scheint morgen die Sonne."),
       L("Quiero que ___ (tú, venir) a mi boda.", "vengas", "querer que + Subjuntivo.", de="Ich möchte, dass du zu meiner Hochzeit kommst."),
       L("Espero que todo ___ (ir) bien.", "vaya", "ir → vaya.", de="Ich hoffe, dass alles gut geht."),
       A("»Ich möchte reisen.«", ["Quiero viajar.", "Quiero que viaje."], 0, "Gleiche Person → Infinitiv."),
       A("Subjuntivo von »ser« (er/sie)?", ["sea", "es", "esté"], 0, "ser → sea."),
       U("Ich empfehle dir, ein Auto zu mieten.", ["Te recomiendo que alquiles un carro.", "Te recomiendo alquilar un carro."], "recomendar que + Subjuntivo."),
       B("Hoffentlich regnet es nicht.", ["Ojalá", "no", "llueva."], "llover → llueva.")]),

    K(4, "Gefühle und Beziehungen", "Gefühle ausdrücken, Veränderungen beschreiben, über Beziehungen sprechen.",
      "Gefühle werden in Lateinamerika offener gezeigt als in Deutschland: Man umarmt sich, sagt »te quiero« auch unter Freunden und Familie (»Ich hab dich lieb«). »Te amo« ist dagegen für die große Liebe reserviert. Kritik äußert man eher indirekt und freundlich verpackt. Wer zu direkt widerspricht, wirkt schnell unhöflich.",
      [Lek(1, "Wie fühlst du dich?", "g10", """
            Ana | Daniel, me alegro mucho de que estés aquí otra vez. | Daniel, ich freue mich sehr, dass du wieder hier bist.
            Daniel | Yo también. Siento no haber podido venir en verano. | Ich auch. Schade, dass ich im Sommer nicht kommen konnte.
            Ana | No te preocupes. ¿Cómo está tu madre? | Mach dir keine Sorgen. Wie geht es deiner Mutter?
            Daniel | Mejor, gracias. Estaba preocupado, pero ya está bien. | Besser, danke. Ich war besorgt, aber jetzt geht es ihr gut.
            Ana | Me alegra que esté mejor. ¿Y tú? Pareces cansado. | Ich freue mich, dass es ihr besser geht. Und du? Du siehst müde aus.
            Daniel | Un poco. Me molesta que en el hotel haya tanto ruido. | Ein bisschen. Es stört mich, dass im Hotel so viel Lärm ist.
            Ana | ¿Por qué no te quedas en mi casa? Me encantaría. | Warum wohnst du nicht bei mir? Ich würde mich sehr freuen.
            Daniel | ¿De verdad? ¡Me da vergüenza molestar! | Wirklich? Es ist mir unangenehm zu stören!
            Ana | ¡Qué va! Me da pena que estés solo en un hotel. | Ach was! Es tut mir leid, dass du allein im Hotel bist.
            """, ["Me alegro de que estés aquí.", "Estaba preocupado.", "Me molesta que haya tanto ruido.", "Me da vergüenza molestar."],
            notiz="»Siento no haber podido venir«: Bei derselben Person steht der Infinitiv, hier in der Vergangenheit (haber + Partizip)."),
       Lek(2, "Menschen ändern sich", "g11", """
            Luis | ¿Te acuerdas de mi primo Pedro? | Erinnerst du dich an meinen Cousin Pedro?
            Daniel | Sí, el chico tímido que se ponía rojo cuando hablaba. | Ja, der schüchterne Junge, der rot wurde, wenn er sprach.
            Luis | Pues se ha vuelto muy seguro. Se hizo abogado. | Tja, er ist sehr selbstbewusst geworden. Er ist Anwalt geworden.
            Daniel | ¡No me digas! | Was du nicht sagst!
            Luis | Y mi tío, el que trabajaba en el hotel, se quedó sin trabajo el año pasado. | Und mein Onkel, der im Hotel gearbeitet hat, ist letztes Jahr arbeitslos geworden.
            Daniel | ¡Qué mala suerte! ¿Y qué hace ahora? | So ein Pech! Und was macht er jetzt?
            Luis | Abrió un restaurante. Se puso muy nervioso al principio, pero va muy bien. | Er hat ein Restaurant aufgemacht. Am Anfang war er sehr nervös, aber es läuft sehr gut.
            Daniel | Me alegro. Hay que tener paciencia. | Das freut mich. Man muss Geduld haben.
            """, ["Se ponía rojo.", "Se ha vuelto muy seguro.", "Se hizo abogado.", "Se quedó sin trabajo."]),
       Lek(3, "Liebe und Freundschaft", "g12", """
            Carmen | ¿Sabes que Luis se ha enamorado? | Weißt du, dass Luis sich verliebt hat?
            Daniel | ¡No! ¿De quién? | Nein! In wen?
            Carmen | De una chica que conoció en la universidad. Solo piensa en ella. | In ein Mädchen, das er an der Uni kennengelernt hat. Er denkt nur an sie.
            Daniel | ¡Qué bien! ¿Y ella? | Wie schön! Und sie?
            Carmen | Depende del día. A veces discuten por tonterías. | Kommt auf den Tag an. Manchmal streiten sie über Kleinigkeiten.
            Daniel | Bueno, eso es normal. Lo importante es que confíen el uno en el otro. | Na ja, das ist normal. Wichtig ist, dass sie einander vertrauen.
            Carmen | Tienes razón. Y tú, ¿sueñas con casarte algún día? | Du hast recht. Und du, träumst du davon, eines Tages zu heiraten?
            Daniel | Ja, ja. ¡Primero me enamoré de esta isla! | Haha. Zuerst habe ich mich in diese Insel verliebt!
            """, ["¿De quién se enamoró?", "Solo piensa en ella.", "Depende del día.", "Me enamoré de esta isla."]),
      ],
      [L("Me alegro de que ___ (tú, estar) bien.", "estés", "Gefühl → Subjuntivo.", de="Ich freue mich, dass es dir gut geht."),
       L("Me molesta que ___ (haber) tanto ruido.", "haya", "haber → haya.", de="Es stört mich, dass es so laut ist."),
       L("Se ___ rojo. (ponerse, Vergangenheit)", "puso", "kurz → ponerse.", de="Er wurde rot."),
       L("Pienso mucho ___ ti.", "en", "pensar en.", de="Ich denke oft an dich."),
       A("»Er ist Arzt geworden.«", ["Se hizo médico.", "Se puso médico."], 0, "Beruf → hacerse."),
       A("»Erinnerst du dich an mich?«", ["¿Te acuerdas de mí?", "¿Te acuerdas a mí?"], 0, "acordarse de."),
       U("Es tut mir leid, dass du nicht kommen kannst.", ["Siento que no puedas venir.", "Me da pena que no puedas venir."], "Gefühl → puedas."),
       B("Ich habe mich in die Insel verliebt.", ["Me", "enamoré", "de", "la", "isla."], "enamorarse de.")]),

    K(5, "Höflich bitten und Rat geben", "Im Hotel höflich reklamieren, Ratschläge geben und annehmen, ein Auto mieten.",
      "Auf den Straßen der Karibik gilt: vorsichtig und defensiv fahren. Motorräder überholen von beiden Seiten, Schlaglöcher und Tiere auf der Fahrbahn sind häufig, nachts ist Fahren über Land wegen fehlender Beleuchtung riskant. Beim Mietwagen Schäden vor der Abfahrt fotografieren. Polizeikontrollen sind normal: Führerschein, Pass und Mietvertrag dabei haben und ruhig bleiben.",
      [Lek(1, "Höflich reklamieren", "g13", """
            Daniel | Buenas noches. Perdone la molestia. | Guten Abend. Entschuldigen Sie die Störung.
            Recepción | Buenas noches. ¿En qué le puedo ayudar? | Guten Abend. Wie kann ich Ihnen helfen?
            Daniel | ¿Podría cambiarme de habitación? Hay mucho ruido de la calle. | Könnten Sie mir ein anderes Zimmer geben? Von der Straße kommt viel Lärm.
            Recepción | Lo siento. Esta noche estamos llenos. Mañana sería posible. | Tut mir leid. Heute Nacht sind wir voll. Morgen wäre es möglich.
            Daniel | Entiendo. ¿Le importaría darme otra almohada? El colchón es muy duro. | Verstehe. Würde es Ihnen etwas ausmachen, mir noch ein Kissen zu geben? Die Matratze ist sehr hart.
            Recepción | Claro. Se la llevo enseguida. | Natürlich. Ich bringe es Ihnen sofort.
            Daniel | Y mañana me gustaría una habitación en el piso de arriba, si es posible. | Und morgen hätte ich gern ein Zimmer weiter oben, wenn möglich.
            Recepción | Por supuesto. Una con vista al mar. ¿Le parece bien? | Selbstverständlich. Eines mit Meerblick. Ist Ihnen das recht?
            Daniel | Sería perfecto. Muchas gracias. | Das wäre perfekt. Vielen Dank.
            """, ["Perdone la molestia.", "¿Podría cambiarme de habitación?", "¿Le importaría darme otra almohada?", "Sería perfecto."]),
       Lek(2, "Was würdest du tun?", "g14", """
            Daniel | Quiero ir a la montaña, pero no sé si ir solo. | Ich möchte in die Berge, aber ich weiß nicht, ob ich allein gehen soll.
            Carmen | Yo que tú, contrataría un guía. Los caminos no están bien marcados. | An deiner Stelle würde ich einen Führer nehmen. Die Wege sind nicht gut markiert.
            Daniel | ¿Y qué ropa debería llevar? | Und welche Kleidung sollte ich mitnehmen?
            Carmen | Deberías llevar una chaqueta. Arriba hace frío por la noche. | Du solltest eine Jacke mitnehmen. Oben ist es nachts kalt.
            Daniel | ¿En serio? ¿En el Caribe? | Im Ernst? In der Karibik?
            Carmen | Sí. Y te aconsejo que salgas temprano para evitar la lluvia de la tarde. | Ja. Und ich rate dir, früh loszugehen, um den Nachmittagsregen zu vermeiden.
            Daniel | Buena idea. ¿Necesito seguro de viaje? | Gute Idee. Brauche ich eine Reiseversicherung?
            Carmen | Siempre vale la pena. Más vale prevenir que curar. | Das lohnt sich immer. Vorsicht ist besser als Nachsicht.
            """, ["Yo que tú, contrataría un guía.", "¿Qué ropa debería llevar?", "Te aconsejo que salgas temprano.", "Más vale prevenir que curar."],
            notiz="»Más vale prevenir que curar« ist ein Sprichwort: wörtlich »Vorbeugen ist besser als heilen«."),
       Lek(3, "Ein Auto mieten", "g15", """
            Empleado | Aquí tiene las llaves. ¿Tiene alguna pregunta? | Hier sind die Schlüssel. Haben Sie Fragen?
            Daniel | ¿El seguro está incluido? | Ist die Versicherung inbegriffen?
            Empleado | Sí. Pero no maneje de noche fuera de la ciudad, por favor. | Ja. Aber fahren Sie bitte nachts nicht außerhalb der Stadt.
            Daniel | Entendido. ¿Algo más? | Verstanden. Sonst noch etwas?
            Empleado | No estacione en la calle por la noche y no deje nada en el carro. | Parken Sie nachts nicht auf der Straße und lassen Sie nichts im Auto.
            Daniel | ¿Y la gasolina? | Und das Benzin?
            Empleado | Devuélvalo con el tanque lleno. Y no se olvide del límite de velocidad: hay muchas multas. | Geben Sie es vollgetankt zurück. Und vergessen Sie die Geschwindigkeitsbegrenzung nicht: Es gibt viele Strafzettel.
            Daniel | Muy bien. ¡Gracias por los consejos! | Sehr gut. Danke für die Tipps!
            """, ["¿El seguro está incluido?", "No maneje de noche.", "No deje nada en el carro.", "Devuélvalo con el tanque lleno."]),
      ],
      [L("¿___ (usted, poder) ayudarme?", "Podría", "Konditional, höflich.", de="Könnten Sie mir helfen?"),
       L("Me ___ (gustar) una habitación con vista al mar.", "gustaría", "Konditional.", de="Ich hätte gern ein Zimmer mit Meerblick."),
       L("Yo que tú, ___ (ir) en autobús.", "iría", "yo que tú + Konditional.", de="An deiner Stelle würde ich mit dem Bus fahren."),
       L("No ___ (usted, estacionar) aquí.", "estacione", "verneint usted → Subjuntivo.", de="Parken Sie hier nicht."),
       A("»Mach dir keine Sorgen.«", ["No te preocupes.", "No te preocupas.", "No preocúpate."], 0, "verneint → Subjuntivo, Pronomen davor."),
       A("Was ist ein freundlicher Rat?", ["Deberías descansar.", "Debes descansar."], 0, "Konditional ist sanfter."),
       U("Würde es Ihnen etwas ausmachen, langsamer zu sprechen?", ["¿Le importaría hablar más despacio?"], "¿Le importaría + Infinitiv?"),
       B("Fahr nicht so schnell.", ["No", "manejes", "tan", "rápido."], "verneint tú → manejes.")]),
]
