# A2, Kapitel 6 bis 10: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(6, "Kleidung und Menschen", "Kleidung kaufen und anprobieren, Meinungen dazu, Menschen beschreiben.",
      "Trotz Hitze kleiden sich viele Menschen im Alltag ordentlich: In Behörden, Banken, Kirchen und manchen Restaurants sind kurze Hosen, Badebekleidung oder ärmellose Shirts unerwünscht, manchmal ausdrücklich verboten. Badesachen trägt man nur am Strand oder Pool. Eine lange, leichte Hose im Gepäck erspart Ärger bei Behördengängen.",
      [Lek(1, "Kleidung kaufen", "g16", """
            Vendedor | Buenas. ¿Busca algo en especial? | Guten Tag. Suchen Sie etwas Bestimmtes?
            Daniel | Sí, busco una camisa ligera de algodón. | Ja, ich suche ein leichtes Hemd aus Baumwolle.
            Vendedor | Tenemos estas en blanco, azul y verde. ¿Qué talla usa? | Die hier haben wir in Weiß, Blau und Grün. Welche Größe tragen Sie?
            Daniel | La M, creo. ¿Me puedo probar la azul? | M, glaube ich. Kann ich das blaue anprobieren?
            Vendedor | Claro, el probador está al fondo. | Natürlich, die Umkleidekabine ist hinten.
            Daniel | ¿Cuánto cuesta? | Wie viel kostet es?
            Vendedor | Cuesta mil doscientos pesos. Las dos cuestan dos mil. | Es kostet tausendzweihundert Pesos. Zwei kosten zweitausend.
            Daniel | Prefiero probarme primero una. | Ich probiere lieber erst eins an.
            """, ["Busco una camisa de algodón.", "¿Me puedo probar la azul?", "¿Cuánto cuesta?", "Prefiero la azul."]),
       Lek(2, "Steht mir das?", "g17", """
            Daniel | Carmen, ¿qué te parece esta camisa? | Carmen, wie findest du dieses Hemd?
            Carmen | El color te queda muy bien. Pero te queda un poco grande. | Die Farbe steht dir sehr gut. Aber es ist dir etwas zu groß.
            Daniel | Sí, es muy ancha. ¿Y estos pantalones? | Ja, es ist sehr weit. Und diese Hose?
            Carmen | Me encantan. Son elegantes y cómodos. | Die finde ich toll. Sie ist schick und bequem.
            Daniel | A mí no me interesa mucho la moda, pero me gustan. | Mich interessiert Mode nicht so sehr, aber sie gefällt mir.
            Carmen | Entonces pruébate la camisa en talla S. | Dann probier das Hemd in Größe S an.
            Daniel | Buena idea. ¿No te molesta esperar un momento? | Gute Idee. Stört es dich nicht, kurz zu warten?
            Carmen | Para nada. | Überhaupt nicht.
            """, ["¿Qué te parece?", "Te queda muy bien.", "Me queda grande.", "Me encantan."],
            notiz="»los pantalones« ist Mehrzahl, darum »me encantan« und »son elegantes«. Im Deutschen ist »die Hose« Einzahl."),
       Lek(3, "Menschen beschreiben", "g18", """
            Ana | ¿Quién es el chico de la foto? | Wer ist der junge Mann auf dem Foto?
            Daniel | Es mi hermano Jonas. Es alto y delgado, y tiene el pelo rubio. | Das ist mein Bruder Jonas. Er ist groß und schlank und hat blonde Haare.
            Ana | Parece serio. | Er wirkt ernst.
            Daniel | Parece serio, pero es muy gracioso. Es menor que yo. | Er wirkt ernst, ist aber sehr witzig. Er ist jünger als ich.
            Ana | ¿Y esta mochila roja es tuya? | Und ist dieser rote Rucksack deiner?
            Daniel | No, no es mía. Es suya, de mi hermano. La mía es negra. | Nein, nicht meiner. Er gehört meinem Bruder. Meiner ist schwarz.
            Ana | ¡Ustedes no se parecen nada! | Ihr seht euch überhaupt nicht ähnlich!
            """, ["Es alto y delgado.", "Tiene el pelo rubio.", "No es mía.", "La mía es negra."],
            notiz="»parecerse« heißt »sich ähnlich sehen«: »Me parezco a mi madre« = Ich sehe meiner Mutter ähnlich."),
      ],
      [L("Yo ___ (preferir) la camisa blanca.", "prefiero", "e → ie.", de="Ich nehme lieber das weiße Hemd."),
       L("¿Cuánto ___ (costar) los zapatos?", "cuestan", "o → ue, Mehrzahl.", de="Wie viel kosten die Schuhe?"),
       L("Los pantalones me ___ (quedar) grandes.", "quedan", "Mehrzahl → quedan.", de="Die Hose ist mir zu groß."),
       L("¿Es ___ esta gorra? (deine)", "tuya", "gorra weiblich → tuya.", de="Ist das deine Kappe?"),
       A("»Ich liebe dieses Kleid.«", ["Me encanta este vestido.", "Encanto este vestido."], 0, "encantar wie gustar."),
       A("»alto« heißt …", ["groß (Person)", "alt", "laut"], 0, "Falscher Freund: alto = groß."),
       U("Was hältst du von diesem Hemd?", ["¿Qué te parece esta camisa?"], "¿Qué te parece …?"),
       B("Meine Schwester ist älter als ich.", ["Mi", "hermana", "es", "mayor", "que", "yo."], "mayor que.")]),

    K(7, "Natur und Ausflüge", "Von Ausflügen erzählen, über das Wetter sprechen, Regeln im Nationalpark verstehen.",
      "Lateinamerika hat Hochgebirge (die Anden mit Gipfeln über 6.000 Metern), Regenwald, Wüsten, Vulkane, Wasserfälle und viele geschützte Gebiete. In Nationalparks zahlt man meist Eintritt, oft ist ein lokaler Führer vorgeschrieben. Buckelwale ziehen je nach Küste zu anderen Zeiten vorbei, am Pazifik etwa Juli bis Oktober, in der Karibik etwa Januar bis März. In der Karibik und am Golf von Mexiko ist zwischen Juni und November Hurrikansaison: Wettervorhersagen ernst nehmen.",
      [Lek(1, "Der Ausflug in die Berge", "g19", """
            Luis | ¿Qué tal la excursión a Jarabacoa? | Wie war der Ausflug nach Jarabacoa?
            Daniel | ¡Increíble! El guía vino al hotel a las seis y fuimos en jeep. | Unglaublich! Der Führer kam um sechs ins Hotel und wir sind mit dem Jeep gefahren.
            Luis | ¿Y pudiste subir hasta la cascada? | Und hast du es bis zum Wasserfall hinauf geschafft?
            Daniel | Sí, pero fue difícil. El guía nos dijo que el sendero era fácil… | Ja, aber es war schwer. Der Führer hat gesagt, der Weg sei leicht …
            Luis | ¡Siempre dicen eso! ¿Vieron animales? | Das sagen sie immer! Habt ihr Tiere gesehen?
            Daniel | Vimos muchos pájaros. Y en el río, una tortuga. | Wir haben viele Vögel gesehen. Und im Fluss eine Schildkröte.
            Luis | ¿Y dormiste bien después? | Und hast du danach gut geschlafen?
            Daniel | Dormí diez horas. Mi amiga durmió todavía más. | Ich habe zehn Stunden geschlafen. Meine Freundin hat noch länger geschlafen.
            """, ["El guía vino a las seis.", "¿Pudiste subir?", "Vimos muchos pájaros.", "Dormí diez horas."]),
       Lek(2, "Wieder Regen", "g20", """
            Daniel | ¡Otra vez está lloviendo! | Es regnet schon wieder!
            Carmen | Sí, acaba de empezar. Volvió a llover como ayer. | Ja, es hat gerade angefangen. Es regnet wieder wie gestern.
            Daniel | ¿Qué dice el pronóstico? | Was sagt die Vorhersage?
            Carmen | Dice que va a seguir lloviendo hasta las tres. | Sie sagt, dass es bis drei weiterregnet.
            Daniel | Bueno, en la playa no hace frío, por lo menos. | Na ja, am Strand ist es wenigstens nicht kalt.
            Carmen | Mira, el cielo está menos nublado allí. Creo que va a dejar de llover pronto. | Schau, dort ist der Himmel weniger bewölkt. Ich glaube, es hört bald auf zu regnen.
            Daniel | Entonces esperamos aquí y después salimos. | Dann warten wir hier und gehen danach los.
            """, ["Acaba de empezar.", "Volvió a llover.", "Sigue lloviendo.", "Va a dejar de llover."],
            notiz="Tropenregen ist oft kurz und heftig. Danach scheint meist schnell wieder die Sonne."),
       Lek(3, "Im Nationalpark", "g21", """
            Daniel | Buenos días. ¿Cuánto cuesta la entrada? | Guten Morgen. Was kostet der Eintritt?
            Guardaparques | Para extranjeros, quinientos pesos. ¿Tiene guía? | Für Ausländer fünfhundert Pesos. Haben Sie einen Führer?
            Daniel | No. ¿Se puede entrar sin guía? | Nein. Darf man ohne Führer hinein?
            Guardaparques | En la cueva no. Allí hay que entrar con guía. | In die Höhle nicht. Dort muss man mit Führer hineingehen.
            Daniel | Entiendo. ¿Se puede nadar en el lago? | Verstehe. Darf man im See schwimmen?
            Guardaparques | No, está prohibido. Y no se permite dar comida a los animales. | Nein, das ist verboten. Und es ist nicht erlaubt, die Tiere zu füttern.
            Daniel | ¿Hasta qué hora está abierto el parque? | Bis wann ist der Park geöffnet?
            Guardaparques | Hasta las cinco. Aquí tiene un mapa. Y por favor, llévese la basura. | Bis fünf. Hier haben Sie eine Karte. Und bitte nehmen Sie Ihren Müll mit.
            """, ["¿Cuánto cuesta la entrada?", "¿Se puede entrar sin guía?", "Está prohibido nadar.", "¿Hasta qué hora está abierto?"]),
      ],
      [L("Ayer no ___ (yo, poder) ir.", "pude", "poder → pude.", de="Gestern konnte ich nicht hingehen."),
       L("El guía nos ___ (decir) que era fácil.", "dijo", "decir → dijo.", de="Der Führer hat uns gesagt, dass es leicht war."),
       L("Acabo ___ llegar.", "de", "acabar de + Infinitiv.", de="Ich bin gerade angekommen."),
       L("¿Se ___ nadar aquí?", "puede", "se puede + Infinitiv.", de="Darf man hier schwimmen?"),
       A("»Er hat zehn Stunden geschlafen.«", ["Durmió diez horas.", "Dormió diez horas."], 0, "dormir → durmió."),
       A("»Es regnet immer noch.«", ["Sigue lloviendo.", "Sigue llover.", "Vuelve a llover."], 0, "seguir + -iendo."),
       U("Es hat aufgehört zu regnen.", ["Dejó de llover.", "Ha dejado de llover."], "dejar de + llover."),
       B("Schwimmen ist hier verboten.", ["Está", "prohibido", "nadar", "aquí."], "Está prohibido + Infinitiv.")]),

    K(8, "Alltag und Arbeit", "Den Tagesablauf beschreiben, sagen wie oft man etwas tut, über Beruf und Studium sprechen.",
      "Der Tag beginnt früh: Viele Geschäfte und Behörden öffnen um acht, manche schon um sieben. Das Mittagessen um zwölf oder eins ist die Hauptmahlzeit, abends isst man leichter. Die Frage »¿A qué te dedicas?« (Was machst du beruflich?) gehört zum Kennenlernen. Auch nach Familie und Kindern wird schnell gefragt, das ist freundliches Interesse.",
      [Lek(1, "Mein Tag", "g22", """
            Ana | ¿Cómo es un día normal para ti en Alemania? | Wie sieht ein normaler Tag für dich in Deutschland aus?
            Daniel | Me despierto a las seis y media, me ducho y me visto. | Ich wache um halb sieben auf, dusche und ziehe mich an.
            Ana | ¿Desayunas en casa? | Frühstückst du zu Hause?
            Daniel | Sí, un café y pan. Después voy a la oficina en bicicleta. | Ja, einen Kaffee und Brot. Dann fahre ich mit dem Fahrrad ins Büro.
            Ana | ¿Y a qué hora almuerzas? | Und wann isst du zu Mittag?
            Daniel | A las doce. Pero en Alemania la cena es más importante. | Um zwölf. Aber in Deutschland ist das Abendessen wichtiger.
            Ana | Aquí es al revés. ¿Y te acuestas tarde? | Hier ist es umgekehrt. Und gehst du spät ins Bett?
            Daniel | No, me acuesto a las once. De vacaciones me levanto cuando quiero. | Nein, ich gehe um elf ins Bett. Im Urlaub stehe ich auf, wann ich will.
            """, ["Me despierto a las seis y media.", "Me ducho y me visto.", "¿A qué hora almuerzas?", "Me acuesto a las once."]),
       Lek(2, "Wie oft?", "g23", """
            Carmen | ¿Qué haces en tu tiempo libre? | Was machst du in deiner Freizeit?
            Daniel | Corro tres veces por semana. Y leo mucho. | Ich gehe dreimal pro Woche laufen. Und ich lese viel.
            Carmen | ¿Vas al gimnasio? | Gehst du ins Fitnessstudio?
            Daniel | Casi nunca. Prefiero correr al aire libre. | Fast nie. Ich laufe lieber draußen.
            Carmen | Yo suelo ver series por la noche. ¿Tú ves la tele? | Ich schaue abends meistens Serien. Siehst du fern?
            Daniel | De vez en cuando. Veo películas en español para aprender. | Ab und zu. Ich schaue Filme auf Spanisch, um zu lernen.
            Carmen | ¡Buena idea! ¿Con subtítulos? | Gute Idee! Mit Untertiteln?
            Daniel | Siempre. Sin subtítulos no entiendo casi nada. | Immer. Ohne Untertitel verstehe ich fast nichts.
            """, ["Corro tres veces por semana.", "Casi nunca.", "Suelo leer por la noche.", "De vez en cuando."]),
       Lek(3, "Bei der Arbeit", "g24", """
            Luis | ¿A qué te dedicas, Daniel? | Was machst du beruflich, Daniel?
            Daniel | Soy ingeniero. Trabajo en una empresa que fabrica máquinas. | Ich bin Ingenieur. Ich arbeite in einer Firma, die Maschinen herstellt.
            Luis | ¿Te gusta tu trabajo? | Gefällt dir deine Arbeit?
            Daniel | Sí. Lo que más me gusta son mis compañeros. | Ja. Was mir am besten gefällt, sind meine Kollegen.
            Luis | Yo soy maestro. La escuela donde trabajo está en el barrio. | Ich bin Lehrer. Die Schule, in der ich arbeite, ist im Viertel.
            Daniel | ¿Y tu esposa? | Und deine Frau?
            Luis | Es enfermera en el hospital que está cerca del parque. | Sie ist Krankenschwester im Krankenhaus, das in der Nähe vom Park ist.
            Daniel | Trabajos importantes los dos. | Beides wichtige Berufe.
            """, ["¿A qué te dedicas?", "Soy ingeniero.", "Trabajo en una empresa que …", "Lo que más me gusta es …"]),
      ],
      [L("Yo ___ levanto a las siete.", "me", "yo → me.", de="Ich stehe um sieben auf."),
       L("Tengo que acostar___ temprano.", "me", "An den Infinitiv angehängt.", de="Ich muss früh ins Bett."),
       L("___ (yo, soler) leer antes de dormir.", "Suelo", "soler → suelo.", de="Ich lese gewöhnlich vor dem Schlafen."),
       L("Es la empresa ___ trabajo.", "donde", "Ort → donde.", de="Das ist die Firma, in der ich arbeite."),
       A("»Ich putze mir die Zähne.«", ["Me lavo los dientes.", "Lavo mis dientes."], 0, "Reflexiv + Artikel."),
       A("»Was mir am besten gefällt …«", ["Lo que más me gusta …", "Que más me gusta …"], 0, "lo que = was."),
       U("Ich gehe zweimal pro Woche ins Fitnessstudio.", ["Voy al gimnasio dos veces por semana.", "Voy al gimnasio dos veces a la semana."], "dos veces por semana."),
       B("Der Mann, der an der Rezeption arbeitet, ist sehr nett.", ["El", "hombre", "que", "trabaja", "en", "la", "recepción", "es", "muy", "simpático."], "que + Verb.")]),

    K(9, "Erledigungen", "Geld wechseln, Handy und Internet regeln, etwas reparieren oder waschen lassen.",
      "Geldautomaten an Banken sind sicherer als freistehende Automaten. Viele Banken verlangen pro Abhebung eine Gebühr, oft auch die eigene Bank. In Banken gibt es Wartenummern und oft einen Sicherheitsdienst am Eingang; Mütze und Sonnenbrille nimmt man dort ab. Eine lokale SIM-Karte bekommt man mit Reisepass in den Läden der Telefonanbieter, aufladen kann man fast überall.",
      [Lek(1, "In der Bank", "g25", """
            Cajera | Buenos días. Siguiente, por favor. | Guten Morgen. Der Nächste, bitte.
            Daniel | Buenos días. Quiero cambiar doscientos euros a pesos. | Guten Morgen. Ich möchte zweihundert Euro in Pesos wechseln.
            Cajera | Muy bien. Su pasaporte, por favor. | Sehr gut. Ihren Reisepass, bitte.
            Daniel | Aquí tiene. ¿A cuánto está la tasa de cambio hoy? | Bitte sehr. Wie ist heute der Wechselkurs?
            Cajera | A sesenta y cinco pesos por euro. Firme aquí, por favor. | Fünfundsechzig Pesos pro Euro. Bitte unterschreiben Sie hier.
            Daniel | ¿Me cobran comisión por el cambio? | Verlangen Sie eine Gebühr für den Umtausch?
            Cajera | No, para clientes con pasaporte no hay comisión. | Nein, für Kunden mit Reisepass gibt es keine Gebühr.
            Daniel | Perfecto. Muchas gracias por su ayuda. | Perfekt. Vielen Dank für Ihre Hilfe.
            """, ["Quiero cambiar doscientos euros a pesos.", "¿A cuánto está la tasa de cambio?", "¿Me cobran comisión?", "Gracias por su ayuda."],
            notiz="Der Wechselkurs im Dialog ist ein Beispiel. Aktuelle Kurse ändern sich täglich."),
       Lek(2, "Handy und Internet", "g26", """
            Daniel | Hola. Quiero comprar una tarjeta SIM para mi celular. | Hallo. Ich möchte eine SIM-Karte für mein Handy kaufen.
            Empleado | ¿Tiene su pasaporte? Lo necesito para registrarla. | Haben Sie Ihren Pass? Ich brauche ihn, um sie anzumelden.
            Daniel | Sí, aquí está. ¿Cuántos datos tiene? | Ja, hier ist er. Wie viel Datenvolumen hat sie?
            Empleado | Diez gigas por un mes. Si se le acaban, puede hacer una recarga en cualquier tienda. | Zehn Gigabyte für einen Monat. Wenn sie aufgebraucht sind, können Sie in jedem Laden aufladen.
            Daniel | ¿Y si no tengo señal en el campo? | Und wenn ich auf dem Land keinen Empfang habe?
            Empleado | En el campo a veces no hay señal. Si va a la montaña, descargue los mapas antes. | Auf dem Land gibt es manchmal keinen Empfang. Wenn Sie in die Berge fahren, laden Sie die Karten vorher herunter.
            Daniel | Buena idea. Cuando tengo wifi, siempre descargo todo. | Gute Idee. Wenn ich WLAN habe, lade ich immer alles herunter.
            """, ["Quiero comprar una tarjeta SIM.", "¿Cuántos datos tiene?", "Si no tengo señal …", "Cuando tengo wifi …"]),
       Lek(3, "Etwas reparieren lassen", "g27", """
            Daniel | Buenas tardes. Se me cayó el celular y la pantalla está rota. | Guten Tag. Mir ist das Handy runtergefallen und das Display ist kaputt.
            Técnico | A ver… Sí, está rota. Pero el celular funciona. | Mal sehen … Ja, es ist kaputt. Aber das Handy funktioniert.
            Daniel | ¿Me la puede cambiar? ¿Cuánto cuesta el arreglo? | Können Sie es mir austauschen? Was kostet die Reparatur?
            Técnico | Tres mil pesos. Estará listo mañana a mediodía. | Dreitausend Pesos. Es ist morgen Mittag fertig.
            Daniel | ¿Tiene garantía? | Gibt es Garantie?
            Técnico | Sí, un mes. Déjelo apagado, por favor. | Ja, einen Monat. Lassen Sie es bitte ausgeschaltet.
            Daniel | De acuerdo. Hasta mañana. | In Ordnung. Bis morgen.
            """, ["La pantalla está rota.", "¿Cuánto cuesta el arreglo?", "¿Tiene garantía?", "Estará listo mañana."],
            notiz="»Se me cayó« heißt »es ist mir runtergefallen«. So sagt man, dass etwas ohne Absicht passiert ist."),
      ],
      [L("Gracias ___ todo.", "por", "Dank → por.", de="Danke für alles."),
       L("Este regalo es ___ ti.", "para", "Empfänger → para.", de="Dieses Geschenk ist für dich."),
       L("Si ___ (llover), nos quedamos en casa.", "llueve", "Nach si: Präsens.", de="Wenn es regnet, bleiben wir zu Hause."),
       L("La pantalla está ___ (romper).", "rota", "pantalla weiblich → rota.", de="Das Display ist kaputt."),
       A("»Ich lerne Spanisch, um zu reisen.«", ["Estudio español para viajar.", "Estudio español por viajar."], 0, "um zu → para."),
       A("»Die Bank ist geschlossen.«", ["El banco está cerrado.", "El banco es cerrado."], 0, "Zustand → estar."),
       U("Wenn du willst, helfe ich dir.", ["Si quieres, te ayudo."], "si + Präsens."),
       B("Hier gibt es keinen Empfang.", ["Aquí", "no", "hay", "señal."], "no hay + Nomen.")]),

    K(10, "Kontakte pflegen", "Einladen und absagen, Meinungen austauschen, sich verabschieden und Kontakt halten.",
      "Einladungen werden herzlich ausgesprochen, aber nicht jede ist sofort verbindlich gemeint: »Tienes que venir a mi casa« ist oft erst einmal Freundlichkeit. Wer wirklich kommen soll, bekommt Tag und Uhrzeit. Absagen sagt man weich und mit Begründung, ein direktes »Nein« wirkt hart. Zum Abschied umarmt man sich unter Bekannten, und man bleibt gern per Nachricht in Kontakt.",
      [Lek(1, "Einladen und absagen", "g28", """
            Carmen | Daniel, el sábado celebramos el cumpleaños de mi madre. ¿Quieres venir? | Daniel, am Samstag feiern wir den Geburtstag meiner Mutter. Möchtest du kommen?
            Daniel | ¡Gracias por la invitación! ¿A qué hora? | Danke für die Einladung! Um wie viel Uhr?
            Carmen | A las siete. Después de cenar vamos a bailar. | Um sieben. Nach dem Essen gehen wir tanzen.
            Daniel | Me encantaría, pero el sábado estoy ocupado. Tengo una excursión. | Sehr gern, aber am Samstag habe ich keine Zeit. Ich habe einen Ausflug.
            Carmen | ¡Qué pena! ¿Y el domingo? Hacemos un almuerzo en casa. | Wie schade! Und am Sonntag? Wir machen ein Mittagessen zu Hause.
            Daniel | El domingo sí estoy libre. ¿Llevo algo? | Am Sonntag habe ich Zeit. Soll ich etwas mitbringen?
            Carmen | Si quieres, un postre. Avísame antes de salir del hotel. | Wenn du willst, einen Nachtisch. Sag mir Bescheid, bevor du vom Hotel losgehst.
            """, ["Gracias por la invitación.", "Me encantaría, pero estoy ocupado.", "¿Llevo algo?", "Avísame antes de salir."],
            notiz="»Me encantaría« (ich würde sehr gern) ist eine Höflichkeitsform des Konditionals. Sie kommt in B1, hier lernst du sie als feste Wendung."),
       Lek(2, "Meinungen austauschen", "g29", """
            Luis | ¿Qué te parece el país hasta ahora? | Wie findest du das Land bis jetzt?
            Daniel | Me encanta. Creo que la gente es muy abierta. | Ich liebe es. Ich finde, die Leute sind sehr offen.
            Luis | ¿Y qué es lo más difícil para ti? | Und was ist für dich am schwierigsten?
            Daniel | El ruido, sin duda. Por eso prefiero los pueblos pequeños. | Der Lärm, ganz klar. Deshalb mag ich lieber kleine Orte.
            Luis | Tienes razón, la capital es muy ruidosa. Pero vale la pena visitarla. | Du hast recht, die Hauptstadt ist sehr laut. Aber es lohnt sich, sie zu besuchen.
            Daniel | Estoy de acuerdo. Como me interesa la historia, me gustó mucho el centro histórico. | Da stimme ich zu. Da mich Geschichte interessiert, hat mir die Altstadt sehr gefallen.
            Luis | En mi opinión, es lo más bonito del país. | Meiner Meinung nach ist sie das Schönste im Land.
            """, ["Creo que la gente es muy abierta.", "Por eso prefiero …", "Tienes razón.", "Estoy de acuerdo."]),
       Lek(3, "Abschied", "g30", """
            Carmen | ¿Entonces te vas mañana? | Du reist also morgen ab?
            Daniel | Sí, mi vuelo sale a las tres. Voy a extrañar todo esto. | Ja, mein Flug geht um drei. Ich werde das alles vermissen.
            Carmen | ¿Qué fue lo mejor del viaje? | Was war das Beste an der Reise?
            Daniel | Primero, la gente. Luego, el mar. Y, por último, la comida de tu madre. | Erstens die Leute. Dann das Meer. Und zuletzt das Essen deiner Mutter.
            Carmen | ¡Ja, ja! Se lo diré. Fueron unas semanas inolvidables, ¿verdad? | Haha! Ich werde es ihr sagen. Es waren unvergessliche Wochen, nicht wahr?
            Daniel | Sí. Te agradezco mucho todo. Seguimos en contacto. | Ja. Ich danke dir für alles. Wir bleiben in Kontakt.
            Carmen | Claro. ¡Buen viaje y hasta pronto! | Klar. Gute Reise und bis bald!
            """, ["Voy a extrañar todo esto.", "Primero …, luego …, por último …", "Te agradezco mucho.", "¡Hasta pronto!"]),
      ],
      [L("___ de salir, cierra la ventana. (bevor)", "Antes", "bevor → antes de.", de="Bevor du gehst, schließ das Fenster."),
       L("Después ___ cenar fuimos a bailar.", "de", "después de + Infinitiv.", de="Nach dem Essen sind wir tanzen gegangen."),
       L("No voy ___ estoy cansado. (weil)", "porque", "weil → porque.", de="Ich gehe nicht, weil ich müde bin."),
       L("___ final, todo salió bien.", "Al", "am Ende → al final.", de="Am Ende ist alles gut gegangen."),
       A("»Du hast recht.«", ["Tienes razón.", "Eres razón."], 0, "tener razón."),
       A("»Ich werde dich vermissen.«", ["Te voy a extrañar.", "Te voy a perder."], 0, "vermissen = extrañar."),
       U("Danke für die Einladung.", ["Gracias por la invitación."], "Dank → por."),
       B("Wir bleiben in Kontakt.", ["Seguimos", "en", "contacto."], "seguir en contacto.")]),
]
