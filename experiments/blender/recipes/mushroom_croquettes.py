"""Mushroom croquettes with hard-boiled eggs, parsley and cheese."""

from recipes import crepe_mixes, crepe_skillet, croquette_finish, mushroom_filling

STEPS = {
    **mushroom_filling.STEPS,
    **crepe_mixes.STEPS[35],
    **crepe_skillet.STEPS[35],
    **croquette_finish.STEPS[35],
}
