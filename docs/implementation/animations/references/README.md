# Animation review rules and visual references

This guide is the **single source of truth for approved animation review rules**. Use the [ledger](../meal-review-ledger.xlsx) to record observations and results. The [first-half HTML report](../ai-findings-review.html) groups observations; it does not define rules. Only the AI categories explicitly adopted here are approved. Do not repair a scene merely because it appears in the report. Check the actual step against the rule; an owner decision of **N/A** stands.

Each approved rule has one image. Read panels from left to right, then top to bottom. **PASS** means keep the named feature. **FAIL** means change that feature. Neither label judges the whole scene. A proposed diagram or reference edit shows the intended result, not a verified repair.

For motion, read the frames as a sequence: a starting or ending pose alone cannot prove how the tool or food moved. Times under frames are playback times, not cooking times. Before recording a finding in the ledger, replay the current `/meals/<id>` step and compare it with the rule and the recipe instruction. A FAIL in an old capture is not proof of a current defect.

## Rules checked by linters

**GAS-1 — No gas-mark reference in recipe instructions or drawings.** In **174/1** (D329), compare the oven display and written instruction. Keep the conventional and fan temperatures, not the gas mark. Check the written steps even when no animation exists.

![GAS-1 · 174/1: the oven display shows 140°C and 120°C fan without a gas mark. Panel labels: PASS: no gas mark on display.](GAS-1.webp)

**TIMER-2 — Write minutes as `min`, not `′` or `'`.** In **75/12**, compare the sauce’s five-minute simmer with the badge: `5′` should read `5 min`. See the separate value and unit in **434/16**.

![TIMER-2 · 75/12: the five-minute simmer is labeled with a prime mark instead of min. Panel labels: FAIL: prime mark instead of min.](TIMER-2.webp)

**TIMER-4 — Keep time and temperature static.** Compare two points in **365/11** (braise for 2 hours) and **375/17** (heat oil to 190°C). The labels should show the recipe targets throughout their display, not elapsed time, a countdown, or intermediate temperatures.

![365/11 and 375/17: compare the displayed time and temperature between two frames of each step. Panel labels: FAIL: not the 2 h target; FAIL: time changes; FAIL: not the 190°C target; FAIL: temperature changes.](TIMER-4.webp)

### Run the checks

To check **GAS-1** in every written recipe, run `bun run review:recipes` from `frontend/`. It reads every step in `data/meals/*.json`, including recipes with no animation. It needs no running app or browser. It prints each affected recipe ID and step, then the catalog coverage. Exit codes: `0` clean, `1` findings, `2` incomplete scan.

To check **GAS-1**, **TIMER-2**, and **TIMER-4** against the running app, run this from `frontend/`:

```sh
bun x playwright install chromium
bun run review:animations 174/1 75/12 365/11 375/17
```

Use a meal ID without `/step` to check the whole recipe. Use `--origin URL` if the app is not at `http://127.0.0.1:5173`. The command checks the displayed caption and samples SVG text during playback. It reports the rule, recipe/step, and observed text. Exit codes: `0` no findings, `1` findings, `2` incomplete check. A clean sample is not approval of the step: brief changes between samples, text drawn as paths, and other visual rules still need replay. The command does not edit the ledger.

### Check geometry in the SVG pilot

From `frontend/`, run `bun run review:animations --geometry 19/4 19/6 19/11 19/13 98/15 98/16 280/2 377/5`. The check uses a 320 px viewport. Add `--width 1100` for desktop. Add `--strips /tmp/obiad-review` to save a strip of frames for each step. Keep the strips outside the repository.

The report groups marked drawings by layout. It shows the time in the animation, not the cooking time. For a knife, compare its length and blade depth in CSS pixels. The board and food values are ratios of knife length to reference width. For a rigid drawing, unequal axis lengths or a nonzero absolute cosine indicate distortion. A visibility warning means part of the blade or handle was not visible at the sample points.

