"""Ají de gallina: chicken, pepper paste, creamy sauce and presentation."""

from operations.aji_fry import fry
from operations.aji_plate import plate_aji
from operations.aji_prep import clean_peppers, mince_aromatics
from operations.aji_sauce import add_milk, enrich, thicken
from operations.bread_stock import blend, soak
from operations.pull_chicken import boil_chicken, pull_chicken
from recipes.step import Step

STEPS = {
    1: Step(boil_chicken, (
        (9, 'Stock cube'), (27, 'Salt crystal*'), (67, 'Stock bubble*'), (105, 'Drumstick*'),
    ), half_frames=True),
    3: Step(pull_chicken, (
        (12, 'Paddle*'), (37, 'Breast*'), (68, 'Tine*'), (96, 'Pulled chicken*'), (105, 'Rib*'),
    ), half_frames=True),
    4: Step(clean_peppers, (
        (9, 'Blade'), (30, 'Yellow ají*'), (53, 'Scooping edge'), (75, 'Ají seed*'), (105, 'Pale rib*'),
    ), half_frames=True),
    5: Step(mince_aromatics, (
        (29, 'Blade'), (38, 'Aromatic*'), (78, 'Chopped ají*'), (105, 'Garlic flesh*'),
    )),
    6: Step(fry, (
        (4, 'Reserved olive oil'), (19, 'Olive oil stream'), (33, 'Chopped ají*'),
        (65, 'Turner blade'), (99, 'Peppercorn*'),
    ), half_frames=True),
    7: Step(soak, (
        (1, 'Bread quarter*'), (32, 'Water jet'), (61, 'Water jet'), (105, 'Reserved stock'),
    ), half_frames=True),
    8: Step(blend, (
        (8, 'Blender bell'), (21, 'Bread quarter*'), (57, 'Puree wake*'), (105, 'Bread purée'),
    ), half_frames=True),
    9: Step(thicken, (
        (1, 'Blending vessel'), (36, 'Bread sauce stream'), (53, 'Heat indicator'),
        (73, 'Beech paddle'), (105, 'Ají sauce'),
    ), half_frames=True),
    13: Step(enrich, (
        (8, 'Pecan kernel*'), (24, 'Parmesan curl*'), (51, 'Pulled chicken*'),
        (81, 'Beech paddle'), (105, 'Pulled chicken*'),
    ), half_frames=True),
    14: Step(add_milk, (
        (1, 'Evaporated milk'), (39, 'Milk stream'), (65, 'Cream swirl*'),
        (78, 'Beech paddle'), (105, 'Ají sauce'),
    ), half_frames=True),
    17: Step(plate_aji, (
        (9, 'Ladle cup'), (57, 'Creamy chicken stream'), (75, 'Chicken over rice'),
        (92, 'Set yolk*'), (105, 'Ripe olive*'),
    ), half_frames=True),
}
