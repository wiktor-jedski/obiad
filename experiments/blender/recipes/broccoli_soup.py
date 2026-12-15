"""Broccoli cream soup with reserved florets and finely cut chives."""

from operations.broccoli_pot import add, boil, cover, stock
from operations.broccoli_prep import divide, wash
from operations.broccoli_puree import blend, season
from operations.broccoli_service import garnish, reserve, serve
from operations.broccoli_stalks import chop, peel
from recipes.preparations import DICE_ONION, PEEL_ONION
from recipes.step import Step

STEPS = {
    1: Step(wash, (
        (1, 'Broccoli floret*'), (31, 'Running water'), (63, 'Running water'), (105, 'Broccoli trunk'),
    )),
    2: Step(divide, (
        (14, 'Blade'), (32, 'Broccoli trunk'), (57, 'Blade'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    3: Step(peel, (
        (1, 'Vegetable peel*'), (37, 'Peeler blade'), (84, 'Peeler grip'), (105, 'Peeled broccoli stalk'),
    ), half_frames=True),
    4: Step(chop, (
        (1, 'Broccoli morsel*'), (18, 'Blade'), (50, 'Edge'), (105, 'Broccoli morsel*'),
    ), half_frames=True),
    5: PEEL_ONION,
    6: DICE_ONION,
    7: Step(add, (
        (1, 'Onion flesh*'), (24, 'Broccoli morsel*'), (62, 'Broccoli floret*'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    8: Step(stock, (
        (1, 'Jug wall'), (33, 'Broth stream'), (67, 'Broth stream'), (105, 'Broccoli floret*'),
    ), half_frames=True),
    9: Step(boil, (
        (12, 'Heat indicator'), (62, 'Heating element'), (79, 'Stock bubble*'), (94, 'Rising steam*'),
    )),
    10: Step(cover, (
        (8, 'Stock bubble*'), (45, 'Heat indicator'), (68, 'Enamel knob'), (105, 'Lid collar'),
    ), half_frames=True),
    11: Step(reserve, (
        (1, 'Enamel knob'), (27, 'Gripping pad*'), (38, 'Broccoli floret.002'), (88, 'Broccoli floret.003'),
    ), half_frames=True),
    12: Step(blend, (
        (1, 'Heat indicator'), (32, 'Blender bell'), (51, 'Drive shaft'), (73, 'Puree wake*'),
        (105, 'Vegetable soup'),
    ), half_frames=True),
    13: Step(season, (
        (27, 'Salt jar'), (35, 'Salt crystal*'), (73, 'Pepper jar'), (82, 'Peppercorn*'),
    )),
    14: Step(serve, (
        (1, 'Sauce cup'), (8, 'Sauce ladle stem'), (19, 'Sauce cup'), (35, 'Broccoli stream'),
        (60, 'Sauce ladle stem'), (87, 'Broccoli stream.001'), (91, 'Sauce ladle grip'),
        (105, 'Served purée*'),
    ), half_frames=True),
    15: Step(garnish, (
        (11, 'Gripping pad*'), (25, 'Broccoli floret'), (58, 'Broccoli floret.001'),
        (79, 'Maple paddle'), (105, 'Chive*'),
    ), half_frames=True),
}