These are **review warnings**, not new approval rules. They do not change the exit status of the text checks. A measured step can still contain unmarked objects. A tool without a board measurement has no size check against the board. A step with no marked subject is unmeasured. Inspect the action on the meal page before you decide that a warning is a defect.

## Knife: orientation and motion are separate checks

**CUT-1 — Move the knife, not the board.** In **473/3** and **473/10**, track one board corner while the knife cuts. The corner stays still; the knife moves.

![473/3: compare the near board edge before and after the onion separates. Panel labels: PASS: board stays level; PASS: same board position.](CUT-1.webp)

**CUT-2 — Cut with the edge, never the spine (KUD).** Compare **473/7** with **280/2**: identify the handle, spine, cutting edge, and food. The knife may point left or right. For slicing, watch the working stroke, not the return: draw the edge toward the handle from the far end of the food. The slice separates as the edge passes and settles beside the cut unless something moves it. Compare the handle rivet in **357/1** and **36/5**. Do not apply the slicing test to chopping or crushing.

![CUT-2: edge and spine compared on steak and mushroom; successive onion and apple frames distinguish a downward push from a draw stroke. Panel labels: FAIL: spine faces food; PASS: edge faces food; FAIL: push sequence: start; FAIL: push sequence: entry; FAIL: vertical push; FAIL: push sequence: lift; PASS: draw sequence: start; PASS: draws toward handle; PASS: draw sequence: end; PASS: core separates.](CUT-2.webp)

## Pour: follow the direction, not just the destination

**POUR-1 — Liquid reaches the low lip.** In **245/7**, watch the stock in the measuring jug. As the jug tips, the free surface stays level and reaches the low lip. Follow the stream until it stops; the jug empties as the saucepan fills.

![245/7: three frames of the same stock pour. Compare the surface in the jug, the stream at its lip, and the stock in the saucepan. Panel labels: PASS: stock reaches lip; PASS: stream at low lip; PASS: pan fills as jug empties.](POUR-1.webp)

**POUR-2 — Nearest loose pieces leave first.** Replay **473/19**. Pick a garnish piece beside the low lip and another near the high end. The nearer piece leaves first; the farther piece slides toward the same lip. Follow the second pour into the other bowl: the order reverses with the tilt. Neither piece should overtake the other or turn back under the plate.

![POUR-2 · 473/19: follow the pieces at the low lip of the garnish plate at two points during the first pour. Panel labels: PASS: lowest piece leaves; PASS: next piece reaches lip.](POUR-2.webp)

**POUR-3 — Move the source to spread toppings.** Do not steer airborne pieces to separate landing spots. Different landing distances alone are not a defect. Compare both tilts in 473/19; the owner marked the spread in 473/4–5 N/A.

![POUR-3 · 473/19: compare the plate over the left bowl with its later position over the right bowl. The source moves between pours. Panel labels: PASS: pour at left bowl; PASS: plate moves across; PASS: pour at right bowl.](POUR-3.webp)

## Staging and depth

**STAGE-1 — Remove idle props and avoid crowding.** In **481/17**, follow the chilli spoon and the waiting cumin spoon. Show one seasoning at a time. Keep objects together when both are needed, such as a pot pouring through a sieve. There is no fixed limit on the number of objects.

![481 / 17: the chilli spoon crosses the waiting cumin spoon. A timing diagram shows how to fade the spoons in sequence. Panel labels: FAIL: idle spoons cross; PASS: diagram: one spoon at a time.](STAGE-1.webp)

**TOOL-DEPTH-1 — Set the draw order of whole objects from the action.** Use this rule when tools or dishes hide each other, containers or boards cover working tools, or food hides a working blade or handle. Draw the farther object first and the nearer one last. In **44/5**, the garlic board hides the working knife handle. In **458/9**, draw the pan and oil, the 12 resting chicken pieces, the whole spatula, then the four lifted pieces. On set-down, return the carried pile to the resting layer as the spatula clears it. Change the draw order on the next pickup; do not split, stretch, or redraw the tool. A jug drawn in front of a pan is in the foreground, not inside it. Overlap alone is not a failure. If an unrelated prop hides the work even at its correct depth, use STAGE-1.

