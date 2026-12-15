"""Cottage-cheese cutlets, carrot and potato pancakes, and zucchini fritters."""

from functools import partial

from operations.drain_squash import drain, press, toss
from operations.fold_fritters import mix, rest
from operations.fritter_additions import additions
from operations.fritter_prep import (
    ROOTS,
    dry_roots,
    grate_into_bowl,
    trim_zucchini,
    wash_roots,
    wash_zucchini,
)
from operations.grate_squash import grate
from operations.mince_scallion import mince_scallion
from operations.peel import peel_roots
from operations.scallion_prep import dry_scallions, wash_scallions
from recipes.step import Step

CHOP_GREENS = Step(mince_scallion, (
    (1, 'Scallion ring*'), (24, 'Blade'), (60, 'Edge'), (105, 'Scallion ring*'),
), half_frames=True)

STEPS = {
    38: {
        1: CHOP_GREENS,
        2: Step(partial(additions, meal=38), (
            (14, 'Curds cascade'), (33, 'Raw yolk*'), (61, 'Bran cascade'), (89, 'Scoop floor'),
            (105, 'Cottage cheese'), (105, 'Scallion ring*'),
        ), half_frames=True),
        3: Step(partial(mix, meal=38), (
            (9, 'Salt jar'), (29, 'Pepper jar'), (49, 'Paprika'), (69, 'Beech handle'),
            (78, 'Fritter batter'), (105, 'Fritter batter'),
        ), half_frames=True),
        4: Step(rest, (
            (1, 'Fritter batter'), (33, 'Tea towel'), (49, 'Glazed stoneware'), (105, 'Tea towel'),
        )),
    },
    40: {
        1: Step(partial(peel_roots, row=ROOTS), (
            (1, 'Vegetable peel*'), (15, 'Peeler blade'), (64, 'Peeler grip'),
            (105, 'Peeled potato*'), (105, 'Peeled carrot*'),
        ), half_frames=True),
        2: Step(wash_roots, (
            (14, 'Running water'), (37, 'Peeled carrot.001'), (60, 'Running water'), (83, 'Peeled potato.001'),
        ), half_frames=True),
        3: Step(dry_roots, (
            (1, 'Rinse droplet*'), (11, 'Paper towel*'), (85, 'Paper towel*'), (105, 'Peeled potato*'),
        )),
        4: Step(grate_into_bowl, (
            (4, 'Root feed'), (33, 'Coarse teeth'), (54, 'Root feed.002'),
            (105, 'Grated potato*'), (105, 'Grated carrot*'),
        ), half_frames=True),
        5: Step(partial(wash_scallions, runoff_margin=8), (
            (1, 'Green onion*'), (27, 'Running water'), (61, 'Draining water'), (105, 'Green onion*'),
        )),
        6: Step(partial(dry_scallions, margin=7), (
            (1, 'Water on scallion*'), (14, 'Paper towel*'), (72, 'Paper towel*'), (105, 'Green onion*'),
        )),
        7: CHOP_GREENS,
        8: Step(partial(additions, meal=40), (
            (15, 'Scoop floor'), (31, 'Scallion ring*'), (56, 'Pouring eggs'),
            (82, 'Semolina cascade'), (105, 'Raw yolk*'),
        ), half_frames=True),
        9: Step(partial(mix, meal=40), (
            (9, 'Salt jar'), (29, 'Pepper jar'), (53, 'Beech paddle'), (76, 'Fritter batter'),
            (105, 'Fritter batter'),
        ), half_frames=True),
    },
    43: {
        1: Step(wash_zucchini, (
            (17, 'Running water'), (33, 'Zucchini'), (72, 'Paper towel*'), (105, 'Zucchini'),
        ), half_frames=True),
        2: Step(trim_zucchini, (
            (1, 'Zucchini'), (26, 'Blade'), (77, 'Edge'), (105, 'Stem collar'), (105, 'Blossom cap'),
        ), half_frames=True),
        3: Step(grate, (
            (1, 'Zucchini'), (39, 'Coarse teeth'), (62, 'Zucchini'), (105, 'Grated zucchini*'),
        ), half_frames=True),
        4: Step(toss, (
            (1, 'Grated zucchini*'), (18, 'Sample cup'), (28, 'Salt crystal*'),
            (63, 'Beech handle'), (105, 'Grated zucchini*'),
        ), half_frames=True),
        5: Step(drain, (
            (1, 'Wire mesh'), (22, 'Expressed juice*'), (65, 'Rolled sieve rim'), (105, 'Vegetable juice'),
        ), half_frames=True),
        6: Step(press, (
            (18, 'Spoon bowl'), (48, 'Spoon bowl'), (78, 'Spoon bowl'), (105, 'Wire mesh'),
        ), half_frames=True),
        7: Step(partial(additions, meal=43), (
            (12, 'Wire mesh'), (25, 'Grated zucchini*'), (42, 'Pouring eggs'),
            (64, 'Chickpea cascade'), (76, 'Salt'), (95, 'Pepper fleck*'), (105, 'Raw yolk*'),
        ), half_frames=True),
        8: Step(partial(mix, meal=43), (
            (1, 'Raw yolk*'), (24, 'Beech handle'), (52, 'Grated zucchini*'), (69, 'Fritter batter'),
            (105, 'Fritter batter'),
        ), half_frames=True),
    },
}
