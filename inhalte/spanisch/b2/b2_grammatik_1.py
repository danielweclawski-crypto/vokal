# B2 Grammatik, Themen 1 bis 15 (Kapitel 1 bis 5).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g01", "Subjuntivo der Vergangenheit I: haya hecho", "pretérito perfecto de subjuntivo – Gefühle und Zweifel über Vergangenes.",
      "Du kennst das *perfecto* (*he hecho*) und den *Subjuntivo* (*haga*). Zusammen ergeben sie das **perfecto de subjuntivo**: **haya** + Partizip.\n\n"
      "| | haber (Subj.) + Partizip |\n|---|---|\n| yo | **haya** llegado |\n| tú | **hayas** llegado |\n| él / ella / usted | **haya** llegado |\n| nosotros | **hayamos** llegado |\n| ellos / ustedes | **hayan** llegado |\n\n"
      "Du brauchst es dort, wo der Subjuntivo nötig ist (Gefühl, Zweifel, Wunsch), es aber um etwas **gerade Geschehenes oder bis jetzt** geht:\n\n"
      "- *Me alegra que **hayas venido**.* – Es freut mich, dass du gekommen bist.\n"
      "- *No creo que **haya llegado** todavía.* – Ich glaube nicht, dass er schon angekommen ist.\n"
      "- *Ojalá **hayan encontrado** la casa.* – Hoffentlich haben sie das Haus gefunden.\n\n"
      "Vergleich: *Me alegra que **vengas**.* (dass du kommst – jetzt oder später) / *Me alegra que **hayas venido**.* (dass du gekommen bist).\n\n"
      "Auch in der Zukunft: *Cuando **hayas terminado**, avísame.* – Wenn du fertig bist (fertig sein wirst), sag Bescheid.",
      [("Me alegra que hayas superado el examen.", "Es freut mich, dass du die Prüfung bestanden hast."), ("Dudo que lo haya hecho a propósito.", "Ich bezweifle, dass er es absichtlich getan hat."),
       ("Es posible que se hayan perdido.", "Vielleicht haben sie sich verlaufen."), ("Cuando hayas terminado, llámame.", "Wenn du fertig bist, ruf mich an.")],
      [L("Me alegra que ___ (tú, venir).", "hayas venido", "Gefühl über Geschehenes → haya + Partizip.", de="Es freut mich, dass du gekommen bist."),
       L("No creo que Luis ___ (llegar) todavía.", "haya llegado", "Zweifel → Subjuntivo.", de="Ich glaube nicht, dass Luis schon angekommen ist."),
       L("Ojalá ___ (ellos, encontrar) el hotel.", "hayan encontrado", "ojalá + Vergangenes.", de="Hoffentlich haben sie das Hotel gefunden."),
       L("Siento que ___ (tú, tener) problemas.", "hayas tenido", "Bedauern über Geschehenes.", de="Es tut mir leid, dass du Probleme hattest."),
       L("Es posible que ___ (nosotros, equivocarse).", "nos hayamos equivocado", "Reflexivpronomen vor haya.", de="Es ist möglich, dass wir uns geirrt haben."),
       L("Cuando ___ (tú, terminar), avísame.", "hayas terminado", "Zukunft, aber vorher abgeschlossen.", de="Wenn du fertig bist, sag mir Bescheid."),
       A("»Ich glaube, dass er schon gegangen ist.«", ["Creo que ya se ha ido.", "Creo que ya se haya ido."], 0, "creo que → Indikativ."),
       U("Es freut mich, dass dir das Essen geschmeckt hat.", ["Me alegra que te haya gustado la comida.", "Me alegro de que te haya gustado la comida."], "haya gustado."),
       B("Ich bezweifle, dass sie es gesehen hat.", ["Dudo", "que", "lo", "haya", "visto."], "dudar → Subjuntivo.")],
      typische_fehler=["*Me alegra que has venido* – nach Gefühlen steht der Subjuntivo: **hayas venido**.", "*haya venida* – das Partizip bleibt nach haber unverändert: **haya venido**."],
      denkfrage=("»Me alegra que hayas venido« – wann bist du gekommen?", ["schon, eben gerade", "erst morgen"], 0)),

    G("g02", "Subjuntivo der Vergangenheit II: hablara, tuviera", "imperfecto de subjuntivo – die Formen.",
      "Der wichtigste neue Baustein auf B2. Die Bildung ist einfach, wenn du das *indefinido* kannst:\n\n"
      "1. Nimm die **ellos-Form im indefinido**: *hablaron, comieron, tuvieron, fueron*.\n2. Streiche **-ron**: *habla-, comie-, tuvie-, fue-*.\n3. Hänge an: **-ra, -ras, -ra, -ramos, -ran**.\n\n"
      "| | hablar | tener | ser / ir |\n|---|---|---|---|\n| yo | habla**ra** | tuvie**ra** | fue**ra** |\n| tú | habla**ras** | tuvie**ras** | fue**ras** |\n| él / ella / usted | habla**ra** | tuvie**ra** | fue**ra** |\n| nosotros | hablá**ramos** | tuvié**ramos** | fué**ramos** |\n| ellos / ustedes | habla**ran** | tuvie**ran** | fue**ran** |\n\n"
      "Weil es vom indefinido kommt, sind **alle Unregelmäßigkeiten schon drin**: *hicieron → hiciera, dijeron → dijera, pudieron → pudiera, estuvieron → estuviera*.\n\n"
      "*nosotros* trägt immer einen Akzent: *habláramos, tuviéramos*.\n\n"
      "Es gibt eine zweite Form auf **-se** (*hablase, tuviese*), die vor allem in Spanien und in der Literatur vorkommt. In Lateinamerika hörst du fast nur **-ra**. Du lernst -ra und erkennst -se.",
      [("Quería que vinieras.", "Ich wollte, dass du kommst."), ("Mis padres no dejaban que saliera de noche.", "Meine Eltern ließen mich nachts nicht ausgehen."),
       ("Me pidió que tuviera paciencia.", "Er bat mich, Geduld zu haben."), ("Si pudiera, me quedaría.", "Wenn ich könnte, würde ich bleiben.")],
      [L("hablaron → que yo ___", "hablara", "-ron weg, -ra dazu.", de="dass ich spräche"),
       L("tuvieron → que tú ___", "tuvieras", "tuvie- + -ras.", de="dass du hättest"),
       L("fueron → que nosotros ___", "fuéramos", "nosotros mit Akzent.", de="dass wir wären / gingen"),
       L("hicieron → que ella ___", "hiciera", "hicie- + -ra.", de="dass sie täte"),
       L("dijeron → que ustedes ___", "dijeran", "dije- + -ran.", de="dass Sie sagten"),
       L("pudieron → que yo ___", "pudiera", "pudie- + -ra.", de="dass ich könnte"),
       A("Welche Form ist richtig?", ["estuviéramos", "estuvieramos", "estuvíeramos"], 0, "Akzent auf der Silbe vor -ramos."),
       A("Woher kommt »durmiera«?", ["von durmieron (indefinido)", "von dormimos (Präsens)"], 0, "Immer von der ellos-Form im indefinido."),
       B("Er wollte, dass ich warte.", ["Quería", "que", "esperara."], "esperaron → esperara.")],
      typische_fehler=["*tenera, hacera* – die Form kommt vom indefinido: **tuviera, hiciera**.", "*fueramos* ohne Akzent – richtig: **fuéramos**."],
      denkfrage=("Woher bekommst du die Form »supiera«?", ["von »supieron«, der ellos-Form im indefinido", "vom Infinitiv »saber«"], 0)),

    G("g03", "Zeitenfolge: Quiero que vengas – Quería que vinieras", "Welcher Subjuntivo nach welcher Zeit.",
      "Der Subjuntivo im Nebensatz richtet sich nach der Zeit im Hauptsatz:\n\n"
      "| Hauptsatz | Nebensatz |\n|---|---|\n| Präsens, Futur, Imperativ: *quiero, querré, dile* | **Subj. Präsens**: *que venga* |\n| Vergangenheit, Konditional: *quería, quise, querría* | **Subj. imperfecto**: *que viniera* |\n\n"
      "- *Te **pido** que me **ayudes**.* – Ich bitte dich, mir zu helfen.\n- *Te **pedí** que me **ayudaras**.* – Ich habe dich gebeten, mir zu helfen.\n"
      "- *Me **gustaría** que **vinieras**.* – Ich hätte gern, dass du kommst.\n\n"
      "Typisch beim Erzählen von früher: *Mis padres **querían** que **estudiara** medicina.* – Meine Eltern wollten, dass ich Medizin studiere.\n\n"
      "Ausnahme in der Praxis: Gilt etwas noch heute, hört man in Lateinamerika nach einer Vergangenheit manchmal auch das Präsens: *Me dijo que lo **llame** mañana.* Sicher und immer richtig ist die Zeitenfolge.",
      [("Mi madre insistía en que comiera verduras.", "Meine Mutter bestand darauf, dass ich Gemüse esse."), ("Te aconsejé que no fueras.", "Ich habe dir geraten, nicht hinzugehen."),
       ("Me encantaría que me visitaras.", "Ich würde mich freuen, wenn du mich besuchst."), ("Quiero que me llames.", "Ich möchte, dass du mich anrufst.")],
      [L("Quiero que ___ (tú, venir).", "vengas", "Präsens → Subj. Präsens.", de="Ich möchte, dass du kommst."),
       L("Quería que ___ (tú, venir).", "vinieras", "Vergangenheit → Subj. imperfecto.", de="Ich wollte, dass du kommst."),
       L("Me gustaría que ___ (nosotros, cenar) juntos.", "cenáramos", "Konditional → Subj. imperfecto.", de="Ich würde gern mit dir zu Abend essen."),
       L("Le pedí que ___ (él, hablar) más despacio.", "hablara", "pedí → hablara.", de="Ich bat ihn, langsamer zu sprechen."),
       L("Mis padres no dejaban que ___ (yo, salir) solo.", "saliera", "dejaban → saliera.", de="Meine Eltern ließen mich nicht allein ausgehen."),
       L("Dile que me ___ (él, llamar).", "llame", "Imperativ → Subj. Präsens.", de="Sag ihm, er soll mich anrufen."),
       A("»Er riet mir, zu warten.«", ["Me aconsejó que esperara.", "Me aconsejó que espere."], 0, "Sicher: Vergangenheit → imperfecto de subjuntivo."),
       U("Sie wollten, dass wir bleiben.", ["Querían que nos quedáramos.", "Ellos querían que nos quedáramos."], "querían → quedáramos."),
       B("Ich bat sie, mir zu helfen.", ["Le", "pedí", "que", "me", "ayudara."], "pedí → ayudara.")],
      typische_fehler=["*Quería que vengas* – nach einer Vergangenheit: **Quería que vinieras**."]),

    G("g04", "Wenn ich hätte …: si tuviera, iría", "Irreale Bedingungen in der Gegenwart.",
      "Für Träume, Unwahrscheinliches oder Ratschläge:\n\n**si + imperfecto de subjuntivo, Konditional**\n\n"
      "- *Si **tuviera** tiempo, **viajaría** más.* – Wenn ich Zeit hätte, würde ich mehr reisen.\n"
      "- *Si **fuera** tú, **aceptaría**.* – Wenn ich du wäre, würde ich annehmen.\n"
      "- ***Viviría** aquí si **pudiera**.* – Ich würde hier leben, wenn ich könnte.\n\n"
      "Vergleich mit der realen Bedingung (A2): *Si **tengo** tiempo, **voy**.* – Wenn ich Zeit habe, gehe ich (gut möglich). *Si **tuviera** tiempo, **iría**.* – Wenn ich Zeit hätte (habe ich aber eher nicht).\n\n"
      "**Wichtig:** Nach *si* steht **nie** der Konditional und nie der Subjuntivo Präsens. Also nicht *si tendría*, nicht *si tenga*.",
      [("Si ganara la lotería, compraría una finca.", "Wenn ich im Lotto gewinnen würde, würde ich einen Hof kaufen."), ("¿Qué harías si fueras presidente?", "Was würdest du tun, wenn du Präsident wärst?"),
       ("Si hablara mejor, trabajaría aquí.", "Wenn ich besser sprechen würde, würde ich hier arbeiten."), ("Yo en tu lugar no lo haría.", "An deiner Stelle würde ich das nicht tun.")],
      [L("Si ___ (yo, tener) dinero, viajaría.", "tuviera", "si + imperfecto de subjuntivo.", de="Wenn ich Geld hätte, würde ich reisen."),
       L("Si tuviera dinero, ___ (yo, viajar).", "viajaría", "Hauptsatz → Konditional.", de="Wenn ich Geld hätte, würde ich reisen."),
       L("Si ___ (yo, ser) tú, hablaría con ella.", "fuera", "ser → fuera.", de="Wenn ich du wäre, würde ich mit ihr sprechen."),
       L("¿Qué ___ (tú, hacer) con un millón?", "harías", "hacer → haría.", de="Was würdest du mit einer Million machen?"),
       L("Si ___ (nosotros, vivir) en la playa, nadaríamos cada día.", "viviéramos", "nosotros mit Akzent.", de="Wenn wir am Strand wohnten, würden wir jeden Tag schwimmen."),
       L("Si no ___ (llover), saldríamos.", "lloviera", "llover: llovió → lloviera.", de="Wenn es nicht regnen würde, würden wir rausgehen."),
       A("Was ist richtig?", ["Si tendría tiempo, iría.", "Si tuviera tiempo, iría.", "Si tenga tiempo, iría."], 1, "Nach si nie Konditional."),
       U("Wenn ich könnte, würde ich bleiben.", ["Si pudiera, me quedaría.", "Me quedaría si pudiera."], "pudiera – quedaría."),
       B("Was würdest du an meiner Stelle tun?", ["¿Qué", "harías", "en", "mi", "lugar?"], "Konditional.")],
      typische_fehler=["*Si tendría* – nach si nie der Konditional: **Si tuviera**.", "*Si tenga* – nach si nie der Subjuntivo Präsens."],
      denkfrage=("»Si tuviera un carro« – hat die Person ein Auto?", ["eher nicht", "ja, sicher"], 0)),

    G("g05", "Wenn ich gewusst hätte …: si hubiera sabido", "Irreale Bedingungen in der Vergangenheit.",
      "Für Dinge, die nicht passiert sind – oft mit Bedauern:\n\n**si + hubiera + Partizip, habría + Partizip**\n\n"
      "- *Si lo **hubiera sabido**, **habría venido**.* – Wenn ich es gewusst hätte, wäre ich gekommen.\n"
      "- *Si **hubiéramos salido** antes, no **habríamos perdido** el vuelo.* – Wenn wir früher losgefahren wären, hätten wir den Flug nicht verpasst.\n\n"
      "| haber (Subj. imperf.) | haber (Konditional) |\n|---|---|\n| hubiera | habría |\n| hubieras | habrías |\n| hubiera | habría |\n| hubiéramos | habríamos |\n| hubieran | habrían |\n\n"
      "Im gesprochenen Lateinamerika steht oft auch im Hauptsatz **hubiera**: *Si lo hubiera sabido, **hubiera venido**.* Beides ist richtig.\n\n"
      "**Mischform:** Vergangenheit → Folge heute: *Si **hubiera estudiado**, ahora **tendría** un buen trabajo.* – Wenn ich studiert hätte, hätte ich jetzt eine gute Arbeit.\n\n"
      "Kurzform: ***De haberlo sabido**, …* = *Si lo hubiera sabido, …*",
      [("Si hubiera sabido que estabas aquí, te habría llamado.", "Wenn ich gewusst hätte, dass du hier bist, hätte ich dich angerufen."),
       ("Si no hubiéramos perdido el autobús, habríamos llegado a tiempo.", "Wenn wir den Bus nicht verpasst hätten, wären wir rechtzeitig angekommen."),
       ("Si hubiera aprendido español de niño, ahora lo hablaría perfectamente.", "Wenn ich als Kind Spanisch gelernt hätte, würde ich es jetzt perfekt sprechen."),
       ("De haberlo sabido, no habría ido.", "Hätte ich das gewusst, wäre ich nicht hingegangen.")],
      [L("Si lo ___ (yo, saber), habría venido.", "hubiera sabido", "si + hubiera + Partizip.", de="Wenn ich es gewusst hätte, wäre ich gekommen."),
       L("Si lo hubiera sabido, ___ (yo, venir).", ["habría venido", "hubiera venido"], "habría + Partizip (gesprochen auch hubiera).", de="Wenn ich es gewusst hätte, wäre ich gekommen."),
       L("Si ___ (nosotros, salir) antes, no habríamos perdido el vuelo.", "hubiéramos salido", "nosotros: hubiéramos.", de="Wären wir früher losgefahren, hätten wir den Flug nicht verpasst."),
       L("Si me ___ (tú, llamar), te habría ayudado.", "hubieras llamado", "tú: hubieras.", de="Wenn du mich angerufen hättest, hätte ich dir geholfen."),
       L("Si hubiera estudiado más, ahora ___ (yo, tener) un trabajo mejor.", "tendría", "Folge heute → Konditional einfach.", de="Hätte ich mehr gelernt, hätte ich jetzt eine bessere Arbeit."),
       L("De ___ sabido, no habría ido.", "haberlo", "de + haber + lo.", de="Hätte ich das gewusst, wäre ich nicht gegangen."),
       A("Welche Form hört man in Lateinamerika auch im Hauptsatz?", ["hubiera venido", "habiera venido"], 0, "Si lo hubiera sabido, hubiera venido."),
       U("Wenn du es mir gesagt hättest, hätte ich es gekauft.", ["Si me lo hubieras dicho, lo habría comprado.", "Si me lo hubieras dicho, lo hubiera comprado."], "hubieras dicho – habría comprado."),
       B("Wir hätten das Problem vermieden.", ["Habríamos", "evitado", "el", "problema."], "habríamos + Partizip.")],
      typische_fehler=["*Si habría sabido* – nach si nie habría: **Si hubiera sabido**."]),

    G("g06", "Als ob: como si + Subjuntivo; ojalá + imperfecto", "Vergleiche mit der Unwirklichkeit, unerfüllbare Wünsche.",
      "**como si** (als ob) steht **immer** mit dem *imperfecto de subjuntivo* (gleichzeitig) oder dem *pluscuamperfecto de subjuntivo* (vorher):\n\n"
      "- *Habla **como si fuera** el jefe.* – Er redet, als ob er der Chef wäre.\n- *Me miró **como si** no me **hubiera visto** nunca.* – Er sah mich an, als hätte er mich nie gesehen.\n\n"
      "**ojalá** kennst du mit dem Subjuntivo Präsens für erfüllbare Wünsche. Mit dem **imperfecto de subjuntivo** wird der Wunsch unwahrscheinlich oder unerfüllbar:\n\n"
      "- *Ojalá **venga**.* – Hoffentlich kommt er. (möglich)\n- *Ojalá **viniera**.* – Wenn er doch käme. (eher nicht)\n- *Ojalá **hubiera venido**.* – Wäre er doch gekommen. (ist er nicht)\n\n"
      "Ironisch und umgangssprachlich: ***Ni que fuera** millonario.* – Als ob er Millionär wäre.",
      [("Actúa como si no pasara nada.", "Er tut so, als ob nichts los wäre."), ("¡Ojalá estuvieras aquí!", "Wärst du doch hier!"),
       ("Me trata como si fuera un niño.", "Er behandelt mich, als wäre ich ein Kind."), ("Ojalá hubiera traído el paraguas.", "Hätte ich doch den Schirm mitgebracht.")],
      [L("Habla como si lo ___ (saber) todo.", "supiera", "como si + imperfecto de subjuntivo.", de="Er redet, als ob er alles wüsste."),
       L("Me siento como si ___ (estar) en casa.", "estuviera", "como si → estuviera.", de="Ich fühle mich, als wäre ich zu Hause."),
       L("Gasta como si ___ (tener) mucho dinero.", "tuviera", "tener → tuviera.", de="Er gibt Geld aus, als hätte er viel."),
       L("Me miró como si nunca me ___ (ver).", "hubiera visto", "vorher → hubiera + Partizip.", de="Er sah mich an, als hätte er mich nie gesehen."),
       L("¡Ojalá ___ (tú, estar) aquí!", "estuvieras", "unerfüllbarer Wunsch.", de="Wärst du doch hier!"),
       A("»Hoffentlich regnet es morgen nicht.« (gut möglich)", ["Ojalá no llueva mañana.", "Ojalá no lloviera mañana."], 0, "Erfüllbar → Subj. Präsens."),
       A("Nach »como si« steht …", ["nie der Subjuntivo Präsens", "oft der Indikativ"], 0, "Immer imperfecto oder pluscuamperfecto de subjuntivo."),
       U("Er tut so, als ob er mich nicht kennen würde.", ["Hace como si no me conociera.", "Actúa como si no me conociera."], "conociera."),
       B("Wäre ich doch früher gekommen!", ["¡Ojalá", "hubiera", "venido", "antes!"], "ojalá + hubiera + Partizip.")],
      typische_fehler=["*como si es* – nach como si nie Indikativ: **como si fuera**.", "*como si sea* – nie Subjuntivo Präsens."]),

    G("g07", "Passiv und Zustand: fue construido – está construido", "ser, estar und se richtig wählen.",
      "Auf B1 hast du das Passiv mit *ser* und *se* kennengelernt. Jetzt der feine Unterschied:\n\n"
      "| | Bedeutung | Beispiel |\n|---|---|---|\n| **ser** + Partizip | Vorgang (wird / wurde gemacht) | *La puerta **fue cerrada** a las diez.* – Die Tür wurde um zehn geschlossen. |\n"
      "| **estar** + Partizip | Zustand, Ergebnis (ist zu) | *La puerta **está cerrada**.* – Die Tür ist zu. |\n| **se** + Verb | Vorgang, Täter unwichtig | *Se cerró la puerta.* – Die Tür wurde geschlossen. |\n\n"
      "Das Partizip passt sich bei ser und estar an: *Las obras **fueron terminadas**. Las obras **están terminadas**.*\n\n"
      "Wer es tut, steht nach **por**: *El puente fue inaugurado **por** la alcaldesa.*\n\n"
      "Das *ser*-Passiv ist eher **Zeitungs- und Nachrichtensprache**. Im Alltag sagt man lieber **se** oder die dritte Person Mehrzahl: ***Detuvieron** a dos hombres.* – Zwei Männer wurden festgenommen.\n\n"
      "**se impersonal** (man): *En este país **se vive** bien.* – In diesem Land lebt man gut. Bei Personen als Objekt: ***Se busca** a los ladrones.*",
      [("La catedral fue construida en el siglo dieciséis.", "Die Kathedrale wurde im 16. Jahrhundert gebaut."), ("La catedral está muy bien conservada.", "Die Kathedrale ist sehr gut erhalten."),
       ("Se inauguró el nuevo puente.", "Die neue Brücke wurde eingeweiht."), ("Detuvieron a dos sospechosos.", "Zwei Verdächtige wurden festgenommen.")],
      [L("El museo ___ inaugurado ayer por el presidente.", "fue", "Vorgang mit Täter → ser.", de="Das Museum wurde gestern vom Präsidenten eröffnet."),
       L("El museo ___ abierto de nueve a cinco.", "está", "Zustand → estar.", de="Das Museum ist von neun bis fünf geöffnet."),
       L("Las calles ___ cortadas por la inundación.", "están", "Ergebnis, Zustand.", de="Die Straßen sind wegen der Überschwemmung gesperrt."),
       L("Los resultados fueron ___ (publicar) el lunes.", "publicados", "Partizip passt sich an.", de="Die Ergebnisse wurden am Montag veröffentlicht."),
       L("___ venden casas. (man)", "Se", "se pasiva.", de="Häuser zu verkaufen."),
       L("La ley fue aprobada ___ el Congreso.", "por", "Täter mit por.", de="Das Gesetz wurde vom Kongress verabschiedet."),
       A("»Das Fenster ist kaputt.«", ["La ventana está rota.", "La ventana es rota."], 0, "Zustand → estar."),
       A("Was klingt im Alltag natürlicher?", ["Robaron mi bicicleta.", "Mi bicicleta fue robada."], 0, "Alltag: 3. Person Mehrzahl oder se."),
       B("Die Brücke wurde 1990 gebaut.", ["El", "puente", "fue", "construido", "en", "1990."], "ser + Partizip.")],
      typische_fehler=["*La tienda es cerrada* (gemeint: ist geschlossen) – Zustand: **está cerrada**.", "*Fue construido por los españoles las casas* – Partizip und Verb passen sich an: **Las casas fueron construidas …**"]),

    G("g08", "Vermutungen über Vergangenes: habrá salido, serían las diez", "futuro perfecto und Konditional als »wohl«.",
      "Auf A2 hast du gelernt: Das Futur drückt eine Vermutung über **jetzt** aus: *¿Dónde **estará** Luis?* – Wo Luis wohl ist?\n\n"
      "Das geht eine Stufe zurück:\n\n| Vermutung über | Form | Beispiel |\n|---|---|---|\n| jetzt | Futur | *Estará en casa.* – Er ist wohl zu Hause. |\n"
      "| gerade Geschehenes | **futuro perfecto**: habrá + Partizip | *Ya **habrá salido**.* – Er ist wohl schon gegangen. |\n| Vergangenheit | **Konditional** | ***Serían** las diez.* – Es war wohl zehn Uhr. |\n\n"
      "Formen von *habrá*: *habré, habrás, habrá, habremos, habrán* + Partizip.\n\n"
      "Das *futuro perfecto* hat auch seine normale Bedeutung: *Para mayo **habré terminado**.* – Bis Mai werde ich fertig sein.\n\n"
      "In Nachrichten sehr häufig, um Unbestätigtes zu melden: *El ladrón **habría entrado** por la ventana.* – Der Dieb soll durchs Fenster eingestiegen sein.",
      [("No contesta. Se habrá dormido.", "Er geht nicht ran. Er ist wohl eingeschlafen."), ("Cuando llegué, serían las once.", "Als ich ankam, war es wohl elf."),
       ("¿Quién habrá dejado esto aquí?", "Wer hat das wohl hier gelassen?"), ("Según la prensa, el presidente habría renunciado.", "Laut Presse soll der Präsident zurückgetreten sein.")],
      [L("No está. ___ (salir) ya.", "Habrá salido", "Vermutung über gerade Geschehenes.", de="Er ist nicht da. Er ist wohl schon gegangen."),
       L("Cuando llamó, ___ (ser) las diez.", "serían", "Vermutung über Vergangenheit → Konditional.", de="Als er anrief, war es wohl zehn Uhr."),
       L("¿Dónde ___ (estar) mis llaves ahora?", "estarán", "Vermutung jetzt → Futur.", de="Wo meine Schlüssel wohl sind?"),
       L("Para el viernes ___ (yo, terminar) el informe.", "habré terminado", "bis dahin fertig.", de="Bis Freitag werde ich den Bericht fertig haben."),
       L("El sospechoso ___ (huir) en moto, según la policía.", "habría huido", "Nachrichten: unbestätigt.", de="Der Verdächtige soll laut Polizei auf einem Motorrad geflohen sein."),
       A("»Er hatte wohl keine Zeit.« (gestern)", ["No tendría tiempo.", "No tendrá tiempo."], 0, "Vergangenheit → Konditional."),
       A("»Sie sind wohl schon angekommen.«", ["Ya habrán llegado.", "Ya habrían llegado."], 0, "gerade Geschehenes → futuro perfecto."),
       U("Wer hat wohl angerufen?", ["¿Quién habrá llamado?"], "habrá + Partizip."),
       B("Er hatte wohl Hunger.", ["Tendría", "hambre."], "Konditional als Vermutung.")],
      typische_fehler=["Das »wohl« des Spanischen wörtlich übersetzen (*bien*) – die Vermutung steckt im Verb: **Estará cansado.**"]),

    G("g09", "Das Gute daran: lo + Adjektiv, lo que", "Abstrakte Ausdrücke mit dem neutralen lo.",
      "**lo** + Adjektiv macht aus einer Eigenschaft eine Sache: **das …e**, **was … ist**.\n\n"
      "- ***Lo bueno** es que es barato.* – Das Gute ist, dass es billig ist.\n- ***Lo malo** de las redes sociales …* – Das Schlechte an den sozialen Netzwerken …\n"
      "- ***Lo importante** es comprobar la fuente.* – Das Wichtige ist, die Quelle zu prüfen.\n- ***Lo mejor / lo peor** fue …* – Das Beste / Schlimmste war …\n\n"
      "**lo que** heißt **was** (das, was): ***Lo que** dices es cierto.* – Was du sagst, stimmt. *No entiendo **lo que** pasa.* – Ich verstehe nicht, was los ist.\n\n"
      "**lo + Adjektiv/Adverb + que** heißt **wie**: *No sabes **lo difícil que** es.* – Du weißt nicht, wie schwer das ist. *¡Mira **lo rápido que** corre!* – Schau, wie schnell er läuft! Das Adjektiv passt sich an: *Mira **lo bonitas que** son.*",
      [("Lo bueno de vivir aquí es el clima.", "Das Gute am Leben hier ist das Klima."), ("Lo que más me molesta son las mentiras.", "Was mich am meisten stört, sind die Lügen."),
       ("No te imaginas lo cansado que estoy.", "Du kannst dir nicht vorstellen, wie müde ich bin."), ("Haz lo que quieras.", "Mach, was du willst.")],
      [L("___ bueno es que no llueve.", "Lo", "lo + Adjektiv.", de="Das Gute ist, dass es nicht regnet."),
       L("___ que dices no es verdad.", "Lo", "lo que = was.", de="Was du sagst, ist nicht wahr."),
       L("Lo ___ fue el viaje de vuelta. (schlimmste)", "peor", "lo peor.", de="Das Schlimmste war die Rückreise."),
       L("No sabes lo difícil ___ es.", "que", "lo + Adjektiv + que = wie.", de="Du weißt nicht, wie schwer es ist."),
       L("Mira lo ___ que son las playas. (schön)", "bonitas", "Adjektiv passt sich an.", de="Schau, wie schön die Strände sind."),
       L("Haz ___ que quieras.", "lo", "lo que + Subjuntivo = was auch immer.", de="Mach, was du willst."),
       A("»Das Wichtige ist, ruhig zu bleiben.«", ["Lo importante es mantener la calma.", "El importante es mantener la calma."], 0, "Abstrakt → lo."),
       U("Was mir am besten gefällt, ist das Essen.", ["Lo que más me gusta es la comida."], "lo que más."),
       B("Das Schlechte ist der Preis.", ["Lo", "malo", "es", "el", "precio."], "lo malo.")],
      typische_fehler=["*El bueno es que …* – für »das Gute« steht das neutrale **lo**: *Lo bueno es que …*", "*Que dices es verdad* – »was« am Satzanfang braucht lo: **Lo que dices …**"]),

    G("g10", "Bedingungen: a menos que, con tal de que, en caso de que", "Bindewörter, die immer den Subjuntivo verlangen.",
      "Einige Bindewörter stehen **immer** mit dem Subjuntivo, weil sie eine Bedingung oder Möglichkeit ausdrücken:\n\n"
      "| | Bedeutung |\n|---|---|\n| **a menos que** / **a no ser que** | es sei denn |\n| **con tal de que** | vorausgesetzt, dass; Hauptsache |\n| **en caso de que** | falls |\n| **siempre que** / **siempre y cuando** | sofern, solange |\n| **sin que** | ohne dass |\n\n"
      "- *Voy, **a menos que llueva**.* – Ich gehe, es sei denn, es regnet.\n- *Te lo presto **con tal de que** me lo **devuelvas**.* – Ich leihe es dir, vorausgesetzt, du gibst es zurück.\n"
      "- ***En caso de que** no **pueda** venir, le aviso.* – Falls ich nicht kommen kann, sage ich Bescheid.\n\n"
      "Achtung bei **siempre que**: Mit Subjuntivo heißt es **sofern**, mit Indikativ **jedes Mal wenn**: *Siempre que **vengo**, llueve.* – Jedes Mal, wenn ich komme, regnet es.\n\n"
      "In der Vergangenheit: imperfecto de subjuntivo: *Acepté con tal de que me **pagaran** bien.*",
      [("Acepto la oferta a menos que encuentre algo mejor.", "Ich nehme das Angebot an, es sei denn, ich finde etwas Besseres."), ("En caso de que haya un problema, llámame.", "Falls es ein Problem gibt, ruf mich an."),
       ("Puedes usar el carro siempre que tengas cuidado.", "Du kannst das Auto benutzen, sofern du aufpasst."), ("Salió sin que nadie lo viera.", "Er ging, ohne dass ihn jemand sah.")],
      [L("Voy a la playa a menos que ___ (llover).", "llueva", "a menos que + Subjuntivo.", de="Ich gehe an den Strand, es sei denn, es regnet."),
       L("Te ayudo con tal de que me ___ (tú, invitar) a cenar.", "invites", "con tal de que.", de="Ich helfe dir, vorausgesetzt, du lädst mich zum Essen ein."),
       L("En caso de que ___ (haber) problemas, avísame.", "haya", "haber → haya.", de="Falls es Probleme gibt, sag Bescheid."),
       L("Puedes venir siempre que ___ (tú, llegar) a tiempo.", "llegues", "sofern → Subjuntivo.", de="Du kannst kommen, sofern du pünktlich bist."),
       L("Siempre que ___ (yo, ir) a ese restaurante, como pescado.", "voy", "jedes Mal wenn → Indikativ.", de="Jedes Mal, wenn ich in das Restaurant gehe, esse ich Fisch."),
       L("Aceptó con tal de que le ___ (ellos, pagar) más.", "pagaran", "Vergangenheit → imperfecto de subjuntivo.", de="Er nahm an, vorausgesetzt, man zahlte ihm mehr."),
       A("»falls« heißt …", ["en caso de que", "a menos que"], 0, "a menos que = es sei denn."),
       U("Ich komme, es sei denn, ich muss arbeiten.", ["Voy, a menos que tenga que trabajar.", "Vengo, a menos que tenga que trabajar.", "Voy a ir, a menos que tenga que trabajar."], "a menos que + tenga."),
       B("Falls du Hilfe brauchst, ruf mich an.", ["En", "caso", "de", "que", "necesites", "ayuda,", "llámame."], "en caso de que + Subjuntivo.")],
      typische_fehler=["*en caso de que hay* – immer Subjuntivo: **en caso de que haya**.", "*a menos que llueve* – richtig: **a menos que llueva**."]),

    G("g11", "Obwohl oder auch wenn: aunque + Indikativ oder Subjuntivo", "Eine Konjunktion, zwei Bedeutungen.",
      "Auf B1 hast du *aunque* mit dem Indikativ gelernt. Mit dem Subjuntivo ändert sich die Bedeutung:\n\n"
      "| | Bedeutung | Beispiel |\n|---|---|---|\n| aunque + **Indikativ** | **obwohl** (Tatsache) | *Aunque **llueve**, salgo.* – Obwohl es regnet (es regnet wirklich), gehe ich raus. |\n"
      "| aunque + **Subjuntivo** | **auch wenn** (vielleicht, egal ob) | *Aunque **llueva**, salgo.* – Auch wenn es regnen sollte, gehe ich raus. |\n\n"
      "Der Subjuntivo steht auch, wenn beide wissen, dass es stimmt, es aber **keine Rolle spielt**: *Aunque **sea** caro, lo compro.* – Auch wenn es teuer ist (egal), ich kaufe es.\n\n"
      "Unwahrscheinlich oder irreal: *Aunque me **pagaran** el doble, no me mudaría.* – Selbst wenn sie mir das Doppelte zahlten, würde ich nicht umziehen.\n\n"
      "Ähnlich: **por mucho que** + Subjuntivo (so sehr auch), **a pesar de que** + Indikativ/Subjuntivo (trotzdem dass).",
      [("Aunque estoy cansado, voy a la fiesta.", "Obwohl ich müde bin, gehe ich zur Party."), ("Aunque esté cansado, iré a la fiesta.", "Auch wenn ich müde sein sollte, werde ich zur Party gehen."),
       ("Aunque me ofrecieran un ascenso, no me quedaría.", "Selbst wenn man mir eine Beförderung anböte, würde ich nicht bleiben."), ("Aunque no lo creas, es verdad.", "Auch wenn du es nicht glaubst, es ist wahr.")],
      [L("Aunque ___ (hacer) frío hoy, voy a nadar. (es ist kalt)", "hace", "Tatsache → Indikativ.", de="Obwohl es heute kalt ist, gehe ich schwimmen."),
       L("Aunque mañana ___ (hacer) frío, iré a nadar.", "haga", "unsicher → Subjuntivo.", de="Auch wenn es morgen kalt ist, gehe ich schwimmen."),
       L("Aunque no lo ___ (tú, creer), es cierto.", "creas", "egal, ob du glaubst.", de="Auch wenn du es nicht glaubst, es stimmt."),
       L("Aunque me ___ (ellos, pagar) más, no aceptaría.", "pagaran", "irreal → imperfecto de subjuntivo.", de="Selbst wenn sie mir mehr zahlten, würde ich nicht annehmen."),
       L("Por mucho que lo ___ (yo, intentar), no lo consigo.", "intente", "por mucho que + Subjuntivo.", de="So sehr ich es auch versuche, ich schaffe es nicht."),
       A("»Obwohl er reich ist, ist er nicht glücklich.« (Tatsache)", ["Aunque es rico, no es feliz.", "Aunque sea rico, no es feliz."], 0, "Tatsache → Indikativ."),
       A("»Auch wenn es teuer sein sollte, kaufe ich es.«", ["Aunque es caro, lo compro.", "Aunque sea caro, lo compro."], 1, "egal / vielleicht → Subjuntivo."),
       U("Auch wenn du nicht willst, musst du kommen.", ["Aunque no quieras, tienes que venir."], "Subjuntivo."),
       B("Obwohl es regnet, gehen wir raus.", ["Aunque", "llueve,", "salimos."], "Tatsache → Indikativ.")],
      typische_fehler=["*Aunque llueva* für etwas, das gerade sicher passiert und wichtig ist – dann Indikativ: **Aunque llueve**."],
      denkfrage=("»Aunque sea difícil, lo intento.« Ist es schwierig?", ["vielleicht – es spielt keine Rolle", "nein, sicher nicht"], 0)),

    G("g12", "Jemand, der …: Relativsätze mit Subjuntivo", "Busco a alguien que sepa … – Gesucht, aber unbekannt.",
      "Im Relativsatz entscheidet, ob es die Sache oder Person **sicher gibt**:\n\n"
      "| bekannt, existiert → Indikativ | gesucht, unbekannt, gibt es nicht → Subjuntivo |\n|---|---|\n"
      "| *Tengo un colega que **habla** alemán.* | *Busco a alguien que **hable** alemán.* |\n| *Hay un hotel que **tiene** piscina.* | *¿Hay algún hotel que **tenga** piscina?* |\n| *Conozco a alguien que **sabe** cocinar.* | *No conozco a nadie que **sepa** cocinar.* |\n\n"
      "Typisch in Stellenanzeigen und Wünschen: *Buscamos a una persona que **domine** el inglés y **tenga** experiencia.*\n\n"
      "Bei **nadie, nada, ningún** steht immer der Subjuntivo: *No hay **nada** que me **guste**.*\n\n"
      "Ebenso nach Verallgemeinerungen: ***Lo que** tú **digas**.* – Was immer du sagst. ***Quien quiera**, puede venir.* – Wer will, kann kommen.",
      [("Buscamos a alguien que tenga experiencia.", "Wir suchen jemanden mit Erfahrung."), ("No hay ningún candidato que hable alemán.", "Es gibt keinen Bewerber, der Deutsch spricht."),
       ("Tengo una amiga que trabaja en un hotel.", "Ich habe eine Freundin, die in einem Hotel arbeitet."), ("Quiero un trabajo que sea flexible.", "Ich möchte eine Arbeit, die flexibel ist.")],
      [L("Busco un apartamento que ___ (tener) balcón.", "tenga", "gesucht → Subjuntivo.", de="Ich suche eine Wohnung mit Balkon."),
       L("Vivo en un apartamento que ___ (tener) balcón.", "tiene", "existiert → Indikativ.", de="Ich wohne in einer Wohnung mit Balkon."),
       L("No conozco a nadie que ___ (saber) bucear.", "sepa", "nadie → Subjuntivo.", de="Ich kenne niemanden, der tauchen kann."),
       L("¿Hay alguien aquí que ___ (hablar) inglés?", "hable", "unbekannt → Subjuntivo.", de="Gibt es hier jemanden, der Englisch spricht?"),
       L("Necesitamos a alguien que ___ (dominar) el español.", "domine", "Stellenanzeige.", de="Wir brauchen jemanden, der Spanisch beherrscht."),
       L("Tengo un vecino que ___ (ser) mecánico.", "es", "bekannt → Indikativ.", de="Ich habe einen Nachbarn, der Mechaniker ist."),
       A("»Es gibt nichts, was mir gefällt.«", ["No hay nada que me guste.", "No hay nada que me gusta."], 0, "nada → Subjuntivo."),
       U("Wir suchen einen Bewerber, der flexibel ist.", ["Buscamos a un candidato que sea flexible.", "Buscamos un candidato que sea flexible."], "sea."),
       B("Wer will, kann kommen.", ["Quien", "quiera,", "puede", "venir."], "quien + Subjuntivo.")],
      typische_fehler=["*Busco a alguien que habla inglés* – gesucht, unbekannt: **que hable**."]),

    G("g13", "Gründe nennen: ya que, puesto que, dado que, como", "Weil – vier gehobene Alternativen zu porque.",
      "*porque* kennst du. Für abwechslungsreichere und formellere Sprache gibt es:\n\n"
      "| | Stellung | Ton |\n|---|---|---|\n| **como** | **nur am Satzanfang** | neutral |\n| **ya que** | vorne oder hinten | neutral, etwas gehobener |\n| **puesto que** | vorne oder hinten | schriftlich, formell |\n| **dado que** | meist vorne | formell |\n| **debido a** + Nomen | | formell: *debido a la lluvia* |\n\n"
      "- ***Como** no tenía dinero, no fui.* – Da ich kein Geld hatte, bin ich nicht gegangen.\n- *No fui **porque** no tenía dinero.* (porque meist hinten)\n"
      "- ***Ya que** estás aquí, ayúdame.* – Wo du schon mal hier bist, hilf mir.\n\n"
      "Alle stehen mit dem **Indikativ**, weil der Grund eine Tatsache ist.\n\n"
      "Achtung: *como* am Satzanfang = da/weil. *Porque* steht normalerweise nicht am Satzanfang (außer als Antwort auf ¿Por qué?).",
      [("Como era tarde, tomamos un taxi.", "Da es spät war, nahmen wir ein Taxi."), ("Ya que tienes tiempo, ¿me ayudas?", "Da du Zeit hast, hilfst du mir?"),
       ("Dado que el plazo vence hoy, hay que darse prisa.", "Da die Frist heute abläuft, muss man sich beeilen."), ("Se canceló el vuelo debido al mal tiempo.", "Der Flug wurde wegen schlechten Wetters gestrichen.")],
      [L("___ no había autobús, fuimos a pie. (Satzanfang)", "Como", "Grund am Satzanfang → como.", de="Da kein Bus fuhr, gingen wir zu Fuß."),
       L("No fui ___ estaba enfermo.", "porque", "Grund hinten → porque.", de="Ich ging nicht, weil ich krank war."),
       L("___ que estás aquí, quédate a cenar.", "Ya", "ya que.", de="Wo du schon mal hier bist, bleib zum Abendessen."),
       L("La oficina está cerrada debido ___ la huelga.", "a", "debido a + Nomen.", de="Das Büro ist wegen des Streiks geschlossen."),
       L("Dado que no ___ (haber) agua, cerramos.", "hay", "Grund → Indikativ.", de="Da es kein Wasser gibt, schließen wir."),
       A("Welcher Satz ist richtig?", ["Como estaba cansado, me acosté.", "Me acosté como estaba cansado."], 0, "como nur am Satzanfang."),
       A("Welche Wendung ist am formellsten?", ["puesto que", "como", "porque"], 0, "puesto que, dado que: schriftlich."),
       U("Da es regnete, blieben wir zu Hause.", ["Como llovía, nos quedamos en casa.", "Ya que llovía, nos quedamos en casa."], "como am Anfang."),
       B("Da du schon hier bist, hilf mir.", ["Ya", "que", "estás", "aquí,", "ayúdame."], "ya que.")],
      typische_fehler=["*Porque llovía, no salimos* – am Satzanfang: **Como llovía, no salimos**."]),

    G("g14", "Folgen und Gegensätze im Text: así que, por consiguiente, no obstante", "Texte verbinden wie in einer guten Mail oder einem Artikel.",
      "Für zusammenhängende Texte (Mails, Beschwerden, Meinungen) brauchst du Verbindungswörter:\n\n"
      "**Folge (also, deshalb):**\n- **así que** – also (Alltag): *Llovía, **así que** nos quedamos.*\n- **de modo que / de manera que** – sodass\n- **por eso** – deshalb\n- **por lo tanto / por consiguiente** – folglich (formell)\n\n"
      "**Gegensatz (aber, jedoch):**\n- **sin embargo / no obstante** – jedoch, dennoch (formell, oft nach Semikolon)\n- **en cambio** – dagegen\n- **mientras que** – während (Gegensatz)\n\n"
      "**Ergänzen:** **además, asimismo** (ebenso, formell), **incluso** (sogar).\n\n"
      "Achtung: *de modo que* mit **Subjuntivo** heißt **damit** (Zweck): *Habla alto **de modo que** todos te **oigan**.* – Sprich laut, damit dich alle hören.",
      [("El hotel estaba lleno, así que buscamos otro.", "Das Hotel war voll, also suchten wir ein anderes."), ("La calle no tiene alumbrado; por consiguiente, es peligrosa de noche.", "Die Straße hat keine Beleuchtung; folglich ist sie nachts gefährlich."),
       ("Es caro; no obstante, merece la pena.", "Es ist teuer; dennoch lohnt es sich."), ("Mi hermano es tranquilo, mientras que yo soy muy nervioso.", "Mein Bruder ist ruhig, während ich sehr nervös bin.")],
      [L("No tenía llave, ___ que llamé al timbre. (also)", "así", "así que = also.", de="Ich hatte keinen Schlüssel, also klingelte ich."),
       L("El barrio se inunda a menudo; por ___, hay que mejorar el alcantarillado.", "consiguiente", "por consiguiente = folglich.", de="Das Viertel wird oft überschwemmt; folglich muss die Kanalisation verbessert werden."),
       L("Es una ciudad ruidosa; no ___, me encanta.", "obstante", "no obstante = dennoch.", de="Es ist eine laute Stadt; dennoch liebe ich sie."),
       L("Yo prefiero la playa, ___ que mi pareja prefiere la montaña.", "mientras", "Gegensatz → mientras que.", de="Ich bevorzuge den Strand, während mein Partner die Berge bevorzugt."),
       L("Habla despacio de modo que todos te ___ (entender).", "entiendan", "Zweck → Subjuntivo.", de="Sprich langsam, damit dich alle verstehen."),
       A("Was passt in eine formelle Beschwerde?", ["por consiguiente", "así que"], 0, "formell: por consiguiente."),
       A("»Llovió mucho, de modo que la calle se inundó.« Hier heißt de modo que …", ["sodass (Folge)", "damit (Zweck)"], 0, "Indikativ → Folge."),
       U("Es ist teuer; dennoch kaufe ich es.", ["Es caro; no obstante, lo compro.", "Es caro; sin embargo, lo compro."], "no obstante / sin embargo."),
       B("Das Hotel war voll, also gingen wir.", ["El", "hotel", "estaba", "lleno,", "así", "que", "nos", "fuimos."], "así que.")],
      typische_fehler=["*sin embargo* ohne Pause – im Schreiben steht davor meist ein Semikolon oder Punkt, danach ein Komma."]),

    G("g15", "Vergleiche vertieft: cuanto más …, cada vez más, tanto … como", "Je mehr, desto; immer mehr; sowohl als auch.",
      "**Je … desto:** ***cuanto más** …, **más** …*\n- *Cuanto más practico, más fácil me resulta.* – Je mehr ich übe, desto leichter fällt es mir.\n- *Cuanto **menos** duermo, **peor** trabajo.* – Je weniger ich schlafe, desto schlechter arbeite ich.\n"
      "Vor einem Nomen passt sich *cuanto* an: ***Cuantos más** turistas vienen, **más** basura hay.*\n"
      "Für die Zukunft mit Subjuntivo: *Cuanto antes **lleguemos**, mejor.* – Je früher wir ankommen, desto besser.\n\n"
      "**Immer mehr / weniger:** ***cada vez más / menos***: *Hay **cada vez más** tráfico.* – Es gibt immer mehr Verkehr. *Es **cada vez más** caro.* – Es wird immer teurer.\n\n"
      "**Gleichheit:** *tan + Adjektiv + como* (so … wie), *tanto/-a/-os/-as + Nomen + como* (so viel … wie), *Verb + tanto como*.\n"
      "**Sowohl … als auch:** ***tanto** los jóvenes **como** los mayores*.\n\n"
      "**superior / inferior a** – höher / niedriger als: *una calidad **superior a** la media*.",
      [("Cuanto más vivo aquí, más me gusta.", "Je länger ich hier lebe, desto besser gefällt es mir."), ("La vida es cada vez más cara.", "Das Leben wird immer teurer."),
       ("Aquí no hay tanto tráfico como en la capital.", "Hier gibt es nicht so viel Verkehr wie in der Hauptstadt."), ("Cuanto antes, mejor.", "Je früher, desto besser.")],
      [L("___ más estudio, más aprendo.", "Cuanto", "cuanto más … más.", de="Je mehr ich lerne, desto mehr verstehe ich."),
       L("Hay ___ vez más turistas.", "cada", "cada vez más.", de="Es gibt immer mehr Touristen."),
       L("Cuanto menos duermo, ___ me siento. (schlechter)", "peor", "desto schlechter = peor.", de="Je weniger ich schlafe, desto schlechter fühle ich mich."),
       L("No hay ___ gente como ayer.", "tanta", "tanto passt sich an gente an.", de="Es sind nicht so viele Leute da wie gestern."),
       L("Cuanto antes ___ (nosotros, salir), mejor.", "salgamos", "Zukunft → Subjuntivo.", de="Je früher wir losfahren, desto besser."),
       L("Esta calidad es superior ___ la media.", "a", "superior a.", de="Diese Qualität liegt über dem Durchschnitt."),
       A("»sowohl die Kinder als auch die Eltern«", ["tanto los niños como los padres", "tan los niños como los padres"], 0, "tanto … como."),
       U("Je mehr ich übe, desto besser spreche ich.", ["Cuanto más practico, mejor hablo."], "cuanto más … mejor."),
       B("Es wird immer heißer.", ["Hace", "cada", "vez", "más", "calor."], "cada vez más.")],
      typische_fehler=["*cuanto más … lo más* – kein Artikel: **cuanto más …, más …**", "*superior que* – richtig: **superior a**."]),
]
