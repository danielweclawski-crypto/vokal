# Vokal – neue Ideen (2026-12-21)

Nur Vorschläge, nichts gebaut. Abgeglichen mit lernkonzept.md (1–54), recherche-ideen.md, ausbau-bewertung.md, smarte-anpassung.md, aufbau-klarer.md, design-uebergaenge.md, belohnung-konzept.md, verbesserungen-2026-12-19.md (1–14), pruefung/fehlerbericht-2026-12-19.md und app/vokal.html (main 8bc563a). Keine neuen Schalter, keine Spielmechanik, nichts nur für ein Land.

Empfehlung: 6 Alltagstexte lesen, 2 Betonung auf der Karte, 8 Durchsagen und Sprachnachrichten.

## Optik
1. **Geschlecht leise sichtbar.** Feiner Strich oder Punkt in zwei ruhigen Tönen bei el- und la-Wörtern, auf Karten, in Listen und in der Lösung. Farbe als zweiter Gedächtnisweg für den Artikel, eine der häufigsten Fehlerarten (Muster-Runde „Artikel“). Aufwand gering.
2. **Betonte Silbe auf der Karte.** Wort mit Silbenpunkten, betonte Silbe kräftiger: ha·**blo**, me·**sa**. Bei Wörtern ohne Akzentstrich ist die Betonung sonst unsichtbar. Die Silbentrennung steckt schon in der App (silben(), bisher nur fürs Langsam-Vorlesen). Aufwand gering.
3. **Lernwort im Beispielsatz hervorheben.** Auf Karte und Rückseite ist das Wort im Beispielsatz kräftig gesetzt, auch gebeugt (vorab per Werkzeug markiert). Das Auge findet das Wort im Zusammenhang sofort. Aufwand gering.
4. **Zeitstrahl in den Zeiten-Erklärungen.** Kleine gezeichnete Linie mit Punkten/Strecken (inline SVG) für Perfekt, Indefinido, Imperfecto, ir a, Futur. Zeiten sind abstrakt, ein Bild sagt in einer Sekunde, was ein Absatz erklärt. Aufwand gering bis mittel.

## Lernfunktionen
5. **Frage oder Aussage? Satzmelodie hören.** „Tienes agua.“ und „¿Tienes agua?“ unterscheiden sich nur in der Melodie. Kurze Hörkarte: hören, entscheiden, danach beide nacheinander. Risiko: Melodie der iOS-Stimme erst am iPhone prüfen.
6. **Alltagstexte lesen.** Speisekarte, Busfahrplan, Schild, Kassenbon, Chatnachricht als gestaltete Karte, dazu ein bis zwei Fragen („Was kostet das Frühstück?“, „Wann fährt der letzte Bus?“). Übt das Lesen echter Formate, anders als Geschichten (Fließtext). Nur bekannte Wörter (pruefe_reihenfolge.py). Aufwand mittel (Inhalte).
7. **Wortfamilien.** Beim Aufdecken leise „Verwandt: el trabajo, el trabajador“, nur mit schon gezeigten Wörtern; beim Einführen eines neuen Familienmitglieds „Du kennst schon: trabajar“. Erschließen statt pauken. Aufwand mittel (Zuordnung per Werkzeug).
8. **Durchsagen und Sprachnachrichten.** Hören wie unterwegs: Durchsage am Flughafen oder Busbahnhof, Sprachnachricht der Unterkunft. Kein Abschreiben, sondern die eine Information herausziehen (Gate, Uhrzeit, Treffpunkt) aus Auswahl oder getippt. Unterscheidet sich vom bisherigen Hören (einzelne Sätze verstehen bzw. abschreiben) durch längere Texte und gezieltes Heraushören. Aufwand mittel (Inhalte), Technik vorhanden.
