"""Pork gyoza, with a damp stack and a hand-pleated seal."""

from operations.brush_skillet import brush_oil
from operations.dumpling_service import serve_dumplings
from operations.knead_mince import knead_pork
from operations.mince_scallion import mince_scallion
from operations.pleat import pinch_seam, wet_fold
from operations.potstickers import add_water, place_rounds, steam_check
from operations.wrappers import draw_wrapper, fill_pork
from recipes.step import Step

STEPS = {
    1: Step(mince_scallion, (
        (1, 'Scallion ring*'), (24, 'Blade'), (46, 'Edge'), (105, 'Scallion ring*'),
    )),
    2: Step(knead_pork, (
        (1, 'Mustard*'), (5, 'Soy sauce*'), (20, 'Turner blade'),
        (48, 'Scallion ring*'), (105, 'Ground pork'),
    )),
    3: Step(draw_wrapper, (
        (1, 'Wrapper stack*'), (41, 'Tea towel'), (78, 'Single wrapper'), (105, 'Single wrapper'),
    ), half_frames=True),
    4: Step(fill_pork, (
        (1, 'Cut round'), (17, 'Pork filling'), (43, 'Sample cup'), (105, 'Pork filling'),
    ), half_frames=True),
    5: Step(wet_fold, (
        (1, 'Sealing water'), (31, 'Brush handle'), (52, 'Folding wrapper'),
        (78, 'Pork filling'), (105, 'Folding wrapper'),
    ), half_frames=True),
    6: Step(pinch_seam, (
        (1, 'Gathered edge'), (28, 'Gathered edge'), (65, 'Gathered edge'),
        (105, 'Pleated dumpling*'),
    )),
    7: Step(brush_oil, (
        (1, 'Vegetable oil'), (19, 'Brush handle'), (52, 'Heat indicator'),
        (76, 'Brush ferrule'), (105, 'Hot oil'),
    ), half_frames=True),
    8: Step(place_rounds, (
        (1, 'Pleated dumpling*'), (11, 'Pleated dumpling'), (43, 'Pleated dumpling.004'),
        (105, 'Pleated dumpling*'),
    ), half_frames=True),
    9: Step(add_water, (
        (1, 'Pleated dumpling*'), (27, 'Water jet'), (44, 'Water jet'),
        (84, 'Lid collar'), (105, 'Enamel knob'),
    ), half_frames=True),
    10: Step(steam_check, (
        (1, 'Glass dome'), (42, 'Probe needle'), (54, 'Thermometer face'),
        (76, 'Water jet'), (105, 'Enamel knob'),
    ), half_frames=True),
    11: Step(serve_dumplings, (
        (1, 'Enamel knob'), (27, 'Pleated dumpling'), (47, 'Pleated dumpling.008'),
        (85, 'Honey soy dip'), (105, 'Pleated dumpling*'),
    ), half_frames=True),
}
