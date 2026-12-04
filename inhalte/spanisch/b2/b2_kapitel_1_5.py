# B2, Kapitel 1 bis 5: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(1, "Lebenswege", "Über den eigenen Weg sprechen, Erziehung und Auswanderung.",
      "Fast jede Familie in der Dominikanischen Republik hat Angehörige im Ausland, vor allem in New York, Miami oder Spanien. Viele schicken Geld nach Hause (»remesas«), das für viele Familien sehr wichtig ist. Wer zurückkehrt, wird oft gefragt, wie es »allá« (dort drüben) war. Auf Fragen nach dem Lebensweg antwortet man offen und gern ausführlich.",
      [Lek(1, "Was ich erreicht habe", "g01", """
            Carmen | ¡Daniel! Me alegra que hayas vuelto. ¿Cómo te fue en Alemania? | Daniel! Schön, dass du zurück bist. Wie war es in Deutschland?
            Daniel | Bien. Terminé un proyecto muy difícil. Fue un reto enorme. | Gut. Ich habe ein sehr schwieriges Projekt abgeschlossen. Es war eine riesige Herausforderung.
            Carmen | ¡Qué orgullo! Seguro que fue mucho esfuerzo. | Wie toll! Bestimmt war das viel Mühe.
            Daniel | Muchísimo. Pero no me arrepiento. Ahora empieza una nueva etapa. | Sehr viel. Aber ich bereue es nicht. Jetzt beginnt ein neuer Abschnitt.
            Carmen | ¿Y Luis? No creo que haya terminado su carrera todavía. | Und Luis? Ich glaube nicht, dass er sein Studium schon abgeschlossen hat.
            Daniel | Pues sí, la terminó en junio. Es posible que ya haya encontrado trabajo. | Doch, er hat es im Juni abgeschlossen. Vielleicht hat er schon Arbeit gefunden.
            Carmen | ¡Qué bien! A lo largo de los años ha superado muchos obstáculos. | Wie schön! Im Laufe der Jahre hat er viele Hindernisse überwunden.
            Daniel | Sí. ¡Le deseo mucho éxito! | Ja. Ich wünsche ihm viel Erfolg!
            """, ["Me alegra que hayas vuelto.", "Fue un reto enorme.", "No me arrepiento.", "Es posible que ya haya encontrado trabajo."]),
       Lek(2, "Wie wir erzogen wurden", "g02", """
            Ana | ¿Tus padres eran estrictos? | Waren deine Eltern streng?
            Daniel | Bastante. Mi padre exigía que hiciéramos los deberes antes de jugar. | Ziemlich. Mein Vater verlangte, dass wir die Hausaufgaben vor dem Spielen machten.
            Ana | Los míos también. No me dejaban salir de noche hasta los dieciocho. | Meine auch. Sie ließen mich bis achtzehn nachts nicht ausgehen.
            Daniel | ¿Y si no te portabas bien? | Und wenn du dich nicht benommen hast?
            Ana | Me castigaban sin televisión. Pero mi abuela me mimaba muchísimo. | Dann gab es kein Fernsehen. Aber meine Großmutter verwöhnte mich sehr.
            Daniel | ¡Igual que la mía! Insistía en que comiera más, aunque estuviera lleno. | Genau wie meine! Sie bestand darauf, dass ich mehr aß, auch wenn ich satt war.
            Ana | Ahora entiendo que querían que fuéramos independientes. | Jetzt verstehe ich, dass sie wollten, dass wir selbstständig werden.
            Daniel | Sí, y nos dieron mucha libertad en otras cosas. | Ja, und in anderen Dingen gaben sie uns viel Freiheit.
            """, ["Mis padres eran estrictos.", "No me dejaban salir de noche.", "Querían que fuéramos independientes.", "Mi abuela me mimaba."],
            notiz="»hacer los deberes« = Hausaufgaben machen. In Lateinamerika sagt man auch »hacer la tarea«."),
       Lek(3, "Auswandern", "g03", """
            Luis | Mis tíos emigraron a Nueva York cuando yo era niño. | Meine Onkel und Tanten sind ausgewandert, als ich ein Kind war.
            Daniel | ¿Por qué se fueron? | Warum sind sie weggegangen?
            Luis | Querían que sus hijos tuvieran más oportunidades. | Sie wollten, dass ihre Kinder mehr Chancen haben.
            Daniel | ¿Y les costó adaptarse? | Und fiel es ihnen schwer, sich anzupassen?
            Luis | Mucho. Mi tía dice que lo más duro fue el desarraigo. Echaba de menos todo. | Sehr. Meine Tante sagt, das Schwerste war die Entwurzelung. Sie vermisste alles.
            Daniel | Te entiendo. A veces yo también siento nostalgia de mi pueblo. | Ich verstehe dich. Manchmal habe ich auch Sehnsucht nach meinem Dorf.
            Luis | ¿Y por qué diste el paso de venir aquí? | Und warum hast du den Schritt gewagt, hierherzukommen?
            Daniel | Quería que mi vida cambiara de rumbo. Un amigo me aconsejó que viniera un año. | Ich wollte meinem Leben eine neue Richtung geben. Ein Freund riet mir, für ein Jahr zu kommen.
            Luis | ¡Y ya llevas casi dos! | Und jetzt bist du schon fast zwei Jahre hier!
            """, ["Querían que sus hijos tuvieran más oportunidades.", "Me costó adaptarme.", "Echo de menos a mi familia.", "Me aconsejó que viniera."]),
      ],
      [L("Me alegra que ___ (tú, venir).", "hayas venido", "haya + Partizip.", de="Es freut mich, dass du gekommen bist."),
       L("dijeron → que yo ___", "dijera", "-ron weg, -ra dazu.", de="dass ich sagte"),
       L("Mis padres querían que ___ (yo, estudiar).", "estudiara", "Vergangenheit → imperfecto de subjuntivo.", de="Meine Eltern wollten, dass ich studiere."),
       L("Te pido que me ___ (tú, ayudar).", "ayudes", "Präsens → Subj. Präsens.", de="Ich bitte dich, mir zu helfen."),
       A("»Ich bezweifle, dass er schon angekommen ist.«", ["Dudo que ya haya llegado.", "Dudo que ya ha llegado."], 0, "Zweifel → Subjuntivo."),
       A("Welche Form ist richtig?", ["tuviéramos", "tuvieramos"], 0, "nosotros mit Akzent."),
       U("Er riet mir zu warten.", ["Me aconsejó que esperara.", "Me aconsejó esperar."], "aconsejó → esperara."),
       B("Ich vermisse meine Familie.", ["Echo", "de", "menos", "a", "mi", "familia."], "echar de menos a.")]),

    K(2, "Was wäre, wenn …", "Träume, verpasste Gelegenheiten und Vergleiche mit dem Unwirklichen.",
      "Die Lotterie (»la lotería«) ist in der Dominikanischen Republik allgegenwärtig: An fast jeder Ecke steht eine »banca de lotería«. Über Lottoträume zu reden ist ein beliebtes Gesprächsthema – mit viel Humor. Häufig hört man: »Si Dios quiere« (so Gott will) bei Plänen und Wünschen.",
      [Lek(1, "Wenn ich im Lotto gewinnen würde", "g04", """
            Luis | ¿Qué harías si ganaras la lotería? | Was würdest du tun, wenn du im Lotto gewinnen würdest?
            Daniel | Primero me compraría una finca en las montañas. | Zuerst würde ich mir einen Hof in den Bergen kaufen.
            Luis | ¿No en la playa? | Nicht am Strand?
            Daniel | No, en Jarabacoa. Allí hace fresco. ¿Y tú? | Nein, in Jarabacoa. Dort ist es kühl. Und du?
            Luis | Si yo tuviera tanto dinero, donaría una parte a una fundación. | Wenn ich so viel Geld hätte, würde ich einen Teil einer Stiftung spenden.
            Daniel | ¡Qué generoso! Yo también me daría algún capricho, claro. | Wie großzügig! Ich würde mir natürlich auch etwas gönnen.
            Luis | Supongamos que no ganas. ¿Qué harías con un año libre? | Nehmen wir an, du gewinnst nicht. Was würdest du mit einem Jahr frei machen?
            Daniel | Viajaría por toda América Latina. ¡Es el sueño de mi vida! | Ich würde durch ganz Lateinamerika reisen. Das ist mein Lebenstraum!
            """, ["¿Qué harías si ganaras la lotería?", "Me compraría una finca.", "Si tuviera tanto dinero, …", "Es el sueño de mi vida."],
            notiz="Jarabacoa liegt in den Bergen im Zentrum des Landes und ist bekannt für kühleres Klima, Flüsse und Kaffee."),
       Lek(2, "Hätte ich das gewusst", "g05", """
            Carmen | ¿Qué tal la excursión a Samaná? | Wie war der Ausflug nach Samaná?
            Daniel | Un desastre. Si hubiéramos salido a tiempo, habríamos visto las ballenas. | Eine Katastrophe. Wären wir rechtzeitig losgefahren, hätten wir die Wale gesehen.
            Carmen | ¿Qué pasó? | Was ist passiert?
            Daniel | Me equivoqué de autobús. Pasé por alto que había dos salidas. | Ich habe den falschen Bus genommen. Ich habe übersehen, dass es zwei Abfahrten gab.
            Carmen | ¡Ay! De haberlo sabido, te habría llevado yo. | Oh! Hätte ich das gewusst, hätte ich dich gefahren.
            Daniel | Lamento no haberte preguntado. Perdí una ocasión única. | Ich bedaure, dich nicht gefragt zu haben. Ich habe eine einmalige Gelegenheit verpasst.
            Carmen | No te preocupes. La temporada dura hasta marzo. | Mach dir keine Sorgen. Die Saison geht bis März.
            Daniel | Entonces la próxima vez aprovecho y te pregunto antes. | Dann nutze ich es nächstes Mal und frage dich vorher.
            """, ["Si hubiéramos salido a tiempo, …", "Me equivoqué de autobús.", "De haberlo sabido, …", "Lamento no haberte preguntado."],
            notiz="Von etwa Mitte Januar bis Mitte März kommen Buckelwale in die Bucht von Samaná. Die genauen Zeiten schwanken je nach Jahr."),
       Lek(3, "Als ob", "g06", """
            Ana | ¿Viste al nuevo vecino? Habla como si fuera el dueño del edificio. | Hast du den neuen Nachbarn gesehen? Er redet, als ob ihm das Haus gehören würde.
            Daniel | Sí. Y presume como si tuviera mucho dinero. | Ja. Und er gibt an, als ob er viel Geld hätte.
            Ana | Ayer fingió que no me conocía. | Gestern tat er so, als ob er mich nicht kennen würde.
            Daniel | Las apariencias engañan. A lo mejor es tímido. | Der Schein trügt. Vielleicht ist er schüchtern.
            Ana | ¿Tímido? ¡Ni que fuera un niño! | Schüchtern? Als ob er ein Kind wäre!
            Daniel | Bueno, a mí me trata como si fuéramos amigos de toda la vida. | Na ja, mich behandelt er, als wären wir alte Freunde.
            Ana | ¿De verdad? Le tengo un poco de envidia a tu paciencia. | Wirklich? Ich beneide dich ein bisschen um deine Geduld.
            Daniel | ¡Ojalá todos los vecinos fueran tan fáciles! | Wenn doch nur alle Nachbarn so einfach wären!
            """, ["Habla como si fuera el dueño.", "Fingió que no me conocía.", "Las apariencias engañan.", "¡Ojalá todos fueran así!"]),
      ],
      [L("Si ___ (yo, tener) tiempo, iría contigo.", "tuviera", "si + imperfecto de subjuntivo.", de="Wenn ich Zeit hätte, würde ich mitkommen."),
       L("Si lo hubiera sabido, ___ (yo, venir).", ["habría venido", "hubiera venido"], "habría + Partizip (gesprochen auch hubiera).", de="Wenn ich es gewusst hätte, wäre ich gekommen."),
       L("Habla como si lo ___ (saber) todo.", "supiera", "como si.", de="Er redet, als wüsste er alles."),
       L("¿Qué ___ (tú, hacer) en mi lugar?", "harías", "Konditional.", de="Was würdest du an meiner Stelle tun?"),
       A("Was ist richtig?", ["Si tendría dinero, viajaría.", "Si tuviera dinero, viajaría."], 1, "Nach si kein Konditional."),
       A("»Wärst du doch hier!«", ["¡Ojalá estés aquí!", "¡Ojalá estuvieras aquí!"], 1, "unerfüllbar → imperfecto."),
       U("Hätte ich das gewusst, wäre ich nicht gegangen.", ["De haberlo sabido, no habría ido.", "Si lo hubiera sabido, no habría ido.", "Si lo hubiera sabido, no hubiera ido."], "irreal Vergangenheit."),
       B("Der Schein trügt.", ["Las", "apariencias", "engañan."], "Redewendung.")]),

    K(3, "Medien und Nachrichten", "Nachrichten verstehen, Vermutungen anstellen, Falschmeldungen erkennen.",
      "Nachrichten verbreiten sich in der Karibik oft zuerst über Sprachnachrichten und Gruppen im Messenger, erst danach über Zeitung und Fernsehen. Gerüchte heißen umgangssprachlich auch »chismes«. Seriöse Zeitungen erscheinen online, viele Menschen hören zudem Radio, besonders auf dem Land.",
      [Lek(1, "Was in der Zeitung steht", "g07", """
            Luis | ¿Leíste el titular de hoy? | Hast du die heutige Schlagzeile gelesen?
            Daniel | No. ¿Qué dice? | Nein. Was steht drin?
            Luis | El nuevo puente fue inaugurado ayer por la alcaldesa. | Die neue Brücke wurde gestern von der Bürgermeisterin eingeweiht.
            Daniel | ¡Por fin! Las obras llevaban tres años. | Endlich! Die Bauarbeiten haben drei Jahre gedauert.
            Luis | Y hay otra noticia: dos personas fueron detenidas en el puerto. | Und es gibt noch eine Nachricht: Zwei Personen wurden im Hafen festgenommen.
            Daniel | ¿Hubo heridos? | Gab es Verletzte?
            Luis | Según el portavoz de la policía, no. El comunicado salió esta mañana. | Laut dem Polizeisprecher nicht. Die Mitteilung kam heute Morgen.
            Daniel | ¿Y la ola de calor? | Und die Hitzewelle?
            Luis | Continúa. Los damnificados de las lluvias del mes pasado fueron atendidos en las escuelas, y ahora hace un calor terrible. | Sie hält an. Die Geschädigten der Regenfälle vom letzten Monat wurden in den Schulen versorgt, und jetzt ist es furchtbar heiß.
            """, ["El puente fue inaugurado ayer.", "Dos personas fueron detenidas.", "¿Hubo heridos?", "Según el portavoz, no."]),
       Lek(2, "Ein rätselhafter Fall", "g08", """
            Carmen | ¿Te enteraste? Desapareció el perro de los vecinos. | Hast du es mitbekommen? Der Hund der Nachbarn ist verschwunden.
            Daniel | ¡No! ¿Cuándo? | Nein! Wann?
            Carmen | Anoche. Serían las once cuando lo vieron por última vez. | Gestern Abend. Es war wohl elf Uhr, als sie ihn zum letzten Mal sahen.
            Daniel | Habrá salido por la puerta del patio. | Er ist wohl durch die Hoftür hinausgelaufen.
            Carmen | Es posible. Pero un testigo dice que vio un carro raro. | Möglich. Aber ein Zeuge sagt, er habe ein seltsames Auto gesehen.
            Daniel | ¿Un ladrón de perros? ¡Qué misterioso! | Ein Hundedieb? Wie rätselhaft!
            Carmen | Sospecho que se habrá asustado con los fuegos artificiales. | Ich vermute, er hat sich wohl wegen des Feuerwerks erschreckt.
            Daniel | Seguro. Ya habrá vuelto a casa. ¡Vamos a preguntar! | Bestimmt. Er ist wohl schon nach Hause zurückgekommen. Lass uns fragen!
            """, ["Serían las once.", "Habrá salido por la puerta.", "Sospecho que se habrá asustado.", "Ya habrá vuelto."],
            notiz="»enterarse de algo« = etwas mitbekommen, erfahren. Sehr häufig: ¿Te enteraste?"),
       Lek(3, "Wahr oder falsch?", "g09", """
            Ana | Mira este video. Dicen que mañana cortan el agua en toda la ciudad. | Schau dir dieses Video an. Es heißt, morgen wird in der ganzen Stadt das Wasser abgestellt.
            Daniel | ¿Cuál es la fuente? | Was ist die Quelle?
            Ana | No sé. Se hizo viral en las redes sociales. | Keine Ahnung. Es ist in den sozialen Netzwerken viral gegangen.
            Daniel | Lo importante es comprobarlo antes de compartirlo. | Das Wichtige ist, es zu prüfen, bevor man es teilt.
            Ana | Tienes razón. Lo malo es que todo se difunde tan rápido. | Du hast recht. Das Schlechte ist, dass sich alles so schnell verbreitet.
            Daniel | Mira: la empresa de agua dice que no es cierto. Es un bulo. | Schau: Die Wasserwerke sagen, dass es nicht stimmt. Es ist eine Falschmeldung.
            Ana | No te imaginas lo fácil que es engañar a la gente. | Du kannst dir nicht vorstellen, wie leicht man Leute täuschen kann.
            Daniel | Por eso lo que leo en internet siempre lo compruebo en una página fiable. | Darum überprüfe ich, was ich im Internet lese, immer auf einer zuverlässigen Seite.
            """, ["¿Cuál es la fuente?", "Lo importante es comprobarlo.", "Lo malo es que todo se difunde rápido.", "No te imaginas lo fácil que es."]),
      ],
      [L("La catedral ___ construida en el siglo dieciséis.", "fue", "Vorgang → ser.", de="Die Kathedrale wurde im 16. Jahrhundert gebaut."),
       L("La tienda ___ cerrada los domingos.", "está", "Zustand → estar.", de="Der Laden ist sonntags geschlossen."),
       L("No contesta. Se ___ dormido.", "habrá", "Vermutung → habrá + Partizip.", de="Er geht nicht ran. Er ist wohl eingeschlafen."),
       L("___ bueno es que no llueve.", "Lo", "lo + Adjektiv.", de="Das Gute ist, dass es nicht regnet."),
       A("»Als er ankam, war es wohl Mitternacht.«", ["Cuando llegó, sería medianoche.", "Cuando llegó, será medianoche."], 0, "Vergangenheit → Konditional."),
       A("Was klingt im Alltag natürlicher?", ["Detuvieron a dos hombres.", "Dos hombres fueron detenidos por la policía."], 0, "Alltag: 3. Person Mehrzahl."),
       U("Was du sagst, stimmt nicht.", ["Lo que dices no es cierto.", "Lo que dices no es verdad."], "lo que."),
       B("Das Video ging viral.", ["El", "video", "se", "hizo", "viral."], "hacerse viral.")]),

    K(4, "Arbeit und Verhandeln", "Bedingungen stellen, abwägen, Stellen suchen.",
      "Im Berufsleben spielen persönliche Beziehungen eine große Rolle. Man nimmt sich Zeit für Smalltalk, bevor es ums Geschäft geht. Direktes »Nein« wirkt oft unhöflich; man sagt eher »Lo voy a pensar« oder »Vamos a ver«. Titel wie »licenciado« (Akademiker) oder »ingeniero« werden im Alltag häufig als Anrede benutzt.",
      [Lek(1, "Unter einer Bedingung", "g10", """
            Jefa | Daniel, le hago una propuesta: un contrato de seis meses en la oficina de Punta Cana. | Daniel, ich mache Ihnen einen Vorschlag: ein Vertrag über sechs Monate im Büro in Punta Cana.
            Daniel | Me interesa. Acepto, con tal de que pueda trabajar dos días desde casa. | Das interessiert mich. Ich nehme an, vorausgesetzt, ich kann zwei Tage von zu Hause arbeiten.
            Jefa | Es posible, siempre que esté localizable. | Das ist möglich, sofern Sie erreichbar sind.
            Daniel | Claro. Pero esta cláusula no me convence. | Natürlich. Aber diese Klausel überzeugt mich nicht.
            Jefa | ¿Cuál? ¿La de las horas extra? | Welche? Die zu den Überstunden?
            Daniel | Sí. Le hago una contraoferta: horas extra solo en caso de que haya una emergencia. | Ja. Ich mache Ihnen ein Gegenangebot: Überstunden nur, falls es einen Notfall gibt.
            Jefa | Me parece justo. ¿Y si al final quiere quedarse más tiempo? | Das finde ich fair. Und wenn Sie am Ende länger bleiben wollen?
            Daniel | Podemos prorrogar el contrato, a menos que encuentren a alguien mejor. | Wir können den Vertrag verlängern, es sei denn, Sie finden jemand Besseren.
            Jefa | ¡Trato hecho! | Abgemacht!
            """, ["Acepto, con tal de que …", "Siempre que esté localizable.", "En caso de que haya una emergencia.", "A menos que encuentren a alguien mejor."]),
       Lek(2, "Bleiben oder gehen?", "g11", """
            Luis | Me ofrecieron un ascenso, pero en otra ciudad. | Man hat mir eine Beförderung angeboten, aber in einer anderen Stadt.
            Daniel | ¡Felicidades! Te lo mereces. ¿Vas a aceptar? | Glückwunsch! Du hast es verdient. Wirst du annehmen?
            Luis | No sé. Aunque gano poco aquí, el ambiente laboral es excelente. | Ich weiß nicht. Obwohl ich hier wenig verdiene, ist das Arbeitsklima hervorragend.
            Daniel | Y tus colegas son como familia. | Und deine Kollegen sind wie eine Familie.
            Luis | Exacto. Aunque me den un aumento de sueldo, no sé si quiero tanta responsabilidad. | Genau. Auch wenn sie mir eine Gehaltserhöhung geben, weiß ich nicht, ob ich so viel Verantwortung will.
            Daniel | ¿Y si renuncias y buscas algo nuevo aquí? | Und wenn du kündigst und hier etwas Neues suchst?
            Luis | Ni hablar. Busco estabilidad, aunque gane menos. | Auf keinen Fall. Ich suche Sicherheit, auch wenn ich weniger verdiene.
            Daniel | Entonces ya tienes tu respuesta. | Dann hast du ja deine Antwort.
            """, ["Te lo mereces.", "Aunque gano poco, …", "Aunque me den un aumento, …", "Busco estabilidad, aunque gane menos."],
            notiz="»Ni hablar« = Kommt nicht in Frage. Sehr häufig im Alltag."),
       Lek(3, "Die Stellenanzeige", "g12", """
            Ana | Mira esta oferta: «Buscamos guía turístico que domine el alemán y el español». | Schau dir diese Anzeige an: »Wir suchen einen Reiseleiter, der Deutsch und Spanisch beherrscht.«
            Daniel | ¡Es perfecto para mí! ¿Cuáles son los requisitos? | Das ist perfekt für mich! Was sind die Voraussetzungen?
            Ana | «Persona proactiva, que tenga experiencia previa y que sea flexible». | »Eigeninitiative, Vorerfahrung und Flexibilität.«
            Daniel | Experiencia tengo poca. No conozco a nadie que haya trabajado de guía. | Erfahrung habe ich wenig. Ich kenne niemanden, der als Reiseleiter gearbeitet hat.
            Ana | Yo tengo una amiga que trabaja en esa agencia. Te puede ayudar. | Ich habe eine Freundin, die in dieser Agentur arbeitet. Sie kann dir helfen.
            Daniel | ¡Genial! ¿Ofrecen capacitación? | Toll! Bieten sie Schulungen an?
            Ana | Sí. Escribe una carta de presentación breve y postúlate hoy mismo. | Ja. Schreib ein kurzes Anschreiben und bewirb dich noch heute.
            Daniel | ¿Hay algún puesto vacante que empiece ya en enero? | Gibt es eine offene Stelle, die schon im Januar beginnt?
            Ana | Justo este. ¡Suerte! | Genau diese. Viel Glück!
            """, ["Buscamos a alguien que domine el alemán.", "No conozco a nadie que haya trabajado de guía.", "Tengo una amiga que trabaja allí.", "¿Hay algún puesto que empiece en enero?"]),
      ],
      [L("Voy, a menos que ___ (llover).", "llueva", "a menos que + Subjuntivo.", de="Ich komme, es sei denn, es regnet."),
       L("En caso de que ___ (haber) un problema, llámame.", "haya", "en caso de que.", de="Falls es ein Problem gibt, ruf mich an."),
       L("Aunque ___ (estar) cansado hoy, voy a trabajar. (Tatsache)", "estoy", "Tatsache → Indikativ.", de="Obwohl ich heute müde bin, gehe ich arbeiten."),
       L("Busco a alguien que ___ (saber) inglés.", "sepa", "gesucht → Subjuntivo.", de="Ich suche jemanden, der Englisch kann."),
       A("»Selbst wenn sie mir mehr zahlten, würde ich nicht bleiben.«", ["Aunque me pagaran más, no me quedaría.", "Aunque me pagan más, no me quedaría."], 0, "irreal → imperfecto de subjuntivo."),
       A("»Ich habe einen Kollegen, der Deutsch spricht.«", ["Tengo un colega que habla alemán.", "Tengo un colega que hable alemán."], 0, "existiert → Indikativ."),
       U("Ich helfe dir, vorausgesetzt, du lädst mich ein.", ["Te ayudo con tal de que me invites.", "Te ayudo siempre que me invites."], "con tal de que + Subjuntivo."),
       B("Du hast es verdient.", ["Te", "lo", "mereces."], "merecer.")]),

    K(5, "Stadt und Verwaltung", "Behördengänge, Probleme im Viertel, Stadt und Land vergleichen.",
      "Behördengänge brauchen Geduld. Viele Ämter haben feste Öffnungszeiten am Vormittag, Kopien und Passfotos sollte man immer dabeihaben. In vielen Vierteln organisieren sich Anwohner in »juntas de vecinos« (Nachbarschaftsvereinen), um sich bei der Stadt für Straßen, Beleuchtung oder Müllabfuhr einzusetzen.",
      [Lek(1, "Auf dem Amt", "g13", """
            Daniel | Buenos días. Vengo por el permiso de residencia. Como me dijeron que faltaba un documento, lo traigo hoy. | Guten Morgen. Ich komme wegen der Aufenthaltsgenehmigung. Da man mir sagte, dass ein Dokument fehlt, bringe ich es heute.
            Empleada | A ver… Su expediente está en revisión. Ya que está aquí, ¿trae el certificado de antecedentes? | Mal sehen … Ihre Akte wird geprüft. Da Sie schon hier sind, haben Sie das Führungszeugnis dabei?
            Daniel | Sí, aquí está. Y la solicitud firmada. | Ja, hier ist es. Und der unterschriebene Antrag.
            Empleada | Perfecto. Su pasaporte tiene que estar vigente al menos seis meses más. | Perfekt. Ihr Pass muss noch mindestens sechs Monate gültig sein.
            Daniel | Lo está. ¿Cuánto tarda en tramitarse? | Das ist er. Wie lange dauert die Bearbeitung?
            Empleada | Dado que hay muchas solicitudes, unas seis semanas. | Da es viele Anträge gibt, etwa sechs Wochen.
            Daniel | ¡Qué burocracia! | Was für eine Bürokratie!
            Empleada | Lo sé. Puesto que ya tiene todo, solo tiene que esperar nuestra llamada. | Ich weiß. Da Sie jetzt alles haben, müssen Sie nur auf unseren Anruf warten.
            """, ["Como faltaba un documento, …", "Ya que está aquí, …", "Dado que hay muchas solicitudes, …", "¿Cuánto tarda en tramitarse?"],
            notiz="Die Unterlagen für Aufenthaltsgenehmigungen ändern sich. Vorher immer bei der zuständigen Behörde nachfragen."),
       Lek(2, "Probleme im Viertel", "g14", """
            Vecina | ¿Viste la calle? Llovió toda la noche, así que se inundó otra vez. | Hast du die Straße gesehen? Es hat die ganze Nacht geregnet, also wurde sie wieder überschwemmt.
            Daniel | Sí. El alcantarillado es muy viejo; por consiguiente, no aguanta tanta agua. | Ja. Die Kanalisation ist sehr alt; folglich hält sie so viel Wasser nicht aus.
            Vecina | Y para colmo, el alumbrado no funciona desde hace semanas. | Und obendrein funktioniert die Straßenbeleuchtung seit Wochen nicht.
            Daniel | Además hay baches por todas partes y no hay acera, de modo que caminamos por la calle. | Außerdem gibt es überall Schlaglöcher, und es gibt keinen Bürgersteig, sodass wir auf der Straße gehen.
            Vecina | La junta de vecinos va a presentar una reclamación en la alcaldía. | Der Nachbarschaftsverein reicht eine Beschwerde beim Bürgermeisteramt ein.
            Daniel | Buena idea. Los servicios públicos han mejorado; no obstante, nuestro barrio sigue igual. | Gute Idee. Die öffentlichen Leistungen haben sich verbessert; dennoch bleibt unser Viertel, wie es ist.
            Vecina | ¿Vienes a la reunión el jueves? | Kommst du am Donnerstag zum Treffen?
            Daniel | Claro. Hay que reclamar juntos, de modo que nos escuchen. | Klar. Wir müssen gemeinsam Druck machen, damit sie uns zuhören.
            """, ["Llovió mucho, así que se inundó.", "Por consiguiente, no aguanta.", "No obstante, nuestro barrio sigue igual.", "De modo que nos escuchen."]),
       Lek(3, "Stadt oder Land?", "g15", """
            Ana | ¿Dónde te gustaría vivir: en la capital o en el campo? | Wo würdest du gern leben: in der Hauptstadt oder auf dem Land?
            Daniel | Cuanto más tiempo paso en la ciudad, más echo de menos la tranquilidad. | Je mehr Zeit ich in der Stadt verbringe, desto mehr vermisse ich die Ruhe.
            Ana | Es verdad. Hay cada vez más tráfico y cada vez menos espacios verdes. | Das stimmt. Es gibt immer mehr Verkehr und immer weniger Grünflächen.
            Daniel | Y el costo de vida ha subido mucho. Los alquileres están por las nubes. | Und die Lebenshaltungskosten sind stark gestiegen. Die Mieten sind unbezahlbar.
            Ana | Pero en las zonas rurales hay menos servicios: médicos, escuelas… | Aber in ländlichen Gebieten gibt es weniger Angebote: Ärzte, Schulen …
            Daniel | Cierto. Tanto la ciudad como el campo tienen ventajas. | Stimmt. Sowohl die Stadt als auch das Land haben Vorteile.
            Ana | Yo vivo en la periferia: la calidad de vida es superior a la del centro. | Ich wohne am Stadtrand: Die Lebensqualität ist höher als im Zentrum.
            Daniel | Entonces, cuanto antes me mude yo también, mejor. | Dann gilt: Je früher ich auch umziehe, desto besser.
            """, ["Cuanto más tiempo paso aquí, más …", "Hay cada vez más tráfico.", "Tanto la ciudad como el campo …", "Cuanto antes, mejor."],
            notiz="»estar por las nubes« = in den Wolken sein, also extrem teuer."),
      ],
      [L("___ no había autobús, fuimos a pie. (Satzanfang)", "Como", "como am Satzanfang.", de="Da kein Bus fuhr, gingen wir zu Fuß."),
       L("Llovió mucho, ___ que la calle se inundó. (sodass)", "de modo", "de modo que = sodass.", de="Es regnete viel, sodass die Straße überflutet wurde."),
       L("Cuanto más practico, ___ hablo. (besser)", "mejor", "cuanto más … mejor.", de="Je mehr ich übe, desto besser spreche ich."),
       L("Hay ___ vez menos árboles.", "cada", "cada vez menos.", de="Es gibt immer weniger Bäume."),
       A("Welcher Satz ist richtig?", ["Como llovía, nos quedamos.", "Nos quedamos como llovía."], 0, "como nur vorne."),
       A("Was passt in einen formellen Text?", ["no obstante", "pues nada"], 0, "no obstante = dennoch."),
       U("Da du schon hier bist, hilf mir.", ["Ya que estás aquí, ayúdame."], "ya que."),
       B("Die Qualität ist höher als der Durchschnitt.", ["La", "calidad", "es", "superior", "a", "la", "media."], "superior a.")]),
]
