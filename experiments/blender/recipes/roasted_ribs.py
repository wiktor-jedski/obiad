"""Roasted pork ribs: the second oven pass includes the tenderness check."""

from functools import partial

from operations.basting import add_boiling_water, oil_racks
from operations.brown import brown
from operations.cut import half_moons
from operations.peel import peel_onions
from operations.preheat import heat_skillet, preheat_oven
from operations.rack_layers import layer_racks, swap_racks
from operations.rack_prep import divide_racks, season_racks
from operations.roast import roast
from recipes.step import Step

STEPS = {
    1: Step(divide_racks, (
        (29, 'Blade'), (78, 'Walnut handle'), (105, 'Rack B'), (105, 'Rack C'),
    ), half_frames=True),
    2: Step(season_racks, (
        (12, 'Salt jar'), (32, 'Pepper jar'), (52, 'Grip*'), (95, 'Rack A'),
    ), half_frames=True),
    3: Step(peel_onions, (
        (24, 'Onion skin*'), (85, 'Peeled onion*'), (105, 'Onion skin*'),
    )),
    4: Step(half_moons, (
        (10, 'Blade'), (48, 'Edge'), (48, 'Walnut handle'), (105, 'Sweet onion.002'),
    )),
    5: Step(heat_skillet, (
        (26, 'Oil stream'), (52, 'Oil stream'), (74, 'Heat indicator'), (105, 'Hot oil'),
    )),
    6: Step(brown, (
        (3, 'Rack A'), (25, 'Rack A'), (25, 'Paddle'), (32, 'Rack A'), (79, 'Rack C'), (100, 'Rack C'),
    ), half_frames=True, high_view=True),
    7: Step(preheat_oven, (
        (11, 'Selector'), (35, 'Selector.001'), (55, 'Heating element.001'), (94, 'Heating element'),
    )),
    8: Step(layer_racks, (
        (15, 'Rack C'), (59, 'Onion*'), (72, 'Rack D'), (105, 'Rack B'),
    ), half_frames=True),
    9: Step(add_boiling_water, (
        (16, 'Jug wall'), (47, 'Water jet'), (73, 'Water jet'), (105, 'Rising steam*'),
    )),
    10: Step(oil_racks, (
        (20, 'Olive glass'), (39, 'Oil stream'), (58, 'Oil stream'), (105, 'Oil trail*'),
    )),
    11: Step(partial(roast, final=False), (
        (23, 'Domed cover'), (69, 'Lid knob'), (91, 'Door handle'), (105, 'Domed cover'),
    ), half_frames=True),
    12: Step(swap_racks, (
        (1, 'Domed cover'), (25, 'Rack B'), (41, 'Onion*'), (57, 'Rack C'), (105, 'Rack A'),
    ), half_frames=True),
    13: Step(partial(roast, final=True), (
        (11, 'Domed cover'), (43, 'Lid knob'), (88, 'Forkful'), (102, 'Forkful'),
    ), half_frames=True),
}
