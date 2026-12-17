# Sprachbewertung verbessern: Konzept

Stand: 2026-12-15 · Konzept, noch nichts gebaut. Baut auf `spracherkennung-recherche.md` (4.12.) auf.
Daniels Rückmeldung: „Sprachbewertung muss besser werden, aktuell so la la.“

## Warum es heute nur „so la la“ ist

Heute läuft Sprechen so: Daniel diktiert über die iOS-Tastatur (Español), Vokal vergleicht den Text Buchstabe für Buchstabe mit dem Zielsatz. Das hat drei eingebaute Schwächen:

1. **Das Diktat ist kein Ohr, sondern ein Schreiber.** Es macht aus allem, was es hört, möglichst sinnvolle spanische Wörter. Ein deutsch gefärbtes „perro“ mit einfachem r wird oft trotzdem „perro“, weil der Satz es nahelegt. Vokal sieht dann „alles richtig“, obwohl die Aussprache wackelt.
2. **Der Abgleich vergleicht Schreibweise, nicht Klang.** „vaca“ und „baca“, „hay“ und „ahí“, „a ver“ und „haber“ klingen gleich oder fast gleich, zählen aber als Fehler. Umgekehrt merkt Vokal nicht, *was* am Wort falsch war.
3. **Die Rückmeldung ist allgemein.** Sie sagt „sprich deutlicher“, aber nicht, welcher Laut schuld ist und wie man ihn bildet.

## Was ich heute (15.12.2026) neu geprüft habe

