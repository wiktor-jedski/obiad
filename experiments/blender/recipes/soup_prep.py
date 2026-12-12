"""Snert: vegetables and the three cuts of pork prepared on the board."""

from operations.dice_vegetables import chop_onion_and_celery, dice_roots
from operations.peel import peel_roots
from operations.slice_pork import debone, slice_links_and_belly, slice_loin
from recipes.step import Step

STEPS = {
    4: Step(peel_roots, ((18, 'Peeler blade'), (74, 'Peeler blade'), (105, 'Peeled celeriac'))),
    6: Step(dice_roots, (
        (16, 'Blade'), (44, 'Edge'), (59, 'Potato cube*'), (86, 'Celeriac cube*'), (105, 'Measure rim'),
    ), half_frames=True),
    7: Step(chop_onion_and_celery, (
        (34, 'Blade'), (34, 'Walnut handle'), (52, 'Celery rib*'), (105, 'Aromatic*'), (105, 'Celery leaf*'),
    )),
    9: Step(debone, (
        (1, 'Loin'), (38, 'Blade'), (46, 'Edge'), (105, 'Rib bone'),
    )),
    10: Step(slice_loin, (
        (19, 'Edge'), (42, 'Blade'), (105, 'Loin slice*'),
    )),
    15: Step(slice_links_and_belly, (
        (12, 'Walnut handle'), (29, 'Blade'), (65, 'Belly slice*'), (105, 'Smoked coin*'),
    ), half_frames=True),
}
