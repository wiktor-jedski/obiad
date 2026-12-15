"""Basic risotto: sweat and toast gently, then add broth in small measures."""

from functools import partial

from operations.butter_onion import sweat
from operations.grain_pan import add_rice, season_risotto, toast
from operations.mount_butter import adjust, enrich
from operations.rice_texture import consistency, rest, sample
from operations.rice_wine import wine
from operations.serve_rice import serve
from operations.stock_ladle import bring_to_simmer
from operations.stock_rice import add_stock
from recipes.preparations import DICE_ONION
from recipes.step import Step

STEPS = {
    1: DICE_ONION,
    2: Step(bring_to_simmer, (
        (1, 'Hot stock'), (46, 'Heat indicator'), (89, 'Bubble*'), (105, 'Rising steam*'),
    )),
    3: Step(sweat, (
        (1, 'Butter pat'), (21, 'Melted butter'), (39, 'Onion flesh*'),
        (78, 'Beech paddle'), (105, 'Onion flesh*'),
    ), half_frames=True),
    4: Step(add_rice, (
        (1, 'Dry rice*'), (24, 'Dry rice*'), (35, 'Scoop floor'),
        (76, 'Beech handle'), (105, 'Long grains'),
    ), half_frames=True),
    5: Step(partial(toast, risotto=True), (
        (1, 'Long grains'), (42, 'Beech paddle'), (73, 'Beech handle'), (105, 'Long grains'),
    )),
    6: Step(season_risotto, (
        (26, 'Salt jar'), (34, 'Salt crystal*'), (68, 'Pepper jar'), (105, 'Peppercorn*'),
    ), half_frames=True),
    7: Step(wine, (
        (1, 'Wine glass'), (31, 'White wine stream'), (61, 'White wine stream'), (105, 'Wine in pan'),
    ), half_frames=True),
    8: Step(partial(wine, reduce=True), (
        (1, 'Wine in pan'), (32, 'Beech handle'), (64, 'Beech paddle'), (105, 'Long grains'),
    )),
    9: Step(add_stock, (
        (1, 'Hot stock'), (18, 'Carried stock'), (31, 'Broth stream'),
        (80, 'Broth stream.001'), (105, 'Long grains'),
    ), half_frames=True),
    10: Step(sample, (
        (1, 'Sample cup'), (28, 'Teal grip'), (61, 'Tasting grains'), (105, 'Tasting grains'),
    ), half_frames=True),
    11: Step(consistency, (
        (13, 'Turner blade'), (31, 'Broth stream'), (42, 'Loosening stock'),
        (71, 'Turner blade'), (105, 'Long grains'),
    ), half_frames=True),
    12: Step(rest, (
        (1, 'Heating element'), (29, 'Pot wall'), (55, 'Cork mat'), (105, 'Rising steam*'),
    ), half_frames=True),
    13: Step(enrich, (
        (1, 'Butter pat*'), (29, 'Beech handle'), (48, 'Butter pat*'),
        (84, 'Sample cup'), (105, 'Tasting grains'),
    ), half_frames=True),
    14: Step(adjust, (
        (26, 'Salt jar'), (34, 'Salt crystal*'), (68, 'Pepper jar'), (105, 'Peppercorn*'),
    ), half_frames=True),
    15: Step(serve, (
        (1, 'Sauce cup'), (9, 'Sauce cup'), (11, 'Sauce lip'),
        (34, 'Carried risotto'), (62, 'Creamy rice stream'),
        (81, 'Served grains'), (105, 'Long grains.001'),
    ), half_frames=True),
}
