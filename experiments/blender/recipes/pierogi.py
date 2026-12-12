"""Pierogi ruskie, from the potatoes for the filling to a plate of dumplings."""

from operations.cook_pierogi import (
    drain_pierogi,
    drop_pierogi,
    serve_pierogi,
    simmer_pierogi,
)
from recipes import boiled_potatoes, pierogi_dough, pierogi_filling
from recipes.step import Step

STEPS = {
    **boiled_potatoes.STEPS,
    **pierogi_filling.STEPS,
    **pierogi_dough.STEPS,
    18: Step(drop_pierogi, (
        (1, 'Pieróg*'), (32, 'Stock bubble*'), (59, 'Beech paddle'), (91, 'Beech handle'),
    ), half_frames=True),
    19: Step(simmer_pierogi, (
        (1, 'Heat indicator'), (48, 'Heat indicator'), (79, 'Pieróg*'), (105, 'Rising steam*'),
    )),
    20: Step(drain_pierogi, (
        (16, 'Skimmer grip'), (61, 'Skimmer rim'), (73, 'Draining water*'), (105, 'Pieróg'),
    ), half_frames=True),
    21: Step(serve_pierogi, (
        (19, 'Pieróg.004'), (46, 'Draining rib*'), (64, 'Skimmer tang'), (105, 'Pieróg*'),
    ), half_frames=True),
}
