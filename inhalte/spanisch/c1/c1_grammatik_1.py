# C1 Grammatik, Themen 1 bis 15 (Kapitel 1 bis 5).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g01", "Ein Verb, zwei Bedeutungen: decir que, sentir que, comprender que", "Indikativ oder Subjuntivo verändern den Sinn.",
      "Einige Verben haben zwei Bedeutungen. Welche gemeint ist, zeigt erst der Modus im Nebensatz:\n\n"
      "| Verb | + Indikativ | + Subjuntivo |\n|---|---|---|\n| **decir** | mitteilen: *Dice que **viene**.* – Er sagt, er kommt. | auffordern: *Dice que **vengas**.* – Er sagt, du sollst kommen. |\n"
      "| **sentir** | wahrnehmen: *Siento que **hace** frío.* – Ich spüre, dass es kalt ist. | bedauern: *Siento que **haga** frío.* – Schade, dass es kalt ist. |\n"
      "| **comprender / entender** | verstehen (Information): *Entiendo que **estás** cansado.* (habe es verstanden) | Verständnis zeigen: *Entiendo que **estés** cansado.* (ist nachvollziehbar) |\n"
      "| **insistir en** | betonen: *Insiste en que **es** inocente.* | darauf bestehen: *Insiste en que **paguemos**.* |\n"
      "| **temer** | vermuten (höflich): *Me temo que no **hay** mesa.* | fürchten: *Temo que no **haya** mesa.* |\n\n"
      "Auch **percibir, intuir, notar** stehen als Wahrnehmung mit Indikativ, verneint oft mit Subjuntivo: *No noté que **estuviera** molesto.*",
      [("Dice que está bien.", "Er sagt, es geht ihm gut."), ("Dice que lo llames.", "Er sagt, du sollst ihn anrufen."),
       ("Siento que no puedas venir.", "Es tut mir leid, dass du nicht kommen kannst."), ("Comprendo que estés decepcionado.", "Ich kann verstehen, dass du enttäuscht bist.")],
      [L("Carmen dice que ___ (ella, llegar) a las ocho. (Information)", "llega", "mitteilen → Indikativ.", de="Carmen sagt, sie kommt um acht."),
       L("Carmen dice que ___ (tú, llegar) a las ocho. (Aufforderung)", "llegues", "auffordern → Subjuntivo.", de="Carmen sagt, du sollst um acht kommen."),
       L("Siento que ___ (estar) temblando la tierra. (spüre)", "está", "wahrnehmen → Indikativ.", de="Ich spüre, dass die Erde bebt."),
       L("Siento mucho que ___ (tú, estar) enfermo. (bedaure)", "estés", "bedauern → Subjuntivo.", de="Es tut mir sehr leid, dass du krank bist."),
       L("Entiendo que ___ (tú, estar) molesto, es normal.", "estés", "Verständnis zeigen → Subjuntivo.", de="Ich verstehe, dass du verärgert bist, das ist normal."),
       L("Me temo que no ___ (quedar) habitaciones.", "quedan", "höfliche Mitteilung → Indikativ.", de="Leider sind keine Zimmer mehr frei."),
       A("»Er besteht darauf, dass wir bezahlen.«", ["Insiste en que paguemos.", "Insiste en que pagamos."], 0, "fordern → Subjuntivo."),
       B("Ich habe nicht bemerkt, dass er traurig war.", ["No", "noté", "que", "estuviera", "triste."], "verneinte Wahrnehmung → Subjuntivo.")],
      typische_fehler=["*Me dijo que venía* für eine Aufforderung – gemeint war: **que viniera**."],
      denkfrage=("»Dice que vayas.« Was will die Person?", ["dass du gehst", "sie teilt mit, dass sie geht"], 0)),

    G("g02", "Der Umstand, dass …: el hecho de que + Subjuntivo", "Bewertete Tatsachen am Satzanfang.",
      "Steht eine Tatsache als **Thema** am Satzanfang und wird danach bewertet, nimmt das gehobene Spanisch den Subjuntivo – obwohl es wahr ist:\n\n"
      "- ***El hecho de que hables** español te ayuda.* – Dass du Spanisch sprichst, hilft dir.\n- ***Que no me llamaras** me dolió.* – Dass du mich nicht angerufen hast, tat mir weh.\n"
      "- ***Que sea** caro no significa que sea bueno.* – Dass es teuer ist, heißt nicht, dass es gut ist.\n\n"
      "Warum? Der Satz stellt die Tatsache nicht als Neuigkeit hin, sondern als Ausgangspunkt für eine Bewertung.\n\n"
      "Steht *el hecho de que* nach Verben wie *ignorar* oder *destacar* und betont wird, dass es wirklich so ist, ist auch der Indikativ möglich: *Destacó el hecho de que **había** más turistas.* Am Satzanfang: Subjuntivo.\n\n"
      "Ähnlich: ***no significa que / no quiere decir que** + Subjuntivo*.",
      [("El hecho de que viva aquí no me convierte en dominicano.", "Dass ich hier lebe, macht mich nicht zum Dominikaner."), ("Que llegues tarde ya no me sorprende.", "Dass du zu spät kommst, überrascht mich nicht mehr."),
       ("Que hable bien no significa que lo entienda todo.", "Dass er gut spricht, heißt nicht, dass er alles versteht."), ("El hecho de que hubiera llovido complicó todo.", "Dass es geregnet hatte, machte alles schwieriger.")],
      [L("El hecho de que ___ (tú, hablar) dos idiomas es una ventaja.", "hables", "Satzanfang, Bewertung → Subjuntivo.", de="Dass du zwei Sprachen sprichst, ist ein Vorteil."),
       L("Que no me ___ (tú, avisar) me molestó.", "avisaras", "Vergangenheit → imperfecto de subjuntivo.", de="Dass du mir nicht Bescheid gesagt hast, hat mich geärgert."),
       L("Que sea barato no significa que ___ (ser) malo.", "sea", "no significa que → Subjuntivo.", de="Dass es billig ist, heißt nicht, dass es schlecht ist."),
       L("El hecho de que ___ (haber) tanta gente nos sorprendió.", "hubiera", "Vergangenheit.", de="Dass so viele Leute da waren, überraschte uns."),
       L("No quiere decir que no te ___ (yo, querer).", "quiera", "no quiere decir que.", de="Das heißt nicht, dass ich dich nicht liebe."),
       A("Welcher Satz klingt gehoben und richtig?", ["El hecho de que sea extranjero no importa.", "El hecho de que es extranjero no importa."], 0, "Satzanfang → Subjuntivo."),
       U("Dass du hier bist, freut mich.", ["Que estés aquí me alegra.", "El hecho de que estés aquí me alegra."], "Subjuntivo."),
       B("Dass es regnet, ist kein Problem.", ["Que", "llueva", "no", "es", "un", "problema."], "Que + Subjuntivo.")],
      typische_fehler=["*Que es caro no significa que es bueno* – beide Teile: **Que sea caro no significa que sea bueno**."]),

    G("g03", "Der Einzige, der …: Subjuntivo nach Superlativen", "el único que, lo mejor que, el primero que.",
      "Nach **Superlativen** und Ausdrücken wie **el único, el primero, el último** kann im Relativsatz Indikativ oder Subjuntivo stehen:\n\n"
      "- **Indikativ**: sachliche Feststellung. *Es el único que **habla** alemán.* – Er ist der Einzige, der Deutsch spricht.\n"
      "- **Subjuntivo**: subjektiv, betont, mit Gefühl. *Es lo más bonito que **haya visto** nunca.* – Das ist das Schönste, was ich je gesehen habe.\n\n"
      "Typisch mit **nunca / jamás / en mi vida**: *Es la mejor comida que **haya probado** jamás.*\n\n"
      "Bei *el primero / el último* in Erzählungen oft Subjuntivo der Vergangenheit: *Fue el primero que **llegara** a la cima.* (literarisch; im Alltag: llegó)",
      [("Eres la única persona que me entiende.", "Du bist der einzige Mensch, der mich versteht."), ("Es lo más difícil que haya hecho en mi vida.", "Das ist das Schwierigste, was ich je gemacht habe."),
       ("Es el mejor libro que se haya escrito sobre la isla.", "Es ist das beste Buch, das je über die Insel geschrieben wurde."), ("Fue el único que no se quejó.", "Er war der Einzige, der sich nicht beschwerte.")],
      [L("Es lo más bonito que ___ (yo, ver) jamás.", "haya visto", "Superlativ + jamás → Subjuntivo.", de="Das ist das Schönste, was ich je gesehen habe."),
       L("Eres el único que me ___ (entender). (Feststellung)", "entiende", "sachlich → Indikativ.", de="Du bist der Einzige, der mich versteht."),
       L("Es la mejor playa que ___ (nosotros, conocer) en nuestra vida.", "hayamos conocido", "en nuestra vida → Subjuntivo.", de="Das ist der beste Strand, den wir je kennengelernt haben."),
       L("Fue el último que ___ (salir) del edificio. (Erzählung, Alltag)", "salió", "Alltag → indefinido.", de="Er war der Letzte, der das Gebäude verließ."),
       A("»Das ist das Leckerste, was ich je gegessen habe.«", ["Es lo más rico que haya comido nunca.", "Es lo más rico que he comido nunca.", "Beides ist möglich."], 2, "Subjuntivo betont, Indikativ sachlich."),
       A("Was verstärkt den Subjuntivo nach Superlativ?", ["jamás, nunca, en mi vida", "ayer, hoy"], 0, "Ausdrücke für »je«."),
       U("Du bist die einzige Person, die das weiß.", ["Eres la única persona que lo sabe.", "Eres la única que lo sabe."], "sachlich."),
       B("Das ist das Schwierigste, was ich je getan habe.", ["Es", "lo", "más", "difícil", "que", "haya", "hecho", "jamás."], "Subjuntivo.")],
      typische_fehler=["*lo más bonito que he visto nunca* ist nicht falsch – aber gehoben und emotional klingt **que haya visto**."]),

    G("g04", "Einräumen auf hohem Niveau: por más que, si bien, pese a que, aun cuando", "Konzessive Bindewörter mit feinen Unterschieden.",
      "Neben *aunque* gibt es gehobenere Alternativen:\n\n"
      "| | Modus | Bedeutung |\n|---|---|---|\n| **si bien** | Indikativ | zwar …, (aber) – sachlich, schriftlich |\n| **pese a que / a pesar de que** | Ind. (Tatsache) / Subj. (egal) | obwohl / auch wenn |\n"
      "| **por más que / por mucho que** | meist Subjuntivo | so sehr auch |\n| **aun cuando** | Ind. / Subj. | selbst wenn (Subj.), obwohl (Ind.) |\n| **y eso que** | Indikativ | und dabei (umgangssprachlich) |\n| **con lo que** + Ind. | Indikativ | wo doch (Vorwurf) |\n\n"
      "- ***Si bien** el país **crece**, la pobreza persiste.* – Zwar wächst das Land, doch die Armut bleibt.\n- ***Por más que** lo **intente**, no lo consigo.*\n"
      "- *Llegó tarde, **y eso que** salió temprano.* – Er kam zu spät, und dabei war er früh losgefahren.\n- ***Con lo que** te **quiero**, ¿cómo puedes decir eso?* – Wo ich dich doch so liebe …",
      [("Si bien es caro, la calidad es excelente.", "Zwar ist es teuer, aber die Qualität ist hervorragend."), ("Por más que ahorre, no llego a fin de mes.", "So sehr ich auch spare, ich komme nicht über die Runden."),
       ("Pese a que llovía, salimos.", "Obwohl es regnete, gingen wir hinaus."), ("No aprobó, y eso que estudió mucho.", "Er hat nicht bestanden, und dabei hat er viel gelernt.")],
      [L("Si ___ la economía crece, los sueldos no suben.", "bien", "si bien = zwar.", de="Zwar wächst die Wirtschaft, aber die Löhne steigen nicht."),
       L("Por más que ___ (yo, explicar), no me entiende.", "explique", "por más que + Subjuntivo.", de="So sehr ich es auch erkläre, er versteht mich nicht."),
       L("Pese a que ___ (hacer) frío, se bañaron. (Tatsache)", "hacía", "Tatsache → Indikativ.", de="Obwohl es kalt war, badeten sie."),
       L("Aun cuando ___ (tú, tener) razón, deberías disculparte.", "tengas", "selbst wenn → Subjuntivo.", de="Selbst wenn du recht hast, solltest du dich entschuldigen."),
       L("Está agotado, y eso que ___ (dormir) diez horas.", "durmió", "y eso que + Indikativ.", de="Er ist erschöpft, und dabei hat er zehn Stunden geschlafen."),
       A("Welche Konjunktion steht fast immer mit Indikativ?", ["si bien", "por más que"], 0, "si bien + Indikativ."),
       U("So sehr er auch arbeitet, er verdient wenig.", ["Por más que trabaje, gana poco.", "Por mucho que trabaje, gana poco."], "por más que + Subjuntivo."),
       B("Zwar ist es weit, aber es lohnt sich.", ["Si", "bien", "está", "lejos,", "vale", "la", "pena."], "si bien.")],
      typische_fehler=["*si bien sea* – si bien verlangt den **Indikativ**: *si bien es*."]),

    G("g05", "Bedingungen fein abstufen: de no ser por, siempre y cuando, como + Subjuntivo", "Wenn, sofern, es sei denn – und die Drohung mit como.",
      "Neben *si* gibt es viele Bedingungsausdrücke mit eigenem Ton:\n\n"
      "| Ausdruck | Modus | Ton |\n|---|---|---|\n| **siempre y cuando / a condición de que** | Subjuntivo | strenge Bedingung |\n| **de no ser por** + Nomen | | wenn … nicht gewesen wäre |\n"
      "| **de + Infinitiv** | | wenn (gehoben) |\n| **como** + Subjuntivo | Subjuntivo | **Drohung / Warnung** |\n| **salvo que / excepto que** | Subjuntivo | außer wenn |\n| **en el supuesto de que** | Subjuntivo | für den Fall, dass (juristisch) |\n\n"
      "**Achtung bei como:** Mit Indikativ = da/weil; mit Subjuntivo = wenn (Warnung):\n- *Como **llegas** tarde, no te espero.* – Da du spät kommst …\n- ***Como llegues** tarde, no te espero.* – Wenn du zu spät kommst, warte ich nicht! (Drohung)\n\n"
      "*De no ser por ti, me habría perdido.* – Ohne dich hätte ich mich verlaufen.",
      [("De no ser por la lluvia, habríamos ido.", "Wenn der Regen nicht gewesen wäre, wären wir gegangen."), ("Como vuelvas a mentir, se acabó.", "Wenn du noch einmal lügst, ist Schluss."),
       ("Le doy el trabajo siempre y cuando sea puntual.", "Ich gebe ihm die Arbeit, sofern er pünktlich ist."), ("Salvo que llueva, la fiesta será en el jardín.", "Außer es regnet, ist die Feier im Garten.")],
      [L("De no ser ___ ti, me habría perdido.", "por", "de no ser por.", de="Ohne dich hätte ich mich verlaufen."),
       L("Como ___ (tú, volver) a llegar tarde, te despido. (Drohung)", "vuelvas", "como + Subjuntivo = Drohung.", de="Wenn du noch einmal zu spät kommst, entlasse ich dich."),
       L("Como ___ (tú, llegar) siempre tarde, ya no te espero. (Grund)", "llegas", "como + Indikativ = da.", de="Da du immer zu spät kommst, warte ich nicht mehr."),
       L("Te lo presto siempre y cuando me lo ___ (devolver) mañana.", "devuelvas", "siempre y cuando + Subjuntivo.", de="Ich leihe es dir, sofern du es morgen zurückgibst."),
       L("Salvo que ___ (haber) problemas, firmamos el lunes.", "haya", "salvo que + Subjuntivo.", de="Außer es gibt Probleme, unterschreiben wir am Montag."),
       A("»Como no estudies, suspendes.« Das ist …", ["eine Warnung", "eine Begründung"], 0, "como + Subjuntivo."),
       U("Ohne deine Hilfe wäre ich gescheitert.", ["De no ser por tu ayuda, habría fracasado.", "Sin tu ayuda, habría fracasado."], "de no ser por."),
       B("Wenn du es anfasst, gibt's Ärger!", ["¡Como", "lo", "toques,", "te", "vas", "a", "enterar!"], "como + Subjuntivo.")],
      typische_fehler=["*Como llegues tarde* als neutrale Bedingung – es klingt immer nach Warnung. Neutral: **Si llegas tarde**."]),

    G("g06", "Der Konditional für Unbestätigtes und Prognosen", "Según las previsiones, la economía crecería …",
      "Der Konditional hat im Pressestil eine besondere Aufgabe: Er zeigt, dass eine Information **nicht bestätigt** ist oder aus einer **anderen Quelle** stammt (wie im Deutschen »soll« oder der Konjunktiv I):\n\n"
      "- *El ministro **habría recibido** sobornos.* – Der Minister soll Bestechungsgeld erhalten haben.\n- *Según las previsiones, la economía **crecería** un cuatro por ciento.* – Laut Prognosen soll die Wirtschaft um vier Prozent wachsen.\n"
      "- *Las exportaciones **se habrían duplicado**.* – Die Exporte sollen sich verdoppelt haben.\n\n"
      "Dieser Gebrauch gilt in manchen Stilbüchern als Anglizismus/Gallizismus, ist aber in der lateinamerikanischen Presse sehr verbreitet. Neutraler: *según…, la economía crecerá*; *al parecer, …*\n\n"
      "Für Zukunft aus Sicht der Vergangenheit (Futur in der Vergangenheit): *Nadie sabía que aquel niño **llegaría** a ser presidente.*",
      [("Según fuentes oficiales, el proyecto costaría dos millones.", "Laut offiziellen Quellen soll das Projekt zwei Millionen kosten."), ("El sospechoso habría huido al extranjero.", "Der Verdächtige soll ins Ausland geflohen sein."),
       ("Nadie imaginaba que la crisis duraría tanto.", "Niemand ahnte, dass die Krise so lange dauern würde."), ("El desempleo rondaría el seis por ciento.", "Die Arbeitslosigkeit soll bei etwa sechs Prozent liegen.")],
      [L("El presidente ___ (renunciar), según la prensa.", "habría renunciado", "unbestätigt, Vergangenheit.", de="Der Präsident soll zurückgetreten sein, laut Presse."),
       L("Según el informe, el turismo ___ (generar) diez mil empleos.", "generaría", "Prognose aus Quelle.", de="Laut dem Bericht soll der Tourismus zehntausend Stellen schaffen."),
       L("Nadie sabía que el proyecto ___ (fracasar).", "fracasaría", "Zukunft aus Sicht der Vergangenheit.", de="Niemand wusste, dass das Projekt scheitern würde."),
       L("Las ventas se ___ (duplicar) en un año, según la empresa.", "habrían duplicado", "unbestätigt.", de="Die Verkäufe sollen sich laut Firma in einem Jahr verdoppelt haben."),
       A("»Der Täter soll geflohen sein.«", ["El autor habría huido.", "El autor huyó seguramente."], 0, "Konditional = soll."),
       A("Welche Formulierung ist am neutralsten?", ["Al parecer, el autor huyó.", "El autor habría huido."], 0, "al parecer + Indikativ."),
       U("Laut den Prognosen soll es regnen.", ["Según las previsiones, llovería.", "Según las previsiones, va a llover."], "Konditional oder neutral."),
       B("Die Kosten sollen gestiegen sein.", ["Los", "costos", "habrían", "aumentado."], "habrían + Partizip.")],
      typische_fehler=["Den Pressestil-Konditional im persönlichen Gespräch verwenden – dort klingt *dicen que …* natürlicher."]),

    G("g07", "Nominalstil: die Verabschiedung, der Anstieg", "Verben zu Nomen machen wie in der Zeitung.",
      "Zeitungen, Berichte und Behörden verdichten Sätze, indem sie **Nomen statt Verben** benutzen:\n\n"
      "| verbal | nominal |\n|---|---|\n| *Cuando aprobaron la ley …* | *Tras la **aprobación** de la ley …* |\n| *Los precios subieron.* | *La **subida** de los precios …* |\n"
      "| *El metro empezará a funcionar.* | *La **puesta en marcha** del metro …* |\n| *La norma entra en vigor en enero.* | *La **entrada en vigor** de la norma …* |\n\n"
      "Typische Endungen: **-ción** (aprobación), **-miento** (crecimiento), **-ida / -ada** (subida, llegada), **-o** (aumento, cambio), **-encia** (presencia).\n\n"
      "Präpositionen helfen beim Verdichten: **tras** (nach), **ante** (angesichts), **mediante** (mittels), **con motivo de** (anlässlich).\n\n"
      "Für dein eigenes Schreiben: Ein wenig Nominalstil wirkt professionell, zu viel wirkt steif.",
      [("Tras la aprobación de la reforma, hubo protestas.", "Nach der Verabschiedung der Reform gab es Proteste."), ("La subida del combustible preocupa a los transportistas.", "Der Anstieg der Treibstoffpreise beunruhigt die Transportunternehmer."),
       ("Se anunció la puesta en marcha de un plan de ayuda.", "Der Start eines Hilfsplans wurde angekündigt."), ("Ante el aumento de casos, se tomaron medidas.", "Angesichts der Zunahme der Fälle wurden Maßnahmen ergriffen.")],
      [L("aprobar → la ___", "aprobación", "-ar → -ación.", de="die Verabschiedung"),
       L("crecer → el ___", "crecimiento", "-er → -imiento.", de="das Wachstum"),
       L("subir → la ___", "subida", "-ir → -ida.", de="der Anstieg"),
       L("llegar → la ___", "llegada", "-ar → -ada.", de="die Ankunft"),
       L("___ la llegada del ministro, empezó la reunión. (nach)", "Tras", "tras = nach.", de="Nach der Ankunft des Ministers begann die Sitzung."),
       L("Ante el ___ de turistas, abrieron más hoteles. (Zunahme)", "aumento", "aumentar → el aumento.", de="Angesichts der Zunahme der Touristen eröffneten mehr Hotels."),
       A("Nominalstil für »als das Gesetz in Kraft trat«?", ["con la entrada en vigor de la ley", "cuando entraba la ley"], 0, "la entrada en vigor."),
       B("Nach der Verabschiedung des Gesetzes", ["Tras", "la", "aprobación", "de", "la", "ley"], "tras + Nomen.")],
      typische_fehler=["*el aumentación* – es heißt **el aumento**; nicht jedes Verb bildet -ción."]),

    G("g08", "Unpersönlich sagen: se dice, se espera, se prevé", "Das unpersönliche se in Medien und Verwaltung.",
      "Für Gerüchte, Erwartungen und allgemeine Aussagen nutzt man das **unpersönliche se**:\n\n"
      "| | |\n|---|---|\n| **se dice que** | man sagt / es heißt |\n| **se rumorea que** | man munkelt |\n| **se cree que** | man glaubt |\n| **se espera que** + Subj. | man erwartet / hofft |\n| **se prevé que** + Ind. | es wird erwartet (Prognose) |\n| **se sabe que** | bekanntlich |\n| **se ruega** + Inf. | man wird gebeten |\n\n"
      "Achtung beim Modus: **se espera que** (Hoffnung) → Subjuntivo: *Se espera que la lluvia **cese**.* **se prevé que** (Prognose) → Indikativ (meist Futur): *Se prevé que **lloverá**.*\n\n"
      "Unterschied **se pasiva** und **se impersonal**: *Se venden casas* (Verb passt sich an: Mehrzahl). *Se busca a los testigos* (Personen mit a → Verb bleibt Einzahl).",
      [("Se dice que el ministro dimitirá.", "Es heißt, der Minister werde zurücktreten."), ("Se espera que el huracán se debilite.", "Man hofft, dass sich der Hurrikan abschwächt."),
       ("Se prevé que la temperatura bajará.", "Es wird erwartet, dass die Temperatur sinkt."), ("Se busca a dos sospechosos.", "Zwei Verdächtige werden gesucht.")],
      [L("Se ___ que habrá elecciones anticipadas. (munkelt)", "rumorea", "se rumorea que.", de="Man munkelt, es werde vorgezogene Wahlen geben."),
       L("Se espera que el ciclón ___ (perder) fuerza.", "pierda", "se espera que + Subjuntivo.", de="Man hofft, dass der Wirbelsturm an Kraft verliert."),
       L("Se prevé que la economía ___ (crecer) este año.", "crecerá", "Prognose → Indikativ.", de="Es wird erwartet, dass die Wirtschaft dieses Jahr wächst."),
       L("Se ___ (vender) apartamentos.", "venden", "se pasiva: Mehrzahl.", de="Wohnungen zu verkaufen."),
       L("Se ___ (buscar) a los testigos del accidente.", "busca", "Personen mit a → Einzahl.", de="Die Zeugen des Unfalls werden gesucht."),
       L("Se ruega no ___ (fumar).", "fumar", "se ruega + Infinitiv.", de="Bitte nicht rauchen."),
       A("»Es wird erwartet, dass es regnet.« (Wetterbericht)", ["Se prevé que lloverá.", "Se prevé que llueva."], 0, "Prognose → Indikativ."),
       B("Man sagt, dass er reich ist.", ["Se", "dice", "que", "es", "rico."], "se dice que.")],
      typische_fehler=["*Se buscan a los testigos* – mit a vor Personen bleibt das Verb Einzahl: **Se busca a los testigos**."]),

    G("g09", "Zitieren und Abstand nehmen", "al parecer, supuestamente, según, presunto.",
      "Wer berichtet, muss zeigen, **woher** eine Information kommt und **wie sicher** sie ist:\n\n"
      "| Ausdruck | Wirkung |\n|---|---|\n| **según** + Quelle | neutral: laut |\n| **de acuerdo con** | neutral, etwas formeller |\n| **al parecer** | anscheinend (Indikativ) |\n| **supuestamente** | angeblich (Zweifel) |\n"
      "| **presunto / presunta** | mutmaßlich (vor Gericht noch nicht verurteilt) |\n| **fuentes cercanas a** | Insiderquellen |\n| **habría** + Partizip | soll … haben (unbestätigt) |\n| **aseguran / afirman que** | sie versichern / behaupten |\n\n"
      "Redeverben zeigen die Haltung des Berichtenden:\n- neutral: *dijo, afirmó, explicó, señaló*\n- zweifelnd: *alegó, pretendió, sostuvo*\n- bestätigend: *reconoció, admitió, confirmó*\n- bestreitend: *negó, desmintió*\n\n"
      "Nach *negar / desmentir que* steht meist Subjuntivo: *Negó que **hubiera** recibido dinero.*",
      [("Al parecer, el incendio empezó en la cocina.", "Anscheinend begann der Brand in der Küche."), ("El presunto ladrón fue detenido.", "Der mutmaßliche Dieb wurde festgenommen."),
       ("Supuestamente, nadie sabía nada.", "Angeblich wusste niemand etwas."), ("El ministro negó que hubiera recibido dinero.", "Der Minister bestritt, Geld erhalten zu haben.")],
      [L("Al ___, la reunión se canceló.", "parecer", "al parecer = anscheinend.", de="Anscheinend wurde die Sitzung abgesagt."),
       L("El ___ autor del robo está en prisión. (mutmaßliche)", "presunto", "presunto = mutmaßlich.", de="Der mutmaßliche Täter des Diebstahls ist im Gefängnis."),
       L("El gobierno ___ la noticia. (dementierte)", "desmintió", "desmentir, indefinido.", de="Die Regierung dementierte die Nachricht."),
       L("Negó que ___ (él, estar) allí.", "estuviera", "negar que + Subjuntivo.", de="Er bestritt, dort gewesen zu sein."),
       L("___ el portavoz, no hay heridos. (laut)", "Según", "según + Quelle.", de="Laut dem Sprecher gibt es keine Verletzten."),
       A("Welches Verb zeigt, dass jemand etwas zugibt?", ["reconoció", "alegó", "negó"], 0, "reconocer = zugeben."),
       A("»supuestamente« drückt aus …", ["Zweifel", "Sicherheit"], 0, "angeblich."),
       B("Er gab zu, dass er sich geirrt hatte.", ["Reconoció", "que", "se", "había", "equivocado."], "reconocer + Indikativ.")],
      typische_fehler=["*el presunto culpable* nach einem Urteil – nach der Verurteilung heißt es **el culpable**."]),

    G("g10", "Ziel und Folge gehoben: a fin de que, con el fin de, de ahí que", "Damit, um zu, daher – in Texten.",
      "**Zweck** (damit / um zu):\n- gleiche Person → Infinitiv: ***con el fin de / a fin de / con el objetivo de** proteger …*\n- andere Person → Subjuntivo: ***a fin de que / con el fin de que / con el objeto de que** + Subj.*\n\n"
      "- *Se creó la reserva **con el fin de** proteger las aves.*\n- *Se informa a la población **a fin de que** **tome** precauciones.*\n\n"
      "**Folge mit Subjuntivo: de ahí que** – daher, deshalb. Ungewöhnlich, aber fest: Nach *de ahí que* steht der **Subjuntivo**, obwohl es eine Tatsache ist (die Folge wird als bekannt vorausgesetzt):\n"
      "- *Llovió poco; **de ahí que** el río **esté** seco.* – Es regnete wenig; daher ist der Fluss trocken.\n\n"
      "Vergleiche: *por eso / por lo tanto* + Indikativ.",
      [("Se plantaron árboles con el fin de frenar la erosión.", "Es wurden Bäume gepflanzt, um die Erosion zu bremsen."), ("Se cerró la playa a fin de que los corales se recuperen.", "Der Strand wurde gesperrt, damit sich die Korallen erholen."),
       ("No llovió en meses; de ahí que haya escasez de agua.", "Es regnete monatelang nicht; daher herrscht Wassermangel."), ("Por eso hay escasez de agua.", "Deshalb herrscht Wassermangel.")],
      [L("Se creó el parque con el fin ___ proteger la fauna.", "de", "con el fin de + Infinitiv.", de="Der Park wurde geschaffen, um die Tierwelt zu schützen."),
       L("Les avisamos a fin de que ___ (ellos, poder) prepararse.", "puedan", "a fin de que + Subjuntivo.", de="Wir benachrichtigen sie, damit sie sich vorbereiten können."),
       L("Hubo sequía; de ahí que los precios ___ (subir).", ["hayan subido", "subieran"], "de ahí que + Subjuntivo (Perfekt oder Imperfekt).", de="Es gab Dürre; daher sind die Preise gestiegen."),
       L("Hubo sequía; por eso los precios ___ (subir).", "subieron", "por eso + Indikativ.", de="Es gab Dürre; deshalb stiegen die Preise."),
       A("Nach »de ahí que« steht …", ["der Subjuntivo", "der Indikativ"], 0, "fest mit Subjuntivo."),
       A("»um die Strände zu schützen« (gleiche Person)", ["con el fin de proteger las playas", "con el fin de que protejan las playas"], 0, "gleiche Person → Infinitiv."),
       U("Wir sprechen langsam, damit alle verstehen.", ["Hablamos despacio a fin de que todos entiendan.", "Hablamos despacio para que todos entiendan."], "Subjuntivo."),
       B("Daher ist es so teuer.", ["De", "ahí", "que", "sea", "tan", "caro."], "de ahí que + Subjuntivo.")],
      typische_fehler=["*de ahí que es* – richtig: **de ahí que sea**."]),

    G("g11", "Folgen betonen: tan … que, de tal modo que", "So …, dass – die Intensität zeigen.",
      "Folgen, die aus einer **Intensität** entstehen:\n\n"
      "- **tan** + Adjektiv/Adverb + **que**: *Hacía **tan** calor **que** no dormí.*\n- **tanto/-a/-os/-as** + Nomen + **que**: *Había **tanta** gente **que** no cabíamos.*\n- Verb + **tanto que**: *Llovió **tanto que** se inundó la calle.*\n"
      "- **de tal modo / de tal manera / de tal forma que**: *Habló **de tal modo que** todos lo entendieron.*\n- **un/a** + Nomen + **tal que**: *Hubo **una tormenta tal que** cortaron la luz.*\n\n"
      "Steht die Folge **verneint** im Hauptsatz, kommt der Subjuntivo: *No es **tan** caro **que** no **podamos** pagarlo.* – Es ist nicht so teuer, dass wir es nicht bezahlen könnten.\n\n"
      "**de tal modo que** + Subjuntivo heißt **so, dass** (Absicht): *Organízalo de tal modo que todos **puedan** venir.*",
      [("El huracán fue tan fuerte que destruyó el puerto.", "Der Hurrikan war so stark, dass er den Hafen zerstörte."), ("Había tanto sargazo que cerraron la playa.", "Es gab so viel Sargassum, dass der Strand gesperrt wurde."),
       ("No hace tanto frío que tengamos que quedarnos en casa.", "Es ist nicht so kalt, dass wir zu Hause bleiben müssten."), ("Lo explicó de tal modo que lo entendimos todos.", "Er erklärte es so, dass wir alle es verstanden.")],
      [L("Estaba ___ cansado que me dormí en el bus.", "tan", "tan + Adjektiv.", de="Ich war so müde, dass ich im Bus eingeschlafen bin."),
       L("Había ___ gente que no pudimos entrar.", "tanta", "tanta + gente.", de="Es waren so viele Leute da, dass wir nicht reinkamen."),
       L("Llovió ___ que se suspendió el partido.", "tanto", "Verb + tanto que.", de="Es regnete so viel, dass das Spiel abgesagt wurde."),
       L("No es tan difícil que no lo ___ (tú, poder) hacer.", "puedas", "verneint → Subjuntivo.", de="Es ist nicht so schwer, dass du es nicht schaffen könntest."),
       L("Organízalo de tal modo que todos ___ (estar) contentos.", "estén", "Absicht → Subjuntivo.", de="Organisiere es so, dass alle zufrieden sind."),
       A("»Es gab so viele Mücken, dass wir gingen.«", ["Había tantos mosquitos que nos fuimos.", "Había tan mosquitos que nos fuimos."], 0, "tantos + Nomen."),
       U("Es war so heiß, dass niemand rausging.", ["Hacía tanto calor que nadie salió.", "Hacía tanto calor que nadie salía."], "tanto calor."),
       B("Er sprach so schnell, dass ich nichts verstand.", ["Habló", "tan", "rápido", "que", "no", "entendí", "nada."], "tan + Adverb.")],
      typische_fehler=["*tan calor* – vor Nomen: **tanto calor**."]),

    G("g12", "Vergleichen auf hohem Niveau: a medida que, más bien, en comparación con", "Entwicklungen und Abstufungen beschreiben.",
      "**a medida que** – in dem Maße, wie / je mehr: beschreibt parallele Entwicklungen.\n- *A medida que sube la temperatura, **mueren** los corales.*\n- Für Zukunft mit Subjuntivo: *A medida que **avances**, será más fácil.*\n\n"
      "**más bien** – eher, vielmehr (Korrektur): *No es tímido, **más bien** reservado.*\n\n"
      "**en comparación con / comparado con / frente a** – im Vergleich zu: *En comparación con 2020, hay menos turistas.*\n\n"
      "Gehobene Vergleichswörter:\n- **mayor / menor** statt *más grande / más pequeño* bei Abstraktem: *un **mayor** riesgo*\n- **el doble / el triple de**: *cuesta **el doble que** antes*\n- **cuanto más … tanto más** (literarisch, mit tanto)\n- **de lo que** vor einem Satz: *Es más caro **de lo que** pensaba.*\n- **del que / de la que / de los que** vor Nomen + Satz: *Gastó más dinero **del que** tenía.*",
      [("A medida que pasan los años, la ciudad crece.", "Mit den Jahren wächst die Stadt."), ("No es caro, más bien barato.", "Es ist nicht teuer, eher billig."),
       ("Es más complicado de lo que parece.", "Es ist komplizierter, als es aussieht."), ("Gastó más dinero del que tenía.", "Er gab mehr Geld aus, als er hatte.")],
      [L("A ___ que sube el mar, desaparecen las playas.", "medida", "a medida que.", de="In dem Maße, wie das Meer steigt, verschwinden die Strände."),
       L("A medida que ___ (tú, practicar), te será más fácil.", "practiques", "Zukunft → Subjuntivo.", de="Je mehr du übst, desto leichter wird es dir fallen."),
       L("No está enfadado; más ___ triste.", "bien", "más bien = eher.", de="Er ist nicht wütend, eher traurig."),
       L("Es más difícil de ___ que pensaba.", "lo", "de lo que + Satz.", de="Es ist schwieriger, als ich dachte."),
       L("Compró más comida de ___ que necesitaba.", "la", "de la que (comida).", de="Er kaufte mehr Essen, als er brauchte."),
       A("»ein größeres Risiko« (gehoben)", ["un mayor riesgo", "un más grande riesgo"], 0, "mayor bei Abstraktem."),
       U("Es ist teurer, als ich dachte.", ["Es más caro de lo que pensaba.", "Es más caro de lo que creía."], "de lo que."),
       B("Im Vergleich zum letzten Jahr gibt es weniger Regen.", ["En", "comparación", "con", "el", "año", "pasado,", "llueve", "menos."], "en comparación con.")],
      typische_fehler=["*más caro que pensaba* – vor einem Satz: **más caro de lo que pensaba**."]),

    G("g13", "Register: tú, usted, don und doña", "Wann wie ansprechen – und wie man den Ton wechselt.",
      "Die Wahl zwischen **tú** und **usted** ist in Lateinamerika vielschichtig:\n\n"
      "- **usted**: Ältere, Behörden, Dienstleister, Unbekannte, im Beruf zunächst. In Kolumbien, Costa Rica und Teilen Mittelamerikas auch unter Freunden und in Familien.\n"
      "- **tú**: Gleichaltrige, Freunde, junge Leute, im Tourismus oft schnell.\n- In der Dominikanischen Republik duzt man schnell, Ältere werden aber gesiezt.\n\n"
      "**don / doña** + Vorname: respektvoll und warm, besonders für Ältere: *doña Carmen, don Luis*. Nie mit Nachnamen allein.\n\n"
      "**Den Wechsel anbieten:** *¿Nos tuteamos? / Puedes tutearme. / Trátame de tú.*\n\n"
      "**Register in Texten:**\n| informell | neutral | formell |\n|---|---|---|\n| *¿Me pasas …?* | *¿Me podrías pasar …?* | *¿Sería tan amable de …?* |\n| *Te cuento que …* | *Te escribo para …* | *Me dirijo a usted para …* |\n| *Un abrazo* | *Saludos* | *Atentamente* |",
      [("¿Nos tuteamos?", "Wollen wir uns duzen?"), ("Buenas tardes, doña Carmen. ¿Cómo está usted?", "Guten Tag, Doña Carmen. Wie geht es Ihnen?"),
       ("¿Sería tan amable de cerrar la puerta?", "Wären Sie so freundlich, die Tür zu schließen?"), ("Trátame de tú, por favor.", "Duz mich bitte.")],
      [L("¿Nos ___? (duzen wir uns)", "tuteamos", "tutear.", de="Wollen wir uns duzen?"),
       L("Buenos días, ___ Luis. (respektvoll, älterer Herr)", "don", "don + Vorname.", de="Guten Morgen, Don Luis."),
       L("¿Sería tan amable ___ ayudarme?", "de", "ser tan amable de.", de="Wären Sie so freundlich, mir zu helfen?"),
       L("Trátame ___ tú.", "de", "tratar de tú.", de="Duz mich."),
       A("Wie spricht man eine ältere Nachbarin namens Carmen respektvoll an?", ["doña Carmen", "doña Pérez", "señora Carmen Pérez, tú"], 0, "doña + Vorname."),
       A("Welche Bitte ist am formellsten?", ["¿Sería tan amable de esperar?", "¿Puedes esperar?", "Espera."], 0, "Konditional + amable."),
       U("Duz mich bitte.", ["Tutéame, por favor.", "Trátame de tú, por favor.", "Puedes tutearme."], "tutear."),
       B("Wollen wir uns duzen?", ["¿Nos", "tuteamos?"], "tutearse.")],
      typische_fehler=["*don Pérez* – don und doña stehen vor dem **Vornamen**: *don Luis*."]),

    G("g14", "Wer …, der …: el que / quien + Subjuntivo in Vorschriften", "Verallgemeinernde Relativsätze in Regeln und Gesetzen.",
      "Vorschriften und Regeln sprechen oft über **jeden, der** etwas tut. Weil offen ist, wer das sein wird, steht der **Subjuntivo**:\n\n"
      "- ***El que incumpla** las normas será sancionado.* – Wer die Regeln verletzt, wird bestraft.\n- ***Quien desee** más información, puede llamar.* – Wer mehr Informationen wünscht, kann anrufen.\n"
      "- ***Los que no hayan pagado** deberán hacerlo antes del lunes.*\n\n"
      "Typisch für Vorschriften sind außerdem:\n- **Futur als Befehl**: *El inquilino **deberá** pagar…* – hat zu zahlen.\n- **queda prohibido / queda terminantemente prohibido** + Infinitiv.\n- **se ruega / se prohíbe / se permite** + Infinitiv.\n\n"
      "**Zum Erkennen:** In alten Gesetzestexten steht manchmal das **futuro de subjuntivo** (*el que **incumpliere***). Es ist im Alltag ausgestorben – du musst es nur verstehen, es entspricht dem Subjuntivo Präsens.",
      [("Quien llegue tarde no podrá entrar.", "Wer zu spät kommt, darf nicht hinein."), ("El que no pague a tiempo deberá abonar un recargo.", "Wer nicht rechtzeitig zahlt, muss einen Zuschlag entrichten."),
       ("Queda prohibido fumar en todo el edificio.", "Rauchen ist im ganzen Gebäude verboten."), ("Los huéspedes deberán abandonar la habitación antes de las doce.", "Die Gäste haben das Zimmer vor zwölf Uhr zu verlassen.")],
      [L("El que ___ (incumplir) el contrato pagará una multa.", "incumpla", "verallgemeinernd → Subjuntivo.", de="Wer den Vertrag nicht einhält, zahlt eine Strafe."),
       L("Quien ___ (desear) participar, debe inscribirse.", "desee", "quien + Subjuntivo.", de="Wer teilnehmen möchte, muss sich anmelden."),
       L("Los que no ___ (entregar) los documentos serán excluidos.", "hayan entregado", "bis dahin → Perfekt.", de="Wer die Unterlagen nicht abgegeben hat, wird ausgeschlossen."),
       L("Queda ___ fumar. (verboten)", "prohibido", "queda prohibido.", de="Rauchen verboten."),
       L("El arrendatario ___ (deber) pagar antes del día cinco.", "deberá", "Futur als Pflicht.", de="Der Mieter hat vor dem Fünften zu zahlen."),
       A("»el que incumpliere« ist …", ["eine alte Gesetzesform (futuro de subjuntivo)", "ein Tippfehler"], 0, "nur zum Erkennen."),
       U("Wer Fragen hat, kann mich anrufen.", ["Quien tenga preguntas, puede llamarme.", "El que tenga preguntas, puede llamarme."], "Subjuntivo."),
       B("Wer sucht, der findet.", ["Quien", "busca,", "encuentra."], "Sprichwort: Indikativ, allgemeine Wahrheit.")],
      typische_fehler=["*El que incumple será sancionado* – in Vorschriften für künftige Fälle: **incumpla**."]),

    G("g15", "Müssen oder vermuten: deber und deber de", "Pflicht oder Annahme – ein kleines de macht den Unterschied.",
      "Nach der Norm gilt:\n\n- **deber** + Infinitiv = **Pflicht**: *Debes pagar.* – Du musst zahlen.\n- **deber de** + Infinitiv = **Vermutung**: *Debe de ser tarde.* – Es dürfte spät sein.\n\n"
      "Im Alltag wird *deber* ohne *de* auch für Vermutungen benutzt (*Debe ser tarde*). Das ist akzeptiert. Aber *deber de* für Pflicht gilt als **Fehler**: *~~Debes de pagar~~* → *Debes pagar*.\n\n"
      "Weitere Vermutungsformen (Steigerung der Sicherheit):\n1. *Quizás / tal vez esté en casa.* (vielleicht)\n2. *Estará en casa.* (wohl)\n3. *Debe de estar en casa.* (dürfte, wahrscheinlich)\n4. *Seguro que está en casa.* (sicher)\n\n"
      "In der Vergangenheit: *Debió de perder el bus.* – Er hat wohl den Bus verpasst. *Debía de tener veinte años.* – Er dürfte zwanzig gewesen sein.\n\nPflicht in der Vergangenheit mit Bedauern: ***Debí** decírtelo.* – Ich hätte es dir sagen sollen.",
      [("Debes firmar aquí.", "Sie müssen hier unterschreiben."), ("Debe de ser muy caro.", "Das dürfte sehr teuer sein."),
       ("Debió de olvidarse.", "Er hat es wohl vergessen."), ("Debí llamarte antes.", "Ich hätte dich früher anrufen sollen.")],
      [L("Para entrar, ___ mostrar el pasaporte. (Pflicht, Sie)", "debe", "Pflicht → deber.", de="Um hineinzukommen, müssen Sie den Pass zeigen."),
       L("No contesta. Debe ___ estar durmiendo.", "de", "Vermutung → deber de.", de="Er geht nicht ran. Er dürfte schlafen."),
       L("Debió ___ perder el autobús. (Vermutung)", "de", "debió de = hat wohl.", de="Er hat wohl den Bus verpasst."),
       L("___ decírtelo antes. (hätte sollen, ich)", "Debí", "Bedauern → debí.", de="Ich hätte es dir vorher sagen sollen."),
       A("Was gilt als Fehler?", ["Debes de pagar la multa. (Pflicht)", "Debe de ser tarde. (Vermutung)"], 0, "deber de nie für Pflicht."),
       A("Welche Aussage ist am sichersten?", ["Seguro que está en casa.", "Quizás esté en casa.", "Estará en casa."], 0, "seguro que."),
       U("Er dürfte etwa vierzig sein.", ["Debe de tener unos cuarenta años.", "Debe tener unos cuarenta años.", "Tendrá unos cuarenta años."], "Vermutung."),
       B("Du musst es versuchen.", ["Debes", "intentarlo."], "Pflicht ohne de.")],
      typische_fehler=["*Debes de estudiar más* (gemeint: Pflicht) – richtig: **Debes estudiar más**."]),
]
