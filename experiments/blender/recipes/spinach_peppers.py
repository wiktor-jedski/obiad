"""Spinach-stuffed pepper halves and the optional blended passata sauce."""

from operations.passata_sauce import blend, cook, pour, reduce, season_sauce
from operations.pepper_boats import arrange, roast, serve_warm, stuff
from operations.pepper_onion import blot
from operations.pepper_prep import halve
from operations.spinach_filling import dry_fry, season, wilt
from operations.spinach_prep import chop_spinach, rinse_spinach
from recipes.preparations import chop_onions_and_garlic, peel_onions_and_garlic
from recipes.step import Step

STEPS = {
    1: Step(halve, (
        (1, 'Bell pepper half*'), (18, 'Blade'), (39, 'Pepper core*'), (67, 'Pepper seed*'),
        (105, 'Bell pepper half*'),
    ), half_frames=True),
    2: Step(blot, (
        (15, 'Running water'), (38, 'Clean pepper*'), (76, 'Paper towel*'), (105, 'Clean pepper*'),
    ), half_frames=True),
    3: Step(rinse_spinach, (
        (1, 'Baby spinach*'), (32, 'Running water'), (63, 'Draining water*'), (105, 'Baby spinach*'),
    )),
    4: Step(chop_spinach, (
        (1, 'Baby spinach*'), (33, 'Blade'), (55, 'Edge'), (105, 'Baby spinach*'),
    ), half_frames=True),
    5: peel_onions_and_garlic(bulbs=1, cloves=2),
    6: chop_onions_and_garlic(bulbs=1, cloves=2),
    7: Step(dry_fry, (
        (1, 'Onion flesh*'), (32, 'Maple'), (62, 'Turner blade'), (105, 'Minced garlic*'),
        (105, 'Onion flesh*'),
    ), half_frames=True),
    8: Step(wilt, (
        (1, 'Cut spinach*'), (33, 'Maple'), (59, 'Spinach juices'), (73, 'Turner blade'),
        (105, 'Cut spinach*'),
    ), half_frames=True),
    9: Step(season, (
        (18, 'Salt jar'), (46, 'Pepper jar'), (74, 'Spoon bowl'), (82, 'Lemon juice stream'),
        (105, 'Cut spinach*'),
    ), half_frames=True),
    10: Step(stuff, (
        (1, 'Wilted spinach*'), (7, 'Spoon bowl'), (13, 'Cut spinach*'),
        (45, 'Stuffed pepper'), (65, 'Spoon handle'), (95, 'Spoon bowl'), (105, 'Cut spinach*'),
    ), half_frames=True),
    11: Step(arrange, (
        (1, 'Parchment'), (12, 'Paddle*'), (27, 'Stuffed pepper'), (65, 'Stuffed pepper.001'),
        (105, 'Stuffed pepper*'),
    ), half_frames=True),
    12: Step(roast, (
        (1, 'Cut spinach*'), (34, 'Door handle'), (52, 'Selector*'), (84, 'Stoneware'),
        (105, 'Stuffed pepper*'),
    ), half_frames=True),
    13: peel_onions_and_garlic(bulbs=1, cloves=1),
    14: chop_onions_and_garlic(bulbs=1, cloves=1),
    15: Step(cook, (
        (1, 'Onion flesh*'), (32, 'Turner blade'), (69, 'Minced garlic*'), (105, 'Onion flesh*'),
    ), half_frames=True),
    16: Step(pour, (
        (1, 'Passata'), (26, 'Glass rim*'), (53, 'Passata stream'), (105, 'Tomato sauce'),
    ), half_frames=True),
    17: Step(season_sauce, (
        (18, 'Salt jar'), (48, 'Pepper jar'), (81, 'Sample cup'), (105, 'Seasoning flake*'),
    ), half_frames=True),
    18: Step(reduce, (
        (14, 'Heat indicator'), (32, 'Bubble*'), (60, 'Onion flesh*'), (92, 'Rising steam*'),
        (105, 'Tomato sauce'),
    )),
    19: Step(blend, (
        (1, 'Blender bell'), (25, 'Motor housing'), (54, 'Puree wake*'), (105, 'Tomato sauce'),
    ), half_frames=True),
    20: Step(serve_warm, (
        (16, 'Sauce ribbon'), (35, 'Paddle*'), (45, 'Stuffed pepper'), (77, 'Stuffed pepper.001'),
        (105, 'Serving sauce'), (105, 'Cut spinach*'),
    ), half_frames=True),
}
