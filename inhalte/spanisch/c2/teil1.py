# Niveau C2 des Spanischkurses. Fügt die Datendateien dieses Ordners zusammen
# und stellt die Konstanten bereit, die baue_kurs.py einliest (gleiches Format wie A1).
# Inhalte bearbeiten: c2_woerter_*.py, c2_grammatik_*.py, c2_kapitel_*.py, c2_extras.py
import sys, pathlib
_hier = pathlib.Path(__file__).resolve().parent
for _p in (str(_hier), str(_hier.parent)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from niveau_hilfen import fertigstellen
import c2_woerter_1_5, c2_woerter_6_10, c2_grammatik_1, c2_grammatik_2, c2_kapitel_1_5, c2_kapitel_6_10, c2_extras as _x

globals().update(fertigstellen(
    "c2",
    c2_woerter_1_5.WOERTER + c2_woerter_6_10.WOERTER,
    c2_grammatik_1.GRAMMATIK + c2_grammatik_2.GRAMMATIK,
    c2_kapitel_1_5.KAPITEL + c2_kapitel_6_10.KAPITEL,
    _x.AUSSPRACHE, _x.SPICKZETTEL, _x.MISCHRUNDEN, _x.BRUECKEN, _x.STOLPERFALLEN))
