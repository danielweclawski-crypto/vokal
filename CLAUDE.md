# Vokal – Projektgrundlage

Sprachlern-Web-App für Daniels iPhone, installiert über „Zum Home-Bildschirm“.
Jede Sprache ist ein eigener Kurs. Erster Kurs: lateinamerikanisches Standardspanisch (Start bei Null, Reisesituationen Dominikanische Republik).

## Feste Regeln
- Antworten und App-Texte auf Deutsch, ruhig, erklärend, ernsthaft.
- Kein Duolingo: keine Herzen, Streaks, Punkte, Ranglisten, kein Druck.
- Technik: eine einzige HTML-Datei (plus Service Worker und App-Symbol für Offline, von Daniel freigegeben 2026-12-04), Fortschritt lokal (localStorage/IndexedDB), kein Konto. Export/Import als Sicherung.
- Erst Lernlogik planen und freigeben lassen, dann bauen. Nichts doppelt vorschlagen.

## Entscheidungen (Stand 2026-12-04)
- Kein vorhandenes Material: alle Inhalte werden selbst erstellt.
- NUR Standardspanisch (lateinamerikanisch neutral). Dialekte (Dominikanisch, später z. B. Mexikanisch) nur als optionale Zusatzpakete in inhalte/<sprache>/dialekt_*.py, standardmäßig aus. Keine Dialektwörter im Basiskurs.
- Lernzeit, Ziel, Reisebezug usw. fragt die App beim ersten Start in einem ruhigen Onboarding ab
  (inkl. kurzer Einführung in Karteikarten und Sprechen). Alles später in den Einstellungen änderbar.
- Sprechen (neu 2026-12-04, Daniels Vorgabe): automatische Wort-für-Wort-Rückmeldung über das iOS-Diktat (Tastatur auf Español), ohne Punkte oder Note. Keine eigene Aufnahme zum Selbst-Anhören, keine Selbstbewertung. Safari-Spracherkennung läuft im Home-Bildschirm-Modus nicht zuverlässig. Details: konzept/spracherkennung-recherche.md, Prüfstück pruefstueck/sprechen.html.
- Wiederholung per FSRS, Details in konzept/lernkonzept.md.
- Daniel will, dass Claude sich selbst organisiert: Details selbst entscheiden und begründen, nur bei Berührung der festen Regeln fragen.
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
