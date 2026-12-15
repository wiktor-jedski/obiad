"""Ossobuco alla Milanese: tied cross-cuts on a bed of soffritto."""

from functools import partial

from assets.appliances.hob import Heat
from operations.braiser import covered_braise, reduce_jus
from operations.check_braise import check_braise
from operations.fork_mash import mash_anchovies
from operations.hold_shanks import keep_warm
from operations.mirepoix import chop_mirepoix
from operations.preheat import heat_skillet
from operations.sauce_shanks import add_broth, sauce_over
from operations.sear_shanks import sear
from operations.skillet_stock import deglaze, whisk_broth
from operations.soffritto import soften
from operations.tie_and_dredge import flour_shanks, tie_shanks
from recipes.preparations import PREHEAT_OVEN
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: Step(tie_shanks, (
        (1, 'Veal cross-cut*'), (36, 'Cotton twine*'), (71, 'Cotton twine*'), (105, 'Square knot*'),
    )),
    3: Step(chop_mirepoix, (
        (1, 'Celery rib*'), (32, 'Blade'), (66, 'Garlic flesh*'), (105, 'Carrot dice*'),
    )),
    4: Step(mash_anchovies, (
        (1, 'Anchovy fillet*'), (44, 'Fork neck'), (71, 'Fork handle'), (105, 'Anchovy fillet*'),
    )),
    5: Step(partial(soften, stage=1), (
        (1, 'Butter pat*'), (32, 'Celery rib*'), (67, 'Turner blade'), (105, 'Onion flesh*'),
    ), half_frames=True),
    6: Step(partial(soften, stage=2), (
        (1, 'Minced garlic*'), (29, 'Lemon peel*'), (51, 'Turner blade'), (105, 'Braiser wall'),
    ), half_frames=True),
    7: Step(partial(heat_skillet, heat=Heat.TO_HIGH), (
        (1, 'Heat indicator'), (32, 'Oil stream'), (53, 'Oil stream'), (105, 'Hot oil'),
    )),
    8: Step(flour_shanks, (
        (1, 'Veal cross-cut*'), (28, 'Flour bed'), (52, 'Veal cross-cut*'), (105, 'Veal cross-cut*'),
    ), half_frames=True),
    9: Step(sear, (
        (1, 'Veal cross-cut*'), (24, 'Paddle*'), (39, 'Veal cross-cut*'), (105, 'Veal cross-cut*'),
    ), half_frames=True),
    10: Step(partial(sear, transfer=True), (
        (1, 'Veal cross-cut*'), (24, 'Paddle*'), (70, 'Veal cross-cut*'), (105, 'Braiser wall'),
    ), half_frames=True),
    11: Step(deglaze, (
        (1, 'Pan fond*'), (24, 'White wine stream'), (64, 'Turner blade'), (105, 'Skillet wine'),
    ), half_frames=True),
    12: Step(sauce_over, (
        (1, 'Reduced wine'), (33, 'Reduced wine stream'), (62, 'Sauce glaze*'), (105, 'Veal cross-cut*'),
    ), half_frames=True),
    13: Step(whisk_broth, (
        (17, 'Broth stream'), (33, 'Anchovy fillet*'), (49, 'Tomato paste*'),
        (75, 'Whisk loop*'), (100, 'Stock bubble*'),
    ), half_frames=True),
    14: Step(add_broth, (
        (23, 'Tomato stock stream'), (65, 'Bay blade*'), (83, 'Water jet'), (105, 'Braising liquid'),
    ), half_frames=True),
    15: Step(covered_braise, (
        (1, 'Veal cross-cut*'), (47, 'Simmer bubble*'), (78, 'Braiser cover'), (105, 'Braiser knob'),
    ), half_frames=True),
    16: Step(partial(covered_braise, load_oven=True), (
        (1, 'Braiser cover'), (45, 'Braiser knob'), (67, 'Braiser wall'), (105, 'Door handle'),
    ), half_frames=True),
    17: Step(check_braise, (
        (14, 'Water jet'), (42, 'Veal cross-cut*'), (73, 'Basting stream'),
        (83, 'Tine*'), (105, 'Braiser cover'),
    ), half_frames=True),
    18: Step(keep_warm, (
        (14, 'Paddle*'), (48, 'Veal cross-cut*'), (67, 'Cotton twine*'), (105, 'Tea towel'),
    ), half_frames=True),
    19: Step(reduce_jus, (
        (1, 'Heat indicator'), (54, 'Stock bubble*'), (77, 'Stock bubble*'), (105, 'Braising liquid'),
    )),
    20: Step(partial(sauce_over, serving=True), (
        (1, 'Hot sauce'), (34, 'Hot sauce stream'), (69, 'Sauce glaze*'), (105, 'Platter sauce'),
    ), half_frames=True),
}
