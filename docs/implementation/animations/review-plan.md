# Recipe animation review and repair plan

**Status:** The first-half audit covered 2,616 steps in 166 recipes. The [ledger](meal-review-ledger.xlsx) is the working record. On its only sheet, **Meals**, column D contains the original feedback and column E contains the post-review findings. For Beef pho, the reviewer confirmed the step 2 knife handle and marked the other ten outstanding observations N/A. See E312 for the repair result. Another 1,248 findings are open for other meals.

## 1. Audit the first half before making fixes

Give review agents separate sets of recipes from spreadsheet rows 2–167 of the [review ledger](meal-review-ledger.xlsx). Use the row numbers only to select the batch. Identify each finding by **recipe ID and step**. A blank feedback cell is not a pass.

Watch every step on the real `/meals/<id>` page. Apply the criteria from the later review, the [animation guide](recipe-animation-guide.md), and the [visual references](references/README.md). Check scenes that do not reuse shared drawings as well as those that do. Record which recipes were checked, including those with no findings. Do not edit recipes during the audit or ask the original reviewer to repeat it.

## 2. Combine the findings into one work list

Keep columns A–D and the recipe links unchanged. Record every finding in **column E on the meal's existing row**. Give the step, the defect, and its status. When a fix is verified, state what changed. Keep earlier findings visible after a status change. Do not send the reader to another sheet or file for the findings.

Include animation comments from both halves of the original review. Split separate defects. Merge only duplicate reports for the same defect and step. Keep one-off defects.

Use the general remarks in D322–D335 to interpret the feedback. Defer photo mismatches, ingredient rounding (row 323), and recipe alternatives (row 334). Remove gas-mark references from instructions as well as drawings, but preserve the intended temperature. Do not rewrite unrelated recipe text.

## 3. Fix and verify one complete recipe

Use **Beef pho (473)** as the pilot and **Mushroom soup with buckwheat (280)** as the drawing reference. Give one agent all in-scope findings for meal 473: overlapping boards and knife depth (step 2), timer and stray handle (4–5), blade orientation (7 and 11), discard bowl (12), icons (13), and transfer direction (15 and 19). A second agent checks the complete meal in the app. Resolve any failed checks before increasing the batch size.

Check the [motion laws](motion-laws.md) on the real page. A playback check proves that the step runs; it does not prove that the movement is correct. Record each failed observation separately.

## 4. Assign repairs by file ownership

Map the callers of each shared drawing or scene before assigning work. Give each shared file one owner. Give each recipe one owner for **all** its remaining findings. A defect category is a review checklist, not permission for several agents to edit the same scene. If two recipes import one scene, assign that scene once and verify both meals. Start with small, disjoint recipe batches.

| Area | Acceptance check |
| --- | --- |
| Cuts and tool use | Check blade orientation separately from motion. For a slice, set the thin end at the far end of the food and draw toward the handle. Separate the piece at edge contact. Keep whisk wires visible. Show tearing without tiny tongs; omit tools that obscure squeezing or sprinkling. |
| Transfers and depth | Follow the tilt, release, flight, and landing. Food leaving a lip tilted down-right must not reverse to the left to reach the receiver. Keep food inside the vessel and check its position in the next step. Prefer an opaque saucepan. Use a clear jug, processor, or beaker only if the wall, food surface, and submerged tool remain distinct. |
| Layout and sequence | With more than two tools or vessels, show them in sequence unless the action needs them together. For four spices, add one, fade its spoon out, then fade the next spoon in. Check handles, rims, doors, and frame edges throughout the motion. Remove idle props and decorative icons; keep necessary times, temperatures, and graduations. |
| Timers and heat | Fit the clock, value, and `min` inside the label at phone width. Check missing timers, countdown direction, and duration against the instruction. A temperature setting is not a countdown. Move a hot pan off the burner without two planks; use 363/10 if a board is useful. |
| Washing and cooling | Wash over a sink, not the cutting board. Do not add an ice bath to “cool promptly” in 294/17, 298/13, 401/6, or 445/12. Keep the explicit ice-water transfer in 450/18 and 450/20. |
| Food state and pacing | Match the ingredient and its state to the instruction. Check liquid level, shape, folds, and covers before and after the action. Make the key action visible without a global speed change: 207/15 is too fast; 414/9 is too slow. |

## 5. Verify and close each batch

An independent agent checks every step of each affected meal on its real page, including meals affected only by a shared change. Follow the guide from the starting pose through contact, the final hold, and the loop reset. Check phone width and reduced motion. A still can verify label fit or blade orientation. Use playback or a sequence showing **before contact, contact, and release** for a cut, pour, or depth issue.

Close the work when the first-half audit has recorded coverage, every in-scope finding has a verified result, and every caller of a changed shared scene or drawing has been checked. If a decision remains unclear, send the original reviewer the recipe ID, step, image or short clip, and one specific question—not a batch to review again.
