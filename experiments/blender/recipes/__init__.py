"""Select an instruction by meal and step. Only recipes assign those numbers."""

from recipes import kimchi, mushroom_soup, roasted_ribs, shopska, snert

MEALS = {3: kimchi, 19: roasted_ribs, 113: shopska, 280: mushroom_soup, 377: snert}
STEPS = {f'{meal}-{number}': recipe.STEPS[number]
         for meal, recipe in MEALS.items() for number in sorted(recipe.STEPS)}


def shots():
    """Include the alternate angles selected for comparison."""
    for name, step in STEPS.items():
        yield name
        if step.high_view:
            yield name+'-high'
