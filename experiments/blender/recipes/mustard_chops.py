"""Six oven-baked chops with a mustard cream glaze and Savoy mash."""

from functools import partial

from operations import buttered_cabbage
from operations.boil import boil_potatoes
from operations.cut import half_moons
from operations.cutlet_prep import flatten, place, trim
from operations.cutlet_service import serve
from operations.fresh_cabbage import shred
from operations.mustard_cream import base, season, whisk_cream
from operations.prep_sequence import sequence
from operations.sauced_cutlets import onions, roast, sauce
from operations.savoy_mash import (
    absorb_and_mash,
    boil_milk,
    fold,
    pour_milk,
    rinse_roots,
    salted_boil,
)
from recipes.boiled_potatoes import STEPS as POTATOES
from recipes.preparations import PEEL_TWO_ONIONS
from recipes.step import Step

STEPS = {
    1: Step(trim, (
        (1, 'Boneless pork*'), (24, 'Blade'), (62, 'Edge'), (105, 'Fat trimming*'),
    ), half_frames=True),
    2: Step(flatten, (
        (7, 'Striking face'), (39, 'Mallet grip'), (78, 'Tenderizing points'), (105, 'Boneless pork*'),
    ), half_frames=True),
    3: Step(place, (
        (6, 'Paddle*'), (16, 'Boneless pork.002'), (45, 'Grip*'), (105, 'Boneless pork*'),
    ), half_frames=True),
    4: PEEL_TWO_ONIONS,
    5: Step(half_moons, (
        (10, 'Blade'), (48, 'Edge'), (48, 'Walnut handle'), (105, 'Sweet onion.002'),
    ), half_frames=True),
    6: Step(onions, (
        (16, 'Maple'), (40, 'Onion strip*'), (86, 'Boneless pork*'), (105, 'Onion strip*'),
    ), half_frames=True),
    7: Step(base, (
        (1, 'Flour mound'), (13, 'Dijon mustard'), (36, 'Spoon bowl.001'),
        (65, 'Whisk loop*'), (105, 'Mustard sauce'),
    ), half_frames=True),
    8: Step(whisk_cream, (
        (17, 'Jug wall'), (41, 'Water jet'), (73, 'Whisk grip'), (105, 'Mustard sauce'),
    ), half_frames=True),
    9: Step(season, (
        (16, 'Salt jar'), (53, 'Pepper jar'), (89, 'Sample cup'), (105, 'Nutmeg flakes*'),
    ), half_frames=True),
    10: Step(sauce, (
        (13, 'Blending vessel'), (33, 'Mustard stream'), (66, 'Mustard stream'), (105, 'Mustard glaze*'),
    ), half_frames=True),
    11: Step(roast, (
        (8, 'Enamel casserole'), (42, 'Door handle'), (52, 'Heating element*'), (100, 'Mustard glaze*'),
    ), half_frames=True),
    12: Step(lambda view: sequence(view, (56, POTATOES[1].action), (105, rinse_roots)), (
        (3, 'Vegetable peel*'), (23, 'Peeler blade'), (78, 'Spray*'), (105, 'Peeled potato*'),
    ), half_frames=True),
    13: Step(salted_boil, (
        (25, 'Salt jar'), (32, 'Salt crystal*'), (54, 'Heat indicator'), (88, 'Stock bubble*'),
    ), half_frames=True),
    14: Step(partial(boil_potatoes, peeled=True), (
        (41, 'Stock bubble*'), (62, 'Rolled rim'), (84, 'Draining water*'), (105, 'Peeled potato*'),
    ), half_frames=True),
    15: Step(buttered_cabbage.clean, (
        (1, 'Bruised leaf*'), (32, 'Bruised leaf'), (69, 'Bruised leaf.001'), (105, 'Savoy leaf*'),
    )),
    16: Step(partial(shred, savoy=True), (
        (1, 'Cabbage heart*'), (28, 'Blade'), (77, 'Cabbage ribbons*'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    17: Step(buttered_cabbage.melt, (
        (8, 'Butter pat'), (42, 'Heat indicator'), (92, 'Sizzle*'), (105, 'Melted butter'),
    )),
    18: Step(buttered_cabbage.fry, (
        (12, 'Glazed stoneware'), (42, 'Cabbage ribbons*'), (73, 'Turner blade'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    19: Step(buttered_cabbage.cover, (
        (30, 'Lid collar'), (43, 'Heat indicator'), (70, 'Glass dome'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
    20: Step(buttered_cabbage.season, (
        (23, 'Salt jar'), (74, 'Pepper jar'), (105, 'Peppercorn*'),
    ), half_frames=True),
    21: Step(boil_milk, (
        (18, 'Jug wall'), (31, 'Water jet'), (61, 'Heat indicator'), (92, 'Froth*'),
    ), half_frames=True),
    22: Step(lambda view: sequence(view, (40, pour_milk), (105, absorb_and_mash)), (
        (14, 'Milk stream'), (37, 'Milk bath'), (59, 'Wavy press'), (74, 'Masher grip'),
        (105, 'Peeled potato*'),
    ), half_frames=True),
    23: Step(fold, (
        (16, 'Skillet'), (35, 'Cabbage ribbons*'), (55, 'Beech paddle'), (74, 'Salt jar'),
        (91, 'Sample cup'), (105, 'Nutmeg flakes*'),
    ), half_frames=True),
    24: Step(serve, (
        (10, 'Paddle*'), (24, 'Boneless pork.005'), (60, 'Skimmer rim'), (73, 'Peeled potato.004'),
        (105, 'Mustard glaze.005'), (105, 'Cabbage ribbons*'),
    ), half_frames=True),
}
