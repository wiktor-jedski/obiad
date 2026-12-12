"""Prepare the chile dressing and mix in the cut vegetables."""

from operations.chile import dress_vegetables, stir_paste
from operations.knife_prep import cut_green_onions, julienne, mince, slice_onion
from recipes.step import Step

STEPS = {
    7: Step(mince, (
        (34, 'Blade'), (34, 'Edge'), (105, 'Garlic flesh*'), (105, 'Ginger flesh*'),
    ), half_frames=True),
    8: Step(stir_paste, (
        (1, 'Gochugaru'), (1, 'Fine salt'), (1, 'Granulated sugar'), (1, 'Crushed garlic'),
        (1, 'Crushed ginger'), (1, 'Amber fish sauce'), (53, 'Beech handle'), (105, 'Chile paste'),
    )),
    9: Step(slice_onion, (
        (28, 'Edge'), (52, 'Walnut handle'), (105, 'Sweet onion*'), (105, 'Growth ring*'),
    ), half_frames=True),
    10: Step(julienne, (
        (33, 'Blade'), (54, 'Edge'), (105, 'Carrot stick*'), (105, 'Radish stick*'),
    ), half_frames=True),
    11: Step(cut_green_onions, (
        (1, 'Green onion*'), (33, 'Edge'), (69, 'Walnut handle'), (105, 'Green onion*'),
    ), half_frames=True),
    12: Step(dress_vegetables, (
        (1, 'Chile paste'), (45, 'Onion crescent*'), (45, 'Green onion*'), (72, 'Beech handle'),
        (105, 'Carrot stick*'), (105, 'Radish stick*'),
    ), half_frames=True),
}
