"""The separate pot for the rice served alongside ají de gallina."""

from operations.garlic_rice import cover_rice, fry_garlic, season_rice
from recipes.step import Step

STEPS = {
    10: Step(fry_garlic, (
        (1, 'Oil in pan'), (36, 'Minced garlic*'), (86, 'Sizzle*'), (105, 'Minced garlic*'),
    ), half_frames=True),
    11: Step(season_rice, (
        (19, 'Dry rice*'), (54, 'Salt crystal*'), (82, 'Water jet'), (101, 'Stock bubble*'),
    ), half_frames=True),
    12: Step(cover_rice, (
        (4, 'Enamel knob'), (39, 'Lid collar'), (48, 'Heat indicator'), (105, 'Long grains'),
    )),
}
