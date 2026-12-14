# SVG implementation plan: believable proportions

## Decision to make

Can we find and prevent bad proportions with less manual work than another full catalog review? Start with a small comparison. Do not rewrite the asset library or adjust every recipe first.

The owner reports that tools now tend to keep the same size during a step. They can still look too short or too thin **throughout** the step. Food can stay inside a bowl but look pressed flat. A stable size and a correct position are not proof of a good drawing.

Use the [animation guide](recipe-animation-guide.md), [approved rules](references/README.md) and [review ledger](meal-review-ledger.xlsx). Keep the original notes and owner decisions. The checks below are proposals, not new approval rules. Keep floating tools, no hands, and all current playback and accessibility behavior. Do not change the recipe to fit the drawing.

## Which evidence to use

The SVG catalog already went through a review and repair pass. Many reported defects were fixed. The owner started a second review, found further failures and stopped before finishing it. **Column F of the Meals sheet is that partial second review.** Columns D and F both say `feedback`. Read them by position, not by header alone.

- Start with column F, the owner's current reports and the current app. Columns D–E and old reference captures describe earlier work. Use them to understand a rule or test for a regression, not to build a list of open defects.
- A blank F cell does not mean “passed.” Do not infer a review cutoff from meal IDs or a defect rate from this sample. Preserve the ledger. Record the current observation, revision and frame separately from the owner's original report.
- Run the first scan before tuning it to the reports. Compare the results with F: use **19/4** for diagnosis, then check **20/6, 21/12, 371/1 and 377/5, 10, 15** for other knife reports. Check **8/6** for depth, **8/12, 14, 17** for containment and **21/16** for stretching. Distinguish a wrong shape from wrong motion or another issue. Do not count unrelated timer reports as geometry misses.
- Ask the owner to judge the changed examples and any unresolved tradeoffs, not to restart the catalog review to discover defects. The implementer owns the search, playback and regression checks.

## Start with the failures, not a refactor

