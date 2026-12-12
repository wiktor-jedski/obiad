"""French toast, from whisked custard to two hot slices."""

from functools import partial

from assets.appliances.hob import Heat
from operations.beat import beat_egg
from operations.french_toast import flip_slices, fry_slices, plate_slices, soak_slices
from operations.preheat import heat_skillet
from operations.warm_skillet import warm_skillet
from recipes.step import Step

STEPS = {
    1: Step(beat_egg, (
        (1, 'Raw yolk'), (25, 'Whisk loop*'), (48, 'Custard streak*'), (105, 'Egg and milk'),
    )),
    2: Step(warm_skillet, (
        (1, 'Heat indicator'), (62, 'Heating element'), (89, 'Heat indicator'), (105, 'Skillet'),
    ), half_frames=True),
    3: Step(partial(heat_skillet, heat=Heat.MEDIUM_LOW), (
        (27, 'Oil stream'), (53, 'Oil stream'), (92, 'Hot oil'), (105, 'Oil sheen*'),
    )),
    4: Step(soak_slices, (
        (15, 'Bread slice'), (30, 'Paddle*'), (69, 'Bread slice.001'),
        (87, 'Egg and milk'), (105, 'Bread slice*'),
    ), half_frames=True),
    5: Step(fry_slices, (
        (11, 'Paddle*'), (29, 'Bread slice'), (57, 'Bread slice.001'), (105, 'Bread slice*'),
    ), half_frames=True),
    6: Step(flip_slices, (
        (8, 'Paddle*'), (26, 'Bread slice'), (63, 'Bread slice.001'),
        (82, 'Paddle*'), (105, 'Bread slice*'),
    ), half_frames=True),
    7: Step(plate_slices, (
        (9, 'Paddle*'), (22, 'Bread slice'), (73, 'Bread slice.001'),
        (105, 'Porcelain well'), (105, 'Bread slice*'),
    ), half_frames=True),
}
