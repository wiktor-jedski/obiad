"""Prepare the four napa quarters and pack the seasoned leaves for fermentation."""

from functools import partial

from operations.brine import dip_quarters, mix_brine, soak
from operations.leaf_work import tuck
from operations.quarter import quarter_head
from operations.rinse_leaves import wash_quarters
from operations.store import chill, overnight, pack
from recipes.step import Step

WASH = ((12, 'Running water'), (34, 'Heart.001'), (56, 'Running water'), (88, 'Draining water*'))

STEPS = {
    1: Step(quarter_head, ((15, 'Blade'), (55, 'Walnut handle'), (87, 'Blade'), (105, 'Front wrap*')),
            half_frames=True),
    2: Step(partial(wash_quarters, salted=False), WASH),
    3: Step(mix_brine, ((1, 'Salt crystal*'), (38, 'Beech handle'), (65, 'Beech paddle'), (105, 'Salt water'))),
    4: Step(dip_quarters, ((12, 'Front wrap'), (32, 'Front wrap.001'), (54, 'Front wrap.002'),
                           (76, 'Front wrap.003'), (105, 'Salt water')), half_frames=True),
    5: Step(soak, ((27, 'Brine stream*'), (41, 'Brine stream*'), (89, 'Front wrap.003'))),
    6: Step(partial(wash_quarters, salted=True), WASH),
    13: Step(tuck, ((10, 'Chile filling 1'), (46, 'Heart'), (72, 'Chile filling 1'), (105, 'Chile filling 1'))),
    15: Step(pack, ((13, 'Front wrap'), (59, 'Front wrap.003'), (85, 'Aqua rim'), (105, 'Aqua rim')),
             half_frames=True),
    16: Step(overnight, ((1, 'Aqua rim'), (52, 'Sky'), (105, 'Aqua rim'))),
    17: Step(chill, ((1, 'Aqua rim'), (42, 'Aqua rim'), (105, 'Aqua rim')), half_frames=True),
}
