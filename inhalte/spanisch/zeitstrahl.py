"""Zeitstrahl in den Erklärungen der Zeiten (Idee 4, 2026-12-21).

Je Grammatikthema eine kleine Zeichnung: eine Zeitachse von links (früher) nach rechts (später), „jetzt“ bei x = 62.
Elemente (x-Werte 0–100, "ebene" 0 oder 1 = Beschriftung näher oder weiter über der Achse):
  punkt    x, text            ein abgeschlossenes Ereignis
  strecke  von, bis, text     etwas, das eine Weile dauert; "wellig": true = Hintergrund/Gewohnheit (imperfecto)
  bereich  von, bis, text     ein Zeitraum, der bis jetzt reicht (heute, diese Woche)
  pfeil    von, bis           Blickrichtung (ir a, Zukunft in der Vergangenheit)
  bezug    x, text            ein Bezugspunkt („damals“), gestrichelt
"unter" ist ein kurzer Satz unter der Zeichnung.
"""

JETZT = 62

ZEITSTRAHL = {
    "g08": {"elemente": [{"art": "strecke", "von": 12, "bis": 96, "text": "trabajo (immer wieder, gerade so)", "wellig": True, "ebene": 1},
                         {"art": "punkt", "x": 62, "text": "hablo"}],
            "unter": "Gegenwart: was jetzt ist und was regelmäßig so ist."},
    "g17": {"elemente": [{"art": "pfeil", "von": 62, "bis": 84}, {"art": "punkt", "x": 86, "text": "voy a comer"}],
            "unter": "ir a + Grundform: etwas, das bald kommt. Man schaut von jetzt nach vorn."},
    "g24": {"elemente": [{"art": "strecke", "von": 50, "bis": 74, "text": "estoy comiendo"}],
            "unter": "estar + -ando/-iendo: genau jetzt im Gange, es hat angefangen und ist noch nicht vorbei."},
    "g27": {"elemente": [{"art": "punkt", "x": 28, "text": "hablé"}],
            "unter": "Vergangenheit: ein Ereignis, das vorbei und abgeschlossen ist."},
    "a2g01": {"elemente": [{"art": "punkt", "x": 20, "text": "ayer: comí"}, {"art": "punkt", "x": 40, "text": "anoche: salí", "ebene": 1}],
              "unter": "Abgeschlossene Ereignisse, eins nach dem anderen."},
    "a2g11": {"elemente": [{"art": "punkt", "x": 88, "text": "hablaré"}],
              "unter": "Zukunft mit Endungen: etwas, das später sein wird."},
    "a2g13": {"elemente": [{"art": "bereich", "von": 36, "bis": 62, "text": "hoy, esta semana"}, {"art": "punkt", "x": 48, "text": "he comido", "ebene": 1}],
              "unter": "Perfekt: passiert in einem Zeitraum, der bis jetzt reicht (heute, diese Woche, schon einmal)."},
    "a2g20": {"elemente": [{"art": "punkt", "x": 55, "text": "acabo de llegar"}, {"art": "pfeil", "von": 56, "bis": 61}],
              "unter": "acabar de: gerade eben passiert, direkt vor jetzt."},
    "b1g01": {"elemente": [{"art": "strecke", "von": 8, "bis": 46, "text": "vivía, era", "wellig": True}],
              "unter": "imperfecto: wie es damals war, ohne Anfang und Ende."},
    "b1g02": {"elemente": [{"art": "strecke", "von": 8, "bis": 46, "text": "siempre comíamos …", "wellig": True}],
              "unter": "imperfecto für Gewohnheiten: was früher immer wieder so war."},
    "b1g03": {"elemente": [{"art": "strecke", "von": 8, "bis": 48, "text": "llovía (Hintergrund)", "wellig": True, "ebene": 1},
                           {"art": "punkt", "x": 30, "text": "llegué (Ereignis)"}],
              "unter": "Die Welle ist der Hintergrund (imperfecto), der Punkt das Ereignis, das darin passiert (indefinido)."},
    "b1g04": {"elemente": [{"art": "punkt", "x": 18, "text": "había salido"}, {"art": "bezug", "x": 40, "text": "llegué", "ebene": 1}],
              "unter": "Vorvergangenheit: noch früher als ein anderer Zeitpunkt in der Vergangenheit."},
    "b2g27": {"elemente": [{"art": "strecke", "von": 4, "bis": 50, "text": "era de noche", "wellig": True, "ebene": 1},
                           {"art": "punkt", "x": 14, "text": "había salido"}, {"art": "punkt", "x": 34, "text": "llegué"},
                           {"art": "punkt", "x": 86, "text": "volveré"}],
              "unter": "Erzählen: Hintergrund (Welle), Ereignisse (Punkte), was davor lag und was noch kommt."},
    "c2g12": {"elemente": [{"art": "bezug", "x": 18, "text": "damals"}, {"art": "pfeil", "von": 19, "bis": 44}, {"art": "punkt", "x": 46, "text": "sería presidente", "ebene": 1}],
              "unter": "Zukunft in der Vergangenheit: von damals aus nach vorn geschaut, heute schon vorbei."},
}
