# Vokal – Recherche: Ideen und Fallstricke

Stand: 2026-12-04 · Web-Recherche als Ergänzung zu [lernkonzept.md](lernkonzept.md). Was dort schon steht (FSRS, zwei Richtungen, Selbstbewertung beim Sprechen, Kapitel nach Situationen, Kulturnotizen, Spickzettel, Pausen-Verteilung, Export), wird hier nicht noch einmal vorgeschlagen. Die Recherche bestätigt diese Punkte; neu sind nur Ergänzungen, Warnungen und Inhaltsideen.

Priorität: **A** = vor dem Bau einplanen · **B** = sinnvolle Ergänzung · **C** = später oder optional. Bei jedem Punkt steht, ob er eine feste Projektregel berührt.

---

## A. Vor dem Bau einplanen (vor allem Technik auf dem iPhone)

### A1. Keine Navigation über `#` in der Adresse
Als Home-Bildschirm-App stoppt iOS bei jedem Wechsel des `#`-Teils der Adresse das Mikrofon und fragt die Erlaubnis neu ab. Safari selbst macht das nicht. Der Fehler ist seit 2020 bekannt und laut Einträgen von 2025 noch nicht verschwunden (Rückfall unter iOS 18.5, erneute Abfrage nach Kaltstart).
**Für Vokal:** Bildschirme nur per JavaScript umschalten, die Adresse bleibt immer gleich. Mikrofon erst beim Nachsprechen anfordern und nach der Übung wieder freigeben. Damit rechnen, dass iOS nach jedem Neustart der App einmal fragt, und das im Hinweis ruhig erklären.
Quelle: [WebKit Bug 215884](https://bugs.webkit.org/show_bug.cgi?id=215884)

### A2. Nachsprechen braucht einen Plan B ohne Aufnahme
Es gibt Berichte, dass `MediaRecorder` in Home-Bildschirm-Apps nur beim ersten Öffnen aufnimmt und nach Schließen und Wiederöffnen erst nach einem iPhone-Neustart wieder geht. Welches Audioformat iOS aufnimmt, muss am Gerät geprüft werden (`MediaRecorder.isTypeSupported`).
**Für Vokal:** Vor jeder Sprechübung kurz prüfen, ob Aufnahme klappt. Wenn nicht, ohne Fehlermeldung auf **„Mitsprechen“** umschalten: Satz hören, gleichzeitig oder direkt danach laut mitsprechen (Shadowing), selbst bewerten. Die Übung fällt so nie aus. Ein Satz erklärt, warum gerade nicht aufgenommen wird.
Quelle: [Apple Developer Forum 797987](https://developer.apple.com/forums/thread/797987)

### A3. Spanische Stimmen auf dem iPhone sind unsicher
Seit iOS 18 fehlen in der Web-Sprachausgabe auf echten iPhones die guten Stimmen (z. B. „Paulina“ es-MX, „Mónica“ es-ES). Übrig bleiben teils nur schlechter klingende „Eloquence“-Stimmen. Heruntergeladene Zusatzstimmen tauchen in Safari oft gar nicht auf, und alle Stimmen melden sich als „Standard“.
**Für Vokal:** Stimme nach Sprachcode wählen (Reihenfolge es-MX, es-US, es-419, dann es-ES), Namen nur als Zusatz. In der Hörprobe im Onboarding zeigen, welche Stimme läuft. Beim Bau als Erstes auf Daniels iPhone testen, welche Stimmen da sind.
**Berührt eine feste Regel:** Klingen die Stimmen zu schlecht, wären vorab aufgenommene Tondateien die Alternative (vom Service Worker offline gespeichert). Das wären zusätzliche Dateien neben der HTML-Datei, also erst Daniel fragen, sobald der Test ein schlechtes Ergebnis zeigt.
Quellen: [Apple Developer Forum 764438](https://developer.apple.com/forums/thread/764438), [Readium: Web Speech in Browsern](https://readium.org/speech/docs/WebSpeech.html)

### A4. Speicher beim ersten Start als „dauerhaft“ anfragen
Seit iOS 17 gilt: Daten einer Seite können bei Speichermangel oder langer Nichtnutzung gelöscht werden, außer die Seite ist im „persistenten“ Modus. Den kann man mit `navigator.storage.persist()` anfragen, Home-Bildschirm-Apps bekommen ihn bevorzugt.
**Für Vokal:** Beim ersten Start einmal `persist()` aufrufen und das Ergebnis in den Einstellungen nüchtern anzeigen („Speicher geschützt: ja/nein“). Den monatlichen Export-Hinweis nur zeigen, wenn der Schutz nicht gewährt wurde oder der letzte Export lange her ist. Bei vollem Speicher sauber abfangen statt abstürzen.
Quelle: [WebKit: Updates to Storage Policy (2023)](https://webkit.org/blog/14403/updates-to-storage-policy/)

---

## B. Sinnvolle Ergänzungen der Lernlogik

### B1. Lückensätze als dritte Kartenform, ab etwa 300 Wörtern
Clozemaster und andere argumentieren: Ein Wort im Satz abzurufen bereitet besser auf echte Gespräche vor als die nackte Vokabel, Karteikarten sind aber am Anfang schneller. Ihre Empfehlung ist genau die Reihenfolge, die zu Vokal passt: erst Karten, dann Lückensätze. (Achtung: Anbieter-Blog ohne zitierte Studien, daher als Praxiserfahrung werten.)
**Für Vokal:** Ein gut gelerntes Wort erscheint ab und zu nicht als Karte, sondern als Lücke in einem *anderen* Beispielsatz als dem auf der Karte. Das prüft, ob das Wort auch in neuem Zusammenhang sitzt. Passt zu Grundsatz 4 (echte Sätze).
Quelle: [Clozemaster: Cloze vs. Flashcards](https://www.clozemaster.com/blog/?p=7651)

### B2. Ähnliche Grammatik gemischt üben, nicht nur blockweise
Eine Meta-Analyse zeigt: Gemischtes Üben hilft vor allem bei Dingen, die man leicht verwechselt, und bringt bei einfachen Wortlisten wenig.
**Für Vokal:** Nach einer Lektion gezielt Mischrunden für verwechselbare Paare: ser/estar, ser/estar/hay, tener/estar („tengo hambre“, „estoy cansado“), gustar vs. querer, später indefinido/imperfecto und por/para. Die Erklärung bei falscher Antwort sagt dann, woran man den Unterschied erkennt.
Quelle: [Brunmair & Richter 2019, Meta-Analyse](https://pubmed.ncbi.nlm.nih.gov/31556629/)

### B3. Kurze Denkfrage vor der Grammatik-Erklärung
Studien zum „Vortesten“ finden, dass ein Rateversuch vor dem Lernen das spätere Behalten verbessert, auch wenn man falsch rät. Pan & Sana (2021) fanden Vortesten ähnlich wirksam wie Abfragen danach.
**Für Vokal:** Vor einer neuen Regel *eine* Frage, z. B. „Was meinst du: ‚Ich bin müde‘, soy oder estoy?“. Wird nicht bewertet und nicht gespeichert, danach kommt sofort die Erklärung. Widerspricht „Verstehen vor Üben“ nicht, weil es keine Prüfung ist, sondern Neugier weckt.
Quelle: [Pan & Sana 2021, J. Exp. Psychology: Applied (PDF)](https://sc-pan.github.io/pdf/PS_2021.pdf) (Studie selbst nicht vollständig gelesen, nur Titel und Kernaussage)

### B4. Brücken vom Deutschen ins Spanische
Die Methode von *Language Transfer* (kostenloser Audiokurs „Complete Spanish“) baut darauf, Sprache aus Mustern abzuleiten statt auswendig zu lernen. Für Deutschsprachige gibt es viele solche Muster: *-tion → -ción* (Nation → nación), *-tät → -dad* (Universität → universidad), *-ieren → -ar* (telefonieren → telefonear), *-ös → -oso* (nervös → nervioso).
**Für Vokal:** In den Grammatik-Erklärungen kleine Kästen „Das kannst du schon“, die mit einem Muster auf einen Schlag viele Wörter erschließen. Gibt am Anfang viel Selbstvertrauen ohne künstliches Lob.
Quellen: [Language Transfer – About](https://www.languagetransfer.org/about), [Podcast Complete Spanish](https://podcasts.apple.com/nz/podcast/complete-spanish/id1503234937)

### B5. Leicht verständliche Hörtexte aus bekannten Wörtern
*Dreaming Spanish* zeigt, wie viel verständliches Hören bringt (Stufen von Superbeginner bis Advanced, grob 150 Stunden bis „Beginner“). Den Ansatz „300 Stunden nur hören, nicht sprechen“ übernehmen wir bewusst nicht, weil Daniel für die Reise früh sprechen muss.
**Für Vokal:** In der Bibliothek kurze „Geschichten“ (5 bis 10 Sätze, mit Ton), die fast nur aus Wörtern bestehen, die Daniel schon als „sicher“ oder „in Arbeit“ hat. Die App zeigt nur Texte an, die passen. Ohne Abfrage, einfach hören und mitlesen. Mit wachsendem Wortschatz kommen neue Texte dazu.
Quelle: [FluentU: Dreaming Spanish Review](https://www.fluentu.com/blog/reviews/dreaming-spanish/)

---

## Inhalte (für Schritt 2)

### I1. Dominikanisch: was im Konzept noch fehlt
Schon drin: verschlucktes s, *pa'*, r/l. Ergänzen:
- **-ado → -ao:** *casao, cansao, pescao*. Das hört man ständig.
- **Fragen ohne Umstellung, mit Pronomen:** *¿Qué tú quieres?*, *¿Cómo tú estás?* statt *¿Qué quieres?*. Verstehen, im eigenen Sprechen Standard verwenden.
- **Schnelle Zusammenziehungen:** *to' 'ta bien* = *todo está bien*.
- **Wörter mit anderer Bedeutung als in Spanien:** *guapo* = wütend, streitlustig (nicht „hübsch“), *chulo* = schön/cool, *tícher* = Trikot.
- **Nützlicher Alltagswortschatz:** *concho* (Sammeltaxi), *yipeta* (SUV), *colmado*, *zafacón* (Mülleimer), *guineo* (Banane), *lechoza* (Papaya), *chin* (ein bisschen), *yala* (okay), *pana* (Kumpel), *vaina* (Ding, Sache), *¡Qué vaina!* (So ein Mist), *nítido* (super), *tato* (alles gut), *cuarto(s)* (Geld), *tíguere* (Schlitzohr).
- **Nur erkennen, nicht nachmachen:** *ello hay…*, doppelte Verneinung am Satzende (*yo no voy no*).

Quellen: [Wikipedia: Dominican Spanish](https://en.wikipedia.org/wiki/Dominican_Spanish), [FluentU: Dominican Slang](https://www.fluentu.com/blog/spanish/dominican-slang/), [Lingoda: Dominican Spanish](https://www.lingoda.com/blog/en/dominican-spanish/)

### I2. Typische Stolperfallen deutscher Lerner als eigene Hinweise
Häufig genannte Fehler, die als Fehler-Erklärung bei den passenden Übungen hinterlegt werden sollten:
- *Soy cansado* → *estoy cansado*; Alter mit *tener*: *tengo 40 años*.
- *Yo gusto* → *me gusta*.
- Persönliches *a*: *veo a mi hermana*.
- Doppelte Verneinung ist richtig: *no veo a nadie*.
- Unterpronomen weglassen (steht schon im Konzept).
- *pero/perro*, *caro/carro*: Minimalpaare für die r-Lektion.
- Geschlecht entgegen der Endung: *el problema, el día, la mano*.
- Falsche Freunde: *alto* = groß/hoch (nicht alt), *camino* = Weg (nicht Kamin), *embarazada* = schwanger (nicht „verlegen“, das ist *tengo vergüenza*), *carta* = Brief/Speisekarte (nicht Karte), *compromiso* = Verpflichtung (nicht Kompromiss).

Quellen: [Univext: häufige Spanisch-Fehler](https://univext.com/de/blog/421/haeufige-spanisch-fehler), [MosaLingua: Deutsch–Spanisch](https://www.mosalingua.com/de/deutsch-spanisch-uebersetzungen/), [Wikibooks: Spanisch – Besonders knifflig](https://de.wikibooks.org/wiki/Spanisch/_Besonders_knifflig) (die letzten beiden falschen Freunde aus eigenem Wissen ergänzt)

---

## C. Später oder optional

### C1. Ziel-Erinnerungsquote später anpassbar machen
Die FSRS-Entwickler empfehlen keinen festen Wert. Die beste Quote hängt vom Lernenden ab: höher bedeutet mehr Wiederholungen, niedriger mehr Vergessen. 90 % als Start ist üblich und bleibt. Nach einigen hundert Wiederholungen könnte die Einstellungsseite 85 bis 95 % anbieten, mit einem Satz zur Folge („95 % heißt ungefähr doppelt so viele Wiederholungen“). Als fertige Bibliothek bietet sich **ts-fsrs** an (JavaScript, läuft im Browser).
Quellen: [FSRS-Wiki: The optimal retention](https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-optimal-retention), [ts-fsrs auf npm](https://npmjs.com/package/ts-fsrs), [Anki-Handbuch: Deck Options](https://docs.ankiweb.net/deck-options.html)

### C2. Lernzeit auch pro Woche statt nur pro Tag
In Interviews zu Duolingo beschrieben Lernende, dass Tagesvorgaben für Leute, die nur am Wochenende lernen, nicht funktionieren. Vokal hat schon keine Streaks. Zusätzlich könnte das Onboarding „Ich lerne lieber an wenigen Tagen länger“ anbieten, dann verteilt die App neue Wörter entsprechend.
Quelle: [Mogavi et al. 2022, „When Gamification Spoils Your Learning“](https://arxiv.org/abs/2203.16175)

---

## Bestätigt, was Vokal schon richtig macht

Die Studie von Mogavi et al. (Forenanalyse über neun Jahre und 15 Interviews, überwiegend A1/A2) nennt als schädlichste Duolingo-Mechaniken: **Ligen und Ranglisten** (am stärksten kritisiert), **XP-Jagd** (Punkte unabhängig vom Schwierigkeitsgrad, verleitet zu leichten Lektionen), **Streaks** (Druck, Schummeln, untauglich für Wochenend-Lernende), **Benachrichtigungen**, die Lernende behandeln, als würden sie Lernen hassen, und **Abzeichen**, die zu „Binge-Lernen“ führen. Folgen waren Angst, Schuldgefühle, Vertrauensverlust und Abbruch. Vokal verzichtet auf all das, damit liegt das Konzept genau auf der Linie dieser Befunde.
Quelle: [arXiv 2203.16175](https://arxiv.org/abs/2203.16175)

## Bewusst nicht übernommen

- **Automatische Aussprache-Bewertung oder Spracherkennung als Richter:** auf dem iPhone in Web-Apps unzuverlässig (siehe A1 bis A3). Bleibt Zusatz, wie entschieden.
- **KI-Gesprächspartner:** bräuchte einen Server und meist ein Konto. Berührt die feste Regel „kein Konto, alles lokal“.
- **Push-Erinnerungen:** würden Benachrichtigungen voraussetzen und erzeugen genau den Druck, den Vokal vermeiden soll.
- **Nur-Hören ohne Sprechen (reiner Comprehensible-Input-Ansatz):** passt nicht zum Reiseziel, siehe B5.
- **Zusätzlich heruntergeladene iOS-Stimmen empfehlen:** erscheinen in Safari oft nicht, siehe A3.
