# Niveau B1 des Spanischkurses. Fügt die Datendateien dieses Ordners zusammen
# und stellt die Konstanten bereit, die baue_kurs.py einliest (gleiches Format wie A1).
# Inhalte bearbeiten: b1_woerter_*.py, b1_grammatik_*.py, b1_kapitel_*.py, b1_extras.py
import sys, pathlib
_hier = pathlib.Path(__file__).resolve().parent
for _p in (str(_hier), str(_hier.parent)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from niveau_hilfen import fertigstellen
import b1_woerter_1_5, b1_woerter_6_10, b1_grammatik_1, b1_grammatik_2, b1_kapitel_1_5, b1_kapitel_6_10, b1_extras as _x

globals().update(fertigstellen(
    "b1",
    b1_woerter_1_5.WOERTER + b1_woerter_6_10.WOERTER,
    b1_grammatik_1.GRAMMATIK + b1_grammatik_2.GRAMMATIK,
    b1_kapitel_1_5.KAPITEL + b1_kapitel_6_10.KAPITEL,
    _x.AUSSPRACHE, _x.SPICKZETTEL, _x.MISCHRUNDEN, _x.BRUECKEN, _x.STOLPERFALLEN))
