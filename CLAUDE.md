# Vokal – Projektgrundlage

Sprachlern-Web-App für Daniels iPhone, installiert über „Zum Home-Bildschirm“.
Jede Sprache ist ein eigener Kurs. Erster Kurs: lateinamerikanisches Standardspanisch (Start bei Null, Reisesituationen in ganz Lateinamerika).

## Feste Regeln
- Antworten und App-Texte auf Deutsch, ruhig, erklärend, ernsthaft.
- Kein Duolingo: keine Herzen, Streaks, Punkte, Ranglisten, kein Druck.
- Technik: eine einzige HTML-Datei (plus Service Worker und App-Symbol für Offline, von Daniel freigegeben 2026-12-04), Fortschritt lokal (localStorage/IndexedDB), kein Konto. Export/Import als Sicherung.
- Erst Lernlogik planen und freigeben lassen, dann bauen. Nichts doppelt vorschlagen.

## Entscheidungen (Stand 2026-12-04)
- Kein vorhandenes Material: alle Inhalte werden selbst erstellt.
- NUR Standardspanisch (lateinamerikanisch neutral). Keine Zusatzpakete mehr (Dialekte/Länderpakete am 2026-12-19 auf Daniels Wunsch komplett entfernt, auch Einstellung und Code). Reisebezug, Beispiele und Kulturtexte gelten für ganz Lateinamerika, nicht nur für ein Land. Keine Dialektwörter.
- Lernzeit, Ziel, Reisebezug usw. fragt die App beim ersten Start in einem ruhigen Onboarding ab
  (inkl. kurzer Einführung in Karteikarten und Sprechen). Alles später in den Einstellungen änderbar.
- Sprechen (neu 2026-12-04, Daniels Wunsch): über das iOS-Diktat der Tastatur (Español) in einem Textfeld, eine Eingabe, automatische Wort-für-Wort-Rückmeldung (erkannt/ähnlich/nicht gehört), ohne Punkte oder Note. Keine eigene Aufnahme, kein Selbst-Anhören, keine Web-Speech-Erkennung (in Home-Bildschirm-Apps unzuverlässig). Details: konzept/spracherkennung-recherche.md.
- Wiederholung per FSRS, Details in konzept/lernkonzept.md.
- Tägliche Erinnerung (2026-12-19): ein Knopf in den Einstellungen, Kalender-Abo (webcal) mit Uhrzeit-Auswahl. Kurzbefehle-Automation geprüft und verworfen: Automationen lassen sich nicht teilen oder aus einer Web-App anlegen.
- Daniel will, dass Claude sich selbst organisiert: Details selbst entscheiden und begründen, nur bei Berührung der festen Regeln fragen.
- Kein Wort und keine Form darf abgefragt werden, bevor sie gezeigt wurde (Regel 2026-12-19). Eine Erklärungstabelle allein zählt bei Wortschatz nicht als gezeigt. Vor jedem Bau `python3 werkzeuge/pruefe_reihenfolge.py` laufen lassen, es muss 0 Fundstellen melden. Die App schneidet Grammatik und Sprechen ab, solange Wörter der Lektion noch offen sind.
- Neue Ideenrunde 2026-12-21 (konzept/verbesserungen-2026-12-21.md): Daniel gibt alle acht Punkte frei („volles Paket“): Geschlecht farbig, betonte Silbe auf der Karte, Lernwort im Beispielsatz markiert, Zeitstrahl bei den Zeiten, Frage/Aussage an der Satzmelodie, Alltagstexte lesen, Wortfamilien, Durchsagen und Sprachnachrichten. Live erst nach seiner Freigabe.
- Ablage zusätzlich auf Daniels Mac unter ~/Downloads/Vokal.
- Hosting: GitHub Pages aus dem öffentlichen Repo danielweclawski-crypto/vokal (Entscheidung 2026-12-04), Pages erst beim Bau einschalten. Fortschritt bleibt lokal auf dem iPhone.

## Ordner
- konzept/   Lernlogik (lernkonzept.md), Onboarding-Ideen
- inhalte/<sprache>/   Kursinhalte als Daten (Vokabeln, Grammatik, Situationen)
- app/vokal.html   Quelltext der App (Kursdaten werden beim Bau eingesetzt)
- docs/   ausgelieferte App für GitHub Pages (python3 werkzeuge/baue_app.py)
- werkzeuge/   pruefe_inhalte.py, uebersicht.py, baue_app.py

## Werkzeuge
- Keine zusätzlichen Skills/Plugins nötig. Tests im Container mit Playwright (iPhone-Emulation).
- Später sinnvoll: ein Projekt-Skill „Kursinhalte erstellen“, sobald das Inhaltsformat feststeht.
