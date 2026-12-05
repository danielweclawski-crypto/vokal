# A2 Grammatik, Themen 16 bis 30 (Kapitel 6 bis 10).
from niveau_hilfen import G, L, A, U, B

GRAMMATIK = [
    G("g16", "Verben mit Stammwechsel", "quiero, puedo, pido – wenn sich der Vokal im Stamm ändert.",
      "Bei vielen Verben ändert sich im Präsens der Vokal im Stamm, sobald er **betont** ist. Bei *nosotros* ist er unbetont, darum bleibt er dort normal.\n\n"
      "| e → ie: preferir | o → ue: probar | e → i: pedir |\n|---|---|---|\n"
      "| pref**ie**ro | pr**ue**bo | p**i**do |\n| pref**ie**res | pr**ue**bas | p**i**des |\n| pref**ie**re | pr**ue**ba | p**i**de |\n"
      "| pref**e**rimos | pr**o**bamos | p**e**dimos |\n| pref**ie**ren | pr**ue**ban | p**i**den |\n\n"
      "Du kennst schon *quiero* und *puedo* aus A1, sie folgen genau diesem Muster.\n\n"
      "Weitere häufige Verben:\n- **e → ie**: empezar, pensar, cerrar, despertarse, entender\n- **o → ue**: volver, costar, dormir, almorzar, encontrar, acostarse\n- **e → i**: seguir, vestirse, repetir, despedirse\n\n"
      "In den Wörterlisten steht der Stammwechsel jeweils in der Notiz.",
      [("Prefiero la camisa blanca.", "Ich nehme lieber das weiße Hemd."), ("¿Me pruebo estos zapatos?", "Soll ich diese Schuhe anprobieren?"),
       ("¿Cuánto cuesta el vestido?", "Wie viel kostet das Kleid?"), ("Siempre pido lo mismo.", "Ich bestelle immer dasselbe.")],
      [L("Yo ___ (preferir) el color azul.", "prefiero", "e → ie bei yo.", de="Ich mag die Farbe Blau lieber."),
       L("¿___ (tú, poder) esperar un momento?", "Puedes", "o → ue bei tú.", de="Kannst du einen Moment warten?"),
       L("Nosotros ___ (probar) la sopa.", "probamos", "Bei nosotros kein Stammwechsel.", de="Wir probieren die Suppe."),
       L("La tienda ___ (cerrar) a las siete.", "cierra", "e → ie.", de="Der Laden schließt um sieben."),
       L("Siempre ___ (yo, pedir) jugo de maracuyá.", "pido", "e → i.", de="Ich bestelle immer Maracujasaft."),
       A("»Wir schlafen gut.«", ["Duermimos bien.", "Dormimos bien.", "Duermemos bien."], 1, "nosotros: kein Stammwechsel."),
       U("Wie viel kosten die Schuhe?", ["¿Cuánto cuestan los zapatos?"], "costar → cuestan (o → ue)."),
       B("Ich verstehe nicht, kannst du es wiederholen?", ["No", "entiendo,", "¿puedes", "repetirlo?"], "entender → entiendo, poder → puedes.")],
      typische_fehler=["*Nosotros queremos* ist richtig, aber *nosotros pruebamos* ist falsch: Bei *nosotros* kein Stammwechsel.",
                       "*Yo pedo* – das heißt etwas ganz anderes. Richtig: **Yo pido**."],
      denkfrage=("»quiero« kommt von »querer«. Was meinst du, wie heißt »ich ziehe vor« von »preferir«?", ["prefero", "prefiero"], 1)),

    G("g17", "Verben wie gustar: encantar, quedar, parecer", "Mir steht, mich stört, ich finde.",
      "Einige Verben funktionieren wie *gustar*: Die Person steht als **me, te, le, nos, les** vorn, und das Verb richtet sich nach der **Sache**.\n\n"
      "- **encantar** – sehr gefallen: *Me encanta**n** estos zapatos.*\n- **interesar** – interessieren: *¿Te interesa la historia?*\n- **molestar** – stören: *Nos molesta el ruido.*\n- **parecer** – finden, halten für: *¿Qué te parece?* – Was hältst du davon?\n- **quedar** – (Kleidung) stehen, passen: *Te queda bien.* – Es steht dir. *Me quedan grandes.* – Sie sind mir zu groß.\n- **faltar** – fehlen: *Me falta una toalla.*\n- **doler** – wehtun (aus A1): *Me duelen los pies.*\n\n"
      "Einzahl oder Mehrzahl richtet sich nach dem, was gefällt, stört oder passt: *Me queda* (die Hose) – *Me quedan* (die Schuhe).\n\n"
      "Zur Betonung oder Klarheit: ***A mí** me encanta. **A ella** le queda bien.*",
      [("Me encanta este vestido.", "Ich liebe dieses Kleid."), ("¿Qué te parece la camisa?", "Was hältst du von dem Hemd?"),
       ("Los zapatos me quedan pequeños.", "Die Schuhe sind mir zu klein."), ("¿Te molesta si abro la ventana?", "Stört es dich, wenn ich das Fenster öffne?")],
      [L("Me ___ (encantar) las sandalias.", "encantan", "Mehrzahl (sandalias) → encantan.", de="Ich liebe die Sandalen."),
       L("Ese color te ___ (quedar) muy bien.", "queda", "Einzahl (color) → queda.", de="Diese Farbe steht dir sehr gut."),
       L("¿Qué ___ parece el hotel? (dir)", "te", "dir → te.", de="Wie findest du das Hotel?"),
       L("A mi padre ___ molesta el ruido.", "le", "ihm → le.", de="Meinen Vater stört der Lärm."),
       A("»Die Hosen sind mir zu weit.«", ["Los pantalones me quedan anchos.", "Yo quedo anchos los pantalones."], 0, "quedar wie gustar."),
       A("»Mich interessieren Museen.«", ["Me interesa los museos.", "Me interesan los museos."], 1, "Mehrzahl → interesan."),
       U("Was hältst du von der Wohnung?", ["¿Qué te parece el apartamento?"], "¿Qué te parece …?"),
       B("Ihr steht das rote Kleid sehr gut.", ["A", "ella", "le", "queda", "muy", "bien", "el", "vestido", "rojo."], "A ella le queda …")],
      typische_fehler=["*Yo encanto la playa* – richtig: **Me encanta la playa.**", "*Me encanta mucho* ist möglich und wird oft gesagt, aber *encantar* ist schon stark: *Me encanta* reicht."]),

    G("g18", "Meiner, deiner: mío, tuyo, suyo", "Wem gehört das?",
      "In A1 hast du *mi, tu, su* gelernt – die stehen **vor** einem Nomen. Wenn das Nomen wegfällt oder man betonen will, nimmt man die langen Formen:\n\n"
      "| | | |\n|---|---|---|\n| mi maleta | → **la mía** | meine |\n| tu maleta | → **la tuya** | deine |\n| su maleta | → **la suya** | seine / ihre / Ihre |\n| nuestra maleta | → **la nuestra** | unsere |\n\n"
      "Sie passen sich an die **Sache** an (nicht an den Besitzer): *el mío, la mía, los míos, las mías*.\n\n"
      "Nach **ser** fällt der Artikel meist weg: *¿Es tuyo?* – Gehört das dir? – *Sí, es mío.*\n\n"
      "Hinter dem Nomen bedeuten sie »von mir«: *un amigo mío* – ein Freund von mir.",
      [("Esta maleta no es la mía.", "Das ist nicht mein Koffer."), ("¿Es tuyo este celular? – Sí, es mío.", "Gehört dir dieses Handy? – Ja, das ist meins."),
       ("Mi habitación es pequeña, la suya es grande.", "Mein Zimmer ist klein, ihres ist groß."), ("Es un amigo mío.", "Er ist ein Freund von mir.")],
      [L("¿Es ___ esta gorra? (deine)", "tuya", "gorra ist weiblich → tuya.", de="Ist das deine Kappe?"),
       L("Sí, es ___. (meins: el celular)", "mío", "celular ist männlich → mío.", de="Ja, das ist meins."),
       L("Tus zapatos son negros, los ___ son blancos. (meine)", "míos", "zapatos: männlich, Mehrzahl → míos.", de="Deine Schuhe sind schwarz, meine sind weiß."),
       A("»ein Freund von mir«", ["un amigo mío", "un mi amigo", "un amigo de mí"], 0, "Nomen + mío."),
       A("»Sind das Ihre Koffer?« (usted)", ["¿Son suyas estas maletas?", "¿Son sus estas maletas?"], 0, "Ohne Nomen danach: suyas."),
       U("Das ist nicht meine Brille.", ["Estos lentes no son míos.", "Estos no son mis lentes."], "lentes ist männlich, Mehrzahl → míos."),
       B("Dein Zimmer ist größer als meins.", ["Tu", "habitación", "es", "más", "grande", "que", "la", "mía."], "la mía, weil habitación weiblich ist.")],
      typische_fehler=["*Es mi.* – allein stehend braucht es die lange Form: **Es mío / mía.**"]),

    G("g19", "Vergangenheit: weitere unregelmäßige Verben", "pude, puse, dije, vine, pidió, durmió.",
      "Eine Gruppe von Verben hat in der Vergangenheit einen eigenen Stamm und **unbetonte** Endungen (ohne Akzent): **-e, -iste, -o, -imos, -ieron**.\n\n"
      "| Verb | yo | él / ella |\n|---|---|---|\n| poder | **pude** | **pudo** |\n| poner | **puse** | **puso** |\n| saber | **supe** | **supo** |\n| querer | **quise** | **quiso** |\n| venir | **vine** | **vino** |\n| decir | **dije** | **dijo** (ellos: **dijeron**) |\n| traer | **traje** | **trajo** (ellos: **trajeron**) |\n\n"
      "Dazu **dar**: *di, diste, dio, dimos, dieron* und **ver**: *vi, viste, vio, vimos, vieron* – beide ohne Akzent.\n\n"
      "**Stammwechsel bei -ir-Verben**: In der 3. Person ändert sich der Vokal: *pedir → p**i**dió, p**i**dieron*; *dormir → d**u**rmió, d**u**rmieron*; ebenso *seguir → siguió, sentir → sintió*.\n\n"
      "Achtung Bedeutung: *supe* heißt »ich erfuhr«, *no pude* »ich habe es nicht geschafft«.",
      [("No pude dormir por el ruido.", "Ich konnte wegen des Lärms nicht schlafen."), ("El guía nos dijo que era fácil.", "Der Führer hat uns gesagt, dass es leicht ist."),
       ("Vimos tortugas en la playa.", "Wir haben Schildkröten am Strand gesehen."), ("Mi amigo pidió un mapa.", "Mein Freund hat um eine Karte gebeten.")],
      [L("Ayer no ___ (yo, poder) ir.", "pude", "poder → pude.", de="Gestern konnte ich nicht kommen."),
       L("¿Qué te ___ (decir) el guía?", "dijo", "decir → dijo.", de="Was hat dir der Führer gesagt?"),
       L("Anoche ___ (nosotros, ver) una película.", "vimos", "ver → vimos.", de="Gestern Abend haben wir einen Film gesehen."),
       L("Carmen ___ (venir) con su hermana.", "vino", "venir → vino.", de="Carmen kam mit ihrer Schwester."),
       L("Mi hijo ___ (dormir) diez horas.", "durmió", "dormir → durmió (o → u in der 3. Person).", de="Mein Sohn hat zehn Stunden geschlafen."),
       L("Los turistas ___ (pedir) más agua.", "pidieron", "pedir → pidieron.", de="Die Touristen haben um mehr Wasser gebeten."),
       A("Welche Form ist richtig?", ["dijieron", "dijeron"], 1, "Nach j fällt das i weg: dijeron, trajeron."),
       U("Wir haben das Essen mitgebracht.", ["Trajimos la comida."], "traer → trajimos."),
       B("Ich habe die Schlüssel auf den Tisch gelegt.", ["Puse", "las", "llaves", "en", "la", "mesa."], "poner → puse.")],
      typische_fehler=["*pudé, vinó* – diese Formen tragen keinen Akzent.", "*pedió, dormió* – bei -ir-Verben wechselt der Vokal: **pidió, durmió**."],
      denkfrage=("»tener« wird zu »tuve«. Was meinst du, was wird aus »estar«?", ["estuve", "esté"], 0)),

    G("g20", "Gerade getan, wieder tun, aufhören", "acabar de, volver a, empezar a, dejar de, seguir + -ando.",
      "Mit einem Hilfsverb und dem Infinitiv drückt man Feinheiten aus, für die das Deutsche Adverbien braucht:\n\n"
      "| | | |\n|---|---|---|\n| **acabar de** + Inf. | gerade eben getan haben | *Acabo de llegar.* – Ich bin gerade angekommen. |\n"
      "| **volver a** + Inf. | wieder tun | *Volvió a llover.* – Es regnete wieder. |\n| **empezar a** + Inf. | anfangen zu | *Empieza a llover.* – Es fängt an zu regnen. |\n"
      "| **dejar de** + Inf. | aufhören zu | *Dejó de llover.* – Es hörte auf zu regnen. |\n| **seguir** + -ando/-iendo | immer noch tun | *Sigue lloviendo.* – Es regnet immer noch. |\n\n"
      "Das erste Verb wird konjugiert, das zweite bleibt im Infinitiv (bzw. *-ando/-iendo* bei *seguir*).\n\n"
      "Wichtig: *acabar de* im Präsens heißt »gerade eben« in der Vergangenheit: *Acabo de comer* = Ich habe gerade gegessen.",
      [("Acabamos de llegar del parque.", "Wir sind gerade aus dem Park zurück."), ("¿Has vuelto a ver a Luis?", "Hast du Luis wiedergesehen?"),
       ("Sigue haciendo mucho calor.", "Es ist immer noch sehr heiß."), ("Dejé de fumar hace un año.", "Ich habe vor einem Jahr aufgehört zu rauchen.")],
      [L("Acabo ___ llegar.", "de", "acabar de + Infinitiv.", de="Ich bin gerade angekommen."),
       L("Por fin dejó ___ llover.", "de", "dejar de + Infinitiv.", de="Endlich hat es aufgehört zu regnen."),
       L("Empezó ___ llover a las tres.", "a", "empezar a + Infinitiv.", de="Um drei fing es an zu regnen."),
       L("Sigue ___ (llover).", "lloviendo", "seguir + -iendo.", de="Es regnet immer noch."),
       A("»Ich habe gerade gegessen.«", ["Acabo de comer.", "Acabo comer.", "Termino comer."], 0, "acabar de + Infinitiv."),
       A("»Er hat mich wieder angerufen.«", ["Me volvió a llamar.", "Me llamó de nuevo.", "Beides ist richtig."], 2, "volver a llamar oder llamar de nuevo."),
       U("Es fängt an zu regnen.", ["Empieza a llover.", "Está empezando a llover."], "empezar a + llover."),
       B("Wir sind gerade im Hotel angekommen.", ["Acabamos", "de", "llegar", "al", "hotel."], "acabar de + llegar.")],
      typische_fehler=["*Acabo llegar* – das **de** fehlt.", "*Sigue llover* – nach *seguir* steht die -ando/-iendo-Form: **sigue lloviendo**."]),

    G("g21", "Man: das unpersönliche se", "Se puede, se habla español, se vende.",
      "Wo das Deutsche »man« sagt, nimmt das Spanische oft **se** + Verb in der 3. Person:\n\n"
      "- *¿**Se puede** entrar?* – Darf man hinein?\n- *Aquí **se habla** español.* – Hier spricht man Spanisch.\n- *¿Cómo **se dice** … ?* – Wie sagt man …? (kennst du aus A1)\n\n"
      "Auf Schildern sieht man das oft:\n- ***Se vende*** – Zu verkaufen\n- ***Se alquila*** – Zu vermieten\n- ***No se permite** fumar* – Rauchen nicht erlaubt\n\n"
      "Steht eine Sache in der Mehrzahl dabei, geht das Verb mit: ***Se venden** cocos.* – Kokosnüsse zu verkaufen. *Se alquil**an** apartamentos.*\n\n"
      "Andere Wege, Verbote zu sagen: ***Está prohibido** nadar.* / ***Hay que** llevar chaleco.* – Man muss eine Weste tragen.",
      [("¿Se puede nadar aquí?", "Darf man hier schwimmen?"), ("No se permite tirar basura.", "Müll wegwerfen ist nicht erlaubt."),
       ("Se alquilan habitaciones.", "Zimmer zu vermieten."), ("¿Cómo se llega al parque?", "Wie kommt man zum Park?")],
      [L("¿___ puede entrar con perros?", "Se", "man → se.", de="Darf man mit Hunden hinein?"),
       L("Aquí se ___ (hablar) inglés.", "habla", "se + 3. Person Einzahl.", de="Hier spricht man Englisch."),
       L("Se ___ (vender) cocos fríos.", "venden", "cocos ist Mehrzahl → venden.", de="Kalte Kokosnüsse zu verkaufen."),
       L("No se ___ (permitir) hacer fuego.", "permite", "se + 3. Person.", de="Feuer machen ist nicht erlaubt."),
       A("Schild: »Se alquila«", ["Zu vermieten", "Zu verkaufen", "Geschlossen"], 0, "alquilar = mieten/vermieten."),
       A("»Wie kommt man zum Wasserfall?«", ["¿Cómo se llega a la cascada?", "¿Cómo llega a la cascada?"], 0, "»man« → se."),
       U("Darf man hier Fotos machen?", ["¿Se puede sacar fotos aquí?", "¿Se pueden sacar fotos aquí?", "¿Se puede tomar fotos aquí?", "¿Se pueden tomar fotos aquí?"], "se puede + Infinitiv."),
       B("Hier darf man nicht schwimmen.", ["Aquí", "no", "se", "puede", "nadar."], "no se puede + Infinitiv.")],
      typische_fehler=["*Uno puede* ist möglich, klingt aber schwerfällig. Üblicher: **se puede**.", "*Se vende casas* – Mehrzahl braucht **se venden**."]),

    G("g22", "Reflexive Verben im Alltag", "Mein Tag: me despierto, me ducho, me visto.",
      "In A1 hast du *bañarse* und *levantarse* kennengelernt. Im Tagesablauf sind fast alle Verben reflexiv.\n\n"
      "Wiederholung: Das Pronomen passt sich an die Person an: **me, te, se, nos, se**.\n\n"
      "Drei Stellen, wo das Pronomen stehen kann:\n1. **vor dem konjugierten Verb**: ***Me** levanto a las siete.*\n2. **an den Infinitiv angehängt**: *Tengo que levantar**me** temprano.* (oder: ***Me** tengo que levantar …*)\n3. **an die -ando-Form angehängt**: *Estoy duchándo**me**.* (oder: ***Me** estoy duchando.*)\n\n"
      "Bei Körperteilen steht der **Artikel**, nicht *mi*: *Me lavo **los** dientes.* (nicht *mis dientes*), *Me corté **el** pelo*.\n\n"
      "Manche Verben ändern ihre Bedeutung mit *se*: *ir* (gehen) – *irse* (weggehen); *dormir* (schlafen) – *dormirse* (einschlafen); *llamar* (rufen) – *llamarse* (heißen).",
      [("Me despierto a las seis y me ducho.", "Ich wache um sechs auf und dusche."), ("Tengo que acostarme temprano.", "Ich muss früh ins Bett."),
       ("Mi hijo se está vistiendo.", "Mein Sohn zieht sich gerade an."), ("Nos vamos mañana.", "Wir reisen morgen ab.")],
      [L("Yo ___ ducho por la mañana.", "me", "yo → me.", de="Ich dusche morgens."),
       L("¿A qué hora ___ acuestas?", "te", "tú → te.", de="Wann gehst du ins Bett?"),
       L("Nosotros ___ levantamos temprano.", "nos", "nosotros → nos.", de="Wir stehen früh auf."),
       L("Tengo que afeitar___.", "me", "An den Infinitiv angehängt.", de="Ich muss mich rasieren."),
       A("»Ich putze mir die Zähne.«", ["Me lavo los dientes.", "Lavo mis dientes.", "Me lavo mis dientes."], 0, "Reflexiv + Artikel bei Körperteilen."),
       A("»Ich schlafe immer vor dem Fernseher ein.«", ["Siempre me duermo delante de la tele.", "Siempre duermo delante de la tele."], 0, "einschlafen = dormirse."),
       U("Ich ziehe mich schnell an.", ["Me visto rápido.", "Me visto rápidamente."], "vestirse → me visto (e → i)."),
       B("Um wie viel Uhr wachst du auf?", ["¿A", "qué", "hora", "te", "despiertas?"], "despertarse → te despiertas.")],
      typische_fehler=["*Me lavo mis manos* – bei Körperteilen den Artikel: **Me lavo las manos.**", "*Levanto a las siete* – das **me** fehlt."]),

    G("g23", "Wie oft? Häufigkeit und soler", "siempre, a veces, nunca – und »gewöhnlich tun«.",
      "Häufigkeit von oft bis nie:\n\n**siempre** (immer) – **casi siempre** (fast immer) – **normalmente** (normalerweise) – **a menudo** (oft) – **a veces** (manchmal) – **de vez en cuando** (ab und zu) – **casi nunca** (fast nie) – **nunca** (nie)\n\n"
      "Genaue Angaben: *una vez **por** semana* (einmal pro Woche), *dos veces **al** día* (zweimal am Tag), ***todos los** días* (jeden Tag), ***cada** domingo* (jeden Sonntag).\n\n"
      "**soler + Infinitiv** heißt »gewöhnlich tun, pflegen zu«. *soler* hat Stammwechsel o → ue:\n*Suelo desayunar a las ocho.* – Ich frühstücke gewöhnlich um acht.\n\n"
      "Wiederholung von *nunca*: steht es hinter dem Verb, braucht es *no*: *No voy nunca.* = *Nunca voy.*",
      [("Siempre desayuno fruta.", "Ich frühstücke immer Obst."), ("Voy al gimnasio dos veces por semana.", "Ich gehe zweimal pro Woche ins Fitnessstudio."),
       ("Suelo leer antes de dormir.", "Ich lese gewöhnlich vor dem Schlafen."), ("Casi nunca veo la tele.", "Ich sehe fast nie fern.")],
      [L("Voy al cine una vez ___ mes.", ["al", "por"], "pro Monat → al mes oder por mes.", de="Ich gehe einmal im Monat ins Kino."),
       L("___ (yo, soler) cenar tarde.", "Suelo", "soler → suelo.", de="Ich esse gewöhnlich spät zu Abend."),
       L("Estudio español todos ___ días.", "los", "jeden Tag → todos los días.", de="Ich lerne jeden Tag Spanisch."),
       A("Was ist am häufigsten?", ["a veces", "casi siempre", "de vez en cuando"], 1, "casi siempre = fast immer."),
       A("»Wir essen gewöhnlich um eins.«", ["Solemos comer a la una.", "Suelemos comer a la una."], 0, "nosotros: kein Stammwechsel → solemos."),
       U("Ich gehe zweimal pro Woche joggen.", ["Corro dos veces por semana.", "Corro dos veces a la semana.", "Salgo a correr dos veces por semana."], "dos veces por/a la semana."),
       B("Am Wochenende stehe ich nie früh auf.", ["Nunca", "me", "levanto", "temprano", "el", "fin", "de", "semana."], "nunca vor dem Verb.")],
      typische_fehler=["*Siempre no voy* – richtig: **Nunca voy** oder **No voy nunca**.", "*Suelo a cenar* – nach *soler* direkt der Infinitiv: **Suelo cenar.**"]),

    G("g24", "Relativsätze: que, donde, lo que", "Der Koch, der hier arbeitet. Das Hotel, wo wir wohnen.",
      "Relativsätze hängen Informationen an ein Nomen. Im Spanischen ist das einfacher als im Deutschen, weil **que** für alles gilt – der, die, das, den, dem:\n\n"
      "- *El cocinero **que** trabaja aquí es de Cuba.* – Der Koch, der hier arbeitet …\n- *La camisa **que** compré es azul.* – Das Hemd, das ich gekauft habe …\n- *Las personas **que** conocí …* – Die Leute, die ich kennengelernt habe …\n\n"
      "Für Orte: **donde** – *El hotel **donde** dormimos es barato.* – Das Hotel, wo wir schlafen …\n\n"
      "**lo que** heißt »was / das, was«: ***Lo que** más me gusta es el mar.* – Was mir am meisten gefällt, ist das Meer. *No entiendo **lo que** dice.* – Ich verstehe nicht, was er sagt.\n\n"
      "Das Verb bleibt an seiner normalen Stelle – nicht ans Ende wie im Deutschen.",
      [("Es la empresa donde trabajo.", "Das ist die Firma, in der ich arbeite."), ("El libro que estoy leyendo es muy bueno.", "Das Buch, das ich gerade lese, ist sehr gut."),
       ("Lo que necesito es un café.", "Was ich brauche, ist ein Kaffee."), ("La maestra que tuve era de Chile.", "Die Lehrerin, die ich hatte, war aus Chile.")],
      [L("El hombre ___ trabaja en la recepción es muy amable.", "que", "Person, Subjekt → que.", de="Der Mann, der an der Rezeption arbeitet, ist sehr freundlich."),
       L("Es el restaurante ___ comimos ayer.", "donde", "Ort → donde.", de="Das ist das Restaurant, wo wir gestern gegessen haben."),
       L("No entiendo ___ dices.", "lo que", "was = lo que.", de="Ich verstehe nicht, was du sagst."),
       L("La película ___ vimos fue muy larga.", "que", "Sache, Objekt → auch que.", de="Der Film, den wir gesehen haben, war sehr lang."),
       A("»Das Hemd, das du gekauft hast, …«", ["La camisa que compraste …", "La camisa cual compraste …", "La camisa quien compraste …"], 0, "Im Alltag fast immer que."),
       A("»Was mir am meisten gefällt …«", ["Lo que más me gusta …", "Que más me gusta …"], 0, "Das, was → lo que."),
       U("Das ist die Stadt, in der ich geboren bin.", ["Es la ciudad donde nací.", "Esta es la ciudad donde nací.", "Es la ciudad en la que nací."], "Ort → donde (oder en la que)."),
       B("Die Leute, die ich hier kennengelernt habe, sind sehr nett.", ["Las", "personas", "que", "conocí", "aquí", "son", "muy", "simpáticas."], "que + Verb an normaler Stelle.")],
      typische_fehler=["*La camisa que yo ayer compré* – im Spanischen steht das Verb nicht am Ende: **La camisa que compré ayer.**", "*Que más me gusta* – für »was« braucht es **lo que**."]),

    G("g25", "por oder para?", "Zwei Wörter für »für«.",
      "Beide heißen oft »für«, aber sie denken in verschiedene Richtungen.\n\n"
      "**para** zeigt **nach vorn**: Ziel, Zweck, Empfänger, Frist.\n- *Este regalo es **para** ti.* – für dich (Empfänger)\n- *Ahorro **para** el viaje.* – für die Reise (Zweck)\n- ***para** + Infinitiv = um … zu*: *Vine **para** aprender español.*\n- *El autobús **para** Santiago* – nach Santiago (Ziel)\n- *Lo necesito **para** el lunes.* – bis Montag (Frist)\n\n"
      "**por** zeigt **den Grund oder den Weg**: Ursache, Tausch, Strecke, Zeitraum, Mittel.\n- ***Gracias por** todo.* – für alles (Grund des Danks)\n- *No pude dormir **por** el ruido.* – wegen des Lärms\n- *Pagué mil pesos **por** la camisa.* – für (im Tausch)\n- *Caminamos **por** la playa.* – am Strand entlang / durch\n- ***por** la mañana, **por** la noche* – am Morgen, in der Nacht\n- ***por** teléfono, **por** mensaje* – per Telefon\n- *cien dólares **por** noche* – pro Nacht\n\n"
      "Eselsbrücke: **para** → wohin es geht. **por** → woher es kommt oder wodurch.",
      [("Gracias por la ayuda.", "Danke für die Hilfe."), ("El dinero es para el taxi.", "Das Geld ist für das Taxi."),
       ("Estudio español para viajar.", "Ich lerne Spanisch, um zu reisen."), ("Te lo mando por correo.", "Ich schicke es dir per Post.")],
      [L("Gracias ___ todo.", "por", "Grund des Danks → por.", de="Danke für alles."),
       L("Este regalo es ___ ti.", "para", "Empfänger → para.", de="Dieses Geschenk ist für dich."),
       L("Vine ___ aprender español.", "para", "um … zu → para.", de="Ich bin gekommen, um Spanisch zu lernen."),
       L("Pagué quinientos pesos ___ la gorra.", "por", "Tausch → por.", de="Ich habe fünfhundert Pesos für die Kappe bezahlt."),
       L("No salimos ___ la lluvia.", "por", "Grund → por.", de="Wir sind wegen des Regens nicht rausgegangen."),
       L("¿Este autobús va ___ Santo Domingo?", "para", "Ziel → para.", de="Fährt dieser Bus nach Santo Domingo?"),
       A("»Wir sind durch die Altstadt gelaufen.«", ["Caminamos por el centro histórico.", "Caminamos para el centro histórico."], 0, "Strecke, durch → por."),
       A("»Ich brauche es bis Freitag.«", ["Lo necesito para el viernes.", "Lo necesito por el viernes."], 0, "Frist → para."),
       U("Hundert Dollar pro Nacht.", ["Cien dólares por noche.", "Cien dólares la noche."], "pro → por."),
       B("Ich spare für die Reise.", ["Ahorro", "para", "el", "viaje."], "Zweck → para.")],
      typische_fehler=["*Gracias para todo* – Dank geht immer mit **por**.", "*Estudio por viajar* – »um zu« ist **para**."],
      denkfrage=("»Danke für alles.« Was meinst du?", ["Gracias por todo.", "Gracias para todo."], 0)),

    G("g26", "Wenn und falls: si und cuando", "Bedingungen und Gewohnheiten in der Gegenwart.",
      "**si** (ohne Akzent) heißt »wenn / falls« für Bedingungen. Mit dem **Präsens** im si-Satz:\n\n"
      "- ***Si** quieres, te ayudo.* – Wenn du willst, helfe ich dir.\n- ***Si** no hay señal, uso el wifi.* – Wenn es keinen Empfang gibt, nehme ich das WLAN.\n- ***Si** tienes tiempo, llámame.* – Wenn du Zeit hast, ruf mich an.\n- ***Si** llueve, iremos al museo.* – Falls es regnet, gehen wir ins Museum.\n\n"
      "Wichtig: Nach *si* steht **nie** das Futur: *Si llueve* (nicht *si lloverá*).\n\n"
      "**cuando** (ohne Akzent) heißt »wenn« im Sinn von »immer wenn« oder »als«:\n- ***Cuando** llego al hotel, me ducho.* – Immer wenn ich ins Hotel komme, dusche ich.\n- ***Cuando** llegué, no había nadie.* – Als ich ankam, war niemand da.\n\n"
      "Für die Zukunft (»sobald ich ankomme«) braucht *cuando* eine besondere Form: *cuando llegue*. Die lernst du in B1.\n\n"
      "**si** heißt auch »ob«: *No sé **si** funciona.* – Ich weiß nicht, ob es funktioniert.",
      [("Si quieres, te mando la foto.", "Wenn du willst, schicke ich dir das Foto."), ("Si no funciona, llama al técnico.", "Wenn es nicht geht, ruf den Techniker."),
       ("Cuando tengo tiempo, leo.", "Wenn ich Zeit habe, lese ich."), ("No sé si tengo saldo.", "Ich weiß nicht, ob ich Guthaben habe.")],
      [L("___ tienes hambre, hay pan en la cocina.", "Si", "Bedingung → si.", de="Wenn du Hunger hast, gibt es Brot in der Küche."),
       L("Si ___ (llover), nos quedamos en casa.", "llueve", "Nach si: Präsens.", de="Wenn es regnet, bleiben wir zu Hause."),
       L("No sé ___ el banco está abierto.", "si", "ob → si.", de="Ich weiß nicht, ob die Bank offen ist."),
       L("___ voy a la playa, siempre llevo protector solar.", "Cuando", "immer wenn → cuando.", de="Wenn ich an den Strand gehe, nehme ich immer Sonnencreme mit."),
       A("»Falls du Zeit hast, ruf mich an.«", ["Si tienes tiempo, llámame.", "Si tendrás tiempo, llámame."], 0, "Nach si kein Futur."),
       A("Welches Wort hat einen Akzent?", ["si (wenn)", "sí (ja)"], 1, "sí = ja, si = wenn/ob."),
       U("Wenn du willst, helfe ich dir.", ["Si quieres, te ayudo."], "si + Präsens, Hauptsatz im Präsens."),
       B("Wenn das WLAN nicht geht, ruf die Rezeption an.", ["Si", "el", "wifi", "no", "funciona,", "llama", "a", "la", "recepción."], "si + Präsens, dann Imperativ.")],
      typische_fehler=["*Si mañana lloverá* – nach *si* nie Futur: **Si mañana llueve**.", "*sí* (ja) und *si* (wenn) verwechseln."]),

    G("g27", "Wie etwas gerade ist: estar + Partizip", "Está roto, está cerrado, está listo.",
      "Das Partizip (A2, Kapitel 5) beschreibt mit **estar** einen **Zustand**, der durch etwas entstanden ist:\n\n"
      "- *La pantalla **está rota**.* – Der Bildschirm ist kaputt.\n- *La tienda **está cerrada**.* – Der Laden ist zu.\n- *La luz **está encendida**.* – Das Licht ist an.\n- *Estoy **cansado**.* – Ich bin müde. (das kennst du schon)\n\n"
      "Das Partizip passt sich wie ein Adjektiv an: *el aire está apagad**o**, la ventana está abiert**a**, las camisas están planchad**as***.\n\n"
      "Unterschied: *He **cerrado** la puerta.* (Handlung: Ich habe die Tür geschlossen. Partizip bleibt auf -o) – *La puerta **está cerrada**.* (Zustand: Die Tür ist zu. Angepasst.)\n\n"
      "Einige Adjektive ändern ihre Bedeutung mit *ser* oder *estar*:\n- *estar listo* – fertig sein / *ser listo* – klug sein\n- *estar aburrido* – sich langweilen / *ser aburrido* – langweilig sein\n- *estar malo* – krank / verdorben sein / *ser malo* – schlecht, böse sein",
      [("El celular está roto.", "Das Handy ist kaputt."), ("Las camisas ya están planchadas.", "Die Hemden sind schon gebügelt."),
       ("¿La farmacia está abierta?", "Hat die Apotheke offen?"), ("Su ropa estará lista mañana.", "Ihre Wäsche ist morgen fertig.")],
      [L("La ventana está ___ (abrir).", "abierta", "ventana ist weiblich → abierta.", de="Das Fenster ist offen."),
       L("Los zapatos están ___ (romper).", "rotos", "Mehrzahl, männlich → rotos.", de="Die Schuhe sind kaputt."),
       L("El aire acondicionado está ___ (apagar).", "apagado", "männlich → apagado.", de="Die Klimaanlage ist aus."),
       L("He ___ (cerrar) la puerta.", "cerrado", "Nach haber bleibt -o.", de="Ich habe die Tür abgeschlossen."),
       A("»Die Pizza ist fertig.«", ["La pizza está lista.", "La pizza es lista."], 0, "fertig = estar listo."),
       A("»Der Film ist langweilig.«", ["La película es aburrida.", "La película está aburrida."], 0, "Eigenschaft → ser aburrido."),
       U("Die Bank ist geschlossen.", ["El banco está cerrado."], "estar + cerrado."),
       B("Die Hemden sind noch nicht gebügelt.", ["Las", "camisas", "todavía", "no", "están", "planchadas."], "Zustand → estar, angepasst.")],
      typische_fehler=["*La tienda es cerrada* – Zustand mit **estar**: *La tienda está cerrada.*", "*Estoy aburrido* heißt »mir ist langweilig«, nicht »ich bin langweilig«."]),

    G("g28", "Vorher, nachher: antes de, después de, al", "Mit Infinitiv statt Nebensatz.",
      "Wo das Deutsche einen Nebensatz braucht, nimmt das Spanische gern **Präposition + Infinitiv**:\n\n"
      "- ***antes de** salir* – bevor ich gehe / vor dem Gehen\n- ***después de** cenar* – nach dem Abendessen / nachdem wir gegessen haben\n- ***al** llegar* – beim Ankommen / als ich ankam\n- ***sin** decir nada* – ohne etwas zu sagen\n- ***para** + Infinitiv* – um … zu (kennst du schon)\n\n"
      "Das funktioniert, wenn **dieselbe Person** beide Dinge tut: *Antes de salir, cierro la ventana.* – Bevor ich gehe, schließe ich das Fenster.\n\n"
      "Mit Nomen: *antes de la fiesta, después del almuerzo* (de + el = del).\n\n"
      "Reflexive Pronomen hängen am Infinitiv: *antes de acostar**me***, *después de duchar**nos***.",
      [("Antes de salir, llama a tu madre.", "Bevor du gehst, ruf deine Mutter an."), ("Después de cenar fuimos a bailar.", "Nach dem Abendessen sind wir tanzen gegangen."),
       ("Al llegar al hotel, me duché.", "Als ich im Hotel ankam, habe ich geduscht."), ("Se fue sin decir nada.", "Er ist gegangen, ohne etwas zu sagen.")],
      [L("___ de comer, me lavo las manos. (vorher)", "Antes", "bevor → antes de.", de="Vor dem Essen wasche ich mir die Hände."),
       L("Después ___ la fiesta, fuimos a la playa.", "de", "después de + Nomen.", de="Nach der Feier sind wir an den Strand gegangen."),
       L("___ llegar, te llamo. (beim)", "Al", "al + Infinitiv = beim/als.", de="Wenn ich ankomme, rufe ich dich an."),
       L("Después ___ almuerzo descansamos.", "del", "de + el = del.", de="Nach dem Mittagessen ruhen wir uns aus."),
       A("»Bevor ich ins Bett gehe, lese ich.«", ["Antes de acostarme, leo.", "Antes de me acuesto, leo.", "Antes acostarme, leo."], 0, "antes de + Infinitiv, Pronomen angehängt."),
       A("»Er ist gegangen, ohne zu bezahlen.«", ["Se fue sin pagar.", "Se fue sin pagando."], 0, "sin + Infinitiv."),
       U("Nach dem Abendessen gehen wir tanzen.", ["Después de cenar vamos a bailar.", "Después de la cena vamos a bailar.", "Después de cenar, vamos a bailar."], "después de + Infinitiv."),
       B("Ruf mich an, bevor du kommst.", ["Llámame", "antes", "de", "venir."], "antes de + venir.")],
      typische_fehler=["*Antes de salgo* – nach *antes de* steht der Infinitiv: **antes de salir**.", "*sin pagando* – nach Präpositionen immer Infinitiv."]),

    G("g29", "Meinung sagen und begründen", "Creo que, me parece que, porque, por eso.",
      "So sagst du ruhig und klar, was du denkst:\n\n"
      "- ***Creo que** …* – Ich glaube, dass …\n- ***Pienso que** …* – Ich denke, dass …\n- ***Me parece que** …* – Mir scheint, dass …\n- ***En mi opinión,** …* – Meiner Meinung nach …\n- ***Para mí,** …* – Für mich …\n\n"
      "Zustimmen und widersprechen: ***Estoy de acuerdo.*** – ***No estoy de acuerdo.*** – ***Tienes razón.*** – ***Depende.*** (Kommt drauf an.)\n\n"
      "Begründen:\n- **porque** – weil (mitten im Satz): *No voy **porque** estoy cansado.*\n- **como** – da (am Satzanfang): ***Como** estoy cansado, no voy.*\n- **por eso** – deshalb: *Estoy cansado, **por eso** no voy.*\n- **sin embargo** – trotzdem, jedoch\n\n"
      "Achtung: Verneint (*No creo que …*) verlangt das Spanische eine andere Verbform, den Subjuntivo. Den lernst du in B1. Bis dahin: *Creo que no.* – Ich glaube nicht.\n\n"
      "Unterscheide: **¿por qué?** (warum?, getrennt mit Akzent) – **porque** (weil, zusammen).",
      [("Creo que es demasiado caro.", "Ich glaube, das ist zu teuer."), ("En mi opinión, el norte es más bonito.", "Meiner Meinung nach ist der Norden schöner."),
       ("Llueve, por eso no vamos a la playa.", "Es regnet, deshalb gehen wir nicht an den Strand."), ("¿Por qué no vienes? – Porque tengo trabajo.", "Warum kommst du nicht? – Weil ich Arbeit habe.")],
      [L("No vamos ___ hace mal tiempo. (weil)", "porque", "weil → porque.", de="Wir gehen nicht, weil schlechtes Wetter ist."),
       L("¿___ no vienes? (warum)", "Por qué", "Frage warum → ¿por qué?", de="Warum kommst du nicht?"),
       L("___ no hay autobús, tomamos un taxi. (da)", "Como", "da am Satzanfang → como.", de="Da kein Bus fährt, nehmen wir ein Taxi."),
       L("Estoy cansado, ___ eso me quedo en casa.", "por", "deshalb → por eso.", de="Ich bin müde, deshalb bleibe ich zu Hause."),
       A("»Du hast recht.«", ["Tienes razón.", "Eres razón.", "Estás razón."], 0, "Recht haben = tener razón."),
       A("»Ich stimme dir zu.«", ["Estoy de acuerdo contigo.", "Soy de acuerdo contigo."], 0, "estar de acuerdo."),
       U("Ich glaube, dass du recht hast.", ["Creo que tienes razón."], "creo que + Präsens."),
       B("Meiner Meinung nach lohnt es sich.", ["En", "mi", "opinión,", "vale", "la", "pena."], "En mi opinión + Satz.")],
      typische_fehler=["*Porqué no vienes?* – die Frage schreibt man getrennt mit Akzent: **¿Por qué?**", "*Soy de acuerdo* – richtig ist **Estoy de acuerdo**."]),

    G("g30", "Erzählen mit roten Faden", "primero, luego, después, al final – eine Reise in Worten.",
      "Mit einfachen Verbindungswörtern wird aus einzelnen Sätzen eine Geschichte:\n\n"
      "| | |\n|---|---|\n| **primero** | zuerst |\n| **luego / después** | dann, danach |\n| **más tarde** | später |\n| **entonces** | da, dann |\n| **de repente** | plötzlich |\n| **mientras** | während (+ Satz) |\n| **por último** | zuletzt |\n| **al final** | am Ende, schließlich |\n\n"
      "Ergänzen: **además** (außerdem), **también** (auch). Gegensatz: **pero** (aber), **sin embargo** (jedoch).\n\n"
      "Beispiel: *Primero fuimos a la capital. Luego tomamos un autobús al norte. De repente empezó a llover, pero al final todo salió bien.*\n\n"
      "Tipp: Erzähle abends zwei, drei Sätze über deinen Tag – laut oder per Diktat. So wird das *indefinido* zur Gewohnheit.",
      [("Primero desayunamos y luego fuimos a la playa.", "Zuerst haben wir gefrühstückt, dann sind wir an den Strand gegangen."),
       ("De repente se fue la luz.", "Plötzlich ist der Strom ausgefallen."), ("Al final perdimos el autobús.", "Am Ende haben wir den Bus verpasst."),
       ("Además, la comida fue buenísima.", "Außerdem war das Essen superlecker.")],
      [L("___, fuimos al hotel. Luego comimos. (zuerst)", "Primero", "zuerst → primero.", de="Zuerst sind wir ins Hotel gefahren. Dann haben wir gegessen."),
       L("Caminamos dos horas. ___, empezó a llover. (plötzlich)", ["De repente", "de repente"], "plötzlich → de repente.", de="Wir sind zwei Stunden gelaufen. Plötzlich fing es an zu regnen."),
       L("___ final, todo salió bien.", "Al", "am Ende → al final.", de="Am Ende ist alles gut gegangen."),
       L("El hotel es bonito y, ___, barato. (außerdem)", "además", "außerdem → además.", de="Das Hotel ist schön und außerdem günstig."),
       A("Was passt ans Ende einer Erzählung?", ["primero", "al final", "de repente"], 1, "al final = am Ende."),
       A("»während wir aßen« – welches Wort?", ["mientras", "durante"], 0, "Vor einem Satz: mientras. Vor einem Nomen: durante."),
       U("Zuerst haben wir gefrühstückt, dann sind wir an den Strand gegangen.", ["Primero desayunamos y luego fuimos a la playa.", "Primero desayunamos y después fuimos a la playa.", "Primero desayunamos, luego fuimos a la playa."], "primero … luego/después."),
       B("Zum Schluss haben wir Souvenirs gekauft.", ["Por", "último,", "compramos", "recuerdos."], "por último = zum Schluss.")],
      typische_fehler=["*durante comemos* – vor einem Satz steht **mientras**: *mientras comemos*. *durante* nur vor Nomen: *durante la cena*."]),
]
