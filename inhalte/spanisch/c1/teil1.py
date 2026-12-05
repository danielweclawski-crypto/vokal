# Niveau C1 des Spanischkurses. Fügt die Datendateien dieses Ordners zusammen
# und stellt die Konstanten bereit, die baue_kurs.py einliest (gleiches Format wie A1).
# Inhalte bearbeiten: c1_woerter_*.py, c1_grammatik_*.py, c1_kapitel_*.py, c1_extras.py
import sys, pathlib
_hier = pathlib.Path(__file__).resolve().parent
for _p in (str(_hier), str(_hier.parent)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from niveau_hilfen import fertigstellen
import c1_woerter_1_5, c1_woerter_6_10, c1_grammatik_1, c1_grammatik_2, c1_kapitel_1_5, c1_kapitel_6_10, c1_extras as _x

globals().update(fertigstellen(
    "c1",
    c1_woerter_1_5.WOERTER + c1_woerter_6_10.WOERTER,
    c1_grammatik_1.GRAMMATIK + c1_grammatik_2.GRAMMATIK,
    c1_kapitel_1_5.KAPITEL + c1_kapitel_6_10.KAPITEL,
    _x.AUSSPRACHE, _x.SPICKZETTEL, _x.MISCHRUNDEN, _x.BRUECKEN, _x.STOLPERFALLEN))
