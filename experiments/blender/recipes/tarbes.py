"""Tarbes salad: crisp onion, spun greens, fruit and blue cheese."""

from operations.change_water import wash_lettuce
from operations.citrus import cut_orange
from operations.cool_onions import cool_onions
from operations.crisp_onion import fry_onion, slice_onion
from operations.leafy_salad import assemble_salad
from operations.salad_spinner import rinse_lettuce, spin_lettuce, tear_lettuce
from operations.salad_toppings import crack_walnuts, dice_cheese
from operations.shake_dressing import shake_dressing
from operations.toss_salad import toss_salad
from recipes.step import Step

STEPS = {
    1: Step(slice_onion, (
        (1, 'Sweet onion*'), (28, 'Blade'), (52, 'Edge'), (105, 'Sweet onion*'),
    )),
    2: Step(fry_onion, (
        (12, 'Oil stream'), (36, 'Onion strip*'), (62, 'Turner blade'), (105, 'Onion strip*'),
    ), half_frames=True),
    3: Step(cool_onions, (
        (1, 'Onion strip*'), (32, 'Skillet'), (79, 'Lemon pulp'), (85, 'Lemon juice*'), (105, 'Onion strip*'),
    ), half_frames=True),
    4: Step(wash_lettuce, (
        (1, 'Butter lettuce*'), (24, 'Strainer flange'), (34, 'Running water'), (74, 'Running water.001'),
    )),
    5: Step(tear_lettuce, (
        (1, 'Butter lettuce.036'), (37, 'Butter lettuce.042'), (63, 'Butter lettuce.048'), (105, 'Butter lettuce*'),
    ), half_frames=True),
    6: Step(rinse_lettuce, (
        (1, 'Butter lettuce*'), (29, 'Running water'), (63, 'Spray*'), (105, 'Spinner rim'),
    )),
    7: Step(spin_lettuce, (
        (1, 'Clear cover'), (25, 'Spinner knob'), (52, 'Basket slat*'), (105, 'Collected water'),
    )),
    8: Step(crack_walnuts, (
        (1, 'Walnut kernel*'), (48, 'Walnut kernel*'), (105, 'Walnut kernel*'),
    )),
    9: Step(cut_orange, (
        (1, 'Orange peel*'), (38, 'Orange flesh*'), (74, 'Blade'), (105, 'Orange flesh*'),
    )),
    10: Step(dice_cheese, (
        (1, 'Blue cheese*'), (21, 'Blade'), (68, 'Edge'), (105, 'Blue cheese*'),
    )),
    11: Step(assemble_salad, (
        (27, 'Butter lettuce*'), (48, 'Onion strip*'), (53, 'Walnut kernel*'),
        (58, 'Orange flesh*'), (63, 'Blue cheese*'), (105, 'Orange flesh*'),
    ), half_frames=True),
    12: Step(shake_dressing, (
        (5, 'Mustard seed*'), (24, 'Lemon pulp'), (37, 'Pepper jar'), (63, 'Jar lid'), (86, 'Olive oil'),
    ), half_frames=True),
    13: Step(toss_salad, (
        (11, 'Clear jar'), (26, 'Vinaigrette stream'), (59, 'Beech paddle*'),
        (69, 'Orange flesh*'), (87, 'Blue cheese*'), (105, 'Dressing glaze*'),
    ), half_frames=True),
}
