"""One tablespoon of oil; small batches of spoon-formed cakes."""

from functools import partial

from assets.ingredients.fritter import CHEESE, POTATO, ZUCCHINI
from operations.fritter_fry import fry, plate_batch
from operations.fritter_portion import flatten, portion
from operations.preheat import heat_skillet
from recipes.step import Step

HEAT = Step(partial(heat_skillet, dose=.5), (
    (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
))


def _portion(mix):
    probes = (
        (1, 'Fritter batter'), (6, 'Spoon bowl'), (14, 'Fritter.009' if mix is CHEESE else 'Fritter'),
        (27, 'Spoon handle'), (56, 'Fritter.010' if mix is CHEESE else 'Fritter.001'),
        (93, 'Fritter.011' if mix is CHEESE else 'Fritter.002'), (105, 'Fritter*'),
    )
    return Step(partial(portion, mix=mix), probes, half_frames=True)


def _flip(mix):
    probes = (
        (1, 'Fritter*'), (8, 'Fritter.009'), (29, 'Heat indicator'), (43, 'Fritter.011'),
        (64, 'Spatula handle'), (83, 'Fritter.010'), (105, 'Fritter.011'),
    ) if mix is CHEESE else (
        (1, 'Fritter*'), (21, 'Spatula blade'), (27, 'Fritter'), (55, 'Spatula handle'),
        (86, 'Fritter.002'), (105, 'Fritter*'),
    )
    return Step(partial(fry, mix=mix), probes, half_frames=True)


def _plate(mix, *, serve=False):
    return Step(partial(plate_batch, mix=mix, serve=serve), (
        (1, 'Kitchen paper'), (13, 'Fritter'), (45, 'Spatula handle'),
        (65, 'Absorbed oil*'), (77, 'Fritter.002'), (105, 'Fritter*'),
    ), half_frames=True)


STEPS = {
    38: {5: HEAT, 6: _portion(CHEESE), 7: _flip(CHEESE), 8: _plate(CHEESE)},
    40: {
        10: HEAT,
        11: _portion(POTATO),
        12: Step(partial(flatten, mix=POTATO), (
            (1, 'Fritter*'), (15, 'Spoon bowl'), (29, 'Fritter'), (48, 'Spoon handle'),
            (84, 'Fritter.002'), (105, 'Fritter*'),
        ), half_frames=True),
        13: _flip(POTATO),
        14: _plate(POTATO),
        15: _plate(POTATO, serve=True),
    },
    43: {
        9: HEAT,
        10: _portion(ZUCCHINI),
        11: _flip(ZUCCHINI),
        12: _plate(ZUCCHINI),
        13: _plate(ZUCCHINI, serve=True),
    },
}
