# A2 Grammatik, Themen 1 bis 15 (Kapitel 1 bis 5).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g01", "Vergangenheit: alle Formen der regelmäßigen Verben", "pretérito indefinido für abgeschlossene Ereignisse.",
      "In A1 hast du *llegué* und *perdí* kennengelernt. Jetzt kommen alle Personen dazu.\n\n"
      "| | -ar: hablar | -er: comer | -ir: vivir |\n|---|---|---|---|\n"
      "| yo | habl**é** | com**í** | viv**í** |\n| tú | habl**aste** | com**iste** | viv**iste** |\n"
      "| él / ella / usted | habl**ó** | comi**ó** | vivi**ó** |\n| nosotros | habl**amos** | com**imos** | viv**imos** |\n"
      "| ellos / ustedes | habl**aron** | comi**eron** | vivi**eron** |\n\n"
      "-er und -ir haben dieselben Endungen. Die *nosotros*-Form ist bei -ar und -ir gleich wie im Präsens; ob gestern oder heute gemeint ist, zeigt der Zusammenhang.\n\n"
      "Wann? Für Ereignisse, die abgeschlossen sind: *ayer, anoche, el lunes pasado, en 2020*. Im Deutschen sagt man dafür meistens »ich habe … gemacht«. In Lateinamerika nimmt man hier fast immer diese Form.\n\n"
      "Rechtschreibung bei *yo*: *llegar → lle**gu**é, buscar → bus**qu**é, empezar → empe**c**é*. Der Laut bleibt gleich, nur die Schreibung ändert sich.",
      [("Ayer visité el centro.", "Gestern habe ich das Zentrum besichtigt."), ("¿Comiste en la playa?", "Hast du am Strand gegessen?"),
       ("Mis amigos llegaron anoche.", "Meine Freunde sind gestern Abend angekommen."), ("Vivimos dos años en México.", "Wir haben zwei Jahre in Mexiko gelebt.")],
      [L("Ayer yo ___ (caminar) por la playa.", "caminé", "yo, -ar → -é.", de="Gestern bin ich am Strand spazieren gegangen."),
       L("¿___ (tú, descansar) bien?", "Descansaste", "tú, -ar → -aste.", de="Hast du dich gut ausgeruht?"),
       L("Carmen ___ (comer) pescado.", "comió", "ella, -er → -ió.", de="Carmen hat Fisch gegessen."),
       L("Anoche nosotros ___ (bailar) mucho.", "bailamos", "nosotros, -ar → -amos.", de="Gestern Abend haben wir viel getanzt."),
       L("Los turistas ___ (llegar) tarde.", "llegaron", "ellos, -ar → -aron.", de="Die Touristen sind spät angekommen."),
       L("Yo ___ (buscar) el hotel una hora.", "busqué", "buscar: c wird vor é zu qu.", de="Ich habe eine Stunde das Hotel gesucht."),
       A("Was heißt »habló«?", ["ich spreche", "er/sie hat gesprochen", "ich sprach"], 1, "Endung -ó mit Akzent = er/sie/Sie."),
       U("Wir haben Luis im Hotel kennengelernt.", ["Conocimos a Luis en el hotel."], "conocer, nosotros → conocimos. Vor Personen steht a."),
       B("Hast du gestern viele Fotos gemacht?", ["¿Sacaste", "muchas", "fotos", "ayer?"], "sacar, tú → sacaste.")],
      typische_fehler=["*hablo* (ich spreche) und *habló* (er sprach) verwechseln: Der Akzent entscheidet. Beim Sprechen die letzte Silbe betonen.",
                       "*Ayer he comido* ist in Lateinamerika ungewöhnlich. Mit *ayer* immer: *Ayer comí*."],
      denkfrage=("»comí« heißt »ich habe gegessen«. Was heißt wohl »comimos«?", ["wir haben gegessen", "ihr habt gegessen"], 0)),

    G("g02", "Vergangenheit: ser, ir, estar, tener, hacer", "Die wichtigsten unregelmäßigen Formen.",
      "Die häufigsten Verben sind in der Vergangenheit unregelmäßig. Es lohnt sich, sie als ganze Formen zu lernen.\n\n"
      "| | ser / ir | estar | tener | hacer |\n|---|---|---|---|---|\n"
      "| yo | **fui** | **estuve** | **tuve** | **hice** |\n| tú | **fuiste** | **estuviste** | **tuviste** | **hiciste** |\n"
      "| él / ella / usted | **fue** | **estuvo** | **tuvo** | **hizo** |\n| nosotros | **fuimos** | **estuvimos** | **tuvimos** | **hicimos** |\n"
      "| ellos / ustedes | **fueron** | **estuvieron** | **tuvieron** | **hicieron** |\n\n"
      "**ser** und **ir** haben genau dieselben Formen. Der Satz zeigt, was gemeint ist:\n- *Fui a la playa.* – Ich ging an den Strand. (ir, mit *a*)\n- *Fue increíble.* – Es war unglaublich. (ser)\n\n"
      "Diese Formen tragen **keinen Akzent**: *fui, fue, hice, hizo, tuvo*.\n\n"
      "Für Urteile über ein vergangenes Erlebnis nimmt man *fue*: *¿Qué tal el viaje? – Fue muy bonito.*",
      [("Fuimos a Cusco en autobús.", "Wir sind mit dem Bus nach Cusco gefahren."), ("El viaje fue largo.", "Die Reise war lang."),
       ("Estuve tres días en la capital.", "Ich war drei Tage in der Hauptstadt."), ("Tuvimos mucha suerte con el tiempo.", "Wir hatten viel Glück mit dem Wetter."),
       ("¿Qué hiciste ayer?", "Was hast du gestern gemacht?")],
      [L("Ayer ___ a la playa. (yo, ir)", "fui", "ir, yo → fui.", de="Gestern bin ich an den Strand gegangen."),
       L("La fiesta ___ genial. (ser)", "fue", "ser, es → fue.", de="Die Feier war toll."),
       L("¿Dónde ___ anoche? (tú, estar)", "estuviste", "estar, tú → estuviste.", de="Wo warst du gestern Abend?"),
       L("El vuelo ___ dos horas de retraso. (tener)", "tuvo", "tener, er/es → tuvo.", de="Der Flug hatte zwei Stunden Verspätung."),
       L("¿Qué ___ ustedes el domingo? (hacer)", "hicieron", "hacer, ustedes → hicieron.", de="Was haben Sie am Sonntag gemacht?"),
       A("»Fue a la playa.« Welches Verb steckt dahinter?", ["ser", "ir"], 1, "Mit »a« + Ziel → ir: Er/sie ging an den Strand."),
       A("»Fue muy bonito.« Welches Verb steckt dahinter?", ["ser", "ir"], 0, "Ein Urteil (war schön) → ser."),
       U("Wie war die Reise? – Sie war sehr lang.", ["¿Qué tal el viaje? – Fue muy largo.", "¿Cómo fue el viaje? – Fue muy largo."], "Urteil über die Reise → fue."),
       B("Wir waren zwei Wochen auf der Insel.", ["Estuvimos", "dos", "semanas", "en", "la", "isla."], "Aufenthalt an einem Ort → estar → estuvimos.")],
      typische_fehler=["*fuí* oder *hizó* mit Akzent schreiben. Diese unregelmäßigen Formen haben nie einen Akzent.",
                       "*hizo* wird mit z geschrieben (nicht *hico*), damit es »iso« klingt."],
      denkfrage=("»Fui a la playa« und »Fui muy feliz«. Was meinst du?", ["Beide Male dasselbe Verb", "Zwei verschiedene Verben mit gleicher Form"], 1)),

    G("g03", "Wann war das? Zeitangaben der Vergangenheit", "ayer, anoche, pasado, hace … – und hace bei Zeiträumen.",
      "Diese Wörter zeigen fast immer: Jetzt kommt das *indefinido*.\n\n"
      "- **ayer** (gestern), **anteayer** (vorgestern), **anoche** (gestern Abend)\n"
      "- **el lunes / el mes / el año pasado** – letzten Montag, letzten Monat, letztes Jahr\n- **la semana pasada** – letzte Woche (*pasada*, weil *semana* weiblich ist)\n"
      "- **en 2019, en mayo** – im Jahr 2019, im Mai\n\n"
      "**hace + Zeitraum** heißt »vor«: *Llegué **hace** tres días.* – Ich bin vor drei Tagen angekommen. Achtung: Die Reihenfolge ist umgekehrt wie im Deutschen. Erst *hace*, dann die Zeit.\n\n"
      "Fragen: **¿Cuándo…?** – Wann? **¿Hace cuánto…?** – Wie lange ist es her?\n\n"
      "Gut zum Erzählen: **primero** (zuerst), **luego / después** (dann), **de repente** (plötzlich).",
      [("Llegué hace una semana.", "Ich bin vor einer Woche angekommen."), ("El año pasado fui a Cuba.", "Letztes Jahr war ich in Kuba."),
       ("Anoche cenamos tarde.", "Gestern Abend haben wir spät gegessen."), ("¿Hace cuánto llegaste?", "Wie lange bist du schon hier?")],
      [L("Llegamos ___ dos días.", "hace", "vor + Zeitraum → hace.", de="Wir sind vor zwei Tagen angekommen."),
       L("La semana ___ visité Santiago.", "pasada", "semana ist weiblich → pasada.", de="Letzte Woche habe ich Santiago besucht."),
       L("El año ___ estuve en Colombia.", "pasado", "año ist männlich → pasado.", de="Letztes Jahr war ich in Kolumbien."),
       A("»vor drei Tagen«", ["tres días hace", "hace tres días", "antes tres días"], 1, "hace steht vor dem Zeitraum."),
       A("»gestern Abend«", ["anoche", "anteayer", "ayer noche"], 0, "anoche = gestern Abend / letzte Nacht."),
       U("Ich bin vor einem Monat angekommen.", ["Llegué hace un mes."], "hace un mes, Verb im indefinido."),
       B("Wann bist du angekommen?", ["¿Cuándo", "llegaste?"], "¿Cuándo? + indefinido.")],
      typische_fehler=["*Hace tres días que llegué* ist auch richtig, aber für den Anfang reicht: *Llegué hace tres días.*",
                       "*la semana pasado* – das Adjektiv passt sich an: *la semana pasada*."]),

    G("g04", "Vergleiche: más que, tan como, mejor", "Größer, teurer, so gut wie.",
      "Im Deutschen hängt man -er an (größer). Im Spanischen setzt man **más** davor:\n\n"
      "- **más** + Adjektiv + **que**: *El apartamento es **más** caro **que** el hotel.* – teurer als\n"
      "- **menos** + Adjektiv + **que**: *Es **menos** caro.* – weniger teuer\n"
      "- **tan** + Adjektiv + **como**: *Es **tan** grande **como** la otra.* – so groß wie\n\n"
      "Vier Sonderformen ohne *más*:\n\n| | |\n|---|---|\n| bueno → **mejor** | besser |\n| malo → **peor** | schlechter |\n| grande (Alter) → **mayor** | älter |\n| pequeño (Alter) → **menor** | jünger |\n\n"
      "Mit Nomen: **tanto / tanta / tantos / tantas … como**: *No hay tantos turistas como en verano.* – nicht so viele Touristen wie im Sommer.\n\n"
      "Das Adjektiv passt sich weiter an: *La casa es más bonit**a** que el apartamento.*",
      [("Este apartamento es más grande que el otro.", "Diese Wohnung ist größer als die andere."), ("La playa es mejor que la piscina.", "Der Strand ist besser als der Pool."),
       ("Mi hermana es mayor que yo.", "Meine Schwester ist älter als ich."), ("La cocina es tan pequeña como el baño.", "Die Küche ist so klein wie das Bad.")],
      [L("El hotel es ___ caro que el apartamento.", "más", "teurer → más … que.", de="Das Hotel ist teurer als die Wohnung."),
       L("La casa es tan bonita ___ la otra.", "como", "tan … como.", de="Das Haus ist so schön wie das andere."),
       L("Este barrio es ___ que el centro. (besser)", "mejor", "bueno → mejor, nie *más bueno*.", de="Dieses Viertel ist besser als das Zentrum."),
       L("El ruido aquí es ___ que en la calle principal. (schlechter, schlimmer)", "peor", "malo → peor.", de="Der Lärm hier ist schlimmer als an der Hauptstraße."),
       A("»Mein Bruder ist jünger als ich.«", ["Mi hermano es más joven que yo.", "Mi hermano es menor que yo.", "Beides ist richtig."], 2, "Beides geht. menor ist bei Geschwistern üblich."),
       U("Die Wohnung ist billiger als das Hotel.", ["El apartamento es más barato que el hotel.", "El apartamento es menos caro que el hotel."], "más barato que."),
       B("Die Küche ist so groß wie das Wohnzimmer.", ["La", "cocina", "es", "tan", "grande", "como", "la", "sala."], "tan … como.")],
      typische_fehler=["*más bueno* und *más malo* hört man umgangssprachlich, korrekt ist **mejor** und **peor**.",
                       "*tan … que* statt **tan … como**: Nach *tan* kommt *como*."],
      denkfrage=("»más caro que« heißt »teurer als«. Was heißt wohl »más grande que«?", ["größer als", "am größten"], 0)),

    G("g05", "Verneinung: nada, nadie, nunca, ninguno", "Die doppelte Verneinung ist richtig.",
      "Im Spanischen verneint man oft **doppelt** – das ist korrekt und ganz normal:\n\n"
      "- *No hay **nada**.* – Es gibt nichts.\n- *No hay **nadie**.* – Es ist niemand da.\n- *No cierro **nunca** la ventana.* – Ich mache das Fenster nie zu.\n- *No hay **ninguna** toalla.* – Es gibt kein einziges Handtuch.\n\n"
      "Regel: Steht das Verneinungswort **hinter** dem Verb, braucht es **no** davor. Steht es **vor** dem Verb, fällt *no* weg:\n- *No viene nadie.* = *Nadie viene.*\n- *No voy nunca.* = *Nunca voy.*\n\n"
      "**ninguno** passt sich an: *ningún problema* (vor männlichem Nomen ohne -o), *ninguna toalla*.\n\n"
      "**también** (auch) – **tampoco** (auch nicht):\n- *Yo también.* – Ich auch.\n- *Yo tampoco.* – Ich auch nicht.",
      [("No necesito nada.", "Ich brauche nichts."), ("Nadie habla inglés aquí.", "Niemand spricht hier Englisch."),
       ("No hay ningún enchufe en el baño.", "Im Bad gibt es keine Steckdose."), ("No me gusta el ruido. – A mí tampoco.", "Ich mag den Lärm nicht. – Ich auch nicht.")],
      [L("No hay ___ en la recepción. (niemand)", "nadie", "Person → nadie.", de="An der Rezeption ist niemand."),
       L("No tengo ___ que hacer. (nichts)", "nada", "Sache → nada.", de="Ich habe nichts zu tun."),
       L("No hay ___ problema.", "ningún", "Vor männlichem Nomen: ningún.", de="Kein Problem."),
       L("La luz no funciona y el ventilador ___.", "tampoco", "auch nicht → tampoco.", de="Das Licht geht nicht und der Ventilator auch nicht."),
       A("Was ist richtig?", ["No viene nadie.", "Viene nadie.", "No nadie viene."], 0, "nadie hinter dem Verb → no davor."),
       A("»Ich bin nie müde.«", ["Nunca estoy cansado.", "No nunca estoy cansado."], 0, "nunca vor dem Verb → kein no."),
       U("Es fehlt nichts.", ["No falta nada."], "no + Verb + nada."),
       B("Ich gehe nie an den Strand.", ["Nunca", "voy", "a", "la", "playa."], "nunca am Anfang, kein no.")],
      typische_fehler=["*Tengo nada* – es fehlt das *no*: **No tengo nada.**", "*Yo también no* – richtig ist **Yo tampoco**."],
      denkfrage=("Was meinst du: Ist »No hay nada« (wörtlich: »Es gibt nicht nichts«) richtiges Spanisch?", ["Ja, so sagt man das", "Nein, das ist doppelt"], 0)),

    G("g06", "Der Superlativ: der beste, sehr schön", "el más …, lo mejor und -ísimo.",
      "Den höchsten Grad bildet man mit **Artikel + más + Adjektiv**:\n\n"
      "- *Es **la** playa **más** bonita **del** país.* – der schönste Strand des Landes\n- *Es **el** barrio **más** tranquilo **de** la ciudad.* – das ruhigste Viertel der Stadt\n\n"
      "»des / der« heißt hier **de** (nicht *en*).\n\n"
      "Sonderformen: **el mejor, la mejor** (der/die beste), **el peor** (der schlechteste). *Es el mejor restaurante del barrio.*\n\n"
      "**-ísimo** heißt »sehr, äußerst«: *caro → car**ísimo**, bueno → buen**ísimo**, rico → ri**quísimo***. Es passt sich an: *la playa es bonit**ísima***.\n\n"
      "**lo mejor / lo más …** = »das Beste / das …ste« an einer Sache: *Lo mejor del barrio es la tranquilidad.*",
      [("Es el edificio más antiguo de la ciudad.", "Es ist das älteste Gebäude der Stadt."), ("Este es el mejor café del barrio.", "Das ist der beste Kaffee im Viertel."),
       ("La comida está riquísima.", "Das Essen ist superlecker."), ("Lo más importante es la seguridad.", "Das Wichtigste ist die Sicherheit.")],
      [L("Es la playa más famosa ___ país.", "del", "des Landes → de + el = del.", de="Es ist der berühmteste Strand des Landes."),
       L("Es ___ mejor hotel de la zona.", "el", "hotel ist männlich → el mejor.", de="Es ist das beste Hotel der Gegend."),
       L("La piña está ___ (dulce, mit -ísimo).", "dulcísima", "dulce → dulcísimo, weiblich → dulcísima.", de="Die Ananas ist sehr süß."),
       A("»die lauteste Bar im Viertel«", ["el bar más ruidoso del barrio", "el bar más ruidoso en el barrio"], 0, "Nach dem Superlativ steht de."),
       A("»Das Beste an der Reise …«", ["Lo mejor del viaje …", "El mejor del viaje …"], 0, "Das Beste an einer Sache → lo mejor."),
       U("Das ist das teuerste Restaurant der Stadt.", ["Es el restaurante más caro de la ciudad.", "Este es el restaurante más caro de la ciudad."], "el … más caro de."),
       B("Sie ist die beste Köchin der Familie.", ["Es", "la", "mejor", "cocinera", "de", "la", "familia."], "la mejor + Nomen + de.")],
      typische_fehler=["*el más bueno* statt **el mejor**.", "*la playa más bonita en el país* – nach dem Superlativ: **del** país."]),

    G("g07", "Mengen und Maße", "un kilo de, medio, demasiado, bastante.",
      "Nach Mengenangaben steht immer **de** – auch wo im Deutschen nichts steht:\n\n"
      "- *un kilo **de** tomates* – ein Kilo Tomaten\n- *una libra **de** arroz* – ein Pfund Reis\n- *una botella **de** agua* – eine Flasche Wasser\n- *un pedazo **de** queso* – ein Stück Käse\n- *una docena **de** huevos* – ein Dutzend Eier\n\n"
      "**medio / media** (halb) steht ohne *un*: *medio kilo, media libra*. »Anderthalb« heißt *un kilo y medio*.\n\n"
      "**demasiado** (zu viel) und **bastante** (ziemlich, genug):\n- vor Adjektiven unverändert: *Es demasiado caro. Está bastante maduro.*\n- vor Nomen angepasst: *demasiad**a** sal, demasiad**os** turistas, bastante**s** personas*.\n\n"
      "Auf dem Markt fragt man: **¿A cuánto está el kilo?** oder **¿Cuánto vale/cuesta la libra?**",
      [("Deme un kilo de mangos.", "Geben Sie mir ein Kilo Mangos."), ("Medio kilo de queso, por favor.", "Ein halbes Kilo Käse, bitte."),
       ("La sopa tiene demasiada sal.", "Die Suppe hat zu viel Salz."), ("Hay bastantes turistas.", "Es gibt ziemlich viele Touristen.")],
      [L("Un kilo ___ papas, por favor.", "de", "Nach Mengen steht de.", de="Ein Kilo Kartoffeln, bitte."),
       L("___ libra de café, por favor. (halb)", "Media", "libra ist weiblich → media, ohne una.", de="Ein halbes Pfund Kaffee, bitte."),
       L("La salsa tiene ___ ajo. (zu viel)", "demasiado", "ajo ist männlich → demasiado.", de="Die Soße hat zu viel Knoblauch."),
       L("Hay ___ cebollas. (zu viele)", "demasiadas", "cebollas: weiblich, Mehrzahl → demasiadas.", de="Es sind zu viele Zwiebeln."),
       A("»anderthalb Kilo«", ["un kilo y medio", "un medio kilo", "uno y medio kilo"], 0, "un kilo y medio."),
       A("»Es ist ziemlich teuer.«", ["Es bastante caro.", "Es bastantes caro."], 0, "Vor Adjektiven bleibt bastante unverändert."),
       U("Ein Dutzend Eier, bitte.", ["Una docena de huevos, por favor."], "docena + de."),
       B("Was kostet heute das Kilo Tomaten?", ["¿A", "cuánto", "está", "el", "kilo", "de", "tomates?"], "¿A cuánto está …?")],
      typische_fehler=["*un kilo tomates* – das *de* fehlt.", "*un medio kilo* – *medio* steht ohne *un*."]),

    G("g08", "Aufforderungen an »du«: der Imperativ mit tú", "Schneide! Gib! Komm!",
      "Wie man jemanden mit *usted* auffordert, kennst du aus A1 (*Tome, Siga*). Für Freunde und beim Kochen nimmt man die **tú-Form**.\n\n"
      "Regel: Die bejahte tú-Form ist meist gleich der **er/sie-Form im Präsens**:\n\n"
      "| Verb | er/sie | Imperativ tú |\n|---|---|---|\n| cortar | corta | **¡Corta!** – Schneide! |\n| comer | come | **¡Come!** – Iss! |\n| abrir | abre | **¡Abre!** – Mach auf! |\n| probar | prueba | **¡Prueba!** – Probier! |\n\n"
      "Acht häufige Verben sind kurz und unregelmäßig:\n\n| | | | |\n|---|---|---|---|\n| poner → **pon** | hacer → **haz** | tener → **ten** | venir → **ven** |\n| salir → **sal** | decir → **di** | ir → **ve** | ser → **sé** |\n\n"
      "Pronomen hängen sich **hinten an**: *¡Lávalo!* (Wasch es!), *¡Dime!* (Sag mir!), *¡Ponte la gorra!* (Setz die Kappe auf!). Dabei kommt oft ein Akzent dazu, damit die Betonung bleibt.\n\n"
      "Die verneinte Form (»Schneide nicht!«) ist anders. Sie kommt in B1 mit dem Subjuntivo.",
      [("Corta la cebolla.", "Schneide die Zwiebel."), ("Pon el agua en la olla.", "Gib das Wasser in den Topf."),
       ("Ven a la cocina.", "Komm in die Küche."), ("Pruébalo, está muy rico.", "Probier es, es ist sehr lecker.")],
      [L("___ las verduras. (lavar)", "Lava", "lavar → er wäscht: lava → Imperativ: lava.", de="Wasch das Gemüse."),
       L("___ un poco de sal. (añadir)", "Añade", "añadir → añade.", de="Gib ein bisschen Salz dazu."),
       L("___ aquí, por favor. (venir)", "Ven", "venir → ven (unregelmäßig).", de="Komm bitte her."),
       L("___ la mesa, por favor. (poner)", "Pon", "poner → pon (unregelmäßig).", de="Deck bitte den Tisch."),
       L("___ la tarea. (hacer)", "Haz", "hacer → haz.", de="Mach die Aufgabe."),
       A("»Sag mir die Wahrheit!«", ["¡Dime la verdad!", "¡Dice me la verdad!", "¡Decir la verdad!"], 0, "decir → di, Pronomen hinten dran: dime."),
       A("»Probier die Suppe!«", ["¡Prueba la sopa!", "¡Probar la sopa!", "¡Pruebas la sopa!"], 0, "probar → prueba (mit Stammwechsel)."),
       U("Mach das Fenster auf.", ["Abre la ventana."], "abrir → abre."),
       B("Setz die Kappe auf, die Sonne ist stark.", ["Ponte", "la", "gorra,", "hace", "mucho", "sol."], "ponerse → ponte.")],
      typische_fehler=["*¡Hace!* statt **¡Haz!** – hacer hat eine eigene kurze Form.", "*¡Te pon!* – das Pronomen hängt hinten dran: **¡Ponte!**"],
      denkfrage=("»Él corta la cebolla« = »Er schneidet die Zwiebel«. Wie sagst du wohl einem Freund: »Schneide die Zwiebel!«?", ["¡Corta la cebolla!", "¡Cortar la cebolla!"], 0)),

    G("g09", "Wem? Die Pronomen me, te, le, nos, les", "Bringen Sie mir, ich gebe ihm.",
      "Diese Pronomen sagen, **wem** etwas gegeben, gebracht oder gesagt wird (deutscher Dativ):\n\n"
      "| | |\n|---|---|\n| **me** | mir |\n| **te** | dir |\n| **le** | ihm / ihr / Ihnen |\n| **nos** | uns |\n| **les** | ihnen / Ihnen (Mehrzahl) |\n\n"
      "Sie stehen **vor dem konjugierten Verb**: *¿**Me** trae la cuenta?* – Bringen Sie mir die Rechnung?\n\n"
      "Beim Infinitiv dürfen sie hinten anhängen: *Quiero dar**le** un regalo* = *Le quiero dar un regalo.*\n\n"
      "Typisch spanisch: Die Person wird oft **zusätzlich** genannt: ***Le** doy el dinero **al** taxista.* Das *le* bleibt, obwohl *al taxista* schon dasteht. Das ist richtig, nicht doppelt.\n\n"
      "Du kennst das schon von *gustar*: *me gusta* = es gefällt **mir**.",
      [("¿Me trae un vaso de agua?", "Bringen Sie mir ein Glas Wasser?"), ("Le doy la propina al mesero.", "Ich gebe dem Kellner das Trinkgeld."),
       ("¿Te traigo algo?", "Soll ich dir etwas bringen?"), ("Nos explicó el menú.", "Er hat uns die Speisekarte erklärt.")],
      [L("¿___ trae la cuenta, por favor? (mir)", "Me", "mir → me.", de="Bringen Sie mir bitte die Rechnung?"),
       L("___ doy mi número a Carmen. (ihr)", "Le", "ihr (Carmen) → le.", de="Ich gebe Carmen meine Nummer."),
       L("El mesero ___ trae el postre. (uns)", "nos", "uns → nos.", de="Der Kellner bringt uns den Nachtisch."),
       L("___ llevo los platos a los señores. (ihnen)", "Les", "Mehrzahl → les.", de="Ich bringe den Herrschaften die Teller."),
       A("»Ich schenke dir ein Buch.«", ["Te regalo un libro.", "Le regalo un libro.", "Me regalo un libro."], 0, "dir → te."),
       A("Wo steht »le«? »Ich will ihm etwas sagen.«", ["Quiero decirle algo. / Le quiero decir algo.", "Quiero le decir algo."], 0, "Vor dem konjugierten Verb oder an den Infinitiv gehängt."),
       U("Bringen Sie mir bitte noch eine Gabel?", ["¿Me trae otro tenedor, por favor?"], "me + trae. »noch eine« = otro/otra."),
       B("Ich gebe dem Taxifahrer das Geld.", ["Le", "doy", "el", "dinero", "al", "taxista."], "le bleibt, auch wenn al taxista folgt.")],
      typische_fehler=["*Doy el dinero al taxista* ist nicht falsch, aber üblicher ist: **Le** doy el dinero al taxista.",
                       "*lo* und *le* verwechseln: *le* = wem (ihm), *lo* = wen/was (ihn, es)."],
      denkfrage=("»Me gusta« heißt wörtlich »es gefällt mir«. Was heißt dann wohl »¿Me trae un café?«", ["Bringen Sie mir einen Kaffee?", "Ich bringe einen Kaffee."], 0)),

    G("g10", "Datum, Monate und Ordnungszahlen", "Am 15. Dezember, im dritten Stock.",
      "Das Datum sagt man mit **Grundzahlen**, nicht wie im Deutschen mit »fünfzehnte«:\n\n"
      "- *el quince de diciembre* – der 15. Dezember\n- *Llego **el** veinte **de** mayo.* – Ich komme am 20. Mai an. (»am« = *el*)\n- Ausnahme für den Ersten: *el primero de enero* (in Lateinamerika üblich), auch *el uno de enero*.\n\n"
      "Monate schreibt man **klein**: *enero, febrero …* »im Mai« = **en** mayo.\n\n"
      "Fragen: **¿Qué fecha es hoy?** – **Hoy es el tres de marzo.** / **¿A cuántos estamos?** – **Estamos a tres.**\n\n"
      "Jahreszahlen liest man ganz: *1985 = mil novecientos ochenta y cinco*, *2026 = dos mil veintiséis*.\n\n"
      "**Ordnungszahlen** (erster, zweiter …) braucht man für Stockwerke, Reihenfolgen und Straßen:\n*primero, segundo, tercero, cuarto, quinto, sexto, séptimo, octavo, noveno, décimo*.\n"
      "Vor männlichem Nomen: **primer**, **tercer**: *el primer piso, el tercer día*. Sie passen sich an: *la segunda calle*.",
      [("Hoy es el doce de agosto.", "Heute ist der 12. August."), ("Vuelvo el primero de enero.", "Ich fliege am 1. Januar zurück."),
       ("Nací en mil novecientos ochenta.", "Ich bin 1980 geboren."), ("La habitación está en el tercer piso.", "Das Zimmer ist im dritten Stock.")],
      [L("Llego ___ veinte de marzo.", "el", "»am« bei Datum → el.", de="Ich komme am 20. März an."),
       L("Mi cumpleaños es ___ julio.", "en", "im + Monat → en.", de="Mein Geburtstag ist im Juli."),
       L("Vivo en el ___ piso. (1.)", "primer", "Vor männlichem Nomen: primer.", de="Ich wohne im ersten Stock."),
       L("Es la ___ calle a la derecha. (2.)", "segunda", "calle ist weiblich → segunda.", de="Es ist die zweite Straße rechts."),
       A("Wie liest man 2026?", ["dos mil veintiséis", "veinte veintiséis", "dos mil y veintiséis"], 0, "Ganz lesen, ohne y nach mil."),
       A("»Welches Datum ist heute?«", ["¿Qué fecha es hoy?", "¿Qué día fecha es?", "¿Cuál es hoy?"], 0, "¿Qué fecha es hoy?"),
       U("Ich fliege am 15. Dezember zurück.", ["Vuelvo el quince de diciembre."], "el + Grundzahl + de + Monat (klein)."),
       B("Heute ist der 3. Mai.", ["Hoy", "es", "el", "tres", "de", "mayo."], "Grundzahl, Monat klein.")],
      typische_fehler=["*el quinceavo de diciembre* – beim Datum immer die normale Zahl: **el quince**.", "*Mayo* großschreiben – Monate schreibt man klein."]),

    G("g11", "Die Zukunft mit Endungen: hablaré", "futuro simple – Pläne, Vermutungen, Versprechen.",
      "Neben *ir a + Infinitiv* (A1) gibt es eine Zukunftsform mit Endungen. Sie ist einfach: **Infinitiv + Endung**, für alle drei Verbgruppen gleich.\n\n"
      "| | viajar |\n|---|---|\n| yo | viajar**é** |\n| tú | viajar**ás** |\n| él / ella / usted | viajar**á** |\n| nosotros | viajar**emos** |\n| ellos / ustedes | viajar**án** |\n\n"
      "Einige Verben verkürzen den Stamm, die Endungen bleiben gleich:\n\n| | |\n|---|---|\n| tener → **tendr**é | hacer → **har**é |\n| poder → **podr**é | decir → **dir**é |\n| salir → **saldr**é | venir → **vendr**é |\n| poner → **pondr**é | saber → **sabr**é |\n| querer → **querr**é | haber → **habr**á |\n\n"
      "Wann welche Zukunft? Im Alltag in Lateinamerika hört man meist **ir a**: *Voy a viajar.* Das **futuro** klingt etwas fester oder weiter weg: Pläne, Versprechen, Wetterbericht. Und es drückt **Vermutungen** aus: *¿Dónde estará Luis?* – Wo Luis wohl ist?",
      [("Mañana iremos a la montaña.", "Morgen fahren wir in die Berge."), ("Te llamaré cuando pueda.", "Ich rufe dich an, sobald ich kann."),
       ("El año que viene viajaré a Colombia.", "Nächstes Jahr werde ich nach Kolumbien reisen."), ("Mañana hará calor.", "Morgen wird es heiß.")],
      [L("Mañana ___ (yo, visitar) el museo.", "visitaré", "Infinitiv + é.", de="Morgen werde ich das Museum besuchen."),
       L("¿Cuándo ___ (tú, volver)?", "volverás", "Infinitiv + ás.", de="Wann wirst du zurückkommen?"),
       L("Nosotros ___ (tener) tiempo el sábado.", "tendremos", "tener → tendr- + emos.", de="Am Samstag werden wir Zeit haben."),
       L("El autobús ___ (salir) a las seis.", "saldrá", "salir → saldr- + á.", de="Der Bus wird um sechs abfahren."),
       L("¿Qué ___ (hacer) ustedes mañana?", "harán", "hacer → har- + án.", de="Was werden Sie morgen machen?"),
       A("»Wo Carmen wohl ist?«", ["¿Dónde estará Carmen?", "¿Dónde está Carmen?"], 0, "Vermutung → futuro."),
       U("Ich werde drei Tage in der Hauptstadt bleiben.", ["Me quedaré tres días en la capital."], "quedarse → me quedaré."),
       B("Nächstes Jahr werden wir wiederkommen.", ["El", "año", "que", "viene", "volveremos."], "volver → volveremos.")],
      typische_fehler=["*teneré* oder *haceré* – diese Verben verkürzen den Stamm: **tendré, haré**.", "Den Akzent vergessen: *hablare* ist eine andere Form. Richtig: **hablaré**."],
      denkfrage=("»viajar« + é = »viajaré«. Was meinst du, was es heißt?", ["ich werde reisen", "ich reiste"], 0)),

    G("g12", "Große Zahlen und Preise", "mil, millón, Prozent, Kommabeträge.",
      "**mil** (tausend) bekommt kein *un* und keine Mehrzahl: *mil, dos mil, diez mil, cien mil*.\n\n"
      "**millón** ist ein Nomen: *un millón, dos millones*, und vor einem Nomen steht **de**: *un millón **de** pesos*. (Bei *mil* nicht: *mil pesos*.)\n\n"
      "Hunderter passen sich an weibliche Nomen an: *doscient**as** personas, quinient**as** libras*.\n\n"
      "Zusammensetzen: *2.450 = dos mil cuatrocientos cincuenta*. Das *y* steht nur zwischen Zehnern und Einern: *treinta **y** cinco*, aber *ciento cinco*.\n\n"
      "Schreibweise: In Mexiko, Mittelamerika und der Karibik trennt man Tausender mit Komma und Dezimalen mit Punkt (1,500.50). In Spanien und vielen Ländern Südamerikas ist es umgekehrt (1.500,50). Im Zweifel nachfragen.\n\n"
      "Prozent: *el diez **por ciento***. Die Hälfte: *la mitad*.",
      [("El vuelo cuesta veinticinco mil pesos.", "Der Flug kostet 25.000 Pesos."), ("La ciudad tiene tres millones de habitantes.", "Die Stadt hat drei Millionen Einwohner."),
       ("Son mil quinientos pesos en total.", "Das sind insgesamt 1.500 Pesos."), ("Hay un descuento del veinte por ciento.", "Es gibt zwanzig Prozent Rabatt.")],
      [L("El hotel cuesta tres ___ pesos por noche. (1000)", "mil", "mil hat keine Mehrzahl.", de="Das Hotel kostet dreitausend Pesos pro Nacht."),
       L("Cuesta un millón ___ pesos.", "de", "millón + de + Nomen.", de="Es kostet eine Million Pesos."),
       L("Son ___ personas. (200, weiblich)", "doscientas", "Hunderter passen sich an: doscientas.", de="Es sind zweihundert Personen."),
       A("Wie liest man 1.250?", ["mil doscientos cincuenta", "un mil doscientos cincuenta", "mil y doscientos cincuenta"], 0, "Kein un vor mil, kein y nach mil."),
       A("»zwei Millionen«", ["dos millones", "dos millón", "dos mil millón"], 0, "millón hat eine Mehrzahl: millones."),
       U("Das macht insgesamt dreitausend Pesos.", ["En total son tres mil pesos.", "Son tres mil pesos en total."], "en total, tres mil."),
       B("Ist das Frühstück im Preis inbegriffen?", ["¿El", "desayuno", "está", "incluido", "en", "el", "precio?"], "incluido passt sich an desayuno an.")],
      typische_fehler=["*dos miles* – **mil** bleibt immer gleich.", "*un mil* – vor *mil* steht kein *un*.", "*un millón pesos* – vor einem Nomen fehlt das **de**."],
      denkfrage=("Was meinst du: Wie sagt man 3.000?", ["tres mil", "tres miles"], 0)),

    G("g13", "Perfekt: he comido", "pretérito perfecto für Erfahrungen und »schon / noch nicht«.",
      "Das *pretérito perfecto* wird gebildet aus **haber** + **Partizip**:\n\n"
      "| haber | |\n|---|---|\n| yo **he** | ich habe |\n| tú **has** | du hast |\n| él / ella / usted **ha** | er/sie hat, Sie haben |\n| nosotros **hemos** | wir haben |\n| ellos / ustedes **han** | sie / Sie haben |\n\n"
      "Partizip: **-ar → -ado** (*probado*), **-er/-ir → -ido** (*comido, vivido*). Es ändert sich nie.\n\n"
      "**Wann in Lateinamerika?** Anders als in Spanien nimmt man es selten für »heute passiert«. Typisch ist es für:\n"
      "- **Lebenserfahrung**: *¿Has estado alguna vez en Cuba?* – Warst du schon mal in Kuba?\n- **noch nicht / schon (bis jetzt)**: *Todavía no he comido.* – Ich habe noch nicht gegessen.\n- **nie**: *Nunca he buceado.* – Ich bin noch nie getaucht.\n\n"
      "Für abgeschlossene Ereignisse mit Zeitangabe bleibt es beim *indefinido*: *Ayer comí pescado.*\n\n"
      "Pronomen und *no* stehen vor *haber*: *No **lo** he probado.*",
      [("¿Has probado el mango verde?", "Hast du schon mal grüne Mango probiert?"), ("Nunca he montado a caballo.", "Ich bin noch nie geritten."),
       ("Todavía no hemos comido.", "Wir haben noch nicht gegessen."), ("Mis padres han viajado mucho.", "Meine Eltern sind viel gereist.")],
      [L("¿___ estado alguna vez en México? (tú)", "Has", "tú → has.", de="Warst du schon einmal in Mexiko?"),
       L("Nunca ___ buceado. (yo)", "he", "yo → he.", de="Ich bin noch nie getaucht."),
       L("Todavía no hemos ___ (comer).", "comido", "-er → -ido.", de="Wir haben noch nicht gegessen."),
       L("Carmen ___ aprendido mucho alemán.", "ha", "ella → ha.", de="Carmen hat viel Deutsch gelernt."),
       A("Was passt in Lateinamerika besser? »Gestern habe ich Fisch gegessen.«", ["Ayer comí pescado.", "Ayer he comido pescado."], 0, "Mit ayer → indefinido."),
       A("»Hast du schon mal Tamarindensaft probiert?«", ["¿Probaste jugo de tamarindo ayer?", "¿Has probado alguna vez el jugo de tamarindo?"], 1, "Lebenserfahrung → perfecto."),
       U("Ich habe das noch nicht probiert.", ["Todavía no lo he probado.", "No lo he probado todavía."], "todavía no + lo + he + Partizip."),
       B("Wir sind noch nie geritten.", ["Nunca", "hemos", "montado", "a", "caballo."], "nunca + hemos + Partizip.")],
      typische_fehler=["*He comido ayer* – mit Zeitangaben der abgeschlossenen Vergangenheit immer *indefinido*: **Comí ayer.**",
                       "*Lo no he visto* – *no* steht ganz vorn: **No lo he visto.**",
                       "Das Partizip anpassen (*hemos comidos*) – nach *haber* bleibt es immer auf -o."],
      denkfrage=("»He« ist eine Form von »haber« (haben). Was heißt wohl »He comido«?", ["Ich habe gegessen.", "Ich esse."], 0)),

    G("g14", "Unregelmäßige Partizipien", "hecho, visto, dicho, roto …",
      "Einige häufige Verben haben ein eigenes Partizip. Lerne sie als Paar:\n\n"
      "| Verb | Partizip | |\n|---|---|---|\n| hacer | **hecho** | gemacht |\n| ver | **visto** | gesehen |\n| decir | **dicho** | gesagt |\n| escribir | **escrito** | geschrieben |\n| poner | **puesto** | gestellt, gelegt |\n| volver | **vuelto** | zurückgekehrt |\n| abrir | **abierto** | geöffnet |\n| romper | **roto** | kaputt gemacht |\n| morir | **muerto** | gestorben |\n| freír | **frito** | frittiert |\n\n"
      "Diese Partizipien braucht man oft auch als **Adjektiv**, dann passen sie sich an: *la puerta está abiert**a***, *los plátanos frit**os***, *la pantalla está rot**a***.\n\n"
      "Kleine Unfälle erzählt man in Lateinamerika meist im *indefinido* (*Me caí, Me corté*). Das Perfekt hört man, wenn es gerade eben passiert ist und noch wichtig ist: *¡Me he cortado!*",
      [("¿Qué has hecho?", "Was hast du gemacht?"), ("Nunca he visto una ballena.", "Ich habe noch nie einen Wal gesehen."),
       ("He roto un vaso, lo siento.", "Ich habe ein Glas zerbrochen, tut mir leid."), ("¿Ya has vuelto?", "Bist du schon zurück?")],
      [L("¿Qué has ___ (hacer) hoy?", "hecho", "hacer → hecho.", de="Was hast du heute gemacht?"),
       L("Nunca he ___ (ver) tortugas.", "visto", "ver → visto.", de="Ich habe noch nie Schildkröten gesehen."),
       L("Te he ___ (escribir) un mensaje.", "escrito", "escribir → escrito.", de="Ich habe dir eine Nachricht geschrieben."),
       L("¿Quién ha ___ (abrir) la ventana?", "abierto", "abrir → abierto.", de="Wer hat das Fenster aufgemacht?"),
       L("Ya te lo he ___ (decir).", "dicho", "decir → dicho.", de="Ich habe es dir schon gesagt."),
       A("»Die Tür ist offen.«", ["La puerta está abierto.", "La puerta está abierta."], 1, "Als Adjektiv passt es sich an: abierta."),
       U("Ich habe mein Handy kaputt gemacht.", ["He roto mi celular.", "Rompí mi celular."], "romper → roto (oder indefinido: rompí)."),
       B("Wohin hast du die Schlüssel gelegt?", ["¿Dónde", "has", "puesto", "las", "llaves?"], "poner → puesto.")],
      typische_fehler=["*hacido, vido, rompido* – die Partizipien sind unregelmäßig: **hecho, visto, roto**."]),

    G("g15", "Zwei Pronomen zusammen: me lo, se lo", "Können Sie es mir geben? – Ich gebe es ihm.",
      "Wenn »wem« und »was« zusammen als Pronomen kommen, steht **wem zuerst**:\n\n"
      "- ***Me lo** da.* – Er gibt es mir.\n- ***Te la** traigo.* – Ich bringe sie dir.\n\n"
      "Wichtige Regel: **le** und **les** werden vor *lo, la, los, las* zu **se**:\n"
      "- *Le doy el libro.* → ***Se lo** doy.* – Ich gebe es ihm. (nicht *le lo*)\n- *Les mando las fotos.* → ***Se las** mando.* – Ich schicke sie ihnen.\n\n"
      "Stellung wie bei einem Pronomen: vor dem konjugierten Verb, oder an Infinitiv oder bejahten Imperativ angehängt:\n"
      "- *¿**Me lo** puede escribir?* = *¿Puede escribír**melo**?* – Können Sie es mir aufschreiben?\n- *¡Dá**melo**!* – Gib es mir!\n\n"
      "In der Apotheke hörst du oft: *¿**Se lo** envuelvo?* – Soll ich es Ihnen einpacken?",
      [("¿Me lo puede escribir?", "Können Sie es mir aufschreiben?"), ("La receta, ¿me la da, por favor?", "Das Rezept – geben Sie es mir bitte?"),
       ("Se lo doy mañana.", "Ich gebe es Ihnen morgen."), ("Dámelo, por favor.", "Gib es mir, bitte.")],
      [L("¿El jarabe? ___ lo doy ahora. (Ihnen)", "Se", "le + lo → se lo.", de="Den Saft? Ich gebe ihn Ihnen jetzt."),
       L("Las curitas, ¿me ___ da? ", "las", "las curitas: weiblich, Mehrzahl → las.", de="Die Pflaster, geben Sie sie mir?"),
       L("La crema, ¿___ la recomienda? (mir)", "me", "mir → me, zuerst.", de="Die Creme, empfehlen Sie sie mir?"),
       A("»Ich gebe es ihm.«", ["Le lo doy.", "Se lo doy.", "Lo le doy."], 1, "le wird vor lo zu se."),
       A("»Kannst du es mir schicken?«", ["¿Me lo puedes mandar?", "¿Lo me puedes mandar?"], 0, "Erst wem (me), dann was (lo)."),
       U("Können Sie es mir aufschreiben?", ["¿Me lo puede escribir?", "¿Puede escribírmelo?"], "me lo + Verb oder angehängt."),
       B("Ich schicke sie euch morgen. (die Fotos)", ["Se", "las", "mando", "mañana."], "les + las → se las. In Lateinamerika ist »ustedes« auch »ihr«.")],
      typische_fehler=["*Le lo doy* – nie zwei L-Pronomen hintereinander: **Se lo doy**.", "*Lo me da* – die Person (wem) steht zuerst: **Me lo da**."],
      denkfrage=("Du willst den Apotheker bitten, dir etwas aufzuschreiben. Was meinst du?", ["¿Me lo puede escribir?", "¿Lo me puede escribir?"], 0)),
]
