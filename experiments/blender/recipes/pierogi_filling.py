"""Pierogi ruskie: preparations for the potato, fresh cheese and onion filling."""

from operations.crumble_cheese import crumble_cheese
from operations.mash import mash
from operations.mix_filling import mix_filling
from operations.peel_and_dice import peel_and_dice
from operations.sweat_onion import sweat_onion
from recipes.step import Step

STEPS = {
    3: Step(mash, (
        (1, 'Wavy press'), (22, 'Masher yoke'), (46, 'Wavy press'), (105, 'Peeled potato*'),
    ), half_frames=True),
    4: Step(crumble_cheese, (
        (1, 'Twaróg curd*'), (32, 'Twaróg curd*'), (71, 'Twaróg curd*'), (105, 'Twaróg curd*'),
    ), half_frames=True),
    5: Step(peel_and_dice, (
        (12, 'Onion skin*'), (26, 'Peeled onion'), (68, 'Blade'), (84, 'Walnut handle'),
        (105, 'Sweet onion dice*'),
    ), half_frames=True),
    6: Step(sweat_onion, (
        (6, 'Oil'), (14, 'Oil stream'), (49, 'Onion flesh*'),
        (85, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    7: Step(mix_filling, (
        (1, 'Twaróg curd*'), (1, 'Onion flesh*'), (23, 'Beech paddle'),
        (68, 'Salt jar'), (90, 'Pepper jar'),
    ), half_frames=True),
}
