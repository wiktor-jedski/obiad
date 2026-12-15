"""Mejadra: cook the lentils and rice separately before folding together."""

from functools import partial

from operations.covered_grain import absorb, cover
from operations.crisp_onion import fry_onion, slice_onion
from operations.fold_grains import fold
from operations.grain_pan import toast
from operations.grain_spices import season
from operations.scatter_strips import scatter
from recipes.step import Step

_POUR = ((1, 'Jug wall'), (31, 'Water jet'), (67, 'Glass dome'), (105, 'Enamel knob'))
_SIMMER = ((1, 'Heating element'), (31, 'Heat indicator'), (58, 'Rising steam'), (105, 'Glass dome'))

STEPS = {
    1: Step(partial(toast, pulses=True), (
        (1, 'Whole lentils'), (36, 'Beech handle'), (65, 'Beech paddle'), (105, 'Whole lentils'),
    )),
    2: Step(partial(season, pulses=True), (
        (23, 'Salt jar'), (38, 'Baharat'), (60, 'Cumin'), (84, 'Cardamom'), (105, 'Ground spice*'),
    ), half_frames=True),
    3: Step(partial(cover, pulses=True), _POUR, half_frames=True),
    4: Step(partial(absorb, pulses=True), _SIMMER),
    5: Step(toast, (
        (1, 'Long grains'), (36, 'Beech handle'), (65, 'Beech paddle'), (105, 'Long grains'),
    )),
    6: Step(season, (
        (23, 'Salt jar'), (56, 'Pepper jar'), (84, 'Cardamom'), (105, 'Ground spice*'),
    ), half_frames=True),
    7: Step(cover, _POUR, half_frames=True),
    8: Step(absorb, _SIMMER),
    9: Step(partial(absorb, resting=True), (
        (1, 'Rising steam'), (32, 'Heat indicator'), (68, 'Heating element'), (105, 'Glass dome'),
    )),
    10: Step(partial(slice_onion, strips=True), (
        (1, 'Sweet onion*'), (28, 'Blade'), (52, 'Edge'), (105, 'Sweet onion*'),
    )),
    11: Step(partial(fry_onion, strips=True), (
        (12, 'Oil stream'), (36, 'Onion strip*'), (62, 'Turner blade'), (105, 'Onion strip*'),
    ), half_frames=True),
    12: Step(fold, (
        (1, 'Whole lentils*'), (1, 'Long grains'), (42, 'Beech handle'),
        (74, 'Beech paddle'), (105, 'Whole lentils*'),
    )),
    13: Step(scatter, (
        (1, 'Onion strip*'), (34, 'Maple'), (58, 'Onion strip*'), (105, 'Onion strip*'),
    ), half_frames=True),
}
