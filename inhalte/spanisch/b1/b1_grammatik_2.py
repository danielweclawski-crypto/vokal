# B1 Grammatik, Themen 16 bis 30 (Kapitel 6 bis 10).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g16", "Es ist wichtig, dass …: unpersönliche Ausdrücke", "es necesario que, es mejor que, hace falta que.",
      "Dritte Regel für den Subjuntivo: **unpersönliche Bewertung + que + Person**.\n\n"
      "- ***Es importante que** tome el antibiótico.* – Es ist wichtig, dass Sie das Antibiotikum nehmen.\n- ***Es necesario que** descanse.* – Sie müssen sich ausruhen.\n"
      "- ***Es mejor que** no **beba** alcohol.* – Trinken Sie besser keinen Alkohol.\n- ***Hace falta que** **venga** mañana.* – Sie müssen morgen kommen.\n"
      "- ***Es normal que** te **duela**.* – Es ist normal, dass es dir wehtut.\n- ***Es posible que** …, **Es una pena que** …, **Es raro que** …*\n\n"
      "Ohne Person steht der **Infinitiv**: ***Es importante beber** agua.* – Es ist wichtig, Wasser zu trinken.\n\n"
      "Ausnahme: Feststellungen von **Wahrheit** stehen im Indikativ: ***Es verdad que** es caro. **Es cierto que** … **Es obvio que** …* Verneint wird es wieder Subjuntivo: *No es verdad que **sea** caro.*",
      [("Es importante que beba mucha agua.", "Es ist wichtig, dass Sie viel Wasser trinken."), ("Es mejor que se quede en cama.", "Bleiben Sie besser im Bett."),
       ("Es necesario hacer un análisis.", "Eine Untersuchung ist nötig."), ("Es verdad que hace mucho calor.", "Es stimmt, dass es sehr heiß ist.")],
      [L("Es importante que ___ (usted, tomar) la pastilla.", "tome", "es importante que + Subjuntivo.", de="Es ist wichtig, dass Sie die Tablette nehmen."),
       L("Es mejor que no ___ (tú, comer) grasa.", "comas", "es mejor que + Subjuntivo.", de="Iss besser kein Fett."),
       L("Hace falta que ___ (usted, volver) en una semana.", "vuelva", "volver → vuelva.", de="Sie müssen in einer Woche wiederkommen."),
       L("Es importante ___ (dormir) bien.", "dormir", "ohne Person → Infinitiv.", de="Es ist wichtig, gut zu schlafen."),
       L("Es verdad que ___ (ser) caro.", "es", "Wahrheit → Indikativ.", de="Es stimmt, dass es teuer ist."),
       A("»Es ist normal, dass du müde bist.«", ["Es normal que estés cansado.", "Es normal que estás cansado."], 0, "Bewertung → Subjuntivo."),
       U("Es ist nötig, dass Sie sich ausruhen.", ["Es necesario que descanse.", "Hace falta que descanse."], "es necesario que + Subjuntivo."),
       B("Es ist besser, wenn wir früh gehen.", ["Es", "mejor", "que", "vayamos", "temprano."], "ir → vayamos.")],
      typische_fehler=["*Es importante que tomas* – **tomes**.", "*Es verdad que sea* – bejahte Wahrheit im Indikativ: **es**."]),

    G("g17", "Befehle mit Pronomen: tómatelo, no lo hagas", "Wohin das Pronomen beim Imperativ wandert.",
      "Beim **bejahten** Imperativ hängen Pronomen **hinten an** – beim **verneinten** stehen sie **davor**:\n\n"
      "| bejaht | verneint |\n|---|---|\n| *¡Hazlo!* – Mach es! | *¡No lo hagas!* |\n| *¡Dímelo!* – Sag es mir! | *¡No me lo digas!* |\n| *¡Tómatelo!* – Nimm es (ein)! | *¡No te lo tomes!* |\n| *¡Siéntese!* – Setzen Sie sich! | *¡No se siente!* |\n| *¡Cuídate!* – Pass auf dich auf! | *¡No te preocupes!* |\n\n"
      "Reihenfolge wie immer: **reflexiv / wem → was**: *dí-**me**-**lo***, *tóma-**te**-**lo***.\n\n"
      "Akzent: Durch das Anhängen verschiebt sich die Betonung nach hinten, darum bekommt die ursprünglich betonte Silbe einen Akzent: *toma → **tó**matelo, explica → ex**plí**camelo*. Einsilbige Formen mit nur einem Pronomen brauchen keinen: *dime, hazlo, ponte*.\n\n"
      "Bei *nosotros* (»lasst uns«) fällt vor *nos* das -s weg: *vamos + nos → **vámonos*** (Lasst uns gehen!).",
      [("Tómatelo con calma.", "Nimm es gelassen."), ("No te lo tomes a mal.", "Nimm es nicht übel."),
       ("Dímelo, por favor.", "Sag es mir bitte."), ("¡Vámonos!", "Los, gehen wir!")],
      [L("¡___! (hacer, es, tú)", "Hazlo", "bejaht: Pronomen hinten.", de="Mach es!"),
       L("¡No ___ hagas!", "lo", "verneint: Pronomen davor.", de="Mach es nicht!"),
       L("¡___, por favor! (decir, mir, es)", ["Dímelo", "dímelo"], "di + me + lo, mit Akzent.", de="Sag es mir bitte!"),
       L("No ___ preocupes.", "te", "verneint: te vor dem Verb.", de="Mach dir keine Sorgen."),
       L("___ aquí, por favor. (sentarse, usted)", ["Siéntese", "siéntese"], "siente + se, Akzent.", de="Setzen Sie sich bitte hierher."),
       A("»Nimm sie (die Tabletten) nicht mit Alkohol.«", ["No te las tomes con alcohol.", "No tómatelas con alcohol."], 0, "Verneint: Pronomen davor."),
       A("»Erklär es mir!«", ["¡Explícamelo!", "¡Explicamelo!", "¡Me lo explica!"], 0, "Angehängt, mit Akzent."),
       U("Pass auf dich auf!", ["¡Cuídate!", "Cuídate."], "cuidarse → cuídate."),
       B("Gib es mir nicht.", ["No", "me", "lo", "des."], "verneint: me lo + Subjuntivo.")],
      typische_fehler=["*¡No dímelo!* – verneint: **¡No me lo digas!**", "*¡Lo haz!* – bejaht hängt es hinten: **¡Hazlo!**"]),

    G("g18", "Adverbien auf -mente", "rápidamente, tranquilamente – wie etwas geschieht.",
      "Aus vielen Adjektiven bildet man Adverbien mit **-mente** (wie deutsch »-weise« oder einfach ohne Endung):\n\n"
      "- Man hängt *-mente* an die **weibliche** Form: *tranquilo → tranquil**a**mente, rápido → rápid**a**mente*.\n- Adjektive ohne eigene weibliche Form bleiben: *fácil → fácilmente, normal → normalmente, amable → amablemente*.\n"
      "- Ein Akzent im Adjektiv bleibt: *rápido → **rá**pidamente*. Gesprochen hat das Wort zwei Betonungen.\n\n"
      "Bei zwei Adverbien hintereinander bekommt nur das letzte *-mente*: *Habló **clara y lentamente**.*\n\n"
      "Häufig: *realmente* (wirklich), *últimamente* (in letzter Zeit), *finalmente* (schließlich), *afortunadamente* (zum Glück), *desgraciadamente* (leider), *exactamente* (genau), *aproximadamente* (ungefähr).\n\n"
      "Im Alltag nimmt man oft eine Umschreibung oder das Adjektiv selbst: *con calma* statt *calmadamente*, *Habla **rápido**.*",
      [("Se recuperó rápidamente.", "Er hat sich schnell erholt."), ("Desayunamos tranquilamente.", "Wir frühstücken in Ruhe."),
       ("Afortunadamente no fue nada grave.", "Zum Glück war es nichts Ernstes."), ("Habla clara y lentamente.", "Er spricht klar und langsam.")],
      [L("tranquilo → ___", "tranquilamente", "weibliche Form + mente.", de="ruhig, in Ruhe"),
       L("fácil → ___", "fácilmente", "keine weibliche Form, Akzent bleibt.", de="leicht"),
       L("Se recuperó ___ (rápido).", "rápidamente", "rápida + mente.", de="Er hat sich schnell erholt."),
       L("___ (afortunado) no llovió.", "Afortunadamente", "afortunada + mente.", de="Zum Glück hat es nicht geregnet."),
       A("»klar und langsam«", ["clara y lentamente", "claramente y lentamente"], 0, "Nur das letzte bekommt -mente."),
       A("Wie heißt »wirklich«?", ["realmente", "realemente"], 0, "real + mente."),
       U("In letzter Zeit schlafe ich schlecht.", ["Últimamente duermo mal."], "último → últimamente."),
       B("Wir haben in Ruhe auf dem Balkon gefrühstückt.", ["Desayunamos", "tranquilamente", "en", "el", "balcón."], "Adverb nach dem Verb.")],
      typische_fehler=["*rapidomente* – an die weibliche Form: **rápidamente**."]),

    G("g19", "Sobald, bis, bevor: Zeitsätze mit Subjuntivo", "cuando llegue, en cuanto sepa, hasta que vuelvas.",
      "Vierte Regel: Sprechen Zeitsätze über die **Zukunft**, steht der **Subjuntivo**:\n\n"
      "- ***Cuando llegues**, llámame.* – Wenn du ankommst (noch nicht passiert), ruf mich an.\n- ***En cuanto sepa** algo, te aviso.* – Sobald ich etwas weiß …\n"
      "- *Espera **hasta que** te **llamen**.* – Warte, bis sie dich aufrufen.\n- ***Después de que termine** la reunión, hablamos.* – Nachdem die Besprechung zu Ende ist …\n\n"
      "Bei **Gewohnheiten** und **Vergangenem** steht der Indikativ:\n- ***Cuando llego** a casa, me ducho.* – Immer wenn ich heimkomme … (Gewohnheit)\n- ***Cuando llegué**, no había nadie.* – Als ich ankam … (Vergangenheit)\n\n"
      "**antes de que** steht **immer** mit Subjuntivo: *Llámame **antes de que salgas**.*\n\n"
      "Ist es dieselbe Person, reicht der Infinitiv: *antes de salir, después de comer* (A2).",
      [("Cuando tenga tiempo, te escribo.", "Wenn ich Zeit habe, schreibe ich dir."), ("En cuanto llegue al hotel, te llamo.", "Sobald ich im Hotel bin, rufe ich dich an."),
       ("Quédate hasta que pare la lluvia.", "Bleib, bis der Regen aufhört."), ("Cuando era niño, vivía en el campo.", "Als ich ein Kind war, lebte ich auf dem Land.")],
      [L("Cuando ___ (tú, llegar), avísame.", "llegues", "Zukunft → Subjuntivo.", de="Wenn du ankommst, sag Bescheid."),
       L("En cuanto ___ (yo, saber) algo, te llamo.", "sepa", "saber → sepa.", de="Sobald ich etwas weiß, rufe ich dich an."),
       L("Cuando ___ (yo, llegar) a casa, siempre me ducho.", "llego", "Gewohnheit → Indikativ.", de="Wenn ich heimkomme, dusche ich immer."),
       L("Espera hasta que ___ (ellos, abrir) la puerta.", "abran", "hasta que + Zukunft → Subjuntivo.", de="Warte, bis sie die Tür öffnen."),
       L("Llámame antes de que ___ (salir) el avión.", "salga", "antes de que → immer Subjuntivo.", de="Ruf mich an, bevor das Flugzeug startet."),
       A("»Als ich in Kuba war, …«", ["Cuando estuve en Cuba, …", "Cuando esté en Cuba, …"], 0, "Vergangenheit → Indikativ."),
       A("»Wenn ich in Kuba bin (nächstes Jahr), …«", ["Cuando estoy en Cuba, …", "Cuando esté en Cuba, …"], 1, "Zukunft → Subjuntivo."),
       U("Sobald ich ankomme, rufe ich dich an.", ["En cuanto llegue, te llamo.", "Cuando llegue, te llamo."], "en cuanto + Subjuntivo."),
       B("Wir warten, bis es aufhört zu regnen.", ["Esperamos", "hasta", "que", "deje", "de", "llover."], "dejar → deje.")],
      typische_fehler=["*Cuando llegaré* – nie Futur nach *cuando*: **Cuando llegue**.", "*Cuando llegues* für Gewohnheiten – dann Indikativ: *Cuando llegas …*"],
      denkfrage=("»Ruf mich an, wenn du ankommst.« Ist das Ankommen schon passiert?", ["nein, es liegt in der Zukunft", "ja"], 0)),

    G("g20", "Damit: para que + Subjuntivo", "Zweck mit einer anderen Person.",
      "**para** + Infinitiv kennst du: *Estudio **para aprender**.* (um zu)\n\n"
      "Ist es eine **andere Person**, braucht man **para que + Subjuntivo**:\n- *Te lo explico **para que** lo **entiendas**.* – Ich erkläre es dir, damit du es verstehst.\n"
      "- *Habla despacio **para que** todos te **entiendan**.* – Sprich langsam, damit dich alle verstehen.\n- *Te mando el informe **para que** lo **revises**.*\n\n"
      "Nach *para que* steht **immer** Subjuntivo, auch in der Vergangenheit (dann eine andere Form, die in B2 kommt).\n\n"
      "Ähnlich: ***sin que*** (ohne dass): *Salió **sin que** nadie lo **viera**.* (B2-Form) / *Lo hago **sin que** me lo **pidas**.*\n\n"
      "Fragen nach dem Zweck: ***¿Para qué** …?* – Wozu? (Antwort: *para* …) – nicht verwechseln mit *¿Por qué?* (Warum? Antwort: *porque* …).",
      [("Te lo repito para que no lo olvides.", "Ich wiederhole es, damit du es nicht vergisst."), ("Organizamos una reunión para que todos opinen.", "Wir machen ein Treffen, damit alle ihre Meinung sagen."),
       ("Lo hago para ayudarte.", "Ich mache es, um dir zu helfen."), ("¿Para qué sirve esto?", "Wozu ist das gut?")],
      [L("Te lo explico para que lo ___ (tú, entender).", "entiendas", "entender → entiendas.", de="Ich erkläre es dir, damit du es verstehst."),
       L("Hablo despacio para ___ (ellos, entender) todo.", "que entiendan", "andere Person → para que + Subjuntivo.", de="Ich spreche langsam, damit sie alles verstehen."),
       L("Trabajo para ___ (ganar) dinero.", "ganar", "gleiche Person → Infinitiv.", de="Ich arbeite, um Geld zu verdienen."),
       L("Te dejo las llaves para que ___ (tú, poder) entrar.", "puedas", "poder → puedas.", de="Ich lasse dir die Schlüssel da, damit du hineinkannst."),
       A("»Ich schreibe es auf, damit du es nicht vergisst.«", ["Lo escribo para que no lo olvides.", "Lo escribo para que no lo olvidas."], 0, "para que + Subjuntivo."),
       A("»Wozu brauchst du das?«", ["¿Para qué lo necesitas?", "¿Por qué lo necesitas?"], 0, "Zweck → ¿para qué?"),
       U("Ich gebe dir meine Nummer, damit du mich anrufst.", ["Te doy mi número para que me llames."], "para que + llames."),
       B("Wir verteilen die Aufgaben, damit niemand zu viel arbeitet.", ["Repartimos", "las", "tareas", "para", "que", "nadie", "trabaje", "demasiado."], "para que + Subjuntivo.")],
      typische_fehler=["*para que puedes* – **puedas**.", "*para que yo aprenda* bei gleicher Person – einfacher: **para aprender**."]),

    G("g21", "Offizielle Uhrzeiten, Bruchzahlen und Statistik", "Fahrpläne, Drittel, die Mehrheit.",
      "**Offizielle Uhrzeit** (Fahrpläne, Flughafen, Termine): 24-Stunden-Zählung, Minuten als Zahl:\n"
      "- *18:30 → las dieciocho treinta* / *a las dieciocho horas y treinta minutos*\n- *07:15 → las siete quince*\n- Im Alltag bleibt es bei *las seis y media de la tarde*. Zur Klarheit: ***de la mañana, de la tarde, de la noche***.\n- In Lateinamerika schreibt man oft *6:30 p. m.* (pasado meridiano) und *a. m.*\n\n"
      "**Bruchzahlen**: *la mitad* (½), *un tercio* (⅓), *un cuarto* (¼), *dos tercios*, *tres cuartos*. Ab einem Fünftel: *un quinto, un décimo*, sonst *una de cada cinco personas*.\n\n"
      "**Mengenwörter**: *el doble* (das Doppelte), *el triple*, *la mayoría de* (die meisten), *la minoría*, *casi todos*, *aproximadamente*.\n\n"
      "Nach *la mayoría de* + Mehrzahl steht das Verb meist in der **Mehrzahl**: *La mayoría de los turistas **llegan** en invierno.* (Einzahl *llega* ist auch korrekt.)\n\n"
      "Dezimalzahlen spricht man mit *coma* oder *punto*, je nach Land: *2,5 → dos coma cinco* / *2.5 → dos punto cinco*.",
      [("El tren sale a las dieciséis cuarenta.", "Der Zug fährt um 16:40 ab."), ("Un tercio de la población vive en la capital.", "Ein Drittel der Bevölkerung lebt in der Hauptstadt."),
       ("En temporada alta cuesta el doble.", "In der Hochsaison kostet es das Doppelte."), ("La mayoría de la gente trabaja por la mañana.", "Die meisten Leute arbeiten vormittags.")],
      [L("21:45 → las veintiuna ___", "cuarenta y cinco", "Minuten als Zahl.", de="21:45 Uhr"),
       L("½ → la ___", "mitad", "die Hälfte.", de="die Hälfte"),
       L("¼ → un ___", "cuarto", "ein Viertel.", de="ein Viertel"),
       L("En agosto cuesta el ___. (×2)", "doble", "das Doppelte.", de="Im August kostet es das Doppelte."),
       A("Wie liest man 14:20 offiziell?", ["las catorce veinte", "las dos y veinte de la mañana"], 0, "24 Stunden, Minuten als Zahl."),
       A("»Zwei Drittel der Gäste sind Deutsche.«", ["Dos tercios de los huéspedes son alemanes.", "Dos terceros de los huéspedes son alemanes."], 0, "tercio, nicht tercero."),
       U("Die meisten Touristen kommen im Winter.", ["La mayoría de los turistas llegan en invierno.", "La mayoría de los turistas llega en invierno.", "La mayoría de los turistas vienen en invierno.", "La mayoría de los turistas viene en invierno."], "la mayoría de + Mehrzahl."),
       B("Der Bus fährt um 18:30 ab.", ["El", "autobús", "sale", "a", "las", "dieciocho", "treinta."], "offizielle Uhrzeit.")],
      typische_fehler=["*un tercero* für ⅓ – das ist »der Dritte«. Ein Drittel: **un tercio**.", "*las dieciocho y media* klingt gemischt. Offiziell: *las dieciocho treinta*, im Alltag: *las seis y media*."]),

    G("g22", "Zweifel und Vermutung: no creo que, quizás", "Wenn man sich nicht sicher ist.",
      "Fünfte Regel: **Zweifel, Unsicherheit, Verneinung der Meinung** → Subjuntivo.\n\n"
      "| sicher → Indikativ | unsicher → Subjuntivo |\n|---|---|\n| *Creo que **es** caro.* | *No creo que **sea** caro.* |\n| *Pienso que **tienes** razón.* | *No pienso que **tengas** razón.* |\n| *Estoy seguro de que **viene**.* | *Dudo que **venga**.* |\n| *Es verdad que **llueve**.* | *Es posible que **llueva**.* |\n\n"
      "Merke: **creo que** + Indikativ, **no creo que** + Subjuntivo.\n\n"
      "»Vielleicht« hat drei Formen:\n- **a lo mejor** + Indikativ: *A lo mejor **vamos** mañana.* (umgangssprachlich)\n- **quizás / tal vez** + meist Subjuntivo: *Quizás **vayamos** mañana.* (Mit Indikativ klingt es sicherer.)\n- **puede que** + Subjuntivo: *Puede que **llueva**.*\n\n"
      "Das ist die Ergänzung zu A2, wo stand: verneint kommt später.",
      [("No creo que sea tan difícil.", "Ich glaube nicht, dass es so schwer ist."), ("Dudo que lleguemos a tiempo.", "Ich bezweifle, dass wir pünktlich ankommen."),
       ("Es posible que cancelen el vuelo.", "Es kann sein, dass sie den Flug streichen."), ("A lo mejor nos vemos en la playa.", "Vielleicht sehen wir uns am Strand.")],
      [L("No creo que ___ (ser) verdad.", "sea", "no creo que → Subjuntivo.", de="Ich glaube nicht, dass das stimmt."),
       L("Creo que ___ (ser) verdad.", "es", "creo que → Indikativ.", de="Ich glaube, dass das stimmt."),
       L("Dudo que ___ (haber) sitio.", "haya", "dudar → Subjuntivo.", de="Ich bezweifle, dass Platz ist."),
       L("Es posible que ___ (llover) esta tarde.", "llueva", "es posible que → Subjuntivo.", de="Es kann sein, dass es heute Nachmittag regnet."),
       L("A lo mejor ___ (nosotros, ir) mañana.", "vamos", "a lo mejor → Indikativ.", de="Vielleicht gehen wir morgen."),
       A("»Ich bin sicher, dass er kommt.«", ["Estoy seguro de que viene.", "Estoy seguro de que venga."], 0, "Sicherheit → Indikativ."),
       A("»Vielleicht hast du recht.«", ["Tal vez tengas razón.", "A lo mejor tengas razón."], 0, "tal vez + Subjuntivo; a lo mejor + Indikativ."),
       U("Ich glaube nicht, dass es teuer ist.", ["No creo que sea caro."], "no creo que + sea."),
       B("Es kann sein, dass der Bus spät kommt.", ["Puede", "que", "el", "autobús", "llegue", "tarde."], "puede que + Subjuntivo.")],
      typische_fehler=["*Creo que sea* – bejahte Meinung im Indikativ: **Creo que es**.", "*No creo que es* – verneint: **No creo que sea**."],
      denkfrage=("»Creo que es caro.« Wie sagst du wohl: »Ich glaube nicht, dass es teuer ist«?", ["No creo que es caro.", "No creo que sea caro."], 1)),

    G("g23", "Argumentieren: aunque, por lo tanto, en cambio", "Gründe abwägen, Gegensätze zeigen, Schlüsse ziehen.",
      "Verbindungswörter für eine klare Meinung:\n\n"
      "| Funktion | Wörter |\n|---|---|\n| Gegensatz | **pero, sin embargo, en cambio, a pesar de** |\n| Einräumung | **aunque** (obwohl) |\n| Folge | **por eso, por lo tanto, así que** |\n| Grund | **porque, como, ya que** |\n| Ergänzung | **además, también, incluso** (sogar) |\n| Gliederung | **por un lado … por otro lado, en primer lugar, en resumen** |\n\n"
      "**aunque** mit zwei Bedeutungen:\n- + **Indikativ** = obwohl (Tatsache): *Aunque **es** caro, lo compro.* – Obwohl es teuer ist …\n- + **Subjuntivo** = auch wenn (unsicher oder egal): *Aunque **sea** caro, lo compro.* – Auch wenn es teuer sein sollte …\n\n"
      "**a pesar de** + Nomen oder Infinitiv: *A pesar de la lluvia …* / *A pesar de estar cansado …*\n\n"
      "**así que** (also, sodass) ist im Gespräch sehr häufig: *Estaba cerrado, **así que** nos fuimos.*",
      [("Aunque es caro, vale la pena.", "Obwohl es teuer ist, lohnt es sich."), ("Por un lado es bonito; por otro lado, hay mucho ruido.", "Einerseits ist es schön, andererseits ist es sehr laut."),
       ("Llovía mucho, así que nos quedamos en casa.", "Es regnete stark, also blieben wir zu Hause."), ("A pesar del calor, caminamos tres horas.", "Trotz der Hitze sind wir drei Stunden gelaufen.")],
      [L("___ estaba cansado, salí con mis amigos. (obwohl)", "Aunque", "obwohl → aunque.", de="Obwohl ich müde war, bin ich mit Freunden ausgegangen."),
       L("A pesar ___ la lluvia, fuimos a la playa.", "de", "a pesar de + Nomen.", de="Trotz des Regens sind wir an den Strand gegangen."),
       L("El norte es tranquilo; el este, en ___, es muy turístico.", "cambio", "dagegen → en cambio.", de="Der Norden ist ruhig, der Osten dagegen sehr touristisch."),
       L("Estaba cerrado, así ___ volvimos al hotel.", "que", "also → así que.", de="Es war geschlossen, also sind wir zum Hotel zurück."),
       A("»Auch wenn es regnen sollte, gehen wir.«", ["Aunque llueve, vamos.", "Aunque llueva, vamos."], 1, "Unsicher → Subjuntivo."),
       A("Welches Wort zeigt eine Folge?", ["por lo tanto", "sin embargo", "aunque"], 0, "por lo tanto = daher."),
       U("Einerseits ist es teuer, andererseits ist es sehr bequem.", ["Por un lado es caro; por otro lado, es muy cómodo.", "Por un lado es caro, por otro lado es muy cómodo."], "por un lado … por otro lado."),
       B("Trotz der Hitze sind wir viel gelaufen.", ["A", "pesar", "del", "calor,", "caminamos", "mucho."], "a pesar de + el = del.")],
      typische_fehler=["*a pesar que* – richtig: **a pesar de que** (+ Satz) oder **a pesar de** (+ Nomen)."]),

    G("g24", "ser und estar: Feinheiten", "Wenn sich mit dem Verb die Bedeutung ändert.",
      "Die Grundregel kennst du: *ser* = was etwas ist, *estar* = wie es gerade ist. Auf B1 kommen die Feinheiten:\n\n"
      "**1. Bedeutungswechsel:**\n\n| | ser | estar |\n|---|---|---|\n| rico | reich | lecker |\n| listo | klug | fertig, bereit |\n| aburrido | langweilig | gelangweilt |\n| abierto | aufgeschlossen | geöffnet |\n| malo | schlecht, böse | krank, verdorben |\n| verde | grün (Farbe) | unreif |\n| orgulloso | hochmütig | stolz (auf etwas) |\n\n"
      "**2. Eindruck mit estar**: *¡Qué guapo **estás**!* – Du siehst heute gut aus. (*Eres guapo* – Du bist gutaussehend.) *La sopa **está** salada.* – schmeckt (gerade) salzig.\n\n"
      "**3. Ereignisse mit ser**: Wo eine Veranstaltung **stattfindet**, sagt man mit *ser*: *La fiesta **es** en mi casa.* (Aber: *Mi casa **está** en el centro.*)\n\n"
      "**4. Beruf**: *Es médico* (Beruf) – *Está de médico en un pueblo* (arbeitet gerade als …).",
      [("Esta comida está muy rica.", "Das Essen ist sehr lecker."), ("Es una familia muy rica.", "Das ist eine sehr reiche Familie."),
       ("La boda es en la playa.", "Die Hochzeit findet am Strand statt."), ("Los mangos todavía están verdes.", "Die Mangos sind noch unreif.")],
      [L("La fiesta ___ en casa de Ana.", "es", "Ereignis findet statt → ser.", de="Die Feier ist bei Ana."),
       L("La casa de Ana ___ en el centro.", "está", "Ort eines Gebäudes → estar.", de="Anas Haus ist im Zentrum."),
       L("¡Este pescado ___ riquísimo!", "está", "lecker → estar rico.", de="Dieser Fisch ist superlecker!"),
       L("Tu hija ___ muy lista.", "es", "klug → ser listo.", de="Deine Tochter ist sehr klug."),
       L("La leche ___ mala. No la bebas.", "está", "verdorben → estar malo.", de="Die Milch ist schlecht. Trink sie nicht."),
       A("»Du siehst heute sehr gut aus.«", ["Estás muy guapo hoy.", "Eres muy guapo hoy."], 0, "Eindruck jetzt → estar."),
       A("»Er ist ein langweiliger Mensch.«", ["Es aburrido.", "Está aburrido."], 0, "Eigenschaft → ser."),
       U("Das Konzert findet im Park statt.", ["El concierto es en el parque."], "Ereignis → ser."),
       B("Die Bananen sind noch grün.", ["Los", "plátanos", "todavía", "están", "verdes."], "unreif → estar verde.")],
      typische_fehler=["*La fiesta está en mi casa* – Veranstaltungen finden mit **ser** statt: *La fiesta es en mi casa*.", "*Soy aburrido* sagt, dass man langweilig ist. Gemeint ist meist: **Estoy aburrido**."]),

    G("g25", "Was jemand gesagt hat: indirekte Rede", "Dice que …, dijo que …",
      "**Gegenwart**: Mit *dice que* bleibt alles, nur die Person ändert sich:\n- »Llego tarde.« → ***Dice que llega** tarde.* – Er sagt, er kommt später.\n\n"
      "**Vergangenheit**: Mit *dijo que* rutschen die Zeiten eine Stufe zurück:\n\n"
      "| direkt | indirekt (dijo que …) |\n|---|---|\n| Präsens: *»Estoy cansado.«* | imperfecto: *… **estaba** cansado.* |\n| indefinido / perfecto: *»Perdí el bus.«* | pluscuamperfecto: *… **había perdido** el bus.* |\n| Futur: *»Vendré mañana.«* | Konditional: *… **vendría** al día siguiente.* |\n| ir a: *»Voy a llamar.«* | *… **iba a** llamar.* |\n\n"
      "Zeit- und Ortsangaben passen sich an: *hoy → ese día, mañana → al día siguiente, aquí → allí*.\n\n"
      "**Aufforderungen** werden zu **que + Subjuntivo**: »¡Llámame!« → *Dice **que lo llames**.* – Er sagt, du sollst ihn anrufen.\n\n"
      "Im Alltag hält man es locker: *Me dijo que llega tarde* (Präsens) ist üblich, wenn es noch gilt.",
      [("Carmen dice que no puede venir.", "Carmen sagt, dass sie nicht kommen kann."), ("Me dijo que estaba enfermo.", "Er sagte mir, dass er krank sei."),
       ("Dijo que vendría a las ocho.", "Sie sagte, sie würde um acht kommen."), ("Dice que lo llames.", "Er sagt, du sollst ihn anrufen.")],
      [L("»Estoy cansado.« → Dijo que ___ cansado.", "estaba", "Präsens → imperfecto.", de="Er sagte, dass er müde sei."),
       L("»Vendré mañana.« → Dijo que ___ al día siguiente.", "vendría", "Futur → Konditional.", de="Er sagte, er würde am nächsten Tag kommen."),
       L("»Perdí la llave.« → Dijo que ___ perdido la llave.", "había", "indefinido → pluscuamperfecto.", de="Er sagte, dass er den Schlüssel verloren habe."),
       L("»Llámame.« → Dice que lo ___.", "llames", "Aufforderung → que + Subjuntivo.", de="Er sagt, du sollst ihn anrufen."),
       A("»Llego a las seis.« → Carmen dice que …", ["llega a las seis.", "llegaba a las seis."], 0, "dice que → Zeit bleibt."),
       A("»Voy a cocinar.« → Dijo que …", ["iba a cocinar.", "va a cocinar.", "Beides ist möglich."], 2, "Formell: iba a. Im Alltag auch va a, wenn es noch gilt."),
       U("Sie sagte, dass sie keine Zeit habe.", ["Dijo que no tenía tiempo.", "Me dijo que no tenía tiempo."], "tener → tenía."),
       B("Er sagt, du sollst ihm das Foto schicken.", ["Dice", "que", "le", "mandes", "la", "foto."], "Aufforderung → mandes.")],
      typische_fehler=["*Me dijo que viene mañana* (über ein vergangenes »morgen«) – sauber: *Me dijo que **vendría al día siguiente***."]),

    G("g26", "Indirekte Fragen: no sé dónde, me preguntó si", "Fragen im Nebensatz.",
      "Fragewörter behalten im Nebensatz ihren **Akzent**:\n- *¿Dónde está?* → *No sé **dónde** está.* – Ich weiß nicht, wo es ist.\n- *¿Cuánto cuesta?* → *¿Sabe **cuánto** cuesta?* – Wissen Sie, wie viel es kostet?\n- *¿A qué hora abre?* → *Voy a averiguar **a qué hora** abre.*\n\n"
      "Ja-Nein-Fragen werden mit **si** (ob, ohne Akzent) eingeleitet:\n- *¿Tienes tiempo?* → *Me preguntó **si** tenía tiempo.* – Er fragte mich, ob ich Zeit habe.\n\n"
      "Höflich fragen ist mit indirekten Fragen leichter:\n- ***¿Sabe usted dónde** está la parada?* – Wissen Sie, wo die Haltestelle ist?\n- ***¿Me podría decir cuánto** cuesta?* – Könnten Sie mir sagen, wie viel es kostet?\n- ***No entiendo qué** necesito.* – Ich verstehe nicht, was ich brauche.\n\n"
      "Wortstellung: Das Verb folgt meist direkt auf das Fragewort: *No sé dónde **está** la oficina* (nicht wie im Deutschen ans Ende).",
      [("No sé dónde está la oficina.", "Ich weiß nicht, wo das Büro ist."), ("¿Sabe usted a qué hora abre?", "Wissen Sie, wann es öffnet?"),
       ("Me preguntó si tenía visa.", "Er fragte mich, ob ich ein Visum habe."), ("¿Me podría decir cuánto cuesta?", "Könnten Sie mir sagen, wie viel es kostet?")],
      [L("No sé ___ está el baño. (wo)", "dónde", "Fragewort behält den Akzent.", de="Ich weiß nicht, wo die Toilette ist."),
       L("Me preguntó ___ tenía pasaporte. (ob)", "si", "ob → si, ohne Akzent.", de="Er fragte mich, ob ich einen Pass habe."),
       L("¿Sabe ___ cuesta el formulario? (wie viel)", "cuánto", "Akzent bleibt.", de="Wissen Sie, wie viel das Formular kostet?"),
       L("No entiendo ___ quiere. (was)", "qué", "was → qué mit Akzent.", de="Ich verstehe nicht, was er will."),
       A("»Wissen Sie, wo die Haltestelle ist?«", ["¿Sabe dónde está la parada?", "¿Sabe donde la parada está?"], 0, "Akzent, Verb direkt danach."),
       A("»Ich weiß nicht, ob ich Zeit habe.«", ["No sé si tengo tiempo.", "No sé sí tengo tiempo."], 0, "ob = si ohne Akzent."),
       U("Könnten Sie mir sagen, wo die Einwanderungsbehörde ist?", ["¿Me podría decir dónde está la oficina de migración?"], "¿Me podría decir dónde …?"),
       B("Ich finde heraus, wann der Bus fährt.", ["Voy", "a", "averiguar", "a", "qué", "hora", "sale", "el", "autobús."], "a qué hora + Verb.")],
      typische_fehler=["*No sé donde está* – das Fragewort behält den Akzent: **dónde**.", "*Me preguntó sí …* – »ob« ist **si** ohne Akzent."]),

    G("g27", "Relativsätze mit Präposition", "en el que, con quien, lo cual, cuyo.",
      "Steht vor dem Relativpronomen eine **Präposition**, sagt man meist **el que / la que / los que / las que** (angepasst an das Nomen):\n\n"
      "- *la casa **en la que** vivo* – das Haus, in dem ich wohne (auch: *donde vivo*)\n- *el amigo **con el que** viajo* – der Freund, mit dem ich reise\n- *los documentos **de los que** te hablé* – die Dokumente, von denen ich dir erzählt habe\n\n"
      "Bei Personen auch **quien / quienes**: *la persona **con quien** tienes que hablar*.\n\n"
      "**lo que / lo cual** bezieht sich auf einen **ganzen Satz**: *Hay inversor, **lo cual** es muy práctico.* – …, was sehr praktisch ist.\n\n"
      "**cuyo / cuya / cuyos / cuyas** = dessen, deren. Es passt sich an das **folgende** Nomen an: *la señora **cuya casa** alquilamos* – die Frau, deren Haus wir mieten. Im Gespräch eher selten, in Texten häufig.\n\n"
      "Wichtig: Die Präposition steht **vor** dem Relativpronomen, nie am Satzende wie im Englischen.",
      [("Es el apartamento en el que vivía.", "Das ist die Wohnung, in der ich wohnte."), ("La chica con quien hablé es la dueña.", "Das Mädchen, mit dem ich gesprochen habe, ist die Eigentümerin."),
       ("Tiene planta eléctrica, lo cual es importante.", "Es hat einen Generator, was wichtig ist."), ("Es el vecino cuyo perro ladra toda la noche.", "Das ist der Nachbar, dessen Hund die ganze Nacht bellt.")],
      [L("La casa en ___ que vivo es pequeña.", "la", "casa weiblich → en la que.", de="Das Haus, in dem ich wohne, ist klein."),
       L("El hotel en el ___ dormimos es barato.", "que", "en el que.", de="Das Hotel, in dem wir schlafen, ist günstig."),
       L("La persona con ___ tienes que hablar es el portero. (Person)", "quien", "Person → con quien.", de="Die Person, mit der du sprechen musst, ist der Pförtner."),
       L("Llegó tarde, lo ___ me molestó.", "cual", "bezieht sich auf den Satz → lo cual.", de="Er kam zu spät, was mich geärgert hat."),
       L("Es la señora ___ casa alquilamos.", "cuya", "casa weiblich → cuya.", de="Das ist die Frau, deren Haus wir mieten."),
       A("»die Freunde, mit denen ich reise«", ["los amigos con los que viajo", "los amigos que viajo con"], 0, "Präposition vor dem Pronomen."),
       U("Das ist das Restaurant, von dem ich dir erzählt habe.", ["Es el restaurante del que te hablé.", "Este es el restaurante del que te hablé."], "de + el que = del que."),
       B("Die Wohnung, in der wir wohnen, hat einen Balkon.", ["El", "apartamento", "en", "el", "que", "vivimos", "tiene", "balcón."], "en el que.")],
      typische_fehler=["*la casa que vivo en* – die Präposition steht vorn: **la casa en la que vivo**.", "*cuyo* passt sich an das Folgende an: *el señor **cuya** casa* (casa ist weiblich)."]),

    G("g28", "Jemand, irgendein, alle: Indefinitpronomen", "alguien, algún, cualquier, otro, todo.",
      "Die wichtigsten Wörter für unbestimmte Mengen und Personen, mit ihrem Gegenteil:\n\n"
      "| bejaht | verneint |\n|---|---|\n| **algo** (etwas) | **nada** |\n| **alguien** (jemand) | **nadie** |\n| **algún / alguna** (irgendein) | **ningún / ninguna** |\n| **siempre** | **nunca** |\n| **también** | **tampoco** |\n\n"
      "**algún / ningún** verlieren das -o vor männlichen Nomen: *¿Hay **algún** taller?* – *No hay **ningún** taller.*\n\n"
      "**cualquier** (irgendein beliebiges) vor dem Nomen, **cualquiera** danach oder allein: *a **cualquier** hora* – jederzeit; *un día **cualquiera***.\n\n"
      "**otro / otra** ohne Artikel *un*: ***otro** café* (noch ein Kaffee), nie *un otro*.\n\n"
      "**todo**: *todo el día* (den ganzen Tag), *todos los días* (jeden Tag), *todo el mundo* (alle Leute, mit Verb in Einzahl: *todo el mundo **sabe***).\n\n"
      "**cada** (jede/r einzelne) ist unveränderlich: *cada día, cada uno, cada persona*.",
      [("¿Alguien sabe dónde hay un taller?", "Weiß jemand, wo es eine Werkstatt gibt?"), ("Puede llamar a cualquier hora.", "Sie können jederzeit anrufen."),
       ("Necesitamos otra rueda.", "Wir brauchen noch ein Rad."), ("Todo el mundo me ayudó.", "Alle haben mir geholfen.")],
      [L("¿Hay ___ gasolinera cerca? (irgendeine)", "alguna", "gasolinera weiblich → alguna.", de="Gibt es irgendeine Tankstelle in der Nähe?"),
       L("No hay ___ taller abierto. (kein)", "ningún", "vor männlichem Nomen → ningún.", de="Es gibt keine offene Werkstatt."),
       L("Puede venir a ___ hora. (jederzeit)", "cualquier", "vor dem Nomen → cualquier.", de="Sie können jederzeit kommen."),
       L("¿Me trae ___ cerveza? (noch ein)", "otra", "ohne un: otra.", de="Bringen Sie mir noch ein Bier?"),
       L("Todo el mundo lo ___ (saber).", "sabe", "todo el mundo → Einzahl.", de="Alle wissen es."),
       A("»Ist jemand da?«", ["¿Hay alguien?", "¿Hay algo?", "¿Hay nadie?"], 0, "jemand → alguien."),
       A("»noch ein Kaffee«", ["otro café", "un otro café"], 0, "Nie un otro."),
       U("Jeder zahlt sein Essen.", ["Cada uno paga su comida.", "Cada uno paga lo suyo."], "cada uno + Einzahl."),
       B("Wir haben den ganzen Tag gewartet.", ["Esperamos", "todo", "el", "día."], "todo el día.")],
      typische_fehler=["*un otro* – im Spanischen steht **otro** ohne *un*.", "*Todo el mundo saben* – Einzahl: **sabe**."]),

    G("g29", "Verkleinerung: -ito, -ita", "cafecito, ahorita, un momentito – Wärme und Höflichkeit.",
      "Lateinamerika liebt die Verkleinerungsform. Sie macht etwas **klein**, aber vor allem **freundlich, höflich oder zärtlich**:\n\n"
      "- *un café → un **cafecito*** – ein Käffchen (Einladung, nicht unbedingt klein)\n- *un momento → un **momentito*** – ein Momentchen (höflich)\n- *ahora → **ahorita*** – gleich (siehe unten!)\n- *cerca → **cerquita*** – ganz nah\n- *poco → **poquito*** (kennst du aus A1)\n\n"
      "Bildung:\n- Wörter auf -o/-a: Vokal weg, **-ito/-ita**: *casa → casita, perro → perrito*\n- Auf -e, -n, -r: **-cito/-cita**: *café → cafecito, pan → pancito, mujer → mujercita*\n- Schreibweise: *c → qu* vor i (*poco → poquito, chica → chiquita*), *g → gu* (*amigo → amiguito*), *z → c* (*taza → tacita*)\n\n"
      "**ahorita** heißt je nach Land »sofort« oder »gleich irgendwann«. *Ahorita vengo* kann fünf Minuten oder eine Stunde bedeuten. Bei Wichtigem nachfragen: *¿En cuántos minutos?*\n\n"
      "Du musst sie nicht selbst benutzen, aber du wirst sie ständig hören – und sie klingen herzlich.",
      [("¿Te tomas un cafecito?", "Trinkst du ein Käffchen mit?"), ("Un momentito, por favor.", "Einen kleinen Moment bitte."),
       ("La playa está cerquita.", "Der Strand ist ganz nah."), ("Ahorita te llamo.", "Ich rufe dich gleich an.")],
      [L("casa → ___", "casita", "-a → -ita.", de="Häuschen"),
       L("café → ___", "cafecito", "-é → -cito.", de="Käffchen"),
       L("poco → ___", "poquito", "c → qu vor i.", de="ein kleines bisschen"),
       L("ahora → ___", "ahorita", "-a → -ita.", de="gleich, sofort"),
       A("Was kann »ahorita« bedeuten?", ["sofort oder gleich irgendwann", "gestern", "nie"], 0, "Je nach Land und Situation."),
       A("Verkleinerung von »amigo«?", ["amiguito", "amigito"], 0, "g → gu vor i."),
       U("Einen kleinen Moment, bitte.", ["Un momentito, por favor."], "momento → momentito."),
       B("Das Hotel ist ganz in der Nähe.", ["El", "hotel", "está", "cerquita."], "cerca → cerquita.")],
      typische_fehler=["*cafeíto* – nach -e kommt **-cito**: *cafecito*.", "»ahorita« als feste Uhrzeit verstehen – bei Wichtigem nachfragen."]),

    G("g30", "Verlauf: ir, andar, seguir + -ando", "Nach und nach, ständig, immer noch.",
      "*estar + -ando* kennst du aus A1 (gerade dabei). Andere Hilfsverben geben dem Verlauf eine Färbung:\n\n"
      "| | Bedeutung | Beispiel |\n|---|---|---|\n| **estar** + -ando | gerade | *Estoy comiendo.* |\n| **ir** + -ando | nach und nach, allmählich | *Voy conociendo el país.* – Ich lerne das Land nach und nach kennen. |\n"
      "| **seguir** + -ando | immer noch, weiterhin | *Sigue lloviendo.* (A2) |\n| **llevar** + Zeit + -ando | seit (Dauer) | *Llevo un año estudiando.* |\n| **andar** + -ando | ständig, herum- (umgangssprachlich) | *Anda diciendo que …* – Er erzählt überall herum, dass … |\n\n"
      "Unregelmäßige -ando-Formen zur Erinnerung: *leer → leyendo, ir → yendo, oír → oyendo, decir → diciendo, dormir → durmiendo, pedir → pidiendo, seguir → siguiendo*.\n\n"
      "Pronomen können vorn stehen oder angehängt werden: *Lo voy entendiendo* = *Voy entendiéndolo* (mit Akzent).",
      [("Poco a poco voy entendiendo más.", "Nach und nach verstehe ich mehr."), ("Seguimos viajando hacia el sur.", "Wir reisen weiter nach Süden."),
       ("Ando buscando un hostal barato.", "Ich bin auf der Suche nach einem günstigen Hostel."), ("Llevo dos meses viajando.", "Ich bin seit zwei Monaten unterwegs.")],
      [L("Poco a poco ___ (ir, yo) aprendiendo.", "voy", "ir + -ando = nach und nach.", de="Nach und nach lerne ich dazu."),
       L("¿___ (seguir, tú) viviendo en Hamburgo?", "Sigues", "seguir → sigues.", de="Wohnst du immer noch in Hamburg?"),
       L("Llevo tres semanas ___ (viajar).", "viajando", "llevar + Zeit + -ando.", de="Ich bin seit drei Wochen unterwegs."),
       L("Sigue ___ (dormir).", "durmiendo", "dormir → durmiendo.", de="Er schläft immer noch."),
       A("»Ich lerne die Leute nach und nach kennen.«", ["Voy conociendo a la gente.", "Estoy conociendo a la gente.", "Beides ist möglich."], 2, "ir betont das Allmähliche."),
       A("-ando-Form von »leer«?", ["leyendo", "leiendo"], 0, "Zwischen Vokalen wird i zu y."),
       U("Es regnet immer noch.", ["Sigue lloviendo."], "seguir + lloviendo."),
       B("Ich bin seit einem Monat auf Reisen.", ["Llevo", "un", "mes", "viajando."], "llevar + Zeit + -ando.")],
      typische_fehler=["*Sigo a vivir aquí* – nach *seguir* die -ando-Form: **Sigo viviendo aquí**."]),
]
