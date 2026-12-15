"""41 · Baked gilthead bream."""

from operations.bream_prep import dry, rinse
from operations.bream_roast import bake, lemon, stuff
from operations.bream_seasoning import season
from operations.bream_transfer import arrange, serve
from recipes.preparations import PREHEAT_OVEN
from recipes.step import Step

STEPS = {
    1: PREHEAT_OVEN,
    2: Step(rinse, ((16, 'Running water'), (35, 'Bream flank'), (81, 'Bream flank.001'), (89, 'Rinse beads*')), True),
    3: Step(dry, ((14, 'Paper towel.002'), (38, 'Paper towel.002'), (86, 'Paper towel.005'), (105, 'Bream flank*')), True),
    4: Step(season, ((4, 'Seasoned oil'), (21, 'Brush ferrule'), (40, 'Brush handle'),
                     (69, 'Bristle*'), (90, 'Brush ferrule'), (105, 'Cracked pepper*')), True),
    5: Step(arrange, ((9, 'Paddle*'), (24, 'Bream flank'), (64, 'Paddle*'),
                      (77, 'Bream flank.001'), (105, 'Parchment')), True),
    6: Step(stuff, ((12, 'Gripping pad*'), (18, 'Rosemary needles'), (43, 'Rosemary needles.001'),
                    (67, 'Rosemary needles.002'), (105, 'Rosemary needles*')), True),
    7: Step(lemon, ((16, 'Spoon bowl'), (27, 'Lemon juice stream'), (75, 'Lemon juice stream.001'),
                    (105, 'Lemon beads*')), True),
    8: Step(bake, ((4, 'Parchment'), (24, 'Rolled rim'), (51, 'Heating element'),
                   (82, 'Bream flank*'), (105, 'Rosemary needles*')), True),
    9: Step(serve, ((18, 'Paddle*'), (41, 'Bream flank.001'), (66, 'Paddle*'),
                    (105, 'Baby spinach*'), (105, 'Golden fry*'), (105, 'Bream flank.001')), True),
}
