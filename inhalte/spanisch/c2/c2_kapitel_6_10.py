# C2, Kapitel 6 bis 10: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(6, "Gesundheit und Fachsprache", "Mit Fachärzten sprechen, Krankenhausalltag verstehen, über Vorsorge reden.",
      "Das Gesundheitswesen der Dominikanischen Republik ist zweigeteilt: öffentliche Krankenhäuser sind günstig, aber oft überlastet; private Kliniken sind teuer und gut ausgestattet. Viele Menschen haben eine Krankenversicherung über die Arbeit (ARS). In Apotheken bekommt man vieles ohne Rezept, was in Deutschland verschreibungspflichtig ist – Vorsicht ist trotzdem geboten.",
      [Lek(1, "Beim Facharzt", "g16", """
            Doctora | Según sus análisis, padece usted hipertensión leve. | Laut Ihren Werten leiden Sie an leichtem Bluthochdruck.
            Daniel | ¿Es algo crónico? | Ist das etwas Chronisches?
            Doctora | Puede llegar a serlo si no lo controlamos. ¿Tiene cefaleas frecuentes? | Es kann chronisch werden, wenn wir es nicht kontrollieren. Haben Sie häufig Kopfschmerzen?
            Daniel | ¿Cefaleas? Ah, dolores de cabeza. Sí, a veces, sobre todo por la tarde. | Zephalgien? Ach, Kopfschmerzen. Ja, manchmal, vor allem nachmittags.
            Doctora | Vamos a hacer un diagnóstico diferencial. Le mando al cardiólogo. | Wir machen eine Differenzialdiagnose. Ich überweise Sie zum Kardiologen.
            Daniel | Mi padre tiene una cardiopatía. ¿Es hereditario? | Mein Vater hat eine Herzerkrankung. Ist das erblich?
            Doctora | Puede haber un factor genético. Y esa rojez en el brazo parece una dermatitis por el sol. | Es kann einen genetischen Faktor geben. Und diese Rötung am Arm scheint eine Sonnendermatitis zu sein.
            Daniel | ¡Cuántas palabras con -itis! Por lo menos no tengo gastritis. | Wie viele Wörter auf -itis! Wenigstens habe ich keine Gastritis.
            """, ["Padezco hipertensión.", "¿Es algo crónico?", "Me mandaron al cardiólogo.", "Tengo una dermatitis."],
            notiz="Ärzte benutzen mit Patienten meist Alltagswörter. Fachwörter wie »cefalea« stehen in Befunden und Rezepten."),
       Lek(2, "Im Krankenhaus", "g17", """
            Enfermero | Buenos días. ¿Se tomó la pastilla de las ocho? | Guten Morgen. Haben Sie die Tablette um acht genommen?
            Daniel | Sí, me la tomé entera, como dijo el médico. | Ja, ich habe sie ganz genommen, wie der Arzt gesagt hat.
            Enfermero | Bien. Mañana hay análisis: tiene que venir en ayunas. | Gut. Morgen ist Blutabnahme: Sie müssen nüchtern kommen.
            Daniel | ¿Cuándo me dan de alta? | Wann werde ich entlassen?
            Enfermero | Si el posoperatorio sigue así, el viernes. Pero luego, reposo absoluto una semana. | Wenn es nach der Operation so weitergeht, am Freitag. Aber danach eine Woche strenge Bettruhe.
            Daniel | Menos mal. Ya me leí los tres libros que traje. | Zum Glück. Ich habe die drei Bücher, die ich mitgebracht habe, schon durchgelesen.
            Enfermero | ¡Se los leyó de un tirón! ¿Y la cicatriz? ¿Le duele? | Sie haben sie in einem Zug gelesen! Und die Narbe? Tut sie weh?
            Daniel | Un poco. La anestesia fue local, así que me sé de memoria cada ruido del quirófano. | Ein bisschen. Die Betäubung war örtlich, darum kenne ich jedes Geräusch im OP auswendig.
            """, ["Me tomé toda la pastilla.", "Venga en ayunas.", "Mañana me dan de alta.", "Me leí el libro de un tirón."]),
       Lek(3, "Gesund leben", "g18", """
            Luis | Nada más llegar a casa, me tiro en el sofá. No hago nada de ejercicio. | Kaum bin ich zu Hause, werfe ich mich aufs Sofa. Ich mache überhaupt keinen Sport.
            Daniel | El sedentarismo es un problema serio. ¿Y la alimentación? | Bewegungsmangel ist ein ernstes Problem. Und die Ernährung?
            Luis | Con comer bien no basta, dice mi médico. Hay que moverse. | Gut essen allein reicht nicht, sagt mein Arzt. Man muss sich bewegen.
            Daniel | ¿Te haces un chequeo cada año? | Lässt du dich jedes Jahr durchchecken?
            Luis | Debería. Con lo que trabajo, nunca tengo tiempo. Sufro de agotamiento. | Sollte ich. Bei all der Arbeit habe ich nie Zeit. Ich leide an Erschöpfung.
            Daniel | Eso también afecta al bienestar emocional. El desgaste se acumula. | Das wirkt sich auch auf das seelische Wohlbefinden aus. Die Belastung sammelt sich an.
            Luis | Mi abuela tiene noventa y cinco años. Con ser tan mayor, camina cada día. | Meine Großmutter ist fünfundneunzig. Obwohl sie so alt ist, geht sie jeden Tag spazieren.
            Daniel | ¡Ahí está el secreto de su longevidad! Venga: ¡a caminar! | Da liegt das Geheimnis ihrer Langlebigkeit! Los: Spazieren gehen!
            """, ["Nada más llegar, me acosté.", "Con comer bien no basta.", "¡A caminar!", "Más vale prevención que cura."],
            notiz="»Con lo que trabajo« (bei all der Arbeit) ist eine feste Wendung: con lo que + Verb = angesichts dessen, wie viel …"),
      ],
      [L("La ___ es la inflamación del estómago.", "gastritis", "-itis.", de="Die Gastritis ist die Entzündung des Magens."),
       A("Welches Genus hat »el síntoma«?", ["männlich", "weiblich"], 0, "-ma griechisch."),
       L("Me ___ (comer) toda la pizza.", "comí", "comerse.", de="Ich habe die ganze Pizza gegessen."),
       A("Welcher Satz ist natürlich?", ["Bebo agua.", "Me bebo agua."], 0, "unbestimmte Menge."),
       L("Nada más ___ (llegar), se durmió.", "llegar", "nada más + Infinitiv.", de="Kaum angekommen, schlief er ein."),
       L("¡___ dormir, niños!", "A", "Aufforderung.", de="Ab ins Bett, Kinder!"),
       L("Venga en ___ para el análisis.", "ayunas", "nüchtern.", de="Kommen Sie nüchtern zur Blutabnahme."),
       B("Morgen werde ich entlassen.", ["Mañana", "me", "dan", "de", "alta."], "dar de alta.")]),

    K(7, "Literatur", "Romane lesen, Erzähltechniken erkennen, über Bücher sprechen.",
      "Die großen Namen der lateinamerikanischen Literatur – Gabriel García Márquez, Jorge Luis Borges, Julio Cortázar, Isabel Allende – sind weltberühmt. Der kubanische Autor Alejo Carpentier prägte 1949 den Begriff »lo real maravilloso«. Aus der Dominikanischen Republik stammen unter anderem Juan Bosch, Pedro Mir und Aída Cartagena Portalatín; in den USA schreiben Julia Álvarez und Junot Díaz über dominikanische Erfahrungen.",
      [Lek(1, "Ein Leseabend", "g19", """
            Ana | ¿Qué estás leyendo? Te vi echarte a reír hace un momento. | Was liest du? Ich habe dich vorhin in Lachen ausbrechen sehen.
            Daniel | Una novela corta. Hay una escena en la que el abuelo rompe a llorar en la boda… y todos estallan en carcajadas. | Eine Novelle. Es gibt eine Szene, in der der Großvater bei der Hochzeit in Tränen ausbricht … und alle in schallendes Gelächter ausbrechen.
            Ana | ¿Por qué se ríen? | Warum lachen sie?
            Daniel | Porque llora de alegría y al mismo tiempo se le cae el pastel. Luego se echa a correr detrás del perro. | Weil er vor Freude weint und ihm gleichzeitig die Torte herunterfällt. Dann rennt er dem Hund hinterher.
            Ana | Suena a lo real maravilloso. | Klingt nach dem wunderbaren Wirklichen.
            Daniel | Un poco. Al final la protagonista se queda mirando el mar, ensimismada. | Ein bisschen. Am Ende bleibt die Protagonistin stehen und schaut aufs Meer, in Gedanken versunken.
            Ana | Me encanta cuando un libro deja ese desasosiego. | Ich liebe es, wenn ein Buch diese Unruhe hinterlässt.
            Daniel | Y el narrador omnisciente nunca explica nada. Es casi una alegoría. | Und der allwissende Erzähler erklärt nie etwas. Es ist fast eine Allegorie.
            """, ["Se echó a correr.", "Rompió a llorar.", "Todos estallaron en carcajadas.", "Se quedó mirando el mar."]),
       Lek(2, "In der Buchhandlung", "g20", """
            Librero | ¿Busca algo en especial? | Suchen Sie etwas Bestimmtes?
            Daniel | Sí, una antología de poesía caribeña. Y el último poemario de una autora joven. | Ja, eine Anthologie karibischer Lyrik. Und den neuesten Gedichtband einer jungen Autorin.
            Librero | Este lo publicó una casa editora pequeña. Escribe en verso libre, bajo seudónimo. | Diesen hat ein kleines Verlagshaus veröffentlicht. Sie schreibt in freien Versen, unter Pseudonym.
            Daniel | Leí una reseña muy buena. Por cierto, este ensayo es de España, ¿no? Dice «a mi padre le vi ayer». | Ich habe eine sehr gute Rezension gelesen. Übrigens, dieser Essay ist aus Spanien, oder? Da steht »a mi padre le vi ayer«.
            Librero | Sí, eso es leísmo. Allá es muy común. Aquí diríamos «lo vi». | Ja, das ist Leísmo. Dort ist das sehr verbreitet. Hier würden wir »lo vi« sagen.
            Daniel | ¿Y esto? «La dije que viniera.» | Und das? »La dije que viniera.«
            Librero | Eso es laísmo, y ese sí se considera un error. Debe de ser una errata… o un personaje madrileño. | Das ist Laísmo, und der gilt als Fehler. Das muss ein Druckfehler sein … oder eine Figur aus Madrid.
            Daniel | ¡Ja! Me lo llevo. ¿Le pago aquí? | Haha! Ich nehme es. Bezahle ich hier bei Ihnen?
            """, ["A mi padre lo vi ayer.", "Le dije que viniera.", "Escribe bajo seudónimo.", "¿Le ayudo en algo?"],
            notiz="»¿Le pago aquí?« ist Standard: pagar a alguien → indirektes Objekt le. Das Höflichkeits-le (»¿Le ayudo?«) ist in Lateinamerika verbreitet."),
       Lek(3, "Der Lesekreis", "g21", """
            Carmen | Hoy comentamos el capítulo cinco. ¿Qué les pareció la voz narrativa? | Heute besprechen wir Kapitel fünf. Wie fanden Sie die Erzählstimme?
            Daniel | Me impresionó el estilo indirecto libre. «¿Dónde se habría metido? No, no podía ser.» | Mich hat die erlebte Rede beeindruckt. »Wo mochte er stecken? Nein, das konnte nicht sein.«
            Carmen | Exacto. No dice «pensó que…»; estamos dentro de la cabeza de la protagonista. | Genau. Da steht nicht »sie dachte, dass …«; wir sind im Kopf der Protagonistin.
            Luis | A mí me costó. Luego viene un monólogo interior de diez páginas sin un punto. | Mir fiel es schwer. Danach kommt ein innerer Monolog von zehn Seiten ohne einen Punkt.
            Carmen | Es el clímax de la novela. Toda la saga familiar se concentra ahí. | Das ist der Höhepunkt des Romans. Die ganze Familiensaga konzentriert sich dort.
            Daniel | ¿Y les parece verosímil que vuelva al pueblo después de todo? | Und finden Sie es glaubwürdig, dass sie nach allem ins Dorf zurückkehrt?
            Luis | A mí no. Le falta verosimilitud. El epílogo lo explica demasiado. | Ich nicht. Es fehlt an Glaubwürdigkeit. Der Epilog erklärt es zu sehr.
            Carmen | Para el próximo mes, lean el prólogo de la segunda parte. | Für nächsten Monat lesen Sie das Vorwort des zweiten Teils.
            """, ["¿Dónde se habría metido?", "Mañana se lo diría todo.", "La historia no es verosímil.", "Es un largo monólogo interior."]),
      ],
      [L("Al ver al perro, se echó ___ correr.", "a", "echarse a.", de="Als er den Hund sah, rannte er los."),
       L("La niña ___ a llorar. (brach aus)", "rompió", "romper a.", de="Das Mädchen brach in Tränen aus."),
       L("Se quedó ___ (pensar) mucho tiempo.", "pensando", "quedarse + Gerundio.", de="Er blieb lange in Gedanken."),
       L("A Pedro ___ vi ayer. (Standard)", "lo", "direktes Objekt.", de="Pedro habe ich gestern gesehen."),
       A("»La dije la verdad« enthält …", ["Laísmo", "Loísmo"], 0, "la statt le."),
       A("»¿Y si no volvía? Dios mío.« ist …", ["erlebte Rede", "direkte Rede"], 0, "ohne Einleitung, dritte Person."),
       L("¿Dónde ___ (estar) a esas horas? (Vermutung)", "estaría", "Konditional der Vermutung.", de="Wo mochte er um diese Zeit sein?"),
       B("Sie veröffentlichte unter Pseudonym.", ["Publicó", "con", "seudónimo."], "seudónimo.")]),

    K(8, "Humor und Sprachspiel", "Wortspiele verstehen, Endungen deuten, Sprichwörter passend einsetzen.",
      "Humor ist in der Karibik allgegenwärtig: Man nimmt sich gegenseitig auf den Arm, gibt Spitznamen nach Aussehen (»el Gordo«, »la Flaca«) und kommentiert alles mit einem Spruch. Spitznamen sind meist liebevoll gemeint, auch wenn sie für Deutsche direkt klingen. Sprichwörter hört man besonders von älteren Menschen.",
      [Lek(1, "Doppeldeutig", "g22", """
            Luis | ¿Qué le dijo un banco a otro banco? | Was sagte eine Bank zur anderen Bank?
            Daniel | No sé… ¿qué? | Weiß nicht … was?
            Luis | «¡Qué sentado estás!» | »Wie du dasitzt!«
            Daniel | Ja… ya capto. Es un juego de palabras: banco para sentarse y banco de dinero. | Haha … jetzt verstehe ich. Ein Wortspiel: Bank zum Sitzen und Bank fürs Geld.
            Luis | Eso es la polisemia. Aquí vivimos de la ambigüedad. | Das ist die Mehrdeutigkeit. Hier leben wir von der Doppeldeutigkeit.
            Daniel | Ayer dije que necesitaba un gato para el carro y mi vecina me ofreció su mascota. | Gestern sagte ich, ich brauche einen Wagenheber fürs Auto, und meine Nachbarin bot mir ihre Katze an.
            Luis | ¡Qué ocurrencia! Lo hizo con sorna, seguro. | Was für ein Einfall! Das hat sie bestimmt mit Spott gemacht.
            Daniel | Puede ser. Todavía me cuesta captar la ironía. Pero le veo la gracia. | Kann sein. Mir fällt es noch schwer, die Ironie zu verstehen. Aber ich finde es lustig.
            """, ["Es un juego de palabras.", "No captó la ironía.", "¡Qué ocurrencias tienes!", "No le veo la gracia."]),
       Lek(2, "Groß und klein", "g23", """
            Carmen | ¿Cómo es el pueblo de tu novio? | Wie ist das Dorf deines Freundes?
            Ana | Un pueblucho perdido en la montaña. Viven en una casucha preciosa, eso sí. | Ein Kaff, verloren in den Bergen. Sie wohnen in einem winzigen, aber hübschen Häuschen, immerhin.
            Daniel | ¿«Casucha preciosa»? ¿No es despectivo? | »Hübsche Bruchbude«? Ist das nicht abwertend?
            Ana | Con cariño, no. Depende del tono. Pero su primo, el grandullón, llegó en un carrazo. | Liebevoll nicht. Es hängt vom Ton ab. Aber sein Cousin, der große Kerl, kam in einem Prachtschlitten.
            Carmen | ¿El ricachón que dio un portazo en la boda? | Der Geldsack, der auf der Hochzeit die Tür zugeknallt hat?
            Ana | Ese. Es un solterón cabezón. No escucha a nadie. | Genau der. Ein dickköpfiger ewiger Junggeselle. Er hört auf niemanden.
            Daniel | Y entonces, ¿qué animalejo era ese que traía? | Und was war das für ein Viech, das er dabeihatte?
            Ana | Una iguana. ¡Esperen un momentito, que les enseño la foto! | Ein Leguan. Wartet einen kleinen Moment, ich zeige euch das Foto!
            """, ["Es un pueblucho aburrido.", "Llegó en un carrazo.", "Dio un portazo y se fue.", "Espérame un momentito."],
            notiz="Abwertende Endungen hängen stark vom Ton ab. Unter Freunden können sie zärtlich klingen, gegenüber Fremden beleidigend."),
       Lek(3, "Wie das Sprichwort sagt", "g24", """
            Abuela | ¿Todavía no has mandado la solicitud? Camarón que se duerme… | Du hast die Bewerbung immer noch nicht abgeschickt? Wer schläft …
            Daniel | …se lo lleva la corriente. Ya sé, doña Rosa. Mañana la mando. | … den nimmt die Strömung mit. Ich weiß, Doña Rosa. Morgen schicke ich sie ab.
            Abuela | Del dicho al hecho hay mucho trecho, mijo. | Versprechen und Halten ist zweierlei, mein Junge.
            Daniel | Es que quería postularme a tres puestos a la vez. | Ich wollte mich halt auf drei Stellen gleichzeitig bewerben.
            Abuela | El que mucho abarca poco aprieta. Más vale pájaro en mano que cien volando. | Wer zu viel anpackt, schafft nichts. Lieber den Spatz in der Hand als die Taube auf dem Dach.
            Daniel | Usted tiene un refranero para todo. | Sie haben für alles ein Sprichwort.
            Abuela | Y si no te cogen, no hay mal que por bien no venga. | Und wenn sie dich nicht nehmen: Alles Schlechte hat auch sein Gutes.
            Daniel | Entonces mejor me callo: en boca cerrada no entran moscas. | Dann halte ich lieber den Mund: Schweigen ist Gold.
            """, ["Como dice el refrán, …", "Camarón que se duerme…", "Más vale tarde que nunca.", "No hay mal que por bien no venga."],
            notiz="»Mijo / mija« (mi hijo / mi hija) ist eine liebevolle Anrede älterer Menschen, auch für Nicht-Verwandte. »Coger« ist in der Karibik neutral (nehmen), in Teilen Lateinamerikas aber vulgär – im Zweifel »tomar« oder »aceptar« sagen."),
      ],
      [L("Santo Domingo es ___ capital del país.", "la", "Hauptstadt.", de="Santo Domingo ist die Hauptstadt des Landes."),
       L("Invirtió todo ___ capital.", "el", "Geld.", de="Er investierte sein ganzes Kapital."),
       A("»Hice cola una hora« heißt …", ["Ich stand eine Stunde an.", "Ich klebte eine Stunde."], 0, "hacer cola."),
       L("Marcó un ___ (gol + -azo).", "golazo", "-azo.", de="Er schoss ein Traumtor."),
       A("»Un cuartucho« klingt …", ["abwertend", "liebevoll groß"], 0, "-ucho."),
       L("Camarón que se duerme se lo lleva la ___.", "corriente", "Sprichwort.", de="Wer schläft, verliert."),
       A("Was passt, wenn jemand zu viele Projekte gleichzeitig anfängt?", ["El que mucho abarca poco aprieta.", "Más vale tarde que nunca."], 0, "zu viel."),
       B("Besser spät als nie.", ["Más", "vale", "tarde", "que", "nunca."], "Sprichwort.")]),

    K(9, "Wissenschaft und Schreiben", "Studien lesen, Quellen wiedergeben, längere Texte klar gliedern.",
      "Die älteste Universität Amerikas ist nach eigener Darstellung die Universidad Autónoma de Santo Domingo, gegründet 1538 (der Anspruch ist historisch umstritten). Heute gibt es im Land zahlreiche Universitäten. Wissenschaftliche Arbeiten auf Spanisch folgen ähnlichen Regeln wie im Deutschen; zitiert wird meist nach APA.",
      [Lek(1, "Die Studie", "g25", """
            Investigadora | Gracias por venir. Les presento los resultados del estudio sobre los arrecifes. | Danke fürs Kommen. Ich stelle Ihnen die Ergebnisse der Studie über die Korallenriffe vor.
            Daniel | ¿Cómo se eligió la muestra? | Wie wurde die Stichprobe ausgewählt?
            Investigadora | Se analizaron cuarenta puntos de la costa. Es una muestra representativa. | Es wurden vierzig Punkte an der Küste untersucht. Es ist eine repräsentative Stichprobe.
            Daniel | ¿Y qué se desprende de los datos? | Und was geht aus den Daten hervor?
            Investigadora | Los datos parecen indicar una relación entre la temperatura y el blanqueamiento. | Die Daten scheinen auf einen Zusammenhang zwischen Temperatur und Korallenbleiche hinzudeuten.
            Daniel | ¿Es estadísticamente significativa? | Ist er statistisch signifikant?
            Investigadora | Sí. No obstante, cabe señalar que podría haber un sesgo: medimos solo en verano. | Ja. Allerdings ist darauf hinzuweisen, dass es eine Verzerrung geben könnte: Wir haben nur im Sommer gemessen.
            Daniel | Entonces habrá que corroborarlo con más evidencia empírica. | Dann muss man es mit weiteren empirischen Belegen erhärten.
            """, ["Cabe señalar que la muestra es pequeña.", "Los datos parecen indicar que …", "De los datos se desprende que …", "Se analizaron cuarenta muestras."]),
       Lek(2, "Die Hausarbeit", "g26", """
            Profesor | Su trabajo está bien, pero tiene que diferenciar mejor las fuentes. | Ihre Arbeit ist gut, aber Sie müssen die Quellen besser unterscheiden.
            Daniel | ¿En qué sentido? | In welchem Sinne?
            Profesor | Escribe «dice» diez veces. Use otros verbos: la autora sostiene, matiza, admite… | Sie schreiben zehnmal »sagt«. Benutzen Sie andere Verben: Die Autorin vertritt, schränkt ein, gibt zu …
            Daniel | Entendido. Y aquí, donde el otro autor no está de acuerdo… | Verstanden. Und hier, wo der andere Autor nicht einverstanden ist …
            Profesor | Escriba: «García refuta esta tesis» o «discrepa de esta interpretación». Y ojo: «niega que sea así», con subjuntivo. | Schreiben Sie: »García widerlegt diese These« oder »teilt diese Deutung nicht«. Und Achtung: »bestreitet, dass es so sei«, mit Subjuntivo.
            Daniel | ¿Puedo parafrasear o necesito la cita textual? | Kann ich umschreiben, oder brauche ich das wörtliche Zitat?
            Profesor | Parafrasee, pero siempre con la fuente. Si no, es plagio. Y consulte la fuente primaria. | Umschreiben Sie, aber immer mit Quelle. Sonst ist es ein Plagiat. Und ziehen Sie die Primärquelle heran.
            Daniel | Gracias. A juicio de usted, ¿está completa la bibliografía? | Danke. Ist das Literaturverzeichnis Ihrer Ansicht nach vollständig?
            """, ["La autora sostiene que …", "Niega que sea así.", "A juicio de los expertos, …", "Discrepo de esa interpretación."]),
       Lek(3, "Der Bericht", "g27", """
            Carmen | ¿Ya redactaste el informe para la fundación? | Hast du den Bericht für die Stiftung schon verfasst?
            Daniel | Tengo un borrador. Te lo mando. Dime si tiene cohesión. | Ich habe einen Entwurf. Ich schicke ihn dir. Sag mir, ob er zusammenhängend ist.
            Carmen | En el primer apartado repites «el informe» cinco veces. Usa «dicho informe» o «el citado documento». | Im ersten Abschnitt wiederholst du fünfmal »der Bericht«. Benutze »besagter Bericht« oder »das genannte Dokument«.
            Daniel | Vale. ¿Y aquí? «Entrevistamos a la directora y al alcalde; este último no quiso hablar.» | Gut. Und hier? »Wir interviewten die Direktorin und den Bürgermeister; Letzterer wollte nicht sprechen.«
            Carmen | Perfecto. Y en la tabla: «Los dos proyectos costaron diez y veinte mil pesos, respectivamente». | Perfekt. Und bei der Tabelle: »Die beiden Projekte kosteten zehn- bzw. zwanzigtausend Pesos.«
            Daniel | ¿Pongo la explicación en una nota al pie? | Setze ich die Erklärung in eine Fußnote?
            Carmen | Sí. Y añade un resumen ejecutivo al principio. Los directivos solo leen eso. | Ja. Und füge am Anfang eine Zusammenfassung hinzu. Die Führungskräfte lesen nur das.
            Daniel | Ambas cosas, hechas para mañana. | Beides erledigt bis morgen.
            """, ["Dicho informe se publicó ayer.", "Este último no contestó.", "… respectivamente.", "Te mando el borrador."]),
      ],
      [L("___ señalar que el estudio tiene limitaciones.", "Cabe", "Hinweisformel.", de="Es ist darauf hinzuweisen, dass die Studie Grenzen hat."),
       L("Se ___ (analizar) trescientas encuestas.", "analizaron", "se + Plural.", de="Es wurden dreihundert Fragebögen ausgewertet."),
       A("Was klingt vorsichtiger?", ["Los datos demuestran …", "Los datos sugieren …"], 1, "Hedging."),
       L("El ministro niega que ___ (haber) recortes.", "haya", "negar que + Subjuntivo.", de="Der Minister bestreitet, dass es Kürzungen gibt."),
       L("A ___ de los expertos, es seguro.", "juicio", "a juicio de.", de="Nach Ansicht der Experten ist es sicher."),
       L("___ ley entrará en vigor en enero. (genannt, ohne Artikel)", "Dicha", "dicha ohne Artikel.", de="Das genannte Gesetz tritt im Januar in Kraft."),
       A("»Llamé a Ana y a Luis; este último no contestó.« Wer ging nicht ran?", ["Luis", "Ana"], 0, "zuletzt genannt."),
       B("Ich schicke dir den Entwurf.", ["Te", "mando", "el", "borrador."], "borrador.")]),

    K(10, "Spanisch weltweit", "Über Sprachwandel, Normen und Register sprechen – und bewusst zwischen ihnen wechseln.",
      "Spanisch ist mit rund 500 Millionen Muttersprachlern eine der meistgesprochenen Sprachen der Welt; Mexiko hat die meisten Sprecher. Die Regeln werden von 23 Akademien gemeinsam beschrieben, keine Variante gilt als »richtiger« als eine andere. In den USA leben über 40 Millionen Menschen, die zu Hause Spanisch sprechen.",
      [Lek(1, "Lehnwörter", "g28", """
            Daniel | Hoy en la radio dijeron «hacer clic», «el mitin», «el email»… ¿Cuántos anglicismos tiene el español? | Heute im Radio sagten sie »klicken«, »die Kundgebung«, »die E-Mail« … Wie viele Anglizismen hat das Spanische?
            Luis | Muchísimos. Pero también hay préstamos lingüísticos muy antiguos: huracán, hamaca, canoa. | Sehr viele. Aber es gibt auch sehr alte Lehnwörter: Hurrikan, Hängematte, Kanu.
            Daniel | ¿Del taíno? | Aus dem Taíno?
            Luis | Exacto. Y chocolate y tomate vienen del náhuatl. | Genau. Und Schokolade und Tomate kommen aus dem Nahuatl.
            Daniel | ¿Y por qué se dice «los clubes» y no «los clubs»? | Und warum sagt man »los clubes« und nicht »los clubs«?
            Luis | Porque la palabra ya está castellanizada. Las academias prefieren el plural en -es. | Weil das Wort schon eingespanischt ist. Die Akademien bevorzugen die Mehrzahl auf -es.
            Daniel | ¿Y «rascacielos»? | Und »rascacielos«?
            Luis | Es un calco del inglés: skyscraper. Y el espanglish de Nueva York ya es casi otra lengua. | Das ist eine Lehnübersetzung aus dem Englischen: skyscraper. Und das Spanglish in New York ist schon fast eine eigene Sprache.
            """, ["«Huracán» viene del taíno.", "Los clubes de béisbol.", "Hubo varios mítines.", "Es un calco del inglés."]),
       Lek(2, "Normen und Wandel", "g29", """
            Ana | ¿Viste el discurso de la presidenta de la universidad? Empezó con «queridos estudiantes y queridas estudiantes». | Hast du die Rede der Universitätspräsidentin gesehen? Sie begann mit »liebe Studenten und liebe Studentinnen«.
            Daniel | Es un desdoblamiento. ¿No sería más fácil decir «el estudiantado»? | Das ist eine Doppelnennung. Wäre es nicht einfacher, »die Studierendenschaft« zu sagen?
            Ana | Sí, esas palabras colectivas no molestan a nadie. Lo de «todes» ya genera más debate. | Ja, solche Sammelwörter stören niemanden. Das mit »todes« sorgt schon für mehr Diskussion.
            Daniel | La Real Academia defiende el masculino genérico, ¿no? | Die Real Academia verteidigt das generische Maskulinum, oder?
            Ana | Sí. Pero la norma lingüística cambia con el uso. Hace cincuenta años casi nadie decía «la jueza». | Ja. Aber die Sprachnorm ändert sich mit dem Gebrauch. Vor fünfzig Jahren sagte kaum jemand »la jueza«.
            Daniel | Y ahora es normal. Igual que escribir «guion» y «solo» sin tilde. | Und jetzt ist es normal. Genau wie »guion« und »solo« ohne Akzent zu schreiben.
            Ana | Exacto. La gramática prescriptiva dice cómo hablar; la descriptiva, cómo hablamos de verdad. | Genau. Die normative Grammatik sagt, wie man sprechen soll; die beschreibende, wie wir wirklich sprechen.
            Daniel | Y la ortografía, por suerte, es la misma para todos los hispanohablantes. | Und die Rechtschreibung ist zum Glück für alle Spanischsprachigen dieselbe.
            """, ["La presidenta inauguró el congreso.", "El profesorado apoya la reforma.", "La norma cambia con el uso.", "Solo quería saludarte."],
            notiz="Formen wie »todes« oder »tod@s« sind umstritten und werden von den Akademien nicht empfohlen. Du solltest sie verstehen; selbst benutzt du am besten Sammelwörter wie »la ciudadanía«."),
       Lek(3, "Drei Register", "g30", """
            Carmen | Te voy a poner a prueba. Di «estoy muy cansado» en tres registros. | Ich stelle dich auf die Probe. Sag »ich bin sehr müde« in drei Registern.
            Daniel | Coloquial: «Estoy muerto». Neutral: «Estoy muy cansado». Culto: «Me encuentro sumamente fatigado». | Umgangssprachlich: »Ich bin tot.« Neutral: »Ich bin sehr müde.« Gehoben: »Ich bin äußerst erschöpft.«
            Carmen | ¡Muy bien! Ahora: «Me botaron del trabajo». | Sehr gut! Jetzt: »Die haben mich rausgeworfen.«
            Daniel | Neutral: «Me despidieron». Culto: «La empresa prescindió de mis servicios». | Neutral: »Ich wurde entlassen.« Gehoben: »Das Unternehmen verzichtete auf meine Dienste.«
            Carmen | Perfecto. Hay que adecuar el tono al interlocutor. | Perfekt. Man muss den Ton an den Gesprächspartner anpassen.
            Daniel | Lo difícil es hacerlo con naturalidad, sin pensar. | Schwierig ist, es natürlich zu tun, ohne nachzudenken.
            Carmen | Eso es el dominio del idioma. Y tú ya te desenvuelves con soltura. | Das ist Sprachbeherrschung. Und du kommst schon gewandt zurecht.
            Daniel | Gracias. Aunque los tecnicismos de los abogados todavía me matan. | Danke. Obwohl mich die Fachausdrücke der Anwälte immer noch fertigmachen.
            """, ["Me encuentro sumamente fatigado.", "Se trata de una cuestión compleja.", "Hay que adecuar el tono al público.", "Habla español con soltura."],
            notiz="»Me botaron« ist in der Karibik und vielen Ländern umgangssprachlich für »entlassen«. Neutral bleibt »me despidieron«."),
      ],
      [L("En la ciudad hay muchos ___ (club, Mehrzahl).", "clubes", "-es.", de="In der Stadt gibt es viele Vereine."),
       A("Woher kommt »hamaca«?", ["aus dem Taíno", "aus dem Englischen"], 0, "indigenes Lehnwort."),
       L("Descárgate ___ app del banco.", "la", "la aplicación.", de="Lade dir die App der Bank herunter."),
       L("La ___ (Richterin) dictó sentencia.", "jueza", "weibliche Form.", de="Die Richterin verkündete das Urteil."),
       A("Welche inklusive Lösung ist unumstritten?", ["la ciudadanía", "todes"], 0, "Sammelwort."),
       L("Se ___ de un asunto delicado. (gehoben)", "trata", "se trata de.", de="Es handelt sich um eine heikle Angelegenheit."),
       A("Welche Form passt in einen Brief an eine Behörde?", ["Esto es un lío.", "Se trata de una cuestión compleja."], 1, "gehoben."),
       B("Er spricht fließend Spanisch.", ["Habla", "español", "con", "soltura."], "soltura.")]),
]
