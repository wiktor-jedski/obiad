"""Pasta with minced pork and beef, baby spinach and melted mozzarella."""

from functools import partial

from operations.grate_mozzarella import grate_mozzarella
from operations.herbed_mince import season_mince, wilt_spinach
from operations.melt_mozzarella import melt, taste
from operations.mince_base import fry_onion, fry_with_garlic
from operations.serve_pasta import serve_hot
from operations.spaghetti import cook, drain
from operations.spinach_prep import chop_spinach, dry_spinach, rinse_spinach
from operations.toss_pasta import toss
from recipes.preparations import DICE_ONION, PEEL_ONION, press_garlic
from recipes.step import Step

STEPS = {
    1: PEEL_ONION,
    2: DICE_ONION,
    3: Step(rinse_spinach, (
        (1, 'Baby spinach*'), (32, 'Running water'), (63, 'Draining water*'), (105, 'Baby spinach*'),
    )),
    4: Step(dry_spinach, (
        (1, 'Baby spinach*'), (24, 'Paper towel*'), (73, 'Paper towel*'), (105, 'Baby spinach*'),
    )),
    5: Step(chop_spinach, (
        (1, 'Baby spinach*'), (33, 'Blade'), (55, 'Edge'), (105, 'Baby spinach*'),
    )),
    6: press_garlic(3),
    7: Step(fry_onion, (
        (11, 'Olive oil stream'), (24, 'Olive oil stream.001'), (53, 'Onion flesh*'),
        (85, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    8: Step(fry_with_garlic, (
        (1, 'Mince crumble*'), (29, 'Minced garlic*'), (56, 'Turner blade'), (105, 'Mince crumble*'),
    ), half_frames=True),
    9: Step(season_mince, (
        (14, 'Salt jar'), (46, 'Pepper jar'), (73, 'Sample cup'), (86, 'Seasoning flake*'),
    ), half_frames=True),
    10: Step(wilt_spinach, (
        (1, 'Cut spinach*'), (32, 'Cut spinach*'), (69, 'Turner blade'), (105, 'Cut spinach*'),
    ), half_frames=True),
    11: Step(partial(cook, grams=400), (
        (12, 'Spaghetti*'), (55, 'Spaghetti*'), (105, 'Spaghetti*'),
    ), half_frames=True),
    12: Step(partial(drain, grams=400), (
        (12, 'Spaghetti*'), (54, 'Spaghetti*'), (92, 'Spaghetti*'),
    ), half_frames=True),
    13: Step(toss, (
        (1, 'Spaghetti*'), (32, 'Basket rib*'), (62, 'Paddle*'), (90, 'Spaghetti*'), (105, 'Cut spinach*'),
    ), half_frames=True),
    14: Step(grate_mozzarella, (
        (1, 'Mozzarella curd'), (36, 'Coarse teeth'), (47, 'Mozzarella curd'), (105, 'Cheese shred*'),
    ), half_frames=True),
    15: Step(melt, (
        (1, 'Cheese shred*'), (32, 'Cheese shred*'), (72, 'Turner blade'), (105, 'Spaghetti*'),
    ), half_frames=True),
    16: Step(taste, (
        (12, 'Sample cup'), (35, 'Sample cup'), (74, 'Pepper jar'), (105, 'Spaghetti*'),
    ), half_frames=True),
    17: Step(serve_hot, (
        (1, 'Spaghetti*'), (24, 'Paddle*'), (48, 'Spaghetti.001'), (76, 'Paddle*'),
        (105, 'Spaghetti.001'),
    ), half_frames=True),
}
