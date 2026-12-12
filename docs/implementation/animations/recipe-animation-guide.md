# Recipe animation guide

Use [Mushroom soup with buckwheat](../../../data/meals/280-mushroom-soup-with-buckwheat.json) and its [Blender steps](../../../experiments/blender/recipes/mushroom_soup.py) as the reference. See [build and review commands](../../../experiments/blender/pilot.md#rebuild).

Follow the [Blender agent rules](blender-agent-rules.md). Keep meal-specific findings in the [review ledger](meal-review-ledger.xlsx).

## Prepare the instructions first

- Read the complete recipe. Give each step one task the cook can finish and check. Keep ingredients together when the tool, action, and intended result are the same. In the soup recipe, chopping garlic and onion is one task. Slicing mushrooms and rinsing buckwheat are two other tasks.
- Keep quantities, order, times, temperatures, safety instructions, and stopping conditions. Keep “until soft” with the cooking action. Do not add a measurement to make a drawing easier.
- Check the original recipe when an ingredient line is ambiguous. One weight can refer to a mixture, not each of its parts. List ingredients with no stated weight under `to_taste` when the amount is up to the cook. Do not assign grams to make them appear on the page.
- If a title and an ingredient list disagree, compare the method and quantities with the original author’s recipe. In [Honey teriyaki salmon](../../../data/meals/234-honey-teriyaki-salmon.json), the four tablespoons measure the honey, not the sesame garnish.
- Settle the step list before animation. If the list changes, check all affected captions and scenes.

## Animate the action

Search [the Blender sources](../../../experiments/blender/) for existing assets and operations before creating new ones. Show the tool without hands. Keep the action readable on a phone.

| Technique | How to inspect the example | Example |
| --- | --- | --- |
| Show the tool, action, and visible result. | Cover the caption. Check that the tool has a recognizable shape and that the movement shows what to do with it. | Soup 3 and 11: sieve and whisk |
| Separate pieces at blade contact. Truncate the uncut portion; do not scale it. Remove the original shape at its last cut. | Watch a cut in the middle and the final hold. The uncut portion keeps its size and position. Only pieces remain at the end. Chopped pieces and slices look different. | Soup 1–2: onion, garlic, mushrooms |
| Show what the cook can see. Keep checks of taste, tenderness, and temperature in the instruction. | Small bubbles indicate a gentle simmer. They do not prove that the grain is tender. | Soup 10 and 15: simmering and gentle heat |
| Keep the food in place across consecutive steps. | After an egg drops, the shell leaves the pan. When the lid comes down, the yolk stays in the same place as the white sets around it. | [Pisto con huevos](../../../data/meals/399-pisto-con-huevos.json) 14–16 |
| Start with the ingredient in the state the recipe specifies. | Cooked, peeled prawns are pink before they enter the pan. Show them warming through, not changing from raw to cooked. | [Pad Thai](../../../data/meals/414-pad-thai.json) 5–7 |
| For a repeated action, show what tells the cook to repeat it. | Show the broth level fall between two ladlefuls. Keep the rice visible so the cook can judge how much broth to add. | [Basic risotto](../../../data/meals/13-risotto-basic.json), adding broth |
| Show the order when the same food moves between tools. | Start the next coating with the last one still visible. The flour, egg, and breadcrumb dishes stay separate. | [Katsu chicken curry](../../../data/meals/235-katsu-chicken-curry.json), breading the cutlets |
| Let a poured sauce reach the part of the dish it should cover. | Follow the stream to the plate. The sauce spreads from that point, stays inside the rim, and passes beneath the food instead of hiding it. | [Katsu chicken curry](../../../data/meals/235-katsu-chicken-curry.json), final serving step |

## Use the shared viewer

The cook selects a step with the arrows or the list. The counter, centered caption, and highlighted list item must agree. Hide the previous arrow on the first step and the next arrow on the last. The drawing holds its result for one second, fades out, returns to its starting pose, and fades in. It never selects the next step. With reduced motion, show still views of the start and result instead.

If a step has no drawing, show “Animation not yet available.” inside the window. Keep the caption and navigation usable. A missing drawing is not a finished scene.

## Review the complete meal

1. In the working app, watch **every step** from start to contact or action, through the final hold and loop reset. Compare each scene with its instruction. Check for early changes, leftover shapes, and jumps while the drawing is visible.
2. Check the page at phone width and with reduced motion. Use both arrows and the list. Check the first and last steps. A complete animated meal has no missing drawings.
3. Give the reviewer the meal URL. The reviewer checks **every meal** after the agent checks every scene. Do not require intermediate storyboard approval.
4. Start with one additional meal. Increase the batch only when previous feedback no longer identifies a repeated problem.
