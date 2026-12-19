# Klarerer Aufbau: Tageseinstieg und Lernpfad (Vorschlag 2026-12-15)

Status: **Von Daniel freigegeben 2026-12-15 („Ja, komplett so bauen“), gebaut, siehe lernkonzept.md Abschnitt 54.** Anlass: Daniel, 2026-12-15: „Die Logik, wie die App aufgebaut ist, könnte besser sein.“
Grundlage: Lesen des Quelltexts (app/vokal.html, seiteHeute, seiteBibliothek, seiteFortschritt, seiteEinstellungen, baueSitzung).
**Prüfstand:** Alles unten ist aus dem Code abgeleitet. Am iPhone bestätigt: nichts. Emulation: noch nichts gebaut. Ungeprüft: ob die Stellen am Gerät wirklich so wirken, wie der Code vermuten lässt.

## 1. Was heute unklar ist

1. **Heute zeigt bis zu zehn Karten untereinander.** Hauptkarte, Kapitelrückblick, Standortbestimmung, Wochenrückblick, neue Geschichte, Niveau-Wechsel, Reise, „Danach“, „Wörter sitzen sicher“, dazu Hinweise zu Installation und Sicherung. Mehrere haben einen eigenen Knopf in gleicher Größe. Die Frage „Was ist jetzt dran?“ beantwortet die Seite nicht mit einem Blick.
2. **Der Tagesablauf ist nicht sichtbar.** Die Hauptkarte nennt Lektion und Chips („Neue Wörter“, „Dialog“). Dass danach unangekündigt Hörsätze und Zahlenaufgaben angehängt werden (baueSitzung), erfährt man erst in der Sitzung.
3. **Der Lernpfad ist unsichtbar.** Die Kursstruktur (Niveau → Kapitel → Lektion) steht an zwei Orten: in der Bibliothek (Niveau-Chips, Kapitelliste) und im Fortschritt (aufklappbare Kurskarte, nur Zähler). Beide zeigen nicht „Hier bist du, das kommt als Nächstes“. Auf Heute gibt es nur „Danach“ mit zwei Titeln.
4. **Die Bibliothek mischt Nachschlagen und Üben.** Zwölf Einträge in einer flachen Liste: Wörter, Grammatik, Verbtabellen, Aussprache, Spickzettel, Stolperfallen, Hilfe (Nachschlagen) neben Hörtraining, Zahlen, Geschichten, Rollenspiele (Üben).
5. **Fortschritt hat neun Karten**, einige doppelt: Wiederholungsvorschau auch als „Danach“ auf Heute, „sicher“-Zahl auch auf Heute. Fehlerprofil, Problemwörter und „So passt sich Vokal an“ sind drei getrennte Karten für dieselbe Frage: „Woran hakt es?“. Sie bieten Üben an, stehen aber in einer Rückschau.
6. **Mehrere Wege zum selben Ziel.** Niveau wechseln und Einstufung: je an Heute, Bibliothek und Standortbestimmung. Reiseeinschätzung: Heute und Einstellungen. Kapitelrückblick: Heute und Kapitelseite.
7. **Einstellungen sind eine lange Mischseite.** Lernzeit, Stimme, Langsam, Pakete, Reise, Erinnerung, Diktat-Test, Sicherung, Zurücksetzen. Der Diktat-Test gehört inhaltlich zum Sprechen, die Erinnerung zum Lernrhythmus.

## 2. Vorschlag

Es kommen **keine neuen Schalter** dazu. Es wird umgeordnet, zusammengelegt und sichtbar gemacht, was die App ohnehin weiß.

### 2.1 Heute = ein Tageseinstieg mit einer nächsten Aktion
- **Eine Hauptkarte „Als Nächstes“** mit genau einem Knopf. Darunter der Ablauf in Worten, in der echten Reihenfolge: „1 Wiederholen (12 Karten) · 2 Neue Wörter (4) · 3 Dialog · Zum Schluss: kurz Hören“. Keine Überraschung mehr in der Sitzung.
- **Ein Angebot „Außerdem“ statt fünf Karten.** Höchstens eines gleichzeitig, nach fester Rangfolge: Niveau abgeschlossen > Kapitelrückblick > Standortbestimmung > Wochenrückblick > neue Geschichte. Alles andere bleibt am eigentlichen Ort auffindbar (Kurs, Bibliothek, Rückblick).
- **Ein Hinweisstreifen oben**, nie zwei: Installation, Speicher voll, Sicherung fällig, in dieser Rangfolge.
- **Mini-Pfad statt „Danach“:** „Kapitel 3, Lektion 4 von 12“ mit den nächsten zwei Lektionen. Tippen führt in den Kurs.
- Entfällt: „Wörter sitzen sicher“ (steht im Rückblick). Reise bleibt, aber nur wenn ein Datum gesetzt ist, als eine Zeile.
- Ist alles erledigt: ruhiger Ausstieg wie bisher, plus der eine Außerdem-Vorschlag.

