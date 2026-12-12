"""Salt, fill, wrap and ferment napa cabbage."""

from operations.wrap import wrap
from recipes import chile_paste, napa
from recipes.step import Step

STEPS = {
    **napa.STEPS,
    **chile_paste.STEPS,
    14: Step(wrap, (
        (21, 'Chile filling 1'), (60, 'Back wrap'), (91, 'Front wrap'), (105, 'Front wrap'),
    )),
}
