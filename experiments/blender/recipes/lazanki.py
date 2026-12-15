"""Łazanki with sauerkraut, browned mushrooms, bacon and smoked sausage."""

from functools import partial

from operations.boil_squares import boil_squares, drain_squares
from operations.clean_mushrooms import clean
from operations.cured_dice import dice_meats
from operations.fold_squares import fold_serve, fry_kraut, season_kraut
from operations.halve_mushrooms import halve_and_slice
from operations.paired_onions import dice_pair
from operations.prep_sequence import sequence
from operations.sauerkraut_stock import drain_kraut, load_kraut, simmer_kraut, wring
from operations.skillet_decant import decant
from operations.smoked_skillet import fry_meats, fry_vegetables, season_mushrooms
from operations.squeeze_cabbage import chop_kraut, press_kraut, rinse_kraut
from recipes.step import Step


def prepare_mushrooms(view):
    sequence(view, (34, clean), (105, halve_and_slice))


STEPS = {
    1: Step(rinse_kraut, (
        (1, 'Sauerkraut'), (29, 'Running water'), (63, 'Draining water*'), (105, 'Wire mesh'),
    )),
    2: Step(press_kraut, (
        (17, 'Wavy press'), (32, 'Draining water*'), (50, 'Masher grip'), (74, 'Sauerkraut'),
    )),
    3: Step(chop_kraut, (
        (1, 'Cabbage ribbons*'), (29, 'Blade'), (56, 'Edge'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    4: Step(load_kraut, (
        (11, 'Sauerkraut*'), (32, 'Maple'), (48, 'Bay blade*'), (61, 'Allspice berry*'),
        (78, 'Water jet'), (105, 'Cabbage stock'),
    ), half_frames=True),
    5: Step(simmer_kraut, (
        (12, 'Heat indicator'), (33, 'Bubble*'), (65, 'Glass dome'), (87, 'Lid collar'),
        (105, 'Rising steam*'),
    ), half_frames=True),
    6: Step(drain_kraut, (
        (1, 'Enamel knob'), (39, 'Insulated grip*'), (49, 'Draining water*'),
        (66, 'Rising steam*'), (105, 'Porcelain well'),
    ), half_frames=True),
    7: Step(dice_pair, (
        (9, 'Onion skin*'), (24, 'Peeled onion*'), (41, 'Blade'), (62, 'Edge'),
        (105, 'Sweet onion dice*'),
    ), half_frames=True),
    8: Step(prepare_mushrooms, (
        (11, 'Mushroom brush'), (43, 'Blade'), (56, 'Chestnut cap*'), (84, 'Walnut handle'),
        (105, 'Chestnut cap*'),
    ), half_frames=True),
    9: Step(partial(fry_vegetables, mushrooms=False), (
        (16, 'Oil stream'), (29, 'Heat indicator'), (58, 'Onion flesh*'),
        (84, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    10: Step(partial(fry_vegetables, mushrooms=True), (
        (1, 'Chestnut slice 5 flesh'), (22, 'Maple'), (54, 'Mushroom juices'),
        (84, 'Turner blade'), (105, 'Chestnut slice 5 flesh'),
    ), half_frames=True),
    11: Step(season_mushrooms, (
        (23, 'Salt jar'), (32, 'Salt crystal*'), (69, 'Pepper jar'), (78, 'Peppercorn*'),
    ), half_frames=True),
    12: Step(partial(decant, meat=False), (
        (1, 'Skillet grip'), (39, 'Rendered juices'), (58, 'Onion flesh*'),
        (74, 'Chestnut slice 5 flesh'), (105, 'Braiser wall'),
    ), half_frames=True),
    13: Step(boil_squares, (
        (19, 'Salt jar'), (26, 'Salt crystal*'), (47, 'Maple'), (62, 'Pasta squares*'),
        (98, 'Boiling water'),
    ), half_frames=True),
    14: Step(drain_squares, (
        (1, 'Pasta squares*'), (49, 'Colander hoop*'), (69, 'Draining water*'),
        (105, 'Insulated grip*'), (105, 'Pasta squares*'),
    ), half_frames=True),
    15: Step(dice_meats, (
        (1, 'Kielbasa casing'), (16, 'Blade'), (43, 'Pancetta*'), (68, 'Split kielbasa*'),
        (94, 'Walnut handle'), (105, 'Kielbasa dice*'),
    ), half_frames=True),
    16: Step(partial(fry_meats, adding='bacon'), (
        (14, 'Heat indicator'), (36, 'Maple'), (58, 'Pancetta*'), (84, 'Hot oil'), (98, 'Sizzle*'),
    ), half_frames=True),
    17: Step(partial(fry_meats, adding='sausage'), (
        (1, 'Pancetta*'), (22, 'Maple'), (38, 'Kielbasa dice*'), (89, 'Sizzle*'),
        (105, 'Kielbasa dice*'),
    ), half_frames=True),
    18: Step(partial(decant, meat=True), (
        (1, 'Pancetta*'), (36, 'Rendered juices'), (61, 'Kielbasa dice*'),
        (74, 'Skillet grip'), (105, 'Braiser wall'),
    ), half_frames=True),
    19: Step(wring, (
        (1, 'Sauerkraut*'), (32, 'Draining water*'), (69, 'Water bead*'), (105, 'Sauerkraut*'),
    )),
    20: Step(fry_kraut, (
        (1, 'Insulated grip*'), (32, 'Sauerkraut*'), (72, 'Turner blade'), (97, 'Pancetta*'),
    ), half_frames=True),
    21: Step(season_kraut, (
        (17, 'Salt jar'), (26, 'Salt crystal*'), (52, 'Pepper jar'), (61, 'Peppercorn*'),
        (87, 'Sweet paprika'), (96, 'Ground spice*'),
    ), half_frames=True),
    22: Step(fold_serve, (
        (1, 'Pasta squares*'), (21, 'Colander hoop*'), (54, 'Turner blade'),
        (74, 'Turner lip'), (85, 'Skimmer cheek*'), (97, 'Porcelain well'),
        (105, 'Pasta squares*'), (105, 'Sauerkraut*'), (105, 'Pancetta*'), (105, 'Kielbasa dice*'),
    ), half_frames=True),
}
