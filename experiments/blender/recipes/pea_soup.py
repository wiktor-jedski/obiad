"""Cooking, checking and serving Dutch split pea soup."""

from operations.pea_stock import boil_stock, simmer_covered, skim
from operations.poach import test_chop
from operations.soup_meat import return_meats, serve_hot
from operations.vegetable_soup import (
    add_links,
    add_vegetables,
    blend,
    remove_meats,
    season_puree,
    uncovered,
)
from recipes.step import Step

STEPS = {
    1: Step(boil_stock, (
        (1, 'Stock cube'), (1, 'Loin'), (1, 'Belly pork*'), (35, 'Split pea*'), (85, 'Stock bubble*'),
    )),
    2: Step(simmer_covered, (
        (1, 'Heat indicator'), (32, 'Beech handle'), (52, 'Heat indicator'), (105, 'Enamel knob'),
    ), half_frames=True),
    3: Step(skim, (
        (1, 'Lid collar'), (34, 'Froth*'), (58, 'Sample cup'), (105, 'Froth*'),
    ), half_frames=True),
    8: Step(test_chop, (
        (24, 'Thermometer face'), (24, 'Probe needle'), (72, 'Paddle*'), (105, 'Loin'),
    ), half_frames=True),
    11: Step(add_vegetables, (
        (1, 'Allium*'), (31, 'Root*'), (42, 'Celeriac cube*'), (105, 'Celery rib*'),
    ), half_frames=True),
    12: Step(uncovered, (
        (13, 'Stock bubble*'), (43, 'Heat indicator'), (65, 'Water jet'), (105, 'Rising steam*'),
    )),
    13: Step(add_links, (
        (17, 'Sausage casing'), (44, 'Paddle*'), (79, 'Thermometer face'), (105, 'Sausage casing*'),
    ), half_frames=True),
    14: Step(remove_meats, (
        (13, 'Sausage casing*'), (54, 'Paddle*'), (91, 'Belly pork*'), (105, 'Sausage casing*'),
    ), half_frames=True),
    16: Step(blend, (
        (1, 'Blender bell'), (49, 'Drive shaft'), (63, 'Puree wake*'), (105, 'Pea soup'),
    ), half_frames=True),
    17: Step(season_puree, (
        (28, 'Salt jar'), (28, 'Salt crystal*'), (79, 'Pepper jar'), (79, 'Peppercorn*'),
    )),
    18: Step(return_meats, (
        (1, 'Loin slice*'), (32, 'Belly slice*'), (49, 'Smoked coin*'), (87, 'Beech handle'),
    ), half_frames=True),
    19: Step(serve_hot, (
        (1, 'Ladle cup'), (69, 'Soup stream'), (105, 'Smoked coin*'), (105, 'Celery leaf*'),
    ), half_frames=True),
}
