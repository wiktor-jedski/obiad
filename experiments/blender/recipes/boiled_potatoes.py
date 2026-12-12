"""Boil peeled potatoes for mash or whole potatoes in their jackets for garnish."""

from functools import partial

from assets.ingredients.potato import BOILER
from operations.boil import boil_potatoes
from operations.peel import peel_roots
from recipes.step import Step

ROW = tuple((BOILER, x) for x in (-16.1, -10.7, -5.3, .1, 5.5, 10.9))


def boiling_step(*, peeled):
    return Step(partial(boil_potatoes, peeled=peeled), (
        (20, 'Stock bubble*'), (42, 'Rolled rim'), (83, 'Draining water*'),
        (105, 'Peeled potato*' if peeled else 'Potato skin*'),
    ), half_frames=True)


STEPS = {
    1: Step(partial(peel_roots, row=ROW), (
        (1, 'Vegetable peel*'), (42, 'Peeler blade'), (84, 'Peeled potato*'), (105, 'Vegetable peel*'),
    ), half_frames=True),
    2: boiling_step(peeled=True),
}
