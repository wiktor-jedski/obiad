"""Stuffed bell peppers with minced pork and beef, zucchini and mozzarella."""

from operations.grate_squash import grate
from operations.hollow_pepper import scoop_core, slice_top
from operations.mince_filling import brown, garlic, reduce, season, soften
from operations.preheat import heat_skillet
from operations.rinse_produce import trim, wash_peppers
from operations.roast_peppers import arrange, bake, transfer_tops, turn_upright
from operations.stuff_peppers import cover, finish, scatter, spoon_in
from recipes.preparations import PEEL_AND_DICE
from recipes.step import Step

STEPS = {
    1: Step(wash_peppers, (
        (16, 'Running water'), (45, 'Bell pepper'), (62, 'Paper towel*'), (105, 'Bell pepper*'),
    ), half_frames=True),
    2: Step(slice_top, (
        (1, 'Bell pepper'), (24, 'Edge'), (61, 'Saved shoulder'), (105, 'Pepper core'),
    ), half_frames=True),
    3: Step(scoop_core, (
        (1, 'Pepper core'), (19, 'Sample cup'), (59, 'Pepper seed*'), (105, 'Bell pepper'),
    ), half_frames=True),
    4: Step(arrange, (
        (1, 'Parchment'), (19, 'Bell pepper*'), (61, 'Saved shoulder*'), (105, 'Bell pepper*'),
    ), half_frames=True),
    5: Step(bake, (
        (1, 'Bell pepper*'), (38, 'Parchment'), (67, 'Door handle'), (105, 'Selector*'),
    ), half_frames=True),
    6: Step(trim, (
        (17, 'Running water'), (43, 'Paper towel*'), (76, 'Blade'), (105, 'Zucchini'),
    ), half_frames=True),
    7: Step(grate, (
        (1, 'Zucchini'), (39, 'Coarse teeth'), (62, 'Zucchini'), (105, 'Grated zucchini*'),
    ), half_frames=True),
    8: PEEL_AND_DICE,
    9: Step(heat_skillet, (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    10: Step(soften, (
        (1, 'Onion flesh*'), (32, 'Maple'), (70, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    11: Step(garlic, (
        (14, 'Press basket'), (21, 'Garlic strands*'), (47, 'Crushed garlic*'), (82, 'Turner blade'),
    ), half_frames=True),
    12: Step(brown, (
        (1, 'Mince crumble*'), (29, 'Maple'), (69, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    13: Step(reduce, (
        (1, 'Grated zucchini*'), (36, 'Maple'), (59, 'Vegetable juices'), (76, 'Turner blade'),
        (105, 'Grated zucchini*'),
    ), half_frames=True),
    14: Step(season, (
        (19, 'Salt jar'), (46, 'Pepper jar'), (73, 'Seasoning mound'), (98, 'Seasoning flake*'),
    ), half_frames=True),
    15: Step(transfer_tops, (
        (1, 'Door handle'), (36, 'Bell pepper*'), (53, 'Saved shoulder*'), (105, 'Pepper plate porcelain'),
    ), half_frames=True),
    16: Step(turn_upright, (
        (1, 'Bell pepper*'), (37, 'Bell pepper*'), (74, 'Parchment'), (105, 'Bell pepper*'),
    ), half_frames=True),
    17: Step(spoon_in, (
        (1, 'Bound mince*'), (21, 'Spoon bowl'), (40, 'Bell pepper*'), (72, 'Bound mince*'),
        (105, 'Mince crumble*'),
    ), half_frames=True),
    18: Step(scatter, (
        (1, 'Mince crumble*'), (37, 'Mozzarella shred*'), (71, 'Mozzarella shred*'),
        (105, 'Mozzarella shred*'),
    ), half_frames=True),
    19: Step(cover, (
        (1, 'Pepper plate porcelain'), (41, 'Saved shoulder*'), (84, 'Mozzarella shred*'),
        (105, 'Saved shoulder*'),
    ), half_frames=True),
    20: Step(finish, (
        (1, 'Saved shoulder*'), (39, 'Door handle'), (72, 'Bell pepper*'), (91, 'Porcelain well'),
        (105, 'Melted mozzarella*'),
    ), half_frames=True),
}
