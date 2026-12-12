# Blender recipe completion

Mark a recipe **Complete** when every instruction has a reviewed MP4 and WebM clip and the editable Blender file contains all steps in order. Count each step once, regardless of camera angle. This status does not indicate publication or owner approval.

| ID | Recipe | Steps complete | Status |
| ---: | --- | ---: | --- |
| 1 | [Pierogi ruskie](../../../experiments/blender/recipes/pierogi.py) | 21/21 | Complete |
| 2 | [Ají de gallina](../../../experiments/blender/recipes/aji.py) | 17/17 | Complete |
| 3 | [Cabbage kimchi](../../../experiments/blender/recipes/kimchi.py) | 17/17 | Complete |
| 4 | [Chicken tikka masala](../../../experiments/blender/recipes/tikka_masala.py) | 11/11 | Complete |
| 5 | [French toast](../../../experiments/blender/recipes/french_toast.py) | 7/7 | Complete |
| 6 | [Fresh mozzarella bruschetta](../../../experiments/blender/recipes/bruschetta.py) | 11/11 | Complete |
| 19 | [Roasted pork ribs with onion](../../../experiments/blender/recipes/roasted_ribs.py) | 13/13 | Complete |
| 113 | [Shopska salad](../../../experiments/blender/recipes/shopska.py) | 8/8 | Complete |
| 280 | [Mushroom soup with buckwheat](../../../experiments/blender/recipes/mushroom_soup.py) | 17/17 | Complete |
| 377 | [Snert (Dutch split pea soup)](../../../experiments/blender/recipes/snert.py) | 19/19 | Complete |

For local playback, open `experiments/blender/out/<three-digit ID>-<recipe>/`. Play the MP4 files in name order, starting with `01-`. Each folder also contains `recipe-<ID>.blend`. WebM copies are in `webm/`. If a recipe has other camera angles, they are in `alternate-views/`.

The [render commands](../../../experiments/blender/pilot.md#rebuild) use separate working folders for each step.
