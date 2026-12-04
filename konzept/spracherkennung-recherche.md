# Spracherkennung in Vokal: Recherche und Empfehlung

Stand: 2026-12-04 · Recherche plus Prüfstück (`pruefstueck/sprechen.html`), nichts in die App eingebaut.

## Ausgangslage
- Die App startet beim Sprechen zwei getrennte Dinge: eine eigene Aufnahme (MediaRecorder, zum Anhören) und einen optionalen Test mit der Safari-Spracherkennung (Web Speech API, `webkitSpeechRecognition`). Beide wollen das Mikrofon.
- Daniel: Die Erkennung versteht ihn nicht oder reagiert gar nicht, zwei Aufnahmen sind unverständlich, sich selbst anhören bringt ihm nichts. Es muss automatisch bewertet werden.

## 1. Safari-Spracherkennung (Web Speech API) im Home-Bildschirm-Modus
- **Apple selbst:** Ein WebKit-Entwickler schrieb im offiziellen Fehlerbericht: „SpeechRecognition API is not available in SafariViewController and web apps added to Home Screen for now.“ Der Bericht ist mit „LATER“ geschlossen, die letzte Nachfrage (März 2025) blieb unbeantwortet. Quelle: [WebKit Bug 225298](https://bugs.webkit.org/show_bug.cgi?id=225298)
- **Andere Entwickler, 2025/2026:** Genau Daniels Fehlerbild. Die Erkennung „startet“, liefert aber kein einziges Ereignis, weder Ergebnis noch Fehler. Lösungen dort: Wachhund nach 5 Sekunden und Hinweis „geht nur in Safari“. Quellen: [fitbod #469](https://github.com/tilluskc1/fitbod/issues/469), [ovis #2343](https://github.com/devswha/ovis/issues/2343) (`not-allowed` sogar im Safari-Tab, weil der Start nicht direkt aus einem Tipp kam), [times-tables #44](https://github.com/tanem/times-tables/issues/44) (widersprüchliche Berichte, teils läuft es auf neuen iOS-Versionen, teils hängt es nach Tonwiedergabe).
- **Bedingungen, wo es überhaupt läuft:** Siri bzw. Diktat eingeschaltet, Start direkt aus einem Tipp, nicht gleichzeitig mit einer anderen Aufnahme. Fehlercodes: `service-not-allowed` (Dienst in diesem Modus/ohne Siri nicht erlaubt), `not-allowed` (Mikrofon), `no-speech`, `audio-capture`, `network`, `aborted`. Quelle: [Übersicht technetexperts](https://www.technetexperts.com/ios-safari-speechrecognition-not-working/)
- **Spanische Tastatur:** Hilft der Web Speech API nicht. Die Sprache legt dort die App fest (`lang = "es-MX"`), nicht die Tastatur.
- **Fazit:** Für eine Home-Bildschirm-App unzuverlässig, und das liegt an iOS, nicht an Daniel. Nicht als Hauptweg geeignet.

## 2. iOS-Diktat über die Tastatur (hier zahlt sich die spanische Tastatur aus)
- **Apple:** „With Dictation on iPhone, you can dictate text anywhere you can type it.“ „Dictation is processed on your iPhone in many languages, and no internet connection is required.“ „When you use a keyboard for another language, you can use Dictation in that language as well.“ Quelle: [Apple Support: Dictate text on iPhone (iOS 27)](https://support.apple.com/guide/iphone/dictate-text-iph2c0651d2/ios)
- **Das heißt für Vokal:** Jedes Textfeld der App, auch im Home-Bildschirm-Modus, kann das Diktat nutzen. Steht die Tastatur auf Español, erkennt iOS Spanisch, auf dem Gerät, offline. Das ist genau das, was Daniel mit der spanischen Tastatur meinte.
- **Ablauf:** Tipp auf „Sprechen“ öffnet ein Feld mit Tastatur → Tipp auf das Mikrofon der Tastatur → Satz sprechen → die App vergleicht den Text sofort mit dem Zielsatz. **Eine einzige Aufnahme**, und die macht iOS.
- **Grenzen, ehrlich:**
  - Ein Tipp mehr (Mikrofon der Tastatur). Eine Web-App kann das Diktat nicht selbst starten.
  - Die Tastatur muss auf Español stehen. iOS merkt sich die zuletzt benutzte Tastatur meistens, aber nicht garantiert. Die App kann das nicht erzwingen, nur deutlich darauf hinweisen (Erkennung: kommen deutsche/englische Wörter heraus, Hinweis „Tastatur auf Español?“).
  - Das Diktat ist ein Spracherkenner mit Sprachmodell: Es „verbessert“ leicht zu echten Wörtern. Es merkt also deutlich, wenn Wörter fehlen, vertauscht oder unverständlich sind (z. B. *pero* statt *perro*), aber es ist keine Lautanalyse. Ein kleiner Akzent fällt nicht auf.
  - Theoretisch kann man auch tippen statt sprechen. Für einen Selbstlerner kein Problem.
- **Fazit:** Bester verfügbarer Weg. Kostet nichts, kein Konto, keine Zusatzdateien, offline, und die Ein-Datei-Regel bleibt unberührt.

## 3. Lokale Erkennung im Browser (Whisper, Vosk)
- **Whisper über transformers.js:** Whisper base (mehrsprachig, nötig für Spanisch) ist für WebAssembly etwa 100 MB groß, tiny etwa 40 MB. Auf einem Android-Handy dauerte ein Satz rund 12 Sekunden (WebAssembly), mit WebGPU 3 Sekunden, aber mit Unsinn als Ergebnis. Quellen: [OpenLinguo PR #131](https://github.com/R4z4kk/OpenLinguo/pull/131), [ferretry PR #745](https://github.com/kirinnee/ferretry/pull/745) (Speicherbedarf 600 bis 750 MB beim Erkennen).
- **iPhone-Probleme:** transformers.js v3 stürzte auf iOS wiederholt ab, Umgehung nur mit festgepinnten Versionen und einem Thread. Quelle: [transformers.js #1242](https://github.com/huggingface/transformers.js/issues/1242). Ein anderes Projekt brauchte viel Umbau, um nicht an der iOS-Grenze von 2 GB für die Webseite zu scheitern. Quelle: [musetric PR #1159](https://github.com/musetric/musetric/pull/1159)
- **Whisper und Anfänger:** Whisper ist darauf trainiert, sinnvollen Text zu liefern. Bei kurzen Sätzen „rät“ es gern zum richtigen Satz oder erfindet Text. Für eine Bewertung von Anfängern eher zu nachsichtig.
- **Vosk:** kleine spanische Modelle (rund 40 bis 50 MB), schnell, aber das Browser-Paket wird kaum noch gepflegt und die kleinen Modelle sind ungenauer. Quelle: [vosk-browser](https://github.com/ccoreilly/vosk-browser), [Vosk-Modelle](https://alphacephei.com/vosk/models)
- **Regel:** Beides bräuchte Modelldateien neben der HTML-Datei (einmal laden, dann offline im Cache). Das würde die Ein-Datei-Regel lockern und braucht Daniels Freigabe.
- **Fazit:** Heute auf dem iPhone zu schwer, zu langsam und zu absturzgefährdet. Nicht empfohlen. In einem Jahr neu prüfen.

## 4. Cloud-Dienste (nur zur Vollständigkeit)
- Es gibt Dienste mit echter Aussprache-Bewertung bis auf einzelne Laute (z. B. Microsoft Azure „Pronunciation Assessment“). Sie brauchen ein Konto, einen geheimen Schlüssel (geht in einem öffentlichen Repo nicht ohne eigenen Server), kosten pro Minute und schicken Daniels Stimme an einen fremden Server. Passt nicht zu „kein Konto, lokal“. Nicht empfohlen.

## 5. Wie bewertet wird (im Prüfstück umgesetzt)
- **Wort für Wort gegen den Zielsatz**, ausgerichtet wie ein Text-Vergleich, damit fehlende und zusätzliche Wörter an der richtigen Stelle landen.
- **Tolerant, wo das Diktat nichts dafür kann:** Groß/klein, Satzzeichen, ¿¡, Akzente, Ziffern (das Diktat schreibt „2“ statt „dos“, „1“ statt „un/una“).
- **Drei Zustände pro Wort**, farbig: erkannt · fast (ein Buchstabe anders, z. B. *perro* → „gehört: pero“) · nicht gehört. Dazu zusätzlich gehörte Wörter.
- **Rückmeldung in Worten, keine Punkte, keine Prozent, keine Note.** Beispiel: „„perro“ kam als „pero“ an. Hör dir das Wort noch einmal an und sprich es deutlicher.“ Immer mit dem ehrlichen Zusatz, dass sich Erkennung auch irren kann.
- Getestet (Playwright, iPhone-Emulation, Diktat durch Texteingabe ersetzt): „Tengo 2 hermanos“ → alles erkannt; „El pero está…“ → perro als „fast“; „necesito habitación para 3 noches“ → „una“ nicht gehört; englischer Satz → nichts erkannt, alle englischen Wörter als zusätzlich.

## Empfehlung
1. **Sprechen komplett auf das iOS-Diktat umstellen.** Ein Knopf „Sprechen“, ein Feld, automatische Wort-für-Wort-Rückmeldung. Die eigene Aufnahme mit Anhören und der Safari-Erkennungstest fallen weg. „Anhören“ (Original) und „Langsam“ bleiben.
2. **Beim ersten Mal kurz erklären** (mit Bild): Tastatur auf Español, dann Mikrofon antippen. In den Einstellungen ein Test „Versteht mich das iPhone?“.
3. **Wenn das Diktat aus ist** (Einstellungen › Allgemein › Tastatur › Diktierfunktion), sieht man kein Mikrofon. Dann Hinweis mit genau diesem Pfad, sonst Plan B laut mitsprechen.
4. **Ein-Datei-Regel bleibt.** Keine Modelldateien, kein Server.
5. **Vorher am echten iPhone prüfen:** Prüfstück im Home-Bildschirm-Modus öffnen und beide Wege vergleichen. Erst danach baut der Bau-Thread um.

### Vor- und Nachteile auf einen Blick
| Weg | Spanisch erkannt? | Home-Bildschirm | Offline | Zusatzdateien | Aufwand für Daniel |
|---|---|---|---|---|---|
| iOS-Diktat (empfohlen) | ja, über spanische Tastatur | ja | ja | nein | 1 Tipp mehr |
| Safari-Erkennung (bisher) | ja, wenn sie läuft | laut Apple nicht vorgesehen, hängt oft | teils | nein | gering, wenn es geht |
| Whisper lokal | ja, eher zu nachsichtig | möglich, Absturzgefahr | ja, nach 40 bis 100 MB Download | ja | lange Wartezeit pro Satz |
| Cloud | ja, mit Lautbewertung | ja | nein | nein | Konto, Kosten, Datenschutz |

## Feste Regel, die sich ändert
CLAUDE.md sagt bisher: „Spracherkennung nur als optionaler, ehrlicher Test ohne Note“ und „Original und eigene Aufnahme nacheinander“. Daniel hat am 2026-12-04 ausdrücklich verlangt, dass automatisch bewertet wird und das Selbst-Anhören nichts bringt. Neu: automatische Wort-für-Wort-Rückmeldung über das iOS-Diktat, weiterhin ohne Punkte oder Note.
