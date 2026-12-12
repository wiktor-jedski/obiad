# Blender recipe completion

Mark a recipe **Complete** when every instruction has a reviewed MP4 and WebM clip and the editable Blender file contains all steps in order. Count each step once, regardless of camera angle. This status does not indicate publication or owner approval.

| ID | Recipe | Steps complete | Status |
| ---: | --- | ---: | --- |
| 3 | [Cabbage kimchi](../../../experiments/blender/recipes/kimchi.py) | 17/17 | Complete |
| 19 | [Roasted pork ribs with onion](../../../experiments/blender/recipes/roasted_ribs.py) | 13/13 | Complete |
| 113 | [Shopska salad](../../../experiments/blender/recipes/shopska.py) | 8/8 | Complete |
| 280 | [Mushroom soup with buckwheat](../../../experiments/blender/recipes/mushroom_soup.py) | 17/17 | Complete |
| 377 | [Snert (Dutch split pea soup)](../../../experiments/blender/recipes/snert.py) | 19/19 | Complete |

For local playback, open `experiments/blender/out/<three-digit ID>-<recipe>/`. Play the MP4 files in name order, starting with `01-`. Each folder also contains `recipe-<ID>.blend`. WebM copies are in `webm/`. Other camera angles are in `alternate-views/`.

The [render commands](../../../experiments/blender/pilot.md#rebuild) use separate working folders for each step.
