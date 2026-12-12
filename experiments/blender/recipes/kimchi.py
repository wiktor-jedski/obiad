"""Kimchi: wrap the filled napa cabbage quarter."""

from operations.wrap import wrap
from recipes.step import Step

STEPS = {
    14: Step(wrap, (
        (21, 'Chile filling 1'), (60, 'Back wrap'), (91, 'Front wrap'), (105, 'Front wrap'),
    )),
}
