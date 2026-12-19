# A2, Kapitel 1 bis 5: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(1, "Erzählen, was passiert ist", "Von Ausflügen, der Anreise und früheren Reisen erzählen.",
      "Wer erzählt, wird gefragt: In ganz Lateinamerika interessieren sich die Leute ehrlich dafür, wie dir das Land gefällt. »¿Y qué te ha parecido?« oder »¿Te gustó?« sind Einladungen zum Erzählen. Kurze, einfache Sätze reichen völlig. Wer nachfragt, ist willkommen: »¿Y tú? ¿Has viajado mucho?«",
      [Lek(1, "Gestern am Strand", "g01", """
            Carmen | ¡Hola, Daniel! ¿Qué hiciste ayer? | Hallo, Daniel! Was hast du gestern gemacht?
            Daniel | Visité Las Terrenas. Pasé todo el día en la playa. | Ich habe Las Terrenas besucht. Ich war den ganzen Tag am Strand.
            Carmen | ¡Qué bien! ¿Nadaste? | Wie schön! Bist du geschwommen?
            Daniel | Sí, nadé un poco, pero las olas eran muy grandes. | Ja, ein bisschen, aber die Wellen waren sehr hoch.
            Carmen | ¿Y tomaste el sol? | Und hast du dich gesonnt?
            Daniel | Sí, dos horas. Y saqué muchas fotos del atardecer. | Ja, zwei Stunden. Und ich habe viele Fotos vom Sonnenuntergang gemacht.
            Carmen | ¿Conociste a alguien? | Hast du jemanden kennengelernt?
            Daniel | Sí, conocí a una pareja de Colombia. Cenamos juntos anoche. | Ja, ein Paar aus Kolumbien. Wir haben gestern Abend zusammen gegessen.
            """, ["¿Qué hiciste ayer?", "Visité Las Terrenas.", "Saqué muchas fotos.", "Cenamos juntos anoche."],
            notiz="»eran« ist eine neue Vergangenheitsform (imperfecto) für Beschreibungen. Sie kommt in B1, hier reicht es, sie zu verstehen."),
       Lek(2, "Wie war die Reise?", "g02", """
            Luis | ¡Bienvenido! ¿Qué tal el viaje? | Willkommen! Wie war die Reise?
            Daniel | Fue largo. El vuelo tuvo tres horas de retraso. | Lang. Der Flug hatte drei Stunden Verspätung.
            Luis | ¡Qué horrible! ¿Y dónde estuviste todo ese tiempo? | Wie schrecklich! Und wo warst du die ganze Zeit?
            Daniel | Estuve en el aeropuerto de Madrid. Hice una pausa en un café. | Ich war am Flughafen in Madrid. Ich habe in einem Café Pause gemacht.
            Luis | ¿Fue cómodo el avión? | War das Flugzeug bequem?
            Daniel | No mucho. Pero al final lo pasé bien: conocí a gente simpática. | Nicht besonders. Aber am Ende hatte ich eine gute Zeit: Ich habe nette Leute kennengelernt.
            Luis | Bueno, ya estás aquí. ¡Que disfrutes las vacaciones! | Na ja, jetzt bist du hier. Genieß den Urlaub!
            """, ["¿Qué tal el viaje?", "Fue largo.", "El vuelo tuvo retraso.", "Lo pasé bien."],
            notiz="»¡Que disfrutes!« ist eine feste Wendung für »Viel Spaß / Genieß es«. Die Form dahinter (Subjuntivo) kommt in B1."),
       Lek(3, "Wann war das?", "g03", """
            Ana | ¿Cuándo llegaste a la isla? | Wann bist du auf der Insel angekommen?
            Daniel | Llegué hace cinco días. | Ich bin vor fünf Tagen angekommen.
            Ana | ¿Y es tu primera vez aquí? | Und ist es dein erstes Mal hier?
            Daniel | No, estuve aquí hace dos años, en abril. | Nein, ich war vor zwei Jahren hier, im April.
            Ana | ¿Y qué hiciste esa vez? | Und was hast du damals gemacht?
            Daniel | Primero estuve una semana en la capital. Después fui al norte. | Zuerst war ich eine Woche in der Hauptstadt. Danach bin ich in den Norden gefahren.
            Ana | ¿Y te gustó? | Und hat es dir gefallen?
            Daniel | Sí, mucho. Por eso volví. | Ja, sehr. Deshalb bin ich wiedergekommen.
            """, ["Llegué hace cinco días.", "Estuve aquí hace dos años.", "Primero fui a la capital.", "Por eso volví."]),
      ],
      [L("Anoche nosotros ___ (cenar) en la playa.", "cenamos", "nosotros, -ar → -amos.", de="Gestern Abend haben wir am Strand gegessen."),
       L("El viaje ___ muy largo. (ser)", "fue", "ser → fue.", de="Die Reise war sehr lang."),
       L("Llegué ___ una semana.", "hace", "vor + Zeitraum → hace.", de="Ich bin vor einer Woche angekommen."),
       L("¿Qué ___ (tú, hacer) el domingo?", "hiciste", "hacer → hiciste.", de="Was hast du am Sonntag gemacht?"),
       A("»Ich bin an den Strand gegangen.«", ["Fui a la playa.", "Fue a la playa.", "Iba a la playa."], 0, "ir, yo → fui."),
       A("Was heißt »el atardecer«?", ["der Sonnenuntergang", "der Nachmittag", "die Abfahrt"], 0, "atardecer = Sonnenuntergang."),
       U("Letzte Woche habe ich meine Schwester besucht.", ["La semana pasada visité a mi hermana."], "la semana pasada + indefinido, a vor Personen."),
       B("Der Flug hatte zwei Stunden Verspätung.", ["El", "vuelo", "tuvo", "dos", "horas", "de", "retraso."], "tener → tuvo.")]),

    K(2, "Wohnen auf Zeit", "Eine Ferienwohnung mieten, sagen was fehlt, das Viertel beschreiben.",
      "Für längere Aufenthalte sind Ferienwohnungen beliebt. Klär vorher, ob Strom (»la luz«) und Wasser im Preis enthalten sind. Strom ist in der Karibik teuer, und Stromausfälle (»apagones«) kommen vor. Viele Häuser haben darum eine Notstromversorgung (»inversor« oder »planta«). Leitungswasser trinkt man meist nicht, sondern kauft große Wasserflaschen (»botellones«).",
      [Lek(1, "Eine Ferienwohnung mieten", "g04", """
            Dueña | Buenas tardes. Este es el apartamento. | Guten Tag. Das ist die Wohnung.
            Daniel | Es más grande que el otro que vi ayer. | Sie ist größer als die andere, die ich gestern gesehen habe.
            Dueña | Sí, y tiene balcón. Desde aquí se ve el mar. | Ja, und sie hat einen Balkon. Von hier sieht man das Meer.
            Daniel | ¡Qué bonito! ¿Y la cocina? | Wie schön! Und die Küche?
            Dueña | Es pequeña, pero es tan moderna como el baño. | Sie ist klein, aber genauso modern wie das Bad.
            Daniel | ¿El alquiler incluye la luz y el agua? | Sind Strom und Wasser in der Miete enthalten?
            Dueña | El agua sí. La luz se paga aparte. | Das Wasser ja. Strom wird extra bezahlt.
            Daniel | Bien. Es mejor que un hotel. Me lo quedo. | Gut. Das ist besser als ein Hotel. Ich nehme sie.
            """, ["Es más grande que el otro.", "¿El alquiler incluye la luz?", "Es mejor que un hotel.", "Me lo quedo."],
            notiz="»Me lo quedo« heißt »Ich nehme es«. Man hört es beim Mieten und beim Einkaufen."),
       Lek(2, "Was fehlt in der Wohnung?", "g05", """
            Daniel | Hola, soy Daniel, del apartamento tres. | Hallo, ich bin Daniel aus Wohnung drei.
            Dueña | Hola, Daniel. ¿Todo bien? | Hallo, Daniel. Alles in Ordnung?
            Daniel | Más o menos. No hay ninguna toalla en el baño. | Geht so. Im Bad ist kein einziges Handtuch.
            Dueña | ¡Ay, perdón! Ahora le traigo dos. ¿Falta algo más? | Oh, Entschuldigung! Ich bringe Ihnen gleich zwei. Fehlt sonst noch etwas?
            Daniel | Sí, la nevera no enfría y el ventilador tampoco funciona. | Ja, der Kühlschrank kühlt nicht und der Ventilator geht auch nicht.
            Dueña | Voy a llamar al técnico. Hoy no viene nadie, pero mañana sí. | Ich rufe den Techniker. Heute kommt niemand mehr, aber morgen.
            Daniel | No pasa nada. Gracias. | Kein Problem. Danke.
            """, ["No hay ninguna toalla.", "La nevera no enfría.", "El ventilador tampoco funciona.", "¿Falta algo más?"]),
       Lek(3, "Mit den Nachbarn", "g06", """
            Vecina | Hola, ¿usted es el nuevo vecino? | Hallo, sind Sie der neue Nachbar?
            Daniel | Sí, me llamo Daniel. Mucho gusto. | Ja, ich heiße Daniel. Freut mich.
            Vecina | Igualmente. Yo soy Marta. ¿Le gusta el barrio? | Gleichfalls. Ich bin Marta. Gefällt Ihnen das Viertel?
            Daniel | Mucho. ¿Dónde está el supermercado más cercano? | Sehr. Wo ist der nächste Supermarkt?
            Vecina | En la esquina, a dos cuadras. Y la mejor panadería del barrio está al lado. | An der Ecke, zwei Blocks weiter. Und die beste Bäckerei im Viertel ist gleich daneben.
            Daniel | ¿Es seguro caminar de noche por aquí? | Ist es sicher, hier nachts zu Fuß zu gehen?
            Vecina | Sí, es el barrio más tranquilo de la ciudad. Lo mejor es la gente. | Ja, es ist das ruhigste Viertel der Stadt. Das Beste sind die Leute.
            """, ["¿Dónde está el supermercado más cercano?", "¿Es seguro caminar de noche?", "Es el barrio más tranquilo."],
            notiz="»Igualmente« ist die übliche Antwort auf »Mucho gusto«: »Gleichfalls«."),
      ],
      [L("El apartamento es ___ caro que el hotel.", "más", "teurer → más … que.", de="Die Wohnung ist teurer als das Hotel."),
       L("La cocina es tan grande ___ el baño.", "como", "tan … como.", de="Die Küche ist so groß wie das Bad."),
       L("No hay ___ en la recepción. (niemand)", "nadie", "niemand → nadie.", de="An der Rezeption ist niemand."),
       L("Es la playa más bonita ___ país.", "del", "Superlativ + de.", de="Es ist der schönste Strand des Landes."),
       A("»Das ist besser.«", ["Es más bueno.", "Es mejor."], 1, "bueno → mejor."),
       A("Was heißt »la nevera«?", ["der Kühlschrank", "der Ventilator", "die Waschmaschine"], 0, "nevera = Kühlschrank."),
       U("Es fehlt ein Handtuch.", ["Falta una toalla.", "Me falta una toalla."], "faltar + Nomen."),
       B("Ich auch nicht.", ["Yo", "tampoco."], "auch nicht → tampoco.")]),

    K(3, "Markt und Küche", "Auf dem Markt einkaufen, zusammen kochen, im Restaurant um etwas bitten.",
      "Auf lokalen Märkten wird nach Gewicht oder Stück verkauft, oft in »libras«. Obst und Gemüse haben meist feste Preise, bei größeren Mengen gibt es oft einen kleinen Nachlass. Bei Kunsthandwerk ist Handeln normal. Früchte gibt es je nach Saison: Mangos vor allem im Sommer, Avocados ab etwa Juni. Typisch zu Mittag ist ein Teller mit Reis, Bohnen, Fleisch und Salat. Das Mittagessen ist die Hauptmahlzeit.",
      [Lek(1, "Auf dem Markt", "g07", """
            Vendedora | Buenos días, mi amor. ¿Qué le doy? | Guten Morgen, mein Lieber. Was darf es sein?
            Daniel | Buenos días. ¿A cuánto está la libra de tomates? | Guten Morgen. Was kostet das Pfund Tomaten?
            Vendedora | A cuarenta pesos. Están muy frescos. | Vierzig Pesos. Sie sind ganz frisch.
            Daniel | Deme dos libras, por favor. Y medio kilo de cebollas. | Geben Sie mir bitte zwei Pfund. Und ein halbes Kilo Zwiebeln.
            Vendedora | ¿Algo más? Los aguacates están maduros. | Sonst noch etwas? Die Avocados sind reif.
            Daniel | Uno, por favor. Y un pedazo de piña. | Eine, bitte. Und ein Stück Ananas.
            Vendedora | Son trescientos veinte pesos. | Das macht dreihundertzwanzig Pesos.
            Daniel | Aquí tiene. Gracias. | Bitte sehr. Danke.
            """, ["¿A cuánto está la libra?", "Deme dos libras, por favor.", "Medio kilo de cebollas.", "Un pedazo de piña."],
            notiz="»mi amor«, »mi vida« oder »cariño« sagen Verkäuferinnen oft zu Fremden. Das ist freundlich gemeint und nicht persönlich."),
       Lek(2, "Wir kochen zusammen", "g08", """
            Carmen | Hoy cocinamos arroz con pollo. ¿Me ayudas? | Heute kochen wir Reis mit Hähnchen. Hilfst du mir?
            Daniel | Claro. ¿Qué hago? | Klar. Was soll ich machen?
            Carmen | Primero, lava las verduras. Luego corta la cebolla y el ajo. | Wasch zuerst das Gemüse. Dann schneide die Zwiebel und den Knoblauch.
            Daniel | ¿Así está bien? | Ist das so gut?
            Carmen | Perfecto. Ahora pon un poco de aceite en la olla. | Perfekt. Jetzt gib ein bisschen Öl in den Topf.
            Daniel | ¿Y la sal? | Und das Salz?
            Carmen | Añade un poquito. No mucha. Y mezcla bien. | Gib ein kleines bisschen dazu. Nicht viel. Und gut umrühren.
            Daniel | Huele muy bien. ¡Ya tengo hambre! | Das riecht sehr gut. Ich habe schon Hunger!
            """, ["¿Qué hago?", "Corta la cebolla.", "Pon un poco de aceite.", "Huele muy bien."]),
       Lek(3, "Im Restaurant um etwas bitten", "g09", """
            Mesero | ¿Les traigo algo de beber? | Darf ich Ihnen etwas zu trinken bringen?
            Daniel | Sí, ¿nos trae dos jugos de mango, por favor? | Ja, bringen Sie uns bitte zwei Mangosäfte?
            Mesero | Enseguida. | Sofort.
            Daniel | Perdón, la sopa está fría. ¿Me la puede calentar? | Entschuldigung, die Suppe ist kalt. Können Sie sie mir aufwärmen?
            Mesero | Disculpe. Ahora mismo se la traigo caliente. | Entschuldigen Sie. Ich bringe sie Ihnen gleich heiß.
            Daniel | Y a mi amiga le falta un tenedor. | Und meiner Freundin fehlt eine Gabel.
            Mesero | Aquí tiene. ¿Les traigo el postre después? | Bitte sehr. Soll ich Ihnen danach den Nachtisch bringen?
            Daniel | No, gracias. ¿Nos trae la cuenta, por favor? | Nein, danke. Bringen Sie uns bitte die Rechnung?
            """, ["¿Nos trae dos jugos?", "La sopa está fría.", "Le falta un tenedor.", "¿Nos trae la cuenta, por favor?"],
            notiz="»me la«, »se la« sind zwei Pronomen zusammen. Das kommt genauer in Kapitel 5."),
      ],
      [L("Un kilo ___ mangos, por favor.", "de", "Menge + de.", de="Ein Kilo Mangos, bitte."),
       L("___ la cebolla en trozos pequeños. (cortar, tú)", "Corta", "Imperativ tú = er-Form.", de="Schneide die Zwiebel in kleine Stücke."),
       L("___ un poco de sal. (poner, tú)", "Pon", "poner → pon.", de="Gib ein bisschen Salz dazu."),
       L("¿___ trae la cuenta? (uns)", "Nos", "uns → nos.", de="Bringen Sie uns die Rechnung?"),
       A("»ein halbes Kilo«", ["medio kilo", "un medio kilo", "media kilo"], 0, "medio ohne un, kilo ist männlich."),
       A("»Die Suppe hat zu viel Salz.«", ["La sopa tiene demasiada sal.", "La sopa tiene demasiado sal."], 0, "sal ist weiblich → demasiada."),
       U("Bringen Sie mir bitte noch einen Löffel?", ["¿Me trae otra cuchara, por favor?"], "cuchara ist weiblich → otra."),
       B("Ich gebe dem Kellner das Trinkgeld.", ["Le", "doy", "la", "propina", "al", "mesero."], "le + al mesero.")]),

    K(4, "Eine Reise planen", "Tickets buchen, Daten nennen, Pläne machen und über Geld sprechen.",
      "Für Fernstrecken gibt es in vielen Ländern Lateinamerikas bequeme Reisebusse mit Klimaanlage und festen Abfahrtszeiten, in Mexiko, Peru oder Argentinien auch Nachtbusse mit Liegesitzen. Tickets kauft man am Busbahnhof (»terminal de buses«) der jeweiligen Gesellschaft, oft auch online. Nimm eine Jacke mit: Die Klimaanlage ist meist sehr kalt eingestellt.",
      [Lek(1, "Ein Busticket kaufen", "g10", """
            Daniel | Buenos días. Quiero un pasaje para Puerto Plata. | Guten Morgen. Ich möchte ein Ticket nach Puerto Plata.
            Empleada | ¿Para qué fecha? | Für welches Datum?
            Daniel | Para el viernes, el catorce de marzo. | Für Freitag, den 14. März.
            Empleada | ¿De ida o de ida y vuelta? | Einfach oder hin und zurück?
            Daniel | Ida y vuelta. Vuelvo el veinte. | Hin und zurück. Ich komme am 20. zurück.
            Empleada | Hay un autobús a las siete y otro a las diez. | Es gibt einen Bus um sieben und einen um zehn.
            Daniel | El primero, por favor. ¿Hay asientos de ventanilla? | Den ersten, bitte. Gibt es Fensterplätze?
            Empleada | Sí, el asiento quince. Sale de la tercera puerta. | Ja, Platz fünfzehn. Er fährt am dritten Tor ab.
            """, ["Quiero un pasaje para Puerto Plata.", "El catorce de marzo.", "Ida y vuelta, por favor.", "¿Hay asientos de ventanilla?"]),
       Lek(2, "Was wir machen werden", "g11", """
            Luis | ¿Qué planes tienes para la semana que viene? | Was hast du nächste Woche vor?
            Daniel | Primero iré a Puerto Plata. Me quedaré tres días. | Zuerst fahre ich nach Puerto Plata. Ich bleibe drei Tage.
            Luis | ¿Y después? | Und danach?
            Daniel | Después recorreré el norte. Quizás visitaré Cabarete. | Danach bereise ich den Norden. Vielleicht besuche ich Cabarete.
            Luis | Te gustará. Allí hay mucho viento, es perfecto para el kitesurf. | Das wird dir gefallen. Dort ist viel Wind, perfekt zum Kitesurfen.
            Daniel | ¿Hará buen tiempo? | Wird das Wetter gut?
            Luis | Probablemente sí. En marzo casi no llueve. | Wahrscheinlich ja. Im März regnet es kaum.
            Daniel | ¡Perfecto! Algún día volveré con mi familia. | Perfekt! Eines Tages komme ich mit meiner Familie wieder.
            """, ["Me quedaré tres días.", "Recorreré el norte.", "¿Hará buen tiempo?", "Algún día volveré."]),
       Lek(3, "Preise und Budget", "g12", """
            Daniel | ¿Cuánto cuesta la excursión a la isla Saona? | Was kostet der Ausflug zur Insel Saona?
            Guía | Son tres mil quinientos pesos por persona. | Dreitausendfünfhundert Pesos pro Person.
            Daniel | ¿Está incluido el almuerzo? | Ist das Mittagessen inbegriffen?
            Guía | Sí, el almuerzo y las bebidas están incluidos. | Ja, Mittagessen und Getränke sind inbegriffen.
            Daniel | ¿Hay algún descuento para dos personas? | Gibt es einen Rabatt für zwei Personen?
            Guía | Sí, un diez por ciento. En total son seis mil trescientos. | Ja, zehn Prozent. Insgesamt sind es sechstausenddreihundert.
            Daniel | ¿Puedo pagar la mitad ahora y la mitad mañana? | Kann ich die Hälfte jetzt und die Hälfte morgen zahlen?
            Guía | Claro, no hay problema. | Klar, kein Problem.
            """, ["¿Está incluido el almuerzo?", "Son tres mil quinientos pesos.", "Un diez por ciento.", "¿Puedo pagar la mitad ahora?"]),
      ],
      [L("Llego ___ quince de diciembre.", "el", "am + Datum → el.", de="Ich komme am 15. Dezember an."),
       L("Vivo en el ___ piso. (3.)", "tercer", "tercero → tercer vor männlichem Nomen.", de="Ich wohne im dritten Stock."),
       L("Mañana ___ (nosotros, ir) a la montaña.", "iremos", "Futur: ir + emos.", de="Morgen fahren wir in die Berge."),
       L("¿Qué ___ (hacer) tú el sábado?", "harás", "hacer → har- + ás.", de="Was wirst du am Samstag machen?"),
       A("Wie liest man 2.500?", ["dos mil quinientos", "dos miles quinientos", "dos mil y quinientos"], 0, "mil bleibt gleich, kein y."),
       A("»eine Million Pesos«", ["un millón de pesos", "un millón pesos", "un mil pesos"], 0, "millón + de."),
       U("Ein Ticket hin und zurück, bitte.", ["Un pasaje de ida y vuelta, por favor.", "Un boleto de ida y vuelta, por favor."], "pasaje/boleto de ida y vuelta."),
       B("Ich werde drei Tage bleiben.", ["Me", "quedaré", "tres", "días."], "quedarse → me quedaré.")]),

    K(5, "Erfahrungen und Gesundheit", "Über Erlebnisse sprechen, kleine Unfälle schildern, in der Apotheke zurechtkommen.",
      "Apotheken (»farmacias«) sind in Städten zahlreich, manche haben rund um die Uhr geöffnet, viele liefern auch nach Hause. Apotheker beraten bei kleineren Beschwerden ausführlich. Bring Medikamente, die du regelmäßig brauchst, in der Originalverpackung mit und kenne den Wirkstoff: Markennamen sind oft andere als in Deutschland. Bei Durchfall: viel trinken, Elektrolyte (»suero oral«) gibt es in jeder Apotheke.",
      [Lek(1, "Warst du schon mal …?", "g13", """
            Ana | ¿Has estado alguna vez en el Caribe? | Warst du schon einmal in der Karibik?
            Daniel | Sí, he estado en Cuba, pero nunca he buceado. | Ja, ich war in Kuba, aber ich bin noch nie getaucht.
            Ana | ¡Tienes que probarlo! ¿Y has montado a caballo? | Das musst du ausprobieren! Und bist du schon geritten?
            Daniel | Todavía no. ¿Tú has buceado? | Noch nicht. Bist du schon getaucht?
            Ana | Sí, muchas veces. Y he aprendido a tocar la guitarra este año. | Ja, oft. Und dieses Jahr habe ich Gitarre spielen gelernt.
            Daniel | ¡Qué bien! Yo he aprendido un poco de español. | Wie schön! Ich habe ein bisschen Spanisch gelernt.
            Ana | ¿Un poco? ¡Hablas muy bien! | Ein bisschen? Du sprichst sehr gut!
            """, ["¿Has estado alguna vez en …?", "Nunca he buceado.", "Todavía no.", "He aprendido un poco de español."]),
       Lek(2, "Ein kleiner Unfall", "g14", """
            Carmen | ¡Daniel! ¿Qué te ha pasado? | Daniel! Was ist dir passiert?
            Daniel | Me he caído en las rocas y me he cortado el pie. | Ich bin auf den Felsen hingefallen und habe mir den Fuß aufgeschnitten.
            Carmen | ¡Ay! A ver… La herida no es grande, pero sangra. | Oh! Lass mal sehen … Die Wunde ist nicht groß, aber sie blutet.
            Daniel | Sí. Y creo que he roto mis lentes de sol. | Ja. Und ich glaube, ich habe meine Sonnenbrille kaputt gemacht.
            Carmen | Eso no es importante. ¿Te duele mucho? | Das ist nicht wichtig. Tut es sehr weh?
            Daniel | Un poco. ¿Has visto si hay una farmacia cerca? | Ein bisschen. Hast du gesehen, ob es eine Apotheke in der Nähe gibt?
            Carmen | Sí, hay una al lado del supermercado. Vamos despacio. | Ja, neben dem Supermarkt ist eine. Gehen wir langsam.
            """, ["¿Qué te ha pasado?", "Me he cortado el pie.", "He roto mis lentes.", "¿Hay una farmacia cerca?"],
            notiz="Hier steht das Perfekt, weil es gerade eben passiert ist. Am nächsten Tag würde man in Lateinamerika sagen: »Ayer me caí y me corté el pie.«"),
       Lek(3, "In der Apotheke", "g15", """
            Farmacéutica | Buenas tardes. ¿En qué le puedo ayudar? | Guten Tag. Wie kann ich Ihnen helfen?
            Daniel | Necesito algo para una herida pequeña. Y tengo tos desde hace dos días. | Ich brauche etwas für eine kleine Wunde. Und ich habe seit zwei Tagen Husten.
            Farmacéutica | Para la herida tiene esta crema y curitas. Para la tos, este jarabe. | Für die Wunde haben Sie diese Creme und Pflaster. Für den Husten diesen Saft.
            Daniel | ¿Cuántas veces al día lo tomo? | Wie oft am Tag nehme ich ihn?
            Farmacéutica | Una cucharada cada ocho horas. | Einen Löffel alle acht Stunden.
            Daniel | ¿Me lo puede escribir, por favor? | Können Sie es mir bitte aufschreiben?
            Farmacéutica | Claro, se lo escribo aquí. ¿Tiene fiebre? | Natürlich, ich schreibe es Ihnen hier auf. Haben Sie Fieber?
            Daniel | No, no tengo fiebre. | Nein, ich habe kein Fieber.
            Farmacéutica | Entonces no es nada grave. ¡Que se mejore! | Dann ist es nichts Ernstes. Gute Besserung!
            """, ["Tengo tos desde hace dos días.", "¿Cuántas veces al día lo tomo?", "¿Me lo puede escribir?", "No tengo fiebre."]),
      ],
      [L("¿___ estado alguna vez en México? (tú)", "Has", "tú → has.", de="Warst du schon einmal in Mexiko?"),
       L("Nunca he ___ (ver) una ballena.", "visto", "ver → visto.", de="Ich habe noch nie einen Wal gesehen."),
       L("He ___ (romper) un vaso.", "roto", "romper → roto.", de="Ich habe ein Glas zerbrochen."),
       L("¿El jarabe? ___ lo doy ahora. (Ihnen)", "Se", "le + lo → se lo.", de="Den Saft? Ich gebe ihn Ihnen jetzt."),
       A("In Lateinamerika üblich: »Gestern bin ich hingefallen.«", ["Ayer me caí.", "Ayer me he caído."], 0, "Mit ayer → indefinido."),
       A("Was heißt »la garganta«?", ["der Hals (innen)", "der Rücken", "das Bein"], 0, "Me duele la garganta = Halsschmerzen."),
       U("Können Sie es mir aufschreiben?", ["¿Me lo puede escribir?", "¿Puede escribírmelo?"], "me lo + escribir."),
       B("Ich habe seit drei Tagen Husten.", ["Tengo", "tos", "desde", "hace", "tres", "días."], "desde hace = seit.")]),
]
