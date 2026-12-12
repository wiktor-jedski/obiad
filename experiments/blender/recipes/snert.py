"""Simmer Dutch split pea soup and prepare the meat, vegetables and garnish."""

from operations.cut import rounds
from recipes import pea_soup, soup_prep
from recipes.step import Step

STEPS = {
    **pea_soup.STEPS,
    **soup_prep.STEPS,
    5: Step(rounds, (
        (55, 'Blade'), (55, 'Edge'), (55, 'Walnut handle'), (105, 'Allium.004'),
    )),
}
