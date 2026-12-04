# Vokal – Projektgrundlage

Sprachlern-Web-App für Daniels iPhone, installiert über „Zum Home-Bildschirm“.
Jede Sprache ist ein eigener Kurs. Erster Kurs: Spanisch (Start bei Null, Ziel Alltag/Reisen Dominikanische Republik).

## Feste Regeln
- Antworten und App-Texte auf Deutsch, ruhig, erklärend, ernsthaft.
- Kein Duolingo: keine Herzen, Streaks, Punkte, Ranglisten, kein Druck.
- Technik: eine einzige HTML-Datei, Fortschritt lokal (localStorage/IndexedDB), kein Konto. Export/Import als Sicherung.
- Erst Lernlogik planen und freigeben lassen, dann bauen. Nichts doppelt vorschlagen.

## Entscheidungen (Stand 2026-12-04)
- Kein vorhandenes Material: alle Inhalte werden selbst erstellt.
- Lernzeit, Ziel, Reisebezug usw. fragt die App beim ersten Start in einem ruhigen Onboarding ab
  (inkl. kurzer Einführung in Karteikarten und Sprechen). Alles später in den Einstellungen änderbar.
- Offen: Sprechen per Selbstbewertung (Aufnahme + Vergleich) oder automatische Erkennung testen.
- Hosting: GitHub Pages aus einem öffentlichen Repo „vokal“ (Entscheidung 2026-12-04). Fortschritt bleibt lokal auf dem iPhone.

## Ordner
- konzept/   Lernlogik, Datenmodell, Onboarding
- inhalte/<sprache>/   Kursinhalte als Daten (Vokabeln, Grammatik, Situationen)
- app/   die HTML-Datei

## Werkzeuge
- Keine zusätzlichen Skills/Plugins nötig. Tests im Container mit Playwright (iPhone-Emulation).
- Später sinnvoll: ein Projekt-Skill „Kursinhalte erstellen“, sobald das Inhaltsformat feststeht.
