# C1, Kapitel 6 bis 10: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(6, "Beziehungen und Psyche", "Gefühle fein ausdrücken, Entwicklungen beschreiben, mit Taktgefühl kritisieren.",
      "Familie und Nachbarschaft sind in der Karibik ein starkes Netz. Man »está pendiente« voneinander: Man fragt nach, bringt Essen vorbei, hilft beim Umzug. Kritik wird meist sanft verpackt, oft mit Humor oder Verkleinerungsformen. Wer zu direkt ist, gilt schnell als unhöflich.",
      [Lek(1, "Großmutters Küche", "g16", """
            Abuela | ¡Siéntate, mijo! ¿Por qué no me comes nada? | Setz dich, mein Junge! Warum isst du mir nichts?
            Daniel | Ya comí mucho, doña Rosa. Está riquísimo. | Ich habe schon viel gegessen, Doña Rosa. Es ist köstlich.
            Abuela | Ay, perdona, se me fue la mano con el picante. | Ach, entschuldige, ich habe es mit der Schärfe übertrieben.
            Daniel | No, está perfecto. ¿Qué me decía antes de la receta? | Nein, es ist perfekt. Was sagten Sie vorhin über das Rezept?
            Abuela | Ya ni me acuerdo, se me fue el santo al cielo. | Ich weiß es nicht mehr, ich habe den Faden verloren.
            Daniel | No importa. ¿Le echo una mano con los platos? | Macht nichts. Soll ich Ihnen beim Abwasch helfen?
            Abuela | ¡Qué va! Tú eres visita. Mi nieta siempre está pendiente de mí, ella me ayuda. | Ach was! Du bist Gast. Meine Enkelin kümmert sich immer um mich, sie hilft mir.
            Daniel | Entre ustedes hay mucha complicidad. | Zwischen Ihnen herrscht große Vertrautheit.
            Abuela | Es que la consiento demasiado. ¡Y no me llores cuando te vayas, eh! | Ich verwöhne sie eben zu sehr. Und wein mir nicht, wenn du gehst, hörst du!
            """, ["¿Por qué no me comes nada?", "Se me fue la mano con el picante.", "Se me fue el santo al cielo.", "¿Le echo una mano?"]),
       Lek(2, "Lebenswege", "g17", """
            Ana | ¿Te acuerdas de Pedro, el de la escuela? | Erinnerst du dich an Pedro aus der Schule?
            Daniel | ¿El que era tan tímido? | Der so schüchtern war?
            Ana | Ese. Llegó a ser director de un hospital. | Genau der. Er hat es bis zum Krankenhausdirektor gebracht.
            Daniel | ¡No me digas! ¿Cómo se convirtió en alguien tan seguro? | Was du nicht sagst! Wie ist er so selbstsicher geworden?
            Ana | Estudió en el extranjero y maduró mucho. Le subió la autoestima. | Er hat im Ausland studiert und ist sehr gereift. Sein Selbstwertgefühl ist gestiegen.
            Daniel | Es una historia de superación. ¿Y su hermano? | Eine Geschichte vom Über-sich-Hinauswachsen. Und sein Bruder?
            Ana | Se fue a España por seis meses y acabó quedándose quince años. | Er ging für sechs Monate nach Spanien und blieb am Ende fünfzehn Jahre.
            Daniel | La vida da muchas vueltas. Yo también vine por un año… | Das Leben ist voller Wendungen. Ich bin auch nur für ein Jahr gekommen …
            Ana | ¡Y acabarás convirtiéndote en dominicano! | Und am Ende wirst du noch Dominikaner!
            """, ["Llegó a ser director.", "Se convirtió en alguien seguro.", "Acabó quedándose quince años.", "La vida da muchas vueltas."]),
       Lek(3, "Mit Fingerspitzengefühl", "g18", """
            Luis | ¿Qué te pareció la presentación de mi hermana? | Wie fandest du die Präsentation meiner Schwester?
            Daniel | No estuvo nada mal. Aunque fue un poquito larga, ¿no? | Gar nicht schlecht. Wenn auch ein klein wenig lang, oder?
            Luis | Sin rodeos, Daniel. ¿Te aburriste? | Ohne Umschweife, Daniel. Hast du dich gelangweilt?
            Daniel | Bueno… como que me perdí en la mitad. Era medio complicada. | Na ja … irgendwie habe ich in der Mitte den Faden verloren. Sie war etwas kompliziert.
            Luis | Ella dice que su jefe le lanzó una indirecta: «Algunos hablan mucho y dicen poco». | Sie sagt, ihr Chef habe einen Seitenhieb gemacht: »Manche reden viel und sagen wenig.«
            Daniel | ¡Qué amable! (irónico) ¿No sería mejor que la acortara para la próxima vez? | Wie nett! (ironisch) Wäre es nicht besser, sie fürs nächste Mal zu kürzen?
            Luis | Se lo diré, pero con tacto. | Ich sage es ihr, aber mit Fingerspitzengefühl.
            Daniel | Y dile que sus diapositivas eran un encanto. Eso es verdad. | Und sag ihr, dass ihre Folien ein Traum waren. Das stimmt wirklich.
            """, ["No estuvo nada mal.", "Como que me perdí.", "¿No sería mejor …?", "Se lo diré con tacto."],
            notiz="»las diapositivas« = die Folien (einer Präsentation)."),
      ],
      [L("Se me fue la ___ con el azúcar.", "mano", "irse la mano.", de="Ich habe es mit dem Zucker übertrieben."),
       L("Se ___ en un pueblo turístico. (verwandelte sich)", "convirtió", "convertirse en.", de="Es wurde zu einem Touristenort."),
       L("Acabó ___ (vivir) en el campo.", "viviendo", "acabar + Gerundio.", de="Am Ende lebte er auf dem Land."),
       L("No está ___ mal. (gar nicht)", "nada", "Litotes.", de="Es ist gar nicht schlecht."),
       A("»Llegó a ser alcaldesa« heißt …", ["Sie brachte es zur Bürgermeisterin.", "Sie kam zur Bürgermeisterin."], 0, "llegar a ser."),
       A("Was ist die sanfteste Kritik?", ["¿No sería mejor hacerlo más corto?", "Es demasiado largo.", "Está mal."], 0, "Konditional + Frage."),
       U("Hilfst du mir beim Umzug?", ["¿Me echas una mano con la mudanza?", "¿Me ayudas con la mudanza?"], "echar una mano."),
       B("Sag es mir ohne Umschweife.", ["Dímelo", "sin", "rodeos."], "sin rodeos.")]),

    K(7, "Literatur", "Romane und Gedichte besprechen, literarische Formen erkennen, gehoben verbinden.",
      "Die Dominikanische Republik hat bedeutende Autorinnen und Autoren: Pedro Mir (Nationaldichter), Juan Bosch (Erzähler und Präsident), Julia Álvarez (»In the Time of the Butterflies« über die Schwestern Mirabal). Die Schwestern Mirabal, die gegen die Trujillo-Diktatur kämpften, sind Nationalheldinnen; ihr Todestag, der 25. November, ist heute der internationale Tag gegen Gewalt an Frauen.",
      [Lek(1, "Ein Roman", "g19", """
            Ana | ¿Qué estás leyendo? | Was liest du gerade?
            Daniel | Una novela sobre la época de Trujillo. El relato transcurre en los años cincuenta. | Einen Roman über die Trujillo-Zeit. Die Erzählung spielt in den Fünfzigern.
            Ana | ¿Quién es el narrador? | Wer ist der Erzähler?
            Daniel | Una niña. Escucha: «Apenas hubo salido el sol, la familia se marchó del pueblo». | Ein Mädchen. Hör zu: »Kaum war die Sonne aufgegangen, verließ die Familie das Dorf.«
            Ana | «Hubo salido»… ¡qué literario! Nadie habla así. | »Hubo salido« … wie literarisch! So redet niemand.
            Daniel | Y luego dice: «Si tuviese que volver, no reconocería nada». | Und dann heißt es: »Müsste ich zurückkehren, würde ich nichts wiedererkennen.«
            Ana | Es la forma con -se. Aquí decimos «tuviera». | Das ist die Form mit -se. Hier sagen wir »tuviera«.
            Daniel | El desenlace es trágico, pero es una obra maestra. Evoca muy bien la memoria colectiva. | Das Ende ist tragisch, aber es ist ein Meisterwerk. Es beschwört das kollektive Gedächtnis sehr gut herauf.
            """, ["El relato transcurre en los años cincuenta.", "Apenas hubo salido el sol, …", "Si tuviese que volver, …", "Es una obra maestra."]),
       Lek(2, "Ein Gedicht", "g20", """
            Profesora | Hoy leemos unos versos de Pedro Mir. ¿Quién recita la primera estrofa? | Heute lesen wir einige Verse von Pedro Mir. Wer trägt die erste Strophe vor?
            Daniel | La recito yo. … | Die trage ich vor. …
            Profesora | Muy bien. ¿Qué os… perdón, qué les llamó la atención? | Sehr gut. Was ist euch … Verzeihung, Ihnen aufgefallen?
            Ana | La isla, el poeta la describe como un cuerpo. Es una metáfora. | Die Insel beschreibt der Dichter wie einen Körper. Das ist eine Metapher.
            Profesora | Exacto. Y fíjense en el adjetivo antes del nombre: «la blanca espuma». | Genau. Und achten Sie auf das Adjektiv vor dem Nomen: »der weiße Schaum«.
            Daniel | Suena más poético que «la espuma blanca». | Das klingt poetischer als »la espuma blanca«.
            Profesora | Así es. Su prosa es sencilla, pero su poesía es sutil. | So ist es. Seine Prosa ist schlicht, aber seine Lyrik ist subtil.
            Ana | A mí el final me conmovió. El último verso lo sé de memoria. | Mich hat das Ende ergriffen. Den letzten Vers kann ich auswendig.
            """, ["La estrofa la recito yo.", "La isla, el poeta la describe como un cuerpo.", "la blanca espuma", "El último verso lo sé de memoria."],
            notiz="»Hay un país en el mundo« ist das bekannteste Gedicht von Pedro Mir (1949)."),
       Lek(3, "Die Schwestern Mirabal", "g21", """
            Guía | Esta es la casa en la cual vivieron las hermanas Mirabal. | Das ist das Haus, in dem die Schwestern Mirabal lebten.
            Daniel | ¿Las mariposas, a quienes se dedica el libro de Julia Álvarez? | Die »Schmetterlinge«, denen das Buch von Julia Álvarez gewidmet ist?
            Guía | Exacto. Lucharon contra la dictadura, por lo cual fueron asesinadas en 1960. | Genau. Sie kämpften gegen die Diktatur, weshalb sie 1960 ermordet wurden.
            Ana | Quien visita este lugar entiende cuánto valor tuvieron. | Wer diesen Ort besucht, versteht, wie viel Mut sie hatten.
            Guía | Dieron cuanto tenían por la libertad. | Sie gaben alles, was sie hatten, für die Freiheit.
            Daniel | ¿El libro fue censurado aquí? | Wurde das Buch hier zensiert?
            Guía | No; se publicó en 1994, mucho después de la dictadura, durante la cual la censura era total. | Nein, es erschien 1994, lange nach der Diktatur, während der die Zensur total war.
            Ana | Como dice el refrán: quien siembra vientos, recoge tempestades. | Wie das Sprichwort sagt: Wer Wind sät, wird Sturm ernten.
            """, ["la casa en la cual vivieron", "a quienes se dedica el libro", "por lo cual fueron asesinadas", "Dieron cuanto tenían."],
            notiz="Das Buch »In the Time of the Butterflies« schrieb Julia Álvarez auf Englisch; die spanische Ausgabe heißt »En el tiempo de las mariposas«."),
      ],
      [L("Apenas ___ terminado, se fue. (literarisch)", "hubo", "pretérito anterior.", de="Kaum hatte er geendet, ging er."),
       L("tuviese = ___", "tuviera", "-se = -ra.", de="dass er hätte"),
       L("El libro ___ compré en Santo Domingo.", "lo", "Objekt vorn → Pronomen.", de="Das Buch habe ich in Santo Domingo gekauft."),
       L("La casa, en la ___ nació, es un museo.", "cual", "en la cual.", de="Das Haus, in dem er geboren wurde, ist ein Museum."),
       A("»un viejo amigo« heißt …", ["ein langjähriger Freund", "ein alter (betagter) Freund"], 0, "Adjektiv vorn."),
       A("»Le dio cuanto tenía.« heißt …", ["Er gab ihm alles, was er hatte.", "Er gab ihm, wie viel er hatte?"], 0, "cuanto = alles, was."),
       U("Wer sucht, der findet.", ["Quien busca, encuentra.", "El que busca, encuentra."], "quien."),
       B("Die Handlung spielt 1930.", ["La", "acción", "transcurre", "en", "1930."], "transcurrir.")]),

    K(8, "Debatte und Essay", "Argumentieren, strukturieren, mit Nachdruck verneinen.",
      "In Schulen und Universitäten Lateinamerikas sind »ensayos« (Essays) und »debates« verbreitet. Gute Argumentation zeigt sich an klarer Gliederung und an Verbindungswörtern wie »en primer lugar« oder »ahora bien«. In öffentlichen Debatten wird oft leidenschaftlich, aber höflich gestritten.",
      [Lek(1, "Eine Stellungnahme", "g22", """
            Ana | Tengo que escribir un ensayo sobre el turismo. ¿Me ayudas con la estructura? | Ich muss einen Essay über den Tourismus schreiben. Hilfst du mir mit der Gliederung?
            Daniel | Claro. En primer lugar, plantea la pregunta: ¿beneficia el turismo a todos? | Klar. Zunächst stellst du die Frage: Nützt der Tourismus allen?
            Ana | Vale. Por un lado, crea empleo; por otro, encarece la vivienda. | Gut. Einerseits schafft er Arbeit, andererseits verteuert er Wohnraum.
            Daniel | Bien. Cabe destacar que muchos empleos son temporales. | Gut. Hervorzuheben ist, dass viele Stellen befristet sind.
            Ana | Ahora bien, sin turismo la economía no podría crecer. | Allerdings könnte die Wirtschaft ohne Tourismus nicht wachsen.
            Daniel | Exacto, eso es tu contraargumento. En lo que respecta a las cifras, cita fuentes. | Genau, das ist dein Gegenargument. Was die Zahlen betrifft, nenne Quellen.
            Ana | ¿Y cómo termino? | Und wie höre ich auf?
            Daniel | «En definitiva, el turismo es necesario, pero debe ser sostenible.» Dicho de otro modo: tu opinión al final. | »Letztlich ist der Tourismus notwendig, muss aber nachhaltig sein.« Anders gesagt: deine Meinung am Schluss.
            """, ["En primer lugar, …", "Cabe destacar que …", "Ahora bien, …", "En definitiva, …"],
            notiz="»sostenible« = nachhaltig."),
       Lek(2, "Was auch passiert", "g23", """
            Luis | Mi hija quiere estudiar música. Mis padres dicen que es una locura. | Meine Tochter will Musik studieren. Meine Eltern sagen, das sei verrückt.
            Daniel | ¿Y tú qué piensas? | Und was denkst du?
            Luis | Digan lo que digan, la voy a apoyar. | Egal, was sie sagen, ich werde sie unterstützen.
            Daniel | Me parece muy coherente contigo mismo. | Das finde ich sehr konsequent von dir.
            Luis | Pase lo que pase, quiero que haga lo que le gusta. | Was auch passiert, ich will, dass sie tut, was ihr gefällt.
            Daniel | ¿Y si no gana dinero? | Und wenn sie kein Geld verdient?
            Luis | Sea como sea, tendrá un oficio. Y estudie donde estudie, la ayudaremos. | Wie dem auch sei, sie wird einen Beruf haben. Und wo auch immer sie studiert, wir werden ihr helfen.
            Daniel | Tu hija tiene suerte. Quieras o no, eres un buen padre. | Deine Tochter hat Glück. Ob du willst oder nicht, du bist ein guter Vater.
            """, ["Digan lo que digan, …", "Pase lo que pase, …", "Sea como sea, …", "Quieras o no, …"]),
       Lek(3, "Klares Nein", "g24", """
            Vecino | ¿Firmaría usted la petición para construir un hotel en la playa? | Würden Sie die Petition für den Bau eines Hotels am Strand unterschreiben?
            Daniel | De ningún modo. No estoy en absoluto de acuerdo. | Auf keinen Fall. Ich bin ganz und gar nicht einverstanden.
            Vecino | Pero traería empleo. | Aber es würde Arbeit bringen.
            Daniel | No es que esté en contra del turismo, sino que la playa es pública. | Nicht dass ich gegen Tourismus wäre, aber der Strand ist öffentlich.
            Vecino | El proyecto no solo crea empleo, sino también mejora las carreteras. | Das Projekt schafft nicht nur Arbeit, sondern verbessert auch die Straßen.
            Daniel | Ni siquiera han hecho un estudio ambiental. Y apenas consultaron a los vecinos. | Sie haben nicht einmal eine Umweltstudie gemacht. Und die Anwohner haben sie kaum befragt.
            Vecino | Eso no es así, ni mucho menos. | So ist das bei Weitem nicht.
            Daniel | Pues muéstreme el estudio. Mientras tanto, mi respuesta es un no rotundo. | Dann zeigen Sie mir die Studie. Bis dahin ist meine Antwort ein klares Nein.
            """, ["De ningún modo.", "No estoy en absoluto de acuerdo.", "Ni siquiera han hecho un estudio.", "Un no rotundo."],
            notiz="Achtung: »No solo crea empleo, sino que también mejora …« wäre vor einem Verb die genauere Form; im Gespräch hört man beides."),
      ],
      [L("En primer ___, hay que definir el problema.", "lugar", "en primer lugar.", de="Zunächst muss man das Problem bestimmen."),
       L("Ahora ___, no todos están de acuerdo.", "bien", "ahora bien.", de="Allerdings sind nicht alle einverstanden."),
       L("Pase lo que ___, te apoyo.", "pase", "pase lo que pase.", de="Was auch passiert, ich unterstütze dich."),
       L("Ni ___ me saludó.", "siquiera", "ni siquiera.", de="Er hat mich nicht einmal gegrüßt."),
       A("»Macht es Ihnen etwas aus?« – »Überhaupt nicht.«", ["En absoluto.", "Absolutamente."], 0, "en absoluto."),
       A("»Es ist nicht rot, sondern orange.«", ["No es rojo, sino naranja.", "No es rojo, pero naranja."], 0, "sino."),
       U("Egal, was sie sagen, ich bleibe.", ["Digan lo que digan, me quedo."], "digan lo que digan."),
       B("Letztlich ist es eine politische Frage.", ["En", "definitiva,", "es", "una", "cuestión", "política."], "en definitiva.")]),

    K(9, "Redewendungen und Sprachwitz", "Idiomatisch sprechen, feste Verbindungen nutzen, im Gespräch verstärken.",
      "Humor ist ein wichtiger Teil des Alltags in der Karibik. Wortspiele, Übertreibungen und Redewendungen fliegen schnell hin und her. Wer eine Redewendung passend einsetzt, erntet Lachen und Anerkennung. Die Wendungen in diesem Kapitel sind in der ganzen spanischsprachigen Welt verständlich.",
      [Lek(1, "Ins Fettnäpfchen", "g25", """
            Carmen | ¿Qué tal la cena con los padres de tu novia? | Wie war das Abendessen mit den Eltern deiner Freundin?
            Daniel | ¡Metí la pata! Dije que el hotel de su padre costaba un ojo de la cara. | Ich bin ins Fettnäpfchen getreten! Ich sagte, das Hotel ihres Vaters koste ein Vermögen.
            Carmen | ¡Ja! ¿Y qué dijo? | Haha! Und was hat er gesagt?
            Daniel | Su madre, que no tiene pelos en la lengua, dijo: «Tiene razón». | Ihre Mutter, die kein Blatt vor den Mund nimmt, sagte: »Er hat recht.«
            Carmen | ¿Me estás tomando el pelo? | Nimmst du mich auf den Arm?
            Daniel | No, con el corazón en la mano. Al final todos se rieron. | Nein, ganz ehrlich. Am Ende haben alle gelacht.
            Carmen | Menos mal. Yo no habría pegado ojo esa noche. | Zum Glück. Ich hätte in der Nacht kein Auge zugetan.
            Daniel | Ahora su padre y yo somos uña y carne. | Jetzt sind ihr Vater und ich ein Herz und eine Seele.
            """, ["Metí la pata.", "Cuesta un ojo de la cara.", "¿Me estás tomando el pelo?", "Somos uña y carne."]),
       Lek(2, "Im Büro", "g26", """
            Jefa | Hoy ponemos en marcha el nuevo proyecto. | Heute setzen wir das neue Projekt in Gang.
            Daniel | ¿Quién lo va a llevar a cabo? | Wer wird es durchführen?
            Jefa | Usted y Ana. Tengan en cuenta que el plazo es corto. | Sie und Ana. Bedenken Sie, dass die Frist kurz ist.
            Ana | ¿Ya se tomó una decisión sobre el presupuesto? | Wurde schon eine Entscheidung über das Budget getroffen?
            Jefa | Sí. Y la dirección hace hincapié en que no corramos riesgos innecesarios. | Ja. Und die Leitung betont, dass wir keine unnötigen Risiken eingehen sollen.
            Daniel | ¿Cuándo damos a conocer los resultados? | Wann geben wir die Ergebnisse bekannt?
            Jefa | En marzo. Presten atención a los detalles y no den nada por sentado. | Im März. Achten Sie auf die Einzelheiten und nehmen Sie nichts als selbstverständlich.
            Ana | Entendido. Sacaremos provecho de la experiencia del año pasado. | Verstanden. Wir werden die Erfahrung vom letzten Jahr nutzen.
            """, ["Ponemos en marcha el proyecto.", "¿Quién lo va a llevar a cabo?", "Tengan en cuenta que …", "No den nada por sentado."],
            notiz="»el presupuesto« = das Budget, auch der Kostenvoranschlag."),
       Lek(3, "Total begeistert", "g27", """
            Luis | ¿Qué tal el concierto de anoche? | Wie war das Konzert gestern Abend?
            Daniel | ¡Buenísimo! Lo pasamos la mar de bien. | Super! Wir hatten es richtig schön.
            Luis | ¿Había mucha gente? | Waren viele Leute da?
            Daniel | Un montón. Bailamos a más no poder. | Jede Menge. Wir haben getanzt bis zum Gehtnichtmehr.
            Luis | ¿Y la banda? | Und die Band?
            Daniel | De lo más divertida. El cantante es súper simpático. | Äußerst lustig. Der Sänger ist total nett.
            Luis | ¿Vas a ir también el sábado al karaoke? | Gehst du am Samstag auch zum Karaoke?
            Daniel | ¡Ni de broma! Canto fatal. | Nicht im Traum! Ich singe furchtbar.
            Luis | ¡Qué va! Seguro que lo haces requetebién. | Ach was! Bestimmt machst du das super.
            """, ["Lo pasamos la mar de bien.", "Bailamos a más no poder.", "¡Ni de broma!", "¡Qué va!"]),
      ],
      [L("Metí la ___ con su jefe.", "pata", "meter la pata.", de="Ich bin bei seinem Chef ins Fettnäpfchen getreten."),
       L("No pegué ___ en toda la noche.", "ojo", "no pegar ojo.", de="Ich habe die ganze Nacht kein Auge zugetan."),
       L("Hay que tomar una ___.", "decisión", "tomar una decisión.", de="Man muss eine Entscheidung treffen."),
       L("Lo pasamos la ___ de bien.", "mar", "la mar de.", de="Wir hatten es sehr schön."),
       A("»Das kostet ein Vermögen.«", ["Cuesta un ojo de la cara.", "Cuesta una nariz."], 0, "un ojo de la cara."),
       A("»ein Projekt durchführen«", ["llevar a cabo un proyecto", "hacer a cabo un proyecto"], 0, "llevar a cabo."),
       U("Nimmst du mich auf den Arm?", ["¿Me estás tomando el pelo?", "¿Me tomas el pelo?"], "tomar el pelo."),
       B("Bedenke, dass es regnet.", ["Ten", "en", "cuenta", "que", "llueve."], "tener en cuenta.")]),

    K(10, "Vielfalt Lateinamerikas", "Andere Varianten verstehen, regionale Wörter einordnen, gehobene Präpositionen.",
      "Rund 450 Millionen Menschen sprechen Spanisch als Muttersprache, die meisten in Lateinamerika. Jedes Land hat eigene Wörter und eine eigene Melodie, aber die Standardsprache verbindet alle. Wer reist, hört in Buenos Aires »vos«, in Mexiko »¿mande?« und in der Karibik verschluckte Endungen. Alle verstehen dein neutrales Spanisch.",
      [Lek(1, "In Buenos Aires", "g28", """
            Martín | ¡Che, Daniel! ¿Vos sos el amigo de Ana? | He, Daniel! Bist du der Freund von Ana?
            Daniel | Sí, soy yo. ¡Mucho gusto! | Ja, das bin ich. Freut mich!
            Martín | ¿Querés un mate? | Willst du einen Mate?
            Daniel | Sí, gracias. Perdón, ¿«querés» es «quieres»? | Ja, danke. Entschuldigung, ist »querés« gleich »quieres«?
            Martín | Claro. Acá usamos el voseo. ¿Vos de dónde sos? | Klar. Hier benutzen wir »vos«. Woher kommst du?
            Daniel | De Alemania, pero vivo en la República Dominicana. | Aus Deutschland, aber ich wohne in der Dominikanischen Republik.
            Martín | ¡Mirá vos! Por eso hablás tan rápido. ¡Vení, te muestro el barrio! | Sieh mal einer an! Deshalb sprichst du so schnell. Komm, ich zeige dir das Viertel!
            Daniel | El acento rioplatense es muy melódico. Me encanta. | Der Akzent vom Río de la Plata ist sehr melodisch. Ich liebe ihn.
            """, ["¿Vos sos el amigo de Ana?", "¿Querés un mate?", "¡Vení!", "El acento rioplatense es melódico."],
            notiz="Du musst »vos« nur verstehen. Wenn du »tú« benutzt, versteht dich in Argentinien jeder."),
       Lek(2, "Wie sagt man hier?", "g29", """
            Daniel | En México quise tomar la guagua y nadie me entendía. | In Mexiko wollte ich die »guagua« nehmen, und niemand verstand mich.
            Lupe | ¡Claro! Aquí decimos «camión». | Klar! Hier sagen wir »camión«.
            Daniel | Y en Argentina era «colectivo». ¡Qué lío! | Und in Argentinien war es »colectivo«. Was für ein Durcheinander!
            Lupe | ¿Y el carro? | Und das Auto?
            Daniel | En Argentina dicen auto, en España coche. ¿Cómo se dice aquí «chévere»? | In Argentinien sagt man auto, in Spanien coche. Wie sagt man hier »chévere«?
            Lupe | «¡Qué padre!» o «¡Qué chido!». | »¡Qué padre!« oder »¡Qué chido!«.
            Daniel | Y un amigo me advirtió que nunca dijera «coger el autobús» en México. | Und ein Freund hat mich gewarnt, in Mexiko nie »coger el autobús« zu sagen.
            Lupe | ¡Ja! Mejor di «tomar». Así no metes la pata. | Haha! Sag lieber »tomar«. Dann trittst du nicht ins Fettnäpfchen.
            """, ["Aquí decimos «camión».", "¿Cómo se dice aquí …?", "En España dicen coche.", "Mejor di «tomar»."]),
       Lek(3, "Ein Vortrag", "g30", """
            Ponente | Buenas tardes. Hoy hablaremos en torno a la migración en el Caribe. | Guten Tag. Heute sprechen wir über die Migration in der Karibik.
            Ponente | A raíz de las crisis económicas, muchas familias emigraron. | Infolge der Wirtschaftskrisen wanderten viele Familien aus.
            Daniel | (en voz baja) Habla muy formal: «a raíz de», «en torno a»… | (leise) Sie spricht sehr formell: »a raíz de«, »en torno a« …
            Ana | (en voz baja) Es un congreso. Escucha. | (leise) Es ist ein Kongress. Hör zu.
            Ponente | Frente a este fenómeno, los gobiernos reaccionaron de formas distintas. | Angesichts dieses Phänomens reagierten die Regierungen unterschiedlich.
            Ponente | Ante la falta de datos, realizamos encuestas mediante entrevistas personales. | Mangels Daten führten wir Umfragen mittels persönlicher Interviews durch.
            Ponente | Todos los países participaron, salvo dos. De cara al futuro, proponemos más cooperación. | Alle Länder machten mit außer zweien. Im Hinblick auf die Zukunft schlagen wir mehr Zusammenarbeit vor.
            Daniel | Bajo ningún concepto me pierdo la segunda parte. | Unter keinen Umständen verpasse ich den zweiten Teil.
            """, ["en torno a la migración", "A raíz de las crisis, …", "Frente a este fenómeno, …", "De cara al futuro, …"],
            notiz="»el / la ponente« = der Vortragende / die Vortragende; »la encuesta« = die Umfrage."),
      ],
      [L("vos tenés = tú ___", "tienes", "voseo.", de="du hast"),
       L("¡Vení! = ¡___!", "Ven", "Imperativ voseo.", de="Komm!"),
       L("En España, el autobús urbano se llama ___ y el celular, móvil.", "autobús", "Spanien: autobús.", de="In Spanien heißt der Stadtbus autobús und das Handy móvil."),
       L("A ___ del huracán, se mudaron.", "raíz", "a raíz de.", de="Infolge des Hurrikans zogen sie um."),
       A("Welches Verb ist für »den Bus nehmen« überall sicher?", ["tomar", "coger"], 0, "tomar."),
       A("»vor dem Richter« (formell)", ["ante el juez", "delante del juez de la casa"], 0, "ante."),
       U("Wie sagt man hier »Saft«?", ["¿Cómo se dice aquí «jugo»?", "¿Cómo se dice aquí «zumo»?"], "¿Cómo se dice …?"),
       B("Alle kamen außer Luis.", ["Todos", "vinieron", "salvo", "Luis."], "salvo.")]),
]
