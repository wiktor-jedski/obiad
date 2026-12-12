"""Four-tine fork with a separate rigid body."""
from core.palette import BRUSHED_STEEL as STEEL
from core.primitives import box, group


def fork(parent=None):
    fork = group('Fork',parent=parent)
    fork['body'] = fork.name
    box('Fork neck',(4.42,0,0),(2.1,2.66,.35),STEEL,.16,fork)
    box('Shaft',(7.1,0,0),(5.4,.85,.39),STEEL,.19,fork)
    box('Fork handle',(12.4,0,0),(7.7,1.74,.9),'#2d8491',.44,fork)
    for y in (-1.09,-.36,.36,1.09):
        box('Tine',(1.83,y,0),(3.66,.36,.33),STEEL,.15,fork)
    return fork
