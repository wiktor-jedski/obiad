"""White sausage on a bed of sautéed apples and sweet onions."""

from operations.apple_prep import cut_apples, wash_apples
from operations.apple_roaster import spread_apples
from operations.apple_skillet import coat_apples, sweat_bulbs
from operations.honey_mustard import mix_marinade
from operations.roast_links import bake_links, brush_links, place_links
from operations.score_links import score_links
from operations.slice_bulbs import slice_three
from recipes.preparations import PREHEAT_OVEN
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: Step(slice_three, (
        (11, 'Onion skin*'), (24, 'Peeled onion*'), (27, 'Blade'), (62, 'Sweet onion*'),
        (84, 'Edge'), (105, 'Sweet onion*'),
    ), half_frames=True),
    3: Step(sweat_bulbs, (
        (12, 'Oil stream'), (31, 'Onion strip*'), (52, 'Maple'), (84, 'Turner blade'), (105, 'Onion strip*'),
    ), half_frames=True),
    4: Step(wash_apples, (
        (11, 'Apple skin'), (43, 'Apple skin.001'), (69, 'Water pearl*'), (81, 'Tea towel'), (105, 'Apple skin*'),
    )),
    5: Step(cut_apples, (
        (9, 'Blade'), (26, 'Apple flesh*'), (51, 'Edge'), (70, 'Apple core*'), (91, 'Blade'),
        (105, 'Apple flesh*'),
    ), half_frames=True),
    6: Step(coat_apples, (
        (11, 'Apple flesh*'), (39, 'Maple'), (64, 'Apple flesh.014'), (89, 'Apple flesh*'), (105, 'Onion strip*'),
    ), half_frames=True),
    7: Step(spread_apples, (
        (1, 'Skillet'), (23, 'Apple flesh*'), (38, 'Apple flesh'), (61, 'Onion strip*'),
        (84, 'Apple flesh.014'), (105, 'Apple flesh*'),
    ), half_frames=True),
    8: Step(score_links, (
        (8, 'Blade'), (26, 'Natural casing*'), (38, 'Edge'), (62, 'Blade'), (92, 'Natural casing.004'),
        (105, 'Natural casing*'),
    ), half_frames=True),
    9: Step(place_links, (
        (5, 'Paddle*'), (10, 'Natural casing.004'), (35, 'Natural casing.003'),
        (70, 'Paddle*'), (95, 'Natural casing'), (105, 'Natural casing*'),
    ), half_frames=True),
    10: Step(mix_marinade, (
        (4, 'Mustard'), (16, 'Honey'), (35, 'Oil stream'), (46, 'Marjoram'), (57, 'Paprika'),
        (68, 'Salt'), (85, 'Beech paddle'), (105, 'Marinade'),
    ), half_frames=True),
    11: Step(brush_links, (
        (3, 'Brush ferrule'), (14, 'Bristle*'), (43, 'Marinade'), (73, 'Natural casing.003'),
        (94, 'Brush ferrule'), (105, 'Natural casing*'),
    ), half_frames=True),
    12: Step(bake_links, (
        (1, 'Natural casing*'), (28, 'Enamel dish'), (52, 'Window'), (85, 'Enamel dish'),
        (105, 'Natural casing*'),
    ), half_frames=True),
}
