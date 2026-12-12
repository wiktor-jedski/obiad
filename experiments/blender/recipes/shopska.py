"""Shopska salad: drop prepared cuts onto the tomato and pepper base."""

from functools import partial

from assets.ingredients.salad_cuts import cucumber, onion, pepper, tomato
from operations.combine import combine
from recipes.step import Step

LAYERS = (
    (tomato, pepper, tomato),
    (cucumber, tomato, pepper, cucumber),
    (onion, cucumber, tomato, pepper, cucumber, tomato, onion),
)

STEPS = {
    3: Step(partial(combine, layers=LAYERS), (
        (70, 'Cucumber rind.005'), (105, 'Red onion.002'), (105, 'Tomato.021'), (105, 'Bell pepper.011'),
    ), half_frames=True, high_view=True),
}
