"""Roasted pork ribs: the second oven pass includes the tenderness check."""

from functools import partial

from operations.brown import brown
from operations.cut import half_moons
from operations.roast import roast
from recipes.step import Step

STEPS = {
    4: Step(half_moons, (
        (10, 'Blade'), (48, 'Edge'), (48, 'Walnut handle'), (105, 'Sweet onion.002'),
    )),
    6: Step(brown, (
        (3, 'Rack A'), (25, 'Rack A'), (25, 'Paddle'), (32, 'Rack A'), (79, 'Rack C'), (100, 'Rack C'),
    ), half_frames=True, high_view=True),
    11: Step(partial(roast, final=False), (
        (23, 'Domed cover'), (69, 'Lid knob'), (91, 'Door handle'), (105, 'Domed cover'),
    ), half_frames=True),
    13: Step(partial(roast, final=True), (
        (11, 'Domed cover'), (43, 'Lid knob'), (88, 'Forkful'), (102, 'Forkful'),
    ), half_frames=True),
}
