"""Skin-on roasted Hokkaido with garlic, onion and a whole slab of feta."""

from operations.baked_feta import bake_feta, drizzle_feta, place_feta, season_feta
from operations.finish_roast import fold_feta, serve_hot
from operations.fork_folding import split_feta
from operations.roast_vegetables import place_vegetables, season_vegetables, toss
from operations.roasting_cuts import onion_wedges, split_cloves
from operations.squash_prep import (
    cube_squash,
    halve_squash,
    scoop_seeds,
    trim_squash,
    wash_squash,
)
from recipes.preparations import PREHEAT_OVEN, peel_onions_and_garlic
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: Step(wash_squash, (
        (1, 'Hokkaido rind*'), (27, 'Running water'), (58, 'Running water'), (105, 'Cork stem'),
    )),
    3: Step(trim_squash, (
        (1, 'Cork stem'), (17, 'Blade'), (44, 'Edge'), (88, 'Blade'), (105, 'Skin shaving'),
    ), half_frames=True),
    4: Step(halve_squash, (
        (1, 'Hokkaido rind*'), (23, 'Blade'), (69, 'Pumpkin seed*'), (105, 'Hokkaido rind*'),
    )),
    5: Step(scoop_seeds, (
        (1, 'Pumpkin seed*'), (24, 'Spoon bowl'), (45, 'Spoon handle'), (81, 'Pumpkin seed*'),
        (105, 'Hokkaido rind*'),
    ), half_frames=True),
    6: Step(cube_squash, (
        (1, 'Skin-on pumpkin*'), (30, 'Blade'), (62, 'Edge'), (105, 'Skin-on pumpkin*'),
    ), half_frames=True),
    7: peel_onions_and_garlic(bulbs=1, cloves=3),
    8: Step(onion_wedges, (
        (12, 'Blade'), (43, 'Edge'), (81, 'Walnut handle'), (105, 'Onion segment*'),
    ), half_frames=True),
    9: Step(split_cloves, (
        (1, 'Peeled garlic*'), (22, 'Edge'), (52, 'Blade'), (105, 'Peeled garlic*'),
    ), half_frames=True),
    10: Step(place_vegetables, (
        (19, 'Skin-on pumpkin*'), (52, 'Skin-on pumpkin*'), (72, 'Onion segment*'),
        (94, 'Peeled garlic*'),
    ), half_frames=True),
    11: Step(season_vegetables, (
        (11, 'Salt jar'), (38, 'Pepper jar'), (57, 'Paprika measure'), (87, 'Italian herb*'),
    ), half_frames=True),
    12: Step(toss, (
        (18, 'Olive glass'), (33, 'Oil stream'), (67, 'Skin-on pumpkin*'), (105, 'Onion segment*'),
    ), half_frames=True),
    13: Step(place_feta, (
        (1, 'Feta block'), (46, 'Feta block'), (86, 'Feta block'), (105, 'Onion segment*'),
    ), half_frames=True),
    14: Step(season_feta, (
        (14, 'Thyme measure'), (29, 'Spoon bowl'), (58, 'Chilli flake measure'),
        (105, 'Thyme*'),
    ), half_frames=True),
    15: Step(drizzle_feta, (
        (18, 'Olive glass'), (42, 'Oil stream'), (61, 'Oil stream'), (105, 'Oil dressing*'),
    )),
    16: Step(bake_feta, (
        (1, 'Feta block'), (29, 'Enamel dish'), (52, 'Door handle'), (105, 'Feta block'),
    ), half_frames=True),
    17: Step(split_feta, (
        (1, 'Feta block'), (24, 'Fork handle*'), (48, 'Baking feta*'),
        (76, 'Tine*'), (105, 'Baking feta*'),
    ), half_frames=True),
    18: Step(fold_feta, (
        (1, 'Baking feta*'), (24, 'Beech paddle'), (49, 'Skin-on pumpkin*'),
        (71, 'Beech handle'), (105, 'Baking feta*'),
    ), half_frames=True),
    19: Step(serve_hot, (
        (1, 'Glazed stoneware'), (30, 'Enamel dish'), (62, 'Skin-on pumpkin*'),
        (76, 'Baking feta*'), (105, 'Rising steam*'),
    ), half_frames=True),
}
