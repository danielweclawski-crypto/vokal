# B2, Kapitel 6 bis 10: Lektionen mit Dialogen, Kultur und Abschlusstest.
from niveau_hilfen import K, Lek, L, A, U, B

KAPITEL = [
    K(6, "Gefühle und Missgeschicke", "Kleine Pannen erzählen, Enttäuschung und Versöhnung, feine Unterschiede bei Verben.",
      "Konflikte werden in der Karibik selten direkt ausgetragen. Man zeigt Enttäuschung eher indirekt und versöhnt sich oft beim gemeinsamen Essen. Eine ehrliche Entschuldigung (»Perdóname, fue sin querer«) wird sehr geschätzt. Über eigene Missgeschicke lacht man gern zusammen.",
      [Lek(1, "So ein Pech", "g16", """
            Carmen | ¿Qué te pasa? Tienes mala cara. | Was ist los? Du siehst nicht gut aus.
            Daniel | ¡Qué día! Primero se me olvidaron las llaves dentro del apartamento. | Was für ein Tag! Zuerst habe ich die Schlüssel in der Wohnung vergessen.
            Carmen | ¡Ay, qué despiste! | Oh, wie schusselig!
            Daniel | Luego se me cayó el celular al agua en la playa. | Dann ist mir am Strand das Handy ins Wasser gefallen.
            Carmen | ¿Y funciona? | Und funktioniert es?
            Daniel | No. Y para terminar, se me derramó el café en la camisa. Mira la mancha. | Nein. Und zum Schluss ist mir der Kaffee aufs Hemd gekippt. Sieh dir den Fleck an.
            Carmen | ¡Qué torpe estás hoy! ¿Se te ocurre algo bueno que haya pasado? | Wie ungeschickt du heute bist! Fällt dir etwas Gutes ein, das passiert ist?
            Daniel | Sí: no se me rompió nada más. | Ja: Mir ist nichts weiter kaputtgegangen.
            """, ["Se me olvidaron las llaves.", "Se me cayó el celular.", "¡Qué despiste!", "¿Se te ocurre algo?"],
            notiz="»Tener mala cara« = schlecht aussehen (müde, krank). »Estar torpe« = gerade ungeschickt sein."),
       Lek(2, "Enttäuscht", "g17", """
            Ana | ¿Sigues enojado con Luis? | Bist du noch sauer auf Luis?
            Daniel | Un poco. Me dolió que no viniera a mi cumpleaños. | Ein bisschen. Es hat mir wehgetan, dass er nicht zu meinem Geburtstag gekommen ist.
            Ana | ¿No te avisó? | Hat er dir nicht Bescheid gegeben?
            Daniel | No. Y me decepcionó que no me hubiera dicho nada antes. | Nein. Und es hat mich enttäuscht, dass er vorher nichts gesagt hatte.
            Ana | Creo que fue un malentendido. Pensaba que la fiesta era el sábado. | Ich glaube, es war ein Missverständnis. Er dachte, die Party wäre am Samstag.
            Daniel | ¿De verdad? Entonces siento haberme ofendido tan rápido. | Wirklich? Dann tut es mir leid, dass ich so schnell gekränkt war.
            Ana | Me pidió que te dijera que lo siente mucho. Quiere pedirte disculpas. | Er hat mich gebeten, dir zu sagen, dass es ihm sehr leidtut. Er will sich bei dir entschuldigen.
            Daniel | Bueno, no le guardo rencor. Lo llamo y nos reconciliamos con una cerveza. | Na gut, ich trage es ihm nicht nach. Ich rufe ihn an, und wir versöhnen uns bei einem Bier.
            """, ["Me dolió que no viniera.", "Me decepcionó que no me hubiera dicho nada.", "Siento haberme ofendido.", "No le guardo rencor."]),
       Lek(3, "Kleine Wörter, großer Unterschied", "g18", """
            Luis | ¿Te acuerdas de que quedamos en ir al cine hoy? | Denkst du daran, dass wir ausgemacht haben, heute ins Kino zu gehen?
            Daniel | ¡Uy! Se me olvidó. Hoy me quedo en casa con mi hermana. | Oh! Das habe ich vergessen. Heute bleibe ich mit meiner Schwester zu Hause.
            Luis | ¿Tu hermana está aquí? ¿Se parece a ti? | Deine Schwester ist hier? Sieht sie dir ähnlich?
            Daniel | Mucho. Y nos llevamos muy bien. | Sehr. Und wir verstehen uns sehr gut.
            Luis | Entonces tráela. ¿O se niega a salir? | Dann bring sie mit. Oder weigert sie sich auszugehen?
            Daniel | No, pero está cansada. Ayer se durmió a las tres. | Nein, aber sie ist müde. Gestern ist sie um drei eingeschlafen.
            Luis | Bueno, acordemos otro día. Yo me ocupo de las entradas. | Gut, vereinbaren wir einen anderen Tag. Ich kümmere mich um die Karten.
            Daniel | Perfecto. Recuérdame el día, que soy muy despistado. | Perfekt. Erinnere mich an den Tag, ich bin sehr zerstreut.
            """, ["¿Te acuerdas de …?", "Quedamos en ir al cine.", "Nos llevamos muy bien.", "Yo me ocupo de las entradas."]),
      ],
      [L("Se me ___ (caer) los lentes.", "cayeron", "Verb nach der Sache.", de="Mir ist die Brille heruntergefallen."),
       L("Se ___ acabó la gasolina. (uns)", "nos", "uns → nos.", de="Uns ist das Benzin ausgegangen."),
       L("Me dolió que no ___ (tú, llamar).", "llamaras", "Vergangenheit → imperfecto de subjuntivo.", de="Es hat mir wehgetan, dass du nicht angerufen hast."),
       L("¿Te ___ de mí?", "acuerdas", "acordarse de.", de="Erinnerst du dich an mich?"),
       A("»Ich habe aus Versehen den Teller zerbrochen.«", ["Se me rompió el plato.", "Me rompió el plato."], 0, "se me rompió."),
       A("»Ich bleibe heute zu Hause.«", ["Hoy me quedo en casa.", "Hoy quedo en casa."], 0, "quedarse = bleiben."),
       U("Es tut mir leid, dich gestört zu haben.", ["Siento haberte molestado.", "Perdona por haberte molestado."], "siento + haber + Partizip."),
       B("Ich verstehe mich gut mit meiner Schwester.", ["Me", "llevo", "bien", "con", "mi", "hermana."], "llevarse bien con.")]),

    K(7, "Reisen mit Hindernissen", "Verlorenes Gepäck, Botschaften weitergeben, Pannen meistern.",
      "Bei Flugproblemen hilft Hartnäckigkeit mit Freundlichkeit. Belege (Gepäckabschnitt, Bordkarte, Quittungen) immer aufheben. Bei Inlandsreisen in Lateinamerika sind Verspätungen häufig; ein entspanntes »Tranquilo, ya llegaremos« ist die übliche Haltung. Ansprüche auf Entschädigung hängen von der Fluggesellschaft und den Regeln des Landes ab.",
      [Lek(1, "Wo ist mein Koffer?", "g19", """
            Daniel | Buenas tardes. Mi maleta no salió por la cinta de equipaje. | Guten Tag. Mein Koffer kam nicht aufs Gepäckband.
            Empleado | ¿Me da el talón de equipaje, por favor? … Sí, la maleta se quedó en Panamá. | Geben Sie mir bitte den Gepäckabschnitt? … Ja, der Koffer ist in Panama geblieben.
            Daniel | Pero en Madrid me dijeron que la maleta iría directamente a Santo Domingo. | Aber in Madrid sagte man mir, der Koffer würde direkt nach Santo Domingo gehen.
            Empleado | Lo siento. Con el trasbordo hubo un problema. | Es tut mir leid. Beim Umsteigen gab es ein Problem.
            Daniel | Mi amigo perdió la conexión la semana pasada y le explicaron que le harían un reembolso. | Mein Freund hat letzte Woche seinen Anschluss verpasst, und man erklärte ihm, man würde ihm das Geld erstatten.
            Empleado | En su caso le aseguro que la maleta llegará mañana. Guarde este comprobante. | In Ihrem Fall versichere ich Ihnen, dass der Koffer morgen ankommt. Bewahren Sie diesen Beleg auf.
            Daniel | ¿Y si no llega? | Und wenn er nicht ankommt?
            Empleado | Entonces puede reclamar una indemnización. | Dann können Sie eine Entschädigung fordern.
            """, ["Mi maleta no salió.", "Me dijeron que iría directamente.", "Le explicaron que le harían un reembolso.", "Me aseguró que llegaría mañana."],
            notiz="Wie viel Entschädigung man bekommt, hängt von der Fluggesellschaft, dem Abflugland und den geltenden Regeln ab. Das ist keine Rechtsauskunft."),
       Lek(2, "Eine Nachricht weitergeben", "g20", """
            Carmen | Daniel, llamó la guía de la excursión de mañana. | Daniel, die Reiseleiterin vom Ausflug morgen hat angerufen.
            Daniel | ¿Qué dijo? | Was hat sie gesagt?
            Carmen | Nos pidió que estuviéramos en el hotel a las seis y que no fuéramos impuntuales. | Sie bat uns, um sechs am Hotel zu sein und nicht unpünktlich zu sein.
            Daniel | ¿A las seis? ¡Qué madrugón! ¿Algo más? | Um sechs? So früh! Noch etwas?
            Carmen | Nos recomendó que lleváramos agua y protector solar. Y nos advirtió que no nadáramos lejos de la orilla. | Sie empfahl uns, Wasser und Sonnencreme mitzunehmen. Und sie warnte uns, nicht weit vom Ufer zu schwimmen.
            Daniel | Entendido. Por cierto, tu madre me encargó que te comprara pan. | Verstanden. Übrigens hat deine Mutter mich gebeten, dir Brot zu kaufen.
            Carmen | ¿Y no te dijo nada más? | Und hat sie dir sonst nichts gesagt?
            Daniel | Sí: que la llamaras esta noche. Y te da recuerdos. | Doch: dass du sie heute Abend anrufen sollst. Und sie lässt dich grüßen.
            """, ["Nos pidió que estuviéramos a las seis.", "Nos recomendó que lleváramos agua.", "Me encargó que te comprara pan.", "Que la llamaras esta noche."]),
       Lek(3, "Nichts klappt", "g21", """
            Luis | ¿Ya llegaste a Constanza? | Bist du schon in Constanza angekommen?
            Daniel | Acabo de llegar. ¡Qué viaje! El autobús tardó dos horas en salir. | Ich bin gerade angekommen. Was für eine Fahrt! Der Bus hat zwei Stunden gebraucht, um loszufahren.
            Luis | ¿Y luego? | Und dann?
            Daniel | Cuando estábamos a punto de llegar, se puso a llover muchísimo. | Als wir fast da waren, fing es heftig an zu regnen.
            Luis | ¡Qué mala suerte! | Was für ein Pech!
            Daniel | Y la carretera estaba cortada. Volvimos a esperar una hora. Por poco pierdo la paciencia. | Und die Straße war gesperrt. Wir mussten wieder eine Stunde warten. Beinahe hätte ich die Geduld verloren.
            Luis | Siempre hay imprevistos en la montaña. | In den Bergen gibt es immer Unvorhergesehenes.
            Daniel | Sí. Pero al final todo se solucionó. Un señor nos contó un chiste y todos se echaron a reír. | Ja. Aber am Ende hat sich alles geregelt. Ein Herr hat einen Witz erzählt, und alle lachten los.
            Luis | ¡Así es Latinoamérica! | So ist Lateinamerika!
            """, ["Acabo de llegar.", "Tardó dos horas en salir.", "Estábamos a punto de llegar.", "Se puso a llover."],
            notiz="Constanza liegt auf über 1200 Metern im Zentrum des Landes. Nachts kann es dort kühl werden."),
      ],
      [L("»Estoy cansado.« → Dijo que ___ cansado.", "estaba", "Präsens → imperfecto.", de="Er sagte, er sei müde."),
       L("»Vendré mañana.« → Dijo que ___ al día siguiente.", "vendría", "Futur → Konditional.", de="Er sagte, er würde am nächsten Tag kommen."),
       L("Me pidió que ___ (yo, esperar).", "esperara", "Bitte → Subjuntivo.", de="Er bat mich zu warten."),
       L("Acabo ___ llegar.", "de", "acabar de.", de="Ich bin gerade angekommen."),
       A("»Er sagte, ich solle ruhig bleiben.«", ["Me dijo que estuviera tranquilo.", "Me dijo que estaba tranquilo."], 0, "Aufforderung → Subjuntivo."),
       A("»Ich habe wieder den Bus verpasst.«", ["Volví a perder el autobús.", "Volví de perder el autobús."], 0, "volver a."),
       U("Es hat endlich aufgehört zu regnen.", ["Por fin dejó de llover.", "Por fin ha dejado de llover."], "dejar de."),
       B("Wir wollten gerade gehen.", ["Estábamos", "a", "punto", "de", "salir."], "estar a punto de.")]),

    K(8, "Gesellschaft und Debatte", "Missstände bewerten, Standpunkte vertreten, geschickt argumentieren.",
      "Politik wird in Lateinamerika oft leidenschaftlich diskutiert, besonders vor Wahlen. Wahlplakate, Lautsprecherwagen und Wahlkampfmusik prägen dann die Straßen. Als Gast hört man lieber zu und fragt nach, statt sich festzulegen. Themen wie Ungleichheit, Korruption oder Migration sind sensibel und werden ernst genommen.",
      [Lek(1, "Was ich ungerecht finde", "g22", """
            Ana | ¿Viste la manifestación de ayer? Miles de personas protestaron. | Hast du die Demonstration gestern gesehen? Tausende Menschen haben protestiert.
            Daniel | Sí. ¿Por qué protestaban? | Ja. Warum haben sie protestiert?
            Ana | Contra la corrupción. Me parece lógico que la gente esté harta. | Gegen Korruption. Ich finde es verständlich, dass die Leute es satthaben.
            Daniel | Es inaceptable que falte transparencia en el gobierno. | Es ist inakzeptabel, dass es an Transparenz in der Regierung fehlt.
            Ana | Y es una vergüenza que haya tanta pobreza en un país con tanto turismo. | Und es ist eine Schande, dass es in einem Land mit so viel Tourismus so viel Armut gibt.
            Daniel | Está claro que algo tiene que cambiar. ¿Vas a votar en las elecciones? | Es ist klar, dass sich etwas ändern muss. Wirst du bei den Wahlen wählen?
            Ana | Claro. Me parece importante que todos los ciudadanos voten. | Natürlich. Ich finde es wichtig, dass alle Bürger wählen.
            Daniel | Yo no puedo votar aquí. No es que no me interese, sino que no soy ciudadano. | Ich kann hier nicht wählen. Nicht dass es mich nicht interessiert, ich bin einfach kein Staatsbürger.
            """, ["Me parece lógico que la gente esté harta.", "Es una vergüenza que haya tanta pobreza.", "Está claro que algo tiene que cambiar.", "No es que no me interese, sino que …"],
            notiz="»estar harto / harta de algo« = etwas satthaben."),
       Lek(2, "Für alle Fälle", "g23", """
            Luis | ¿Vamos al festival este sábado? Por lo visto, viene un grupo muy bueno. | Gehen wir am Samstag zum Festival? Anscheinend kommt eine sehr gute Band.
            Daniel | Está bien. Pero llevemos impermeable por si acaso. | In Ordnung. Aber nehmen wir für alle Fälle eine Regenjacke mit.
            Luis | ¿Te acuerdas del año pasado? Llegamos tarde y, para colmo, llovió. | Erinnerst du dich an letztes Jahr? Wir kamen zu spät, und obendrein hat es geregnet.
            Daniel | Sí. Y por poco pierdo la cartera. | Ja. Und beinahe hätte ich meinen Geldbeutel verloren.
            Luis | Esta vez salimos temprano. Por lo menos una hora antes. | Diesmal fahren wir früh los. Mindestens eine Stunde vorher.
            Daniel | Por mucho que salgamos temprano, siempre hay tráfico. | So früh wir auch losfahren, es gibt immer Verkehr.
            Luis | Ya. Por cierto, ¿encontraste las entradas? | Ja. Übrigens, hast du die Eintrittskarten gefunden?
            Daniel | Sí, por casualidad, debajo del sofá. | Ja, zufällig, unter dem Sofa.
            """, ["Por lo visto, viene un grupo bueno.", "Por si acaso.", "Para colmo, llovió.", "Por poco pierdo la cartera."],
            notiz="»el impermeable« = die Regenjacke. In Spanien auch »el chubasquero«."),
       Lek(3, "Die Debatte", "g24", """
            Moderadora | Hoy debatimos sobre el turismo. ¿Cuál es su postura? | Heute debattieren wir über den Tourismus. Was ist Ihr Standpunkt?
            Luis | Al ver tantos hoteles nuevos, pienso en el medio ambiente. De seguir así, perderemos nuestras playas. | Wenn ich so viele neue Hotels sehe, denke ich an die Umwelt. Wenn es so weitergeht, verlieren wir unsere Strände.
            Ana | Quisiera matizar eso. El turismo es el punto de partida de muchos empleos. | Das möchte ich präzisieren. Der Tourismus ist der Ausgangspunkt vieler Arbeitsplätze.
            Luis | No lo niego. Pero con construir menos, ya ganaríamos mucho. | Das bestreite ich nicht. Aber allein durch weniger Bauen würden wir schon viel gewinnen.
            Ana | Su argumento es interesante, pero es difícil rebatir que el país necesita ingresos. | Ihr Argument ist interessant, aber es ist schwer zu widerlegen, dass das Land Einnahmen braucht.
            Moderadora | ¿Y qué propondrían? | Und was würden Sie vorschlagen?
            Luis | Nada más aprobar una ley, habría que controlarla en serio. | Gleich nach der Verabschiedung eines Gesetzes müsste man es ernsthaft kontrollieren.
            Ana | En eso estamos de acuerdo. Al final, los dos defendemos el país. | Darin sind wir uns einig. Am Ende verteidigen wir beide das Land.
            """, ["Al ver tantos hoteles, …", "De seguir así, …", "Quisiera matizar eso.", "Con construir menos, …"]),
      ],
      [L("Es lógico que la gente ___ (protestar).", "proteste", "Bewertung → Subjuntivo.", de="Es ist verständlich, dass die Leute protestieren."),
       L("Es evidente que ___ (haber) un problema.", "hay", "Gewissheit → Indikativ.", de="Es ist offensichtlich, dass es ein Problem gibt."),
       L("Llévate un paraguas por si ___.", "acaso", "por si acaso.", de="Nimm für alle Fälle einen Schirm mit."),
       L("___ llegar, llámame. (wenn)", "Al", "al + Infinitiv.", de="Wenn du ankommst, ruf mich an."),
       A("»Beinahe wäre ich hingefallen.«", ["Por poco me caigo.", "Para poco me caigo."], 0, "por poco + Präsens."),
       A("»Nicht dass es teuer ist, sondern …«", ["No es que sea caro, sino que …", "No es que es caro, sino que …"], 0, "no es que + Subjuntivo."),
       U("Wenn es so weitergeht, wird es Probleme geben.", ["De seguir así, habrá problemas.", "Si sigue así, habrá problemas."], "de + Infinitiv."),
       B("Ich respektiere deinen Standpunkt.", ["Respeto", "tu", "postura."], "la postura.")]),

    K(9, "Geschichte und Kultur", "Geschichte erzählen, Kunst und Musik würdigen, Sagen und Romane nacherzählen.",
      "Lateinamerika hat eine reiche Geschichte: Hochkulturen wie Maya, Azteken und Inka, die Kolonialzeit und die Unabhängigkeitskriege im 19. Jahrhundert. Viele Altstädte aus der Kolonialzeit sind Weltkulturerbe, etwa in Cartagena, Quito, Cusco oder Santo Domingo. Musik und Tanz wie Tango, Mariachi, Merengue oder Bachata stehen auf der UNESCO-Liste des immateriellen Kulturerbes.",
      [Lek(1, "In der Zona Colonial", "g25", """
            Guía | Bienvenidos a la Zona Colonial. Santo Domingo fue fundada en 1496. | Willkommen in der Zona Colonial. Santo Domingo wurde 1496 gegründet.
            Daniel | ¿Es la ciudad europea más antigua de América? | Ist es die älteste europäische Stadt Amerikas?
            Guía | Así es. Una vez fundada la ciudad, llegaron muchos colonos. | So ist es. Nachdem die Stadt gegründet war, kamen viele Siedler.
            Ana | ¿Y qué pasó con los indígenas? | Und was geschah mit den Einheimischen?
            Guía | La conquista fue terrible para los taínos. Después llegó la esclavitud, que dejó profundas huellas. | Die Eroberung war schrecklich für die Taínos. Danach kam die Sklaverei, die tiefe Spuren hinterließ.
            Daniel | ¿Cuándo se independizó el país? | Wann wurde das Land unabhängig?
            Guía | En 1844. Y habiendo vivido después una larga dictadura, la gente valora mucho la democracia. | 1844. Und da die Menschen später eine lange Diktatur erlebt haben, schätzen sie die Demokratie sehr.
            Ana | Paseando por aquí, se siente toda la historia. | Wenn man hier spazieren geht, spürt man die ganze Geschichte.
            Guía | Exacto. Es parte de nuestro patrimonio. | Genau. Es ist Teil unseres Erbes.
            """, ["Santo Domingo fue fundada en 1496.", "Una vez fundada la ciudad, …", "Habiendo vivido una dictadura, …", "Paseando por aquí, …"],
            notiz="»que dejó profundas huellas«: Für eine Folge nimmt man einen Nebensatz, kein Gerundio (siehe Grammatik)."),
       Lek(2, "Musik, die bewegt", "g26", """
            Carmen | ¿Qué te parece la bachata? | Was hältst du von Bachata?
            Daniel | Me encanta. Lo que más me gusta es la melodía de la guitarra. | Ich liebe sie. Was mir am besten gefällt, ist die Melodie der Gitarre.
            Carmen | ¿Sabías que antes era la música de los barrios marginados? | Wusstest du, dass sie früher die Musik der ausgegrenzten Viertel war?
            Daniel | No. ¿Y quién la hizo famosa? | Nein. Und wer hat sie berühmt gemacht?
            Carmen | Fueron varios artistas, pero fue Juan Luis Guerra quien la llevó al mundo. | Es waren mehrere Künstler, aber Juan Luis Guerra war es, der sie in die Welt getragen hat.
            Daniel | ¿Y el merengue? | Und der Merengue?
            Carmen | Es otro género musical. El tambor y la güira vienen del folclore afrocaribeño. | Das ist eine andere Musikrichtung. Die Trommel und die Güira kommen aus der afrokaribischen Volkskultur.
            Daniel | Fue en un concierto aquí donde lo escuché por primera vez. Me emocionó mucho. | Bei einem Konzert hier habe ich ihn zum ersten Mal gehört. Es hat mich sehr bewegt.
            Carmen | Pues el sábado hay una exposición de pintura y luego música en el escenario del parque. | Am Samstag gibt es eine Gemäldeausstellung und danach Musik auf der Bühne im Park.
            """, ["Lo que más me gusta es la melodía.", "Fue él quien la llevó al mundo.", "Fue en un concierto donde lo escuché.", "Me emocionó mucho."],
            notiz="Die Güira ist ein Schrapinstrument aus Metall, typisch für den Merengue. Juan Luis Guerra ist einer der bekanntesten Musiker des Landes."),
       Lek(3, "Eine alte Sage", "g27", """
            Abuela | Érase una vez un pescador que vivía junto al mar con su familia. | Es war einmal ein Fischer, der mit seiner Familie am Meer lebte.
            Daniel | ¿Es una leyenda de aquí? | Ist das eine Sage von hier?
            Abuela | Sí. Cuenta la leyenda que una noche el pescador no volvió. Había salido al mar tres días antes. | Ja. Die Sage erzählt, dass der Fischer eines Nachts nicht zurückkam. Er war drei Tage vorher aufs Meer gefahren.
            Daniel | ¿Y qué pasó? | Und was geschah?
            Abuela | Mientras la familia dormía, alguien llamó a la puerta. De golpe, la casa se llenó de luz. | Während die Familie schlief, klopfte jemand an die Tür. Auf einen Schlag füllte sich das Haus mit Licht.
            Daniel | ¿Era un fantasma? | War es ein Gespenst?
            Abuela | Nadie lo sabe. A fin de cuentas, el pescador apareció en la playa a la mañana siguiente, sano y salvo. | Niemand weiß es. Letztendlich tauchte der Fischer am nächsten Morgen heil und gesund am Strand auf.
            Daniel | ¡Qué desenlace! Parece la trama de una novela. | Was für ein Ende! Das klingt wie die Handlung eines Romans.
            """, ["Érase una vez …", "Cuenta la leyenda que …", "Había salido tres días antes.", "Mientras la familia dormía, …"]),
      ],
      [L("Una vez ___ (terminar) la guerra, el país se independizó.", "terminada", "Partizip passt zu la guerra.", de="Nachdem der Krieg beendet war, wurde das Land unabhängig."),
       L("Llegó ___ (correr).", "corriendo", "Gerundio.", de="Er kam angerannt."),
       L("Fue ella ___ escribió la canción.", "quien", "Spaltsatz.", de="Sie war es, die das Lied geschrieben hat."),
       L("Cuando llegué, todos ya se ___ ido.", "habían", "pluscuamperfecto.", de="Als ich ankam, waren alle schon gegangen."),
       A("Welcher Satz ist richtig?", ["Hubo una tormenta y murieron dos personas.", "Hubo una tormenta, muriendo dos personas."], 0, "Gerundio nicht für Folge danach."),
       A("»Hier wurde ich geboren.« (betont)", ["Es aquí donde nací.", "Es aquí que nací."], 0, "Ort → donde."),
       U("Was mir am besten gefällt, ist die Musik.", ["Lo que más me gusta es la música."], "lo que … es."),
       B("Es war einmal ein Fischer.", ["Érase", "una", "vez", "un", "pescador."], "Erzählformel.")]),

    K(10, "Feine Unterschiede", "Natürlich klingen, Wörter erschließen, formell schreiben.",
      "Wer gut Spanisch spricht, erkennt man an kleinen Wörtern wie »pues«, »o sea« oder »a ver«. In formellen Mails sind Lateinamerikaner oft höflicher und ausführlicher als Deutsche. Ein kurzer, freundlicher Einstieg und ein ausdrücklicher Dank am Ende sind üblich.",
      [Lek(1, "Wie Muttersprachler reden", "g28", """
            Luis | ¿Y qué tal la fiesta de anoche? | Und wie war die Party gestern Abend?
            Daniel | Pues, la verdad es que fue un poco rara. | Tja, ehrlich gesagt war sie ein bisschen seltsam.
            Luis | ¿Rara? A ver, cuéntame. | Seltsam? Na, erzähl mal.
            Daniel | Bueno, llegamos a las diez, o sea, tarde para Alemania pero temprano aquí. | Also, wir kamen um zehn an, das heißt spät für Deutschland, aber früh hier.
            Luis | Claro, aquí nadie llega a la hora, ¿sabes? | Klar, hier kommt niemand pünktlich, weißt du?
            Daniel | De hecho, no había nadie. Total, que esperamos una hora en la calle. | Tatsächlich war niemand da. Am Ende haben wir jedenfalls eine Stunde auf der Straße gewartet.
            Luis | Ja, ja. Por cierto, ¿fue Carmen? | Haha. Übrigens, war Carmen da?
            Daniel | Sí, a medianoche. En fin, al final bailamos hasta las tres. | Ja, um Mitternacht. Na ja, am Schluss haben wir bis drei getanzt.
            """, ["Pues, la verdad es que …", "A ver, cuéntame.", "O sea, …", "Total, que esperamos una hora."]),
       Lek(2, "Wörter erschließen", "g29", """
            Ana | ¿Ya deshiciste la maleta? | Hast du den Koffer schon ausgepackt?
            Daniel | Todavía no. Ayer fue un madrugón terrible. Me levanté a las cuatro. | Noch nicht. Gestern bin ich furchtbar früh aufgestanden. Um vier.
            Ana | ¡Uf! ¿Y el vuelo? | Puh! Und der Flug?
            Daniel | Incómodo. A mi lado iba un señor impaciente que daba golpes al asiento. | Unbequem. Neben mir saß ein ungeduldiger Herr, der gegen den Sitz schlug.
            Ana | ¡Qué pesado! | Wie nervig!
            Daniel | Y al final se fue dando un portazo en el baño. | Und am Ende ging er und knallte die Tür der Toilette zu.
            Ana | Ja, ja. Bueno, ahora descansa. Mañana, un cafecito con dos cucharadas de azúcar. | Haha. Na gut, jetzt ruh dich aus. Morgen ein Käffchen mit zwei Löffeln Zucker.
            Daniel | Eso es imprescindible. | Das ist unverzichtbar.
            """, ["¿Ya deshiciste la maleta?", "Fue un madrugón terrible.", "Un señor impaciente.", "Se fue dando un portazo."]),
       Lek(3, "Eine formelle E-Mail", "g30", """
            Daniel | Ana, ¿me ayudas con un correo para el hotel? | Ana, hilfst du mir mit einer Mail an das Hotel?
            Ana | Claro. Empieza así: «Estimada señora Gómez:». | Klar. Fang so an: »Sehr geehrte Frau Gómez,«.
            Daniel | ¿Con dos puntos? | Mit Doppelpunkt?
            Ana | Sí. Luego: «Me dirijo a usted para hacerle una petición sobre mi reserva». | Ja. Dann: »Ich wende mich an Sie mit einer Bitte bezüglich meiner Reservierung.«
            Daniel | «Le agradecería que me cambiara la fecha al 15 de marzo. Le adjunto la confirmación.» | »Ich wäre Ihnen dankbar, wenn Sie mir das Datum auf den 15. März ändern würden. Anbei die Bestätigung.«
            Ana | Muy bien. Y en el asunto escribe «Cambio de reserva». | Sehr gut. Und in den Betreff schreibst du »Änderung der Reservierung«.
            Daniel | ¿Y cómo termino? | Und wie höre ich auf?
            Ana | «Quedo a la espera de su respuesta. Le agradezco de antemano su ayuda. Atentamente, Daniel Weber.» | »Ich freue mich auf Ihre Antwort. Ich danke Ihnen im Voraus für Ihre Hilfe. Mit freundlichen Grüßen, Daniel Weber.«
            """, ["Estimada señora Gómez:", "Me dirijo a usted para …", "Le agradecería que …", "Quedo a la espera de su respuesta."],
            notiz="»dos puntos« = Doppelpunkt. Nach der Anrede schreibt man im Spanischen groß weiter."),
      ],
      [L("O ___, que no vienes.", "sea", "o sea.", de="Du kommst also nicht."),
       L("La ___ es que no me acuerdo.", "verdad", "la verdad es que.", de="Ehrlich gesagt erinnere ich mich nicht."),
       L("cómodo → ___ (unbequem)", "incómodo", "in- = un-.", de="unbequem"),
       L("Le agradecería que me ___ (enviar) la factura.", "enviara", "agradecería → imperfecto de subjuntivo.", de="Ich wäre Ihnen dankbar, wenn Sie mir die Rechnung schicken würden."),
       A("Wie beginnt eine formelle Mail?", ["Estimado señor Pérez:", "Hola, Pérez:"], 0, "formell, mit Doppelpunkt."),
       A("»Übrigens, …«", ["Por cierto, …", "O sea, …"], 0, "por cierto."),
       U("Ich freue mich auf Ihre Antwort.", ["Quedo a la espera de su respuesta."], "feste Formel."),
       B("Anbei sende ich Ihnen das Dokument.", ["Le", "adjunto", "el", "documento."], "adjuntar.")]),
]
