# Design und Übergänge, Runde 2 (Vorschlag 2026-12-15)

Ziel: Bildschirmwechsel ohne „Doppelbild“, Dinge, die gleich bleiben, bleiben stehen. Ruhigeres Bild mit einer Hauptsache pro Bildschirm.
Gebaut als Prototyp auf Branch claude/project-thread-k4u64f, noch nicht veröffentlicht.

## Übergänge
- Bisher: alter und neuer Bildschirm blenden gleichzeitig ineinander; etwa 60 bis 150 ms lang liegen zwei Texte übereinander.
- Neu: View Transitions (iOS/Safari ab 18). Erst blendet der alte Inhalt aus (120 ms), dann kommt der neue (240 bis 320 ms). Kein Doppelbild.
- Was gleich bleibt, bleibt stehen: Sitzungskopf mit Fortschrittsbalken, Tab-Leiste.
- Beim Aufdecken und Prüfen bleibt die Karte stehen und gleitet in ihre neue Größe; nur der Inhalt wechselt.
- Richtung je Art: Tab = nur Überblenden. Lektion beginnen = neuer Inhalt steigt leicht von unten, Tab-Leiste gleitet weg. Nächster Schritt = kommt leicht von rechts. Unterseite in der Bibliothek = rechts hinein, zurück = links.
- Bewertungsknöpfe erscheinen leicht gestaffelt nach der Karte.
- Eine Kurve, drei Dauern (160/240/320 ms) für die ganze App.
- „Bewegung reduzieren“: nur Überblenden, keine Bewegung (Apple-Empfehlung). Bisher war dann alles hart.
- Ältere iOS ohne View Transitions: alter Inhalt blendet zuerst aus, dann der neue (statt gleichzeitig).
- Technik: Der neue Inhalt steht sofort (unsichtbar) im DOM, damit das Eingabefeld im selben Tipp fokussiert wird und iOS die Tastatur öffnet.

## Design
- Heute: nur die Lektionskarte ist eine erhabene Karte; „Danach“ und andere Nebenkarten flach mit feiner Linie.
- Lektionsdaten als ruhige Textzeile („etwa 6 Min. · Dialog · Neue Wörter“) statt drei Pillen.
- Hinweise ohne orangen Signalbalken, als leise Notiz.
- Sitzungskopf schmaler: kleiner Schließen-Knopf ohne Schatten, Balken 5 px, einfarbig.
- Dialog: Hören und Langsam als zwei kleine runde Symbole rechts neben dem Satz statt einer Knopfzeile unter jedem Satz. Spart etwa ein Drittel Höhe.
- Rückmeldung („Richtig.“ / „Fast richtig.“) und Lösungskarte bilden eine Einheit statt zwei Kästen.
- Bewertungsknöpfe flach mit feiner Linie, Vorschlag ruhig umrandet.

## Bilder
Projektordner vokal/design-2/: design-heute/dialog/rueck.png (vorher/nachher), uebergang-tab/start/weiter/aufdecken.png (Bildstreifen 0 bis 400 ms, vorher/nachher), vorschau-vokal.html (Prototyp zum Durchklicken im Safari am Mac).
