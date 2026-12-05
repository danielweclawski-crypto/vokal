# C2 Grammatik, Themen 1 bis 15 (Kapitel 1 bis 5).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g01", "Verneinte Gründe und leere Mengen: no porque sea, no hay quien", "Was es nicht gibt und was nicht der Grund ist, steht im Subjuntivo.",
      "Zwei Muster, die Muttersprachler ständig benutzen:\n\n"
      "**1. Ein Grund wird zurückgewiesen:** *no porque* + Subjuntivo, oft gefolgt von *sino porque* + Indikativ.\n"
      "- *Lo hago **no porque me guste**, sino porque **es** necesario.* – Ich tue es nicht, weil es mir gefällt, sondern weil es nötig ist.\n"
      "- Vergleiche: *No lo hago porque **no me gusta**.* – Ich tue es nicht, weil es mir nicht gefällt (Grund für das Nicht-Tun).\n\n"
      "**2. Etwas gibt es nicht:** *no hay quien / nada que / nadie que / ningún … que* + Subjuntivo.\n"
      "- *No hay quien lo **entienda**.* – Den versteht keiner.\n- *No hay nada que **puedas** hacer.* – Du kannst nichts tun.\n"
      "- *No conozco a nadie que **sepa** tanto.* – Ich kenne niemanden, der so viel weiß.\n\n"
      "Logik: Was nicht existiert oder nicht der wirkliche Grund ist, ist nicht real → Subjuntivo.",
      [("No te llamo porque quiera algo, sino porque te echo de menos.", "Ich rufe dich nicht an, weil ich etwas will, sondern weil ich dich vermisse."),
       ("No hay quien aguante este calor.", "Diese Hitze hält keiner aus."),
       ("No hay nada que me guste más.", "Es gibt nichts, was mir mehr gefällt."),
       ("No es que no quiera, es que no puedo.", "Nicht dass ich nicht will, ich kann einfach nicht.")],
      [L("Estudio español no porque me ___ (obligar, ellos), sino porque me gusta.", "obliguen", "zurückgewiesener Grund → Subjuntivo.", de="Ich lerne Spanisch nicht, weil man mich zwingt, sondern weil es mir gefällt."),
       L("No hay quien ___ (soportar) a ese hombre.", "soporte", "no hay quien → Subjuntivo.", de="Diesen Mann hält keiner aus."),
       L("No hay nada que ___ (yo, poder) hacer.", "pueda", "nada que → Subjuntivo.", de="Ich kann nichts tun."),
       L("No conozco a nadie que ___ (cocinar) como mi abuela.", "cocine", "nadie que → Subjuntivo.", de="Ich kenne niemanden, der so kocht wie meine Großmutter."),
       L("Me fui no porque ___ (estar) cansado, sino porque era tarde.", "estuviera", "Vergangenheit → imperfecto de subjuntivo.", de="Ich ging nicht, weil ich müde war, sondern weil es spät war."),
       A("»Ich gehe nicht hin, weil ich keine Lust habe.« (Grund für das Nicht-Gehen)", ["No voy porque no tengo ganas.", "No voy porque no tenga ganas."], 0, "Echter Grund → Indikativ."),
       U("Den versteht keiner.", ["No hay quien lo entienda.", "No hay nadie que lo entienda."], "no hay quien + Subjuntivo."),
       B("Es gibt keinen Ort, der schöner ist.", ["No", "hay", "ningún", "lugar", "que", "sea", "más", "bonito."], "ningún … que + Subjuntivo.")],
      typische_fehler=["*No hay nadie que sabe* – richtig: **No hay nadie que sepa**.", "*No porque me gusta, sino …* – richtig: **no porque me guste**."],
      denkfrage=("»No vino porque estuviera enfermo.« Was ist gemeint?", ["Er kam nicht – aber nicht wegen Krankheit.", "Er kam nicht, weil er krank war."], 0)),

    G("g02", "Schonend sagen: Euphemismen erkennen und benutzen", "Wie Behörden, Firmen und höfliche Menschen Unangenehmes verpacken.",
      "Ein **Euphemismus** ersetzt ein hartes Wort durch ein weicheres. Auf C2 sollst du sie erkennen – und bewusst einsetzen oder durchschauen.\n\n"
      "| hart | verhüllend |\n|---|---|\n| morir | fallecer, pasar a mejor vida, irse |\n| despedir | desvincular, prescindir de sus servicios |\n"
      "| subir los precios | reajustar las tarifas, actualizar los precios |\n| pobre | de escasos recursos, en situación de vulnerabilidad |\n"
      "| viejo | de la tercera edad, adulto mayor |\n| guerra | conflicto armado |\n\n"
      "Grammatische Werkzeuge des Verhüllens:\n- **Nominalisierung:** *el reajuste* statt *subimos*.\n- **Passiv oder se:** *se han producido despidos* (wer hat entlassen?).\n"
      "- **Abschwächer:** *un poco, algo, cierto*: *Hubo cierto malestar.*\n\n"
      "In der Familie sagt man zu Kindern über den Tod oft *se fue* oder *está en el cielo*. Im Beileidsschreiben: *fallecimiento*.",
      [("La empresa decidió prescindir de sus servicios.", "Das Unternehmen beschloss, auf seine Dienste zu verzichten (= ihn zu entlassen)."),
       ("Se aplicará un reajuste de tarifas.", "Es wird eine Tarifanpassung geben."),
       ("Lamentamos el fallecimiento de doña Rosa.", "Wir bedauern das Ableben von Frau Rosa."),
       ("Es un programa para adultos mayores.", "Das ist ein Programm für Senioren.")],
      [A("Was bedeutet »prescindir de sus servicios«?", ["jemanden entlassen", "jemanden befördern"], 0, "verhüllend für despedir."),
       A("»Reajuste de precios« heißt meist …", ["Preissenkung", "Preiserhöhung"], 1, "fast immer eine Erhöhung."),
       L("Lamentamos el ___ de su madre. (Ableben)", "fallecimiento", "formell im Beileid.", de="Wir bedauern das Ableben Ihrer Mutter."),
       L("Ayudan a familias de escasos ___.", "recursos", "verhüllend für arm.", de="Sie helfen einkommensschwachen Familien."),
       L("Hay descuentos para personas de la tercera ___.", "edad", "Seniorenalter.", de="Es gibt Rabatte für Senioren."),
       L("Se ___ (producir) algunos despidos. (Perfekt)", "han producido", "se + Plural, Täter verschwiegen.", de="Es ist zu einigen Entlassungen gekommen."),
       A("Welcher Satz verschweigt den Verantwortlichen?", ["Despedimos a veinte personas.", "Se han producido veinte desvinculaciones."], 1, "se + Nominalisierung."),
       U("Er ist von uns gegangen.", ["Pasó a mejor vida.", "Falleció.", "Se nos fue."], "verhüllend.")],
      typische_fehler=["Euphemismen in falscher Lage: Zu einem trauernden Freund klingt *fallecimiento* steif – dort eher *Siento mucho lo de tu padre*."],
      denkfrage=("Warum schreibt eine Firma »se han producido despidos«?", ["um keinen Verantwortlichen zu nennen", "weil es grammatisch nötig ist"], 0)),

    G("g03", "Das Höflichkeitsimperfekt: Quería pedirle un favor", "Die Vergangenheit macht Bitten weicher.",
      "Im Spanischen klingt eine Bitte im **imperfecto** höflicher als im Präsens – obwohl die Bitte jetzt gilt:\n\n"
      "- *Quiero hablar con usted.* → direkt\n- ***Quería** hablar con usted.* → höflich\n- ***Quisiera** hablar con usted.* → sehr höflich (Subjuntivo)\n"
      "- ***Querría** hablar con usted.* → höflich (Konditional, eher in Spanien)\n\n"
      "Typisch mit *querer, venir, llamar, deber*:\n- ***Venía** a preguntar por el anuncio.* – Ich komme wegen der Anzeige.\n"
      "- ***Llamaba** para confirmar la cita.* – Ich rufe an, um den Termin zu bestätigen.\n- ***Deberías** descansar.* (Konditional) – Du solltest dich ausruhen.\n\n"
      "Noch höflicher werden Bitten mit *¿Sería tan amable de …?*, *Tenga la bondad de …*, *Si no es mucha molestia, …*.",
      [("Quería preguntarle si tiene un momento.", "Ich wollte Sie fragen, ob Sie einen Moment Zeit haben."),
       ("Venía a recoger el paquete.", "Ich komme, um das Paket abzuholen."),
       ("¿Sería tan amable de cerrar la ventana?", "Wären Sie so freundlich, das Fenster zu schließen?"),
       ("Llamaba por lo del apartamento.", "Ich rufe wegen der Wohnung an.")],
      [L("Buenos días, ___ (yo, venir) a preguntar por el puesto.", "venía", "Höflichkeitsimperfekt.", de="Guten Tag, ich komme wegen der Stelle."),
       L("___ (yo, querer) pedirle un favor.", ["Quería", "Quisiera"], "höflich: imperfecto oder Subjuntivo.", de="Ich wollte Sie um einen Gefallen bitten."),
       L("___ (yo, llamar) para confirmar la reserva.", "Llamaba", "Höflichkeitsimperfekt.", de="Ich rufe an, um die Reservierung zu bestätigen."),
       L("¿Sería tan ___ de ayudarme?", "amable", "feste Formel.", de="Wären Sie so freundlich, mir zu helfen?"),
       L("Tenga la ___ de esperar.", "bondad", "sehr formell.", de="Haben Sie die Güte zu warten."),
       A("Was klingt am Schalter am höflichsten?", ["Quiero un formulario.", "Quería un formulario, por favor."], 1, "imperfecto mildert."),
       A("»Llamaba para …« bezieht sich auf …", ["einen Anruf in der Vergangenheit", "den Anruf jetzt"], 1, "Höflichkeit, nicht Zeit."),
       B("Ich möchte Sie nicht belästigen.", ["No", "quisiera", "importunarle."], "quisiera + Infinitiv.")],
      typische_fehler=["*Yo quería* in einer Erzählung kann echte Vergangenheit sein – der Kontext entscheidet."],
      denkfrage=("Ein Kunde sagt am Telefon »Llamaba para cancelar«. Wann ruft er an?", ["jetzt", "früher"], 0)),

    G("g04", "Neutral über Ideen sprechen: ello, aquello, lo de", "Sätze, Themen und Gedanken als »es« aufnehmen.",
      "Wenn sich ein Pronomen nicht auf ein Nomen, sondern auf einen **ganzen Gedanken** bezieht, benutzt das Spanische neutrale Formen:\n\n"
      "- **esto / eso / aquello:** *Eso no es justo.* – Das ist nicht gerecht. *Aquello* verweist auf Fernes oder Vergangenes: *Aquello fue un error.*\n"
      "- **ello** (gehoben, nach Präpositionen): *por ello, para ello, con ello, a pesar de ello*. Als Subjekt selten: *Ello demuestra que …*\n"
      "- **lo de + Nomen/Infinitiv** = »die Sache mit«: *lo de ayer, lo de tu trabajo, lo de mudarnos*.\n"
      "- **lo que** = »das, was«: *Lo que importa es la intención.*\n\n"
      "Faustregel für Texte: *por eso* (neutral) → *por ello* (Schrift, Rede). *Para ello* = »dafür, dazu«.",
      [("Por ello, decidimos aplazar la reunión.", "Deshalb beschlossen wir, die Sitzung zu verschieben."),
       ("¿Ya te enteraste de lo de Marta?", "Hast du schon das mit Marta gehört?"),
       ("Aquello fue lo mejor que nos pudo pasar.", "Das war das Beste, was uns passieren konnte."),
       ("Para ello necesitamos más tiempo.", "Dafür brauchen wir mehr Zeit.")],
      [L("Llovió mucho; por ___, se canceló el evento.", ["ello", "eso"], "neutral, Schrift: por ello.", de="Es regnete viel; deshalb wurde die Veranstaltung abgesagt."),
       L("¿Qué pasó con lo ___ tu visado?", "de", "lo de = die Sache mit.", de="Was ist aus der Sache mit deinem Visum geworden?"),
       L("Queremos ahorrar. Para ___, hemos hecho un plan.", "ello", "gehoben: para ello.", de="Wir wollen sparen. Dafür haben wir einen Plan gemacht."),
       L("___ que dijiste ayer me hizo pensar.", "Lo", "lo que.", de="Das, was du gestern gesagt hast, hat mich nachdenklich gemacht."),
       L("A pesar de ___, seguimos adelante.", "ello", "nach Präposition: ello.", de="Trotzdem machten wir weiter."),
       A("Welches Pronomen verweist auf Fernes oder lange Vergangenes?", ["esto", "aquello"], 1, "aquello."),
       U("Das mit gestern tut mir leid.", ["Siento lo de ayer.", "Lamento lo de ayer."], "lo de + Zeit."),
       B("Das beweist, dass er recht hatte.", ["Ello", "demuestra", "que", "tenía", "razón."], "ello als Subjekt, gehoben.")],
      typische_fehler=["*Por él* statt *por ello*, wenn ein Gedanke gemeint ist – *él* bezieht sich auf eine Person oder ein männliches Nomen."],
      denkfrage=("»Lo de Juan me preocupa.« Was beunruhigt?", ["die Sache, die Juan betrifft", "Juan als Person"], 0)),

    G("g05", "Hätte, wäre – ohne si: de haberlo sabido, ¡haberlo dicho!", "Irreale Vergangenheit kurz und elegant.",
      "Statt *si hubiera sabido* gibt es kürzere Formen mit **haber + Partizip**:\n\n"
      "1. **de + haber + Partizip** = irreale Bedingung: *De haberlo sabido, te habría avisado.* – Hätte ich es gewusst, hätte ich dir Bescheid gesagt.\n"
      "2. **¡haber + Partizip!** = Vorwurf: *¡Haberlo dicho antes!* – Das hättest du früher sagen sollen! *¡Haber venido!* – Du hättest ja kommen können!\n"
      "3. **hubiera / habría debido + Infinitiv** = verpasste Pflicht: *Hubiera debido llamarte.* – Ich hätte dich anrufen sollen. Häufiger: *Debí (haberte) llamado.*\n\n"
      "Im Hauptsatz sind *habría* und *hubiera* austauschbar: *De haberlo sabido, no **habría / hubiera** venido.*",
      [("De haber tenido dinero, habría comprado la casa.", "Hätte ich Geld gehabt, hätte ich das Haus gekauft."),
       ("¡Haberme avisado!", "Du hättest mir Bescheid sagen sollen!"),
       ("Debí haberte escuchado.", "Ich hätte auf dich hören sollen."),
       ("De no haber sido por ti, me habría perdido.", "Ohne dich hätte ich mich verlaufen.")],
      [L("De ___ (saberlo), no habría venido.", "haberlo sabido", "de + haber + Partizip.", de="Hätte ich es gewusst, wäre ich nicht gekommen."),
       L("¡___ (decírmelo) antes!", "Habérmelo dicho", "Vorwurf: haber + Partizip, Pronomen angehängt.", de="Das hättest du mir früher sagen sollen!"),
       L("De haber salido antes, no ___ (nosotros, perder) el tren.", ["habríamos perdido", "hubiéramos perdido"], "Hauptsatz: habría oder hubiera.", de="Wären wir früher losgegangen, hätten wir den Zug nicht verpasst."),
       L("¡Haber ___ (venir) a la fiesta!", "venido", "Vorwurf.", de="Du hättest ja zur Feier kommen können!"),
       L("Debí ___ (estudiar) más.", ["estudiar", "haber estudiado"], "verpasste Pflicht.", de="Ich hätte mehr lernen sollen."),
       A("»De haberlo sabido« entspricht …", ["Si lo hubiera sabido", "Si lo sabía"], 0, "irreal, Vergangenheit."),
       A("»¡Haberlo pensado antes!« drückt aus …", ["einen Vorwurf", "eine Frage"], 0, "Vorwurf."),
       B("Hätte ich gekonnt, hätte ich dir geholfen.", ["De", "haber", "podido,", "te", "habría", "ayudado."], "de + haber + Partizip.")],
      typische_fehler=["*De haber sabido lo* – das Pronomen hängt an *haber*: **de haberlo sabido**."],
      denkfrage=("»¡Haber estudiado!« sagt man zu jemandem, der …", ["durchgefallen ist", "gerade lernt"], 0)),

    G("g06", "Gedankenexperimente: suponiendo que, a poco que, con que", "Hypothesen ohne si.",
      "Neben *si* gibt es viele Konjunktionen für Annahmen. Alle verlangen den **Subjuntivo**:\n\n"
      "| Konjunktion | Bedeutung | Beispiel |\n|---|---|---|\n| **suponiendo que** | angenommen, dass | *Suponiendo que **tengas** razón, …* |\n"
      "| **en el supuesto de que** | für den Fall, dass (formell) | *En el supuesto de que no **pague**, …* |\n"
      "| **a poco que** | wenn man nur ein bisschen | *A poco que **estudies**, apruebas.* |\n"
      "| **con que** | es genügt, wenn | *Con que **llegues** a las ocho, basta.* |\n| **en caso de que** | falls | (schon bekannt) |\n\n"
      "Für die Vergangenheit: imperfecto oder pluscuamperfecto de subjuntivo: *Suponiendo que **hubiera** mentido, ¿qué cambiaría?*\n\n"
      "Achtung: *con que* (es reicht, wenn) ≠ *conque* (also, umgangssprachlich): *Conque te vas, ¿eh?* – Du gehst also, ja?",
      [("Suponiendo que el tren llegue a tiempo, estaremos allí a las diez.", "Angenommen, der Zug kommt pünktlich, sind wir um zehn dort."),
       ("A poco que practiques, mejorarás.", "Wenn du nur ein wenig übst, wirst du besser."),
       ("Con que me lo digas una vez, es suficiente.", "Es reicht, wenn du es mir einmal sagst."),
       ("En el supuesto de que se cancele el vuelo, le reembolsaremos.", "Für den Fall, dass der Flug gestrichen wird, erstatten wir Ihnen den Betrag.")],
      [L("Suponiendo que ___ (ser) verdad, ¿qué harías?", "sea", "suponiendo que + Subjuntivo.", de="Angenommen, es ist wahr, was würdest du tun?"),
       L("A poco que te ___ (esforzar), lo conseguirás.", "esfuerces", "a poco que + Subjuntivo.", de="Wenn du dich nur ein wenig anstrengst, schaffst du es."),
       L("Con que ___ (tú, traer) el pan, basta.", "traigas", "con que + Subjuntivo.", de="Es reicht, wenn du das Brot mitbringst."),
       L("En el supuesto de que no ___ (haber) acuerdo, se votará.", "haya", "formell, Subjuntivo.", de="Für den Fall, dass es keine Einigung gibt, wird abgestimmt."),
       L("Suponiendo que lo ___ (él, saber) ayer, ¿por qué no dijo nada?", ["supiera", "hubiera sabido"], "Vergangenheit → imperfecto (oder pluscuamperfecto) de subjuntivo.", de="Angenommen, er wusste es gestern, warum hat er nichts gesagt?"),
       A("»Conque no vienes, ¿eh?« bedeutet …", ["Du kommst also nicht, was?", "Es reicht, wenn du nicht kommst."], 0, "conque = also."),
       U("Angenommen, du hast recht …", ["Suponiendo que tengas razón …", "Suponiendo que tienes razón …"], "Subjuntivo üblich, Indikativ möglich, wenn man es für wahr hält."),
       B("Es reicht, wenn du mich anrufst.", ["Con", "que", "me", "llames,", "basta."], "con que + Subjuntivo.")],
      typische_fehler=["*A poco que estudias* – richtig: **a poco que estudies**.", "*con que* und *conque* verwechseln."],
      denkfrage=("»A poco que llueva, se inunda la calle.« Wie viel Regen braucht es?", ["nur ein bisschen", "sehr viel"], 0)),

    G("g07", "Rhetorische Mittel: Anapher, Antithese, Dreierfigur", "Wie gute Reden gebaut sind.",
      "Politische Reden, Predigten und Werbung folgen alten Mustern. Wer sie kennt, versteht schneller – und kann selbst wirkungsvoll sprechen.\n\n"
      "- **Anapher** (Wiederholung am Satzanfang): *Queremos trabajo. Queremos justicia. Queremos paz.*\n"
      "- **Antithese** (Gegensatz): *No es el fin, sino el principio.* / *Pocos tienen mucho y muchos tienen poco.*\n"
      "- **Dreierfigur** (Trikolon): *Dios, Patria y Libertad.* Drei Glieder wirken vollständig.\n"
      "- **Rhetorische Frage**: *¿Quién no ha sentido miedo alguna vez?*\n"
      "- **Chiasmus** (Überkreuzstellung): *Hay que comer para vivir, no vivir para comer.*\n\n"
      "Grammatisch wichtig: Parallele Satzglieder brauchen **parallele Formen**: *Prometió bajar los impuestos, mejorar la educación y crear empleo* (alle Infinitiv).",
      [("No pedimos favores; pedimos derechos.", "Wir bitten nicht um Gefälligkeiten; wir fordern Rechte."),
       ("¿Acaso no merecemos todos una vida digna?", "Verdienen wir denn nicht alle ein würdiges Leben?"),
       ("Unidos venceremos, divididos caeremos.", "Vereint werden wir siegen, geteilt werden wir fallen."),
       ("Trabajo, educación y salud: eso es lo que el pueblo pide.", "Arbeit, Bildung und Gesundheit: Das ist es, was das Volk fordert.")],
      [A("»Queremos paz. Queremos pan. Queremos futuro.« ist eine …", ["Anapher", "Antithese"], 0, "Wiederholung am Anfang."),
       A("»No es el fin, sino el principio« ist eine …", ["Antithese", "rhetorische Frage"], 0, "Gegensatz."),
       A("»Comer para vivir, no vivir para comer« ist ein …", ["Chiasmus", "Trikolon"], 0, "Überkreuzstellung."),
       L("Prometió bajar los precios, ___ (mejorar) los salarios y crear empleo.", "mejorar", "Parallelismus: Infinitiv.", de="Er versprach, die Preise zu senken, die Löhne zu verbessern und Arbeitsplätze zu schaffen."),
       L("No pedimos caridad, ___ justicia.", "sino", "Antithese mit sino.", de="Wir bitten nicht um Almosen, sondern um Gerechtigkeit."),
       L("¿___ no queremos todos lo mejor para nuestros hijos?", "Acaso", "verstärkt die rhetorische Frage.", de="Wollen wir denn nicht alle das Beste für unsere Kinder?"),
       A("Welche Aufzählung ist sauber parallel?", ["Le gusta leer, nadar y la cocina.", "Le gusta leer, nadar y cocinar."], 1, "gleiche Form."),
       B("Vereint werden wir siegen.", ["Unidos", "venceremos."], "Kurz und kraftvoll.")],
      typische_fehler=["Unparallele Reihen wie *Es honesto, trabajador y con experiencia* – besser: *honesto, trabajador y experimentado*."],
      denkfrage=("Warum haben viele Wahlsprüche genau drei Teile?", ["drei Glieder wirken vollständig und einprägsam", "das ist eine Regel der RAE"], 0)),

    G("g08", "Konnektoren der Feinarbeit: por ende, a saber, huelga decir", "Gehobene Bindewörter für Rede und Text.",
      "Auf C1 hast du die gängigen Konnektoren gelernt. C2 bringt die feinen, gehobenen:\n\n"
      "| Konnektor | Funktion | etwa |\n|---|---|---|\n| **por ende** | Folge (sehr gehoben) | folglich |\n| **así pues** | Schlussfolgerung | somit |\n"
      "| **a saber** | Aufzählung ankündigen | nämlich |\n| **huelga decir que** | Selbstverständliches | es versteht sich von selbst |\n"
      "| **en todo caso / de todos modos** | Einschränkung | jedenfalls |\n| **por lo demás** | Rest abhaken | im Übrigen |\n"
      "| **antes bien** | Korrektur nach Verneinung | vielmehr |\n| **con todo** | Einräumung | trotz allem |\n\n"
      "Stil: In Gesprächen klingen *por ende* und *antes bien* steif. Dort sagt man *o sea, así que, de todas formas*.",
      [("El acuerdo es ilegal y, por ende, nulo.", "Die Vereinbarung ist illegal und folglich nichtig."),
       ("Hay tres problemas, a saber: el precio, el tiempo y el personal.", "Es gibt drei Probleme, nämlich den Preis, die Zeit und das Personal."),
       ("Huelga decir que todos están invitados.", "Es versteht sich von selbst, dass alle eingeladen sind."),
       ("No es pesimista; antes bien, es realista.", "Er ist kein Pessimist; vielmehr ist er Realist.")],
      [L("No se cumplieron los plazos y, por ___, se rescindió el contrato.", "ende", "Folge, gehoben.", de="Die Fristen wurden nicht eingehalten, und folglich wurde der Vertrag aufgelöst."),
       L("Hay dos opciones, a ___: aceptar o rechazar.", "saber", "Aufzählung ankündigen.", de="Es gibt zwei Möglichkeiten, nämlich annehmen oder ablehnen."),
       L("___ decir que la reunión es obligatoria.", "Huelga", "Selbstverständliches.", de="Es versteht sich von selbst, dass die Sitzung Pflicht ist."),
       L("Por lo ___, todo está en orden.", "demás", "im Übrigen.", de="Im Übrigen ist alles in Ordnung."),
       L("No lo critico; antes ___, lo admiro.", "bien", "Korrektur: vielmehr.", de="Ich kritisiere ihn nicht; vielmehr bewundere ich ihn."),
       A("Welcher Konnektor passt in ein Gespräch unter Freunden?", ["por ende", "así que"], 1, "por ende ist sehr gehoben."),
       L("El proyecto tiene fallos. Con ___, merece apoyo.", "todo", "con todo = trotz allem.", de="Das Projekt hat Mängel. Trotz allem verdient es Unterstützung."),
       B("Somit ist die Sitzung beendet.", ["Así", "pues,", "se", "levanta", "la", "sesión."], "así pues.")],
      typische_fehler=["*por ende* in der Umgangssprache – klingt geschraubt.", "*a saber* ohne folgende Aufzählung."],
      denkfrage=("Welcher Konnektor kündigt eine Liste an?", ["a saber", "por ende"], 0)),

    G("g09", "Verantwortung verstecken: se cometieron errores", "Wie Sprache den Handelnden verschwinden lässt.",
      "Wer kritisch liest, fragt: **Wer** hat gehandelt? Politik und Firmen verschleiern das gern:\n\n"
      "1. **se + Verb:** *Se cometieron errores.* – Es wurden Fehler gemacht. (Von wem?)\n2. **Passiv ohne por:** *Los fondos fueron desviados.*\n"
      "3. **Nominalisierung:** *Hubo un desvío de fondos.*\n4. **Unpersönliche Subjekte:** *La situación obligó a cerrar.* – Die Lage zwang zur Schließung.\n"
      "5. **Dritte Person Plural:** *Me robaron la cartera.* (Täter unbekannt – hier ehrlich.)\n\n"
      "Gegenteil – Verantwortung übernehmen: ***Cometí** un error. **Asumo** la responsabilidad.*\n\n"
      "Grammatik: Bei *se* richtet sich das Verb nach der Sache: *se cometi**ó** un error* / *se cometi**eron** errores*.",
      [("Se tomaron decisiones equivocadas.", "Es wurden falsche Entscheidungen getroffen."),
       ("Asumo toda la responsabilidad.", "Ich übernehme die volle Verantwortung."),
       ("La crisis obligó a recortar el presupuesto.", "Die Krise zwang dazu, den Haushalt zu kürzen."),
       ("Los documentos fueron destruidos.", "Die Dokumente wurden vernichtet.")],
      [L("Se ___ (cometer) varios errores.", "cometieron", "se + Plural.", de="Es wurden mehrere Fehler gemacht."),
       L("Se ___ (tomar) una decisión difícil.", "tomó", "se + Singular.", de="Es wurde eine schwierige Entscheidung getroffen."),
       L("El ministro asumió la ___.", "responsabilidad", "Verantwortung übernehmen.", de="Der Minister übernahm die Verantwortung."),
       A("Welcher Satz nennt den Verantwortlichen?", ["Se perdieron los datos.", "El técnico perdió los datos."], 1, "Subjekt genannt."),
       A("»Hubo irregularidades« ist …", ["eine Nominalisierung ohne Täter", "ein Geständnis"], 0, "verschleiernd."),
       L("Los fondos fueron ___ (desviar).", "desviados", "Passiv, Partizip angepasst.", de="Die Gelder wurden veruntreut."),
       U("Ich habe einen Fehler gemacht.", ["Cometí un error.", "Me equivoqué."], "ehrlich, mit Subjekt."),
       B("Niemand übernahm die Verantwortung.", ["Nadie", "asumió", "la", "responsabilidad."], "asumir.")],
      typische_fehler=["*Se cometió errores* – das Verb richtet sich nach *errores*: **se cometieron errores**."],
      denkfrage=("»Se han detectado fallos en el sistema.« Was fehlt?", ["wer die Fehler verursacht hat", "das Verb"], 0)),

    G("g10", "Kaum geschehen: terminada la guerra, dicho esto", "Absolute Partizipialkonstruktionen.",
      "Ein **Partizip am Satzanfang** mit eigenem Bezugswort ersetzt einen ganzen Zeitsatz. Typisch für Geschichtsbücher, Nachrichten und Reden:\n\n"
      "- ***Terminada** la guerra, el país se reconstruyó.* = Cuando terminó la guerra, …\n- ***Firmado** el acuerdo, comenzaron las obras.*\n"
      "- ***Una vez aprobada** la ley, entrará en vigor.*\n- ***Dicho** esto, pasemos al siguiente punto.*\n\n"
      "Regeln:\n1. Das Partizip steht **vor** dem Nomen.\n2. Es passt sich dem Nomen an: *terminad**a** la guerra*, *firmad**os** los acuerdos*.\n"
      "3. Die Handlung ist **vor** dem Hauptsatz abgeschlossen.\n\nFeste Wendungen: *dicho esto, hecho esto, visto lo visto* (angesichts dessen).",
      [("Terminada la reunión, todos se fueron a casa.", "Nach dem Ende der Sitzung gingen alle nach Hause."),
       ("Una vez firmado el contrato, no hay vuelta atrás.", "Sobald der Vertrag unterschrieben ist, gibt es kein Zurück."),
       ("Proclamada la independencia, se formó un gobierno.", "Nachdem die Unabhängigkeit ausgerufen war, wurde eine Regierung gebildet."),
       ("Visto lo visto, mejor nos quedamos.", "Angesichts dessen bleiben wir besser.")],
      [L("___ (terminar) la guerra, volvieron los exiliados.", "Terminada", "passt zu la guerra.", de="Nach dem Krieg kehrten die Verbannten zurück."),
       L("___ (firmar) los acuerdos, se celebró una fiesta.", "Firmados", "passt zu los acuerdos.", de="Nachdem die Abkommen unterzeichnet waren, wurde gefeiert."),
       L("Una vez ___ (aprobar) el presupuesto, empezaremos.", "aprobado", "passt zu el presupuesto.", de="Sobald der Haushalt genehmigt ist, fangen wir an."),
       L("___ esto, doy por terminada la sesión.", "Dicho", "feste Wendung.", de="Damit erkläre ich die Sitzung für beendet."),
       L("___ (resolver) el problema, seguimos adelante.", "Resuelto", "unregelmäßig.", de="Nachdem das Problem gelöst war, machten wir weiter."),
       A("»Terminadas las clases, …« bedeutet …", ["nachdem der Unterricht zu Ende war", "während des Unterrichts"], 0, "vorher abgeschlossen."),
       U("Nachdem die Unabhängigkeit ausgerufen war, …", ["Proclamada la independencia, …", "Una vez proclamada la independencia, …"], "Partizip vorn."),
       B("Sobald der Vertrag unterzeichnet ist, gibt es kein Zurück.", ["Una", "vez", "firmado", "el", "contrato,", "no", "hay", "vuelta", "atrás."], "una vez + Partizip.")],
      typische_fehler=["*Terminado la guerra* – das Partizip passt sich an: **terminada la guerra**."],
      denkfrage=("»Hecha la ley, hecha la trampa.« (Sprichwort) Was heißt das?", ["Kaum gibt es ein Gesetz, findet man ein Schlupfloch.", "Gesetze werden nie gemacht."], 0)),

    G("g11", "Feine Periphrasen: venía diciendo, tengo leídos, lo dio por perdido", "Verbgruppen, die Dauer, Ergebnis und Urteil ausdrücken.",
      "Über die bekannten Periphrasen hinaus (estar + Gerundio, acabar de …) gibt es feinere:\n\n"
      "| Periphrase | Bedeutung | Beispiel |\n|---|---|---|\n| **venir + Gerundio** | etwas zieht sich bis jetzt hin | *Te lo **vengo diciendo** hace meses.* |\n"
      "| **tener + Partizip** (angepasst) | Ergebnis, Menge | ***Tengo leídos** tres libros de él.* |\n"
      "| **llevar + Partizip** | bis jetzt geschafft | ***Llevo corregidos** veinte exámenes.* |\n"
      "| **dar por + Partizip** | etwas als … betrachten | *Lo **dieron por muerto**.* |\n| **llegar a + Infinitiv** | sogar so weit gehen | ***Llegó a decir** que yo mentía.* |\n\n"
      "Bei *tener / llevar + Partizip* passt sich das Partizip dem Objekt an: *Tengo escrit**as** dos cartas.* Das ist anders als *he escrito* (unveränderlich).",
      [("Venimos observando este problema desde hace años.", "Wir beobachten dieses Problem seit Jahren."),
       ("Llevo leídas cien páginas.", "Ich habe bisher hundert Seiten gelesen."),
       ("Dimos el asunto por cerrado.", "Wir betrachteten die Angelegenheit als erledigt."),
       ("Llegó a amenazarme.", "Er ging so weit, mir zu drohen.")],
      [L("Te lo ___ (venir) diciendo desde enero.", "vengo", "venir + Gerundio.", de="Das sage ich dir schon seit Januar."),
       L("Tengo ___ (escribir) tres capítulos.", "escritos", "tener + Partizip angepasst.", de="Ich habe drei Kapitel geschrieben."),
       L("Llevo ___ (corregir) la mitad de las pruebas.", ["corregida", "corregidas"], "passt zu la mitad oder zu pruebas.", de="Ich habe die Hälfte der Prüfungen korrigiert."),
       L("Lo ___ (dar) por perdido, pero apareció.", "dimos", "dar por + Partizip.", de="Wir gaben ihn verloren, aber er tauchte auf."),
       L("Se enfadó tanto que ___ a insultarme.", "llegó", "llegar a + Infinitiv.", de="Er wurde so wütend, dass er mich sogar beleidigte."),
       A("»Tengo hechas las maletas« betont …", ["das fertige Ergebnis", "die laufende Handlung"], 0, "Ergebnis."),
       A("Welche Form ist richtig?", ["He escritas dos cartas.", "Tengo escritas dos cartas."], 1, "Nur bei tener passt sich das Partizip an."),
       B("Wir halten das für selbstverständlich.", ["Lo", "damos", "por", "hecho."], "dar por + Partizip.")],
      typische_fehler=["*He leídas tres novelas* – bei *haber* bleibt das Partizip unverändert: **he leído**."],
      denkfrage=("»Venimos sufriendo cortes de luz.« Seit wann?", ["seit einiger Zeit bis heute", "nur heute"], 0)),

    G("g12", "Die Zukunft in der Vergangenheit: años más tarde sería presidente", "Erzählen, was später kommen sollte.",
      "Geschichtsbücher und Romane springen gern nach vorn: Was **später** geschah, wird aus der Sicht der Vergangenheit erzählt.\n\n"
      "1. **Konditional:** *Nació en 1813. Años más tarde **sería** el padre de la patria.* – … sollte er werden.\n"
      "2. **ir a + Infinitiv im imperfecto:** *No sabía que **iba a cambiar** la historia.*\n"
      "3. **imperfecto de subjuntivo auf -ra** (literarisch, in Zeitungen): *el hombre que años después **fuera** presidente* – heute oft als Stilfehler betrachtet, aber verbreitet.\n"
      "4. **Historisches Präsens:** *En 1844 **se proclama** la independencia.*\n\n"
      "Unterschied: *sería* = Erzähler weiß es schon; *iba a* = aus Sicht der Figur (Plan oder Schicksal).",
      [("Aquel joven sería, años después, un gran escritor.", "Jener junge Mann sollte Jahre später ein großer Schriftsteller werden."),
       ("No sabían que aquella noche iba a cambiarlo todo.", "Sie wussten nicht, dass jene Nacht alles verändern würde."),
       ("En 1863 estalla la guerra de la Restauración.", "1863 bricht der Restaurationskrieg aus."),
       ("Poco después, el régimen caería.", "Kurz darauf sollte das Regime fallen.")],
      [L("Nació en un pueblo pequeño. Años más tarde ___ (ser) ministro.", "sería", "Zukunft in der Vergangenheit → Konditional.", de="Er wurde in einem kleinen Dorf geboren. Jahre später sollte er Minister werden."),
       L("No sabía que ese viaje ___ (ir) a cambiar su vida.", "iba", "ir a im imperfecto.", de="Er wusste nicht, dass diese Reise sein Leben verändern würde."),
       L("Poco después, la dictadura ___ (caer).", "caería", "Konditional.", de="Kurz darauf sollte die Diktatur fallen."),
       L("En 1844 Duarte ___ (proclamar) la independencia. (historisches Präsens)", "proclama", "historisches Präsens.", de="1844 ruft Duarte die Unabhängigkeit aus."),
       A("»Aquel niño sería presidente« bedeutet …", ["Er sollte Präsident werden (und wurde es).", "Er wäre gern Präsident geworden."], 0, "Erzähler-Vorausblick."),
       A("Welche Form zeigt die Sicht der Figur?", ["iba a ganar", "ganaría años después"], 0, "iba a = Plan."),
       U("Jahre später sollte sie zurückkehren.", ["Años más tarde, volvería.", "Años después, volvería."], "Konditional."),
       B("Niemand ahnte, dass er gewinnen würde.", ["Nadie", "imaginaba", "que", "iba", "a", "ganar."], "ir a im imperfecto.")],
      typische_fehler=["*sería* hier als »wäre« verstehen – im Erzählkontext heißt es »sollte werden«."],
      denkfrage=("»La que después fuera su esposa« – was ist »fuera« hier?", ["literarisch für »sería«", "Subjuntivo nach einer Bedingung"], 0)),

    G("g13", "Fein steigern: de lo más, sumamente, a cual más", "Wertungen jenseits von »muy«.",
      "*Muy* nutzt sich ab. In Kritik und gehobener Rede gibt es feinere Steigerungen:\n\n"
      "| Form | Beispiel | Ton |\n|---|---|---|\n| **sumamente / sobremanera** | *sumamente interesante* | gehoben |\n"
      "| **harto** + Adj. | *harto difícil* | literarisch |\n| **de lo más** + Adj. | *de lo más original* | lebendig, auch ironisch |\n"
      "| **a cual más** + Adj. | *dos cuadros a cual más bello* | einer schöner als der andere |\n"
      "| **-ísimo** | *bellísimo, riquísimo* | stark, alltäglich |\n| **sobre-, ultra-, super-** | *sobrevalorado* | Vorsilben |\n\n"
      "Einige Adjektive lassen keine Steigerung zu, weil sie schon absolut sind: *excelente, perfecto, único, magnífico*. *Muy perfecto* klingt falsch.\n\n"
      "Bei *de lo más* bleibt das Adjektiv oft männlich Singular oder passt sich an – beides kommt vor: *una película de lo más aburrid**a / o***.",
      [("La exposición es de lo más sugerente.", "Die Ausstellung ist äußerst anregend."),
       ("Es un tema sumamente delicado.", "Das ist ein höchst heikles Thema."),
       ("Presentó tres obras a cual más arriesgada.", "Er stellte drei Werke vor, eins gewagter als das andere."),
       ("Es una película harto conocida.", "Das ist ein allseits bekannter Film.")],
      [L("La obra es ___ lo más original.", "de", "de lo más.", de="Das Werk ist äußerst originell."),
       L("Es un asunto ___ complejo. (äußerst, gehoben)", ["sumamente", "harto"], "gehobene Steigerung.", de="Das ist eine äußerst komplexe Angelegenheit."),
       L("Los dos cuadros son a ___ más bello.", "cual", "a cual más.", de="Die beiden Bilder sind eins schöner als das andere."),
       L("El concierto fue ___ (bueno + -ísimo).", "buenísimo", "-ísimo.", de="Das Konzert war sehr, sehr gut."),
       A("Welcher Ausdruck ist falsch?", ["muy perfecto", "sumamente bello"], 0, "perfecto ist absolut."),
       A("»Es de lo más simpático« klingt …", ["lebendig und umgangsnah", "steif"], 0, "lebendig."),
       U("Dieser Film ist überbewertet.", ["Esta película está sobrevalorada.", "Esta película está sobrestimada."], "sobre-."),
       B("Ein höchst heikles Thema.", ["Un", "tema", "sumamente", "delicado."], "sumamente.")],
      typische_fehler=["*muy excelente, muy único* – absolute Adjektive steigert man nicht."],
      denkfrage=("Was bedeutet »tres propuestas a cual más absurda«?", ["alle drei sind sehr absurd", "nur eine ist absurd"], 0)),

    G("g14", "Das Verb als Nomen: el ir y venir, su eterno quejarse", "Infinitive mit Artikel.",
      "Jeder Infinitiv kann mit **el** zum Nomen werden – das ist im Spanischen viel häufiger als im Deutschen:\n\n"
      "- ***El** viajar abre la mente.* – Reisen erweitert den Horizont. (Artikel optional: *Viajar abre la mente.*)\n"
      "- *Me molesta **su constante quejarse**.* – Mich stört sein ständiges Jammern.\n- ***El** ir y venir de la gente.* – Das Kommen und Gehen der Leute.\n"
      "- ***Al** llegar …* = cuando llegó (bekannt).\n\n"
      "Mit Begleitern wird es literarisch: *el dulce **sonar** de las campanas, ese **mirar** triste*.\n\n"
      "Einige Infinitive sind echte Nomen geworden und haben eine Mehrzahl: *el deber – los deberes, el placer – los placeres, el poder, el amanecer, el atardecer, el saber*.\n\n"
      "Sprichwort: *El saber no ocupa lugar.* – Wissen braucht keinen Platz.",
      [("El madrugar no es lo mío.", "Frühaufstehen ist nicht mein Ding."),
       ("Su eterno llegar tarde me desespera.", "Sein ewiges Zuspätkommen bringt mich zur Verzweiflung."),
       ("El ir y venir de los turistas no para.", "Das Kommen und Gehen der Touristen hört nicht auf."),
       ("Vimos un atardecer precioso.", "Wir sahen einen wunderschönen Sonnenuntergang.")],
      [L("___ viajar es la mejor escuela.", "El", "Infinitiv als Nomen.", de="Reisen ist die beste Schule."),
       L("Me cansa su constante ___ (quejarse).", "quejarse", "Infinitiv mit Pronomen bleibt.", de="Sein ständiges Jammern ermüdet mich."),
       L("El ___ y venir de la gente.", "ir", "feste Fügung.", de="Das Kommen und Gehen der Leute."),
       L("Cumplió con sus ___ (deber, Mehrzahl).", "deberes", "echtes Nomen mit Mehrzahl.", de="Er erfüllte seine Pflichten."),
       L("El ___ no ocupa lugar.", "saber", "Sprichwort.", de="Wissen braucht keinen Platz."),
       A("»Los placeres de la vida« – ist »placer« hier …", ["ein echtes Nomen", "ein Verb"], 0, "Mehrzahl möglich."),
       U("Das Warten ist das Schlimmste.", ["El esperar es lo peor.", "Esperar es lo peor."], "mit oder ohne el."),
       B("Sein ewiges Zuspätkommen nervt mich.", ["Me", "molesta", "su", "eterno", "llegar", "tarde."], "Infinitiv mit Begleiter.")],
      typische_fehler=["*El fumando es malo* – Gerundio kann nicht Nomen sein: **El fumar** / **Fumar es malo**."],
      denkfrage=("Warum heißt es »los amaneceres«?", ["amanecer ist ein echtes Nomen geworden", "das ist ein Fehler"], 0)),

    G("g15", "Partizipien mit überraschender Bedeutung: leído, callado, atrevido", "Wenn das Partizip den Handelnden beschreibt.",
      "Normalerweise ist ein Partizip passiv: *un libro **leído*** = ein gelesenes Buch. Einige Partizipien haben aber eine **aktive** Bedeutung, besonders bei Personen:\n\n"
      "| Partizip | aktiv (Person) | passiv |\n|---|---|---|\n| **leído** | belesen | gelesen |\n| **callado** | schweigsam | verschwiegen |\n"
      "| **atrevido** | gewagt, kühn | – |\n| **desconfiado** | misstrauisch | – |\n| **agradecido** | dankbar | gedankt |\n| **cansado** | ermüdend (ser) / müde (estar) | – |\n"
      "| **aburrido** | langweilig (ser) / gelangweilt (estar) | – |\n| **divertido** | lustig | amüsiert |\n| **bebido** | angetrunken | getrunken |\n\n"
      "Mit **ser** und **estar** ändert sich oft der Sinn: *Es cansado* (Er ist anstrengend / das ist ermüdend) – *Está cansado* (Er ist müde).",
      [("Es una mujer muy leída.", "Sie ist eine sehr belesene Frau."),
       ("Le estoy muy agradecido.", "Ich bin Ihnen sehr dankbar."),
       ("Este trabajo es cansado.", "Diese Arbeit ist ermüdend."),
       ("Llegó un poco bebido.", "Er kam leicht angetrunken an.")],
      [L("Mi abuelo era un hombre muy ___. (belesen)", "leído", "aktive Bedeutung.", de="Mein Großvater war ein sehr belesener Mann."),
       L("Es un niño ___; casi no habla. (schweigsam)", "callado", "aktive Bedeutung.", de="Er ist ein schweigsames Kind; er redet kaum."),
       L("La película ___ aburrida. (ist langweilig)", "es", "ser = Eigenschaft.", de="Der Film ist langweilig."),
       L("Yo ___ aburrido. (bin gelangweilt)", "estoy", "estar = Zustand.", de="Ich langweile mich."),
       L("Fue una propuesta muy ___. (gewagt)", "atrevida", "passt zu propuesta.", de="Es war ein sehr gewagter Vorschlag."),
       A("»Es muy desconfiado« heißt …", ["Er ist sehr misstrauisch.", "Man misstraut ihm sehr."], 0, "aktiv."),
       A("»Este viaje es cansado« bedeutet …", ["Die Reise ist anstrengend.", "Die Reise ist müde."], 0, "ser + cansado."),
       B("Ich bin Ihnen sehr dankbar.", ["Le", "estoy", "muy", "agradecido."], "agradecido aktiv.")],
      typische_fehler=["*Soy aburrido* sagen, wenn man sich langweilt – das heißt »Ich bin langweilig«. Richtig: **Estoy aburrido**."],
      denkfrage=("»Una persona leída« ist …", ["jemand, der viel gelesen hat", "jemand, über den man gelesen hat"], 0)),
]
