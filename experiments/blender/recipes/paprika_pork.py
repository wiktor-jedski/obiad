"""Paprika cream pork stew, with roasted peppers and buttered potatoes."""

from functools import partial

from operations.buttered_potatoes import add_potatoes, paprika_potatoes, stir_potatoes
from operations.cube_potatoes import peel_rinse_dice
from operations.herb_butter import chill_butter, chop_herbs, mash_butter
from operations.peel_and_dice import peel_and_slice
from operations.pepper_prep import halve
from operations.plate_stew import serve_stew
from operations.sear_cubes import fry_onion, sear
from operations.skin_peppers import bake_halves, cut_strips, skin_halves, steam_halves
from operations.stew_sauce import add_cream, braise, fold_peppers, season_stew
from operations.trim_fillet import trim_pork
from operations.wash_produce import wash_peppers
from recipes.preparations import press_garlic
from recipes.step import Step

STEPS = {
    1: Step(wash_peppers, (
        (1, 'Bell pepper*'), (32, 'Running water'), (86, 'Tea towel'), (105, 'Bell pepper*'),
    )),
    2: Step(partial(halve, count=3), (
        (1, 'Bell pepper half*'), (32, 'Blade'), (66, 'Pepper core*'), (105, 'White rib*'),
    ), half_frames=True),
    3: Step(bake_halves, (
        (1, 'Red pepper*'), (20, 'Parchment'), (47, 'Door handle'), (105, 'Blistered skin*'),
    ), half_frames=True),
    4: Step(steam_halves, (
        (1, 'Blistered skin*'), (42, 'Pot wall'), (80, 'Lid collar'), (105, 'Rising steam*'),
    ), half_frames=True),
    5: Step(skin_halves, (
        (1, 'Blistered skin*'), (31, 'Roasted flesh*'), (72, 'Blistered skin*'), (105, 'Roasted flesh*'),
    )),
    6: Step(cut_strips, (
        (1, 'Roasted flesh*'), (31, 'Blade'), (62, 'Edge'), (105, 'Roasted flesh*'),
    )),
    7: Step(chop_herbs, (
        (1, 'Chive*'), (32, 'Blade'), (66, 'Edge'), (105, 'Chive*'),
    )),
    8: press_garlic(2),
    9: Step(mash_butter, (
        (7, 'Soft butter'), (32, 'Tine*'), (62, 'Fork neck'), (105, 'Fresh herb fleck*'),
    )),
    10: Step(chill_butter, (
        (1, 'Soft butter'), (42, 'Dipping dish wall'), (70, 'Shelf trim*'), (105, 'Soft butter'),
    ), half_frames=True),
    11: Step(trim_pork, (
        (1, 'Fat seam'), (23, 'Edge'), (61, 'Blade'), (105, 'Pork cube*'),
    ), half_frames=True),
    12: Step(peel_and_slice, (
        (13, 'Onion skin*'), (39, 'Blade'), (76, 'Edge'), (105, 'Sweet onion*'),
    ), half_frames=True),
    13: Step(sear, (
        (16, 'Oil stream'), (34, 'Hot oil'), (56, 'Pork cube*'), (96, 'Pork cube*'),
    ), half_frames=True),
    14: Step(fry_onion, (
        (6, 'Pork cube*'), (30, 'Onion strip*'), (80, 'Turner blade'), (105, 'Onion strip*'),
    ), half_frames=True),
    15: Step(braise, (
        (5, 'Jug wall'), (33, 'Water jet'), (73, 'Glass dome'), (105, 'Enamel knob'),
    ), half_frames=True),
    16: Step(peel_rinse_dice, (
        (1, 'Vegetable peel*'), (12, 'Peeler blade'), (37, 'Running water'),
        (80, 'Blade'), (105, 'Potato cube*'),
    ), half_frames=True),
    17: Step(add_potatoes, (
        (1, 'Butter pat*'), (29, 'Melted butter'), (48, 'Potato cube*'),
        (90, 'Salt jar'), (105, 'Potato cube*'),
    ), half_frames=True),
    18: Step(stir_potatoes, (
        (24, 'Glass dome'), (42, 'Lid collar'), (78, 'Beech paddle'), (105, 'Potato cube*'),
    ), half_frames=True),
    19: Step(paprika_potatoes, (
        (1, 'Potato cube*'), (27, 'Salt jar'), (66, 'Paprika dust*'), (105, 'Paprika dust*'),
    )),
    20: Step(add_cream, (
        (25, 'Cream stream'), (53, 'Cream swirl*'), (78, 'Turner blade'), (105, 'Pan sauce'),
    ), half_frames=True),
    21: Step(season_stew, (
        (16, 'Salt jar'), (55, 'Pepper jar'), (82, 'Sweet paprika'), (105, 'Ground spice*'),
    ), half_frames=True),
    22: Step(fold_peppers, (
        (10, 'Soft butter'), (57, 'Roasted flesh*'), (91, 'Turner blade'), (105, 'Pan sauce'),
    ), half_frames=True),
    23: Step(serve_stew, (
        (1, 'Pork cube*'), (44, 'Skimmer rim'), (76, 'Potato cube*'), (105, 'Paprika gravy'),
    ), half_frames=True),
}
