"""Black bean and pork stew, with four alternative cooking methods."""

from operations.bean_stew import bake, boil, cover_with_water, reduce
from operations.butcher import dice_shoulder, slice_bacon
from operations.chilli_soffritto import fry
from operations.countertop_braise import pressure, slow
from operations.load_braise import load
from operations.render_fat import crisp, skim
from operations.sear_batches import brown_batches
from operations.serve_beans import plate_stew
from operations.soak_beans import drain_beans, soak
from recipes.preparations import chop_onions_and_garlic
from recipes.step import Step

STEPS = {
    1: Step(soak, (
        (1, 'Black beans'), (31, 'Running water'), (50, 'Bean bath'), (105, 'Black beans'),
    )),
    2: Step(drain_beans, (
        (1, 'Black beans'), (28, 'Draining water*'), (74, 'Spent stream'), (105, 'Black beans'),
    ), half_frames=True),
    3: chop_onions_and_garlic(bulbs=3, cloves=4),
    4: Step(slice_bacon, (
        (1, 'Belly slice*'), (34, 'Blade'), (66, 'Edge'), (105, 'Belly slice*'),
    )),
    5: Step(dice_shoulder, (
        (1, 'Pork shoulder*'), (20, 'Blade'), (55, 'Pork shoulder*'), (75, 'Edge'), (105, 'Pork shoulder*'),
    )),
    6: Step(crisp, (
        (16, 'Heat indicator'), (40, 'Belly slice*'), (59, 'Belly slice*'), (105, 'Rendered fat'),
    ), half_frames=True),
    7: Step(skim, (
        (1, 'Belly slice*'), (42, 'Turner lip'), (71, 'Belly slice*'), (105, 'Rendered fat'),
    ), half_frames=True),
    8: Step(brown_batches, (
        (14, 'Rack A'), (23, 'Salt jar'), (48, 'Rack B'), (72, 'Sausage casing'), (105, 'Pork shoulder*'),
    ), half_frames=True),
    9: Step(fry, (
        (16, 'Oil stream'), (31, 'Onion flesh*'), (43, 'Chilli flakes'), (65, 'Salt jar'), (81, 'Turner blade'),
    ), half_frames=True),
    10: Step(load, (
        (1, 'Belly slice*'), (24, 'Pork shoulder*'), (58, 'Black beans*'), (83, 'White vinegar stream'),
        (105, 'Bay blade*'),
    ), half_frames=True),
    11: Step(cover_with_water, (
        (1, 'Black beans*'), (24, 'Water jet'), (73, 'Water jet.001'), (105, 'Braising liquid'),
    ), half_frames=True),
    12: Step(boil, (
        (12, 'Heat indicator'), (29, 'Stock bubble*'), (49, 'Heat indicator'), (105, 'Bay blade*'),
    )),
    13: Step(reduce, (
        (1, 'Braiser cover'), (39, 'Braiser knob'), (84, 'Rising steam*'), (105, 'Black beans*'),
    ), half_frames=True),
    14: Step(slow, (
        (1, 'Heating jacket'), (25, 'Dial index'), (50, 'Crock lid glass'), (90, 'Fork handle'),
        (105, 'Pork shoulder.001'),
    ), half_frames=True),
    15: Step(pressure, (
        (12, 'Bayonet grip'), (25, 'Pressure pin'), (55, 'Liner*'), (93, 'Pressure pin'),
    ), half_frames=True),
    16: Step(bake, (
        (1, 'Braiser wall'), (25, 'Braiser cover'), (58, 'Enamel grip*'), (93, 'Braiser wall'),
    ), half_frames=True),
    17: Step(plate_stew, (
        (1, 'Long grains'), (26, 'Orange flesh*'), (35, 'Hot pepper sauce stream'),
        (76, 'Chopped parsley*'), (105, 'Black beans'),
    ), half_frames=True),
}
