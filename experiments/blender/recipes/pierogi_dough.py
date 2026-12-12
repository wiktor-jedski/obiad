"""Pierogi ruskie: from salted flour to a covered board of sealed dumplings."""

from operations.dumplings import cover_pierogi, fill_round, fold_round, seal_round
from operations.knead import divide_dough, knead_dough
from operations.mix_dough import mix_water, salt_flour
from operations.roll import cut_rounds, roll_dough
from recipes.step import Step

STEPS = {
    8: Step(salt_flour, (
        (5, 'Level tablespoon of salt'), (27, 'Salt crystal*'), (59, 'Spoon handle'), (105, 'Wheat flour'),
    ), half_frames=True),
    9: Step(mix_water, (
        (5, 'Hot water'), (31, 'Hot water stream'), (67, 'Beech handle'), (105, 'Gathering dough'),
    )),
    10: Step(knead_dough, (
        (4, 'Kneaded dough'), (24, 'Kneaded dough'), (77, 'Kneaded dough'), (105, 'Kneaded dough'),
    )),
    11: Step(divide_dough, (
        (10, 'Steel scraper'), (19, 'Dough portion'), (53, 'Divider handle'),
        (75, 'Dough portion.002'), (105, 'Tea towel'),
    ), half_frames=True),
    12: Step(roll_dough, (
        (1, 'Rolled dough'), (22, 'Maple barrel'), (62, 'Cherry grip*'), (105, 'Rolled dough'),
    )),
    13: Step(cut_rounds, (
        (1, 'Thin pastry'), (10, 'Cutting lip'), (37, 'Tumbler wall'), (81, 'Cutting lip'),
        (105, 'Cut round*'),
    ), half_frames=True),
    14: Step(fill_round, (
        (7, 'Twaróg filling'), (33, 'Cut round'), (47, 'Sample cup'), (105, 'Twaróg filling'),
    ), half_frames=True),
    15: Step(fold_round, (
        (5, 'Twaróg filling'), (38, 'Twaróg filling'), (62, 'Folding wrapper'), (105, 'Folding wrapper'),
    )),
    16: Step(seal_round, (
        (14, 'Fluted press'), (52, 'Fluted press'), (81, 'Fluted press'), (105, 'Pressed crescent'),
    )),
    17: Step(cover_pierogi, (
        (6, 'Shaped pieróg.006'), (36, 'Shaped pieróg.008'), (70, 'Tea towel'), (105, 'Tea towel'),
    ), half_frames=True),
}
