# Recipe animation guide

Use [Mushroom soup with buckwheat](../../../data/meals/280-mushroom-soup-with-buckwheat.json) at `/meals/280` as the reference. Work on the real meal page. Do not build a separate review page.

Use the [review ledger](meal-review-ledger.xlsx) to find reported defects. Use the [visual references](references/README.md) to identify them during playback. References use **recipe ID and step**, not spreadsheet row. Keep the original review notes unchanged.

The [animation review rules](references/README.md) are the only source of general review criteria. A step-specific ledger note is not a new general rule.

## Prepare the instructions first

- Read the complete recipe. Give each step one task the cook can finish and check. Keep ingredients together when the tool, action, and intended result are the same. In the soup recipe, chopping garlic and onion is one task. Slicing mushrooms and rinsing buckwheat are two other tasks.
- Keep quantities, order, times, temperatures, safety instructions, and stopping conditions. Keep “until soft” with the cooking action. Do not add a measurement to make a drawing easier.
- Check the original recipe when an ingredient line is ambiguous. One weight can refer to a mixture, not each of its parts. List ingredients with no stated weight under `to_taste` when the amount is up to the cook. Do not assign grams to make them appear on the page.
- If a title and an ingredient list disagree, compare the method and quantities with the original author’s recipe. In [Honey teriyaki salmon](../../../data/meals/234-honey-teriyaki-salmon.json), the four tablespoons measure the honey, not the sesame garnish.
- Settle the step list before drawing. Connect each scene to its position in that list. If the list changes, check the drawings against the new captions, including the steps after the change.

Put meal-specific Svelte files in `data/animations/`. Set `animation_path` in the meal JSON to the entry file, for example `"animations/SnertDutchSplitPeaSoup.svelte"`. The entry receives `step` and `progress`. If different files draw different steps, select the file inside the entry. Preview and release builds generate the imports. For a local frontend map, run `uv run obiad-generate-meal-animations` from `data/`. Do not edit the generated map.

## Draw the action

Use code-drawn SVG, not video. Show the tool without hands. Keep the drawing simple enough to read on a phone. Use the same drawing or motion again when it describes the same operation. Do not use the same result for different cuts.

Apply the [approved cutting and pouring rules](references/README.md) to the whole action, not just the final pose.

Check the shared drawings before making a new one:

- [Chef’s knife](../../../frontend/src/lib/components/ChefKnife.svelte): use the knife from meal 280 for chopping, trimming, and slicing. The blade points left; its tip is at `(-48, -22)`. Move, rotate, mirror, or uniformly scale the drawing in the scene. Keep the blade in contact when the food separates.
- [Pot](../../../frontend/src/lib/components/SoupVessel.svelte): use the same vessel for soup and risotto.
- [Noodle nest](../../../frontend/src/lib/components/NoodleNest.svelte): reuse the noodle shape for drained or plated rice noodles.
- [Wok](../../../frontend/src/lib/components/KitchenWok.svelte): place food at the centre of the wok surface. Move the wok and its contents together during a toss; keep the burner still.
- [Ladle](../../../frontend/src/lib/components/KitchenLadle.svelte): fill it at the liquid surface and empty it above the receiving bowl. Match the liquid colour to the soup or stock.
- [Skillet](../../../frontend/src/lib/components/Skillet.svelte): place the food over the pan surface at `(146, 120)`. Keep the burner separate so the pan can move off the heat.
- [Balloon whisk](../../../frontend/src/lib/components/BalloonWhisk.svelte): the wires touch the mixture at `(0, 2)`. Move the whisk through the mixture, not above it.
- [Box grater](../../../frontend/src/lib/components/BoxGrater.svelte): use the front face for grating. Shorten the food as shreds fall from the grater.
- [Wooden spoon](../../../frontend/src/lib/components/WoodenSpoon.svelte): place the spoon bowl at `(x, y)` and use `angle` to turn it through the food.
- [Onion preparation](../../../frontend/src/lib/components/OnionPrep.svelte): reuse the `peel` or `dice` action when the recipe calls for it. Thin slices need a different cut.
- [Oven](../../../frontend/src/lib/components/KitchenOven.svelte): put the pan or tray on the rack. Set the temperature or grill setting for this recipe. Show a time only when the recipe gives one.
- [Probe thermometer](../../../frontend/src/lib/components/ChickenCouscousTools.svelte): place the tip in the thickest part. Set the display for the food being checked.
- Reuse the [salmon fillet](../../../frontend/src/lib/components/SalmonFillet.svelte) and [chicken breast](../../../frontend/src/lib/components/ChickenBreast.svelte) drawings. Keep the same outline when the food moves, browns or takes a coating.

If a needed tool exists only inside another scene, extract the approved drawing when a second meal needs it. Share the shape; keep the motion with the cooking step. Before assigning a batch, identify any tools the meals have in common.

Import shared tools from `@animation-tools/` (for example, `@animation-tools/ChefKnife.svelte`). Import other drawings from this catalog with a relative path. The shared viewer and tools must not import meal-specific drawings.

| Drawing technique | How to inspect the example | Example |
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
4. Start with one additional meal. Increase the batch only when previous feedback no longer identifies a repeated problem. Record owner-approved general rules in the [review guide](references/README.md). Keep meal-specific decisions in the ledger.
