"""Dutch split pea soup: cut carrots and leek into rounds."""

from operations.cut import rounds
from recipes.step import Step

STEPS = {
    5: Step(rounds, (
        (55, 'Blade'), (55, 'Edge'), (55, 'Walnut handle'), (105, 'Allium.004'),
    )),
}
