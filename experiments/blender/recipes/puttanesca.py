"""Spaghetti alla puttanesca, from salted capers to parsley-tossed pasta."""

from functools import partial

from assets.ingredients.capers import salted_capers
from operations.fork_mash import mash_anchovies
from operations.olive_sauce import mix_sauce, salt_sauce, simmer_sauce, warm_garlic
from operations.piquant_chop import chop_condiments
from operations.pit_olives import remove_stone
from operations.rinse import rinse
from operations.salad_prep import chop_parsley
from operations.sauced_pasta import coat, serve, sprinkle
from operations.spaghetti import cook, drain
from operations.tomato_puree import blend
from recipes.step import Step

STEPS = {
    1: Step(partial(mash_anchovies, layers=5), (
        (1, 'Anchovy fillet*'), (44, 'Fork neck'), (71, 'Fork handle'), (105, 'Anchovy fillet*'),
    )),
    2: Step(remove_stone, (
        (1, 'Olive flesh*'), (35, 'Steel punch'), (51, 'Olive stone'), (105, 'Olive flesh*'),
    ), half_frames=True),
    3: Step(partial(rinse, fill=salted_capers, surface=1.55), (
        (1, 'Caper bud*'), (28, 'Running water'), (52, 'Draining water*'), (105, 'Caper bud*'),
    )),
    4: Step(chop_condiments, (
        (1, 'Garlic flesh*'), (32, 'Blade'), (60, 'Edge'), (105, 'Olive flesh*'),
        (105, 'Dried chile skin*'),
    )),
    5: Step(blend, (
        (1, 'Whole peeled plum*'), (15, 'Blender bell'), (58, 'Drive shaft'), (105, 'Tomato purée'),
    )),
    6: Step(warm_garlic, (
        (1, 'Anchovy fillet*'), (34, 'Oil stream'), (55, 'Heat indicator'), (81, 'Turner blade'),
        (105, 'Minced garlic*'),
    )),
    7: Step(mix_sauce, (
        (12, 'Olive flesh*'), (28, 'Cut caper*'), (52, 'Purée stream'),
        (84, 'Turner blade'), (105, 'Olive tomato sauce'),
    ), half_frames=True),
    8: Step(salt_sauce, (
        (1, 'Heat indicator'), (32, 'Salt jar'), (40, 'Salt crystal*'), (75, 'Turner blade'),
    ), half_frames=True),
    9: Step(simmer_sauce, (
        (11, 'Stock bubble*'), (41, 'Heat indicator'), (72, 'Bubble*'), (105, 'Olive tomato sauce'),
    )),
    10: Step(partial(cook, grams=600, salted=True), (
        (12, 'Spaghetti*'), (28, 'Salt jar'), (55, 'Spaghetti*'), (105, 'Spaghetti*'),
    ), half_frames=True),
    11: Step(chop_parsley, (
        (25, 'Blade'), (25, 'Edge'), (105, 'Parsley leaflet*'),
    )),
    12: Step(partial(drain, grams=600), (
        (12, 'Spaghetti*'), (54, 'Colander hoop*'), (92, 'Spaghetti*'),
    ), half_frames=True),
    13: Step(coat, (
        (4, 'Spaghetti*'), (24, 'Colander hoop*'), (58, 'Olive sauce stream'),
        (92, 'Turner blade*'), (105, 'Spaghetti*'),
    ), half_frames=True),
    14: Step(sprinkle, (
        (1, 'Chopped parsley*'), (42, 'Maple'), (62, 'Chopped parsley*'), (105, 'Chopped parsley*'),
    ), half_frames=True),
    15: Step(serve, (
        (1, 'Chopped parsley*'), (27, 'Turner blade*'), (56, 'Spaghetti*'),
        (105, 'Olive flesh*'), (105, 'Chopped parsley*'),
    ), half_frames=True),
}