| Weg | Stand heute | Quelle |
|---|---|---|
| Safari-Spracherkennung (Web Speech) | Seit **iOS 27 kaputter als vorher**: Nach dem ersten Satz kommt oft nur noch Stille, auch im Home-Bildschirm-Modus. Mehrere Entwickler bestätigen es (Okt.–Nov. 2026). Das Tastatur-Diktat läuft dabei weiter. | [WebKit 326069](https://bugs.webkit.org/show_bug.cgi?id=326069), [WebKit 321436](https://bugs.webkit.org/show_bug.cgi?id=321436), [WebKit 331689](https://bugs.webkit.org/show_bug.cgi?id=331689) |
| iOS-Diktat (heute in Vokal) | Läuft weiter zuverlässig, offline, auf dem Gerät. Bleibt aber ein Schreiber mit Sprachmodell. | Apple Support, Bug 326069 Kommentar 5 |
| Whisper / Moonshine im Browser | Möglich (WebGPU seit iOS 26), Spanisch-Modelle ab ca. 32 MB. Aber auch das sind Schreiber, die Wörter „glätten“. Für Aussprache nicht besser als das Diktat. | [Moonshine-Modelle](https://moonshine-voice.readthedocs.io/en/stable/models/available-models), [transformers.js #1700](https://github.com/huggingface/transformers.js/pull/1700) |
| **Laut-Bewertung auf dem Gerät (neu)** | Seit Ende Nov. 2026 gibt es **Pronunciada**: offene Aussprache-Bewertung, 52-MB-Modell, 10 Sprachen inkl. Spanisch, läuft als WebAssembly im Browser, ohne Server. Bewertet jeden Laut und jedes Wort gegen den Zielsatz. Hört, was wirklich gesagt wurde, ohne Wörter zu „verbessern“. | [pronunciada.dev](https://pronunciada.dev/), [GitHub](https://github.com/moglearn/pronunciada), [Browser-Teil](https://github.com/moglearn/pronunciada/blob/main/docs/CPP_PORT.md) |
| Cloud (Azure usw.) | Weiterhin Konto, Schlüssel, Kosten, Stimme geht an fremde Server. Passt nicht zu Vokal. | – |
| Mikrofon in der Home-Bildschirm-App | Funktioniert, aber iOS fragt **bei jedem App-Start einmal** nach der Erlaubnis (bekannter offener Fehler). Innerhalb einer Sitzung nicht erneut. | [WebKit 327237](https://bugs.webkit.org/show_bug.cgi?id=327237) |

## Vorschlag: zwei Stufen

### Stufe A: Das Diktat klüger auswerten (sofort machbar, Ein-Datei-Regel bleibt)

Kein neuer Weg für Daniel, gleiche Bedienung. Was sich ändert:

1. **Vergleich nach Klang statt nach Schreibweise.** Vokal wandelt Ziel und Gehörtes nach spanischen Ausspracheregeln in eine einfache Lautform (b = v, c/z = s vor e/i, ll = y, h stumm, qu = k, j = g vor e/i …). Was gleich klingt, gilt als erkannt. Damit fallen falsche Fehler wie „baca“ statt „vaca“ weg.
2. **Wortgrenzen tolerant.** „ala“ ↔ „a la“, „porque“ ↔ „por qué“, „a ver“ ↔ „haber“ werden zusammen betrachtet.
3. **Zahlen, Uhrzeiten, Preise vollständig.** Bis 1000, „2:30“, „$5“, „5 %“. Heute nur bis 20 und wenige Zehner.
4. **Sagen, welcher Laut schuld ist.** Aus dem Unterschied wird die Fehlerart bestimmt: r ↔ rr, Vokal vertauscht (e/i, o/u), End-s fehlt, b/p, d/t, ñ/n, j. Statt „sprich deutlicher“ dann z. B.: „„perro“ kam als „pero“ an. Das doppelte r rollen: Die Zunge flattert mehrmals.“ Dazu ein Knopf, der genau dieses Wort langsam vorspricht.
5. **Gezielt nachüben.** Bei einem Lautfehler bietet Vokal das Wortpaar an (pero / perro), beide anhören, dann nur das eine Wort sagen.
6. **Laut-Profil über die Zeit.** Welche Laute das iPhone bei Daniel immer wieder nicht versteht, landet im Fehlerprofil (in Worten, ohne Zahlen) und kommt als kurze Lautübung in die Wiederholung.
7. **Zweiter Versuch sichtbar.** „Jetzt kam „perro“ richtig an.“ statt nur neuer Farben.

**Grenze, ehrlich:** Das Diktat glättet weiterhin. Feine Aussprachefehler, die trotzdem zum richtigen Wort führen, sieht Stufe A nicht. Sie macht die Rückmeldung fairer und konkreter, aber nicht hellhöriger.

### Stufe B: Echte Laut-Bewertung auf dem iPhone (Pronunciada)

Vokal nimmt den Satz selbst auf und bewertet jeden Laut gegen den Zielsatz, auf dem Gerät.

**So fühlt es sich an:** Tipp auf „Sprechen“ → Satz sagen → Vokal hört die Pause und hört selbst auf → nach etwa einer halben Sekunde erscheint der Satz mit Farben pro Wort. In einem unsicheren Wort ist der Laut markiert (pe**rr**o) mit einem Satz dazu, wie man ihn bildet. **Keine Zahl, keine Prozent, keine Note.** Die Wahrscheinlichkeiten des Modells übersetzt Vokal nur in drei Zustände: gut verstanden · unsicher · nicht gehört. Keine Tastatur, kein Umstellen auf Español, keine zweite Aufnahme, kein Selbst-Anhören.

**Vorteile**
- Hört die Aussprache selbst, nicht nur das Ergebnis eines Schreibers. Erkennt z. B. einfaches statt gerolltes r, deutsch gefärbte Vokale, fehlende Laute, auch die Wortbetonung.
- Bedienung einfacher als heute (ein Tipp, keine Tastatur, kein Globus).
- Offline nach dem ersten Laden, nichts verlässt das iPhone, kein Konto, keine Kosten.
- Laut Hersteller in Tests mit echten Lernenden genauer als Azure, auch für Spanisch. (Herstellerangabe, nicht von mir geprüft.)
- Passt zu allen Sprechübungen in Vokal, denn dort ist der Zielsatz immer bekannt (Sprechen, Rollenspiel, Mitspielen).

**Nachteile und Risiken**
- **Ein-Datei-Regel:** Neben der HTML-Datei kämen Modelldateien dazu, einmal etwa **70 MB** (Modell 52 MB, Spanisch-Datei 3–9 MB, Programmteil ca. 13 MB). Danach im App-Speicher, offline. Das braucht deine Freigabe, ähnlich wie beim Service Worker.
- **Mikrofon-Frage bei jedem App-Start** (iOS-Fehler, nicht änderbar). Einmal „Erlauben“ pro Sitzung.
- **Sehr junges Projekt** (seit Nov. 2026, eine Person pflegt es). Lizenz passt (Apache-2.0, Modell CC BY 4.0, Namensnennung in „Über Vokal“).
- **Auf dem iPhone im Browser von mir nicht getestet.** Der Hersteller nennt: 11-Sekunden-Aufnahme in einem Handy-Browser in 0,5 s; Speicherbedarf 0,36 GB (iOS-Grenze für Webseiten 2 GB). Ob das auf deinem iPhone im Home-Bildschirm-Modus so läuft, muss ein Prüfstück zeigen.
- Bewertet wurde mit Lernenden anderer Muttersprachen; wie gut es typische deutsche Fehler trifft, ist offen.
- Aufwand: Ich müsste den WebAssembly-Teil selbst bauen und einbinden. Das ist der größte Umbau am Sprechen bisher.

**Rückfallweg:** Wenn das Modell nicht geladen ist oder das Mikrofon verweigert wird, bleibt das Diktat (mit Stufe A) als zweiter Weg erhalten.

## Empfehlung

1. **Stufe A jetzt bauen.** Berührt keine feste Regel, macht die Rückmeldung sofort fairer und konkreter.
2. **Stufe B als Prüfstück bauen**, getrennt von der App: eine Seite, die auf deinem iPhone (Home-Bildschirm) Modell lädt, aufnimmt und bewertet. Du probierst 5–10 Sätze, ich frage nach, ob die Markierungen stimmen. Erst wenn das am echten iPhone überzeugt, kommt Stufe B in die App und das Diktat wird zum Rückfallweg.
3. **Optional, 2 Minuten, schon heute:** Die offizielle Demo auf dem iPhone in Safari öffnen ([pronunciada-demo](https://pronunciada-demo.cada-develop.workers.dev/)), Modell laden, „Measure this device“ tippen. Dann wissen wir vor jedem Bau, ob dein iPhone das Modell schnell genug rechnet. (Ich weiß nicht sicher, ob die Online-Demo Spanisch anbietet; für die Geschwindigkeit ist die Sprache egal.)

## Was sich an den festen Regeln ändern würde (nur bei Stufe B)

- CLAUDE.md, Technik: „eine HTML-Datei plus Service Worker und App-Symbol“ → zusätzlich Modelldateien für die Aussprache-Bewertung (ca. 70 MB, einmal geladen).
- CLAUDE.md, Sprechen: „über das iOS-Diktat … keine eigene Aufnahme“ → Hauptweg eigene Aufnahme mit Laut-Bewertung auf dem Gerät, Diktat als Rückfallweg. Weiterhin ohne Punkte, Note und Selbst-Anhören.

## Teststand dieses Konzepts

- Am echten iPhone bestätigt: nichts.
- Nur in Emulation getestet: nichts (reines Konzept).
- Ungeprüft: alle Leistungsangaben zu Pronunciada (Herstellerangaben), Verhalten im Home-Bildschirm-Modus.

## Nachtrag 15.12.2026: Umsetzung

- **Stufe A** gebaut (PR #18), nur in Emulation getestet.
- **Stufe B Prüfstück**: `docs/pruefstueck/aussprache/` (live nach Merge unter `/vokal/pruefstueck/aussprache/`).
  - Kein eigener WebAssembly-Bau nötig: Es gibt das fertige npm-Paket `pronunciada` 1.4.0 (13 MB `.wasm`), liegt neben der Seite.
  - Modell (52 MB) und Spanisch-Datei (8 MB) kommen beim ersten Mal von Hugging Face und bleiben im Cache Storage.
  - Ausspracheregeln für die Sätze (Ziel-Laute) werden vorab mit dem Python-Paket erzeugt (`saetze.json`, 14 A1-Sätze).
  - Aufnahme über Mikrofon mit eigenem Pegel: endet von selbst nach 1,1 s Ruhe.
  - Achtung: Pronunciada schreibt im Spanischen das gerollte rr als „ɾ“ und das einfache r als „r“ (umgekehrt zur IPA). Gegenprobe: Ein einfaches r, gegen „ɾ“ geprüft, sinkt deutlich (0,2 bis 0,5), die Unterscheidung funktioniert also.
  - Emulation (Chromium, Laptop-CPU, eingespielte Aufnahme eines Muttersprachlers, 9 s): Laden 3,2 s aus lokaler Datei, Bewerten 1,7 s. Ein vertauschtes Wort („lunar“ statt „lugar“) wird als unsicher erkannt, der falsche Laut (n) benannt.
  - Grenzwerte (Wort gut ab 0,6, Laut unsicher unter 0,6, Betonung unter 0,4) sind Startwerte und werden mit Daniels Protokoll eingestellt.

## Nachtrag 15.12.2026, erster Test am iPhone (Safari-Tab, iOS 27.2)

- **Am iPhone bestätigt:** Modell lädt (erstes Mal 31 s), Bewertung je Satz 0,26–0,44 s, Mikrofon geht im Safari-Tab. Sauber gesprochene Wörter liegen bei 0,76–1,0, also klar über der Grenze 0,6.
- „Visité“ mit falscher Betonung erkannt (0,06), von Daniel als „stimmt“ markiert.
- Zwei Aufnahmen waren auffällig kurz (1,2 s für „Tengo una reserva“, 1,6 s für „Quisiera el pollo, por favor“), Wörter danach „kaum gehört“. Vermutlich endete die Aufnahme zu früh. Geändert: Ende erst nach 1,5 s Ruhe und frühestens nach 0,13 s je Silbe, leisere Schwelle, hinten 1 s Rand statt 0,45 s; Hinweis bei sehr kurzer Aufnahme.
- Wörter, die Pronunciada nicht im Wörterbuch hat (z. B. „maracuyá“), werden nur geschätzt: dort jetzt Grenze 0,2 statt 0,6.
- Noch ungeprüft: Home-Bildschirm-Modus.
