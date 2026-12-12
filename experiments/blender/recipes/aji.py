"""Ají de gallina with garlic rice, halved potatoes and egg quarters."""

from operations.lengthwise import halve_potatoes, quarter_eggs
from recipes import aji_chicken, garlic_rice
from recipes.boiled_potatoes import boiling_step
from recipes.step import Step

STEPS = {
    **aji_chicken.STEPS,
    **garlic_rice.STEPS,
    2: boiling_step(peeled=False),
    15: Step(halve_potatoes, (
        (1, 'Potato skin*'), (49, 'Blade'), (81, 'Walnut handle'), (105, 'Potato skin*'),
    ), half_frames=True),
    16: Step(quarter_eggs, (
        (1, 'Egg white*'), (33, 'Blade'), (72, 'Walnut handle'), (105, 'Set yolk*'),
    ), half_frames=True),
}
