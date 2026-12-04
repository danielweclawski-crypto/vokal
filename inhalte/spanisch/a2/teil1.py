# Niveau A2 des Spanischkurses. Fügt die Datendateien dieses Ordners zusammen
# und stellt die Konstanten bereit, die baue_kurs.py einliest (gleiches Format wie A1).
# Inhalte bearbeiten: a2_woerter_*.py, a2_grammatik_*.py, a2_kapitel_*.py, a2_extras.py
import sys, pathlib
_hier = pathlib.Path(__file__).resolve().parent
for _p in (str(_hier), str(_hier.parent)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from niveau_hilfen import fertigstellen
import a2_woerter_1_5, a2_woerter_6_10, a2_grammatik_1, a2_grammatik_2, a2_kapitel_1_5, a2_kapitel_6_10, a2_extras as _x

globals().update(fertigstellen(
    "a2",
    a2_woerter_1_5.WOERTER + a2_woerter_6_10.WOERTER,
    a2_grammatik_1.GRAMMATIK + a2_grammatik_2.GRAMMATIK,
    a2_kapitel_1_5.KAPITEL + a2_kapitel_6_10.KAPITEL,
    _x.AUSSPRACHE, _x.SPICKZETTEL, _x.MISCHRUNDEN, _x.BRUECKEN, _x.STOLPERFALLEN))
