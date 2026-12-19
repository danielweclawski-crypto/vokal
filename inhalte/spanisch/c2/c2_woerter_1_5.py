# C2, Kapitel 1 bis 5: Wörter und Wendungen.
# Format: lektion | spanisch | deutsch | wortart [genus] | beispiel_es | beispiel_de | notiz
from niveau_hilfen import woerter

WOERTER = woerter("""
# Kapitel 1: Zwischen den Zeilen
1.1 | la insinuación | die Andeutung | nomen f | No me gustó su insinuación. | Seine Andeutung gefiel mir nicht.
1.1 | insinuar | andeuten | verb | ¿Insinúas que mentí? | Willst du andeuten, dass ich gelogen habe? | Betonung: insinúo, insinúas.
1.1 | dar a entender | zu verstehen geben | wendung | Me dio a entender que no estaba de acuerdo. | Er gab mir zu verstehen, dass er nicht einverstanden war.
1.1 | la alusión | die Anspielung | nomen f | Hizo una alusión a su pasado. | Er machte eine Anspielung auf seine Vergangenheit.
1.1 | leer entre líneas | zwischen den Zeilen lesen | wendung | Hay que saber leer entre líneas. | Man muss zwischen den Zeilen lesen können.
1.1 | las segundas intenciones | die Hintergedanken | wendung | Lo dijo sin segundas intenciones. | Er sagte es ohne Hintergedanken.
1.1 | lo implícito | das Unausgesprochene | wendung | En esta cultura, lo implícito pesa mucho. | In dieser Kultur hat das Unausgesprochene viel Gewicht.
1.1 | la reticencia | die Zurückhaltung / das Zögern | nomen f | Noté cierta reticencia en su respuesta. | Ich bemerkte ein gewisses Zögern in ihrer Antwort.
1.1 | no hay quien | niemand kann / es gibt keinen, der | wendung | No hay quien lo entienda. | Den versteht keiner.
1.1 | a buen entendedor | wer verstehen will, versteht | wendung | A buen entendedor, pocas palabras bastan. | Dem Kundigen genügen wenige Worte. | Sprichwort, oft nur halb zitiert.
1.2 | el eufemismo | der Euphemismus / die Beschönigung | nomen m | «Reajuste» es un eufemismo de «subida». | »Anpassung« ist eine Beschönigung für »Erhöhung«.
1.2 | el fallecimiento | das Ableben | nomen m | Lamentamos el fallecimiento de su padre. | Wir bedauern das Ableben Ihres Vaters.
1.2 | pasar a mejor vida | aus dem Leben scheiden | wendung | Mi abuelo pasó a mejor vida el año pasado. | Mein Großvater ist letztes Jahr von uns gegangen. | Auch scherzhaft für Dinge: »Mi celular pasó a mejor vida.«
1.2 | la tercera edad | das Seniorenalter | wendung | Hay descuentos para personas de la tercera edad. | Es gibt Rabatte für Senioren.
1.2 | el reajuste | die Anpassung (oft: Erhöhung) | nomen m | Anunciaron un reajuste de tarifas. | Sie kündigten eine Tarifanpassung an.
1.2 | desvincular | (von einer Stelle) trennen | verb | La empresa desvinculó a cuarenta empleados. | Das Unternehmen trennte sich von vierzig Mitarbeitern.
1.2 | de escasos recursos | einkommensschwach | wendung | Ayudan a familias de escasos recursos. | Sie helfen einkommensschwachen Familien.
1.2 | edulcorar | beschönigen | verb | No edulcores la realidad. | Beschönige die Wirklichkeit nicht.
1.2 | el tabú | das Tabu | nomen m | La muerte sigue siendo un tabú. | Der Tod ist immer noch ein Tabu. | Mehrzahl: los tabúes / los tabús.
1.2 | la palabra malsonante | das unanständige Wort | wendung | Evita las palabras malsonantes en el trabajo. | Vermeide unanständige Wörter bei der Arbeit.
1.3 | venía a | ich wollte (höflich: ich komme, um) | wendung | Venía a preguntarle por el apartamento. | Ich wollte Sie wegen der Wohnung fragen. | Höflichkeitsimperfekt.
1.3 | tener la bondad de | so gütig sein | wendung | Tenga la bondad de esperar un momento. | Haben Sie die Güte, einen Moment zu warten.
1.3 | importunar | belästigen / stören | verb | No quisiera importunarla. | Ich möchte Sie nicht belästigen.
1.3 | abusar de la confianza | das Vertrauen ausnutzen | wendung | No quiero abusar de tu confianza. | Ich will dein Vertrauen nicht ausnutzen.
1.3 | si no es mucha molestia | wenn es keine große Mühe macht | wendung | Si no es mucha molestia, ¿me lo envía hoy? | Wenn es keine große Mühe macht, schicken Sie es mir heute?
1.3 | quedar muy agradecido | sehr verbunden sein | wendung | Le quedaría muy agradecido. | Ich wäre Ihnen sehr verbunden.
1.3 | atreverse a | sich trauen / so frei sein | verb | Me atrevo a pedirle un último favor. | Ich bin so frei, Sie um einen letzten Gefallen zu bitten.
1.3 | la deferencia | die Rücksicht / die Ehrerbietung | nomen f | Lo trató con mucha deferencia. | Er behandelte ihn mit viel Ehrerbietung.
1.3 | cortés | höflich | adjektiv | Fue una negativa muy cortés. | Es war eine sehr höfliche Absage. | Mehrzahl: corteses.
1.3 | la negativa | die Absage / die Weigerung | nomen f | Su negativa nos sorprendió. | Ihre Absage überraschte uns.

# Kapitel 2: Philosophie und Ethik
2.1 | la ética | die Ethik | nomen f | La ética no siempre coincide con la ley. | Ethik deckt sich nicht immer mit dem Gesetz.
2.1 | la virtud | die Tugend | nomen f | La paciencia es una virtud. | Geduld ist eine Tugend.
2.1 | la dicha | das Glück (gehoben) | nomen f | Para él, la dicha está en las cosas pequeñas. | Für ihn liegt das Glück in kleinen Dingen.
2.1 | ello | es / dies (neutral, gehoben) | pronomen | Por ello decidí quedarme. | Deshalb beschloss ich zu bleiben.
2.1 | aquello | jenes | pronomen | Aquello que buscamos no siempre se compra. | Das, was wir suchen, kann man nicht immer kaufen.
2.1 | lo de | die Sache mit | wendung | ¿Qué pasó con lo de tu trabajo? | Was ist aus der Sache mit deiner Arbeit geworden?
2.1 | el sentido de la vida | der Sinn des Lebens | wendung | Todos buscamos el sentido de la vida. | Wir alle suchen den Sinn des Lebens.
2.1 | la plenitud | die Erfüllung / die Fülle | nomen f | Vive con plenitud cada día. | Lebe jeden Tag erfüllt.
2.1 | efímero | vergänglich | adjektiv | La fama es efímera. | Ruhm ist vergänglich.
2.1 | trascender | überschreiten / bekannt werden | verb | Su obra trasciende las fronteras. | Sein Werk geht über Grenzen hinaus.
2.2 | el cargo de conciencia | das schlechte Gewissen | wendung | Tengo cargo de conciencia por no haber llamado. | Ich habe ein schlechtes Gewissen, weil ich nicht angerufen habe.
2.2 | la contrición | die Reue (gehoben) | nomen f | Mostró una sincera contrición. | Er zeigte aufrichtige Reue.
2.2 | la encrucijada | die Wegkreuzung / der Scheideweg | nomen f | Estoy en una encrucijada. | Ich stehe am Scheideweg.
2.2 | haberlo dicho antes | das hättest du früher sagen sollen | wendung | ¡Haberlo dicho antes! | Das hättest du früher sagen müssen!
2.2 | de haber podido | hätte ich gekonnt | wendung | De haber podido, te habría ayudado. | Hätte ich gekonnt, hätte ich dir geholfen.
2.2 | la oportunidad perdida | die verpasste Gelegenheit | wendung | Fue una oportunidad perdida. | Es war eine verpasste Gelegenheit.
2.2 | deplorar | beklagen / bedauern (gehoben) | verb | Deploramos lo ocurrido. | Wir beklagen das Geschehene.
2.2 | el dilema | das Dilemma | nomen m | Es un dilema moral. | Es ist ein moralisches Dilemma. | trotz -a männlich.
2.2 | la conciencia tranquila | das reine Gewissen | wendung | Duermo con la conciencia tranquila. | Ich schlafe mit reinem Gewissen.
2.2 | a toro pasado | im Nachhinein | wendung | A toro pasado, todo parece fácil. | Im Nachhinein scheint alles leicht.
2.3 | suponiendo que | angenommen, dass | konjunktion | Suponiendo que tengas razón, ¿qué hacemos? | Angenommen, du hast recht, was tun wir?
2.3 | en el supuesto de que | für den Fall, dass | konjunktion | En el supuesto de que gane, ¿qué cambiaría? | Für den Fall, dass er gewinnt, was würde sich ändern?
2.3 | a poco que | wenn man nur ein bisschen | konjunktion | A poco que te esfuerces, lo lograrás. | Wenn du dich nur ein bisschen anstrengst, schaffst du es.
2.3 | con que | wenn nur / es genügt, dass | konjunktion | Con que me avises, basta. | Es reicht, wenn du mir Bescheid sagst.
2.3 | el razonamiento | die Argumentation / Überlegung | nomen m | Tu razonamiento tiene un fallo. | Deine Überlegung hat einen Fehler.
2.3 | la premisa | die Prämisse / die Voraussetzung | nomen f | Partimos de una premisa falsa. | Wir gehen von einer falschen Prämisse aus.
2.3 | la paradoja | das Paradox | nomen f | Es una paradoja: cuanto más sé, menos sé. | Es ist ein Paradox: Je mehr ich weiß, desto weniger weiß ich.
2.3 | el libre albedrío | der freie Wille | wendung | ¿Existe el libre albedrío? | Gibt es den freien Willen?
2.3 | cuestionar | in Frage stellen | verb | Cuestiona todo lo que lee. | Er stellt alles in Frage, was er liest.
2.3 | el experimento mental | das Gedankenexperiment | wendung | Hagamos un experimento mental. | Machen wir ein Gedankenexperiment.

# Kapitel 3: Politik und Rhetorik
3.1 | el discurso | die Rede | nomen m | El discurso duró una hora. | Die Rede dauerte eine Stunde.
3.1 | el orador | der Redner | nomen m | Es un orador brillante. | Er ist ein brillanter Redner. | weiblich: la oradora.
3.1 | la elocuencia | die Redegewandtheit | nomen f | Habló con gran elocuencia. | Er sprach sehr redegewandt.
3.1 | la retórica | die Rhetorik | nomen f | Eso es pura retórica. | Das ist reine Rhetorik.
3.1 | la pregunta retórica | die rhetorische Frage | wendung | ¿Quién no quiere paz? Es una pregunta retórica. | Wer will keinen Frieden? Das ist eine rhetorische Frage.
3.1 | apelar a | appellieren an | verb | Apeló a la unidad del país. | Er appellierte an die Einheit des Landes.
3.1 | la ovación | die Ovation / der Beifall | nomen f | Recibió una ovación de pie. | Er bekam stehende Ovationen.
3.1 | enardecer | anheizen / begeistern | verb | El discurso enardeció a la multitud. | Die Rede heizte die Menge an. | enardezco.
3.1 | el lema | das Motto / der Wahlspruch | nomen m | «Dios, Patria y Libertad» es el lema nacional. | »Gott, Vaterland und Freiheit« ist der Wahlspruch des Landes.
3.1 | la tribuna | die Rednertribüne | nomen f | Subió a la tribuna. | Er stieg auf die Rednertribüne.
3.2 | por ende | folglich (gehoben) | konnektor | Es ilegal y, por ende, inaceptable. | Es ist illegal und folglich inakzeptabel.
3.2 | así pues | somit | konnektor | Así pues, la propuesta fue rechazada. | Somit wurde der Vorschlag abgelehnt.
3.2 | a saber | nämlich | konnektor | Hay dos opciones, a saber: negociar o esperar. | Es gibt zwei Möglichkeiten, nämlich verhandeln oder warten.
3.2 | huelga decir | es versteht sich von selbst | wendung | Huelga decir que la decisión es firme. | Es versteht sich von selbst, dass die Entscheidung feststeht.
3.2 | en todo caso | jedenfalls | konnektor | En todo caso, habrá que votar. | Jedenfalls wird man abstimmen müssen.
3.2 | por lo demás | im Übrigen | konnektor | Por lo demás, el informe es correcto. | Im Übrigen ist der Bericht korrekt.
3.2 | la coalición | die Koalition | nomen f | Formaron una coalición. | Sie bildeten eine Koalition.
3.2 | el electorado | die Wählerschaft | nomen m | El electorado está dividido. | Die Wählerschaft ist gespalten.
3.2 | el escrutinio | die Stimmenauszählung | nomen m | El escrutinio terminó a medianoche. | Die Stimmenauszählung endete um Mitternacht.
3.2 | la abstención | die Stimmenthaltung / Nichtwählen | nomen f | La abstención fue del cuarenta por ciento. | Die Wahlenthaltung lag bei vierzig Prozent.
3.3 | se cometieron errores | es wurden Fehler gemacht | wendung | Admitió que se cometieron errores. | Er gab zu, dass Fehler gemacht wurden.
3.3 | eludir | ausweichen / umgehen | verb | Eludió la pregunta. | Er wich der Frage aus.
3.3 | la rendición de cuentas | die Rechenschaftspflicht | wendung | Exigimos rendición de cuentas. | Wir fordern Rechenschaft.
3.3 | asumir la responsabilidad | die Verantwortung übernehmen | wendung | Nadie asumió la responsabilidad. | Niemand übernahm die Verantwortung.
3.3 | el chivo expiatorio | der Sündenbock | wendung | Buscaron un chivo expiatorio. | Sie suchten einen Sündenbock.
3.3 | la opacidad | die Undurchsichtigkeit | nomen f | Critican la opacidad del gobierno. | Man kritisiert die Undurchsichtigkeit der Regierung.
3.3 | tergiversar | verdrehen (Worte) | verb | Han tergiversado mis palabras. | Man hat meine Worte verdreht.
3.3 | la cortina de humo | das Ablenkungsmanöver | wendung | Esa noticia es una cortina de humo. | Diese Nachricht ist ein Ablenkungsmanöver.
3.3 | la impunidad | die Straflosigkeit | nomen f | La impunidad alimenta la corrupción. | Straflosigkeit nährt die Korruption.
3.3 | lavarse las manos | seine Hände in Unschuld waschen | wendung | El alcalde se lavó las manos. | Der Bürgermeister wusch seine Hände in Unschuld.

# Kapitel 4: Geschichte und Erinnerung
4.1 | la Restauración | die Restauration (Unabhängigkeitskrieg 1863–1865) | nomen f | La guerra de la Restauración devolvió la independencia. | Der Restaurationskrieg brachte die Unabhängigkeit zurück. | dominikanische Geschichte.
4.1 | la anexión | die Annexion | nomen f | La anexión a España duró poco. | Die Angliederung an Spanien dauerte nicht lange.
4.1 | la soberanía | die Souveränität | nomen f | Defendieron la soberanía nacional. | Sie verteidigten die nationale Souveränität.
4.1 | el prócer | der Nationalheld / Gründervater | nomen m | Duarte es uno de los próceres. | Duarte ist einer der Gründerväter.
4.1 | sublevarse | sich erheben / aufständisch werden | verb | El pueblo se sublevó. | Das Volk erhob sich.
4.1 | una vez firmado | sobald unterzeichnet | wendung | Una vez firmado el tratado, cesó la guerra. | Sobald der Vertrag unterzeichnet war, endete der Krieg.
4.1 | dicho esto | nachdem das gesagt ist | wendung | Dicho esto, pasemos al siguiente punto. | Nachdem das gesagt ist, kommen wir zum nächsten Punkt.
4.1 | la contienda | der Kampf / die Auseinandersetzung | nomen f | La contienda duró dos años. | Der Kampf dauerte zwei Jahre.
4.1 | el yugo | das Joch | nomen m | Se liberaron del yugo colonial. | Sie befreiten sich vom kolonialen Joch.
4.1 | la gesta | die Heldentat | nomen f | Es una gesta que todos recuerdan. | Es ist eine Heldentat, an die sich alle erinnern.
4.2 | venir diciendo | schon lange sagen | wendung | Te lo vengo diciendo desde hace años. | Das sage ich dir schon seit Jahren.
4.2 | dar por hecho | für ausgemacht halten | wendung | Daban por hecho que ganaría. | Man hielt es für ausgemacht, dass er gewinnen würde.
4.2 | dar por perdido | verloren geben | wendung | Ya lo daban por perdido. | Man hatte ihn schon verloren gegeben.
4.2 | la remembranza | die Erinnerung (gehoben) | nomen f | Escribió unas remembranzas de su infancia. | Er schrieb Erinnerungen an seine Kindheit.
4.2 | añorar | sich sehnen nach / vermissen | verb | Añoro aquellos tiempos. | Ich sehne mich nach jenen Zeiten.
4.2 | el terruño | die Heimaterde / der Flecken Heimat | nomen m | Siempre vuelve a su terruño. | Er kehrt immer in seine Heimat zurück.
4.2 | el relato oral | die mündliche Überlieferung | wendung | La historia se conserva en relatos orales. | Die Geschichte bleibt in mündlicher Überlieferung erhalten.
4.2 | en aquel entonces | damals | wendung | En aquel entonces no había luz eléctrica. | Damals gab es keinen Strom.
4.2 | el bohío | die Strohhütte (traditionell) | nomen m | Mis bisabuelos vivían en un bohío. | Meine Urgroßeltern lebten in einer Strohhütte. | Wort taíno-Ursprungs, karibikweit verstanden.
4.2 | legar | vererben / hinterlassen | verb | Nos legó su sabiduría. | Er hinterließ uns seine Weisheit.
4.3 | años más tarde | Jahre später | wendung | Años más tarde, sería presidente. | Jahre später sollte er Präsident werden.
4.3 | el porvenir | die Zukunft (gehoben) | nomen m | Nadie conocía el porvenir. | Niemand kannte die Zukunft.
4.3 | estar destinado a | dazu bestimmt sein | wendung | Aquel niño estaba destinado a cambiar la historia. | Jener Junge war dazu bestimmt, die Geschichte zu verändern.
4.3 | la posteridad | die Nachwelt | nomen f | Su nombre pasó a la posteridad. | Sein Name ging in die Geschichte ein.
4.3 | el ocaso | der Niedergang / Untergang | nomen m | Fue el ocaso de una época. | Es war der Niedergang einer Epoche.
4.3 | la memoria histórica | das historische Gedächtnis | wendung | Es importante cuidar la memoria histórica. | Es ist wichtig, das historische Gedächtnis zu pflegen.
4.3 | el ajusticiamiento | die Hinrichtung (eines Diktators) | nomen m | El ajusticiamiento de Trujillo fue en 1961. | Die Tötung Trujillos war 1961. | In der DR fester Begriff für das Attentat auf Trujillo.
4.3 | el régimen | das Regime | nomen m | El régimen duró treinta y un años. | Das Regime dauerte einunddreißig Jahre. | Mehrzahl: los regímenes.
4.3 | perdurar | fortbestehen | verb | Su legado perdura hasta hoy. | Sein Vermächtnis besteht bis heute fort.
4.3 | el legado | das Vermächtnis | nomen m | Nos dejó un legado enorme. | Er hinterließ uns ein großes Vermächtnis.

# Kapitel 5: Kunst und Kritik
5.1 | la galería | die Galerie | nomen f | Inauguraron una galería en la Zona Colonial. | In der Altstadt wurde eine Galerie eröffnet.
5.1 | por demás | überaus / allzu | adverb | Es un tema por demás delicado. | Es ist ein überaus heikles Thema. | Gehoben. de lo más kennst du schon aus C1.
5.1 | sumamente | äußerst / höchst | adverb | Es un trabajo sumamente delicado. | Es ist eine höchst heikle Arbeit.
5.1 | harto | sehr (gehoben) / reichlich | adverb | Es un asunto harto complicado. | Das ist eine höchst komplizierte Angelegenheit. | In Lateinamerika auch »viel«: »hay harta gente« (umgangssprachlich).
5.1 | el lienzo | die Leinwand (Malerei) | nomen m | Pintó sobre un lienzo enorme. | Er malte auf eine riesige Leinwand.
5.1 | el trazo | der Strich / Pinselstrich | nomen m | Me gusta la fuerza de sus trazos. | Mir gefällt die Kraft seiner Striche.
5.1 | la vanguardia | die Avantgarde | nomen f | Fue un artista de vanguardia. | Er war ein Avantgarde-Künstler.
5.1 | abstracto | abstrakt | adjektiv | Prefiere el arte abstracto. | Sie bevorzugt abstrakte Kunst.
5.1 | la pincelada | der Pinselstrich | nomen f | Con pocas pinceladas creó un paisaje. | Mit wenigen Pinselstrichen schuf er eine Landschaft.
5.1 | a cual más | einer … als der andere | wendung | Los cuadros son a cual más bello. | Die Bilder sind eins schöner als das andere.
5.2 | la crítica de cine | die Filmkritik | wendung | Leí una crítica de cine muy dura. | Ich habe eine sehr harte Filmkritik gelesen.
5.2 | el guion | das Drehbuch | nomen m | El guion es flojo. | Das Drehbuch ist schwach. | seit 2010 ohne Akzent: guion.
5.2 | flojo | schwach / lahm | adjektiv | La segunda parte es más floja. | Der zweite Teil ist schwächer.
5.2 | el reparto | die Besetzung | nomen m | El reparto es excelente. | Die Besetzung ist ausgezeichnet.
5.2 | el largometraje | der Spielfilm | nomen m | Es su primer largometraje. | Es ist sein erster Spielfilm.
5.2 | el ritmo narrativo | das Erzähltempo | wendung | El ritmo narrativo decae a la mitad. | Das Erzähltempo lässt in der Mitte nach.
5.2 | el ir y venir | das Hin und Her | wendung | El constante ir y venir de los personajes cansa. | Das ständige Hin und Her der Figuren ermüdet.
5.2 | conmovedor | bewegend | adjektiv | Tiene un final conmovedor. | Er hat ein bewegendes Ende.
5.2 | previsible | vorhersehbar | adjektiv | La trama es demasiado previsible. | Die Handlung ist zu vorhersehbar.
5.2 | el argumento central | die Haupthandlung | wendung | El argumento central gira en torno a una familia. | Die Haupthandlung dreht sich um eine Familie.
5.3 | leído | belesen | adjektiv | Es una persona muy leída. | Sie ist sehr belesen. | aktive Bedeutung des Partizips.
5.3 | atrevido | gewagt / kühn | adjektiv | Fue una interpretación atrevida. | Es war eine gewagte Interpretation.
5.3 | el virtuosismo | die Virtuosität | nomen m | Tocó con un virtuosismo asombroso. | Er spielte mit erstaunlicher Virtuosität.
5.3 | la sala de conciertos | der Konzertsaal | wendung | La sala de conciertos estaba llena. | Der Konzertsaal war voll.
5.3 | el aforo | die Platzkapazität | nomen m | El aforo es de mil personas. | Der Saal fasst tausend Personen.
5.3 | la ovación de pie | die stehenden Ovationen | wendung | Terminó con una ovación de pie. | Es endete mit stehenden Ovationen.
5.3 | desafinar | falsch singen / verstimmt sein | verb | El tenor desafinó un poco. | Der Tenor sang etwas falsch.
5.3 | el estreno | die Premiere | nomen m | Fuimos al estreno de la ópera. | Wir gingen zur Premiere der Oper.
5.3 | callado | schweigsam | adjektiv | Es un hombre callado. | Er ist ein schweigsamer Mann. | aktive Bedeutung: der, der schweigt.
5.3 | desconfiado | misstrauisch | adjektiv | El público es desconfiado con lo nuevo. | Das Publikum ist misstrauisch gegenüber Neuem. | aktive Bedeutung des Partizips.
""")