Run `scripts/start.py` from the repository root with the full local catalog. Check that the selected meals have drawings. Use the actual `/meals/<id>` pages, not a separate viewer. Record the app and data revisions. Use the same revisions and captures for the [Blender comparison](https://github.com/wiktor-jedski/obiad/blob/task-blender-animations/docs/implementation/animations/blender-mcp-handoff.md). `19/4` means meal 19, step 4, not a ledger row.

| Case | What to inspect |
| --- | --- |
| [19/4](../../../data/animations/RoastedPorkRibsWithOnionPrep.svelte) | Owner report: poor knife shape. `onionKnife` applies a fixed `matrix(.18 -.56 -.30 .40 0 0)` to the shared drawing. Its axes are not perpendicular. The distortion is constant, so a change-of-size check misses it. Compare both halving and slicing with the board and onions. |
| [19/6, 11, 13](../../../data/animations/RoastedPorkRibsWithOnion.svelte) | Owner reports: depth while turning ribs, and lid fit in the oven. Compare the resting portions with the brief edge-on view during a turn. In `roast`, inspect the separate lid transform and the fit of the complete covered dish in the oven. |
| [113/1–6](../../../data/animations/ShopskaSalad.svelte) | Follow the cucumber, onion, tomato and pepper from board to bowl. Step 2 disables the shared scene's knife and draws another instance with separate timing and scale. Step 3 places pieces in a shallow area. Check shape before and after landing and in the following steps. This is a test case, not a confirmed defect. |
| [280/2](../../../data/meals/280-mushroom-soup-with-buckwheat.json) and [377/5](../../../data/meals/377-snert-dutch-split-pea-soup.json) | Use the approved mushrooms as a control. Reserve the carrots and leek for a reuse test. Column F flags the knife in 377/5. Check the current drawing against the food and board at phone width. |

Watch each pilot step at normal speed on a 320 px viewport and desktop. Save a short sequence at approach, contact, release, rest and final hold. Check the loop reset and reduced-motion views. If 113 does not show the reported flattening, include the first confirmed example from the bowl scan below. Keep 113 as a control. Do not declare the problem fixed without a positive case.

## 1. Find suspect scenes before changing them

1. Extend the existing [Playwright capture](../../../frontend/tools/animation-review/capture.ts) in `frontend/tools/animation-review/`. From `frontend/`, `bun run review:animations 19/4 19/6 113/3 280/2 377/5` currently checks **text**, not geometry. Keep those checks. Reuse the page selection and paused playback clock. Sample actual operation events where known and take extra frames around rapid turns and releases. The current text samples alone miss short events.
2. Start with the shared [knife](../../../frontend/src/lib/components/ChefKnife.svelte), board, bowl and representative food pieces. Give rendered groups stable roles and reference points. Record the operation, view, food state and phase when available. Inventory unmarked, local and substituted drawings separately. Do not treat missing measurements as passes.
3. Measure the final drawing in CSS pixels. Transform reference points with `getScreenCTM()` so that parent groups, mirrors and nested viewports count. Use the object's own axes, not an axis-aligned screen rectangle. Measure the visible silhouette separately when a rim, clip or other object hides part of it. A transform alone cannot detect that loss.
4. Return the meal/step, frame time, observed ratios, reference group, reason and a small frame strip. Group repeated failures by shared drawing **and caller layout**. Keep the worst example and an ordinary example from each group. Keep captures local. Do not write automated verdicts to the ledger.

| Signal | How to interpret it |
| --- | --- |
| Distortion | For a rigid drawing, compare the lengths and dot product of the transformed unit axes. Rotation, reflection and uniform scale preserve equal lengths and perpendicular axes. Check the full transform, not just the asset's own `scale`. |
| Wrong but stable size | Compare projected tool length to board width and food span, and visible thickness to tool length. Also check the smallest readable features at phone width. A uniformly tiny drawing passes the distortion test. |
| Flattened food | Compare the same cut and orientation before transfer and at rest. Measure width and height independently against the approved piece in that view. Separate a tilted slice, a partially hidden piece and a piece with a compressed outline. |
| Poor fit | Check the visible piece against the inner rim, the lid against its seat, and the covered dish against the oven opening. A center point inside the vessel does not establish fit. |

Calibrate ranges from owner-approved frames for each comparable view and food shape. Do not derive one universal ratio from 280/2 or treat the catalog average as correct. Use a fixed test set that was not used for calibration. Start with warnings. Fail a build only for a proven invariant, such as a distorted rigid asset in a layout that permits only uniform scale.

## 2. Change only the code that permits a repeated failure

- **Tool proportions:** Let the shared board operation place the board, ingredient and intact tool together. Give the recipe a food state, operation and progress, not independent transform strings. Keep the approved tool-to-board scale. Match the food to the view. If the scene is crowded, stage successive groups or reframe the whole scene. Do not squeeze one object. Check outer transforms too: a parent can still distort an entire shared scene.
- **Bowl contents:** Give the vessel a rear layer, an interior placement area and a front rim. Place intact pieces in depth order. Hide only the parts that the near wall would hide. Use a higher view, a suitable vessel or successive transfers when space is limited. Do not flatten food, erase excess pieces with a mask or change the stated amount. Carry the settled arrangement into the next step.
- **Legitimate exceptions:** Use a distinct pose for a turn or a real change of shape. Check the approach and settled poses on either side. Do not exempt a whole recipe. Keep the lid and vessel in one fitted assembly when they move into the oven.
- **Scope:** First address the current cause of the 19/4 report and the confirmed bowl case. If a repair is already present, retain it as a regression case. Apply the same placement rules to 377/5 without recipe-specific scale corrections. If only one caller is wrong, fix that caller. Consolidate shared motion only if the same failure recurs. Compare [ShakshukaDice](../../../frontend/src/lib/components/ShakshukaDice.svelte) and [ZucchiniLecsoGridDice](../../../frontend/src/lib/components/ZucchiniLecsoGridDice.svelte) before creating another variant.

## 3. Decide how much human review remains

1. Add browser integration cases for constant skew inherited from a parent, uniform undersizing, compressed food at rest and a clipped silhouette. Include valid mirrored and rotated poses, a transient turn and natural rim occlusion. Verify the reported frame and the visible outcome, not the markup.
2. Run the scan over the selected catalog. Report measured, unmeasured, failed-to-load and flagged steps separately. Review every distinct failure group, all unmeasured high-risk steps and a sample of unflagged steps from **each** operation/view group. Keep 377/5 out of calibration. If a serious miss appears, expand that group and repeat. If misses span groups or coverage is poor, schedule broader review rather than certify the catalog.
3. For each changed shared drawing, identify all affected meals and compare before/after captures. Follow the guide's complete-meal playback and owner review for affected meals, including navigation, phone width, reduced motion and later steps. A scan prioritizes repairs. It does not replace required review or prove that unchanged scenes are correct.
4. Report confirmed defects found, false alarms, misses in the sample, affected meals, manual review time and per-recipe adjustments. Compare with reviewing the same sample unaided. Keep the checks if they find the known failures and reduce review effort without hiding new ones. If the same visual defects still need individual edits, stop expanding the abstraction and compare the Blender results.
