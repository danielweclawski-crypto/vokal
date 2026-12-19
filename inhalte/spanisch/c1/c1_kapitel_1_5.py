# C1, Kapitel 1 bis 5: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(1, "Sprache und Identität", "Über Sprache, Zugehörigkeit und kulturelle Nuancen sprechen.",
      "Jedes Land ist stolz auf sein Spanisch, und überall klingt es etwas anders: In der Karibik verschluckt man oft das »s«, in Argentinien und Uruguay sagt man »vos« statt »tú«, in Mexiko ist die Aussprache eher deutlich. Wer als Ausländer Spanisch spricht, bekommt viel Anerkennung. Fragen wie »¿Y tú de dónde eres?« sind Neugier, keine Ausgrenzung.",
      [Lek(1, "Wann ist man angekommen?", "g01", """
            Ana | Daniel, ¿te sientes ya de aquí? | Daniel, fühlst du dich schon von hier?
            Daniel | A veces sí. El otro día me di cuenta de que pensaba en español. | Manchmal schon. Neulich merkte ich, dass ich auf Spanisch dachte.
            Ana | ¡Eso es buena señal! Mi abuela dice que ya tienes un deje del Cibao. | Das ist ein gutes Zeichen! Meine Großmutter sagt, du hast schon einen Anklang aus dem Cibao.
            Daniel | Siento que me falta mucho todavía. Hay matices que no percibo. | Ich habe das Gefühl, dass mir noch viel fehlt. Es gibt Nuancen, die ich nicht wahrnehme.
            Ana | Siento que lo veas así. Hablas mejor de lo que crees. | Schade, dass du das so siehst. Du sprichst besser, als du glaubst.
            Daniel | Gracias. Intuyo que la lengua es lo que más une aquí. | Danke. Ich ahne, dass die Sprache hier am meisten verbindet.
            Ana | Claro, es una seña de identidad. Y tú ya formas parte de esto. | Klar, sie ist ein Erkennungszeichen. Und du gehörst schon dazu.
            Daniel | Entonces dile a tu abuela que me enseñe más palabras del campo. | Dann sag deiner Großmutter, sie soll mir mehr Wörter vom Land beibringen.
            """, ["Me di cuenta de que pensaba en español.", "Siento que me falta mucho.", "Siento que lo veas así.", "Dile que me enseñe más."],
            notiz="Achte auf die zwei »siento que«: einmal »ich habe das Gefühl« (Indikativ), einmal »schade, dass« (Subjuntivo)."),
       Lek(2, "Vorurteile", "g02", """
            Luis | ¿Alguna vez te has sentido extranjero aquí? | Hast du dich hier je als Ausländer gefühlt?
            Daniel | Al principio, sí. El hecho de que fuera rubio llamaba la atención. | Am Anfang schon. Dass ich blond bin, fiel auf.
            Luis | Ja, ja. Y seguro te cobraban más en el mercado. | Haha. Und bestimmt hat man dir auf dem Markt mehr berechnet.
            Daniel | ¡A veces! Pero que hable español cambió mucho. Ahora soy uno más. | Manchmal! Aber dass ich Spanisch spreche, hat viel verändert. Jetzt gehöre ich dazu.
            Luis | Hay muchos estereotipos sobre los alemanes: puntuales, serios… | Es gibt viele Klischees über Deutsche: pünktlich, ernst …
            Daniel | Y sobre los caribeños también. Que alguien sea alegre no significa que no trabaje. | Und über Karibikbewohner auch. Dass jemand fröhlich ist, heißt nicht, dass er nicht arbeitet.
            Luis | Exacto. La convivencia nos enriquece a todos. | Genau. Das Zusammenleben bereichert uns alle.
            Daniel | El choque cultural fue fuerte, pero hoy no cambiaría nada. | Der Kulturschock war heftig, aber heute würde ich nichts ändern.
            """, ["El hecho de que fuera extranjero llamaba la atención.", "Que hable español cambió mucho.", "Ahora soy uno más.", "Que sea alegre no significa que no trabaje."]),
       Lek(3, "Wörter, die es nur hier gibt", "g03", """
            Carmen | ¿Cuál es la palabra más rara que hayas aprendido aquí? | Was ist das seltsamste Wort, das du hier gelernt hast?
            Daniel | «Guagua». Al principio pensé que hablaban de un perro. | »Guagua«. Anfangs dachte ich, man redet von einem Hund.
            Carmen | ¡Ja! Es un regionalismo. En Chile «guagua» es un bebé. | Haha! Das ist ein Regionalausdruck. In Chile ist »guagua« ein Baby.
            Daniel | Eres la única que me explica estas cosas con paciencia. | Du bist die Einzige, die mir diese Dinge geduldig erklärt.
            Carmen | Es que la jerga de los jóvenes es difícil hasta para mí. | Der Slang der Jugendlichen ist sogar für mich schwer.
            Daniel | Y los chistes con doble sentido… nunca los capto. | Und die doppeldeutigen Witze … die verstehe ich nie.
            Carmen | No los tomes en sentido literal. Es lo más difícil que hay en un idioma. | Nimm sie nicht wörtlich. Das ist das Schwierigste an einer Sprache.
            Daniel | Pues este es el país más divertido que haya conocido jamás. | Na ja, das ist das lustigste Land, das ich je kennengelernt habe.
            """, ["Es la palabra más rara que haya aprendido.", "Eres la única que me lo explica.", "No lo tomes en sentido literal.", "Es el país más divertido que haya conocido jamás."],
            notiz="Die Wortbedeutungen wechseln von Land zu Land: »guagua« ist in der Karibik der Bus, in den Anden ein Baby. Im Basiskurs steht dafür »autobús«."),
      ],
      [L("Dice que ___ (tú, venir) mañana. (Aufforderung)", "vengas", "auffordern → Subjuntivo.", de="Er sagt, du sollst morgen kommen."),
       L("Siento que no ___ (tú, poder) venir. (bedaure)", "puedas", "bedauern → Subjuntivo.", de="Schade, dass du nicht kommen kannst."),
       L("El hecho de que ___ (tú, vivir) aquí te ayuda.", "vivas", "el hecho de que + Subjuntivo.", de="Dass du hier lebst, hilft dir."),
       L("Es lo mejor que ___ (yo, comer) jamás.", "haya comido", "Superlativ + jamás.", de="Das ist das Beste, was ich je gegessen habe."),
       A("»Ich spüre, dass er nervös ist.«", ["Siento que está nervioso.", "Siento que esté nervioso."], 0, "wahrnehmen → Indikativ."),
       A("»Dass es teuer ist, heißt nicht, dass es gut ist.«", ["Que sea caro no significa que sea bueno.", "Que es caro no significa que es bueno."], 0, "beide Subjuntivo."),
       U("Du bist der Einzige, der mich versteht.", ["Eres el único que me entiende.", "Eres el único que me entienda."], "Indikativ oder Subjuntivo."),
       B("Ich gehöre zu zwei Kulturen.", ["Pertenezco", "a", "dos", "culturas."], "pertenecer a.")]),

    K(2, "Wirtschaft und Arbeitswelt", "Wirtschaftsthemen verstehen, Bedingungen verhandeln, Prognosen einordnen.",
      "Tourismus, Rücküberweisungen aus dem Ausland, Freihandelszonen und Landwirtschaft tragen die dominikanische Wirtschaft. Ein großer Teil der Menschen arbeitet informell: als Straßenverkäufer, Motorradtaxifahrer oder in kleinen Läden. Viele gründen kleine Geschäfte, oft mit Familienkrediten.",
      [Lek(1, "Über die Runden kommen", "g04", """
            Luis | Si bien la economía crece, mucha gente no llega a fin de mes. | Zwar wächst die Wirtschaft, aber viele Leute kommen nicht über die Runden.
            Daniel | ¿Por qué? Los sueldos subieron el año pasado. | Warum? Die Löhne sind letztes Jahr gestiegen.
            Luis | Pese a que subieron, la inflación se comió los aumentos. | Obwohl sie gestiegen sind, hat die Inflation die Erhöhungen aufgefressen.
            Daniel | Entonces el poder adquisitivo bajó. | Dann ist die Kaufkraft gesunken.
            Luis | Exacto. Y por más que ahorres, todo está más caro. | Genau. Und so viel du auch sparst, alles ist teurer.
            Daniel | ¿Y las remesas ayudan? | Und helfen die Geldsendungen aus dem Ausland?
            Luis | Muchísimo. Sostienen a familias enteras, y eso que la mayoría trabaja en la economía informal. | Sehr. Sie tragen ganze Familien, und dabei arbeiten die meisten in der Schattenwirtschaft.
            Daniel | Aun cuando el crecimiento siga, la desigualdad no desaparecerá sola. | Selbst wenn das Wachstum anhält, verschwindet die Ungleichheit nicht von allein.
            """, ["Si bien la economía crece, …", "Pese a que subieron, …", "Por más que ahorres, …", "Aun cuando siga el crecimiento, …"]),
       Lek(2, "Ein eigenes Geschäft", "g05", """
            Carmen | Quiero abrir una cafetería. ¿Me ayudas a pensar? | Ich will ein Café eröffnen. Hilfst du mir beim Nachdenken?
            Daniel | ¡Claro! ¿Cómo lo vas a financiar? | Klar! Wie willst du es finanzieren?
            Carmen | El banco me da un préstamo a condición de que tenga un socio. | Die Bank gibt mir einen Kredit unter der Bedingung, dass ich einen Teilhaber habe.
            Daniel | Yo podría ser tu socio, siempre y cuando no tenga que madrugar. | Ich könnte dein Teilhaber sein, sofern ich nicht früh aufstehen muss.
            Carmen | ¡Ja! Como te duermas, te despido. | Haha! Wenn du verschläfst, fliegst du raus.
            Daniel | Hablando en serio: ¿has calculado la rentabilidad? | Im Ernst: Hast du die Rentabilität berechnet?
            Carmen | Sí. Salvo que haya una crisis, en dos años saldo la deuda. | Ja. Außer es gibt eine Krise, begleiche ich in zwei Jahren die Schulden.
            Daniel | Me gusta. De no ser por tu entusiasmo, no me arriesgaría. | Gefällt mir. Ohne deine Begeisterung würde ich das Risiko nicht eingehen.
            """, ["A condición de que tenga un socio.", "Siempre y cuando no tenga que madrugar.", "¡Como te duermas, te despido!", "De no ser por tu entusiasmo, …"]),
       Lek(3, "Prognosen", "g06", """
            Locutora | Según las previsiones del banco central, la economía crecería un cinco por ciento. | Laut den Prognosen der Zentralbank soll die Wirtschaft um fünf Prozent wachsen.
            Daniel | ¿Lo oíste? Suena optimista. | Hast du das gehört? Klingt optimistisch.
            Luis | Espera. El sector turístico generaría casi la mitad. | Warte. Die Tourismusbranche soll fast die Hälfte erzeugen.
            Locutora | Las exportaciones se habrían duplicado en los últimos diez años. | Die Exporte sollen sich in den letzten zehn Jahren verdoppelt haben.
            Daniel | ¿Y el desempleo? | Und die Arbeitslosigkeit?
            Luis | Ronda el seis por ciento, pero las cifras oficiales no incluyen el trabajo informal. | Sie liegt bei etwa sechs Prozent, aber die offiziellen Zahlen erfassen die informelle Arbeit nicht.
            Daniel | Entonces hay que tomar los datos con reservas. | Dann muss man die Daten mit Vorsicht genießen.
            Luis | Exacto. A corto plazo hay auge, pero a largo plazo nadie sabe si vendrá una recesión. | Genau. Kurzfristig gibt es einen Boom, aber langfristig weiß niemand, ob eine Rezession kommt.
            """, ["La economía crecería un cinco por ciento.", "Se habrían duplicado.", "Ronda el seis por ciento.", "A largo plazo, nadie sabe."],
            notiz="Die Zahlen im Dialog sind Beispielwerte, keine aktuellen Wirtschaftsdaten."),
      ],
      [L("Si ___ es caro, la calidad es buena.", "bien", "si bien.", de="Zwar ist es teuer, aber die Qualität ist gut."),
       L("Por más que lo ___ (yo, intentar), no lo consigo.", "intente", "por más que + Subjuntivo.", de="So sehr ich es auch versuche, ich schaffe es nicht."),
       L("Como ___ (tú, llegar) tarde otra vez, me enfado. (Drohung)", "llegues", "como + Subjuntivo.", de="Wenn du noch mal zu spät kommst, werde ich sauer."),
       L("De no ser ___ ti, habría fracasado.", "por", "de no ser por.", de="Ohne dich wäre ich gescheitert."),
       A("»Die Exporte sollen gestiegen sein.« (Presse)", ["Las exportaciones habrían aumentado.", "Las exportaciones aumentarán."], 0, "Konditional = soll."),
       A("Welche Konjunktion verlangt den Indikativ?", ["si bien", "a condición de que"], 0, "si bien + Indikativ."),
       U("Er kam zu spät, und dabei war er früh losgefahren.", ["Llegó tarde, y eso que salió temprano.", "Llegó tarde, y eso que había salido temprano."], "y eso que."),
       B("Viele Familien kommen nicht über die Runden.", ["Muchas", "familias", "no", "llegan", "a", "fin", "de", "mes."], "llegar a fin de mes.")]),

    K(3, "Presse und öffentliche Meinung", "Zeitungssprache verstehen, Gerüchte und Fakten auseinanderhalten.",
      "Die großen Tageszeitungen erscheinen in den Hauptstädten, viele Menschen lesen sie online. Politische Satire im Fernsehen und in sozialen Netzwerken ist beliebt. Wie überall gilt: Schlagzeilen sind verkürzt, und der Konditional (»habría«) zeigt, dass etwas nicht bestätigt ist.",
      [Lek(1, "Schlagzeilen lesen", "g07", """
            Daniel | Mira este titular: «Tras la aprobación de la reforma, protestas en la capital». | Schau dir diese Schlagzeile an: »Nach Verabschiedung der Reform Proteste in der Hauptstadt«.
            Ana | Es el típico estilo de la prensa: todo con sustantivos. | Das ist der typische Pressestil: alles mit Nomen.
            Daniel | Y aquí: «La entrada en vigor de las nuevas medidas, prevista para enero». | Und hier: »Das Inkrafttreten der neuen Maßnahmen, vorgesehen für Januar«.
            Ana | O sea, que las medidas empiezan a aplicarse en enero. | Also werden die Maßnahmen ab Januar angewandt.
            Daniel | ¿Y esto? «Se registró una subida del diez por ciento en el precio del combustible.» | Und das? »Es wurde ein Anstieg des Treibstoffpreises um zehn Prozent verzeichnet.«
            Ana | Que la gasolina está más cara. Así de simple. | Dass Benzin teurer ist. So einfach.
            Daniel | ¿Y la puesta en marcha del metro de Santiago? | Und die Inbetriebnahme der Metro in Santiago?
            Ana | Eso lleva años en los titulares. ¡Ojalá sea pronto! | Das steht seit Jahren in den Schlagzeilen. Hoffentlich bald!
            """, ["Tras la aprobación de la reforma, …", "La entrada en vigor de las medidas.", "Se registró una subida.", "La puesta en marcha del metro."],
            notiz="Ob und wann bestimmte Bauprojekte fertig werden, ändert sich. Der Dialog ist ein Beispiel."),
       Lek(2, "Gerüchte", "g08", """
            Luis | ¿Leíste la columna de opinión de hoy? Se rumorea que el ministro va a dimitir. | Hast du die heutige Kolumne gelesen? Man munkelt, der Minister tritt zurück.
            Daniel | ¿Por el escándalo de los contratos? | Wegen des Skandals um die Verträge?
            Luis | Sí. Se dice que el escándalo salpicó a medio gobierno. | Ja. Es heißt, der Skandal habe die halbe Regierung mit hineingezogen.
            Daniel | Bueno, se dicen muchas cosas. ¿Qué dice el editorial? | Na ja, es wird viel erzählt. Was sagt der Leitartikel?
            Luis | Pide que se investigue todo. Y se espera que el presidente hable mañana. | Er fordert, dass alles untersucht wird. Und man erwartet, dass der Präsident morgen spricht.
            Daniel | ¿Salió en portada? | Stand es auf der Titelseite?
            Luis | Claro. Y se prevé que la tirada de hoy se agotará. | Natürlich. Und es wird erwartet, dass die heutige Auflage ausverkauft sein wird.
            Daniel | Se busca a los responsables, pero se sabe poco. Esperemos. | Die Verantwortlichen werden gesucht, aber man weiß wenig. Warten wir ab.
            """, ["Se rumorea que va a dimitir.", "Se dice que salpicó al gobierno.", "Se espera que hable mañana.", "Se prevé que se agotará."]),
       Lek(3, "Wer sagt was?", "g09", """
            Carmen | Al parecer, el incendio del mercado fue provocado. | Anscheinend wurde der Brand auf dem Markt gelegt.
            Daniel | ¿Quién lo dice? | Wer sagt das?
            Carmen | Fuentes cercanas a la policía. El presunto autor ya fue detenido. | Der Polizei nahestehende Kreise. Der mutmaßliche Täter wurde schon festgenommen.
            Daniel | ¿Y qué dice él? | Und was sagt er?
            Carmen | Negó que hubiera estado allí. Su abogado alegó que tiene coartada. | Er bestritt, dort gewesen zu sein. Sein Anwalt führte an, er habe ein Alibi.
            Daniel | Entonces la versión oficial no está clara. | Dann ist die offizielle Darstellung nicht klar.
            Carmen | No. Supuestamente, había cámaras, pero no funcionaban. | Nein. Angeblich gab es Kameras, aber sie funktionierten nicht.
            Daniel | Habrá que esperar a que se confirme. Hay que tomarlo todo con reservas. | Man muss abwarten, bis es bestätigt wird. Man muss alles mit Vorsicht genießen.
            """, ["Al parecer, …", "El presunto autor fue detenido.", "Negó que hubiera estado allí.", "Supuestamente, …"],
            notiz="»la coartada« = das Alibi."),
      ],
      [L("aprobar → la ___", "aprobación", "Nominalstil.", de="die Verabschiedung"),
       L("___ la reunión, hubo una rueda de prensa. (nach)", "Tras", "tras = nach.", de="Nach der Sitzung gab es eine Pressekonferenz."),
       L("Se espera que el gobierno ___ (actuar) pronto.", "actúe", "se espera que + Subjuntivo.", de="Man hofft, dass die Regierung bald handelt."),
       L("Negó que ___ (él, recibir) dinero.", "hubiera recibido", "negar que + Subjuntivo.", de="Er bestritt, Geld erhalten zu haben."),
       A("»Zwei Verdächtige werden gesucht.«", ["Se busca a dos sospechosos.", "Se buscan a dos sospechosos."], 0, "a + Person → Einzahl."),
       A("»mutmaßlich« heißt …", ["presunto", "supuesto que"], 0, "presunto."),
       U("Anscheinend ist der Flug gestrichen.", ["Al parecer, el vuelo está cancelado.", "Al parecer, han cancelado el vuelo."], "al parecer."),
       B("Die Regierung dementierte die Nachricht.", ["El", "gobierno", "desmintió", "la", "noticia."], "desmentir.")]),

    K(4, "Umwelt und Wissenschaft", "Über Natur, Klima und Studien sprechen, Ursachen und Folgen darlegen.",
      "Lateinamerika gehört zu den artenreichsten Regionen der Welt: Amazonas-Regenwald, Anden, Galápagos, Korallenriffe und Mangroven. Wiederkehrende Themen sind Abholzung, Gletscherschwund in den Anden, Hurrikane in der Karibik und Sargassum-Algen an den Stränden. Viele Gemeinden engagieren sich für Aufforstung und saubere Strände.",
      [Lek(1, "Die Mangroven schützen", "g10", """
            Guía | Esta reserva natural se creó con el fin de proteger los manglares. | Dieses Naturschutzgebiet wurde geschaffen, um die Mangroven zu schützen.
            Daniel | ¿Por qué son tan importantes? | Warum sind sie so wichtig?
            Guía | Protegen la costa de la erosión y aquí viven especies en peligro de extinción. | Sie schützen die Küste vor Erosion, und hier leben vom Aussterben bedrohte Arten.
            Ana | ¿Como el manatí? | Wie die Seekuh?
            Guía | Exacto. Durante años hubo deforestación; de ahí que el ecosistema sea tan frágil. | Genau. Jahrelang wurde abgeholzt; daher ist das Ökosystem so empfindlich.
            Daniel | ¿Y qué se hace ahora? | Und was wird jetzt getan?
            Guía | Se plantan árboles a fin de que la costa se recupere. Y se educa a los niños. | Es werden Bäume gepflanzt, damit sich die Küste erholt. Und die Kinder werden aufgeklärt.
            Ana | Preservar esto es responsabilidad de todos. | Das zu bewahren ist die Verantwortung aller.
            """, ["Con el fin de proteger los manglares.", "De ahí que sea tan frágil.", "A fin de que la costa se recupere.", "Preservar esto es responsabilidad de todos."]),
       Lek(2, "Hurrikansaison", "g11", """
            Luis | ¿Te acuerdas del ciclón del año pasado? | Erinnerst du dich an den Wirbelsturm letztes Jahr?
            Daniel | Claro. Llovió tanto que se inundó todo el barrio. | Klar. Es regnete so viel, dass das ganze Viertel überflutet wurde.
            Luis | Y el viento era tan fuerte que arrancó los techos de zinc. | Und der Wind war so stark, dass er die Zinkdächer abriss.
            Daniel | La situación se agravó de tal modo que hubo que evacuar la costa. | Die Lage verschlimmerte sich derart, dass die Küste evakuiert werden musste.
            Luis | Con el calentamiento global, la temporada ciclónica es cada vez más intensa. | Mit der Erderwärmung wird die Hurrikansaison immer heftiger.
            Daniel | Y sube el nivel del mar. Además llega tanto sargazo que algunas playas cierran. | Und der Meeresspiegel steigt. Außerdem kommt so viel Sargassum, dass einige Strände schließen.
            Luis | No es tan grave que no podamos hacer nada: energía renovable, menos emisiones… | Es ist nicht so schlimm, dass wir nichts tun könnten: erneuerbare Energie, weniger Emissionen …
            Daniel | Tienes razón. Hay que actuar ya. | Du hast recht. Man muss jetzt handeln.
            """, ["Llovió tanto que se inundó todo.", "Era tan fuerte que arrancó los techos.", "De tal modo que hubo que evacuar.", "No es tan grave que no podamos hacer nada."]),
       Lek(3, "Eine neue Studie", "g12", """
            Investigadora | Nuestro estudio demuestra que, a medida que sube la temperatura del mar, mueren los corales. | Unsere Studie zeigt, dass mit steigender Meerestemperatur die Korallen sterben.
            Periodista | ¿Es un hallazgo nuevo? | Ist das eine neue Erkenntnis?
            Investigadora | No tanto. Más bien confirma lo que se sospechaba. | Nicht wirklich. Es bestätigt eher, was man vermutete.
            Periodista | ¿Y en comparación con otros países del Caribe? | Und im Vergleich zu anderen Ländern der Karibik?
            Investigadora | La situación es peor de lo que pensábamos, pero las diferencias no son significativas. | Die Lage ist schlimmer, als wir dachten, aber die Unterschiede sind nicht signifikant.
            Periodista | ¿Qué tamaño tiene la muestra? | Wie groß ist die Stichprobe?
            Investigadora | Analizamos más arrecifes de los que se habían estudiado nunca. El margen de error es pequeño. | Wir haben mehr Riffe untersucht als je zuvor. Die Fehlertoleranz ist gering.
            Periodista | ¿Y qué concluyen? | Und zu welchem Schluss kommen Sie?
            Investigadora | Que hay que reducir la contaminación cuanto antes. | Dass man die Verschmutzung so schnell wie möglich verringern muss.
            """, ["A medida que sube la temperatura, …", "Más bien confirma …", "Es peor de lo que pensábamos.", "El estudio concluye que …"],
            notiz="»el arrecife« = das Riff."),
      ],
      [L("Se creó el parque con el fin ___ proteger las aves.", "de", "con el fin de.", de="Der Park wurde geschaffen, um die Vögel zu schützen."),
       L("No llueve; de ahí que el río ___ (estar) seco.", "esté", "de ahí que + Subjuntivo.", de="Es regnet nicht; daher ist der Fluss trocken."),
       L("Hacía ___ calor que nadie dormía.", "tanto", "tanto + Nomen.", de="Es war so heiß, dass niemand schlief."),
       L("Es más difícil de lo ___ parece.", "que", "de lo que.", de="Es ist schwieriger, als es aussieht."),
       A("»In dem Maße, wie die Stadt wächst …«", ["A medida que crece la ciudad, …", "A la medida que crece la ciudad, …"], 0, "a medida que."),
       A("»Es ist nicht so teuer, dass wir es nicht kaufen könnten.«", ["No es tan caro que no podamos comprarlo.", "No es tan caro que no podemos comprarlo."], 0, "verneint → Subjuntivo."),
       U("Er ist nicht faul, eher müde.", ["No es perezoso, más bien está cansado.", "No es vago, más bien está cansado."], "más bien."),
       B("Die Seekuh ist vom Aussterben bedroht.", ["El", "manatí", "está", "en", "peligro", "de", "extinción."], "en peligro de extinción.")]),

    K(5, "Recht und Verwaltung", "Den richtigen Ton treffen, Vorschriften verstehen, mit Anwalt und Notar sprechen.",
      "Vor Behörden und Gerichten spricht man formell und mit »usted«. Ältere Menschen werden respektvoll mit »don« oder »doña« und dem Vornamen angesprochen. Viele Verträge (Kauf, Miete) werden vor einem Notar unterschrieben. Wichtig: Lies das Kleingedruckte und lass dir bei Bedarf eine Übersetzung geben.",
      [Lek(1, "Duzen oder siezen?", "g13", """
            Daniel | Doña Carmen, ¿cómo está usted? | Doña Carmen, wie geht es Ihnen?
            Doña Carmen | Muy bien, mijo. Pero trátame de tú, que ya somos vecinos de años. | Sehr gut, mein Junge. Aber duz mich, wir sind doch schon seit Jahren Nachbarn.
            Daniel | Me cuesta. En Alemania tuteo a pocos mayores. | Das fällt mir schwer. In Deutschland duze ich wenige Ältere.
            Doña Carmen | Aquí la gente es más campechana. Pero con el juez, ¡usted siempre! | Hier sind die Leute ungezwungener. Aber beim Richter: immer Sie!
            Daniel | Claro. ¿Y cómo debo dirigirme a él? | Klar. Und wie soll ich ihn ansprechen?
            Doña Carmen | «Señor juez» o «su señoría». Y con cortesía, nada de bromas. | »Herr Richter« oder »Euer Ehren«. Und höflich, keine Witze.
            Daniel | ¿Sería tan amable de acompañarme a la cita? | Wären Sie so freundlich, mich zum Termin zu begleiten?
            Doña Carmen | ¡Ves! Ahora me ustedeas otra vez. ¡Claro que te acompaño! | Siehst du! Jetzt siezt du mich schon wieder. Natürlich begleite ich dich!
            """, ["Trátame de tú.", "¿Cómo debo dirigirme a él?", "¿Sería tan amable de …?", "Doña Carmen, ¿cómo está usted?"],
            notiz="»mijo / mija« (von »mi hijo / mi hija«) ist eine liebevolle Anrede von Älteren an Jüngere."),
       Lek(2, "Die Hausordnung", "g14", """
            Administrador | Bienvenido al edificio. Aquí tiene el reglamento. | Willkommen im Haus. Hier ist die Hausordnung.
            Daniel | Gracias. A ver… «Queda prohibido hacer ruido después de las once». | Danke. Mal sehen … »Lärm nach elf Uhr ist verboten.«
            Administrador | Sí. El que incumpla las normas será sancionado. | Ja. Wer die Regeln verletzt, wird bestraft.
            Daniel | «El arrendatario deberá pagar antes del día cinco». ¿Y si me retraso? | »Der Mieter hat vor dem Fünften zu zahlen.« Und wenn ich mich verspäte?
            Administrador | Quien pague tarde abonará un recargo. La sanción asciende al diez por ciento. | Wer zu spät zahlt, entrichtet einen Zuschlag. Die Strafe beläuft sich auf zehn Prozent.
            Daniel | Entendido. ¿Y las mascotas? | Verstanden. Und Haustiere?
            Administrador | Los que tengan perros deben registrarlos. Esa norma está vigente desde marzo. | Wer einen Hund hat, muss ihn anmelden. Diese Regel gilt seit März.
            Daniel | Perfecto. Quien quiera paz, aquí la encuentra. | Perfekt. Wer Ruhe will, findet sie hier.
            """, ["El que incumpla será sancionado.", "Quien pague tarde abonará un recargo.", "Queda prohibido …", "Está vigente desde marzo."],
            notiz="»abonar« bedeutet in Verträgen »bezahlen, entrichten«."),
       Lek(3, "Beim Anwalt", "g15", """
            Abogada | Antes de firmar, debe leer la letra pequeña. | Bevor Sie unterschreiben, müssen Sie das Kleingedruckte lesen.
            Daniel | Lo sé. El vendedor dice que no hay problema. | Ich weiß. Der Verkäufer sagt, es gibt kein Problem.
            Abogada | Debe de tener prisa por vender. Aquí falta una cláusula importante. | Er dürfte es eilig haben zu verkaufen. Hier fehlt eine wichtige Klausel.
            Daniel | ¿Puedo demandarlo si algo sale mal? | Kann ich ihn verklagen, wenn etwas schiefgeht?
            Abogada | Sí, por daños y perjuicios. Pero un juicio dura años. | Ja, auf Schadenersatz. Aber ein Prozess dauert Jahre.
            Daniel | Debí consultarla antes. | Ich hätte Sie früher fragen sollen.
            Abogada | No se preocupe. Firmaremos ante notario y el plazo legal para recurrir es de treinta días. | Keine Sorge. Wir unterschreiben vor einem Notar, und die gesetzliche Frist für Einsprüche beträgt dreißig Tage.
            Daniel | ¿Y si no estoy en el país? | Und wenn ich nicht im Land bin?
            Abogada | Entonces le da un poder notarial a alguien de confianza. | Dann geben Sie einer Vertrauensperson eine notarielle Vollmacht.
            """, ["Debe leer la letra pequeña.", "Debe de tener prisa.", "Debí consultarla antes.", "Firmaremos ante notario."],
            notiz="Die Fristen im Dialog sind Beispiele. In Rechtsfragen immer eine Anwältin oder einen Anwalt vor Ort fragen."),
      ],
      [L("¿Nos ___? (duzen)", "tuteamos", "tutearse.", de="Wollen wir uns duzen?"),
       L("El que no ___ (pagar) a tiempo pagará un recargo.", "pague", "verallgemeinernd → Subjuntivo.", de="Wer nicht rechtzeitig zahlt, zahlt einen Zuschlag."),
       L("Debe ___ ser muy tarde. (Vermutung)", "de", "deber de = Vermutung.", de="Es dürfte sehr spät sein."),
       L("Queda ___ fumar. (verboten)", "prohibido", "queda prohibido.", de="Rauchen ist verboten."),
       A("Wie spricht man eine ältere Frau namens Rosa respektvoll an?", ["doña Rosa", "doña García", "señora Rosa tú"], 0, "doña + Vorname."),
       A("Was ist falsch?", ["Debes de pagar la multa. (Pflicht)", "Debes pagar la multa."], 0, "deber de nie für Pflicht."),
       U("Ich hätte dich früher anrufen sollen.", ["Debí llamarte antes.", "Debería haberte llamado antes."], "debí / debería haber."),
       B("Lies immer das Kleingedruckte.", ["Lee", "siempre", "la", "letra", "pequeña."], "la letra pequeña.")]),
]
