"""Preparation of thin batters for pancakes and croquettes."""

from functools import partial

from operations.blend_batter import blend_cream, blend_green, blend_spinach
from operations.crepe_batter import rest_batter, stir_batter
from operations.sieve_batter import sieve_batter
from operations.trim_spinach import pull_stems, rinse_blades
from operations.whisk_batter import hydrate_flour, whisk_eggs, whisk_flour
from recipes.step import Step

STEPS = {
    28: {
        1: Step(partial(blend_cream, level=2.10), (
            (1, 'Raw yolk*'), (11, 'Powdered gelatin'), (22, 'Blender bell'),
            (45, 'Puree wake*'), (82, 'Motor housing'), (105, 'Gelatin grain*'),
        )),
        4: Step(partial(stir_batter, level=2.10), (
            (1, 'Gelatin grain*'), (32, 'Beech paddle'), (65, 'Custard streak*'),
            (84, 'Beech handle'), (105, 'Gelatin grain*'),
        )),
    },
    33: {
        20: Step(partial(hydrate_flour, level=5.86, milk_ml=400, water_ml=350), (
            (9, 'Fine salt'), (20, 'Wheat flour'), (39, 'Milk jet'), (73, 'Water jet'),
            (81, 'Whisk grip'), (105, 'Pancake mix'),
        ), half_frames=True),
        21: Step(partial(whisk_eggs, level=6.46), (
            (1, 'Raw yolk*'), (18, 'Whisk loop*'), (43, 'Custard streak*'),
            (77, 'Whisk grip'), (105, 'Pancake mix'),
        )),
        22: Step(partial(sieve_batter, level=6.46), (
            (1, 'Unsieved batter'), (32, 'Batter stream'), (53, 'Filtered batter'),
            (83, 'Trapped flour*'), (105, 'Strained batter'),
        ), half_frames=True),
    },
    35: {
        10: Step(partial(whisk_eggs, level=3.88, water_ml=250), (
            (1, 'Raw yolk*'), (25, 'Water jet'), (46, 'Whisk loop*'),
            (64, 'Custard streak*'), (105, 'Pancake mix'),
        ), half_frames=True),
        11: Step(partial(whisk_flour, level=4.77), (
            (1, 'Wheat flour'), (33, 'Whisk loop*'), (68, 'Fine salt'),
            (77, 'Salt crystal*'), (105, 'Pancake mix'),
        ), half_frames=True),
    },
    46: {
        1: Step(pull_stems, (
            (1, 'Baby spinach*'), (14, 'Tough stalk'), (53, 'Tough stalk.001'),
            (83, 'Tough stalk.002'), (105, 'Baby spinach*'),
        ), half_frames=True),
        2: Step(rinse_blades, (
            (1, 'Baby spinach*'), (24, 'Running water'), (45, 'Draining water*'),
            (78, 'Wire mesh'), (105, 'Baby spinach*'),
        )),
        3: Step(partial(blend_spinach, milk_ml=250, level=2.55), (
            (1, 'Baby spinach*'), (19, 'Blender bell'), (45, 'Baby spinach*'),
            (65, 'Puree wake*'), (105, 'Pancake mix'),
        )),
        4: Step(partial(blend_green, water_ml=100, level=4.50), (
            (1, 'Raw yolk*'), (6, 'Vanilla sugar'), (28, 'Wheat flour'), (36, 'Water jet'),
            (64, 'Motor housing'), (76, 'Puree wake*'), (105, 'Speed selector'), (105, 'Pancake mix'),
        ), half_frames=True),
        5: Step(partial(rest_batter, level=4.50), (
            (1, 'Air bubble*'), (25, 'Blending vessel'), (62, 'Air bubble*'), (105, 'Pancake mix'),
        )),
        7: Step(partial(stir_batter, level=4.50, spinach=True), (
            (1, 'Beech paddle'), (39, 'Custard streak*'), (76, 'Beech handle'), (105, 'Pancake mix'),
        )),
    },
}
