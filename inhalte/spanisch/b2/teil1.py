# Niveau B2 des Spanischkurses. Fügt die Datendateien dieses Ordners zusammen
# und stellt die Konstanten bereit, die baue_kurs.py einliest (gleiches Format wie A1).
# Inhalte bearbeiten: b2_woerter_*.py, b2_grammatik_*.py, b2_kapitel_*.py, b2_extras.py
import sys, pathlib
_hier = pathlib.Path(__file__).resolve().parent
for _p in (str(_hier), str(_hier.parent)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from niveau_hilfen import fertigstellen
import b2_woerter_1_5, b2_woerter_6_10, b2_grammatik_1, b2_grammatik_2, b2_kapitel_1_5, b2_kapitel_6_10, b2_extras as _x

globals().update(fertigstellen(
    "b2",
    b2_woerter_1_5.WOERTER + b2_woerter_6_10.WOERTER,
    b2_grammatik_1.GRAMMATIK + b2_grammatik_2.GRAMMATIK,
    b2_kapitel_1_5.KAPITEL + b2_kapitel_6_10.KAPITEL,
    _x.AUSSPRACHE, _x.SPICKZETTEL, _x.MISCHRUNDEN, _x.BRUECKEN, _x.STOLPERFALLEN))
