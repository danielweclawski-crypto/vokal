# B1, Kapitel 6 bis 10: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(6, "Gesundheit und Wohlbefinden", "Beim Arzt verstehen, was zu tun ist, über gesunde Gewohnheiten und Stress sprechen.",
      "In Städten gibt es öffentliche Krankenhäuser und private Kliniken. Touristen gehen meist in private Kliniken, die mit Reiseversicherungen abrechnen. Oft muss man vor Ort bezahlen und reicht die Rechnung später ein: Belege aufheben. Gegen Mücken (Dengue) helfen lange Kleidung am Abend und Mückenschutz. Bei hohem Fieber nach Mückenstichen keine Ibuprofen-Tabletten nehmen, sondern zum Arzt gehen.",
      [Lek(1, "Beim Arzt", "g16", """
            Doctora | Buenos días. Cuénteme, ¿qué síntomas tiene? | Guten Morgen. Erzählen Sie, welche Beschwerden haben Sie?
            Daniel | Tengo fiebre desde hace dos días y me duele todo el cuerpo. | Ich habe seit zwei Tagen Fieber und mir tut alles weh.
            Doctora | Respire hondo… Bien. Es necesario que le hagamos un análisis de sangre. | Atmen Sie tief ein … Gut. Wir müssen eine Blutuntersuchung machen.
            Daniel | ¿Puede ser dengue? | Kann das Dengue sein?
            Doctora | Es posible. Hasta que tengamos el resultado, es importante que beba mucha agua. | Möglich. Bis wir das Ergebnis haben, ist es wichtig, dass Sie viel Wasser trinken.
            Daniel | ¿Puedo tomar ibuprofeno? | Kann ich Ibuprofen nehmen?
            Doctora | No, es mejor que tome solo paracetamol. Y hace falta que descanse. | Nein, nehmen Sie besser nur Paracetamol. Und Sie müssen sich ausruhen.
            Daniel | Entendido. ¿Cuándo tengo que volver? | Verstanden. Wann muss ich wiederkommen?
            Doctora | Mañana a las diez, con los resultados. | Morgen um zehn, mit den Ergebnissen.
            """, ["Tengo fiebre desde hace dos días.", "¿Puede ser dengue?", "Es importante que beba mucha agua.", "¿Cuándo tengo que volver?"],
            notiz="Medizinischer Hinweis aus dem Dialog: Bei Verdacht auf Dengue raten Ärzte von Ibuprofen und Aspirin ab. Im Ernstfall immer ärztlichen Rat einholen."),
       Lek(2, "Gesund leben", "g17", """
            Carmen | ¿Cómo estás? ¿Ya te sientes mejor? | Wie geht's? Fühlst du dich schon besser?
            Daniel | Sí, mucho mejor. Pero la doctora me dio muchos consejos. | Ja, viel besser. Aber die Ärztin hat mir viele Ratschläge gegeben.
            Carmen | ¿Como cuáles? | Zum Beispiel?
            Daniel | Hidrátate bien. Come más fruta. Y el alcohol, ¡no lo tomes durante una semana! | Trink genug. Iss mehr Obst. Und den Alkohol – trink ihn eine Woche lang nicht!
            Carmen | Ja, ja. Pues hazle caso. | Haha. Dann hör auf sie.
            Daniel | Sí. Y me dijo: «Tómese las pastillas con comida, no se las tome con el estómago vacío». | Ja. Und sie sagte: »Nehmen Sie die Tabletten mit dem Essen, nehmen Sie sie nicht auf leeren Magen.«
            Carmen | Es un buen consejo. Y no te preocupes por la excursión. Vamos la semana que viene. | Guter Rat. Und mach dir keine Sorgen wegen des Ausflugs. Wir fahren nächste Woche.
            Daniel | Perfecto. Tómatelo con calma, me dijo también. ¡Eso sí lo hago! | Perfekt. Nimm es gelassen, hat sie auch gesagt. Das mache ich gern!
            """, ["Hidrátate bien.", "No lo tomes.", "No te preocupes.", "Tómatelo con calma."]),
       Lek(3, "Stress und Entspannung", "g18", """
            Ana | Últimamente pareces mucho más relajado. | In letzter Zeit wirkst du viel entspannter.
            Daniel | Es verdad. En Alemania estaba completamente estresado. | Das stimmt. In Deutschland war ich völlig gestresst.
            Ana | ¿Y qué cambió? | Und was hat sich geändert?
            Daniel | Aquí la vida tiene otro ritmo. Desayuno tranquilamente y camino por la playa. | Hier hat das Leben ein anderes Tempo. Ich frühstücke in Ruhe und gehe am Strand spazieren.
            Ana | Y lees en la hamaca, ¡te he visto! | Und du liest in der Hängematte, ich habe dich gesehen!
            Daniel | Exactamente. Por fin puedo desconectar. | Genau. Endlich kann ich abschalten.
            Ana | Afortunadamente no tienes que volver pronto. | Zum Glück musst du nicht bald zurück.
            Daniel | Desgraciadamente, sí: en tres semanas. Pero quiero encontrar un equilibrio también allí. | Leider doch: in drei Wochen. Aber ich will auch dort ein Gleichgewicht finden.
            """, ["Últimamente estoy más relajado.", "Desayuno tranquilamente.", "Por fin puedo desconectar.", "Desgraciadamente, sí."]),
      ],
      [L("Es importante que ___ (usted, beber) mucha agua.", "beba", "es importante que + Subjuntivo.", de="Es ist wichtig, dass Sie viel Wasser trinken."),
       L("Es mejor que no ___ (tú, fumar).", "fumes", "es mejor que + Subjuntivo.", de="Rauch besser nicht."),
       L("¡No ___ preocupes!", "te", "verneint: Pronomen davor.", de="Mach dir keine Sorgen!"),
       L("Se recuperó ___ (rápido).", "rápidamente", "Adverb auf -mente.", de="Er hat sich schnell erholt."),
       A("»Nimm sie (die Tabletten) mit Essen!«", ["¡Tómatelas con comida!", "¡Te las toma con comida!"], 0, "bejaht: Pronomen hinten."),
       A("»Es ist wichtig, gut zu schlafen.«", ["Es importante dormir bien.", "Es importante que dormir bien."], 0, "Ohne Person → Infinitiv."),
       U("Bis wir das Ergebnis haben, ruhen Sie sich aus.", ["Hasta que tengamos el resultado, descanse.", "Hasta que tengamos el resultado, descanse usted."], "hasta que + Subjuntivo."),
       B("Zum Glück war es nichts Ernstes.", ["Afortunadamente", "no", "fue", "nada", "grave."], "afortunadamente = zum Glück.")]),

    K(7, "Arbeit und Zukunft", "Sich bewerben, im Team arbeiten, Termine und Fahrpläne verstehen.",
      "Im Berufsleben Lateinamerikas sind persönliche Beziehungen wichtig: Vor einer Besprechung redet man erst über Familie und Befinden. Titel werden gern benutzt: »licenciado«, »ingeniero«, »doctor«. Bei Terminen im privaten Bereich ist man oft entspannter mit der Zeit, bei Behörden, Banken, Flügen und Bussen gilt die genannte Uhrzeit.",
      [Lek(1, "Eine Bewerbung", "g19", """
            Luis | ¿Ya mandaste tu currículum a la empresa? | Hast du deinen Lebenslauf schon an die Firma geschickt?
            Daniel | Todavía no. Cuando termine la carta, lo mando. | Noch nicht. Wenn ich das Anschreiben fertig habe, schicke ich ihn.
            Luis | No esperes mucho. El plazo termina el viernes. | Warte nicht zu lange. Die Frist endet am Freitag.
            Daniel | Lo sé. En cuanto lo envíe, te aviso. | Ich weiß. Sobald ich ihn abschicke, sage ich dir Bescheid.
            Luis | ¿Y si te llaman para una entrevista? | Und wenn sie dich zum Vorstellungsgespräch einladen?
            Daniel | Practicaré contigo hasta que me salga perfecto. | Dann übe ich mit dir, bis es perfekt klappt.
            Luis | Trato hecho. Antes de que vayas, te explico cómo son las entrevistas aquí. | Abgemacht. Bevor du hingehst, erkläre ich dir, wie Vorstellungsgespräche hier laufen.
            Daniel | Gracias. Cuando consiga el puesto, te invito a cenar. | Danke. Wenn ich die Stelle bekomme, lade ich dich zum Essen ein.
            """, ["Cuando termine la carta, lo mando.", "En cuanto lo envíe, te aviso.", "Hasta que me salga perfecto.", "Cuando consiga el puesto, te invito."]),
       Lek(2, "Im Team", "g20", """
            Jefa | Buenos días a todos. Hoy organizamos las tareas del proyecto. | Guten Morgen allerseits. Heute verteilen wir die Aufgaben des Projekts.
            Daniel | ¿Cuándo es el plazo de entrega? | Wann ist die Abgabefrist?
            Jefa | El quince. Daniel, te mando el informe para que lo revises. | Am Fünfzehnten. Daniel, ich schicke dir den Bericht, damit du ihn durchsiehst.
            Daniel | De acuerdo. ¿Lo hago en español o en inglés? | In Ordnung. Mache ich das auf Spanisch oder Englisch?
            Jefa | En español, para que todos lo entiendan. | Auf Spanisch, damit ihn alle verstehen.
            Compañero | Yo puedo ayudarte para que no trabajes demasiado. | Ich kann dir helfen, damit du nicht zu viel arbeitest.
            Daniel | Te lo agradezco. Así terminamos antes. | Danke dir. So werden wir früher fertig.
            Jefa | Perfecto. Hablamos el viernes para ver si llegamos a un acuerdo. | Perfekt. Wir sprechen am Freitag, um zu sehen, ob wir uns einigen.
            """, ["¿Cuándo es el plazo de entrega?", "Para que lo revises.", "Para que todos lo entiendan.", "Te lo agradezco."]),
       Lek(3, "Termine und Fahrpläne", "g21", """
            Daniel | Buenas tardes. ¿A qué hora sale el próximo autobús para Santiago? | Guten Tag. Wann fährt der nächste Bus nach Santiago?
            Empleada | A las dieciséis cuarenta. Llega a las diecinueve quince. | Um 16:40. Er kommt um 19:15 an.
            Daniel | ¿Siempre es puntual? | Ist er immer pünktlich?
            Empleada | Casi siempre. Los viernes hay más tráfico, así que a veces llega media hora tarde. | Fast immer. Freitags ist mehr Verkehr, deshalb kommt er manchmal eine halbe Stunde später.
            Daniel | ¿Cuánto cuesta el pasaje? | Was kostet das Ticket?
            Empleada | Cuatrocientos veinte pesos. Los domingos cuesta casi el doble. | Vierhundertzwanzig Pesos. Sonntags kostet es fast das Doppelte.
            Daniel | ¿Por qué? | Warum?
            Empleada | Porque la mayoría de la gente vuelve a casa ese día. | Weil die meisten Leute an dem Tag nach Hause fahren.
            Daniel | Entonces compro uno para hoy. | Dann kaufe ich eins für heute.
            """, ["¿A qué hora sale el próximo autobús?", "A las dieciséis cuarenta.", "Cuesta casi el doble.", "La mayoría de la gente vuelve ese día."]),
      ],
      [L("Cuando ___ (tú, llegar), llámame.", "llegues", "Zukunft → Subjuntivo.", de="Wenn du ankommst, ruf mich an."),
       L("En cuanto ___ (yo, saber) algo, te aviso.", "sepa", "saber → sepa.", de="Sobald ich etwas weiß, sage ich dir Bescheid."),
       L("Te lo explico para que lo ___ (tú, entender).", "entiendas", "para que + Subjuntivo.", de="Ich erkläre es dir, damit du es verstehst."),
       L("18:30 → las dieciocho ___", "treinta", "offizielle Uhrzeit.", de="18:30 Uhr"),
       A("»Als ich ein Kind war, …«", ["Cuando era niño, …", "Cuando sea niño, …"], 0, "Vergangenheit → Indikativ."),
       A("⅓ heißt …", ["un tercio", "un tercero"], 0, "Bruch → tercio."),
       U("Ruf mich an, bevor du gehst.", ["Llámame antes de irte.", "Llámame antes de que te vayas.", "Llámame antes de salir.", "Llámame antes de que salgas."], "antes de + Infinitiv / antes de que + Subjuntivo."),
       B("Die meisten Leute arbeiten vormittags.", ["La", "mayoría", "de", "la", "gente", "trabaja", "por", "la", "mañana."], "la mayoría de la gente + Einzahl.")]),

    K(8, "Gesellschaft und Umwelt", "Über Tourismus und Umwelt diskutieren, abwägen, das Land und seine Kultur beschreiben.",
      "Die Dominikanische Republik teilt die Insel Hispaniola mit Haiti. Die Kultur mischt taínische, spanische und afrikanische Einflüsse, hörbar in Merengue und Bachata. Am 27. Februar wird die Unabhängigkeit (1844) gefeiert, im Februar ist auch Karneval mit bunten Masken. Tourismus bringt Arbeit, aber auch Probleme: Korallenriffe und Mangroven stehen unter Druck, in Küstenorten steigen Mieten.",
      [Lek(1, "Tourismus und Umwelt", "g22", """
            Luis | ¿Crees que el turismo es bueno para el país? | Glaubst du, dass der Tourismus gut für das Land ist?
            Daniel | Creo que genera mucho empleo. Pero no creo que sea bueno para el medio ambiente. | Ich glaube, er schafft viele Arbeitsplätze. Aber ich glaube nicht, dass er gut für die Umwelt ist.
            Luis | ¿Por qué lo dices? | Warum sagst du das?
            Daniel | En la playa vi mucho plástico. Y dicen que los corales están en peligro. | Am Strand habe ich viel Plastik gesehen. Und man sagt, die Korallen sind in Gefahr.
            Luis | Es verdad. Pero dudo que el gobierno haga algo pronto. | Das stimmt. Aber ich bezweifle, dass die Regierung bald etwas tut.
            Daniel | Es posible que los turistas puedan ayudar: menos plástico, más respeto. | Vielleicht können die Touristen helfen: weniger Plastik, mehr Respekt.
            Luis | Tal vez tengas razón. A lo mejor empezamos con nuestra playa este domingo. | Vielleicht hast du recht. Vielleicht fangen wir diesen Sonntag mit unserem Strand an.
            Daniel | ¡Me apunto! | Ich bin dabei!
            """, ["Creo que genera mucho empleo.", "No creo que sea bueno.", "Dudo que el gobierno haga algo.", "Tal vez tengas razón."]),
       Lek(2, "Pro und Contra", "g23", """
            Ana | Quiero comprar un apartamento en la playa para alquilarlo a turistas. ¿Qué piensas? | Ich will eine Wohnung am Strand kaufen, um sie an Touristen zu vermieten. Was meinst du?
            Daniel | Por un lado, es una buena inversión. Por otro lado, es mucho trabajo. | Einerseits ist es eine gute Investition. Andererseits ist es viel Arbeit.
            Ana | Aunque es mucho trabajo, me gusta la idea. | Obwohl es viel Arbeit ist, gefällt mir die Idee.
            Daniel | Además, en temporada baja hay pocos turistas; por lo tanto, ganarías menos. | Außerdem gibt es in der Nebensaison wenige Touristen, daher würdest du weniger verdienen.
            Ana | Sí, pero en temporada alta, en cambio, se gana bien. | Ja, aber in der Hochsaison verdient man dagegen gut.
            Daniel | A pesar de eso, yo empezaría con algo pequeño. | Trotzdem würde ich mit etwas Kleinem anfangen.
            Ana | En resumen: buena idea, pero con calma. | Kurz gesagt: gute Idee, aber in Ruhe.
            Daniel | ¡Exacto! | Genau!
            """, ["Por un lado …, por otro lado …", "Aunque es mucho trabajo, …", "Por lo tanto …", "En resumen …"]),
       Lek(3, "Wie ist das Land?", "g24", """
            Amiga de Daniel | Daniel, tú que llevas meses aquí, ¿cómo es la gente? | Daniel, du bist ja schon seit Monaten hier: Wie sind die Leute?
            Daniel | Es muy abierta. Y la comida está riquísima. | Sehr offen. Und das Essen ist superlecker.
            Amiga de Daniel | ¿Es un país rico? | Ist es ein reiches Land?
            Daniel | Hay de todo. Hay familias muy ricas, pero la desigualdad todavía es grande. | Es gibt alles. Es gibt sehr reiche Familien, aber die Ungleichheit ist noch groß.
            Amiga de Daniel | ¿Y las fiestas? | Und die Feste?
            Daniel | El carnaval es en febrero. Este año la fiesta principal es en La Vega. | Der Karneval ist im Februar. Dieses Jahr ist das Hauptfest in La Vega.
            Amiga de Daniel | ¿Y dónde está La Vega? | Und wo liegt La Vega?
            Daniel | Está en el centro del país. La gente está muy orgullosa de su carnaval. | In der Mitte des Landes. Die Leute sind sehr stolz auf ihren Karneval.
            """, ["La gente es muy abierta.", "La comida está riquísima.", "El carnaval es en febrero.", "La Vega está en el centro."]),
      ],
      [L("No creo que ___ (ser) tan difícil.", "sea", "no creo que → Subjuntivo.", de="Ich glaube nicht, dass es so schwierig ist."),
       L("Creo que ___ (tener, tú) razón.", "tienes", "creo que → Indikativ.", de="Ich glaube, du hast recht."),
       L("___ es caro, vale la pena. (obwohl)", "Aunque", "obwohl → aunque.", de="Obwohl es teuer ist, lohnt es sich."),
       L("La fiesta ___ en mi casa.", "es", "Ereignis → ser.", de="Die Feier ist bei mir."),
       A("»Das Essen ist lecker.«", ["La comida está rica.", "La comida es rica."], 0, "lecker → estar rico."),
       A("»Vielleicht gehen wir morgen.« (umgangssprachlich)", ["A lo mejor vamos mañana.", "A lo mejor vayamos mañana."], 0, "a lo mejor + Indikativ."),
       U("Ich bezweifle, dass er kommt.", ["Dudo que venga."], "dudar → Subjuntivo."),
       B("Einerseits ist es schön, andererseits teuer.", ["Por", "un", "lado", "es", "bonito;", "por", "otro", "lado,", "caro."], "por un lado … por otro lado.")]),

    K(9, "Kommunikation", "Nachrichten weitergeben, bei Behörden fragen, eine Wohnung suchen.",
      "Behördengänge brauchen Geduld: Kopien von Pass und Dokumenten mitbringen, früh kommen, freundlich bleiben. Vieles läuft über WhatsApp, auch mit Vermietern, Ärzten und Handwerkern; Sprachnachrichten (»audios«) sind sehr verbreitet. Bei Mietwohnungen sind Kaution und ein Monat Vorauszahlung üblich, und es lohnt sich zu fragen, ob es Notstrom gibt.",
      [Lek(1, "Kannst du ihm etwas ausrichten?", "g25", """
            Carmen | ¿Aló? | Hallo?
            Daniel | Hola, Carmen. ¿Está Luis? | Hallo, Carmen. Ist Luis da?
            Carmen | No, salió. ¿Quieres dejarle un recado? | Nein, er ist weg. Willst du ihm etwas ausrichten lassen?
            Daniel | Sí, por favor. Dile que el sábado no puedo ir a la playa. | Ja, bitte. Sag ihm, dass ich am Samstag nicht an den Strand kann.
            Carmen | ¿Pasó algo? | Ist etwas passiert?
            Daniel | Mi jefe me dijo que tenía que trabajar. Pero el domingo estoy libre. | Mein Chef hat mir gesagt, dass ich arbeiten muss. Aber am Sonntag habe ich frei.
            Carmen | Está bien. Le digo que te llame el domingo por la mañana, ¿no? | In Ordnung. Ich sage ihm, dass er dich am Sonntagmorgen anrufen soll, ja?
            Daniel | Perfecto. Y dile que me prometió una camiseta del Licey. | Perfekt. Und sag ihm, dass er mir ein Trikot von Licey versprochen hat.
            Carmen | ¡Ja, ja! Se lo digo. | Haha! Ich sag's ihm.
            """, ["¿Quieres dejarle un recado?", "Dile que no puedo ir.", "Me dijo que tenía que trabajar.", "Se lo digo."],
            notiz="»¿Aló?« ist in Teilen Lateinamerikas die übliche Begrüßung am Telefon, in Mexiko »¿Bueno?«, in Spanien »¿Diga?«. Licey ist ein bekannter Baseballverein."),
       Lek(2, "Bei der Behörde", "g26", """
            Daniel | Buenos días. ¿Me podría decir dónde tengo que pedir la extensión de la visa? | Guten Morgen. Könnten Sie mir sagen, wo ich die Verlängerung des Visums beantragen muss?
            Empleado | En la ventanilla tres. ¿Sabe qué documentos necesita? | Am Schalter drei. Wissen Sie, welche Dokumente Sie brauchen?
            Daniel | No estoy seguro. No sé si necesito una foto. | Ich bin mir nicht sicher. Ich weiß nicht, ob ich ein Foto brauche.
            Empleado | Sí: dos fotos, el pasaporte y una fotocopia. Y llene este formulario. | Ja: zwei Fotos, den Pass und eine Kopie. Und füllen Sie dieses Formular aus.
            Daniel | ¿Me puede explicar qué significa esta parte? | Können Sie mir erklären, was dieser Teil bedeutet?
            Empleado | Aquí escribe cuándo llegó al país y cuánto tiempo quiere quedarse. | Hier schreiben Sie, wann Sie ins Land gekommen sind und wie lange Sie bleiben wollen.
            Daniel | Gracias. ¿Y sabe cuánto tarda el trámite? | Danke. Und wissen Sie, wie lange das Verfahren dauert?
            Empleado | Unas dos semanas. Le avisamos por correo. | Etwa zwei Wochen. Wir benachrichtigen Sie per E-Mail.
            """, ["¿Me podría decir dónde …?", "No sé si necesito una foto.", "¿Me puede explicar qué significa …?", "¿Sabe cuánto tarda?"],
            notiz="Regeln zu Visa und Aufenthaltsdauer ändern sich. Vor der Reise bei der Botschaft oder offiziellen Stellen nachsehen."),
       Lek(3, "Eine Wohnung suchen", "g27", """
            Daniel | Buenas tardes. Llamo por el anuncio del apartamento en el que vive la familia Pérez. | Guten Tag. Ich rufe wegen der Anzeige für die Wohnung an, in der Familie Pérez wohnt.
            Dueño | Sí, ellos se mudan en mayo. ¿Lo busca amueblado? | Ja, sie ziehen im Mai aus. Suchen Sie sie möbliert?
            Daniel | Sí. ¿Tiene planta eléctrica? | Ja. Gibt es einen Generator?
            Dueño | Tiene inversor, lo cual es muy práctico durante los apagones. | Es gibt einen Wechselrichter, was bei Stromausfällen sehr praktisch ist.
            Daniel | ¿Y cuánto es el depósito? | Und wie hoch ist die Kaution?
            Dueño | Un mes. El contrato de alquiler es por un año. | Ein Monat. Der Mietvertrag läuft ein Jahr.
            Daniel | ¿Con quién tengo que hablar para verlo? | Mit wem muss ich sprechen, um sie zu besichtigen?
            Dueño | Con el portero, a quien le dejo las llaves. Es el señor cuya hija trabaja en el banco. | Mit dem Pförtner, dem ich die Schlüssel lasse. Das ist der Herr, dessen Tochter in der Bank arbeitet.
            """, ["El apartamento en el que …", "Lo cual es muy práctico.", "¿Con quién tengo que hablar?", "Es el señor cuya hija …"]),
      ],
      [L("»Estoy enfermo.« → Dijo que ___ enfermo.", "estaba", "Präsens → imperfecto.", de="Er sagte, dass er krank sei."),
       L("»Llámame.« → Dice que lo ___.", "llames", "Aufforderung → Subjuntivo.", de="Er sagt, du sollst ihn anrufen."),
       L("No sé ___ está la oficina. (wo)", "dónde", "Fragewort mit Akzent.", de="Ich weiß nicht, wo das Büro ist."),
       L("La casa en ___ que vivo es bonita.", "la", "en la que.", de="Das Haus, in dem ich wohne, ist schön."),
       A("»Er fragte, ob ich Zeit habe.«", ["Me preguntó si tenía tiempo.", "Me preguntó sí tenía tiempo."], 0, "ob = si."),
       A("»die Frau, deren Haus wir mieten«", ["la señora cuya casa alquilamos", "la señora cuyo casa alquilamos"], 0, "cuya passt sich an casa an."),
       U("Wissen Sie, wann die Bank öffnet?", ["¿Sabe a qué hora abre el banco?", "¿Sabe cuándo abre el banco?"], "¿Sabe a qué hora …?"),
       B("Er hat versprochen, dass er kommen würde.", ["Prometió", "que", "vendría."], "Futur → Konditional.")]),

    K(10, "Unterwegs in Lateinamerika", "Pannen meistern, bei Freunden zu Gast sein, durch mehrere Länder reisen.",
      "Lateinamerika teilt eine Sprache, aber nicht alle Wörter: Auto ist »carro«, »auto« oder »coche«, der Bus »guagua«, »camión« oder »colectivo«. Mit Standardspanisch wirst du überall verstanden. Wer eingeladen ist, bringt eine Kleinigkeit mit (Nachtisch, Getränke), lobt das Essen und bleibt nach dem Essen noch sitzen: Die »sobremesa« ist oft der schönste Teil.",
      [Lek(1, "Panne auf der Landstraße", "g28", """
            Daniel | ¡Ay, no! El motor hace un ruido raro. | Oh nein! Der Motor macht ein komisches Geräusch.
            Carmen | Para el carro. ¿Hay algún taller cerca? | Halt an. Gibt es eine Werkstatt in der Nähe?
            Daniel | No veo ninguno. Y no hay señal. | Ich sehe keine. Und es gibt keinen Empfang.
            Carmen | Mira, viene alguien en moto. ¡Señor! ¿Nos puede ayudar? | Schau, da kommt jemand auf dem Motorrad. Herr! Können Sie uns helfen?
            Señor | Claro. Hay un mecánico en el pueblo, a cinco minutos. Cualquier persona les dice dónde está. | Klar. Im Dorf gibt es einen Mechaniker, fünf Minuten von hier. Jeder kann Ihnen sagen, wo er ist.
            Daniel | ¿Puede llamarlo? | Können Sie ihn anrufen?
            Señor | Ahorita lo llamo. Todo el mundo lo conoce. | Ich rufe ihn gleich an. Jeder kennt ihn.
            Carmen | Muchísimas gracias. ¡Es usted muy amable! | Vielen, vielen Dank. Sie sind sehr freundlich!
            """, ["¿Hay algún taller cerca?", "No veo ninguno.", "Viene alguien.", "Todo el mundo lo conoce."]),
       Lek(2, "Zu Gast bei Freunden", "g29", """
            Anfitriona | ¡Pasen, pasen! Siéntense. ¿Les sirvo un cafecito? | Kommt rein, kommt rein! Setzt euch. Soll ich euch ein Käffchen machen?
            Daniel | Sí, gracias. Le traje un pastelito para el postre. | Ja, danke. Ich habe Ihnen einen kleinen Kuchen zum Nachtisch mitgebracht.
            Anfitriona | ¡Ay, qué amable! La comida está casi lista. Un momentito. | Oh, wie nett! Das Essen ist fast fertig. Einen kleinen Moment.
            Daniel | Huele riquísimo. | Es riecht superlecker.
            Anfitriona | Es sancocho, la receta de mi abuela. ¡Buen provecho! | Das ist Sancocho, das Rezept meiner Großmutter. Guten Appetit!
            Daniel | ¡Está buenísimo! | Es ist superlecker!
            Anfitriona | ¿Te sirvo más? Hay muchísimo. | Soll ich dir nachgeben? Es gibt jede Menge.
            Daniel | Un poquito más, pero solo un poquito. ¡Ya estoy lleno! | Ein kleines bisschen noch, aber nur ein bisschen. Ich bin schon satt!
            Anfitriona | Entonces brindemos. ¡Por los amigos! | Dann lasst uns anstoßen. Auf die Freunde!
            """, ["¿Les sirvo un cafecito?", "Un momentito.", "¡Buen provecho!", "Ya estoy lleno."],
            notiz="Sancocho ist ein kräftiger Eintopf mit Fleisch und Wurzelgemüse, den es in vielen Ländern der Karibik und Südamerikas gibt."),
       Lek(3, "Reise durch mehrere Länder", "g30", """
            Mochilera | ¿Cuánto tiempo llevas viajando? | Wie lange bist du schon unterwegs?
            Daniel | Llevo dos meses. Empecé en la República Dominicana y ahora ando por Colombia. | Seit zwei Monaten. Ich habe in der Dominikanischen Republik angefangen und jetzt bin ich in Kolumbien unterwegs.
            Mochilera | ¿Y cómo va el español? | Und wie läuft's mit dem Spanisch?
            Daniel | Poco a poco voy entendiendo los acentos. Cada país tiene su ritmo. | Nach und nach verstehe ich die Akzente. Jedes Land hat seinen Rhythmus.
            Mochilera | ¿Sigues viajando hacia el sur? | Reist du weiter nach Süden?
            Daniel | Sí, quiero cruzar la frontera con Ecuador y seguir hasta Perú. | Ja, ich will die Grenze nach Ecuador überqueren und weiter bis Peru.
            Mochilera | Cuidado con la altura en el altiplano. Ve despacio. | Vorsicht mit der Höhe im Hochland. Mach langsam.
            Daniel | Gracias. ¡Sigo aprendiendo cada día! | Danke. Ich lerne jeden Tag weiter dazu!
            """, ["Llevo dos meses viajando.", "Ando por Colombia.", "Poco a poco voy entendiendo.", "Sigo aprendiendo cada día."]),
      ],
      [L("¿Hay ___ taller cerca? (irgendeine)", "algún", "vor männlichem Nomen: algún.", de="Gibt es eine Werkstatt in der Nähe?"),
       L("No hay ___ aquí. (niemand)", "nadie", "niemand → nadie.", de="Hier ist niemand."),
       L("café → ___ (klein, freundlich)", "cafecito", "-é → -cito.", de="Käffchen"),
       L("Poco a poco ___ (ir, yo) entendiendo.", "voy", "ir + -ando.", de="Nach und nach verstehe ich."),
       A("»noch ein Bier«", ["otra cerveza", "una otra cerveza"], 0, "otro ohne un."),
       A("»ahorita« kann heißen …", ["sofort oder gleich irgendwann", "nie"], 0, "Je nach Land."),
       U("Ich bin seit zwei Monaten unterwegs.", ["Llevo dos meses viajando."], "llevar + Zeit + -ando."),
       B("Alle kennen ihn.", ["Todo", "el", "mundo", "lo", "conoce."], "todo el mundo + Einzahl.")]),
]