![TOOL-DEPTH-1: the board hides the knife in 44/5. In 458/9 the same intact spatula is drawn behind all chicken on the left, and between the resting and lifted pieces on the right. Panel labels: FAIL: board hides handle end; FAIL: board hides handle; FAIL: resting pieces cover tool; PASS: edit: only lifted pile in front.](TOOL-DEPTH-1.webp)

## Containment, framing, and fit

**FOOD-1 — Ingredients outside the container (IOTC).** Except during a transfer, keep food on the board or inside the vessel. Flag pieces that extend beyond the board, float past the rim, or sit on an outer wall. Also check the end of a transfer: food that should settle into the dish must not remain standing above the rim. Do not flag food merely for being tall. Check the following steps for the same defect (ledger D324, D333). In 382/2, look at the right-hand bay leaf after mixing.

![FOOD-1 · 382/2: the right-hand bay leaf crosses the front rim after mixing. Panel labels: FAIL: leaf crosses rim.](FOOD-1.webp)

**FRAME-1 — Keep working tools and cloths in frame.** In **65/1**, follow the knife handle at the left edge while the blade trims the first drumstick. A cropped handle during the cut is different from the tool deliberately leaving after the cut.

![65/1: inspect the left frame edge while the knife is in use. Panel labels: FAIL: handle cut off; PASS: whole handle in frame.](FRAME-1.webp)

**COVER-1 — Cover the intended opening.** Compare **33/4** (“cover”) with **33/10** (“lid ajar”). In step 4, inspect the far rim after the lid settles: exposed broth is a gap. Align or size the lid; do not paint over the contents. In step 10, the gap is intentional.

![33/4 and 33/10: compare the far edge of the settled lid for the covered and ajar instructions. Panel labels: FAIL: gap in covered simmer; PASS: lid ajar as instructed.](COVER-1.webp)

**SCALE-1 — Keep tool size consistent between cuts.** In **18/5**, compare the knife on the first pork cut with the knife on the next cut. Use the unchanged board as the scale reference. The whole knife gets shorter, not just the part of the blade visible above the meat.

![18/5: the knife on the same board at the first and second cuts. Compare both the blade and the handle. Panel labels: PASS: starting size to keep; FAIL: knife shrinks.](SCALE-1.webp)

## Timer labels checked by visual review

**TIMER-1 — Keep the value and unit readable at phone width.** Compare **42/5** with **434/16** in the label-fit picture below. Neither the clock nor other objects may cover the text.

![TIMER-1: the clock covers a digit in 42/5; the clock, value, and unit have separate space in 434/16. Panel labels: FAIL: clock covers digit; PASS: full label fits.](TIMER-1.webp)

**TIMER-3 — Show the stated waiting or cooking duration.** Compare **297/5** (“about 10 minutes, until soft”) with **124/9** (“until soft”). The first needs the stated duration. The second gives no duration; do not invent one. The frames show why the instruction, not the appearance of the pan, decides this check.

![TIMER-3: similar frying scenes, but 297/5 specifies about ten minutes and 124/9 gives no duration. Panel labels: FAIL: stated time missing; PASS: no time invented.](TIMER-3.webp)

## Taking a pan off the heat

**PAN-1 — No two-plank support for a hot pan.** See 356/16 for the unwanted planks and 363/10 for a single board when one is useful.

![A pot on two planks compared with a pan set aside on a single board. Panel labels: FAIL: two narrow planks; PASS: single board.](PAN-1.webp)

