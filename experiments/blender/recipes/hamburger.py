"""Four thin all-beef patties, served on split buns."""

from operations.patty_cooking import fill_rolls, fry_patties, rest_patties
from operations.patty_prep import season_patties, shape_patties
from operations.spatula_lift import check_patties, flip_patties
from recipes.step import Step

STEPS = {
    1: Step(shape_patties, (
        (1, 'Ground beef*'), (13, 'Steel scraper'), (42, 'Steel scraper'), (105, 'Ground beef*'),
    )),
    2: Step(season_patties, (
        (7, 'Pepper jar'), (32, 'Ground pepper*'), (51, 'Ground beef*'),
        (88, 'Pepper jar'), (105, 'Ground pepper*'),
    ), half_frames=True),
    3: Step(fry_patties, (
        (1, 'Ground beef*'), (13, 'Ground beef'), (51, 'Ground beef.002'), (105, 'Ground beef*'),
    ), half_frames=True),
    4: Step(flip_patties, (
        (1, 'Ground beef*'), (8, 'Spatula blade'), (37, 'Ground beef.001'),
        (56, 'Spatula handle'), (105, 'Ground beef*'),
    ), half_frames=True),
    5: Step(check_patties, (
        (8, 'Spatula blade'), (12, 'Thermometer face'), (37, 'Ground beef.001'),
        (62, 'Probe needle'), (91, 'Thermometer face'),
    ), half_frames=True),
    6: Step(rest_patties, (
        (1, 'Ground beef*'), (14, 'Ground beef'), (50, 'Ground beef.002'), (105, 'Ground beef*'),
    ), half_frames=True),
    7: Step(fill_rolls, (
        (1, 'Bun crown*'), (15, 'Ground beef'), (57, 'Bun crown.002'),
        (82, 'Ground beef.003'), (105, 'Bun crown*'),
    ), half_frames=True),
}
