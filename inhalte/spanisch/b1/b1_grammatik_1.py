# B1 Grammatik, Themen 1 bis 15 (Kapitel 1 bis 5).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g01", "Das imperfecto: Formen", "Die zweite Vergangenheit – fast ganz regelmäßig.",
      "Neben dem *indefinido* (A2) hat das Spanische eine zweite Vergangenheit: das **pretérito imperfecto**. Die Formen sind erfreulich regelmäßig.\n\n"
      "| | -ar: hablar | -er / -ir: comer, vivir |\n|---|---|---|\n| yo | habl**aba** | com**ía**, viv**ía** |\n| tú | habl**abas** | com**ías** |\n"
      "| él / ella / usted | habl**aba** | com**ía** |\n| nosotros | habl**ábamos** | com**íamos** |\n| ellos / ustedes | habl**aban** | com**ían** |\n\n"
      "*yo* und *él/ella* haben dieselbe Form. Wer gemeint ist, zeigt der Zusammenhang oder ein Pronomen.\n\n"
      "Nur **drei** Verben sind unregelmäßig:\n\n| ser | ir | ver |\n|---|---|---|\n| **era** | **iba** | **veía** |\n| **eras** | **ibas** | **veías** |\n| **era** | **iba** | **veía** |\n| **éramos** | **íbamos** | **veíamos** |\n| **eran** | **iban** | **veían** |\n\n"
      "Von *hay* heißt es **había** (es gab).",
      [("De niño vivía en el campo.", "Als Kind wohnte ich auf dem Land."), ("Mi abuela hablaba muy despacio.", "Meine Großmutter sprach sehr langsam."),
       ("Éramos cinco hermanos.", "Wir waren fünf Geschwister."), ("Había un río detrás de la casa.", "Hinter dem Haus gab es einen Fluss.")],
      [L("De niño yo ___ (jugar) en la calle.", "jugaba", "-ar → -aba.", de="Als Kind spielte ich auf der Straße."),
       L("Mis abuelos ___ (vivir) en el campo.", "vivían", "-ir → -ían.", de="Meine Großeltern lebten auf dem Land."),
       L("Nosotros ___ (ir) a la playa los domingos.", "íbamos", "ir → íbamos.", de="Sonntags gingen wir an den Strand."),
       L("La casa ___ (ser) pequeña.", "era", "ser → era.", de="Das Haus war klein."),
       L("¿Qué ___ (tú, hacer) los fines de semana?", "hacías", "-er → -ías.", de="Was hast du am Wochenende gemacht? (gewöhnlich)"),
       L("En el pueblo no ___ (haber) supermercado.", "había", "hay → había.", de="Im Dorf gab es keinen Supermarkt."),
       A("Welche Form hat einen Akzent?", ["hablabamos", "hablábamos"], 1, "nosotros bei -ar: -ábamos."),
       U("Als Kind sah ich viel fern.", ["De niño veía mucha televisión.", "De niño veía mucho la tele.", "De niño veía mucho la televisión."], "ver → veía."),
       B("Wir waren sehr glücklich.", ["Éramos", "muy", "felices."], "ser → éramos.")],
      typische_fehler=["*iva* oder *eba* – richtig ist **iba** (von ir) mit b.", "*habían muchos turistas* – *había* bleibt immer Einzahl: **había muchos turistas**."],
      denkfrage=("»hablaba« ist eine Vergangenheitsform. Was meinst du, ist sie regelmäßig?", ["ja, fast alle Verben gehen so", "nein, jedes Verb ist anders"], 0)),

    G("g02", "Wie es früher war: das imperfecto für Gewohnheiten", "antes, de niño, siempre – Beschreibungen und Gewohnheiten.",
      "Das *imperfecto* beschreibt, **wie etwas war** und **was man gewöhnlich tat** – ohne Anfang und Ende in den Blick zu nehmen. Wie ein Foto oder ein Bühnenbild.\n\n"
      "1. **Gewohnheiten früher**: *Antes **iba** al trabajo en bicicleta.* – Früher fuhr ich (immer) mit dem Rad zur Arbeit.\n"
      "2. **Beschreibungen**: *La casa **era** grande y **tenía** un jardín.* – Das Haus war groß und hatte einen Garten.\n"
      "3. **Alter, Uhrzeit, Wetter in Erzählungen**: ***Tenía** diez años. **Eran** las tres. **Hacía** calor.*\n"
      "4. **Zustände und Gefühle**: ***Estaba** cansado. No **sabía** qué hacer.*\n\n"
      "Typische Signalwörter: **antes, de niño, en aquella época, siempre, todos los días, a menudo, normalmente**.\n\n"
      "Vergleich mit heute: *Antes **había** pocos turistas. Hoy en día **hay** muchos.*\n\n"
      "**soler** im imperfecto ist sehr häufig: ***Solíamos** cenar juntos.* – Wir aßen gewöhnlich zusammen.",
      [("Antes no había celulares.", "Früher gab es keine Handys."), ("Todos los veranos íbamos al lago.", "Jeden Sommer fuhren wir an den See."),
       ("Cuando tenía diez años, me encantaba el fútbol.", "Als ich zehn war, liebte ich Fußball."), ("Solíamos escribir cartas.", "Früher schrieben wir Briefe.")],
      [L("Antes ___ (yo, trabajar) en Hamburgo.", "trabajaba", "Gewohnheit früher → imperfecto.", de="Früher arbeitete ich in Hamburg."),
       L("Cuando ___ (yo, tener) ocho años, me mudé.", "tenía", "Alter in der Vergangenheit → imperfecto.", de="Als ich acht war, bin ich umgezogen."),
       L("Todos los días ___ (nosotros, caminar) a la escuela.", "caminábamos", "Wiederholung → imperfecto.", de="Jeden Tag liefen wir zur Schule."),
       L("La playa ___ (estar) vacía.", "estaba", "Beschreibung → imperfecto.", de="Der Strand war leer."),
       L("Mi padre ___ (soler) llegar tarde.", "solía", "soler → solía.", de="Mein Vater kam gewöhnlich spät."),
       A("»Früher gab es hier keine Hotels.«", ["Antes no había hoteles aquí.", "Antes no hubo hoteles aquí."], 0, "Beschreibung eines Zustands früher → había."),
       A("»Es war drei Uhr.«", ["Eran las tres.", "Fueron las tres."], 0, "Uhrzeit in Erzählungen → imperfecto."),
       U("Als Kind spielte ich jeden Tag Fußball.", ["De niño jugaba al fútbol todos los días.", "De niño jugaba fútbol todos los días.", "Cuando era niño, jugaba al fútbol todos los días."], "Gewohnheit → jugaba."),
       B("Früher wohnten wir auf dem Land.", ["Antes", "vivíamos", "en", "el", "campo."], "antes + imperfecto.")],
      typische_fehler=["*Cuando tuve diez años* – das Alter als Hintergrund steht im imperfecto: **Cuando tenía diez años**."]),

    G("g03", "imperfecto oder indefinido?", "Bühnenbild und Handlung.",
      "Die wichtigste Frage beim Erzählen. Ein Bild hilft: Das **imperfecto** baut die **Bühne** (was war, wie es war, was gerade lief). Das **indefinido** erzählt die **Handlung** (was dann passierte).\n\n"
      "| imperfecto | indefinido |\n|---|---|\n| Hintergrund, Beschreibung | einzelne Ereignisse |\n| was gerade lief | was dazwischenkam |\n| Gewohnheit | einmalige Handlung |\n| ohne Ende im Blick | abgeschlossen |\n\n"
      "Typischer Satz: ***Estaba** en la ducha cuando **sonó** el teléfono.* – Ich war unter der Dusche (Hintergrund), als das Telefon klingelte (Ereignis).\n\n"
      "*Mientras **dormíamos**, **empezó** la tormenta.* – Während wir schliefen, begann das Gewitter.\n\n"
      "Mit dem Wechsel ändert sich die Bedeutung:\n- *Conocía a Luis.* – Ich kannte Luis. / *Conocí a Luis.* – Ich lernte Luis kennen.\n- *Sabía la verdad.* – Ich wusste die Wahrheit. / *Supe la verdad.* – Ich erfuhr die Wahrheit.\n- *Tenía que ir.* – Ich musste gehen (ob ich ging, bleibt offen) / *Tuve que ir.* – Ich musste gehen (und ging).\n\n"
      "Faustregel: Kannst du fragen »Und was passierte dann?«, ist es *indefinido*.",
      [("Hacía sol cuando llegamos.", "Die Sonne schien, als wir ankamen."), ("Mientras cenábamos, se fue la luz.", "Während wir aßen, fiel der Strom aus."),
       ("Leía en la hamaca cuando empezó a llover.", "Ich las in der Hängematte, als es anfing zu regnen."), ("Conocí a mi mujer cuando vivía en Madrid.", "Ich habe meine Frau kennengelernt, als ich in Madrid wohnte.")],
      [L("___ (yo, estar) en la playa cuando me llamaste.", "Estaba", "Hintergrund → imperfecto.", de="Ich war am Strand, als du mich angerufen hast."),
       L("Estaba en la playa cuando me ___ (tú, llamar).", "llamaste", "Ereignis → indefinido.", de="Ich war am Strand, als du mich angerufen hast."),
       L("Mientras ___ (nosotros, cenar), empezó la tormenta.", "cenábamos", "mientras + laufende Handlung → imperfecto.", de="Während wir aßen, begann das Gewitter."),
       L("De repente ___ (sonar) el teléfono.", "sonó", "de repente → Ereignis → indefinido.", de="Plötzlich klingelte das Telefon."),
       L("La calle ___ (estar) oscura y no había nadie.", "estaba", "Beschreibung → imperfecto.", de="Die Straße war dunkel und niemand war da."),
       A("»Ich lernte Carmen 2020 kennen.«", ["Conocí a Carmen en 2020.", "Conocía a Carmen en 2020."], 0, "kennenlernen (Ereignis) → conocí."),
       A("»Ich kannte die Stadt schon.«", ["Ya conocí la ciudad.", "Ya conocía la ciudad."], 1, "kennen (Zustand) → conocía."),
       U("Es regnete, als wir ankamen.", ["Llovía cuando llegamos.", "Estaba lloviendo cuando llegamos."], "Hintergrund imperfecto, Ereignis indefinido."),
       B("Ich schlief, als das Telefon klingelte.", ["Dormía", "cuando", "sonó", "el", "teléfono."], "Hintergrund + Ereignis.")],
      typische_fehler=["*Cuando llegué, llovió* – das Wetter als Hintergrund: **Cuando llegué, llovía.**", "Alles ins *imperfecto* setzen: Die Geschichte bleibt dann stehen. Für das, was passiert, braucht es das *indefinido*."],
      denkfrage=("»Ich war unter der Dusche, als das Telefon klingelte.« Was ist Hintergrund?", ["unter der Dusche sein", "das Klingeln"], 0)),

    G("g04", "Vorvergangenheit: había llegado", "pretérito pluscuamperfecto – was vorher schon passiert war.",
      "Wenn in einer Erzählung etwas **noch früher** passiert war, nimmt man das *pluscuamperfecto*: **había** + Partizip.\n\n"
      "| | |\n|---|---|\n| yo **había** | salido |\n| tú **habías** | salido |\n| él / ella / usted **había** | salido |\n| nosotros **habíamos** | salido |\n| ellos / ustedes **habían** | salido |\n\n"
      "*Cuando llegué al aeropuerto, el avión **ya había salido**.* – Als ich am Flughafen ankam, war das Flugzeug schon gestartet.\n\n"
      "Es entspricht genau dem deutschen »hatte … gemacht / war … gegangen«. Partizipien wie in A2 (auch unregelmäßig: *había hecho, había visto, había dicho*).\n\n"
      "Typische Begleiter: **ya** (schon), **todavía no** (noch nicht), **nunca antes** (noch nie zuvor).\n\n"
      "*Nunca **había visto** un mar tan azul.* – Ich hatte noch nie so ein blaues Meer gesehen.",
      [("Cuando llegué, el avión ya había salido.", "Als ich ankam, war das Flugzeug schon weg."), ("No sabía que habías vuelto.", "Ich wusste nicht, dass du zurückgekommen warst."),
       ("Nunca había probado el mango verde.", "Ich hatte noch nie grüne Mango probiert."), ("Ya habíamos facturado las maletas.", "Wir hatten die Koffer schon aufgegeben.")],
      [L("Cuando llegamos, la película ya ___ empezado.", "había", "la película (3. Person) → había.", de="Als wir ankamen, hatte der Film schon angefangen."),
       L("Nunca ___ visto ballenas. (yo)", "había", "yo → había.", de="Ich hatte noch nie Wale gesehen."),
       L("Ya ___ comido cuando llamaste. (nosotros)", "habíamos", "nosotros → habíamos.", de="Wir hatten schon gegessen, als du angerufen hast."),
       L("Me dijo que había ___ (perder) su pasaporte.", "perdido", "Partizip: perdido.", de="Er sagte mir, dass er seinen Pass verloren hatte."),
       L("¿Ya habías ___ (hacer) la reserva?", "hecho", "hacer → hecho.", de="Hattest du die Reservierung schon gemacht?"),
       A("»Als ich ankam, war der Bus schon abgefahren.«", ["Cuando llegué, el autobús ya salió.", "Cuando llegué, el autobús ya había salido."], 1, "Noch früher → había salido."),
       U("Ich hatte das Ticket schon gekauft.", ["Ya había comprado el boleto.", "Ya había comprado el pasaje.", "Ya había comprado el billete."], "había + comprado."),
       B("Wir hatten noch nie so viel gelacht.", ["Nunca", "habíamos", "reído", "tanto."], "nunca + habíamos + Partizip.")],
      typische_fehler=["*había salió* – nach *había* immer das Partizip: **había salido**."]),

    G("g05", "Das Passiv: fue construido, se anunció", "Wer etwas tut, ist unwichtig.",
      "Im Spanischen gibt es zwei Wege, Passiv auszudrücken.\n\n"
      "**1. ser + Partizip** (wie »wurde gebaut«) – vor allem in Nachrichten, Schildern, Geschichtstexten:\n"
      "- *El puente **fue construido** en 1990.* – Die Brücke wurde 1990 gebaut.\n- *La catedral **fue construida** en el siglo XVI.* – angepasst an *catedral*.\n"
      "- Wer es getan hat, steht mit **por**: *… construido **por** una empresa alemana.*\n\n"
      "**2. se + Verb** (das häufigere, alltägliche Passiv):\n- ***Se anunció** el cierre de la carretera.* – Die Sperrung wurde bekanntgegeben.\n- ***Se venden** casas.* – Häuser werden verkauft.\n"
      "- Das Verb richtet sich nach der Sache: *se vend**e** una casa / se vend**en** casas*.\n\n"
      "Im Gespräch sagt man meist einfach die 3. Person Mehrzahl ohne Subjekt: ***Cancelaron** el vuelo.* – Der Flug wurde gestrichen (wörtlich: Sie strichen den Flug).",
      [("La ciudad fue fundada en 1496.", "Die Stadt wurde 1496 gegründet."), ("Se construyó un nuevo hospital.", "Ein neues Krankenhaus wurde gebaut."),
       ("Las casas fueron destruidas por el huracán.", "Die Häuser wurden vom Hurrikan zerstört."), ("Cancelaron todos los vuelos.", "Alle Flüge wurden gestrichen.")],
      [L("El puente fue ___ (construir) en 1990.", "construido", "Partizip, puente männlich.", de="Die Brücke wurde 1990 gebaut."),
       L("La iglesia fue ___ (destruir) por un terremoto.", "destruida", "iglesia weiblich → destruida.", de="Die Kirche wurde von einem Erdbeben zerstört."),
       L("Las elecciones ___ ganadas por la oposición. (ser, Vergangenheit)", "fueron", "Mehrzahl → fueron.", de="Die Wahlen wurden von der Opposition gewonnen."),
       L("Se ___ (vender) frutas en el mercado.", "venden", "frutas Mehrzahl → venden.", de="Auf dem Markt wird Obst verkauft."),
       A("»Das Museum wurde von einem Architekten entworfen.«", ["El museo fue diseñado por un arquitecto.", "El museo fue diseñado para un arquitecto."], 0, "Urheber → por."),
       A("Was klingt im Alltag natürlicher? »Der Flug wurde gestrichen.«", ["El vuelo fue cancelado.", "Cancelaron el vuelo."], 1, "Im Gespräch: 3. Person Mehrzahl."),
       U("Die Straße wurde letztes Jahr gebaut.", ["La calle fue construida el año pasado.", "La calle se construyó el año pasado.", "Construyeron la calle el año pasado."], "ser + Partizip oder se."),
       B("Hier wird Spanisch gesprochen.", ["Aquí", "se", "habla", "español."], "se-Passiv.")],
      typische_fehler=["*fue construida* bei männlichem Subjekt – das Partizip passt sich an: *el puente fue construid**o***.", "*Se venden una casa* – Einzahl: **se vende una casa**."]),

    G("g06", "Wie lange schon? desde, hace, llevar", "Seit drei Monaten, seit März.",
      "Im Deutschen reicht »seit«. Das Spanische unterscheidet:\n\n"
      "- **desde** + Zeitpunkt: *Vivo aquí **desde** marzo / **desde** 2020.*\n- **desde hace** + Zeitraum: *Vivo aquí **desde hace** tres meses.*\n"
      "- **hace** + Zeitraum + **que**: ***Hace** tres meses **que** vivo aquí.*\n- **llevar** + Zeitraum (+ Gerundio): ***Llevo** tres meses aquí. **Llevo** un año estudiando español.*\n\n"
      "Wichtig: Wie im Deutschen steht das Verb im **Präsens**, wenn es noch andauert: *Vivo aquí desde hace un año* = Ich wohne seit einem Jahr hier.\n\n"
      "Fragen: ***¿Desde cuándo** vives aquí?* – Seit wann? ***¿Cuánto tiempo llevas** aquí?* – Wie lange bist du schon hier?\n\n"
      "Nicht verwechseln: *Llegué **hace** tres meses* (vor drei Monaten, abgeschlossen) – *Estoy aquí **desde hace** tres meses* (seit drei Monaten, dauert an).",
      [("Estudio español desde hace un año.", "Ich lerne seit einem Jahr Spanisch."), ("Hace dos semanas que estoy en la isla.", "Ich bin seit zwei Wochen auf der Insel."),
       ("Llevo media hora esperando.", "Ich warte seit einer halben Stunde."), ("¿Desde cuándo trabajas aquí?", "Seit wann arbeitest du hier?")],
      [L("Vivo aquí ___ marzo.", "desde", "Zeitpunkt → desde.", de="Ich wohne seit März hier."),
       L("Vivo aquí desde ___ tres meses.", "hace", "Zeitraum → desde hace.", de="Ich wohne seit drei Monaten hier."),
       L("___ dos años que nos conocemos.", "Hace", "hace … que.", de="Wir kennen uns seit zwei Jahren."),
       L("___ (yo, llevar) una hora esperando.", "Llevo", "llevar + Zeit + Gerundio.", de="Ich warte seit einer Stunde."),
       L("¿Cuánto tiempo ___ (tú, llevar) en el país?", "llevas", "llevar, tú → llevas.", de="Wie lange bist du schon im Land?"),
       A("»Ich lerne seit einem Jahr Spanisch.«", ["Estudio español desde hace un año.", "Estudié español desde hace un año.", "Estudio español hace un año."], 0, "Dauert an → Präsens + desde hace."),
       A("»Ich bin vor drei Tagen angekommen.«", ["Llegué hace tres días.", "Llego desde hace tres días."], 0, "Abgeschlossen → indefinido + hace."),
       U("Seit wann wohnst du hier?", ["¿Desde cuándo vives aquí?"], "¿Desde cuándo …?"),
       B("Ich arbeite seit zehn Jahren in dieser Firma.", ["Llevo", "diez", "años", "trabajando", "en", "esta", "empresa."], "llevar + Zeitraum + Gerundio.")],
      typische_fehler=["*Vivo aquí desde tres meses* – bei Zeiträumen: **desde hace** tres meses.", "*He vivido aquí desde hace un año* ist in Lateinamerika unüblich. Einfacher: **Vivo aquí desde hace un año.**"]),

    G("g07", "Der Subjuntivo: regelmäßige Formen", "Die Möglichkeitsform – erst die Formen.",
      "Der **subjuntivo** ist eine eigene Verbform für Wünsche, Gefühle, Zweifel und Aufforderungen. Das Deutsche hat dafür kaum eine Entsprechung, darum lernst du ihn in Schritten: zuerst die Formen.\n\n"
      "Bildung: Nimm die **yo-Form im Präsens**, streiche das **-o**, und tausche den Vokal:\n- **-ar → e**: *hablo → habl**e***\n- **-er / -ir → a**: *como → com**a**, vivo → viv**a***\n\n"
      "| | hablar | comer | vivir |\n|---|---|---|---|\n| yo | habl**e** | com**a** | viv**a** |\n| tú | habl**es** | com**as** | viv**as** |\n"
      "| él / ella / usted | habl**e** | com**a** | viv**a** |\n| nosotros | habl**emos** | com**amos** | viv**amos** |\n| ellos / ustedes | habl**en** | com**an** | viv**an** |\n\n"
      "Du kennst das schon: Die usted-Befehle aus A1 sind Subjuntivo-Formen: *¡Llame!, ¡Espere!, ¡Siga!*\n\n"
      "Weil von der yo-Form ausgegangen wird, wandern Unregelmäßigkeiten mit: *tengo → tenga, hago → haga, digo → diga, salgo → salga, conozco → conozca*.\n\n"
      "Rechtschreibung: *llegar → lle**gu**e, buscar → bus**qu**e, empezar → empie**c**e*.",
      [("Espero que te guste.", "Ich hoffe, es gefällt dir."), ("Quiero que hables más despacio.", "Ich möchte, dass du langsamer sprichst."),
       ("Es importante que comas bien.", "Es ist wichtig, dass du gut isst."), ("Ojalá llegue a tiempo.", "Hoffentlich kommt er pünktlich.")],
      [L("Espero que ___ (tú, descansar).", "descanses", "-ar → -es.", de="Ich hoffe, du ruhst dich aus."),
       L("Quiero que ___ (ustedes, comer) algo.", "coman", "-er → -an.", de="Ich möchte, dass ihr etwas esst."),
       L("Es mejor que ___ (nosotros, salir) temprano.", "salgamos", "salgo → salga → salgamos.", de="Es ist besser, wenn wir früh losfahren."),
       L("Ojalá ___ (él, tener) tiempo.", "tenga", "tengo → tenga.", de="Hoffentlich hat er Zeit."),
       L("Espero que ___ (tú, llegar) bien.", "llegues", "llegar → llegues (mit u).", de="Ich hoffe, du kommst gut an."),
       A("Subjuntivo von »conocer« (yo)?", ["conozca", "conoca", "conozco"], 0, "conozco → conozca."),
       A("Welche Form ist Subjuntivo?", ["hablas", "hables"], 1, "-ar-Verb mit e: hables."),
       U("Ich hoffe, dass du Zeit hast.", ["Espero que tengas tiempo."], "tengo → tenga → tengas."),
       B("Ich möchte, dass du mich anrufst.", ["Quiero", "que", "me", "llames."], "querer que + Subjuntivo.")],
      typische_fehler=["*Espero que tienes tiempo* – nach *esperar que* steht der Subjuntivo: **tengas**.", "*haca* statt **haga** – die Unregelmäßigkeit der yo-Form bleibt: *hago → haga*."],
      denkfrage=("»¡Llame a un médico!« kennst du aus A1. Was meinst du: Welcher Vokal steht im Subjuntivo von »hablar«?", ["habla (a)", "hable (e)"], 1)),

    G("g08", "Der Subjuntivo: unregelmäßige Formen", "sea, vaya, esté, haya, sepa, dé.",
      "Sechs häufige Verben bilden den Subjuntivo nicht von der yo-Form. Lerne sie als Gruppe:\n\n"
      "| ser | ir | estar | haber | saber | dar |\n|---|---|---|---|---|---|\n| **sea** | **vaya** | **esté** | **haya** | **sepa** | **dé** |\n| seas | vayas | estés | hayas | sepas | des |\n| sea | vaya | esté | haya | sepa | dé |\n| seamos | vayamos | estemos | hayamos | sepamos | demos |\n| sean | vayan | estén | hayan | sepan | den |\n\n"
      "Eselsbrücke: **D-I-S-H-E-S** – *dar, ir, saber, haber, estar, ser*.\n\n"
      "**Stammwechsel** bleibt wie im Präsens: *quiera, pueda, piense, vuelva*. Bei -ir-Verben ändert sich zusätzlich *nosotros*: *dormir → durmamos, pedir → pidamos, sentir → sintamos*.\n\n"
      "*haya* kommt von *hay*: *Ojalá **haya** sitio.* – Hoffentlich ist Platz.",
      [("Ojalá sea verdad.", "Hoffentlich stimmt das."), ("Espero que estés bien.", "Ich hoffe, es geht dir gut."),
       ("Quiero que vayas al médico.", "Ich möchte, dass du zum Arzt gehst."), ("No creo que haya problema.", "Ich glaube nicht, dass es ein Problem gibt.")],
      [L("Ojalá ___ (ser) verdad.", "sea", "ser → sea.", de="Hoffentlich stimmt das."),
       L("Espero que ___ (tú, estar) bien.", "estés", "estar → estés.", de="Ich hoffe, es geht dir gut."),
       L("Quiero que ___ (tú, ir) al médico.", "vayas", "ir → vayas.", de="Ich möchte, dass du zum Arzt gehst."),
       L("Ojalá ___ (haber) habitaciones libres.", "haya", "hay → haya.", de="Hoffentlich gibt es freie Zimmer."),
       L("Es importante que ___ (ellos, saber) la verdad.", "sepan", "saber → sepan.", de="Es ist wichtig, dass sie die Wahrheit kennen."),
       L("Espero que ___ (nosotros, poder) ir.", "podamos", "nosotros: kein Stammwechsel bei -er.", de="Ich hoffe, wir können hingehen."),
       A("Subjuntivo von »dar« (er/sie)?", ["de", "dé"], 1, "dé mit Akzent, zur Unterscheidung von de (von)."),
       U("Hoffentlich ist er zu Hause.", ["Ojalá esté en casa."], "estar → esté."),
       B("Ich möchte, dass wir zusammen hingehen.", ["Quiero", "que", "vayamos", "juntos."], "ir → vayamos.")],
      typische_fehler=["*Ojalá es verdad* – nach *ojalá* immer Subjuntivo: **sea**.", "*que vamos* statt **que vayamos**."]),

    G("g09", "Wünschen und wollen: quiero que, ojalá", "Wenn jemand anders etwas tun soll.",
      "Die erste große Regel für den Subjuntivo: **Wunsch + que + andere Person**.\n\n"
      "- *Quiero **ir**.* – Ich will gehen. (gleiche Person → Infinitiv)\n- *Quiero **que vayas**.* – Ich will, dass du gehst. (andere Person → que + Subjuntivo)\n\n"
      "So funktionieren: **querer que, preferir que, esperar que, necesitar que, pedir que, recomendar que, sugerir que, permitir que, prohibir que, insistir en que**.\n\n"
      "- *Te **pido que** me **ayudes**.* – Ich bitte dich, mir zu helfen.\n- *Te **recomiendo que pruebes** el sancocho.* – Ich empfehle dir, den Sancocho zu probieren.\n\n"
      "**ojalá** (hoffentlich) steht immer mit Subjuntivo: ***Ojalá** haga sol mañana.*\n\n"
      "Feste Wünsche mit *que* am Satzanfang: ***¡Que** te mejores!* (Gute Besserung) ***¡Que** tengas buen viaje!* (Gute Reise) ***¡Que** disfrutes!* (Viel Spaß) – das hast du in A2 schon als Wendung gelernt.",
      [("Quiero que vengas a mi boda.", "Ich möchte, dass du zu meiner Hochzeit kommst."), ("Te recomiendo que reserves con tiempo.", "Ich empfehle dir, rechtzeitig zu buchen."),
       ("Ojalá no llueva.", "Hoffentlich regnet es nicht."), ("¡Que tengas un buen día!", "Hab einen schönen Tag!")],
      [L("Quiero que ___ (tú, venir) a la fiesta.", "vengas", "andere Person → Subjuntivo.", de="Ich möchte, dass du zur Feier kommst."),
       L("Quiero ___ (ir) a la fiesta.", "ir", "gleiche Person → Infinitiv.", de="Ich möchte zur Feier gehen."),
       L("Te pido que me ___ (llamar) mañana.", "llames", "pedir que + Subjuntivo.", de="Ich bitte dich, mich morgen anzurufen."),
       L("Ojalá ___ (hacer) buen tiempo.", "haga", "hago → haga.", de="Hoffentlich ist das Wetter gut."),
       L("¡Que te ___ (mejorar)!", "mejores", "Wunsch mit que.", de="Gute Besserung!"),
       A("»Ich möchte, dass ihr bleibt.«", ["Quiero que se quedan.", "Quiero que se queden."], 1, "querer que + Subjuntivo."),
       A("»Ich möchte bleiben.«", ["Quiero quedarme.", "Quiero que me quede."], 0, "Gleiche Person → Infinitiv."),
       U("Ich empfehle dir, das Museum zu besuchen.", ["Te recomiendo que visites el museo.", "Te recomiendo visitar el museo."], "recomendar que + Subjuntivo (oder Infinitiv)."),
       B("Hoffentlich sehen wir uns bald.", ["Ojalá", "nos", "veamos", "pronto."], "ver → veamos.")],
      typische_fehler=["*Quiero que voy* – bei derselben Person der Infinitiv: **Quiero ir**.", "*Ojalá que llueve* – **llueva**."]),

    G("g10", "Gefühle: me alegra que, siento que", "Freude, Ärger, Bedauern über das, was andere tun.",
      "Zweite große Regel: **Gefühl + que** → Subjuntivo, auch wenn das Gefühl ganz real ist.\n\n"
      "- ***Me alegro de que estés** aquí.* – Ich freue mich, dass du hier bist.\n- ***Siento que** no **puedas** venir.* – Schade, dass du nicht kommen kannst.\n"
      "- ***Me molesta que** **hagan** tanto ruido.* – Es stört mich, dass sie so laut sind.\n- ***Tengo miedo de que** **llueva**.* – Ich fürchte, dass es regnet.\n"
      "- ***Me sorprende que** no **haya** nadie.* – Es überrascht mich, dass niemand da ist.\n- ***Me da pena que** te **vayas**.* – Es tut mir leid, dass du gehst.\n\n"
      "Bei *gustar, encantar, molestar* wie in A2: *Me encanta que me **llames**.*\n\n"
      "Wieder gilt: gleiche Person → Infinitiv: *Me alegro de **estar** aquí.* – Ich freue mich, hier zu sein.",
      [("Me alegro de que te guste el regalo.", "Ich freue mich, dass dir das Geschenk gefällt."), ("Siento que estés enfermo.", "Es tut mir leid, dass du krank bist."),
       ("Me molesta que siempre llegue tarde.", "Es stört mich, dass er immer zu spät kommt."), ("Me alegro de verte.", "Schön, dich zu sehen.")],
      [L("Me alegro de que ___ (tú, estar) aquí.", "estés", "Gefühl + que → Subjuntivo.", de="Ich freue mich, dass du hier bist."),
       L("Siento que no ___ (tú, poder) venir.", "puedas", "poder → puedas.", de="Schade, dass du nicht kommen kannst."),
       L("Me molesta que ___ (ellos, fumar) aquí.", "fumen", "-ar → -en.", de="Es stört mich, dass sie hier rauchen."),
       L("Tengo miedo de que ___ (perder, nosotros) el vuelo.", "perdamos", "perder → perdamos.", de="Ich habe Angst, dass wir den Flug verpassen."),
       L("Me alegro de ___ (ver) a mis amigos.", "ver", "gleiche Person → Infinitiv.", de="Ich freue mich, meine Freunde zu sehen."),
       A("»Mich überrascht, dass es so billig ist.«", ["Me sorprende que es tan barato.", "Me sorprende que sea tan barato."], 1, "Gefühl → Subjuntivo."),
       U("Es tut mir leid, dass du gehst.", ["Siento que te vayas.", "Me da pena que te vayas."], "irse → te vayas."),
       B("Ich freue mich, dass es dir gut geht.", ["Me", "alegro", "de", "que", "estés", "bien."], "alegrarse de que + Subjuntivo.")],
      typische_fehler=["*Me alegro que estás bien* – Subjuntivo nach Gefühlen: **estés**. Das *de* nach *alegrarse* lassen viele weg, korrekt ist *me alegro de que*."]),

    G("g11", "Werden: ponerse, volverse, hacerse, quedarse", "Vier Verben für das deutsche »werden«.",
      "»Werden« (rot werden, ruhig werden, Arzt werden) hat im Spanischen kein einzelnes Verb. Es kommt darauf an, **welche Art** Veränderung gemeint ist:\n\n"
      "| Verb | Art der Veränderung | Beispiel |\n|---|---|---|\n"
      "| **ponerse** | kurz, Stimmung, Aussehen | *Se puso rojo.* – Er wurde rot. *Me pongo nervioso.* |\n"
      "| **volverse** | tiefgreifend, Charakter | *Se volvió muy serio.* – Er wurde sehr ernst. |\n"
      "| **hacerse** | durch eigenen Einsatz, Beruf, Religion | *Se hizo médico.* – Er wurde Arzt. *Se hizo rico.* |\n"
      "| **quedarse** | als Folge, oft ein Verlust | *Se quedó sordo.* – Er wurde taub. *Me quedé sin dinero.* |\n\n"
      "Für Berufe auch einfach: ***Quiero ser** médico.* – Ich will Arzt werden.\n\n"
      "Für »älter werden«: ***envejecer*** oder *hacerse mayor*. Für »dunkel werden«: ***oscurecer*** / *se hace de noche*.",
      [("Me pongo nervioso antes de un examen.", "Vor einer Prüfung werde ich nervös."), ("Se puso muy contenta con la noticia.", "Sie hat sich sehr über die Nachricht gefreut."),
       ("Mi primo se hizo abogado.", "Mein Cousin ist Anwalt geworden."), ("Nos quedamos sin gasolina.", "Uns ist das Benzin ausgegangen.")],
      [L("Cuando habla en público, se ___ nervioso. (ponerse)", "pone", "kurz, Stimmung → ponerse.", de="Wenn er vor Leuten spricht, wird er nervös."),
       L("Con los años se ___ muy tranquila. (volverse, Vergangenheit)", "volvió", "Charakter → volverse.", de="Mit den Jahren wurde sie sehr ruhig."),
       L("Mi hermano se ___ ingeniero. (hacerse, Vergangenheit)", "hizo", "Beruf durch Einsatz → hacerse.", de="Mein Bruder ist Ingenieur geworden."),
       L("Nos ___ sin batería. (quedarse, Vergangenheit)", "quedamos", "Folge, Verlust → quedarse.", de="Uns ist der Akku ausgegangen."),
       A("»Sie wurde blass.«", ["Se puso pálida.", "Se hizo pálida."], 0, "kurz, Aussehen → ponerse."),
       A("»Er wurde reich.«", ["Se hizo rico.", "Se puso rico."], 0, "durch Einsatz → hacerse."),
       U("Ich werde nervös.", ["Me pongo nervioso.", "Me pongo nerviosa."], "ponerse nervioso."),
       B("Er ist arbeitslos geworden.", ["Se", "quedó", "sin", "trabajo."], "quedarse sin.")],
      typische_fehler=["*Se hizo rojo* – Farbe im Gesicht ist kurz: **Se puso rojo**.", "*Voy a hacerme médico* ist möglich, natürlicher: **Voy a ser médico**."],
      denkfrage=("Jemand wird vor Scham rot. Was meinst du: Ist das eine kurze oder eine dauerhafte Veränderung?", ["kurz (ponerse)", "dauerhaft (volverse)"], 0)),

    G("g12", "Verben mit fester Präposition", "pensar en, soñar con, depender de.",
      "Viele Verben haben eine feste Präposition, die man mitlernen muss. Oft ist sie anders als im Deutschen:\n\n"
      "| Spanisch | Deutsch |\n|---|---|\n| pensar **en** | denken **an** |\n| soñar **con** | träumen **von** |\n| enamorarse **de** | sich verlieben **in** |\n"
      "| depender **de** | abhängen **von** |\n| acordarse **de** | sich erinnern **an** |\n| olvidarse **de** | vergessen |\n| confiar **en** | vertrauen (+ Dativ) |\n"
      "| casarse **con** | heiraten (+ Akkusativ) |\n| quejarse **de** | sich beschweren **über** |\n| tardar **en** | brauchen (Zeit) für |\n| ayudar **a** + Inf. | helfen zu |\n| aprender **a** + Inf. | lernen zu |\n\n"
      "Steht ein Nebensatz dahinter, bleibt die Präposition: *Me acuerdo **de que** …*, *Insiste **en que** …*\n\n"
      "Bei Personen nach *de/en/con* stehen die betonten Pronomen: *Pienso en **ti**. Confío en **él**.* Besonders: **conmigo** (mit mir), **contigo** (mit dir).",
      [("Pienso mucho en ti.", "Ich denke oft an dich."), ("Me enamoré de la isla.", "Ich habe mich in die Insel verliebt."),
       ("Todo depende del tiempo.", "Alles hängt vom Wetter ab."), ("¿Te acuerdas de mí?", "Erinnerst du dich an mich?")],
      [L("Pienso ___ mi familia.", "en", "pensar en.", de="Ich denke an meine Familie."),
       L("Sueño ___ un viaje a Perú.", "con", "soñar con.", de="Ich träume von einer Reise nach Peru."),
       L("Depende ___ precio.", "del", "depender de + el = del.", de="Es hängt vom Preis ab."),
       L("Se casó ___ una colombiana.", "con", "casarse con.", de="Er hat eine Kolumbianerin geheiratet."),
       L("No me acuerdo ___ su nombre.", "de", "acordarse de.", de="Ich erinnere mich nicht an seinen Namen."),
       A("»Vertrau mir.«", ["Confía en mí.", "Confía a mí.", "Confía me."], 0, "confiar en + mí."),
       A("»Kommst du mit mir?«", ["¿Vienes con mí?", "¿Vienes conmigo?"], 1, "con + mí = conmigo."),
       U("Ich habe mich in Santo Domingo verliebt.", ["Me enamoré de Santo Domingo."], "enamorarse de."),
       B("Ich habe vergessen, die Schlüssel mitzunehmen.", ["Me", "olvidé", "de", "llevar", "las", "llaves."], "olvidarse de + Infinitiv.")],
      typische_fehler=["*pensar a* (wie englisch »think of«) – richtig: **pensar en**.", "*enamorarse en* – richtig: **enamorarse de**."]),

    G("g13", "Der Konditional: würde, könnte, hätte gern", "Höflich bitten und vorsichtig sagen.",
      "Der **condicional** entspricht dem deutschen »würde«. Bildung wie das Futur: **Infinitiv + Endung**, und die Endungen sind die des imperfecto von -er-Verben:\n\n"
      "| | hablar |\n|---|---|\n| yo | hablar**ía** |\n| tú | hablar**ías** |\n| él / ella / usted | hablar**ía** |\n| nosotros | hablar**íamos** |\n| ellos / ustedes | hablar**ían** |\n\n"
      "Dieselben verkürzten Stämme wie im Futur: **tendr**ía, **har**ía, **podr**ía, **dir**ía, **saldr**ía, **vendr**ía, **pondr**ía, **sabr**ía, **querr**ía, **habr**ía.\n\n"
      "Höflich bitten:\n- ***¿Podría** cambiarme la habitación?* – Könnten Sie …?\n- ***Me gustaría** reservar una mesa.* – Ich würde gern …\n- ***¿Le importaría** cerrar la ventana?* – Würde es Ihnen etwas ausmachen …?\n- ***¿Sería** posible …?* – Wäre es möglich …?\n\n"
      "Auch für Wünsche: ***Me encantaría** vivir aquí.* – Ich würde sehr gern hier leben.",
      [("¿Podría hablar más despacio?", "Könnten Sie langsamer sprechen?"), ("Me gustaría una habitación con vista al mar.", "Ich hätte gern ein Zimmer mit Meerblick."),
       ("¿Sería posible salir más tarde?", "Wäre es möglich, später auszuchecken?"), ("Yo en tu lugar no lo haría.", "An deiner Stelle würde ich das nicht tun.")],
      [L("¿___ (usted, poder) ayudarme?", "Podría", "poder → podr- + ía.", de="Könnten Sie mir helfen?"),
       L("Me ___ (gustar) cambiar la reserva.", "gustaría", "gustar → gustaría.", de="Ich würde gern die Reservierung ändern."),
       L("¿___ (ser) posible pagar con tarjeta?", "Sería", "ser → sería.", de="Wäre es möglich, mit Karte zu zahlen?"),
       L("Yo no ___ (decir) nada.", "diría", "decir → dir- + ía.", de="Ich würde nichts sagen."),
       L("Nosotros ___ (tener) más tiempo en julio.", "tendríamos", "tener → tendr- + íamos.", de="Im Juli hätten wir mehr Zeit."),
       A("Was ist höflicher?", ["Quiero otra almohada.", "¿Me podría traer otra almohada?"], 1, "Konditional + Frage = sehr höflich."),
       U("Würde es Ihnen etwas ausmachen, das Fenster zu schließen?", ["¿Le importaría cerrar la ventana?"], "¿Le importaría + Infinitiv?"),
       B("Ich würde gern einen Tisch für zwei reservieren.", ["Me", "gustaría", "reservar", "una", "mesa", "para", "dos."], "Me gustaría + Infinitiv.")],
      typische_fehler=["*podería, tenería* – dieselben Kurzstämme wie im Futur: **podría, tendría**.", "Akzent vergessen: *podria* – richtig **podría**."],
      denkfrage=("Du kennst »hablaré« (ich werde sprechen). Was meinst du, heißt »hablaría«?", ["ich würde sprechen", "ich sprach"], 0)),

    G("g14", "Rat geben: deberías, yo que tú", "Freundlich sagen, was jemand tun sollte.",
      "Für Ratschläge gibt es mehrere Wege, von direkt bis sehr vorsichtig:\n\n"
      "- ***Deberías** + Infinitiv* – Du solltest …: *Deberías descansar.*\n- ***Tendrías que** + Infinitiv* – Du müsstest …\n- ***Yo que tú,** + Konditional* – An deiner Stelle …: *Yo que tú, iría al médico.*\n"
      "- ***Yo en tu lugar** …* – dasselbe, etwas förmlicher\n- ***Te aconsejo / recomiendo que** + Subjuntivo*: *Te aconsejo que lleves agua.*\n- ***Es mejor que** + Subjuntivo*: *Es mejor que no vayas solo.*\n- ***¿Por qué no** + Präsens?* – Warum nicht …?: *¿Por qué no pruebas el yoga?*\n\n"
      "**deber** (müssen, sollen) im Präsens klingt streng: *Debes descansar* – Du musst dich ausruhen. Im Konditional *deberías* klingt es wie ein freundlicher Rat.\n\n"
      "Rat annehmen: ***Tienes razón. Buena idea. Lo voy a pensar.***",
      [("Deberías llevar protector solar.", "Du solltest Sonnencreme mitnehmen."), ("Yo que tú, no nadaría aquí.", "An deiner Stelle würde ich hier nicht schwimmen."),
       ("Te aconsejo que cambies dinero en el banco.", "Ich rate dir, in der Bank Geld zu wechseln."), ("¿Por qué no alquilas un carro?", "Warum mietest du kein Auto?")],
      [L("___ (tú, deber) dormir más.", "Deberías", "deber → deberías.", de="Du solltest mehr schlafen."),
       L("Yo que tú, ___ (ir) en autobús.", "iría", "Konditional: ir → iría.", de="An deiner Stelle würde ich mit dem Bus fahren."),
       L("Te aconsejo que ___ (tú, contratar) un seguro.", "contrates", "aconsejar que + Subjuntivo.", de="Ich rate dir, eine Versicherung abzuschließen."),
       L("Es mejor que no ___ (tú, salir) de noche.", "salgas", "es mejor que + Subjuntivo.", de="Geh nachts besser nicht raus."),
       A("Was klingt freundlicher?", ["Debes descansar.", "Deberías descansar."], 1, "Konditional = sanfter Rat."),
       A("»An deiner Stelle würde ich das Zimmer wechseln.«", ["Yo que tú, cambiaría de habitación.", "Yo que tú, cambio de habitación."], 0, "yo que tú + Konditional."),
       U("Du solltest mehr Wasser trinken.", ["Deberías beber más agua.", "Deberías tomar más agua."], "deberías + Infinitiv."),
       B("Warum fragst du nicht an der Rezeption?", ["¿Por", "qué", "no", "preguntas", "en", "la", "recepción?"], "¿Por qué no + Präsens?")],
      typische_fehler=["*Te aconsejo que llevas* – nach Rat mit *que* steht der Subjuntivo: **lleves**."]),

    G("g15", "Nicht tun! Verneinter Imperativ und usted-Formen", "No fumes. No se preocupe. Pasen, por favor.",
      "Den verneinten Befehl bildet man mit dem **Subjuntivo** – für alle Personen:\n\n"
      "| | bejaht | verneint |\n|---|---|---|\n| tú | habla, come | **no hables, no comas** |\n| usted | **hable, coma** | **no hable, no coma** |\n| ustedes | **hablen, coman** | **no hablen, no coman** |\n\n"
      "Die *usted*- und *ustedes*-Formen sind immer Subjuntivo, bejaht wie verneint. In Lateinamerika ist **ustedes** auch die Form für »ihr«.\n\n"
      "Unregelmäßige tú-Formen (A2) gelten nur bejaht: *ven → **no vengas**, haz → **no hagas**, pon → **no pongas**, ve → **no vayas**, di → **no digas***.\n\n"
      "Typische Schilder und Sätze: ***No fume.*** *(Nicht rauchen.)* ***No estacione.*** *(Nicht parken.)* ***No te preocupes.*** *(Mach dir keine Sorgen.)* ***Pasen, por favor.*** *(Kommen Sie bitte herein.)*",
      [("No manejes tan rápido.", "Fahr nicht so schnell."), ("No se preocupe, todo está bien.", "Keine Sorge, alles ist gut."),
       ("Pasen y siéntense, por favor.", "Kommen Sie herein und setzen Sie sich bitte."), ("No olviden el pasaporte.", "Vergessen Sie den Pass nicht.")],
      [L("No ___ (tú, manejar) tan rápido.", "manejes", "verneint tú → Subjuntivo.", de="Fahr nicht so schnell."),
       L("No ___ (usted, estacionar) aquí.", "estacione", "usted → Subjuntivo.", de="Parken Sie hier nicht."),
       L("No ___ (tú, hacer) ruido.", "hagas", "hacer → hagas.", de="Mach keinen Lärm."),
       L("___ (ustedes, pasar), por favor.", "Pasen", "ustedes → Subjuntivo.", de="Kommen Sie bitte herein."),
       L("No ___ (tú, ir) solo.", "vayas", "ir → vayas.", de="Geh nicht allein."),
       A("»Iss das nicht!«", ["¡No come eso!", "¡No comas eso!"], 1, "Verneint → Subjuntivo."),
       A("»Kommen Sie morgen wieder.« (usted)", ["Vuelva mañana.", "Vuelve mañana."], 0, "usted → vuelva."),
       U("Mach dir keine Sorgen.", ["No te preocupes."], "preocuparse, verneint tú → no te preocupes."),
       B("Vergessen Sie die Schlüssel nicht. (ustedes)", ["No", "olviden", "las", "llaves."], "ustedes verneint → olviden.")],
      typische_fehler=["*¡No ven!* – verneint gibt es die Kurzform nicht: **¡No vengas!**", "*No fuma* auf einem Schild – richtig: **No fume.**"]),
]
