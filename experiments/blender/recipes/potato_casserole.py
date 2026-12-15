"""Potato gratin with garlic, cream and butter."""

from functools import partial

from operations.bake_gratin import bake_gratin, rest_and_serve
from operations.cream_gratin import mix_cream, pour_cream
from operations.grease_dish import butter_dish, garlic_dish
from operations.layer_potatoes import layer_potatoes
from operations.peel import peel_aromatics
from operations.rinse_potatoes import wash_potatoes
from operations.scatter_butter import scatter_butter
from operations.slice_potatoes import slice_potatoes
from recipes import boiled_potatoes
from recipes.preparations import PREHEAT_OVEN, press_garlic
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: boiled_potatoes.STEPS[1],
    3: Step(wash_potatoes, (
        (1, 'Peeled potato*'), (24, 'Running water'), (63, 'Draining water*'),
        (105, 'Peeled potato*'),
    ), half_frames=True),
    4: Step(slice_potatoes, (
        (1, 'Potato slice*'), (31, 'Edge'), (61, 'Blade'), (105, 'Potato slice*'),
    ), half_frames=True),
    5: Step(partial(peel_aromatics, bulbs=0, cloves=2), (
        (9, 'Garlic paper*'), (50, 'Peeled garlic*'), (80, 'Garlic paper*'), (105, 'Peeled garlic*'),
    )),
    6: press_garlic(2),
    7: Step(butter_dish, (
        (1, 'Butter pat'), (34, 'Butter pat'), (69, 'Butter streak*'), (105, 'Butter streak*'),
    )),
    8: Step(garlic_dish, (
        (1, 'Crushed garlic*'), (29, 'Sample cup'), (61, 'Teal grip'), (105, 'Garlic fleck*'),
    ), half_frames=True),
    9: Step(layer_potatoes, (
        (1, 'Potato slice*'), (24, 'Potato slice*'), (40, 'Salt cap'),
        (89, 'Salt crystal*'), (105, 'Potato slice*'),
    ), half_frames=True),
    10: Step(mix_cream, (
        (1, 'Instant broth'), (24, 'Water jet'), (55, 'Whisk loop*'),
        (74, 'Custard streak*'), (105, 'Whipping cream'),
    ), half_frames=True),
    11: Step(pour_cream, (
        (1, 'Potato slice*'), (30, 'Cream stream'), (67, 'Cream stream'), (105, 'Gratin cream'),
    ), half_frames=True),
    12: Step(scatter_butter, (
        (1, 'Butter pat*'), (33, 'Maple'), (62, 'Butter pat*'), (105, 'Butter pat*'),
    ), half_frames=True),
    13: Step(bake_gratin, (
        (1, 'Butter pat*'), (32, 'Door handle'), (52, 'Door handle'),
        (92, 'Rising steam*'), (105, 'Potato slice*'),
    ), half_frames=True),
    14: Step(rest_and_serve, (
        (6, 'Cork mat'), (34, 'Rising steam*'), (49, 'Fork handle'),
        (68, 'Potato slice.141'), (105, 'Potato slice.141'),
    ), half_frames=True),
}
