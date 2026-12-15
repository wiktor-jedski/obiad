"""Paella de marisco: shellfish stock, sofrito and an uncovered pan of rice."""

from functools import partial

from operations.chill_seafood import dice_and_chill
from operations.clean_mussels import clean_mussels
from operations.finish_paella import check_rice, finish_rice, rest_and_serve
from operations.grate_tomato import grate_tomato
from operations.heat_paellera import heat_oil
from operations.knife_prep import mince
from operations.quarter_onions import quarter_onions
from operations.saffron_stock import stock_and_saffron, taste_stock
from operations.sear_shellfish import open_mussels, sear_lobsters
from operations.shellfish_stock import make_stock, reduce_stock, strain_stock
from operations.sofrito import saute
from recipes.step import Step

STEPS = {
    1: Step(quarter_onions, (
        (7, 'Onion skin*'), (29, 'Peeled garlic*'), (42, 'Blade'), (83, 'Edge'),
        (105, 'Quartered onion*'),
    ), half_frames=True),
    2: Step(make_stock, (
        (4, 'Crab shell'), (28, 'Shrimp carapace*'), (64, 'Quartered onion*'),
        (91, 'Peeled garlic*'), (105, 'Seafood stock'),
    ), half_frames=True),
    3: Step(reduce_stock, (
        (8, 'Crab shell'), (19, 'Ladle cup'), (39, 'Ladle cup'), (48, 'Stock bubble*'),
        (73, 'Ladle cup'), (105, 'Seafood stock'),
    ), half_frames=True),
    4: Step(strain_stock, (
        (18, 'Quartered onion*'), (40, 'Wire mesh'), (68, 'Stock stream'),
        (80, 'Filtered stock'), (105, 'Strained broth'),
    ), half_frames=True),
    5: Step(grate_tomato, (
        (4, 'Blade'), (18, 'Tomato skin*'), (32, 'Coarse teeth'), (105, 'Fresh tomato pulp'),
    ), half_frames=True),
    6: Step(partial(mince, garlic_only=True), (
        (1, 'Garlic flesh*'), (34, 'Blade'), (67, 'Edge'), (105, 'Garlic flesh*'),
    ), half_frames=True),
    7: Step(dice_and_chill, (
        (12, 'Blade'), (32, 'Squid mantle*'), (55, 'Edge'), (79, 'Peeled prawn*'),
        (105, 'Blending vessel*'),
    ), half_frames=True),
    8: Step(clean_mussels, (
        (16, 'Running water'), (31, 'Beech block'), (53, 'Beard thread*'),
        (81, 'Sample cup'), (105, 'Mussel valve*'),
    ), half_frames=True),
    9: Step(heat_oil, (
        (1, 'Shallow steel pan'), (32, 'Oil stream'), (53, 'Oil stream'),
        (73, 'Dial'), (105, 'Olive oil'),
    )),
    10: Step(open_mussels, (
        (14, 'Mussel valve*'), (36, 'Glass dome'), (67, 'Mussel meat*'),
        (88, 'Mussel valve*'), (105, 'Clean shell plate porcelain'),
    ), half_frames=True),
    11: Step(sear_lobsters, (
        (19, 'Salt jar'), (32, 'Lobster tail*'), (51, 'Shrimp carapace*'),
        (86, 'Shell claw*'), (105, 'Lobster tail*'),
    ), half_frames=True),
    12: Step(partial(saute, step=12), (
        (4, 'Squid mantle*'), (31, 'Maple'), (69, 'Turner blade'), (105, 'Squid mantle*'),
    ), half_frames=True),
    13: Step(partial(saute, step=13), (
        (7, 'Peeled prawn*'), (32, 'Maple'), (66, 'Turner blade'), (105, 'Peeled prawn*'),
    ), half_frames=True),
    14: Step(partial(saute, step=14), (
        (7, 'Minced garlic*'), (30, 'Maple'), (71, 'Turner blade'), (105, 'Minced garlic*'),
    ), half_frames=True),
    15: Step(partial(saute, step=15), (
        (12, 'Grated tomato'), (32, 'Tomato stream'), (75, 'Turner blade'), (105, 'Sofrito'),
    ), half_frames=True),
    16: Step(partial(saute, step=16), (
        (12, 'Dry rice*'), (34, 'Scoop floor'), (71, 'Turner blade'), (105, 'Long grains'),
    ), half_frames=True),
    17: Step(partial(saute, step=17), (
        (21, 'Paprika'), (34, 'Ground spice*'), (67, 'Turner blade'), (105, 'Long grains'),
    ), half_frames=True),
    18: Step(stock_and_saffron, (
        (10, 'Strained stock'), (31, 'Strained stock stream'), (53, 'Saffron filament*'),
        (71, 'Turner blade'), (105, 'Saffron stock'),
    ), half_frames=True),
    19: Step(taste_stock, (
        (15, 'Sample cup'), (42, 'Tasting sample'), (68, 'Salt jar'), (74, 'Salt crystal*'),
    ), half_frames=True),
    20: Step(check_rice, (
        (14, 'Lobster tail*'), (37, 'Mussel valve*'), (42, 'Heat indicator'),
        (69, 'Carried grains'), (99, 'Carried grains.001'),
    ), half_frames=True),
    21: Step(finish_rice, (
        (7, 'Lobster tail*'), (46, 'Long grains'), (84, 'Sample cup'),
        (90, 'Carried grains'), (105, 'Peeled prawn*'),
    ), half_frames=True),
    22: Step(rest_and_serve, (
        (21, 'Cork mat'), (58, 'Tea towel'), (78, 'Mussel valve*'),
        (94, 'Spoon bowl'), (105, 'Spoonful of paella'),
    ), half_frames=True),
}
