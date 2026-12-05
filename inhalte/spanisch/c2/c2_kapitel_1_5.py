# C2, Kapitel 1 bis 5: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(1, "Zwischen den Zeilen", "Andeutungen verstehen, Unangenehmes schonend sagen, sehr höflich bitten.",
      "In der Dominikanischen Republik sagt man selten direkt Nein. »Vamos a ver«, »Si Dios quiere« oder »Déjame ver« bedeuten oft: eher nicht. Kritik wird verpackt, Konflikte werden mit Humor entschärft. Wer zu direkt ist, gilt schnell als unhöflich – wer zwischen den Zeilen liest, versteht viel mehr.",
      [Lek(1, "Was nicht gesagt wird", "g01", """
            Ana | ¿Le preguntaste a tu jefe por el aumento? | Hast du deinen Chef nach der Gehaltserhöhung gefragt?
            Daniel | Sí, y me dijo: «Vamos a ver». ¿Eso es un sí? | Ja, und er sagte: »Mal sehen.« Ist das ein Ja?
            Ana | Ja. A buen entendedor… Aquí eso suele ser un no muy cortés. | Haha. Wer verstehen will … Hier ist das meist ein sehr höfliches Nein.
            Daniel | No hay quien entienda estas reglas no escritas. | Diese ungeschriebenen Regeln versteht keiner.
            Ana | No es que sean difíciles; es que hay que leer entre líneas. | Nicht dass sie schwierig wären; man muss eben zwischen den Zeilen lesen.
            Daniel | Pues yo pregunté no porque necesite el dinero, sino porque llevo dos años sin cambios. | Ich habe nicht gefragt, weil ich das Geld brauche, sondern weil sich seit zwei Jahren nichts getan hat.
            Ana | Entonces díselo así, sin segundas intenciones. Y fíjate en su reticencia. | Dann sag es ihm so, ohne Hintergedanken. Und achte auf sein Zögern.
            Daniel | Lo implícito aquí pesa más que lo que se dice. | Das Unausgesprochene wiegt hier mehr als das Gesagte.
            """, ["No hay quien lo entienda.", "No es que sea difícil, es que hay que leer entre líneas.", "No lo pregunto porque necesite el dinero.", "Lo dijo sin segundas intenciones."],
            notiz="»A buen entendedor, pocas palabras bastan« wird oft nur zur Hälfte gesagt. Die andere Hälfte denkt man mit."),
       Lek(2, "Schonend ausdrücken", "g02", """
            Carmen | ¿Viste el correo de la empresa? Dicen que van a «desvincular» a varios compañeros. | Hast du die Mail der Firma gesehen? Sie wollen sich von mehreren Kollegen »trennen«.
            Daniel | O sea, que los despiden. ¡Qué eufemismo! | Also werden sie entlassen. Was für eine Beschönigung!
            Carmen | Y además anuncian un «reajuste» del precio del comedor. | Und außerdem kündigen sie eine »Anpassung« des Kantinenpreises an.
            Daniel | Que en realidad es una subida. No edulcoran nada, lo esconden. | Was in Wirklichkeit eine Erhöhung ist. Sie beschönigen nicht, sie verstecken.
            Carmen | Por cierto, ¿supiste lo de don Ramón? Pasó a mejor vida la semana pasada. | Übrigens, hast du das mit Don Ramón gehört? Er ist letzte Woche von uns gegangen.
            Daniel | Lo siento mucho. Le escribiré a la familia por su fallecimiento. | Das tut mir sehr leid. Ich schreibe der Familie wegen seines Todes.
            Carmen | Aquí la muerte casi es un tabú. Se dice «se nos fue» o «está con Dios». | Hier ist der Tod fast ein Tabu. Man sagt »er ist von uns gegangen« oder »er ist bei Gott«.
            Daniel | Es una manera de suavizar el dolor, supongo. | Das ist wohl eine Art, den Schmerz abzumildern.
            """, ["Se han producido algunas desvinculaciones.", "Es un eufemismo de despido.", "Lamento el fallecimiento de su padre.", "Pasó a mejor vida."],
            notiz="In einer Beileidskarte schreibt man formell »Lamento profundamente el fallecimiento de …«. Im Gespräch mit Freunden reicht »Siento mucho lo de tu papá«."),
       Lek(3, "Höflich bitten", "g03", """
            Daniel | Buenos días. Venía a preguntar por el apartamento del anuncio. | Guten Tag. Ich komme wegen der Wohnung aus der Anzeige.
            Señora Peña | Ah, sí. Pase, por favor. ¿Qué quería saber? | Ach ja. Kommen Sie herein. Was wollten Sie wissen?
            Daniel | Quería preguntarle si sería posible verlo hoy, si no es mucha molestia. | Ich wollte Sie fragen, ob es möglich wäre, sie heute anzusehen, wenn es keine große Mühe macht.
            Señora Peña | Claro, ninguna molestia. Tenga la bondad de esperar, busco las llaves. | Natürlich, keine Mühe. Haben Sie die Güte zu warten, ich hole die Schlüssel.
            Daniel | No quisiera importunarla, pero ¿podría también enseñarme el contrato? | Ich möchte Sie nicht belästigen, aber könnten Sie mir auch den Vertrag zeigen?
            Señora Peña | Por supuesto. Es usted muy cortés, joven. | Selbstverständlich. Sie sind sehr höflich, junger Mann.
            Daniel | Me atrevo a pedirle una cosa más: ¿se podría pintar antes de la mudanza? | Ich bin so frei, Sie um noch etwas zu bitten: Könnte man vor dem Einzug streichen?
            Señora Peña | Eso ya es abusar de mi confianza… ¡Es broma! Lo vemos. | Das heißt aber mein Vertrauen ausnutzen … Spaß! Wir schauen mal.
            """, ["Venía a preguntar por el anuncio.", "Quería pedirle un favor.", "No quisiera importunarle.", "Si no es mucha molestia, …"]),
      ],
      [L("No hay quien ___ (entender) a este político.", "entienda", "no hay quien + Subjuntivo.", de="Diesen Politiker versteht keiner."),
       L("Lo hago no porque ___ (yo, querer), sino porque debo.", "quiera", "zurückgewiesener Grund.", de="Ich tue es nicht, weil ich will, sondern weil ich muss."),
       A("»Reajuste de tarifas« bedeutet meist …", ["Preiserhöhung", "Preissenkung"], 0, "Euphemismus."),
       L("Lamentamos el ___ de su esposo.", "fallecimiento", "formell.", de="Wir bedauern das Ableben Ihres Mannes."),
       L("Buenas tardes, ___ (yo, llamar) por lo del anuncio.", "llamaba", "Höflichkeitsimperfekt.", de="Guten Tag, ich rufe wegen der Anzeige an."),
       A("»Vamos a ver« als Antwort auf eine Bitte heißt oft …", ["eher nein", "sicher ja"], 0, "verpacktes Nein."),
       U("Ich möchte Sie nicht stören.", ["No quisiera molestarle.", "No quisiera importunarle.", "No quisiera molestarla.", "No quisiera importunarla."], "quisiera."),
       B("Es gibt nichts, was ich tun kann.", ["No", "hay", "nada", "que", "pueda", "hacer."], "nada que + Subjuntivo.")]),

    K(2, "Philosophie und Ethik", "Über Werte, Reue und Gedankenexperimente sprechen.",
      "Lateinamerika hat eine lange Tradition des philosophischen Essays: Denker wie José Martí (Kuba), José Vasconcelos (Mexiko) oder Pedro Henríquez Ureña (Dominikanische Republik) schrieben über Identität, Bildung und Gerechtigkeit. Im Alltag zeigt sich Philosophie oft in Sprichwörtern und im Glauben: »Lo que es para ti, nadie te lo quita.«",
      [Lek(1, "Was ist ein gutes Leben?", "g04", """
            Luis | ¿Tú qué crees que es una vida buena? | Was glaubst du, ist ein gutes Leben?
            Daniel | Para mí, la dicha está en lo pequeño: un café, una charla, el mar. | Für mich liegt das Glück im Kleinen: ein Kaffee, ein Gespräch, das Meer.
            Luis | Pero eso es efímero. ¿Y el sentido de la vida? | Aber das ist vergänglich. Und der Sinn des Lebens?
            Daniel | Quizá esté justo en ello: en aceptar que todo pasa. | Vielleicht liegt er genau darin: zu akzeptieren, dass alles vergeht.
            Luis | Aquello que dijiste ayer sobre la virtud me dejó pensando. | Das, was du gestern über die Tugend gesagt hast, hat mich nachdenklich gemacht.
            Daniel | ¿Lo de que la honestidad vale más que el éxito? | Das mit der Ehrlichkeit, die mehr wert ist als Erfolg?
            Luis | Eso. Por ello quiero cambiar de trabajo. Busco plenitud, no solo dinero. | Genau. Deshalb will ich die Arbeit wechseln. Ich suche Erfüllung, nicht nur Geld.
            Daniel | Me parece valiente. La ética debería trascender el sueldo. | Das finde ich mutig. Die Ethik sollte über das Gehalt hinausgehen.
            """, ["La dicha está en lo pequeño.", "Por ello decidí cambiar.", "¿Qué pasó con lo de tu trabajo?", "Aquello fue un error."]),
       Lek(2, "Verpasste Chancen", "g05", """
            Carmen | Me ofrecieron un puesto en Madrid hace diez años y dije que no. | Mir wurde vor zehn Jahren eine Stelle in Madrid angeboten, und ich sagte Nein.
            Daniel | ¿Te arrepientes? | Bereust du es?
            Carmen | A veces. De haber aceptado, hoy tendría otra vida. | Manchmal. Hätte ich angenommen, hätte ich heute ein anderes Leben.
            Daniel | A toro pasado, todo parece claro. Estabas en una encrucijada. | Im Nachhinein scheint alles klar. Du standest am Scheideweg.
            Carmen | Mi madre me dijo: «¡Haberlo pensado mejor!». Me dio cargo de conciencia. | Meine Mutter sagte: »Das hättest du dir besser überlegen sollen!« Ich bekam ein schlechtes Gewissen.
            Daniel | No fue una oportunidad perdida si aquí encontraste lo que querías. | Es war keine verpasste Gelegenheit, wenn du hier gefunden hast, was du wolltest.
            Carmen | Tienes razón. Aquí conocí a mi esposo. Duermo con la conciencia tranquila. | Du hast recht. Hier habe ich meinen Mann kennengelernt. Ich schlafe mit reinem Gewissen.
            Daniel | Pues entonces, no hay dilema: elegiste bien. | Na dann gibt es kein Dilemma: Du hast gut gewählt.
            """, ["De haberlo sabido, no habría venido.", "¡Haberlo dicho antes!", "A toro pasado, todo parece fácil.", "Estoy en una encrucijada."],
            notiz="»A toro pasado« stammt aus der Stierkampfsprache, wird aber überall verstanden."),
       Lek(3, "Ein Gedankenexperiment", "g06", """
            Profesor | Hagamos un experimento mental. Suponiendo que pudieran leer la mente, ¿lo harían? | Machen wir ein Gedankenexperiment. Angenommen, Sie könnten Gedanken lesen, würden Sie es tun?
            Daniel | En el supuesto de que fuera solo con permiso, quizá sí. | Für den Fall, dass es nur mit Erlaubnis wäre, vielleicht ja.
            Ana | Yo no. A poco que lo usáramos, perderíamos toda confianza. | Ich nicht. Wenn wir es nur ein bisschen benutzten, verlören wir jedes Vertrauen.
            Profesor | Interesante razonamiento. ¿Y el libre albedrío? | Interessante Überlegung. Und der freie Wille?
            Daniel | Es una paradoja: cuanto más sabemos de los demás, menos libres son. | Das ist ein Paradox: Je mehr wir über andere wissen, desto weniger frei sind sie.
            Ana | Además, partimos de una premisa dudosa: que los pensamientos son verdades. | Außerdem gehen wir von einer zweifelhaften Prämisse aus: dass Gedanken Wahrheiten sind.
            Profesor | Muy bien. Hay que cuestionar siempre las premisas. | Sehr gut. Man muss Prämissen immer hinterfragen.
            Ana | Con que nos deje pensar en paz, profesor, yo ya soy feliz. | Wenn Sie uns in Ruhe denken lassen, Herr Professor, bin ich schon glücklich.
            """, ["Suponiendo que tengas razón, …", "En el supuesto de que gane, …", "A poco que te esfuerces, lo lograrás.", "Con que me avises, basta."]),
      ],
      [L("Llovía; por ___, nos quedamos en casa.", ["ello", "eso"], "neutral.", de="Es regnete; deshalb blieben wir zu Hause."),
       L("¿Qué pasó con ___ de tu viaje?", "lo", "lo de.", de="Was ist aus der Sache mit deiner Reise geworden?"),
       L("De ___ (saberlo), te habría avisado.", "haberlo sabido", "de + haber + Partizip.", de="Hätte ich es gewusst, hätte ich dir Bescheid gesagt."),
       L("¡___ (venir) antes! Ya se fueron todos.", "Haber venido", "Vorwurf.", de="Du hättest früher kommen sollen! Alle sind schon weg."),
       L("Suponiendo que ___ (ser) cierto, ¿qué harías?", "sea", "suponiendo que + Subjuntivo.", de="Angenommen, es stimmt, was würdest du tun?"),
       L("A poco que ___ (tú, practicar), mejorarás.", "practiques", "a poco que.", de="Wenn du nur ein bisschen übst, wirst du besser."),
       A("»Conque te vas« bedeutet …", ["Du gehst also.", "Wenn du nur gehst."], 0, "conque = also."),
       B("Ich stehe am Scheideweg.", ["Estoy", "en", "una", "encrucijada."], "encrucijada.")]),

    K(3, "Politik und Rhetorik", "Reden analysieren, gehobene Konnektoren nutzen, Verschleierung durchschauen.",
      "Die Dominikanische Republik wählt alle vier Jahre Präsident und Parlament am selben Tag im Mai. Wahlkämpfe sind laut: Lautsprecherwagen, Fahnen in Parteifarben, Merengue-Wahlsongs. Der Wahlspruch des Landes, »Dios, Patria y Libertad«, steht auf Wappen und Flagge.",
      [Lek(1, "Die Rede", "g07", """
            Ana | ¿Escuchaste el discurso del candidato anoche? | Hast du gestern Abend die Rede des Kandidaten gehört?
            Daniel | Sí. Es un orador nato. «Queremos trabajo, queremos seguridad, queremos futuro.» | Ja. Er ist ein geborener Redner. »Wir wollen Arbeit, wir wollen Sicherheit, wir wollen Zukunft.«
            Ana | Pura retórica: una anáfora de manual. | Reine Rhetorik: eine Anapher wie aus dem Lehrbuch.
            Daniel | Y luego: «No pedimos favores; exigimos derechos». La gente enloqueció. | Und dann: »Wir bitten nicht um Gefälligkeiten; wir fordern Rechte.« Die Leute sind ausgeflippt.
            Ana | Una antítesis. Sabe apelar a las emociones. | Eine Antithese. Er weiß, wie man an Gefühle appelliert.
            Daniel | Terminó con una pregunta retórica: «¿Acaso no merecemos todos una vida digna?». | Er endete mit einer rhetorischen Frage: »Verdienen wir denn nicht alle ein würdiges Leben?«
            Ana | Y recibió una ovación, claro. La elocuencia enardece a la multitud. | Und bekam natürlich stehenden Beifall. Redegewandtheit heizt die Menge an.
            Daniel | Lo que no dijo es cómo piensa hacerlo. | Was er nicht sagte, ist, wie er es umsetzen will.
            """, ["No pedimos favores; exigimos derechos.", "¿Acaso no merecemos todos una vida digna?", "Eso es pura retórica.", "Apeló a la unidad del país."]),
       Lek(2, "Die Analyse", "g08", """
            Periodista | Los resultados del escrutinio ya son oficiales. | Die Ergebnisse der Auszählung sind jetzt offiziell.
            Analista | Así pues, ningún partido tiene mayoría. Habrá que formar una coalición. | Somit hat keine Partei die Mehrheit. Man wird eine Koalition bilden müssen.
            Periodista | ¿Qué factores explican el resultado? | Welche Faktoren erklären das Ergebnis?
            Analista | Hay tres, a saber: la abstención, el voto joven y la crisis económica. | Es gibt drei, nämlich die Wahlenthaltung, die Stimmen der Jungen und die Wirtschaftskrise.
            Periodista | La abstención fue altísima. | Die Wahlenthaltung war sehr hoch.
            Analista | En efecto, y por ende, la legitimidad del gobierno será limitada. | In der Tat, und folglich wird die Legitimität der Regierung begrenzt sein.
            Periodista | ¿Cree que la coalición durará? | Glauben Sie, die Koalition wird halten?
            Analista | Huelga decir que no será fácil. En todo caso, el electorado ha hablado. | Es versteht sich von selbst, dass es nicht leicht wird. Jedenfalls hat die Wählerschaft gesprochen.
            """, ["Así pues, la propuesta fue rechazada.", "Hay dos opciones, a saber: …", "Huelga decir que …", "En todo caso, habrá que votar."]),
       Lek(3, "Wer ist schuld?", "g09", """
            Luis | ¿Leíste la declaración del ministerio sobre el apagón? | Hast du die Erklärung des Ministeriums zum Stromausfall gelesen?
            Daniel | Sí: «Se cometieron errores en la planificación». ¿Quién los cometió? | Ja: »Bei der Planung wurden Fehler gemacht.« Wer hat sie gemacht?
            Luis | Eso no lo dicen. Eludieron la pregunta en la rueda de prensa. | Das sagen sie nicht. In der Pressekonferenz sind sie der Frage ausgewichen.
            Daniel | Típico. Nadie asume la responsabilidad. | Typisch. Niemand übernimmt die Verantwortung.
            Luis | Ahora buscan un chivo expiatorio: el técnico de turno. | Jetzt suchen sie einen Sündenbock: den diensthabenden Techniker.
            Daniel | Y el ministro se lava las manos. Falta rendición de cuentas. | Und der Minister wäscht seine Hände in Unschuld. Es fehlt an Rechenschaft.
            Luis | Encima dicen que la prensa tergiversó sus palabras. | Obendrein sagen sie, die Presse habe ihre Worte verdreht.
            Daniel | Me suena a cortina de humo. La opacidad solo alimenta la desconfianza. | Klingt für mich nach Ablenkungsmanöver. Undurchsichtigkeit nährt nur das Misstrauen.
            """, ["Se cometieron errores.", "Nadie asumió la responsabilidad.", "Han tergiversado mis palabras.", "Es una cortina de humo."]),
      ],
      [A("»Unidos venceremos, divididos caeremos« enthält …", ["eine Antithese", "eine rhetorische Frage"], 0, "Gegensatz."),
       L("No pedimos caridad, ___ justicia.", "sino", "Antithese.", de="Wir bitten nicht um Almosen, sondern um Gerechtigkeit."),
       L("Es ilegal y, por ___, inaceptable.", "ende", "Folge.", de="Es ist illegal und folglich inakzeptabel."),
       L("___ decir que todos están invitados.", "Huelga", "Selbstverständliches.", de="Es versteht sich von selbst, dass alle eingeladen sind."),
       L("Se ___ (cometer) errores graves.", "cometieron", "se + Plural.", de="Es wurden schwere Fehler gemacht."),
       A("Welcher Satz nennt den Verantwortlichen?", ["Se perdieron los fondos.", "El tesorero perdió los fondos."], 1, "Subjekt."),
       U("Er wich der Frage aus.", ["Eludió la pregunta.", "Evitó la pregunta."], "eludir."),
       B("Niemand übernahm die Verantwortung.", ["Nadie", "asumió", "la", "responsabilidad."], "asumir.")]),

    K(4, "Geschichte und Erinnerung", "Historische Ereignisse erzählen, Erinnerungen weitergeben, Vorausblicke formulieren.",
      "Die Dominikanische Republik feiert zwei Unabhängigkeiten: am 27. Februar 1844 von Haiti und am 16. August 1863 den Beginn des Restaurationskriegs gegen die erneute spanische Herrschaft. Die Diktatur Rafael Trujillos (1930–1961) prägt bis heute das Gedächtnis vieler Familien. Ältere Menschen erzählen gern von »aquellos tiempos«.",
      [Lek(1, "Der Restaurationskrieg", "g10", """
            Guía | Estamos en Santiago, cuna de la Restauración. | Wir sind in Santiago, der Wiege der Restauration.
            Daniel | ¿Restauración de qué? | Restauration wovon?
            Guía | De la independencia. En 1861 el país fue anexionado a España. Terminada la anexión, se restauró la soberanía. | Der Unabhängigkeit. 1861 wurde das Land an Spanien angegliedert. Nach dem Ende der Annexion wurde die Souveränität wiederhergestellt.
            Daniel | ¿Y cómo empezó la contienda? | Und wie begann der Kampf?
            Guía | En 1863 los campesinos se sublevaron. Proclamada la guerra, se extendió por todo el Cibao. | 1863 erhoben sich die Bauern. Nachdem der Krieg ausgerufen war, breitete er sich im ganzen Cibao aus.
            Daniel | ¿Y cuándo terminó? | Und wann endete er?
            Guía | En 1865. Retiradas las tropas españolas, el país volvió a ser libre. Fue una verdadera gesta. | 1865. Nachdem die spanischen Truppen abgezogen waren, war das Land wieder frei. Es war eine wahre Heldentat.
            Daniel | Dicho esto, entiendo por qué aquí hay tantas calles con nombres de próceres. | Wenn das so ist, verstehe ich, warum es hier so viele Straßen mit Namen von Nationalhelden gibt.
            """, ["Terminada la guerra, …", "Una vez firmado el tratado, …", "Dicho esto, pasemos al siguiente punto.", "Fue una verdadera gesta."],
            notiz="Das Monumento a los Héroes de la Restauración in Santiago erinnert an diesen Krieg. Jahreszahlen bitte bei Bedarf nachprüfen, siehe Hinweise."),
       Lek(2, "Die Erzählungen der Großmutter", "g11", """
            Abuela | Te lo vengo diciendo desde que llegaste: tienes que conocer el campo. | Das sage ich dir, seit du angekommen bist: Du musst das Land kennenlernen.
            Daniel | Ya, doña Rosa. Cuénteme cómo era en aquel entonces. | Ja, Doña Rosa. Erzählen Sie mir, wie es damals war.
            Abuela | Mis abuelos vivían en un bohío. No había luz; dábamos por hecho que la vida era así. | Meine Großeltern lebten in einer Strohhütte. Es gab keinen Strom; wir hielten es für selbstverständlich, dass das Leben so war.
            Daniel | ¿Añora aquellos tiempos? | Sehnen Sie sich nach jenen Zeiten?
            Abuela | A veces. Una vez se perdió mi hermano en el monte y ya lo dábamos por perdido. | Manchmal. Einmal ging mein Bruder im Wald verloren, und wir hatten ihn schon verloren gegeben.
            Daniel | ¿Y qué pasó? | Und was geschah?
            Abuela | Volvió a los tres días, con una gallina. Mi madre llegó a decir que era un milagro. | Er kam nach drei Tagen zurück, mit einem Huhn. Meine Mutter ging so weit, es ein Wunder zu nennen.
            Daniel | Tengo apuntadas ya diez historias suyas. Habría que legarlas a sus nietos. | Ich habe schon zehn Ihrer Geschichten aufgeschrieben. Man sollte sie Ihren Enkeln hinterlassen.
            """, ["Te lo vengo diciendo desde hace años.", "Lo daban por perdido.", "Tengo escritas tres historias.", "En aquel entonces no había luz."],
            notiz="»Bohío« kommt aus dem Taíno und bezeichnet eine einfache Hütte mit Strohdach."),
       Lek(3, "Was später kommen sollte", "g12", """
            Profesora | Hoy hablamos de un día clave: el 30 de mayo de 1961. | Heute sprechen wir über einen Schlüsseltag: den 30. Mai 1961.
            Daniel | El ajusticiamiento de Trujillo, ¿verdad? | Die Tötung Trujillos, oder?
            Profesora | Exacto. Aquella noche nadie sabía que el régimen iba a caer tan pronto. | Genau. In jener Nacht wusste niemand, dass das Regime so bald fallen würde.
            Daniel | ¿Y qué pasó después? | Und was geschah danach?
            Profesora | Meses más tarde, la familia del dictador abandonaría el país. Y en 1962 habría elecciones libres. | Monate später sollte die Familie des Diktators das Land verlassen. Und 1962 sollte es freie Wahlen geben.
            Daniel | Ganó Juan Bosch, que años después sería también un gran escritor reconocido. | Juan Bosch gewann, der Jahre später auch als großer Schriftsteller anerkannt werden sollte.
            Profesora | Bueno, ya era escritor antes. Pero su nombre pasó a la posteridad por ambas cosas. | Nun, Schriftsteller war er schon vorher. Aber sein Name ging für beides in die Geschichte ein.
            Daniel | Su legado perdura. Es importante cuidar la memoria histórica. | Sein Vermächtnis besteht fort. Es ist wichtig, das historische Gedächtnis zu pflegen.
            """, ["Años más tarde, sería presidente.", "Nadie sabía que iba a cambiar todo.", "Su nombre pasó a la posteridad.", "Su legado perdura hasta hoy."],
            notiz="Juan Bosch wurde im Dezember 1962 gewählt und im September 1963 durch einen Putsch gestürzt. Er war schon vor seiner Präsidentschaft ein bekannter Erzähler."),
      ],
      [L("___ (terminar) la guerra, se firmó la paz.", "Terminada", "absolutes Partizip.", de="Nach dem Krieg wurde Frieden geschlossen."),
       L("Una vez ___ (aprobar) la ley, entrará en vigor.", "aprobada", "passt zu la ley.", de="Sobald das Gesetz verabschiedet ist, tritt es in Kraft."),
       L("Te lo ___ (venir) diciendo desde hace meses.", "vengo", "venir + Gerundio.", de="Das sage ich dir schon seit Monaten."),
       L("Tengo ___ (leer) dos libros suyos.", "leídos", "tener + Partizip angepasst.", de="Ich habe zwei Bücher von ihm gelesen."),
       L("Años más tarde, ___ (ser) presidente.", "sería", "Zukunft in der Vergangenheit.", de="Jahre später sollte er Präsident werden."),
       A("»Nadie sabía que iba a ganar« zeigt …", ["die Sicht der Beteiligten damals", "einen Wunsch"], 0, "ir a im imperfecto."),
       A("Was bedeutet »lo dieron por muerto«?", ["Man hielt ihn für tot.", "Man tötete ihn."], 0, "dar por + Partizip."),
       B("Sein Vermächtnis besteht bis heute fort.", ["Su", "legado", "perdura", "hasta", "hoy."], "perdurar.")]),

    K(5, "Kunst und Kritik", "Kunstwerke beschreiben, Filme besprechen, Konzerte bewerten.",
      "Die Zona Colonial von Santo Domingo hat zahlreiche Galerien, das Museo de Arte Moderno liegt an der Plaza de la Cultura. Dominikanische Malerei verbindet europäische, afrikanische und indigene Einflüsse, oft in kräftigen Farben. Das Filmschaffen ist seit einem Filmförderungsgesetz von 2010 stark gewachsen.",
      [Lek(1, "In der Galerie", "g13", """
            Carmen | ¿Qué te parece la exposición? | Wie findest du die Ausstellung?
            Daniel | De lo más original. Mira estos lienzos: los trazos son sumamente expresivos. | Äußerst originell. Schau dir diese Leinwände an: Die Striche sind höchst ausdrucksstark.
            Carmen | Es una artista de vanguardia. Mezcla lo abstracto con símbolos taínos. | Sie ist eine Avantgarde-Künstlerin. Sie mischt Abstraktes mit Taíno-Symbolen.
            Daniel | Los tres cuadros del fondo son a cual más impresionante. | Die drei Bilder hinten sind eins beeindruckender als das andere.
            Carmen | A mí ese me parece harto pretencioso. | Mir erscheint das da reichlich prätentiös.
            Daniel | ¿En serio? Con pocas pinceladas consigue muchísimo. | Wirklich? Mit wenigen Pinselstrichen erreicht sie sehr viel.
            Carmen | Bueno, sobre gustos no hay nada escrito. | Na ja, über Geschmack lässt sich nicht streiten.
            Daniel | Eso sí. Pero no me digas que no es una obra excelente. | Das stimmt. Aber sag mir nicht, dass es kein ausgezeichnetes Werk ist.
            """, ["La exposición es de lo más original.", "Es un trabajo sumamente delicado.", "Los cuadros son a cual más bello.", "Sobre gustos no hay nada escrito."],
            notiz="»Excelente« steigert man nicht: »muy excelente« klingt falsch."),
       Lek(2, "Eine Filmkritik", "g14", """
            Luis | ¿Qué tal la película de anoche? | Wie war der Film gestern Abend?
            Daniel | El reparto es excelente, pero el guion es flojo. | Die Besetzung ist ausgezeichnet, aber das Drehbuch ist schwach.
            Luis | La crítica de cine en el periódico decía lo mismo. | Die Filmkritik in der Zeitung sagte dasselbe.
            Daniel | El ritmo narrativo decae a la mitad. Y el constante ir y venir entre épocas cansa. | Das Erzähltempo lässt in der Mitte nach. Und das ständige Hin und Her zwischen den Epochen ermüdet.
            Luis | ¿Y el argumento central? | Und die Haupthandlung?
            Daniel | Demasiado previsible. Aunque el final es conmovedor. | Zu vorhersehbar. Obwohl das Ende bewegend ist.
            Luis | Para ser su primer largometraje, no está mal. | Für seinen ersten Spielfilm ist das nicht schlecht.
            Daniel | Es verdad. Y su mirar sobre la ciudad es muy personal. | Das stimmt. Und sein Blick auf die Stadt ist sehr persönlich.
            """, ["El guion es flojo.", "El ritmo narrativo decae.", "El constante ir y venir cansa.", "Es su primer largometraje."]),
       Lek(3, "Nach dem Konzert", "g15", """
            Ana | ¡Qué concierto! La sala de conciertos estaba llena. | Was für ein Konzert! Der Konzertsaal war voll.
            Daniel | Con un aforo de mil personas, y no quedaba ni un asiento. | Bei einer Kapazität von tausend Personen, und es war kein Platz mehr frei.
            Ana | La pianista tocó con un virtuosismo asombroso. Fue una interpretación atrevida. | Die Pianistin spielte mit erstaunlicher Virtuosität. Es war eine gewagte Interpretation.
            Daniel | Al principio el público estaba desconfiado, pero terminó con una ovación de pie. | Anfangs war das Publikum misstrauisch, aber es endete mit stehenden Ovationen.
            Ana | El tenor desafinó un poquito en la segunda parte. | Der Tenor sang im zweiten Teil ein bisschen falsch.
            Daniel | Sí, pero estaba cansado; el estreno fue ayer. | Ja, aber er war müde; die Premiere war gestern.
            Ana | Mi vecino, que es muy leído y muy callado, dijo una sola frase: «Inolvidable». | Mein Nachbar, der sehr belesen und sehr schweigsam ist, sagte nur einen Satz: »Unvergesslich.«
            Daniel | Viniendo de él, eso es mucho. Le estoy muy agradecido por las entradas. | Von ihm ist das viel. Ich bin ihm sehr dankbar für die Karten.
            """, ["Es una persona muy leída.", "Fue una interpretación atrevida.", "El público es desconfiado con lo nuevo.", "Le estoy muy agradecido."]),
      ],
      [L("La exposición es ___ lo más interesante.", "de", "de lo más.", de="Die Ausstellung ist äußerst interessant."),
       L("Es un tema ___ delicado. (äußerst)", ["sumamente", "harto"], "gehobene Steigerung.", de="Das ist ein höchst heikles Thema."),
       A("Welche Form ist falsch?", ["muy excelente", "sumamente bello"], 0, "absolutes Adjektiv."),
       L("___ viajar abre la mente.", "El", "Infinitiv als Nomen.", de="Reisen erweitert den Horizont."),
       L("Me molesta su constante ___ (quejarse).", "quejarse", "Infinitiv als Nomen.", de="Mich stört sein ständiges Jammern."),
       L("Es una mujer muy ___. (belesen)", "leída", "aktive Bedeutung.", de="Sie ist eine sehr belesene Frau."),
       A("»La película es aburrida« heißt …", ["Der Film ist langweilig.", "Der Film langweilt sich."], 0, "ser."),
       B("Das Drehbuch ist schwach.", ["El", "guion", "es", "flojo."], "flojo.")]),
]
