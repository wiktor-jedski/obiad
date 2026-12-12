"""Select an instruction by meal and step. Only recipes assign those numbers."""

from recipes import (
    aji,
    bruschetta,
    french_toast,
    kimchi,
    mushroom_soup,
    pierogi,
    roasted_ribs,
    shopska,
    snert,
    tikka_masala,
)

MEALS = {
    1: pierogi,
    2: aji,
    3: kimchi,
    4: tikka_masala,
    5: french_toast,
    6: bruschetta,
    19: roasted_ribs,
    113: shopska,
    280: mushroom_soup,
    377: snert,
}
STEPS = {f'{meal}-{number}': recipe.STEPS[number]
         for meal, recipe in MEALS.items() for number in sorted(recipe.STEPS)}


def shots():
    """Include the alternate angles selected for comparison."""
    for name, step in STEPS.items():
        yield name
        if step.high_view:
            yield name+'-high'
