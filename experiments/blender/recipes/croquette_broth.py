"""Soup meat, charred stock aromatics and the moist croquette filling."""

from functools import partial

from operations.bind_meat import grind, mix, season
from operations.soup_kettle import cover, fill, skim
from operations.soup_legs import debone, trim
from operations.stock_greens import peel_and_chunk, wash
from operations.stock_infuse import adjust, infuse, roots
from operations.stock_onions import char, dice_pair, golden, save_paper
from operations.strain_soup import strain
from recipes.step import Step

STEPS = {
    1: Step(trim, (
        (1, 'Fat seam*'), (19, 'Edge'), (51, 'Blade'), (83, 'Walnut handle'), (105, 'Drumstick meat*'),
    ), half_frames=True),
    2: Step(fill, (
        (9, 'Drumstick meat*'), (38, 'Beef steak*'), (73, 'Cold water stream'),
        (86, 'Meat broth'), (101, 'Stock bubble*'),
    ), half_frames=True),
    3: Step(skim, (
        (27, 'Froth*'), (38, 'Sample cup'), (63, 'Froth*'), (105, 'Stoneware dish'),
    ), half_frames=True),
    4: Step(cover, (
        (9, 'Stock bubble*'), (34, 'Heat indicator'), (69, 'Lid collar'), (105, 'Enamel knob'),
    ), half_frames=True),
    5: Step(wash, (
        (14, 'Unpeeled carrot*'), (27, 'Unpeeled parsley root*'), (60, 'Running water'),
        (46, 'Unpeeled celeriac'), (59, 'Allium*'), (94, 'Lovage blade*'),
    )),
    6: Step(peel_and_chunk, (
        (12, 'Vegetable peel*'), (29, 'Peeler blade'), (53, 'Celeriac rind'),
        (72, 'Edge'), (92, 'Blade'), (105, 'Peeled parsley root*'),
    ), half_frames=True),
    7: Step(save_paper, (
        (11, 'Onion skin*'), (26, 'Blade'), (62, 'Quartered onion*'),
        (84, 'Running water'), (105, 'Saved onion skin*'),
    ), half_frames=True),
    8: Step(char, (
        (19, 'Quartered onion*'), (53, 'Skillet'), (72, 'Tine*'), (105, 'Charred ring*'),
    ), half_frames=True),
    9: Step(roots, (
        (18, 'Lid collar'), (35, 'Peeled carrot*'), (48, 'Leek ring*'), (75, 'Onion paper*'),
        (85, 'Allspice berry*'), (105, 'Bay blade*'),
    ), half_frames=True),
    10: Step(infuse, (
        (12, 'Lid collar'), (45, 'Level salt'), (54, 'Salt crystal*'), (105, 'Enamel knob'),
    ), half_frames=True),
    11: Step(partial(infuse, herbs=True), (
        (1, 'Glass dome'), (42, 'Parsley leaflet*'), (61, 'Lovage blade*'), (105, 'Lid collar'),
    ), half_frames=True),
    12: Step(adjust, (
        (22, 'Sample cup'), (43, 'Tasting sample'), (68, 'Salt crystal*'), (92, 'Pepper jar'),
    ), half_frames=True),
    13: Step(strain, (
        (15, 'Insulated grip*'), (38, 'Basket grid*'), (56, 'Sauce cup'), (73, 'Carried stock'),
        (85, 'Measured stock stream'), (105, 'Reserved broth'), (105, 'Peeled carrot*'),
    ), half_frames=True),
    14: Step(debone, (
        (7, 'Rising steam*'), (38, 'Chicken skin'), (62, 'Tine*'), (88, 'Shin.004'),
        (105, 'Pulled chicken*'),
    ), half_frames=True),
    15: Step(dice_pair, (
        (12, 'Onion skin*'), (32, 'Blade'), (43, 'Edge'), (70, 'Walnut handle'), (105, 'Aromatic*'),
    ), half_frames=True),
    16: Step(golden, (
        (11, 'Oil stream'), (24, 'Spoon bowl.001'), (47, 'Onion flesh*'),
        (79, 'Turner blade'), (105, 'Onion layers*'),
    ), half_frames=True),
    17: Step(grind, (
        (9, 'Pulled beef*'), (14, 'Peeled carrot*'), (40, 'Onion flesh*'), (47, 'Onion oil stream'),
        (75, 'Pulse switch'), (86, 'Chopping bowl*'), (105, 'Chicken and beef filling'),
    ), half_frames=True),
    18: Step(mix, (
        (18, 'Reserved stock'), (25, 'Broth ribbon'), (48, 'Beech paddle'), (76, 'Broth ribbon.002'),
        (105, 'Chicken and beef filling'),
    ), half_frames=True),
    19: Step(season, (
        (24, 'Salt jar'), (34, 'Salt crystal*'), (70, 'Pepper jar'), (105, 'Peppercorn*'),
    ), half_frames=True),
    28: Step(partial(mix, chilled=True), (
        (1, 'Chicken and beef filling'), (39, 'Beech paddle'), (76, 'Beech handle'),
        (105, 'Carrot fleck*'),
    ), half_frames=True),
}