### 2.2 Kurs = der Lernpfad als Karte
- Neue Seite **„Kurs“**. Oben ein Niveaustreifen A1–C2 (aktuelles hervorgehoben), darunter ein senkrechter Pfad: Kapitel als Stationen, Lektionen als Punkte (erledigt, aktuell, offen). Beim Öffnen springt die Seite sanft zur aktuellen Lektion.
- Hier liegen alle Strukturwege: Lektion ansehen oder lernen, Kapitelrückblick (am Kapitelende), Einstufung („Was kenne ich schon?“), Niveauwechsel. Damit fallen diese Doppelwege auf Heute und in der Bibliothek weg.
- Die Kurskarte im Fortschritt entfällt, weil der Pfad sie ersetzt.
- Keine Sperren: Alles bleibt anwählbar wie jetzt, der Pfad zeigt nur die empfohlene Reihenfolge.

### 2.3 Bibliothek = Nachschlagen und Üben getrennt
- Suchfeld bleibt oben. Zwei Gruppen: **Nachschlagen** (Wörter, Grammatik, Verbtabellen, Aussprache, Spickzettel, Stolperfallen, Hilfe) und **Üben** (Hörtraining, Zahlen, Geschichten, Rollenspiele, Fehler üben).
- Die Kapitel- und Niveaulisten wandern in den Kurs.

### 2.4 Fortschritt wird „Rückblick“
- Drei Karten statt neun: **Wortschatz** (aktuelles Niveau), **Diese Woche** (7 Tage und Wiederholungsvorschau zusammen), **Woran es hakt** (Anpassung, Fehlerprofil, Problemwörter zusammen, mit Knopf „Üben“).
- Standortbestimmung bleibt als Angebot, aber nur hier und im Kurs.

### 2.5 Einstellungen sortiert
- Gruppen in dieser Reihenfolge: **Lernen** (Lernzeit, Reise, Erinnerung), **Sprache und Stimme** (Stimme, Langsam, Diktat-Test; Zusatzpakete seit 2026-12-19 entfallen), **Daten** (Sicherung, Neu anfangen).
- Erreichbar über ein Zahnrad oben rechts auf Heute und Rückblick. Die Tableiste hat weiter vier Einträge: **Heute · Kurs · Bibliothek · Rückblick**.

### 2.6 Sitzung und Übergänge
- Kopf der Sitzung zeigt den Abschnitt („Wiederholen“, „Neu“, „Zum Schluss“) leise neben dem Balken. Wechsel zwischen den Abschnitten mit demselben weichen Übergang wie bisher (150/220 ms, Bewegung reduzieren wird beachtet).
- Der Wechsel zwischen den Tabs behält den weichen Übergang. Der Kurs-Pfad blendet die aktuelle Lektion beim Öffnen ein, ohne Ruck.

## 3. Was bewusst gleich bleibt
Lernlogik (FSRS, Tempo aus Trefferquote, Wörter vor Grammatik), alle Inhalte, Sprechen über iOS-Diktat, Sicherung mit festem Namen. Der gespeicherte Fortschritt bleibt vollständig lesbar, es ändert sich nur die Darstellung. Kein Streak, keine Punkte.

## 4. Umsetzung nach Freigabe (in einem Zug)
1. Heute neu: Planung als eine Rangfolge-Funktion, Ablauftext aus baueSitzung ableiten.
2. Kurs-Seite und Pfad, Umzug von Niveau/Kapitel/Einstufung aus Bibliothek, Heute, Fortschritt.
3. Bibliothek gruppieren, Rückblick zusammenlegen, Einstellungen sortieren, Tableiste.
4. Playwright mit iPhone-Emulation: leerer Start, mitten in A1, Kapitel fertig, Niveau fertig, Reisedatum gesetzt; Sicherung aus der alten Version muss unverändert laden.
5. Bericht getrennt: am iPhone bestätigt (erst nach Daniels Test), nur Emulation, ungeprüft.

## 5. Offene Punkte für Daniel
- Einstellungen aus der Tableiste nehmen (Zahnrad) und dafür „Kurs“ als Tab? Empfehlung: ja.
- Nur ein „Außerdem“-Angebot auf Heute zugleich? Empfehlung: ja.
