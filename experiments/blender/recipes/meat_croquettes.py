"""Meat croquettes made with broth meat and thin crêpes."""

from recipes import crepe_mixes, crepe_skillet, croquette_broth, croquette_finish

STEPS = {
    **croquette_broth.STEPS,
    **crepe_mixes.STEPS[33],
    **crepe_skillet.STEPS[33],
    **croquette_finish.STEPS[33],
}
