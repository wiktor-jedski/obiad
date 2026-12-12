"""Fresh mozzarella bruschetta, in batches of twenty-four."""

from functools import partial

from operations.canape_dressing import dress
from operations.canape_garnish import herbs
from operations.canape_service import serve
from operations.canapes import layer
from operations.crosscuts import chiffonade, crosscut
from operations.crostini import cut_loaf, toast
from operations.vinaigrette import mix
from recipes.step import Step

STEPS = {
    1: Step(cut_loaf, (
        (11, 'Blade'), (30, 'Walnut handle'), (63, 'Edge'), (105, 'Baguette*'),
    ), half_frames=True),
    2: Step(toast, (
        (15, 'Rolled rim'), (23, 'Door handle'), (53, 'Baguette*'), (84, 'Baguette*'), (105, 'Baguette*'),
    ), half_frames=True),
    3: Step(partial(crosscut, cheese=False), (
        (7, 'Blade'), (28, 'Edge'), (59, 'Walnut handle'), (105, 'Roma seed pockets*'),
    ), half_frames=True),
    4: Step(partial(layer, cheese=False), (
        (15, 'Roma skin'), (43, 'Roma seed pockets*'), (69, 'Baguette*'), (105, 'Roma skin*'),
    ), half_frames=True),
    5: Step(partial(crosscut, cheese=True), (
        (7, 'Blade'), (28, 'Edge'), (59, 'Walnut handle'), (105, 'Mozzarella curd*'),
    ), half_frames=True),
    6: Step(partial(layer, cheese=True), (
        (14, 'Roma seed pockets*'), (18, 'Mozzarella curd'), (66, 'Roma skin*'), (105, 'Mozzarella curd*'),
    ), half_frames=True),
    7: Step(chiffonade, (
        (1, 'Basil stack*'), (29, 'Blade'), (55, 'Walnut handle'), (105, 'Basil stack*'),
    ), half_frames=True),
    8: Step(herbs, (
        (18, 'Basil ribbon*'), (49, 'Mozzarella curd*'), (75, 'Oregano*'), (105, 'Basil ribbon*'),
    ), half_frames=True),
    9: Step(mix, (
        (17, 'Oil stream'), (33, 'Balsamic stream'), (51, 'Balsamic pool*'), (73, 'Beech paddle'), (105, 'Vinaigrette'),
    ), half_frames=True),
    10: Step(dress, (
        (11, 'Mixing bowl wall'), (18, 'Balsamic drizzle*'), (47, 'Balsamic drizzle*'), (105, 'Vinaigrette trail*'),
    ), half_frames=True),
    11: Step(serve, (
        (12, 'Salt jar'), (34, 'Pepper cap'), (56, 'Salt crystal*'), (74, 'Peppercorn*'), (105, 'Basil ribbon*'),
    ), half_frames=True),
}