**PAN-2 — When set aside, the pan is off the burner.** In **8/6**, compare the pot base and burner before and after the heat goes off. Extinguishing the flame is not taking the pot off the heat. In **363/10**, the burner is visible beside the resting pan. Move the pan, not just its drawing layer; judge the base, not the handle.

![8/6 and 363/10: compare the position of each pan base with its burner. Panel labels: PASS: on heat while cooking; FAIL: still over ring after cooking; PASS: pan rests off ring.](PAN-2.webp)

## Other approved rules

**COOL-1 — Show an ice bath only when the recipe calls for one.** “Cool,” “cool promptly,” “chill,” “refrigerate,” and “freeze” do not instruct the cook to use ice water. In **298/13** (bisque), **401/6** (bravas sauce), and **445/12** (tomato soup), show the food cooling and the stated storage options without lowering bowls into an ice bath. Keep the bath in **450/18–20**: step 18 fills a bowl with ice water beside the pan, step 19 partly cooks the lasagne sheets, and step 20 immediately transfers them to the ice water to stop them cooking.

![COOL-1: compare the bravas sauce bowl sitting in an ice bath in 401/6 with lasagne sheets being transferred to the ice water in 450/20. Panel labels: FAIL: sauce bath not requested; PASS: pasta plunge requested.](COOL-1.webp)

**TEAR-1 — Show food tearing without miniature tongs.** In **202/2** (D335), follow one coriander leaf as it separates. The break should be visible without pincers pulling the leaf. This is not a ban on tongs for other actions.

![TEAR-1 · 202/2: successive frames show the pincers at the point where the coriander separates. Panel labels: FAIL: pincers approach leaf; FAIL: pincers at tear; FAIL: end of pincer sequence.](TEAR-1.webp)

**GINGER-1 — Show ginger peeled before grating it.** In **312/6–7** (D322), compare the peeled ginger on the board with the piece that touches the grater. A separate peeling step is not required.

![GINGER-1: the pale ginger at the end of 312/6 is still peeled when it meets the grater in 312/7. Panel labels: PASS: ginger peeled; PASS: peeled ginger at grater.](GINGER-1.webp)

**WASH-1 — Wash vegetables in the air or over a sink, not on or over the cutting board.** In **42/6**, look under the zucchini while water runs. Also see **42/9** and **241/7**.

![WASH-1 · 42/6: the zucchini rests on the cutting board under the running water. Panel labels: FAIL: washing on board.](WASH-1.webp)

**WHISK-1 — Draw whisk wires white.** In **318/1**, look at the wire loops in the eggs, not the handle. The dark loops show what to change.

![WHISK-1 · 318/1: inspect the color of the wire loops against the eggs. Panel labels: FAIL: dark whisk wires.](WHISK-1.webp)

**ICON-1 — Remove decorative ingredient icons.** In **473/13**, show the fish sauce being added to the stock, not a separate drawing of a fish to label it. Keep the actual food.

![ICON-1 · 473/13: the spoon and sauce show the seasoning action without a fish icon. Panel labels: PASS: sauce without fish icon.](ICON-1.webp)

## Owner findings from the animation repairs

1. **Reuse existing assets.** If the required asset exists, use it. Do not redraw it or create a local substitute. This applies to the complete asset, including its label. **13/9** and **13/12** introduced a different timer. **1/19** dropped the standard timer label. Use the existing timer and its label; change the displayed duration, not the design.
2. **A fix must not break another part of the same step.** In **8/6**, the pan was moved off the burner, but the result introduced another visual problem. Passing PAN-2 alone does not make the step acceptable. Watch the whole step after the change, including the transition and the final position. Preserve what already worked.
3. **Judge the knife in use, not just its direction of travel.** A knife can move toward its handle and still look too small or too thin to cut the food. In **377/5**, compare the knife with the carrot during the stroke: the blade and handle should be easy to distinguish, and the slice should separate as the edge passes. Use the food and board as scale references when watching at phone width.
